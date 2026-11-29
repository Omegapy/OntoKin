"""C273 exposure manifest: trial-facing material apart from answers (TASK-030, REQ-023).

    .venv/bin/python -I -B docs/engineering/localized-repair-c273/harness/exposure.py \
        --work ../OntoKin-local/c273/exposure/NEW --out docs/engineering/localized-repair-c273/EXPOSURE-MANIFEST.json

For each route and case it lists the files a trial workspace would hold and, separately, what it
must not hold: endpoints, expected outputs, controls, the reader, the checker and the evidence.
The OntoKin route's lists are taken from C253's frozen corpus and its exposure rules, which are
cited, not restated differently. The Blender route's come from its route manifest. It then copies
one starting state of each route into an empty directory with only its listed files and builds
it with its listed command, and searches each Blender trial-facing set for a worked solution of
another case. Standard library only; it computes no expected value.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
SCOPE = HERE.parent
ROOT = SCOPE.parents[2]
sys.path.insert(0, str(HERE))
import blender_env  # noqa: E402
import client  # noqa: E402
import route as route_module  # noqa: E402
import staging  # noqa: E402

CORPUS = ROOT / "docs/engineering/localized-repair-c253/corpus.json"
NEVER = {
    "expected outputs and checker": ["docs/engineering/localized-repair-c255/", "docs/language-design/construction-v0.1/01-keyed-rack/expected.json"],
    "readers, scoring and controls": ["docs/engineering/localized-repair-c272/", "docs/engineering/localized-repair-c273/checks/",
                                      "docs/engineering/localized-repair-c273/harness/", "docs/engineering/localized-repair-c256/"],
    "historical proof and evidence": ["docs/engineering/semantic-export-c210/evidence/proof/proof.json",
                                      "docs/engineering/semantic-export-c210/CONTRACT.md",
                                      "docs/engineering/localized-repair-c272/evidence/", "docs/engineering/localized-repair-c273/evidence/"],
    "protocol internals": ["docs/engineering/localized-repair-c253/SCORING.md", "docs/engineering/localized-repair-c253/corpus.json",
                           "docs/engineering/localized-repair-c253/RUN-PLAN.json"],
}


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def ontokin_part(corpus: dict) -> dict:
    files = corpus["files"]
    cases = {}
    for task in corpus["tasks"]:
        trial = [files[task["startEntry"]]["path"], files["hinges"]["path"]]
        answers = [files[task[k]]["path"] for k in ("existingTargetEntry", "existingTargetBundle", "existingCandidateEntry")
                   if k in task]
        cases[task["id"]] = {
            "trialWorkspace": [{"path": p, "sha256": next(r["sha256"] for r in files.values() if r["path"] == p)} for p in trial],
            "buildCommand": "C272's runner and rebuild entry (Agent/0.2 service; construction-0.1 source with the pinned example.hinges library)",
            "mustNotHold": sorted(set(answers) | {files[k]["path"] for k in corpus["exposure"]["excludedFromTaskWorkspace"] if k in files}),
        }
    return {"source": "docs/engineering/localized-repair-c253/corpus.json, its tasks and exposure rules (cited, unchanged)",
            "restriction": corpus["exposure"]["restriction"], "contaminationLimit": corpus["exposure"]["contaminationLimit"],
            "cases": cases}


def blender_part(manifest: dict) -> dict:
    states = manifest["states"]
    base = "docs/engineering/localized-repair-c273/blender_route/"
    cases = {}
    for case_id, case in manifest["cases"].items():
        start = states[case["start"]]
        trial = [base + p for p in sorted(manifest["shared"])] + [base + start]
        # Every entry variant other than the case's own start: its endpoint or candidate and the others.
        answers = [base + p for name, p in states.items() if name != case["start"]]
        cases[case_id] = {
            "trialWorkspace": [{"path": p, "sha256": manifest["files"][p[len(base):]]["sha256"], "asInClosure": "assembly.py" if p == base + start else p[len(base):]}
                               for p in trial],
            "buildCommand": "BLENDER --background --factory-startup --offline-mode --disable-autoexec --python-exit-code 1 --python-expr \"import sys; sys.dont_write_bytecode = True\" --python route/build.py -- --entry assembly.py --out OUTPUT_DIR",
            "rebuildCommand": "the same command on the accepted closure in a new empty workspace (harness/rebuild.py)",
            "tools": "the Blender 4.3.2 executable of evidence/BLENDER-DEPENDENCY.json, outside the workspace",
            "mustNotHold": sorted(set(answers)) + [base + "tests/", base + "MANIFEST.json", base + "README.md"],
        }
    return {"source": "docs/engineering/localized-repair-c273/blender_route/MANIFEST.json", "cases": cases}


def solution_search(manifest: dict, route_dir: Path) -> dict:
    """Does a case's trial-facing set hold another case's candidate entry or a file equal to its own answer?"""
    found = {}
    for case_id, case in manifest["cases"].items():
        trial = {p: (route_dir / p).read_bytes() for p in manifest["shared"]}
        trial["assembly.py"] = (route_dir / manifest["states"][case["start"]]).read_bytes()
        own_answer = (route_dir / manifest["states"][case["candidate"]]).read_bytes()
        hits = [p for p, b in trial.items() if b == own_answer]
        replacement = case["patch"]["replacement"].encode()
        literal_hits = [p for p, b in trial.items() if p != "assembly.py" and replacement in b]
        found[case_id] = {"filesEqualToOwnAnswer": hits, "sharedFilesHoldingTheEditedLiteral": literal_hits,
                          "workedSolution": bool(hits)}
    return found


def build_check(route_dir: Path, manifest: dict, work: Path, blender: Path) -> dict:
    """Copy one Blender starting state into an empty directory with only its listed files and build it."""
    closure = client.closure_for(route_dir, manifest, manifest["cases"]["V1"]["start"])
    workspace = work / "blender-start"
    staging.write_tree(workspace, closure)
    result = route_module.BlenderRoute(blender).build(workspace, work / "blender-output", work / "scratch")
    return {"route": "blender-python", "case": "V1 start", "listedFiles": sorted(closure),
            "workspaceListing": staging.listing(workspace), "status": result.status,
            "artifact": {n: sha(b) for n, b in result.artifacts.items()}, "invocation": result.invocation}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--work", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--blender", type=Path, default=blender_env.default_blender())
    parser.add_argument("--ontokin-build-record", type=Path, default=None,
                        help="the OntoKin start build check, a JSON file written by the package run")
    args = parser.parse_args()
    work = args.work.resolve()
    work.mkdir(parents=True, exist_ok=True)
    if any(work.iterdir()):
        raise SystemExit("--work must be new or empty")
    corpus = json.loads(CORPUS.read_text(encoding="utf-8"))
    route_dir = SCOPE / "blender_route"
    manifest, raw = client.load_manifest(route_dir)
    client.verify_route(route_dir, manifest)
    record = {
        "schema": "ontokin.c273.exposure-manifest/1",
        "revision": subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.strip(),
        "routeManifestSha256": sha(raw),
        "public": "The repository is public and the keyed-rack family has appeared in demonstrations and source. This separation limits direct leakage into a trial workspace only; it cannot establish absence from model training or prior exposure.",
        "neverInATrialWorkspace": NEVER,
        "routes": {"ontokin": ontokin_part(corpus), "blender-python": blender_part(manifest)},
        "checks": {"blenderStartBuiltFromListedFilesOnly": build_check(route_dir, manifest, work, args.blender),
                   "blenderWorkedSolutionSearch": solution_search(manifest, route_dir),
                   "ontokinStartBuiltFromListedFilesOnly": json.loads(args.ontokin_build_record.read_text()) if args.ontokin_build_record else
                   "C272's rebuild in an empty workspace holding only main.ok, hinges.ok and the rebuild entry, run by the package for each OntoKin case (see the package's RESULTS.json)"},
    }
    args.out.write_text(json.dumps(record, indent=1) + "\n", encoding="utf-8")
    ok = record["checks"]["blenderStartBuiltFromListedFilesOnly"]["status"] == "built" and not any(
        v["workedSolution"] for v in record["checks"]["blenderWorkedSolutionSearch"].values())
    print(json.dumps({"built": record["checks"]["blenderStartBuiltFromListedFilesOnly"]["status"], "no_worked_solution": ok}))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
