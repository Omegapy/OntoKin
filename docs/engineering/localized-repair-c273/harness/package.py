"""C273 comparison package: one documented entry that runs both routes at one revision (TASK-026).

    TMPDIR="$(cd "${TMPDIR:-/tmp}" && pwd -P)" .venv/bin/python -I -B \
        docs/engineering/localized-repair-c273/harness/package.py --output-dir ../OntoKin-local/c273/package/NEW

It refuses to run while the product, the frozen inputs or C272's or C273's directories hold
uncommitted changes, verifies the OntoKin route's frozen inputs against the C253 corpus and the
Blender route's files against its manifest, runs the OntoKin route with C272's unchanged
``qualify.py`` and the Blender route with the shared harness, the independent checks and the
controls, and writes ``RESULTS.json`` with ``passed``, ``failed`` or ``not_run`` for each route,
case and check, the revision, the executor and the tool identities. No model is called and no
step is done by hand. Standard library only.
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import platform
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
SCOPE = HERE.parent
ROOT = SCOPE.parents[2]
sys.path.insert(0, str(HERE))
import blender_env  # noqa: E402
import client  # noqa: E402
import controls as e2e  # noqa: E402
import records  # noqa: E402
import rebuild as rebuild_procedure  # noqa: E402
import record_blender_identity  # noqa: E402
import route as route_module  # noqa: E402

CASES = ("V1", "V2", "N1")
WATCHED = ("ontokin", "docs/engineering/localized-repair-c253", "docs/engineering/localized-repair-c255",
           "docs/engineering/localized-repair-c272", "docs/engineering/localized-repair-c273",
           "docs/engineering/semantic-export-c210/evidence/proof", "docs/language-design/construction-v0.1/01-keyed-rack")
DEPENDENCY = SCOPE / "evidence" / "BLENDER-DEPENDENCY.json"
ROUTE_DIR = SCOPE / "blender_route"
CHECKS_DIR = SCOPE / "checks"


def git(*args: str) -> str:
    return subprocess.run(["git", *args], cwd=ROOT, check=True, capture_output=True, text=True).stdout.strip()


def load(name: str, path: Path):
    """Load one of the checking worker's modules from its file."""
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    sys.path.insert(0, str(path.parent))
    spec.loader.exec_module(module)
    return module


def status(value) -> str:
    return "not_run" if value is None else "passed" if value else "failed"


def verify_corpus() -> dict:
    """REQ-002: the OntoKin starting entries, candidate and library against the C253 corpus."""
    corpus = json.loads((ROOT / "docs/engineering/localized-repair-c253/corpus.json").read_text(encoding="utf-8"))
    rows = {}
    for name, row in corpus["files"].items():
        data = (ROOT / row["path"]).read_bytes()
        rows[name] = len(data) == row["bytes"] and hashlib.sha256(data).hexdigest() == row["sha256"]
    return {"files": len(rows), "mismatches": sorted(n for n, ok in rows.items() if not ok)}


def run_ontokin(out: Path) -> dict:
    """The OntoKin route with C272's unchanged command, read from its RESULTS.json."""
    began = time.time()
    proc = subprocess.run([sys.executable, str(ROOT / "docs/engineering/localized-repair-c272/qualify.py"),
                           "--output-dir", str(out)], cwd=ROOT, capture_output=True, text=True)
    (out.parent / "ontokin-qualify.log").write_text(proc.stdout + "\n--- stderr ---\n" + proc.stderr, encoding="utf-8")
    results_path = out / "RESULTS.json"
    if not results_path.is_file():
        return {"exit_status": proc.returncode, "passed": False, "error": "RESULTS.json was not written",
                "seconds": round(time.time() - began, 1)}
    results = json.loads(results_path.read_text(encoding="utf-8"))
    cases = {}
    for case in CASES:
        row = results["cases"].get(case)
        cases[case] = None if row is None else {
            "passed": row["passed"], "checks": row["checks"], "c255_faults": row.get("c255_faults"),
            "failed_properties": len((row.get("properties") or {}).get("failed", [])),
            "properties_total": (row.get("properties") or {}).get("total"),
            "largest_errors": row.get("poses"), "locality": row.get("locality"),
            "identities": row.get("identities")}
    return {"exit_status": proc.returncode, "passed": results["passed"], "revision": results["revision"],
            "executor": results["executor"], "cases": cases, "summary": results["summary"],
            "controls": {"passed": results["summary"]["controls_passed"], "total": results["summary"]["controls_total"],
                         "failed": results["summary"]["controls_failed"]},
            "rebuild_rule": "byte identity (C272)", "seconds": round(time.time() - began, 1)}


