"""Write the route admission record from a package run (TASK-028, REQ-021).

    .venv/bin/python -I -B docs/engineering/localized-repair-c273/harness/admission.py \
        --run ../OntoKin-local/c273/package/RUN --out docs/engineering/localized-repair-c273/ADMISSION.json \
        [--reviewed-revision SHA]

The record names the run's revision and, once the independent review has inspected a candidate,
that reviewed revision. It states the comparison that carries the run's results to the reviewed
revision: ``git diff --name-only RUN REVIEWED`` over every input the package executes lists no
file. Without ``--reviewed-revision`` the comparison is made with HEAD and the reviewed revision
is null, to be completed after the review. The Blender identity is the one the run measured
(RESULTS.json ``blenderIdentity``), and every committed input is read from the run's revision.

A route is recorded as admitted only when every case, check, rebuild and control that C273's
requirements ask of it passed in that run. The record fills, beside the frozen run plan and
without editing it, the route-level bindings that the plan leaves null: each route's starting
sources, the identity of its tools and dependency closure, and the identity of its artifact
reader. Model, task-sheet and reference-pack bindings stay null and are named as open.
Standard library only.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent
SCOPE = HERE.parent
ROOT = SCOPE.parents[2]
RUN_PLAN = ROOT / "docs/engineering/localized-repair-c253/RUN-PLAN.json"
RUN_PLAN_SHA256 = "f0338df8f33d4a9c58aa9b41d03c22260f22a0820b3e17ac834e65059d74d86b"
CASES = ("V1", "V2", "N1")


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def blob(revision: str, path: str) -> str:
    raw = subprocess.run(["git", "cat-file", "blob", f"{revision}:{path}"], cwd=ROOT, check=True, capture_output=True).stdout
    return hashlib.sha256(raw).hexdigest()


EXECUTED_PATHS = ["ontokin", "tools", "pyproject.toml", "docs/engineering/semantic-export-c210/evidence/proof",
                  "docs/language-design/construction-v0.1/01-keyed-rack",
                  "docs/engineering/localized-repair-c273/blender_route", "docs/engineering/localized-repair-c273/checks",
                  "docs/engineering/localized-repair-c273/harness", "docs/engineering/localized-repair-c273/evidence/BLENDER-DEPENDENCY.json"]
NOT_RUN_BY_THE_PACKAGE = {f"docs/engineering/localized-repair-c273/harness/{name}" for name in (
    "admission.py", "publish_evidence.py", "exposure.py", "compare_runs.py", "exporter_probe.py",
    "exporter_probe_report.py", "blender_identity_probe.py", "validate_glb.mjs", "test_harness.py")}


def executed_paths() -> list[str]:
    """The committed inputs that a package run executes or reads, C253 to C272's directories included."""
    earlier = sorted(p.relative_to(ROOT).as_posix() for p in (ROOT / "docs/engineering").glob("localized-repair-c2*")
                     if p.is_dir() and p.name != "localized-repair-c273")
    return EXECUTED_PATHS + earlier


def not_run(path: str) -> bool:
    checks = "docs/engineering/localized-repair-c273/checks/"
    return path in NOT_RUN_BY_THE_PACKAGE or (path.startswith(checks) and (
        Path(path).name.startswith("test_") or Path(path).name in ("README.md", "EXTENSION-CONTRACT.md")
        or path.startswith(checks + "results/")))


