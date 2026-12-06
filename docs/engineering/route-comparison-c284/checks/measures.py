"""The limits measured during preparation (C284, TASK-019; REQ-016).

    TMPDIR=... .venv/bin/python -B docs/engineering/route-comparison-c284/checks/measures.py \
        --references ../OntoKin-local/c284/references-1 --work NEW_DIR \
        --record docs/engineering/route-comparison-c284/evidence/MEASURES.json

**The OntoKin route.** Each task's reference requests, as REFERENCES.json records them, are carried out again in a new
store through C283's counting client (``stage3-geometry-repair-c283/checks/configurations.py``'s ``Client``, imported
unchanged): the concise interface in process, with C279's unchanged counting harness on its transport, so that every
service request behind each call is counted, the edit's export included. Each request's operations and time stand
beside 100,000 operations and 30,000 ms. Each accepted revision's row RS (``configurations.resources``: tessellation
units, triangles per scene and per geometry, mesh memory and GLB bytes) stands beside the product's limits. The
replay's final GLB is compared with the reference run's. This is a second execution of each task's scripted
reference, the scored variants' included: no model takes part, and nothing is developed from it.

**The Blender/Python route.** Each reference request's time, from REFERENCES.json, beside the server's bound for that
tool (``routes/blender/serve.py``: 60 s for a build or a submit, 30 s for another tool).

**The car.** C283's narrow margins measured again: its construction and its line of exercises
(``readiness_sequence.build_start`` and ``build_line``, imported unchanged), with the largest counted request beside
98,868 operations and the largest geometry's triangles beside 193,140 (the cabin), each at every revision of the line.

**The limits.** The product's limits read from ``ontokin.parametric`` and the ordinary ceiling, and ``git diff`` of
``ontokin/`` against the base revision.
"""
from __future__ import annotations

import argparse
import contextlib
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
SCOPE = HERE.parent
sys.path.insert(0, str(SCOPE / "runner"))
import run_attempt as R  # noqa: E402

C283_CHECKS = R.C283 / "checks"
sys.path.insert(0, str(C283_CHECKS))
import configurations as C  # noqa: E402  (C283's, unchanged)
import readiness_sequence as RSQ  # noqa: E402  (C283's, unchanged)

BASE = "6baa9228"
CEILING = {"max_operations": 100_000, "max_elapsed_ms": 30_000}
C283_MARGINS = {"largest_request_operations": 98_868, "cabin_triangles": 193_140}
SERVE_BOUNDS = R.load("c284_blender_serve_measures", R.BLENDER_ROUTE / "serve.py")


@contextlib.contextmanager
def project(name: str):
    """C283's client names its project by a module constant; the routes' project is ``design``, the car's ``car``."""
    before = C.PROJECT
    C.PROJECT = name
    try:
        yield
    finally:
        C.PROJECT = before


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def rs(store: Path, client, revision: str) -> dict:
    glb, _ = client.ui.glb_bytes(revision, timeout=C.CALL_TIMEOUT_S)
    document = json.loads(glb[20:20 + int.from_bytes(glb[12:16], "little")])
    if not any("mesh" in n for n in document.get("nodes", [])):
        return {"revision": revision, "glb_sha256": sha(glb), "not_applicable": "the revision holds no part, so no mesh"}
    out = C.resources(C.stored_bundle(store, revision), glb)
    return {"revision": revision, "glb_sha256": sha(glb), **out}


def action_row(action: dict) -> dict:
    return {"label": action["label"], "operation": action["operation"], "outcome": action.get("outcome"),
            "requests": [{k: r[k] for k in ("operation", "status", "operations_total", "elapsed_s")} for r in action["requests"]],
            "largest_request_operations": action["largest_request_operations"],
            "largest_request_elapsed_ms": action["largest_request_elapsed_ms"], "within_ceiling": action["within_ceiling"]}


def ontokin_task(row: dict, work: Path) -> dict:
    from ontokin.authoring.interface import source_profile
    inputs = R.verify_inputs("ontokin", row["task"])
    bundle = json.loads((R.ROOT / inputs["start"]["file"]).read_text(encoding="utf-8"))
    profile = source_profile(bundle["entry"]["source"])
    assert profile == "parametric-0.1", profile
    store = work / row["task"] / "store"
    with project(R.SERVER):
        client = C.Client(store, work / row["task"] / "outputs", bundle)
        try:
            revisions = [client.accepted()]
            for n, request in enumerate(r for r in row["requests"] if r["tool"] != "state"):
                args = {k: v for k, v in request["arguments"].items() if k not in ("request_id", "expected_revision")}
                result = client.act(f"{request['tool']}-{n + 1}", request["tool"], args)
                if "error" in result:
                    raise RuntimeError(f"{row['task']}: {request['tool']} {n + 1} answered an error: {json.dumps(result)[:400]}")
                if result.get("outcome") == "accepted":
                    revisions.append(client.accepted())
            states = [rs(store, client, revision) for revision in revisions]
        finally:
            client.close()
    actions = [action_row(a) for a in client.actions]
    reference_final = row["states"][-1]["glb_sha256"].removeprefix("sha256:") if row["states"] else None
    return {"task": row["task"], "set": row["set"], "kind": row["kind"], "profile": profile, "actions": actions,
            "largest_request_operations": max(a["largest_request_operations"] for a in actions),
            "largest_request_elapsed_ms": max(a["largest_request_elapsed_ms"] for a in actions),
            "within_ceiling": all(a["within_ceiling"] for a in actions),
            "accepted_revisions": len(revisions), "rs": states,
            "rs_within_limits": all(s.get("within_limits", True) for s in states),
            "final_glb_equals_reference_run": states[-1]["glb_sha256"] == reference_final}


