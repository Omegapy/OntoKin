#!/usr/bin/env python3
"""C286 TASK-019: the record of the required checks on the fixed candidate (REQ-014; AGENTS.md's check table).

    .venv/bin/python -B docs/engineering/authoring-repair-c286/checks/checks_record.py \
        --candidate REVISION --driver ../OntoKin-local/c286/checks/driver-REV \
        --main-driver ../OntoKin-local/c285/checks/driver-6f2a232b --main-revision 6f2a232b... \
        --runs ../OntoKin-local/c286/checks/runs-REV.json --record docs/engineering/authoring-repair-c286/evidence/CHECKS.json

It reads the routine driver's ``summary.json`` and unit log of the candidate's run and of main's recorded run, and
compares every failure, error and skip of the two by test ID and reason (the last line of a failure's traceback,
the reason of a skip): one that main's run shows with the same ID and reason is main's known baseline, any other is
new and blocks. The documents step is compared the same way, by the failures that the documentation verifier names.
``--intermittent TEST_ID|REASON|EVIDENCE`` names a failure that main shows intermittently, with the evidence
of its counts (the separate review's F7): it is recorded, and when the candidate's run shows that test with that
reason (a reason that begins with REASON, since the error names a temporary path) it is classified as main's
intermittent known failure, not as new; with another reason it stays new.
``--runs`` lists the other checks, each run apart with its command, its revision, its log beside the clone and its
exit status: the documentation verifier, the workflow check, the focused tests of the scope's tools (``scope_test``:
seen to run and not to skip) and the scripted checks of what 0.3 keeps. The record gives each log's SHA-256 and never
a machine path.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import re

UNIT = re.compile(r"^(?P<name>\w+) \((?P<id>[\w.]+)\)")
SKIP = re.compile(r"^(?P<name>\w+) \((?P<id>[\w.]+)\)(?: \.\.\.|\n.*?\.\.\.)? skipped '(?P<reason>.*)'$")
BLOCK = re.compile(r"^(FAIL|ERROR): (\w+) \(([\w.]+)\)")
RAN = re.compile(r"^Ran (\d+) tests? in ([\d.]+)s$", re.M)
STATUS = re.compile(r"^(OK|FAILED)(?: \((.*)\))?$", re.M)


def sha(path: Path) -> str:
    return "sha256:" + hashlib.sha256(path.read_bytes()).hexdigest()


def unit_outcomes(log: Path) -> dict:
    """Every failure, error and skip of a verbose unittest log, by test ID, with its reason."""
    lines = log.read_text(encoding="utf-8", errors="replace").splitlines()
    outcomes = {}
    for line in lines:
        m = re.search(r"\(([\w.]+)\) \.\.\. skipped '(.*)'$", line)
        if m:
            outcomes[m.group(1)] = {"kind": "skip", "reason": m.group(2)}
    i = 0
    while i < len(lines):
        m = BLOCK.match(lines[i])
        if m:
            j, reason = i + 1, None
            while j < len(lines) and not lines[j].startswith(("=" * 20, "-" * 20)) or j == i + 1:
                j += 1
            body = [x for x in lines[i + 1:j] if x.strip() and not x.startswith(("=" * 20, "-" * 20))]
            for x in reversed(body):
                if re.match(r"^[A-Za-z_][\w.]*(Error|Exception|Exit|Interrupt|Failure)\b", x):
                    reason = x
                    break
            outcomes[m.group(3)] = {"kind": m.group(1).lower(), "reason": reason}
            i = j
        else:
            i += 1
    text = "\n".join(lines)
    ran, status = RAN.findall(text), STATUS.findall(text)
    return {"outcomes": outcomes, "tests_run": int(ran[-1][0]) if ran else None,
            "status_line": (status[-1][0] + (f" ({status[-1][1]})" if status[-1][1] else "")) if status else None}


def documents_failures(log: Path) -> list:
    text = log.read_text(encoding="utf-8", errors="replace")
    start = text.find("{")
    try:
        data = json.loads(text[start:]) if start >= 0 else {}
    except json.JSONDecodeError:
        data = json.loads(text[start:text.rfind("}") + 1])
    return [{k: f.get(k) for k in ("check", "file", "line", "target", "detail")} for f in data.get("failures", [])]


def driver_run(directory: Path) -> dict:
    summary = json.loads((directory / "summary.json").read_text(encoding="utf-8"))
    steps = {s["id"]: {"status": s.get("status"), "seconds": s.get("duration_seconds", s.get("seconds")),
                       "returncode": s.get("returncode")} for s in summary["steps"]}
    unit = unit_outcomes(directory / "logs/unit-tests.log")
    docs = directory / "logs/documents.log"
    return {"revision": summary["git"]["local_head"], "tree": summary["git"]["local_tree"],
            "profile": summary["profile"], "started_at": summary["started_at"],
            "finished_at": summary.get("finished_at"), "duration_seconds": summary.get("duration_seconds"),
            "status": summary["status"], "exit_code": summary.get("exit_code"),
            "git_revision_unchanged": summary.get("git_revision_unchanged"),
            "source_unchanged": summary.get("source_unchanged"),
            "tracked_worktree_status_empty": summary["git"].get("tracked_worktree_status") == "",
            "not_executed_steps": summary.get("not_executed_steps"), "steps": steps,
            "python": summary["environment"]["python"].split()[0], "platform": summary["environment"]["platform"],
            "unit_tests": {"tests_run": unit["tests_run"], "status_line": unit["status_line"],
                           "outcomes": unit["outcomes"]},
            "unit_log_sha256": sha(directory / "logs/unit-tests.log"),
            "documents_failures": documents_failures(docs) if docs.is_file() else None,
            "summary_sha256": sha(directory / "summary.json")}


def compare(candidate: dict, main: dict) -> dict:
    known, new, gone = [], [], []
    for test, outcome in sorted(candidate.items()):
        if main.get(test) == outcome:
            known.append({"test": test, **outcome})
        else:
            new.append({"test": test, **outcome, "on_main": main.get(test)})
    for test, outcome in sorted(main.items()):
        if test not in candidate:
            gone.append({"test": test, **outcome})
    return {"known_baseline": known, "new_or_worsened": new, "on_main_only": gone}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--candidate", required=True)
    parser.add_argument("--driver", type=Path, required=True)
    parser.add_argument("--main-driver", type=Path, required=True)
    parser.add_argument("--main-revision", required=True)
    parser.add_argument("--runs", type=Path, required=True)
    parser.add_argument("--record", type=Path)
    parser.add_argument("--title", default="C286 TASK-019: the required checks on the fixed candidate (REQ-014)")
    parser.add_argument("--intermittent", action="append", default=[],
                        help="TEST_ID|REASON|EVIDENCE of a failure that main shows intermittently")
    parser.add_argument("--notice", action="append", default=[],
                        help="NOTICE_UTC|STARTED_UTC|the run announced, from the session record")
    args = parser.parse_args(argv)
    problems = []
    cand, main_run = driver_run(args.driver), driver_run(args.main_driver)
    if cand["revision"] != args.candidate:
        problems.append(f"the driver ran {cand['revision']}, not the candidate")
    for key in ("git_revision_unchanged", "source_unchanged", "tracked_worktree_status_empty"):
        if cand[key] is not True:
            problems.append(f"the driver's {key} is {cand[key]}")
    if cand["not_executed_steps"]:
        problems.append(f"steps not executed: {cand['not_executed_steps']}")
    unit = compare(cand["unit_tests"]["outcomes"], main_run["unit_tests"]["outcomes"])
    intermittent = [dict(zip(("test", "reason", "evidence"), i.split("|", 2))) for i in args.intermittent]
    unit["intermittent_known_of_main"] = []
    for entry in list(unit["new_or_worsened"]):
        named = next((i for i in intermittent if i["test"] == entry["test"]
                      and (entry.get("reason") or "").startswith(i["reason"])), None)
        if named and entry.get("kind") in ("fail", "error"):
            unit["new_or_worsened"].remove(entry)
            unit["intermittent_known_of_main"].append({**entry, "reason": named["reason"] + " … (the temporary path "
                                                       "that the error names is left out)", "evidence": named["evidence"]})
    if unit["new_or_worsened"]:
        problems.append(f"{len(unit['new_or_worsened'])} new or worsened failures, errors or skips of the unit suite")
    docs_equal = cand["documents_failures"] == main_run["documents_failures"]
    failing_steps = sorted(s for s, v in cand["steps"].items() if v["status"] != "passed")
    main_failing = sorted(s for s, v in main_run["steps"].items() if v["status"] != "passed")
    steps_new = [s for s in failing_steps if s not in main_failing or (s == "documents" and not docs_equal)]
    if steps_new:
        problems.append(f"steps failing here and not as in main's run: {steps_new}")
    others = []
    for run in json.loads(args.runs.read_text(encoding="utf-8")):
        log = args.runs.parent / run["log"]
        entry = {k: run[k] for k in ("name", "command", "revision", "exit") if k in run}
        entry.update({"log": f"../OntoKin-local/{os.path.normpath('c286/checks/' + run['log'])} (beside the clone)",
                      "log_sha256": sha(log),
                      "scope_test": bool(run.get("scope_test"))})
        text = log.read_text(encoding="utf-8", errors="replace")
        if run.get("unittest"):
            outcome = unit_outcomes(log)
            skipped = sorted(t for t, o in outcome["outcomes"].items() if o["kind"] == "skip")
            failing = sorted(t for t, o in outcome["outcomes"].items() if o["kind"] != "skip")
            entry.update({"tests_run": outcome["tests_run"], "status_line": outcome["status_line"],
                          "skipped": skipped, "not_passed": failing})
            seen = bool(outcome["tests_run"]) and outcome["status_line"] == "OK" and not skipped and not failing
            entry["result"] = "passed" if seen and run["exit"] == 0 else "failed"
        elif run.get("documents"):
            failures = documents_failures(log)
            baseline = documents_failures(args.runs.parent / run["main_log"]) if run.get("main_log") else None
            entry.update({"failures": failures, "failures_on_main": baseline,
                          "main_log": f"../OntoKin-local/{os.path.normpath('c286/checks/' + run['main_log'])} (beside the clone)"
                          if run.get("main_log") else None})
            entry["result"] = ("passed" if run["exit"] == 0 else
                               "known baseline" if failures and failures == baseline else "failed")
        else:
            entry["result"] = "passed" if run["exit"] == 0 else ("observed" if run.get("observe") else "failed")
            if run.get("detail"):
                entry["detail"] = run["detail"]
        if run.get("note"):
            entry["note"] = run["note"]
        if entry["result"] == "failed":
            problems.append(f"{run['name']}: failed")
        others.append(entry)
    record = {
        "record": args.title,
        "candidate": args.candidate,
        "required": ("AGENTS.md's table for the actual changes: the routine driver tools/check_local.py in its default "
                     "profile (the scope changes ontokin/authoring/ and tests/; the unit suite and the conformance run "
                     "run inside the driver), the documentation verifier, the workflow check, and the focused tests of "
                     "every tool that the scope adds, seen to run and not to skip; with them the interface's scripted "
                     "checks of what 0.3 keeps and C284's freeze check, observed."),
        "driver": {
            "command": ("TMPDIR=... C276_BLENDER=<the pinned Blender 5.2.5> .venv/bin/python tools/check_local.py "
                        f"--timeout 14400 --output-dir ../OntoKin-local/c286/checks/{args.driver.name}"),
            "where": ("a clean detached worktree of its own at the candidate, with its own environment "
                      "(tools/bootstrap_local.py, profile python-verification)"),
            "candidate": {k: v for k, v in cand.items() if k != "unit_tests"} | {
                "unit_tests": {k: v for k, v in cand["unit_tests"].items() if k != "outcomes"}},
            "main": {"run": f"C285's driver run at {args.main_revision[:8]} "
                            f"(../OntoKin-local/c285/checks/{args.main_driver.name}), on this Mac",
                     "why_it_is_mains": ("C285 changed nothing under ontokin/, tests/, tools/, examples/ or "
                                         "pyproject.toml, so the code it ran is main's; C285's CHECKS.json classifies "
                                         "its failures and skips as main's known baseline"),
                     **{k: v for k, v in main_run.items() if k not in ("unit_tests", "documents_failures")},
                     "unit_tests": {k: v for k, v in main_run["unit_tests"].items() if k != "outcomes"}},
            "unit_tests_compared_by_test_id_and_reason": unit,
            "documents_step": {"failures_here": cand["documents_failures"],
                               "failures_in_mains_run": main_run["documents_failures"], "equal": docs_equal},
            "steps_not_passed_here": failing_steps, "steps_not_passed_in_mains_run": main_failing,
            "steps_failing_here_and_not_as_in_mains_run": steps_new},
        "other_checks": others,
        "intermittent_failures_of_main": intermittent,
        "notices": [{"notice_at": n.split("|")[0], "started_at": n.split("|")[1], "run": n.split("|", 2)[2],
                     "not_after_start": n.split("|")[0] <= n.split("|")[1]} for n in args.notice],
        "rule": "AGENTS.md, 'Main's known failures never block a branch': only a new or worsened failure blocks",
        "problems": problems,
        "result": "passed" if not problems else "failed",
    }
    text = json.dumps(record, indent=1, ensure_ascii=False) + "\n"
    for marker in ("/Users/", "/Volumes/", "/private/"):
        if marker in text:
            raise SystemExit(f"a machine path ({marker}) would be recorded")
    if args.record:
        args.record.write_text(text, encoding="utf-8")
    print(json.dumps({"result": record["result"], "problems": problems,
                      "unit_known": len(unit["known_baseline"]), "unit_new": unit["new_or_worsened"],
                      "steps_new": steps_new, "others": [(o["name"], o["result"]) for o in others]}, indent=1))
    return 0 if not problems else 1


if __name__ == "__main__":
    raise SystemExit(main())
