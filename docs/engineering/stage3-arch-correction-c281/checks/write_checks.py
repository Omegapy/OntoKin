"""Write evidence/CHECKS.json: the routine driver at the candidate against main's recorded run (C281, TASK-017, REQ-019).

    .venv/bin/python -B docs/engineering/stage3-arch-correction-c281/checks/write_checks.py \
        --candidate ../OntoKin-local/c281/checks/driver-REV --main ../OntoKin-local/c280/checks/driver-a10185f5 \
        --other FILE

This scope's copy of C280's writer, in the form of C280's CHECKS.json. It runs nothing itself. It reads
each run's ``summary.json`` and its unit suite's log, and compares the two logs by test ID (AGENTS,
"Main's known failures never block a branch"):

- every test that passed in main's run and does not pass in the candidate's is a regression;
- every failure, error or skip of the candidate's run is matched with main's by test ID and, for a skip, by
  its reason; one that main does not show is new;
- the tests that only the candidate's run has are listed with their outcome.

Main's recorded run is C280's code-final run at ``a10185f5``, whose ``ontokin``, ``tools``, ``tests`` and
``examples`` equal main's at this scope's opening commit ``a37914ca`` (``git diff`` is empty), on the same Mac.
``--other`` is a JSON list of the other checks run at the candidate, with their commands and results.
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
    args = parser.parse_args(argv)
    cand, base = run_record(args.candidate), run_record(args.main)
    co, mo = outcomes(args.candidate / "logs/unit-tests.log"), outcomes(args.main / "logs/unit-tests.log")
    not_ok = {t: o for t, o in co.items() if o["status"] != "ok"}
    regressions = sorted(t for t, o in mo.items() if o["status"] == "ok" and co.get(t, {}).get("status") != "ok")
    new_problems = sorted(t for t, o in not_ok.items() if mo.get(t) != o)
    known = sorted(t for t, o in not_ok.items() if mo.get(t) == o)
    added = {t: co[t]["status"] for t in sorted(set(co) - set(mo))}
    removed = sorted(set(mo) - set(co))
    same_code = subprocess.run(["git", "diff", "--quiet", "a10185f5", "a37914ca", "--", "ontokin", "tools", "tests", "examples"],
                               cwd=ROOT).returncode == 0
    steps_new = sorted(s for s in cand["steps_not_passed"] if s not in base["steps_not_passed"])
    record = {
        "schema": "ontokin.c281.checks/1",
        "task": "C281 TASK-017",
        "owner_cost_notice": ("Stated in the plan the owner approved on 2026-12-03 at about 07:14 (America/Denver), "
                              "PLAN-20261203-A98B2B14 TASK-017: the routine driver takes about half an hour and the owner is told "
                              "before it runs. In the session the run was announced as it started (about 08:45), not in a separate "
                              "message before it; the plan's statement was the only notice beforehand."),
        "code_final_revision": (f"{cand['revision'][:8]}: against the opening commit a37914ca, ontokin, tools and tests are unchanged, "
                                "and examples only adds examples/authoring/arch-corrected-shell and arch-corrected-shell-engineering; "
                                "later commits change records and the scope's own scripts only"),
        "executor": ("a clean detached worktree ../OntoKin-worktrees/c281-check at the candidate's revision, its own .venv "
                     "(python-verification ready) and the visual-verification profile prepared in place with Node 22.23.5; "
                     f"CPython {cand['python']}, {cand['platform']}"),
        "routine_driver": {"command": "PATH=<node@22>/bin:$PATH .venv/bin/python tools/check_local.py --full --timeout 14400 "
                                      f"--output-dir ../OntoKin-local/c281/checks/{args.candidate.name}",
                           **{k: v for k, v in cand.items() if k not in ("platform", "python")}},
        "baseline": {
            "recorded_run_used": (f"C280's code-final run at {base['revision'][:8]} (OntoKin-local/c280/checks/{args.main.name}), "
                                  "on the same Mac, with --full"),
            "its_code_equals_main_at_a37914ca": same_code,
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
                            "tools/build_force_agent_demo.py, tools/force-agent-verification-requirements.txt), and none of them "
                            "imports a module under examples/; no file under ontokin/, tools/ or tests/ changed"),
        "other_checks_at_the_candidate": json.loads(args.other.read_text(encoding="utf-8")),
    }
    record["baseline"]["result"] = ("passed (known baseline only); nothing new or worsened"
                                    if not (new_problems or regressions or removed or steps_new or record["baseline"]["added_tests"]["not_passing"])
                                    else "new or worsened results: see the lists above")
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