def blender_task(row: dict) -> dict:
    calls = []
    for request in row["requests"]:
        bound = SERVE_BOUNDS.BOUNDS_S.get(request["tool"], SERVE_BOUNDS.OTHER_BOUND_S)
        calls.append({"tool": request["tool"], "outcome": request["outcome"], "elapsed_s": request["elapsed_s"],
                      "bound_s": bound, "within_bound": request["elapsed_s"] <= bound})
    builds = [c for c in calls if c["tool"] in ("build", "submit")]
    return {"task": row["task"], "set": row["set"], "kind": row["kind"], "calls": calls,
            "largest_build_or_submit_s": max((c["elapsed_s"] for c in builds), default=None),
            "largest_call_s": max(c["elapsed_s"] for c in calls), "within_bounds": all(c["within_bound"] for c in calls)}


def car(work: Path) -> dict:
    with project("car"):
        start = RSQ.build_start(work)
        line = RSQ.build_line(work, start)
        store = Path(start["store"])
        client = C.Client(store, work / "line" / "outputs-line")
        try:
            revisions = {"start": start["start"], **{k: v for k, v in line["revisions"].items() if k != "start"}}
            states = {name: rs(store, client, revision) for name, revision in revisions.items()}
        finally:
            client.close()
    actions = [action_row(a) for a in start["actions"] + line["actions"]]
    largest = max(actions, key=lambda a: a["largest_request_operations"])
    slowest = max(actions, key=lambda a: a["largest_request_elapsed_ms"])
    geometry = max(states.items(), key=lambda kv: kv[1]["largest_geometry_triangles"])
    return {"how": "C283's readiness_sequence.build_start and build_line, unchanged, with C283's counting client",
            "actions": len(actions),
            "largest_request": {"label": largest["label"], "operation": largest["operation"],
                                "arguments": next((a.get("arguments") for a in start["actions"] + line["actions"]
                                                   if a["label"] == largest["label"] and a["largest_request_operations"] == largest["largest_request_operations"]), None),
                                "operations": largest["largest_request_operations"], "c283": C283_MARGINS["largest_request_operations"],
                                "ceiling": CEILING["max_operations"],
                                "margin": CEILING["max_operations"] - largest["largest_request_operations"]},
            "slowest_request": {"label": slowest["label"], "elapsed_ms": slowest["largest_request_elapsed_ms"],
                                "ceiling_ms": CEILING["max_elapsed_ms"]},
            "largest_geometry": {"revision": geometry[0], "geometry": geometry[1]["largest_geometry"],
                                 "triangles": geometry[1]["largest_geometry_triangles"], "c283": C283_MARGINS["cabin_triangles"],
                                 "limit": geometry[1]["triangles_per_geometry_limit"],
                                 "margin": geometry[1]["triangles_per_geometry_limit"] - geometry[1]["largest_geometry_triangles"]},
            "rs": {name: {k: s.get(k) for k in ("tessellation_units", "triangles_scene", "largest_geometry",
                                                "largest_geometry_triangles", "mesh_memory_bytes", "glb_bytes", "within_limits")}
                   for name, s in states.items()},
            "within_ceiling": all(a["within_ceiling"] for a in actions),
            "rs_within_limits": all(s["within_limits"] for s in states.values()),
            "refusals": line["refusals"]}


def limits() -> dict:
    import ontokin.parametric as P
    names = ("MAX_TESSELLATION_UNITS", "MAX_TRIANGLES_PER_SCENE", "MAX_TRIANGLES_PER_GEOMETRY", "MAX_TESSELLATION_MEMORY_BYTES",
             "MAX_GLB_BYTES")
    diff = subprocess.run(["git", "diff", "--stat", BASE, "--", "ontokin/"], cwd=R.ROOT, capture_output=True, text=True).stdout
    return {"product": {n: getattr(P, n) for n in names}, "ordinary_ceiling": CEILING,
            "c283_ceiling_constant": C.CEILING, "blender_server_bounds_s": {**SERVE_BOUNDS.BOUNDS_S, "other": SERVE_BOUNDS.OTHER_BOUND_S},
            "git_diff_ontokin_against_base": {"base": BASE, "stat": diff.strip(), "unchanged": diff.strip() == ""}}