def run_blender(out: Path, blender: Path, checks: dict, tools: dict, dependency: dict) -> dict:
    """The Blender route: protocol exercise, the three cases with their checks, and the controls."""
    began = time.time()
    route = route_module.BlenderRoute(blender)
    manifest, manifest_raw = client.load_manifest(ROUTE_DIR)
    result = {"manifestSha256": hashlib.sha256(manifest_raw).hexdigest(), "contractVersion": records.CONTRACT_VERSION,
              "cases": {}, "controls": {}}
    result["protocol"] = client.run_protocol_exercise(ROUTE_DIR, route, out / "protocol")
    protocol_ok = (result["protocol"]["stale"]["reason"] == "stale-parent"
                   and result["protocol"]["failed"]["reason"] == "build-failed"
                   and result["protocol"]["acceptedUnchangedAfterFailure"]
                   and result["protocol"]["retry"]["status"] == "accepted")
    materials = {}
    for case in CASES:
        ran = client.run_case(case, ROUTE_DIR, route, out / "cases" / case, tools)
        auth = ran["authority"]
        glb = auth["retained"]["artifacts"].get("assembly.glb")
        # The case judgment of contract 4.1: from the record and the committed manifest only.
        judgment = checks["judge"].judge_case(auth, manifest, manifest_raw, case, dependency)
        decision_ok = (auth["decision"]["status"] == "rejected" and (auth["decision"]["diagnostic"] or {}).get("mechanism") == "script_unit_validator") \
            if case == "N1" else auth["decision"]["status"] == "accepted"
        case_checks = {
            "decision as required (harness record)": decision_ok,
            "rebuild byte-identical in an empty workspace (harness record)": ran["outcome"]["rebuild"]["result"] == "passed",
            "case judgment (extension, shared checks, provenance join, locality)": judgment["pass"],
        }
        result["cases"][case] = {"passed": all(v is True for v in case_checks.values()),
                                 "checks": {k: status(v) for k, v in case_checks.items()},
                                 "judgmentRows": {r.get("id", str(i)): r.get("outcome") for i, r in enumerate(judgment.get("rows", []))},
                                 "decision": auth["decision"]["status"], "mechanism": (auth["decision"]["diagnostic"] or {}).get("mechanism"),
                                 "routeDiagnostic": auth["decision"]["routeDiagnostic"],
                                 "largestErrors": judgment.get("largestErrors"), "locality": judgment.get("locality"),
                                 "faults": judgment.get("faults"),
                                 "identities": {"start": auth["start"]["sourceRevision"], "retained": auth["retained"]["sourceRevision"],
                                                "retainedArtifactSha256": hashlib.sha256(glb).hexdigest() if glb else None,
                                                "candidate": auth["decision"]["candidateId"]}}
        (out / "cases" / case / "judgment.json").write_text(json.dumps(judgment, indent=1, default=str) + "\n", encoding="utf-8")
        materials[case] = {"authority": auth, "manifest": manifest, "glb": glb}
    judge = checks["judge"]
    v1 = materials["V1"]["glb"]
    controls = {}
    if all(materials[c]["glb"] for c in ("V1", "V2", "N1")):
        reader = checks["controls"].run_controls(v1, "V1", "final", materials["V1"]["authority"]["retained"]["sourceRevision"])
        controls["reader"] = reader
        clean = {c: e2e._verdict(judge, materials[c]["authority"], manifest, manifest_raw, c, dependency) for c in CASES}
        rows = e2e.record_controls(judge, materials, manifest, manifest_raw, dependency)
        rows.append(e2e.undeclared_rebuild_control(judge, materials, manifest, manifest_raw, dependency, route, out / "controls"))
        rows += e2e.build_controls(judge, ROUTE_DIR, route, out / "controls" / "build", tools, manifest, manifest_raw, dependency, clean)
        e2e.write(rows, out / "controls" / "end-to-end.json")
        controls["endToEnd"] = [{k: r[k] for k in ("id", "kind", "label", "passed")} for r in rows]
        controls["endToEndPassed"] = all(r["passed"] for r in rows)
        controls["readerPassed"] = bool(reader.get("allControlsPassed"))
    else:
        controls = {"reader": "not_run: a case delivered no GLB", "endToEnd": "not_run: a case delivered no GLB"}
    result["controls"] = controls
    result["protocolPassed"] = protocol_ok
    result["passed"] = (protocol_ok and all(c["passed"] for c in result["cases"].values())
                        and controls.get("endToEndPassed") is True and controls.get("readerPassed") is True)
    result["seconds"] = round(time.time() - began, 1)
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--blender", type=Path, default=blender_env.default_blender())
    args = parser.parse_args()
    out = args.output_dir.resolve()
    if rebuild_procedure.inside(out, rebuild_procedure.checkout_roots()):
        parser.error("the output directory must lie outside every checkout")
    if out.exists() and any(out.iterdir()):
        parser.error("the output directory must be new or empty")
    dirty = git("status", "--porcelain", "--", *WATCHED)
    if dirty:
        parser.error("commit the product, the frozen inputs and C272's and C273's directories first:\n" + dirty)
    out.mkdir(parents=True, exist_ok=True)
    began = time.time()
    corpus = verify_corpus()
    manifest, _ = client.load_manifest(ROUTE_DIR)
    client.verify_route(ROUTE_DIR, manifest)
    if corpus["mismatches"]:
        parser.error(f"the OntoKin route's frozen inputs differ from the C253 corpus: {corpus['mismatches']}")
    dependency = json.loads(DEPENDENCY.read_text(encoding="utf-8"))
    # The Blender identity is measured now, not copied: the run stops when the executable it would
    # use (the default or a --blender override) differs from evidence/BLENDER-DEPENDENCY.json.
    identity = record_blender_identity.observe(args.blender, dependency, out / "blender-identity")
    identity["executable"] = ("the recorded executable beside the clone" if args.blender.resolve() == blender_env.default_blender().resolve()
                              else "an executable given with --blender")
    if not identity["equal"]:
        stopped = {"schema": "ontokin.c273.package-results/1", "revision": git("rev-parse", "HEAD"), "passed": False,
                   "stopped": "the Blender executable differs from evidence/BLENDER-DEPENDENCY.json; no case was run",
                   "blenderIdentity": identity, "routes": {}}
        (out / "RESULTS.json").write_text(json.dumps(stopped, indent=1) + "\n", encoding="utf-8")
        print(json.dumps({"passed": False, "stopped": stopped["stopped"], "mismatches": identity["mismatches"]}))
        return 2
    tools = records.tools_record(DEPENDENCY)
    checks = {"judge": load("c273_judge", CHECKS_DIR / "judge.py"),
              "controls": load("c273_corruption_controls", CHECKS_DIR / "corruption_controls.py")}
    results = {"schema": "ontokin.c273.package-results/1",
               "revision": git("rev-parse", "HEAD"), "tree": git("rev-parse", "HEAD^{tree}"),
               "executor": {"python": platform.python_version(), "implementation": platform.python_implementation(),
                            "system": platform.system(), "release": platform.mac_ver()[0] or platform.release(),
                            "machine": platform.machine()},
               "tools": tools, "blenderIdentity": identity, "contractVersion": records.CONTRACT_VERSION,
               "client": "scripted client; no model", "corpusCheck": corpus, "routes": {}}
    results["routes"]["ontokin"] = run_ontokin(out / "ontokin")
    results["routes"]["blender-python"] = run_blender(out / "blender", args.blender, checks, tools, dependency)
    results["passed"] = all(r.get("passed") for r in results["routes"].values())
    results["seconds"] = round(time.time() - began, 1)
    (out / "RESULTS.json").write_text(json.dumps(results, indent=1, default=str) + "\n", encoding="utf-8")
    print(json.dumps({"passed": results["passed"], **{k: v.get("passed") for k, v in results["routes"].items()}}))
    return 0 if results["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
