"""Existing sources keep their bytes, and the base revision's readers refuse the new contract (C280, TASK-015,
REQ-004, REQ-005, REQ-008).

    PY=.venv/bin/python
    $PY -B docs/engineering/stage3-shell-correction-c280/checks/byte_identity.py deliver --checkout BASE_DIR --output BASE.json
    $PY -B docs/engineering/stage3-shell-correction-c280/checks/byte_identity.py deliver --checkout . --output CANDIDATE.json
    $PY -B docs/engineering/stage3-shell-correction-c280/checks/byte_identity.py refuse --checkout BASE_DIR \
        --sidecar FILE.semantic.json --glb FILE.glb --output REFUSAL.json
    $PY -B docs/engineering/stage3-shell-correction-c280/checks/byte_identity.py compare --base BASE.json \
        --candidate CANDIDATE.json --refusal REFUSAL.json --judged-sidecar DIR/shell.semantic.json \
        --work DIR --evidence evidence/BYTE-IDENTITY.json --refusal-evidence evidence/CONTRACT-REFUSAL.json

``deliver`` imports the product of CHECKOUT (put first on the import path, and recorded by its file) and
delivers, through the concise interface in a new store outside both checkouts, the six existing parametric
examples and C279's three sources that name ``bounded``: the body section, the prepared shell and the
judged shell's accepted source (``judged-bundle.json``). Every source is read from the candidate's
checkout, the directory of this script, so the same bytes go into both products. It writes each project's
program revision, GLB and sidecar SHA-256 and sidecar contract, and keeps the judged shell's GLB and sidecar
in the output's directory.

``refuse`` loads the base revision's three checkers from CHECKOUT and gives each a document of the new
contract, recording whether it refuses it and what it takes from the recipe.

``compare`` lists, for each project, whether GLB and sidecar are byte-identical, compares the judged shell
with the bytes that C279 recorded (the baseline), runs the outline and closure checks of
``tools/parametric_shape_check.py`` on the judged shell as delivered at the candidate, and compares the
result with TASK-012's record.
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
SCOPE = HERE.parent
SOURCE_ROOT = HERE.parents[3]
EXAMPLES = ("curved-panel", "design-targets", "instrument-housing", "material-set", "static-assembly", "wheel-tire")
BOUNDED = {"body-section": "examples/authoring/body-section/bundle.json",
           "compact-car-shell": "examples/authoring/compact-car-shell/bundle.json",
           "judged-shell": "docs/engineering/stage3-first-shell-c279/evidence/judged-bundle.json"}


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def git(checkout: Path, *args) -> str:
    return subprocess.run(["git", *args], cwd=checkout, capture_output=True, text=True).stdout.strip()


def sources() -> dict:
    out = {name: SOURCE_ROOT / "examples/authoring" / name / "bundle.json" for name in EXAMPLES}
    out.update({name: SOURCE_ROOT / path for name, path in BOUNDED.items()})
    return out


def deliver(checkout: Path, output: Path) -> dict:
    sys.path.insert(0, str(checkout))
    import ontokin
    from ontokin.authoring.interface import AuthoringInterface
    record = {"checkout_revision": git(checkout, "rev-parse", "HEAD"),
              "product_imported_from": str(Path(ontokin.__file__).resolve().parent.relative_to(checkout.resolve())),
              "product_tree_clean": git(checkout, "status", "--porcelain", "--", "ontokin") == "",
              "sources_revision": git(SOURCE_ROOT, "rev-parse", "HEAD"), "projects": {}}
    assert Path(ontokin.__file__).resolve().is_relative_to(checkout.resolve()), ontokin.__file__
    keep = output.parent / (output.stem + "-judged")
    keep.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="c280-bytes-") as tmp:
        for name, path in sources().items():
            raw = path.read_bytes()
            ui = AuthoringInterface.create_project(Path(tmp) / name / "store", name, json.loads(raw),
                                                   outputs=Path(tmp) / name / "out", call_timeout=600)
            try:
                glb = Path(ui.call("artifact", {"kind": "glb"})["handle"]["path"]).read_bytes()
                side = Path(ui.call("artifact", {"kind": "semantic"})["handle"]["path"]).read_bytes()
                record["projects"][name] = {"source": str(path.relative_to(SOURCE_ROOT)), "source_sha256": sha(raw),
                                            "program_revision": ui.accepted(), "glb_sha256": sha(glb), "glb_bytes": len(glb),
                                            "sidecar_sha256": sha(side), "sidecar_contract": json.loads(side)["contract"]}
            finally:
                ui.close()
            if name == "judged-shell":
                (keep / "shell.glb").write_bytes(glb)
                (keep / "shell.semantic.json").write_bytes(side)
            print(name, record["projects"][name]["sidecar_contract"], record["projects"][name]["glb_sha256"][:12], flush=True)
    output.write_text(json.dumps(record, indent=1) + "\n", encoding="utf-8")
    return record


def load(checkout: Path, name: str):
    spec = importlib.util.spec_from_file_location(f"base_{name}", checkout / "tools" / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def refuse(checkout: Path, sidecar: Path, glb: Path, output: Path) -> dict:
    side = json.loads(sidecar.read_text(encoding="utf-8"))
    raw = glb.read_bytes()
    record = {"checkout_revision": git(checkout, "rev-parse", "HEAD"), "sidecar": sidecar.name,
              "sidecar_sha256": sha(sidecar.read_bytes()), "sidecar_contract": side["contract"],
              "section_joints": sorted({s.get("joint") or "smooth" for o in side["objects"]
                                        for s in (o["geometry"].get("source") or o["geometry"]).get("sections", [])}),
              "checkers": {}}
    calls = {"parametric_deviation_bound": lambda m: m.judge(side, raw),
             "verify_parametric_glb": lambda m: m.check_normals(*m.read_glb(raw), side),
             "parametric_shape_check": lambda m: m.check(side, {})}
    # What each base checker takes from the sidecar's recipe, read from its code at the base revision.
    reads = {"parametric_deviation_bound": "builds the control net from the recipe and bounds the mesh against it",
             "verify_parametric_glb": "reads the GLB under its own contract ontokin.parametric-glb/0.1 (unchanged) and "
                                      "takes only the names of the sharp knots from the recipe; it never reads the "
                                      "sidecar's contract and computes no surface from the recipe",
             "parametric_shape_check": "evaluates the surface of the recipe and judges it"}
    for name, call in calls.items():
        module = load(checkout, name)
        entry = {"tool": f"tools/{name}.py", "tool_sha256": sha((checkout / "tools" / f"{name}.py").read_bytes()),
                 "what_it_takes_from_the_recipe": reads[name]}
        try:
            result = call(module)
        except Exception as exc:  # noqa: BLE001  (a refusal is the expected outcome)
            entry.update({"outcome": "refused", "exception": type(exc).__name__, "message": str(exc)[:300]})
        else:
            text = json.dumps(result, default=str)
            entry.update({"outcome": "accepted", "passed": result.get("passed"),
                          "result": json.loads(text) if len(text) < 2000 else text[:2000]})
        record["checkers"][name] = entry
    record["all_refused"] = all(e["outcome"] == "refused" for e in record["checkers"].values())
    record["refused_by"] = [k for k, e in record["checkers"].items() if e["outcome"] == "refused"]
    record["accepted_by"] = [k for k, e in record["checkers"].items() if e["outcome"] != "refused"]
    output.write_text(json.dumps(record, indent=1) + "\n", encoding="utf-8")
    return record


def compare(args) -> int:
    base, candidate = (json.loads(p.read_text(encoding="utf-8")) for p in (args.base, args.candidate))
    baseline = json.loads((SCOPE / "evidence/BASELINE.json").read_text(encoding="utf-8"))
    rows = {}
    for name in list(EXAMPLES) + list(BOUNDED):
        b, c = base["projects"][name], candidate["projects"][name]
        expected = "ontokin.semantic-export/0.2" if name in EXAMPLES or name == "compact-car-shell" else "ontokin.semantic-export/0.3"
        rows[name] = {"source": c["source"], "same_source": b["source_sha256"] == c["source_sha256"],
                      "glb_identical": b["glb_sha256"] == c["glb_sha256"],
                      "sidecar_identical": b["sidecar_sha256"] == c["sidecar_sha256"],
                      "program_revision_identical": b["program_revision"] == c["program_revision"],
                      "contract": c["sidecar_contract"], "contract_as_expected": c["sidecar_contract"] == expected == b["sidecar_contract"],
                      "glb_sha256": c["glb_sha256"], "sidecar_sha256": c["sidecar_sha256"]}
        if name == "compact-car-shell":
            rows[name]["note"] = ("the prepared project names bounded in its component classes, but its scene places no "
                                  "body part yet (the model's session adds them), so no delivered recipe names bounded "
                                  "and the delivery is 0.2 at the base as at the candidate")
    judged = baseline["judged_shell"]
    c = candidate["projects"]["judged-shell"]
    recorded = {"program_revision": c["program_revision"] == judged["program_revision"],
                "glb": c["glb_sha256"] == judged["glb_sha256"], "sidecar": c["sidecar_sha256"] == judged["sidecar_sha256"]}
    side_bytes = args.judged_sidecar.read_bytes()
    assert sha(side_bytes) == c["sidecar_sha256"], "the kept judged sidecar is not the candidate's delivery"
    spec = importlib.util.spec_from_file_location("parametric_shape_check", SOURCE_ROOT / "tools/parametric_shape_check.py")
    shape = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(shape)
    decl = json.loads((HERE / "declarations/c279-shell.json").read_text(encoding="utf-8"))
    result = shape.check(json.loads(side_bytes), decl)
    args.work.mkdir(parents=True, exist_ok=True)
    (args.work / "judged-shell-at-candidate.json").write_text(json.dumps(result, indent=1) + "\n", encoding="utf-8")
    controls = json.loads((SCOPE / "evidence/CHECK-CONTROLS.json").read_text(encoding="utf-8"))["c279_judged_shell"]
    keep = ("row", "name", "passed", "smallest_ratio", "largest_angle_deg", "largest_departure_m")
    now = [{k: r[k] for k in keep if k in r} for r in result["rows"] if r["row"] in ("O1", "O2", "G1", "G2", "SI")]
    before = [{k: r[k] for k in keep if k in r} for r in controls["rows"]]
    failed_sections = sorted({f["section"] for r in result["rows"] if r["row"] == "O1" for f in r.get("failures", [])
                              if f.get("section")})
    record = {
        "schema": "ontokin.c280.byte-identity/1",
        "base": {k: base[k] for k in ("checkout_revision", "product_imported_from", "product_tree_clean", "sources_revision")},
        "candidate": {k: candidate[k] for k in ("checkout_revision", "product_imported_from", "product_tree_clean", "sources_revision")},
        "projects": rows,
        "all_identical": all(r["same_source"] and r["glb_identical"] and r["sidecar_identical"] and r["contract_as_expected"]
                             for r in rows.values()),
        "differences": [name for name, r in rows.items() if not (r["glb_identical"] and r["sidecar_identical"])],
        "judged_shell_at_candidate": {
            "matches_c279_recorded_bytes": recorded, "all_match": all(recorded.values()),
            "o1_failing_sections": failed_sections,
            "g2": [{k: r[k] for k in ("name", "passed", "largest_angle_deg") if k in r} for r in result["rows"] if r["row"] == "G2"],
            "rows_equal_task_012_record": now == before,
            "failures_reported": not all(r["passed"] for r in result["rows"] if r["row"] in ("O1", "G2"))}}
    refusal = json.loads(args.refusal.read_text(encoding="utf-8"))
    record["passed"] = (record["all_identical"] and record["judged_shell_at_candidate"]["all_match"]
                        and record["judged_shell_at_candidate"]["rows_equal_task_012_record"]
                        and record["judged_shell_at_candidate"]["failures_reported"])
    record["contract_refusal"] = {"all_refused": refusal["all_refused"], "refused_by": refusal["refused_by"],
                                  "accepted_by": refusal["accepted_by"], "record": "evidence/CONTRACT-REFUSAL.json"}
    args.evidence.write_text(json.dumps(record, indent=1) + "\n", encoding="utf-8")
    args.refusal_evidence.write_text(json.dumps({"schema": "ontokin.c280.contract-refusal/1", **refusal}, indent=1) + "\n",
                                     encoding="utf-8")
    print(json.dumps({"all_identical": record["all_identical"], "differences": record["differences"],
                      "judged": record["judged_shell_at_candidate"], "all_refused": refusal["all_refused"],
                      "passed": record["passed"]}, indent=1))
    return 0 if record["passed"] else 1


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = parser.add_subparsers(dest="command", required=True)
    d = sub.add_parser("deliver")
    d.add_argument("--checkout", type=Path, required=True)
    d.add_argument("--output", type=Path, required=True)
    r = sub.add_parser("refuse")
    r.add_argument("--checkout", type=Path, required=True)
    r.add_argument("--sidecar", type=Path, required=True)
    r.add_argument("--glb", type=Path, required=True)
    r.add_argument("--output", type=Path, required=True)
    c = sub.add_parser("compare")
    for name in ("base", "candidate", "refusal", "judged_sidecar", "work", "evidence", "refusal_evidence"):
        c.add_argument("--" + name.replace("_", "-"), type=Path, required=True)
    args = parser.parse_args(argv)
    if args.command == "deliver":
        deliver(args.checkout.resolve(), args.output)
        return 0
    if args.command == "refuse":
        record = refuse(args.checkout.resolve(), args.sidecar, args.glb, args.output)
        print(json.dumps({k: {kk: vv for kk, vv in v.items() if kk in ("outcome", "exception", "message")}
                          for k, v in record["checkers"].items()}, indent=1))
        return 0 if record["all_refused"] else 1
    return compare(args)


if __name__ == "__main__":
    sys.exit(main())
