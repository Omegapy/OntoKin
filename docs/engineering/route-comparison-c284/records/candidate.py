"""The records of the frozen candidate: preservation and the kept outputs (C284, TASK-027; REQ-028, REQ-029).

    .venv/bin/python -I -B docs/engineering/route-comparison-c284/records/candidate.py preservation --regeneration DIR --revision REV --notice ID
    .venv/bin/python -I -B docs/engineering/route-comparison-c284/records/candidate.py outputs --local DIR

``preservation`` writes ``evidence/PRESERVATION.json``: every preserved path (checks/preservation.py's list) compared between
the baseline record (evidence/BASELINE.json, at 3e690bd6), the branch's base 6baa9228, the revision the freeze was
built from and the candidate at HEAD; that nothing under ``ontokin/`` changed and ``pyproject.toml`` keeps
``dependencies = []``; and C283's unchanged regeneration at the candidate (``DIR``) against the baseline's and the
expected GLB and sidecar.

``outputs`` writes ``evidence/OUTPUTS.json``: every entry directly under ``DIR`` (``../OntoKin-local/c284/``) with its size,
its file count and SHA-256 (of a file's bytes; of a directory, the SHA-256 of the sorted lines "<sha256>  <path>"
of its files), the command that wrote it and the branch revision it ran at, and the check that no binary is tracked
by the branch. Commands carry labels in place of machine paths. These records live outside ``checks/`` because
the freeze covers ``checks/``; this script is not frozen and judges nothing of a measured attempt.
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
SCOPE = HERE.parent
ROOT = SCOPE.parents[2]
S = "docs/engineering/route-comparison-c284"
BASE = "6baa9228c3b5e2eb89b5f1f21b4225fea0589866"
EXPECTED = {"glb": "3a2d575b9d0fa73e476e8adf8992fdc2ca3ce03b18c434c2ffa2f9457859a6a5",
            "semantic": "4a2d08fc765a229ce4d28512957e796ebcc05baf4f9fbe69c56b395c4f2e73ff"}
BINARY_SUFFIXES = (".glb", ".gltf", ".bin", ".blend", ".png", ".jpg", ".jpeg", ".exr", ".tar", ".zip", ".gz", ".usd",
                   ".usda", ".usdc", ".usdz", ".npy", ".pyc")
L = "../OntoKin-local/c284"   # the label of the outputs' directory beside the clone
P = f"{S}"

# Each kept output: (task, kept as, command, UTC time the command began, as the session record gives it).
# "evidence" outputs back a committed record; "development" outputs are earlier runs kept with their logs, never
# cited as a result; "probe" outputs belong to the selection's probe (SELECTION.md).
OUTPUTS = {
    "baseline": ("TASK-004", "evidence", f"TMPDIR=… .venv/bin/python -B docs/engineering/stage3-geometry-repair-c283/regenerate.py --output {L}/baseline/regenerate-1", "2026-12-06T02:13:49Z"),
    "c284-probe-rtmncdzw": ("TASK-006", "probe", "the selection's OntoKin probe (a scratch script, not kept; SELECTION.md 'The probe'), one temporary directory per probe run", "2026-12-06T02:20:25Z"),
    "c284-probe-s13147gg": ("TASK-006", "probe", "the selection's OntoKin probe, as above", "2026-12-06T02:20:25Z"),
    "c284-probe-s4rmi4hb": ("TASK-006", "probe", "the selection's OntoKin probe, as above", "2026-12-06T02:20:25Z"),
    "probe-blender": ("TASK-006", "probe", f"HOME={L}/probe-blender/isoN/home <pinned Blender 5.2.5> --background --factory-startup --offline-mode --disable-autoexec --python-exit-code 1 --python <the selection's Blender probe script> (twice)", "2026-12-06T02:21:00Z"),
    "ontokin-assembly-1": ("TASK-011", "evidence", f"TMPDIR=… .venv/bin/python -I -B {P}/routes/ontokin/projects.py --assemble {L}/ontokin-assembly-1 (N001; failed, fixed and run again as N002)", "2026-12-06T02:39:18Z"),
    "ontokin-assembly-1.log": ("TASK-011", "evidence", "the log of N001", "2026-12-06T02:39:18Z"),
    "ontokin-assembly-2": ("TASK-011", "evidence", f"TMPDIR=… .venv/bin/python -I -B {P}/routes/ontokin/projects.py --assemble {L}/ontokin-assembly-2 (N002)", "2026-12-06T02:39:50Z"),
    "ontokin-assembly-2.log": ("TASK-011", "evidence", "the log of N002", "2026-12-06T02:39:50Z"),
    "blender-route-1": ("TASK-012", "evidence", f"TMPDIR=… .venv/bin/python -I -B {P}/routes/blender/check_route.py --work {L}/blender-route-1 (N003)", "2026-12-06T02:47:56Z"),
    "blender-route-1.log": ("TASK-012", "evidence", "the log of N003's route check", "2026-12-06T02:47:56Z"),
    "ontokin-assembly-3": ("TASK-011", "evidence", f"TMPDIR=… .venv/bin/python -I -B {P}/routes/ontokin/projects.py --assemble {L}/ontokin-assembly-3 (N003; ONTOKIN-ASSEMBLY.json)", "2026-12-06T02:47:56Z"),
    "ontokin-assembly-3.log": ("TASK-011", "evidence", "the log of N003's assembly", "2026-12-06T02:47:56Z"),
    "tmp8l1ap9_q": ("TASK-012", "development", "a temporary directory of a validity check of the Blender route (tempfile.mkdtemp in the outputs' directory), kept as it was left", "2026-12-06T02:49:07Z"),
    "blender-route-2": ("TASK-012", "evidence", f"TMPDIR=… .venv/bin/python -I -B {P}/routes/blender/check_route.py --work {L}/blender-route-2 (N004; BLENDER-ROUTE.json)", "2026-12-06T02:54:10Z"),
    "received-1": ("TASK-015", "development", f"TMPDIR=… .venv/bin/python -B {P}/runner/received.py --out {L}/received-1 (record not kept)", "2026-12-06T03:21:50Z"),
    "received-2": ("TASK-015", "development", f"TMPDIR=… .venv/bin/python -B {P}/runner/received.py --out {L}/received-2 --record {P}/evidence/RECEIVED.json (superseded by received-3)", "2026-12-06T03:23:58Z"),
    "received-3": ("TASK-015", "development", f"TMPDIR=… .venv/bin/python -B {P}/runner/received.py --out {L}/received-3 --record {P}/evidence/RECEIVED.json (superseded by received-4)", "2026-12-06T03:24:25Z"),
    "scorer-dev-WB-shifted-sibling": ("TASK-016", "development", "a development run of one practice example of the scorer's tests", "2026-12-06T03:34:43Z"),
    "scorer-dev-WB-recovery-invalid-accepted": ("TASK-016", "development", "a development run of one practice example of the scorer's tests", "2026-12-06T03:34:43Z"),
    "scorer-tests-1": ("TASK-017", "evidence", f"TMPDIR=… .venv/bin/python -B {P}/scorer/practice_examples.py --out {L}/scorer-tests-1 --record {P}/evidence/SCORER-TESTS.json", "2026-12-06T03:34:57Z"),
    "scorer-tests-1.log": ("TASK-017", "evidence", "the log of scorer-tests-1", "2026-12-06T03:34:57Z"),
    "references-practice-dev": ("TASK-018", "development", f"TMPDIR=… .venv/bin/python -B {P}/references/run_references.py --set practice --out {L}/references-practice-dev", "2026-12-06T03:38:24Z"),
    "references-1": ("TASK-018", "evidence", f"TMPDIR=… .venv/bin/python -B {P}/references/run_references.py --out {L}/references-1 --record {P}/evidence/REFERENCES.json", "2026-12-06T03:40:06Z"),
    "references-1.log": ("TASK-018", "evidence", "the log of references-1", "2026-12-06T03:40:06Z"),
    "measures-dev": ("TASK-019", "development", f"TMPDIR=… .venv/bin/python -B {P}/checks/measures.py --set practice --skip-car --references {L}/references-1 --work {L}/measures-dev --record /dev/null", "2026-12-06T03:45:03Z"),
    "measures-dev2": ("TASK-019", "development", "as measures-dev, after a fix of the script, --work measures-dev2", "2026-12-06T03:45:10Z"),
    "measures-dev3": ("TASK-019", "development", "as measures-dev, --work measures-dev3", "2026-12-06T03:45:38Z"),
    "measures-dev4": ("TASK-019", "development", "as measures-dev, --work measures-dev4", "2026-12-06T03:46:16Z"),
    "measures-car-dev": ("TASK-019", "development", "a development run of the car's measure through C283's harness (a script on standard input)", "2026-12-06T03:46:39Z"),
    "measures-car-dev.log": ("TASK-019", "development", "the log of measures-car-dev", "2026-12-06T03:46:39Z"),
    "measures-1": ("TASK-019", "evidence", f"TMPDIR=… .venv/bin/python -B {P}/checks/measures.py --references {L}/references-1 --work {L}/measures-1 --record {P}/evidence/MEASURES.json (N009)", "2026-12-06T03:53:19Z"),
    "measures-1.log": ("TASK-019", "evidence", "the log of N009", "2026-12-06T03:53:19Z"),
    "measures-1.times": ("TASK-019", "evidence", "the start and end times of N009", "2026-12-06T03:53:19Z"),
    "runner-tests-task020.log": ("TASK-020", "evidence", f".venv/bin/python -I -B {P}/runner/test_run_attempt.py -v", "2026-12-06T04:02:13Z"),
    "received-4": ("TASK-020", "evidence", f"TMPDIR=… .venv/bin/python -B {P}/runner/received.py --out {L}/received-4 --record {P}/evidence/RECEIVED.json", "2026-12-06T04:02:48Z"),
    "dry-runs": ("TASK-020", "development", f"TMPDIR=… .venv/bin/python -B {P}/runner/run_attempt.py --task WB-P1 --route ROUTE --output-dir {L}/dry-runs/WB-P1-ROUTE --dry-run, for each route (before the commit of the ledger's revision)", "2026-12-06T04:03:23Z"),
    "dry-runs-ontokin.out": ("TASK-020", "development", "the output of the dry run on the ontokin route", "2026-12-06T04:03:23Z"),
    "dry-runs-blender.out": ("TASK-020", "development", "the output of the dry run on the blender route", "2026-12-06T04:03:23Z"),
    "dry-runs-2": ("TASK-020", "evidence", f"TMPDIR=… .venv/bin/python -B {P}/runner/run_attempt.py --task WB-P1 --route ROUTE --output-dir {L}/dry-runs-2/WB-P1-ROUTE --dry-run, for each route (LEDGER.json's dry runs)", "2026-12-06T04:03:35Z"),
    "attempts": ("TASK-021", "evidence", f"TMPDIR=… .venv/bin/python -B {P}/runner/run_attempt.py --task TASK --route ROUTE --output-dir {L}/attempts/ID --second-copy <internal disk>/OntoKin-c284-attempt-records/ID, for P01 to P20 (N010 to N014; LEDGER.json)", "2026-12-06T04:05:23Z"),
    "archive": ("TASK-021", "evidence", f"TMPDIR=… .venv/bin/python -B {P}/checks/account.py --attempts {L}/attempts --second-root <internal disk>/OntoKin-c284-attempt-records --archive {L}/archive --record {P}/evidence/ATTEMPTS.json (the deterministic tar, with its copy on the internal disk; ATTEMPTS.json 'archive')", "2026-12-06T04:16:29Z"),
    "analysis-tests.log": ("TASK-024", "evidence", f"C284_ATTEMPTS={L}/attempts .venv/bin/python -I -B {P}/analysis/test_analyze.py -v (copied to evidence/ANALYSIS-UNIT-TESTS.log)", "2026-12-06T04:23:58Z"),
    "preservation": ("TASK-027", "evidence", f"TMPDIR=… .venv/bin/python -B docs/engineering/stage3-geometry-repair-c283/regenerate.py --output {L}/preservation/regenerate-N, at the first candidate 494711e2 (regenerate-2, N015, 04:39:20Z) and at the second freeze's candidate 47eb65db (regenerate-3, N017, 05:30:10Z); the revision given is the first's", "2026-12-06T04:39:20Z"),
    "checks": ("TASK-028", "evidence", f"TMPDIR=… C276_BLENDER=<the pinned Blender 5.2.5> .venv/bin/python tools/check_local.py --timeout 14400 --output-dir {L}/checks/driver-af00d6ce (N016), with its log and start and finish files; the scope's tests, the documentation verifier, the workflow check, the freeze and admission checks and one test at main's head, each with its log (evidence/CHECKS.json names each)", "2026-12-06T04:46:25Z"),
    "analysis-tests-r006.log": ("TASK-029", "evidence", f"C284_ATTEMPTS={L}/attempts .venv/bin/python -I -B {P}/analysis/test_analyze.py -v after repair R006 (copied to evidence/ANALYSIS-UNIT-TESTS.log)", "2026-12-06T05:29:00Z"),
}


def git(*args: str) -> str:
    return subprocess.run(["git", "-C", str(ROOT), *args], check=True, capture_output=True, text=True).stdout.strip()


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def describe(path: Path) -> dict:
    if path.is_file():
        return {"type": "file", "bytes": path.stat().st_size, "files": 1, "sha256": sha256(path)}
    lines, size = [], 0
    for p in sorted(path.rglob("*")):
        if p.is_file() and not p.is_symlink():
            lines.append(f"{sha256(p)}  {p.relative_to(path).as_posix()}")
            size += p.stat().st_size
    lines.sort()
    return {"type": "directory", "bytes": size, "files": len(lines),
            "sha256": hashlib.sha256("\n".join(lines).encode()).hexdigest()}


def revision_at(when: str) -> str:
    """The branch's head when the command began: the last commit of HEAD's history committed before that time."""
    return git("rev-list", "-1", f"--before={when}", "HEAD") or BASE


def outputs(local: Path) -> dict:
    present = sorted(p.name for p in local.iterdir() if p.name != ".DS_Store")
    entries, unknown = [], [n for n in present if n not in OUTPUTS]
    for name in present:
        if name not in OUTPUTS:
            continue
        task, kept, command, when = OUTPUTS[name]
        entries.append({"path": f"{L}/{name}", "task": task, "kept_as": kept, **describe(local / name),
                        "command": command, "began_utc": when, "revision": revision_at(when)})
    missing = sorted(set(OUTPUTS) - set(present))
    tracked = git("diff", "--name-only", BASE, "HEAD").splitlines()
    numstat = [l.split("\t") for l in git("diff", "--numstat", BASE, "HEAD").splitlines()]
    binary_by_git = [n for a, b, n in numstat if a == "-" and b == "-"]
    binary_by_suffix = [n for n in tracked if n.lower().endswith(BINARY_SUFFIXES)]
    return {"schema": "ontokin.c284.outputs/1", "task": "TASK-027", "requirements": ["REQ-029"],
            "directory": L, "candidate": git("rev-parse", "HEAD"),
            "method": __doc__.split("\n\n")[3].replace("\n", " "),
            "revision_method": "the branch's head when the command began (the last commit of the candidate's history committed before the time the session record gives); a run before the first commit of its result's code ran with that code uncommitted in the worktree",
            "outputs": entries, "total_bytes": sum(e["bytes"] for e in entries),
            "unlisted": unknown, "listed_but_absent": missing,
            "no_binary_tracked": {"base": BASE, "changed_files": len(tracked), "binary_by_git": binary_by_git,
                                  "binary_by_suffix": binary_by_suffix, "holds": not binary_by_git and not binary_by_suffix},
            "complete": not unknown and not missing}


def preservation(regeneration: Path, revision: str, notice: str) -> dict:
    sys.path.insert(0, str(SCOPE / "checks"))
    import preservation as Pr  # noqa: E402
    baseline = json.loads((SCOPE / "evidence/BASELINE.json").read_text(encoding="utf-8"))
    freeze = json.loads((SCOPE / "FREEZE.json").read_text(encoding="utf-8"))
    revisions = {"base": BASE, "freeze_built_from": freeze["repository"]["revision_built_from"], "candidate": git("rev-parse", "HEAD")}
    compared = {}
    for label, rev in revisions.items():
        now = Pr.digests(rev)
        differing = [p for p in Pr.PRESERVED if baseline["paths"].get(p) != now["paths"][p]]
        compared[label] = {"revision": now["revision"], "differing": differing, "identical": not differing}
    outside = [n for n in git("diff", "--name-only", BASE, "HEAD").splitlines() if not n.startswith(S + "/")]
    pyproject = git("show", "HEAD:pyproject.toml")
    regen = json.loads((regeneration / "REGENERATE.json").read_text(encoding="utf-8"))
    first_path = SCOPE.parents[2].parent / "OntoKin-local/c284/baseline/regenerate-1/REGENERATE.json"
    first = json.loads(first_path.read_text(encoding="utf-8")) if first_path.is_file() else None
    produced = regen["results"]["judged"]["produced"]
    return {
        "schema": "ontokin.c284.preservation/1", "task": "TASK-027", "requirements": ["REQ-028"],
        "baseline": {"record": "evidence/BASELINE.json", "revision": baseline["revision"], "paths": len(baseline["paths"])},
        "method": baseline["method"],
        "compared": compared,
        "all_identical": all(c["identical"] for c in compared.values()),
        "outside_the_scope": {"changed_since_base": outside,
                              "ontokin_unchanged": git("diff", "--stat", BASE, "HEAD", "--", "ontokin/") == "",
                              "limits_unchanged": "no file under ontokin/ changed, so no limit changed",
                              "dependencies_empty": "\ndependencies = []\n" in f"\n{pyproject}\n",
                              "note": "the only changes outside the scope are the two new examples (the assemblies' committed OntoKin sources) and the task's records"},
        "c283_regeneration": {
            "command": f"TMPDIR=… .venv/bin/python -B docs/engineering/stage3-geometry-repair-c283/regenerate.py --output {L}/preservation/{regeneration.name}",
            "notice": notice, "revision": revision,
            "passed": regen["passed"], "judged_glb": produced["glb"], "judged_sidecar": produced["semantic"],
            "judged_revision": produced["revision"],
            "equals_expected": produced["glb"] == EXPECTED["glb"] and produced["semantic"] == EXPECTED["semantic"],
            "results_equal_the_baseline_run": first is not None and first["results"] == regen["results"],
            "record_sha256": sha256(regeneration / "REGENERATE.json"),
            "baseline_record_sha256": sha256(first_path) if first is not None else None,
            "record": f"{L}/preservation/{regeneration.name}/REGENERATE.json",
            "earlier_run": "at the first candidate 494711e2 (N015, regenerate-2), before repair R006, with the same result",
            "code_it_reads_equals_the_candidate": git("diff", "--stat", revision, "HEAD", "--", "ontokin", "examples", "pyproject.toml", "docs/engineering/stage3-geometry-repair-c283") == ""},
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("preservation"); a.add_argument("--regeneration", type=Path, required=True)
    a.add_argument("--revision", required=True); a.add_argument("--notice", required=True)
    a.add_argument("--record", type=Path, default=SCOPE / "evidence/PRESERVATION.json")
    b = sub.add_parser("outputs"); b.add_argument("--local", type=Path, required=True)
    b.add_argument("--record", type=Path, default=SCOPE / "evidence/OUTPUTS.json")
    args = ap.parse_args()
    data = preservation(args.regeneration, args.revision, args.notice) if args.cmd == "preservation" else outputs(args.local)
    args.record.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    ok = (data["all_identical"] and data["c283_regeneration"]["equals_expected"] and data["outside_the_scope"]["ontokin_unchanged"]
          and data["outside_the_scope"]["dependencies_empty"]) if args.cmd == "preservation" else (data["complete"] and data["no_binary_tracked"]["holds"])
    print(json.dumps({"record": args.record.name, "holds": ok}))
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
