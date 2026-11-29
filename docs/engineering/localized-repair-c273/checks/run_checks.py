"""Write the checking worker's retained results under ``checks/results/`` (labelled test fixtures only).

Usage: ``.venv/bin/python -I -B docs/engineering/localized-repair-c273/checks/run_checks.py [BASE_REVISION]
[--delivery CASE:PHASE:PATH ...]``. Each ``--delivery`` runs the corruption controls on one delivered
GLB's bytes (only the artifact is read) and writes ``controls-delivery-<sha12>.json``.

* ``reader-probe.json``: the reader on the Blender-exported probe GLB against the probe's authored values;
* ``scoring-probe.json``: the scoring step on the probe delivery, with its failed and incomplete rows;
* ``controls-probe.json``, ``controls-synthetic-*.json``: the corruption controls on actual GLB bytes;
* ``extension-controls.json``: the extension's controls and clean twins;
* ``judge-synthetic.json``: the case judgment on the synthetic V1, V2 and N1 records, with locality controls;
* ``RUN.json``: revision, interpreter, C255's pin and the digests of C255's files against the base revision.

None of these is route evidence: the probe is not the assembly and the synthetic files are built
from C255's expectations. Standard library only.
"""
from __future__ import annotations

import copy
import datetime
import hashlib
import json
from pathlib import Path
import platform
import struct
import subprocess
import sys

CHECKS = Path(__file__).resolve().parent
sys.path.insert(0, str(CHECKS))

import c255  # noqa: E402
import corruption_controls  # noqa: E402
import extension_controls  # noqa: E402
import fixtures  # noqa: E402
import glb_edit  # noqa: E402
import glb_reader  # noqa: E402
import judge  # noqa: E402
import score_route  # noqa: E402

LABEL = "C273 checking-worker evaluator result on labelled test fixtures; not route evidence"
REV = "sha256:" + hashlib.sha256(b"C273 checks fixture revision").hexdigest()


def write(name: str, value) -> None:
    path = CHECKS / "results" / name
    path.parent.mkdir(exist_ok=True)
    path.write_text(json.dumps(value, indent=1, sort_keys=False, allow_nan=False, default=str) + "\n", encoding="utf-8")


