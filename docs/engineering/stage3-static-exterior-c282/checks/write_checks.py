"""Write evidence/CHECKS.json: the routine driver at the candidate against main's recorded run (C282, TASK-039, REQ-038).

    .venv/bin/python -B docs/engineering/stage3-static-exterior-c282/checks/write_checks.py \
        --candidate ../OntoKin-local/c282/checks/driver-REV --main ../OntoKin-local/c281/checks/driver-0f2731c1 \
        --other FILE [--rerun ../OntoKin-local/c282/checks/driver-REV2]

This scope's copy of C281's writer, which keeps its bytes, in the form of C281's CHECKS.json. It runs nothing
itself. It reads each run's ``summary.json`` and its unit suite's log, and compares the two logs by test ID (AGENTS,
"Main's known failures never block a branch"):

- every test that passed in main's run and does not pass in the candidate's is a regression;
- every failure, error or skip of the candidate's run is matched with main's by test ID and, for a skip, by
  its reason; one that main does not show is new;
- the tests that only the candidate's run has are listed with their outcome; each must pass.

Main's recorded run is C281's code-final run at ``0f2731c1``, whose ``ontokin``, ``tools``, ``tests`` and
``examples`` equal main's at this scope's base ``69b5bbfd`` (``git diff`` is empty), on the same Mac.
``--other`` is a JSON list of the other checks run at the candidate, with their commands and results.
``--rerun`` is a later run of the default profile after a fix of the candidate's own. It is compared with main's run in
the same way, and a step that failed only in the candidate's first run must pass in it. A step that still fails there is
resolved only by an entry of ``--other`` that names it in ``resolves_step``, ran at a later revision and passed (the
documentation verifier at the final revision, once the records that REPORT.md links to exist).
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
EVIDENCE = HERE.parent / "evidence"
HEAD = re.compile(r"^(\w+) \(([\w.]+)\)( \.\.\. .*)?$")
STATUS = re.compile(r"(?:^|\.\.\. )(ok|FAIL|ERROR|skipped '(.*)'|expected failure|unexpected success)$")


def outcomes(log: Path) -> dict:
    """Each test's outcome in a verbose unittest log, by test ID.

    A test's line is ``name (id) ... status``; a test with a docstring has ``name (id)`` and then
    ``first docstring line ... status``; output written during a test can stand between ``...`` and the
    status, which then ends a later line.
    """
    out, current = {}, None
    for raw in log.read_text(encoding="utf-8", errors="replace").splitlines():
        line = raw.rstrip()
        head = HEAD.match(line)
        if head and head.group(2).split(".")[-1] == head.group(1):
            current = head.group(2)
            line = head.group(3) or ""
        if current is None:
            continue
        found = STATUS.search(line)
        if found and (" ... " in line or line == found.group(0)):
            status = found.group(1)
            out[current] = {"status": "skipped" if status.startswith("skipped") else status, "reason": found.group(2)}
            current = None
    return out


def run_record(directory: Path) -> dict:
    summary = json.loads((directory / "summary.json").read_text(encoding="utf-8"))
    steps = {s["id"]: {"status": s["status"], "seconds": s.get("duration_seconds")} for s in summary["steps"]}
    unit = next(s for s in summary["steps"] if s["id"] == "unit-tests")
    return {"revision": summary["git"]["local_head"], "profile": summary["profile"], "roles": summary["selected_roles"],
            "started_at": summary["started_at"], "finished_at": summary.get("finished_at"),
            "duration_seconds": summary.get("duration_seconds"), "status": summary["status"],
            "exit_code": summary.get("exit_code"), "git_revision_unchanged": summary.get("git_revision_unchanged"),
            "source_unchanged": summary.get("source_unchanged"), "platform": summary["environment"]["platform"],
            "python": summary["environment"]["python"].split()[0],
            "not_executed_steps": summary.get("not_executed_steps"), "steps": steps,
            "unit_tests": unit.get("test_execution"), "unit_log_sha256": unit["log_identity"]["sha256"],
            "steps_not_passed": sorted(k for k, v in steps.items() if v["status"] != "passed")}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--candidate", type=Path, required=True)
    parser.add_argument("--main", type=Path, required=True)
    parser.add_argument("--other", type=Path, required=True)
    parser.add_argument("--rerun", type=Path)
    args = parser.parse_args(argv)
    cand, base = run_record(args.candidate), run_record(args.main)
    co, mo = outcomes(args.candidate / "logs/unit-tests.log"), outcomes(args.main / "logs/unit-tests.log")
    not_ok = {t: o for t, o in co.items() if o["status"] != "ok"}
    regressions = sorted(t for t, o in mo.items() if o["status"] == "ok" and co.get(t, {}).get("status") != "ok")
    new_problems = sorted(t for t, o in not_ok.items() if mo.get(t) != o)
    known = sorted(t for t, o in not_ok.items() if mo.get(t) == o)
    added = {t: co[t]["status"] for t in sorted(set(co) - set(mo))}
    removed = sorted(set(mo) - set(co))
    same_code = subprocess.run(["git", "diff", "--quiet", "0f2731c1", "69b5bbfd", "--", "ontokin", "tools", "tests", "examples"],
                               cwd=ROOT).returncode == 0
    steps_new = sorted(s for s in cand["steps_not_passed"] if s not in base["steps_not_passed"])
    rerun = None
    if args.rerun:
        again = run_record(args.rerun)
        ro = outcomes(args.rerun / "logs/unit-tests.log")
        r_not_ok = {t: o for t, o in ro.items() if o["status"] != "ok"}
        r_added = {t: ro[t]["status"] for t in sorted(set(ro) - set(mo))}
        rerun = {"command": ("C276_BLENDER=<the pinned Blender 5.2.5> .venv/bin/python tools/check_local.py --timeout 14400 "
                             f"--output-dir ../OntoKin-local/c282/checks/{args.rerun.name}"),
                 **{k: v for k, v in again.items() if k not in ("platform", "python")},
                 "tests": len(ro),
                 "known_baseline": sorted(t for t, o in r_not_ok.items() if mo.get(t) == o),
                 "new_failures_errors_or_skips": {t: {"candidate": ro[t], "main": mo.get(t)}
                                                  for t, o in r_not_ok.items() if mo.get(t) != o},
                 "regressions": sorted(t for t, o in mo.items() if o["status"] == "ok" and ro.get(t, {}).get("status") != "ok"),
                 "added_tests_not_passing": {t: s for t, s in r_added.items() if s != "ok"},
                 "removed_tests": sorted(set(mo) - set(ro)),
                 "steps_failing_here_and_not_in_main": sorted(s for s in again["steps_not_passed"]
                                                              if s not in base["steps_not_passed"]),
                 "first_run_new_steps_pass_here": all(again["steps"].get(s, {}).get("status") == "passed" for s in steps_new)}
        others = json.loads(args.other.read_text(encoding="utf-8"))
        resolved = {o["resolves_step"]: o["revision"] for o in others
                    if o.get("resolves_step") and str(o.get("result", "")).startswith("passed")}
        rerun["steps_resolved_by_a_later_check"] = {s: resolved[s] for s in rerun["steps_failing_here_and_not_in_main"]
                                                   if s in resolved}
        unresolved = [s for s in rerun["steps_failing_here_and_not_in_main"] if s not in resolved]
        rerun["first_run_new_steps_pass_here"] = all(again["steps"].get(s, {}).get("status") == "passed" or s in resolved
                                                     for s in steps_new)
        rerun["clean"] = not (rerun["new_failures_errors_or_skips"] or rerun["regressions"] or rerun["removed_tests"]
                              or unresolved or rerun["added_tests_not_passing"])
    record = {
        "schema": "ontokin.c282.checks/1",
        "task": "C282 TASK-039",
        "owner_cost_notice": ("Not given in a message of its own before the run. At 06:24:13Z the owner was told that PHASE-007 and "
                              "the checks included the long --full run and that each long run would be announced beforehand; the "
                              "run was then started at 07:29:57Z (00:29:57 America/Denver) without that announcement. The run "
                              "opens no visible window. Recorded as a miss of REQ-038's notice line (REPORT.md, findings)."),
        "code_final_revision": (f"{cand['revision'][:8]}: against the base 69b5bbfd it changes ontokin/authoring (blender_studio, "
                                "interface, mcp_server, preview, registry), ontokin/parametric/service.py and nine test modules, "
                                "and adds four examples under examples/authoring (PRESERVATION.json maps each to its requirement); "
                                "later commits change records and the scope's own scripts only"),
        "executor": ("a clean detached worktree ../OntoKin-worktrees/c282-check at the candidate's revision, its own .venv "
                     "(python-verification ready) and the visual-verification profile prepared in place with Node 22.23.5; "
                     f"CPython {cand['python']}, {cand['platform']}"),
        "routine_driver": {"command": "PATH=<node@22>/bin:$PATH .venv/bin/python tools/check_local.py --full --timeout 14400 "
                                      f"--output-dir ../OntoKin-local/c282/checks/{args.candidate.name}",
                           **{k: v for k, v in cand.items() if k not in ("platform", "python")}},
        "baseline": {
            "recorded_run_used": (f"C281's code-final run at {base['revision'][:8]} (OntoKin-local/c281/checks/{args.main.name}), "
                                  "on the same Mac, with --full"),
            "its_code_equals_main_at_69b5bbfd": same_code,
            "main_run": {k: base[k] for k in ("revision", "started_at", "duration_seconds", "status", "unit_tests",
                                              "unit_log_sha256", "steps_not_passed")},
            "tests": {"candidate": len(co), "main": len(mo)},
            "known_baseline": {t: co[t] for t in known},
            "new_failures_errors_or_skips": {t: {"candidate": co[t], "main": mo.get(t)} for t in new_problems},
            "regressions": regressions,
            "added_tests": {"count": len(added), "not_passing": {t: s for t, s in added.items() if s != "ok"},
                            "modules": sorted({t.split(".")[0] for t in added})},
            "removed_tests": removed,
            "steps_failing_here_and_not_in_main": steps_new,
        },
        "agent_0_5_check": ("not applicable: no Agent/0.5 file changed (ontokin/force_*.py, tests/test_force_agent*.py, "
                            "tools/build_force_agent_demo.py, tools/force-agent-verification-requirements.txt; git diff 69b5bbfd..candidate)"),
        "rerun_after_fix": rerun,
        "other_checks_at_the_candidate": json.loads(args.other.read_text(encoding="utf-8")),
    }
    clean = not (new_problems or regressions or removed or steps_new or record["baseline"]["added_tests"]["not_passing"])
    if not clean and rerun is not None:
        clean = rerun["clean"] and rerun["first_run_new_steps_pass_here"]
    first_clean = not (new_problems or regressions or removed or steps_new or record["baseline"]["added_tests"]["not_passing"])
    record["baseline"]["result"] = ("passed (known baseline only); nothing new or worsened" if first_clean else
                                    "the first run has new results (see the lists above); the rerun after the fix shows the "
                                    "known baseline only; the steps that were new pass there or in a later check (rerun_after_fix)" if clean else
                                    "new or worsened results: see the lists above")
    record["baseline"]["no_new_or_worsened_failure"] = clean and same_code
    text = json.dumps(record, indent=1) + "\n"
    text = text.replace(str(ROOT.parent.parent), "<beside the clone>")
    if "/Users/" in text:
        raise SystemExit("a home-directory path would be recorded")
    (EVIDENCE / "CHECKS.json").write_text(text, encoding="utf-8")
    print(json.dumps({"result": record["baseline"]["result"], "known": known, "new": new_problems, "regressions": regressions,
                      "added": len(added), "removed": removed, "steps_new": steps_new, "tests": record["baseline"]["tests"]}, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
