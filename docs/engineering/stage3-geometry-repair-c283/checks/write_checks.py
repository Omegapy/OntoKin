"""Write evidence/CHECKS.json: the routine driver's --full run at the candidate beside main's recorded run, and the
notices of the long runs (C283, TASK-038; REQ-032).

    .venv/bin/python -B docs/engineering/stage3-geometry-repair-c283/checks/write_checks.py \
        --candidate ../OntoKin-local/c283/checks/driver-REV --main RUN_DIR --main-code-equals REV \
        --notices FILE --other FILE [--rerun RUN_DIR]

C283's adaptation of C282's ``checks/write_checks.py`` (which keeps its bytes). It runs nothing itself. It reads each
run's ``summary.json`` and its unit suite's log and compares them by test ID (AGENTS, "Main's known failures never block
a branch"): every test that passed in main's run and does not pass in the candidate's is a regression; every failure,
error or skip of the candidate's run is matched with main's by test ID and, for a skip, by its reason, and one that main
does not show is new; the tests that only the candidate's run has must pass. ``--main`` is the recorded run used for
main and ``--main-code-equals`` the base revision whose ``ontokin``, ``tools``, ``tests`` and ``examples`` it must equal
(``git diff --quiet``). ``--rerun`` is a later run after a fix of the candidate's own, compared the same way.

The coverage fields (COVERAGE.json):

- ``full``: ``passed`` when the --full run (or its rerun) shows nothing new or worsened beside main's known baseline,
  ``failed`` otherwise;
- ``notices``: each of the three long or visible runs (the --full run, the Unreal start, the lock's ``npm ci``) with the
  time of the message of its own that announced it and the time it started (``--notices``, a JSON list of objects
  ``{"run", "announced_utc", "started_utc", "message"}``); ``passed`` when each of the three was announced before it
  started, ``failed`` when one was not or is missing.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import subprocess

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
EVIDENCE = HERE.parent / "evidence"
HEAD = re.compile(r"^(\w+) \(([\w.]+)\)( \.\.\. .*)?$")
STATUS = re.compile(r"(?:^|\.\.\. )(ok|FAIL|ERROR|skipped '(.*)'|expected failure|unexpected success)$")
NOTICED = ("--full run", "Unreal start", "npm ci")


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


def compare(cand_dir: Path, main_outcomes: dict, base: dict) -> dict:
    run = run_record(cand_dir)
    co = outcomes(cand_dir / "logs/unit-tests.log")
    not_ok = {t: o for t, o in co.items() if o["status"] != "ok"}
    added = {t: co[t]["status"] for t in sorted(set(co) - set(main_outcomes))}
    out = {**{k: v for k, v in run.items() if k not in ("platform",)}, "tests": len(co),
           "known_baseline": {t: co[t] for t in sorted(t for t, o in not_ok.items() if main_outcomes.get(t) == o)},
           "new_failures_errors_or_skips": {t: {"candidate": o, "main": main_outcomes.get(t)} for t, o in sorted(not_ok.items())
                                            if main_outcomes.get(t) != o},
           "regressions": sorted(t for t, o in main_outcomes.items() if o["status"] == "ok"
                                 and co.get(t, {}).get("status") != "ok"),
           "added_tests": {"count": len(added), "not_passing": {t: s for t, s in added.items() if s != "ok"}},
           "removed_tests": sorted(set(main_outcomes) - set(co)),
           "steps_failing_here_and_not_in_main": sorted(s for s in run["steps_not_passed"] if s not in base["steps_not_passed"])}
    out["clean"] = not (out["new_failures_errors_or_skips"] or out["regressions"] or out["removed_tests"]
                        or out["steps_failing_here_and_not_in_main"] or out["added_tests"]["not_passing"])
    return out


def notices(items: list) -> dict:
    by_run = {i.get("run"): i for i in items}
    rows = {}
    for run in NOTICED:
        i = by_run.get(run)
        before = bool(i) and bool(i.get("announced_utc")) and bool(i.get("started_utc")) and i["announced_utc"] < i["started_utc"]
        rows[run] = {**(i or {}), "announced_before_start": before}
    ok = all(r["announced_before_start"] for r in rows.values())
    return {"result": "passed" if ok else "failed", "runs": rows,
            "rule": "each announced in a message of its own before it started (OWNER-DECISIONS.md, TASK-002)"}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--candidate", type=Path, required=True)
    parser.add_argument("--main", type=Path, required=True)
    parser.add_argument("--main-code-equals", required=True)
    parser.add_argument("--notices", type=Path, required=True)
    parser.add_argument("--other", type=Path, required=True)
    parser.add_argument("--rerun", type=Path)
    args = parser.parse_args(argv)
    base = run_record(args.main)
    mo = outcomes(args.main / "logs/unit-tests.log")
    same_code = subprocess.run(["git", "diff", "--quiet", base["revision"], args.main_code_equals, "--",
                                "ontokin", "tools", "tests", "examples"], cwd=ROOT).returncode == 0
    first = compare(args.candidate, mo, base)
    rerun = compare(args.rerun, mo, base) if args.rerun else None
    clean = (first["clean"] or bool(rerun and rerun["clean"])) and same_code
    record = {"schema": "ontokin.c283.checks/1", "task": "TASK-038", "requirement": "REQ-032",
              "notices": notices(json.loads(args.notices.read_text(encoding="utf-8"))),
              "full": {"result": "passed" if clean else "failed",
                       "command": ("PATH=<node@22>/bin:$PATH C276_BLENDER=<the pinned Blender 5.2.5> .venv/bin/python "
                                   f"tools/check_local.py --full --timeout 14400 --output-dir ../OntoKin-local/c283/checks/"
                                   f"{args.candidate.name}"),
                       "candidate": first, "rerun_after_fix": rerun,
                       "baseline": {"recorded_run_used": f"the run at {base['revision'][:8]} ({args.main.name})",
                                    "its_code_equals": args.main_code_equals, "code_equal": same_code,
                                    "main_run": {k: base[k] for k in ("revision", "started_at", "duration_seconds", "status",
                                                                      "unit_tests", "unit_log_sha256", "steps_not_passed")},
                                    "tests": len(mo)}},
              "other_checks_at_the_candidate": json.loads(args.other.read_text(encoding="utf-8"))}
    text = json.dumps(record, indent=1) + "\n"
    text = text.replace(str(ROOT.parent.parent), "<beside the clone>").replace(str(ROOT), "<the checkout>")
    for marker in ("/Users/", "/Volumes/", "/private/"):
        if marker in text:
            raise SystemExit(f"a machine path ({marker}) would be recorded")
    (EVIDENCE / "CHECKS.json").write_text(text, encoding="utf-8")
    print(json.dumps({"full": record["full"]["result"], "notices": record["notices"]["result"],
                      "new": list(first["new_failures_errors_or_skips"]), "regressions": first["regressions"]}, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