def reader_probe() -> dict:
    raw = (CHECKS / "fixtures" / "probe.glb").read_bytes()
    authored = json.loads((CHECKS / "fixtures" / "probe-authored.json").read_text())
    reading = glb_reader.read_glb(raw, "probe.glb")
    by_name = {n["name"]: n for n in reading["nodes"]}
    c = [[1, 0, 0], [0, 0, 1], [0, -1, 0]]
    rows = []
    for name, obj in authored["authored"]["objects"].items():
        node = by_name[name]
        worst, times_exact = 0.0, True
        for frame, m in obj["world_matrices_blender"].items():
            t = int(frame) / 24
            pose = next(p for p in reading["poses"] if p["node"] == node["index"] and p["requested_time_s"] == t)
            r = [[sum(c[i][k] * m[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
            rot = [[sum(r[i][k] * c[j][k] for k in range(3)) for j in range(3)] for i in range(3)]
            trans = [sum(c[i][k] * m[k][3] for k in range(3)) for i in range(3)]
            expected = rot[0] + [trans[0]] + rot[1] + [trans[1]] + rot[2] + [trans[2]]
            worst = max(worst, max(abs(a - b) for a, b in zip(pose["matrix"][:12], expected)))
            times_exact &= pose["time_s"] == t
        geometry = next(g for g in reading["geometry"] if g["node"] == node["index"])
        decoded = {tuple(round(v, 6) for v in p) for p in geometry["vertices_m"]}
        made = {tuple(round(v, 6) for v in (x, z, -y)) for x, y, z in obj["local_vertices_blender"]}
        material = reading["materials"][geometry["material"]]
        rows.append({"object": name, "node": node["index"], "parent": obj["parent"],
                     "worldMatrixMaxError": worst, "storedTimesExact": times_exact,
                     "distinctVertices": len(decoded), "verticesEqualAuthored": decoded == made,
                     "triangles": len(geometry["triangles"]),
                     "colorFloat32Equal": struct.pack("<4f", *obj["base_color"]) == struct.pack("<4f", *material["baseColorFactor"]),
                     "recordEqualAuthored": node["extras"]["assembly"] == obj["record"]})
    passed = all(r["worldMatrixMaxError"] < 1e-6 and r["storedTimesExact"] and r["verticesEqualAuthored"]
                 and r["colorFloat32Equal"] and r["recordEqualAuthored"] for r in rows)
    return {"label": LABEL, "artifact": reading["artifact"], "generator": reading["asset"]["generator"],
            "comparison": "glTF world matrix = C * Blender world matrix * C^T, C = (x, y, z) -> (x, z, -y); bound 1e-6 (binary32)",
            "objects": rows, "sceneRecordEqualAuthored": reading["sceneExtras"]["assembly"] == authored["authored"]["scene_record"],
            "passed": passed}


def scoring_probe() -> dict:
    raw = (CHECKS / "fixtures" / "probe.glb").read_bytes()
    result = score_route.score_delivery(raw, "V1", "start", REV, "probe.glb")
    rows = [{k: v for k, v in r.items() if k in ("property", "outcome", "reason", "fault", "check", "detail", "maxError")}
            for r in result["table"] if r.get("outcome") != "passed"]
    counts = {}
    for r in result["table"]:
        counts[r.get("outcome")] = counts.get(r.get("outcome"), 0) + 1
    return {"label": LABEL, "note": "the probe is not the assembly: its identities, geometry and poses cannot meet C255's expectations",
            "pass": result["pass"], "c255": result["c255"], "counts": counts, "faults": result["faults"],
            "crossChecks": result["crossChecks"], "profile": result["profile"], "failedAndIncompleteRows": rows}


def judge_synthetic() -> dict:
    out = {"label": LABEL, "cases": {}, "localityControls": []}
    for case in ("V1", "V2", "N1"):
        f = fixtures.synthetic_case(case)
        r = judge.judge_case(f["authority"], f["manifest"], f["manifest_raw"], case, f["dependency"])
        out["cases"][case] = {"pass": r["pass"], "faults": r["faults"], "rows": r["rows"], "locality": r["locality"],
                              "tableOutcomes": {row["property"]: row.get("outcome") for row in r["table"]},
                              "largestErrors": {k: {kk: vv for kk, vv in v.items() if kk != "crossChecks"} for k, v in r["largestErrors"].items()}}
    f = fixtures.synthetic_case("V1")

    def final_changed(change):
        a = copy.deepcopy(f["authority"])
        raw = glb_edit.rewrite(a["retained"]["artifacts"]["assembly.glb"], change)
        for part in ("retained", "candidate", "rebuild"):
            a[part]["artifacts"] = {"assembly.glb": raw}
        return a

    def move_unrelated(doc, binary):
        doc["nodes"][glb_edit.node_by_key(doc, ["keyed-rack", "demo", "second", "fingers", "top"])]["translation"][1] += 1e-4

    def claim_unrelated(doc, binary):
        record = doc["nodes"][glb_edit.node_by_key(doc, ["keyed-rack", "demo", "second"])]["extras"]["assembly"]
        record["parameters"]["finger_length"]["value"] = 0.6 + 1e-13
    for name, change in (("an unrelated finger moved by 1e-4 m (inside C255's 0.001 m limit)", move_unrelated),
                         ("an unrelated finger_length claim changed by 1e-13 m (inside C255's 1e-12 m limit)", claim_unrelated)):
        r = judge.judge_case(final_changed(change), f["manifest"], f["manifest_raw"], "V1", f["dependency"])
        out["localityControls"].append({"control": name, "finalDeliveryPassesC255AndCrossChecks": r["scores"]["final"]["pass"],
                                        "localityPassed": r["locality"]["passed"], "casePassed": r["pass"],
                                        "controlPassed": r["scores"]["final"]["pass"] and not r["locality"]["passed"] and not r["pass"]})
    out["passed"] = all(c["pass"] for c in out["cases"].values()) and all(c["controlPassed"] for c in out["localityControls"])
    return out


def c255_digests(base: str | None) -> dict:
    directory = c255.REPO / "docs/engineering/localized-repair-c255"
    files = sorted(p for p in directory.rglob("*") if p.is_file())
    rows, equal = {}, True
    for path in files:
        relative = path.relative_to(c255.REPO).as_posix()
        now = hashlib.sha256(path.read_bytes()).hexdigest()
        then = None
        if base:
            shown = subprocess.run(["git", "-C", str(c255.REPO), "show", f"{base}:{relative}"], capture_output=True)
            then = hashlib.sha256(shown.stdout).hexdigest() if shown.returncode == 0 else None
        rows[relative] = {"sha256": now, "base": then}
        equal &= then == now
    return {"base": base, "files": len(rows), "equalToBase": equal if base else None, "digests": rows}


def main() -> int:
    args, deliveries = sys.argv[1:], []
    while "--delivery" in args:
        i = args.index("--delivery")
        case, phase, path = args[i + 1].split(":", 2)
        deliveries.append((case, phase, Path(path)))
        del args[i:i + 2]
    base = args[0] if args else None
    head = subprocess.run(["git", "-C", str(c255.REPO), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    outcomes = {}
    r = reader_probe()
    write("reader-probe.json", r)
    outcomes["reader-probe"] = r["passed"]
    s = scoring_probe()
    write("scoring-probe.json", s)
    outcomes["scoring-probe (expected to fail: not the assembly)"] = s["pass"]
    probe = corruption_controls.run_controls((CHECKS / "fixtures" / "probe.glb").read_bytes(), "V1", "start", REV)
    write("controls-probe.json", dict(probe, label=LABEL))
    outcomes["controls-probe"] = probe["allControlsPassed"]
    for case, phase in (("V1", "start"), ("V1", "final")):
        result = corruption_controls.run_controls(fixtures.synthetic_glb(case, phase), case, phase, REV)
        write(f"controls-synthetic-{case}-{phase}.json", dict(result, label=LABEL))
        outcomes[f"controls-synthetic-{case}-{phase}"] = result["allControlsPassed"]
    for case, phase, path in deliveries:
        raw = path.read_bytes()
        result = corruption_controls.run_controls(raw, case, phase, REV)
        name = f"controls-delivery-{hashlib.sha256(raw).hexdigest()[:12]}.json"
        write(name, dict(result, label=("evaluator controls on the bytes of a delivered GLB artifact (only the artifact was read): "
                                        f"{path.name}, judged as {case} {phase}; the controls are never case outcomes")))
        outcomes[name[:-5]] = result["allControlsPassed"] and result["baseline"]["pass"]
    e = extension_controls.run_extension_controls()
    write("extension-controls.json", dict(e, label=LABEL))
    outcomes["extension-controls"] = e["allControlsPassed"]
    j = judge_synthetic()
    write("judge-synthetic.json", j)
    outcomes["judge-synthetic"] = j["passed"]
    digests = c255_digests(base)
    run = {"schema": "ontokin.c273.checks-run/1", "label": LABEL, "contractVersion": c255.CONTRACT_VERSION,
           "recorded_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
           "workingTreeHead": head, "baseRevision": base, "python": sys.version, "platform": platform.platform(),
           "command": ".venv/bin/python -I -B docs/engineering/localized-repair-c273/checks/run_checks.py " + (base or "")
                      + "".join(f" --delivery {c}:{ph}:<{p.name}>" for c, ph, p in deliveries),
           "c255": {"pin": c255.ORACLE_SHA256, "files": digests},
           "fixtures": {"probe.glb": hashlib.sha256((CHECKS / "fixtures" / "probe.glb").read_bytes()).hexdigest()},
           "outcomes": outcomes}
    write("RUN.json", run)
    print(json.dumps({"outcomes": outcomes, "c255EqualToBase": digests["equalToBase"]}, indent=1))
    expected_failures = {"scoring-probe (expected to fail: not the assembly)"}
    return 0 if all(v for k, v in outcomes.items() if k not in expected_failures) and digests["equalToBase"] is not False else 1


if __name__ == "__main__":
    sys.exit(main())