def executed_differences(a: str, b: str) -> list[str]:
    names = subprocess.run(["git", "diff", "--name-only", a, b, "--", *executed_paths()], cwd=ROOT, check=True,
                           capture_output=True, text=True).stdout.split()
    return [n for n in names if not not_run(n)]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--run", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--reviewed-revision", help="the candidate commit that the independent review inspected")
    args = parser.parse_args()
    run = args.run.resolve()
    results = json.loads((run / "RESULTS.json").read_text(encoding="utf-8"))
    revision = results["revision"]
    corpus = json.loads((ROOT / "docs/engineering/localized-repair-c253/corpus.json").read_text(encoding="utf-8"))
    files = corpus["files"]
    ontokin, blender = results["routes"]["ontokin"], results["routes"]["blender-python"]
    manifest_path = "docs/engineering/localized-repair-c273/blender_route/MANIFEST.json"
    manifest = json.loads(subprocess.run(["git", "cat-file", "blob", f"{revision}:{manifest_path}"], cwd=ROOT, check=True,
                                         capture_output=True).stdout)
    identity = results.get("blenderIdentity") or {}
    if not identity.get("equal"):
        raise SystemExit("the run did not measure a Blender identity equal to its record")
    compared = args.reviewed_revision or subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, check=True,
                                                         capture_output=True, text=True).stdout.strip()
    differences = executed_differences(revision, compared)
    if args.reviewed_revision and differences:
        raise SystemExit(f"the reviewed revision's executed inputs differ from the run's: {differences}")
    ontokin_rebuild = json.loads((run / "ontokin" / "RESULTS.json").read_text(encoding="utf-8")).get("rebuild_environment", {})

    ontokin_admitted = bool(ontokin["passed"]) and all((ontokin["cases"][c] or {}).get("passed") for c in CASES)
    blender_admitted = bool(blender["passed"]) and all(blender["cases"][c]["passed"] for c in CASES) \
        and blender["protocolPassed"] and blender["controls"].get("endToEndPassed") and blender["controls"].get("readerPassed")

    def ontokin_start(case: str) -> dict:
        task = next(t for t in corpus["tasks"] if t["id"] == case)
        return {"main.ok": {"path": files[task["startEntry"]]["path"], "sha256": files[task["startEntry"]]["sha256"]},
                "hinges.ok": {"path": files["hinges"]["path"], "sha256": files["hinges"]["sha256"]}}

    def blender_start(case: str) -> dict:
        state = manifest["states"][manifest["cases"][case]["start"]]
        return {"entry": {"path": "blender_route/" + state, "sha256": manifest["files"][state]["sha256"]},
                "sourceRevision": blender["cases"][case]["identities"]["start"]}

    readers = {
        "ontokin": {p: blob(revision, p) for p in ("docs/engineering/localized-repair-c255/oracle.py",
                                                    "docs/engineering/localized-repair-c256/reader.py",
                                                    "docs/engineering/localized-repair-c272/observe.py",
                                                    "docs/engineering/localized-repair-c272/semantic_observe.py",
                                                    "docs/engineering/localized-repair-c272/score.py")},
        "blender_python": {p: blob(revision, p) for p in ("docs/engineering/localized-repair-c255/oracle.py",
                                                           "docs/engineering/localized-repair-c273/checks/glb_reader.py",
                                                           "docs/engineering/localized-repair-c273/checks/score_route.py",
                                                           "docs/engineering/localized-repair-c273/checks/route_extension.py",
                                                           "docs/engineering/localized-repair-c273/checks/judge.py",
                                                           "docs/engineering/localized-repair-c273/checks/c255.py")},
    }
    record = {
        "schema": "ontokin.c273.route-admission/1",
        "revision": revision, "tree": results["tree"], "contractVersion": results["contractVersion"],
        "executor": results["executor"], "client": results["client"],
        "scope": ("Admits routes for the scripted qualification of C253's three cases V1, V2 and N1 of the one public, "
                  "previously used keyed-rack family, on this host, by a scripted client without a model. It admits no route "
                  "for a trial: the execution of the frozen run plan stays blocked by the requirements in "
                  "REMAINING-TRIAL-REQUIREMENTS.md, and the plan's model, task-sheet and reference-pack bindings stay null."),
        "runRevision": revision,
        "reviewedRevision": args.reviewed_revision,
        "reviewedRevisionNote": (None if args.reviewed_revision else
                                 "null until the independent review has inspected a candidate; the record is then completed with that commit"),
        "executedInputs": {"paths": executed_paths(),
                           "notRunByThePackage": sorted(NOT_RUN_BY_THE_PACKAGE) + ["checks/: test_*.py, README.md, EXTENSION-CONTRACT.md, results/"],
                           "comparedWith": compared, "command": f"git diff --name-only {revision} {compared} -- <paths>",
                           "differences": differences, "equal": not differences},
        "runPlan": {"path": "docs/engineering/localized-repair-c253/RUN-PLAN.json", "sha256": sha(RUN_PLAN),
                    "unchanged": sha(RUN_PLAN) == RUN_PLAN_SHA256, "edited": False},
        "routes": {
            "ontokin": {
                "admitted": ontokin_admitted,
                "basis": "C272's unchanged qualify.py in this package run: V1, V2 and N1 passed with every check, rebuild and C272's 24 controls",
                "cases": {c: {"passed": (ontokin["cases"][c] or {}).get("passed"), "largestErrors": (ontokin["cases"][c] or {}).get("largest_errors")} for c in CASES},
                "equivalentStartingSourceSha256": {c: ontokin_start(c) for c in CASES},
                "programRevisions": {c: ((ontokin["cases"][c] or {}).get("identities") or {}).get("start_program") for c in CASES},
                "toolsAndDependencyClosure": {"product": f"the OntoKin package at {revision}, built as a wheel from the committed revision and installed alone for the rebuild (C272)",
                                              "rebuildEnvironment": ontokin_rebuild, "interpreter": results["executor"],
                                              "wheelNote": "The wheel's digest is specific to the run's revision: its build embeds the commit's time, so the same product builds another wheel digest at another revision."},
                "artifactReaderIdentity": readers["ontokin"],
                "rebuildRule": "byte identity (C272)",
            },
            "blender_python": {
                "admitted": blender_admitted,
                "basis": "this package run: V1, V2 and N1 passed the case judgment of contract 4.1, each rebuild byte-identical, the protocol exercise, the reader's corruption controls and the end-to-end controls",
                "cases": {c: {"passed": blender["cases"][c]["passed"], "decision": blender["cases"][c]["decision"],
                              "mechanism": blender["cases"][c]["mechanism"]} for c in CASES},
                "equivalentStartingSourceSha256": {c: blender_start(c) for c in CASES},
                "routeManifest": {"path": manifest_path, "sha256": blob(revision, manifest_path)},
                "toolsAndDependencyClosure": {"blender": {"observedByTheRun": identity["observed"], "observedUtc": identity["observedUtc"],
                                                          "executable": identity.get("executable"), "method": identity["method"],
                                                          "equalToRecord": identity["equal"],
                                                          "exporterVersion": results["tools"]["blender"]["exporterVersion"],
                                                          "python": results["tools"]["blender"]["python"],
                                                          "exporterVersionAndPythonBasis": "inside the bundle whose manifest the run measured equal to the record"},
                                              "dependencyRecord": {"path": "docs/engineering/localized-repair-c273/evidence/BLENDER-DEPENDENCY.json",
                                                                   "sha256": blob(revision, "docs/engineering/localized-repair-c273/evidence/BLENDER-DEPENDENCY.json")},
                                              "exporterSettings": "contract section 3.3",
                                              "routeSource": {p: manifest["files"][p]["sha256"] for p in manifest["shared"]}},
                "artifactReaderIdentity": readers["blender_python"],
                "rebuildRule": "byte identity (contract section 3.6, DEC-009)",
            },
        },
        "openBindings": {
            "model": "every field of RUN-PLAN.json's model section stays null: no model snapshot, provider, settings or usage semantics is selected or verified",
            "neutralTaskSheetSha256": "null: no neutral task sheet exists",
            "syntaxReferencePackSha256": "null for both routes: no reference pack exists",
            "openusd_native": "unavailable and unqualified; its fields stay null",
        },
    }
    args.out.write_text(json.dumps(record, indent=1) + "\n", encoding="utf-8")
    print(json.dumps({"ontokin": ontokin_admitted, "blender_python": blender_admitted, "revision": revision[:8],
                      "runPlanUnchanged": record["runPlan"]["unchanged"]}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