def largest(rows: list, key: str):
    best = max(rows, key=lambda r: r[key] or 0)
    return {"task": best["task"], key: best[key]}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--references", type=Path, required=True, help="the reference run's --out directory")
    parser.add_argument("--work", type=Path, required=True, help="a new directory outside every checkout")
    parser.add_argument("--record", type=Path, required=True)
    parser.add_argument("--skip-car", action="store_true", help="a development run: the routes only")
    parser.add_argument("--set", choices=("practice", "all"), default="all",
                        help="a development run uses the practice tasks only: no scored variant is executed again")
    args = parser.parse_args(argv)
    work = args.work.resolve()
    if work.exists() or not R.outside(work):
        raise SystemExit("the work directory must be new and lie outside the checkout")
    work.mkdir(parents=True)
    references = json.loads((args.references / "REFERENCES.json").read_text(encoding="utf-8"))
    if args.set == "practice":
        references["rows"] = [r for r in references["rows"] if r["set"] == "practice"]
    started = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    ontokin = []
    for row in (r for r in references["rows"] if r["route"] == "ontokin"):
        ontokin.append(ontokin_task(row, work / "ontokin"))
        o = ontokin[-1]
        print(json.dumps({k: o[k] for k in ("task", "largest_request_operations", "largest_request_elapsed_ms", "within_ceiling",
                                            "rs_within_limits", "final_glb_equals_reference_run")}), flush=True)
    blender = [blender_task(r) for r in references["rows"] if r["route"] == "blender"]
    car_record = None if args.skip_car else car(work / "car")
    rs_rows = [dict(s, task=o["task"]) for o in ontokin for s in o["rs"] if "tessellation_units" in s]
    record = {"schema": "ontokin.c284.measures/1", "task": "TASK-019", "requirements": ["REQ-016"],
              "code_revision": subprocess.run(["git", "rev-parse", "HEAD"], cwd=R.ROOT, capture_output=True, text=True).stdout.strip(),
              "uncommitted_at_run": subprocess.run(["git", "status", "--porcelain", "--", str(SCOPE)], cwd=R.ROOT,
                                                   capture_output=True, text=True).stdout.splitlines(),
              "started_utc": started, "ended_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
              "references_record_sha256": sha((args.references / "REFERENCES.json").read_bytes()),
              "references_code_revision": references["code_revision"],
              "counting_client": "docs/engineering/stage3-geometry-repair-c283/checks/configurations.py (Client, resources), unchanged; "
                                 "C279's measure_edit.py harness, unchanged",
              "limits": limits(),
              "ontokin": {"tasks": ontokin,
                          "largest_request_operations": largest(ontokin, "largest_request_operations"),
                          "largest_request_elapsed_ms": largest(ontokin, "largest_request_elapsed_ms"),
                          "largest_tessellation_units": max(({"task": r["task"], "units": r["tessellation_units"]} for r in rs_rows),
                                                            key=lambda x: x["units"]),
                          "largest_geometry_triangles": max(({"task": r["task"], "triangles": r["largest_geometry_triangles"],
                                                              "geometry": r["largest_geometry"]} for r in rs_rows), key=lambda x: x["triangles"]),
                          "largest_glb_bytes": max(({"task": r["task"], "bytes": r["glb_bytes"]} for r in rs_rows), key=lambda x: x["bytes"]),
                          "all_within_ceiling": all(o["within_ceiling"] for o in ontokin),
                          "all_rs_within_limits": all(o["rs_within_limits"] for o in ontokin),
                          "all_final_glbs_equal_reference_run": all(o["final_glb_equals_reference_run"] for o in ontokin)},
              "blender": {"tasks": blender, "largest_build_or_submit_s": largest(blender, "largest_build_or_submit_s"),
                          "largest_call_s": largest(blender, "largest_call_s"),
                          "all_within_bounds": all(b["within_bounds"] for b in blender)},
              "car": car_record}
    record["passed"] = (record["ontokin"]["all_within_ceiling"] and record["ontokin"]["all_rs_within_limits"]
                        and record["blender"]["all_within_bounds"] and record["limits"]["git_diff_ontokin_against_base"]["unchanged"]
                        and (car_record is None or (car_record["within_ceiling"] and car_record["rs_within_limits"])))
    text = json.dumps(record, indent=1, ensure_ascii=False) + "\n"
    for old, new in sorted({str(work): "<work>", str(args.references.resolve()): "<references>", str(R.ROOT): "<checkout>"}.items(),
                           key=lambda kv: -len(kv[0])):
        text = text.replace(old, new)
    text = R.scrub(text.encode("utf-8")).decode("utf-8")
    (work / "MEASURES.json").write_text(text, encoding="utf-8")
    if not args.skip_car and args.set == "all":
        args.record.write_text(text, encoding="utf-8")
    print(json.dumps({"passed": record["passed"], "ontokin_largest": record["ontokin"]["largest_request_operations"],
                      "car": car_record and {k: car_record[k] for k in ("largest_request", "largest_geometry")}}, indent=1))
    return 0 if record["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
