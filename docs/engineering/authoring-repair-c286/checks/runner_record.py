#!/usr/bin/env python3
"""C286 TASK-016: the record of the scope's runner, sequence script and breakdown (REQ-012; DEC-009).

    TMPDIR=... .venv/bin/python -B docs/engineering/authoring-repair-c286/checks/runner_record.py \
        --log ../OntoKin-local/c286/runs/runner-tests-N.log \
        --c285-attempts ../OntoKin-local/c285/attempts \
        --c285-breakdown ../OntoKin-local/c286/baseline/breakdown-c285-measured.json \
        --record docs/engineering/authoring-repair-c286/evidence/RUNNER-TESTS.json

It runs ``runner/test_runner.py`` verbosely (the runner with scripted stand-ins for the client, the sequence script
with a stand-in for the runner; no model), runs the scope's breakdown on C285's 60 measured attempts and compares its
figures with C285's breakdown of the same attempts (BEFORE.json names that output and its SHA-256), checks that the
copies' sources keep their bytes against the base revision, and records every difference between each program and
the file it was copied from: the named differences below, and the size of each unified diff.
"""
from __future__ import annotations

import argparse
import difflib
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
SCOPE = HERE.parent
ROOT = SCOPE.parents[2]
BASE = "7bba2214"
PAIRS = {
    "runner": ("docs/engineering/route-comparison-c284/runner/run_attempt.py",
               "docs/engineering/authoring-repair-c286/runner/run_attempt.py"),
    "runner_tests": ("docs/engineering/route-comparison-c284/runner/test_run_attempt.py",
                     "docs/engineering/authoring-repair-c286/runner/test_runner.py"),
    "sequence": ("docs/engineering/measured-pilot-c285/driver/run_sequence.py",
                 "docs/engineering/authoring-repair-c286/runner/run_sequence.py"),
    "breakdown": ("docs/engineering/measured-pilot-c285/checks/breakdown.py",
                  "docs/engineering/authoring-repair-c286/checks/breakdown.py"),
}
DIFFERENCES = {
    "runner": [
        "Paths: the manifest, the starting states, the statements, the system text, the assemblies and the scorer are "
        "read from C284's directory, read only; the runner lies in the scope's directory.",
        "The OntoKin route only (ROUTES = ('ontokin',)): the Blender/Python route's preparation, served document, "
        "closure check and state collection are removed; this scope starts no attempt of that route.",
        "The interface's identity (ontokin.author/0.3, interface_code_sha256 and the tools listed by default) is "
        "recorded in place of the check of the frozen served hash (FROZEN_SERVED_SHA256, C283's interface_freeze).",
        "--use development|after in place of --measured and --freeze: a development attempt admits a practice case, an "
        "attempt of the after-measurement a spent variant and needs --candidate (CANDIDATE.json), whose interface and "
        "code identity must equal the current ones; the freeze record's identity comparison is removed.",
        "The allowed tools are the nine of 0.3's default listing (registry.operations('model')) in place of C284's "
        "thirteen (OK_TOOLS).",
        "The schemas of given.json, ATTEMPT-RECORD.json, VERDICTS.json and SECOND-COPY.json are ontokin.c286.*, and "
        "given.json and the record carry 'use' (and 'measured', true for an attempt of the after-measurement).",
        "The module's description.",
    ],
    "runner_kept": [
        "The client's command line (argv), its environment and the output cap of each call, the system text and the "
        "statement as the only input, the limits of each kind and their checks, the run loop, the pairing of calls "
        "and results, the usage, the causes of the end, the scorer's verdicts (C284's scorer, unchanged), the "
        "collection of the accepted states, the second copy and the labels that replace the home directory and the "
        "user name are C284's, unchanged.",
    ],
    "runner_tests": [
        "The OntoKin route only; the stand-in client reads design in place of state, which 0.3 does not list.",
        "The dry run checks the interface's identity, the default listing and the allowed tools in place of the "
        "served hash, and that the adapter is the worktree's in its default listing.",
        "New refusals: a spent variant for a development attempt, a practice case for the after-measurement, an "
        "attempt of the after-measurement without the candidate's record or with another code identity, and the "
        "Blender route; an attempt with the candidate's identity is prepared. The freeze record's tests are removed.",
        "A changed system text is refused (C284 tested a changed statement and starting source).",
        "The sequence script's tests (SequenceScript), with a stand-in for the runner.",
    ],
    "sequence": [
        "The authorized numbers and the ceiling are read from the committed record evidence/AUTHORIZATION.json "
        "(TASK-017), which must be in HEAD as it stands; without it, or with authorized: false, nothing starts. init "
        "takes no numbers.",
        "Uses: development (the ten practice cases in the manifest's order once, or those given with --only as new "
        "slots, D01 onwards), after (C284's pilot order for the OntoKin route: three rounds over the ten spent "
        "variants, A01 to A30) and a second after-measurement (--second, B01 onwards), which follows a first.",
        "No freeze check and no SHA-256 of the pilot plan's sequence (the scope builds no freeze); before a launch it "
        "requires a checkout with no tracked change, the kept client's SHA-256 named by the authorization and, for the "
        "after-measurement, the candidate's record.",
        "Stops added: the authorized number of the use, the further launches used up (each launch that started no "
        "attempt uses one) and the ceiling of counted tokens over every started attempt of the scope.",
        "The runner is the scope's, started with --use and, for the after-measurement, --candidate; the launch-check "
        "subcommand is removed.",
        "The ledger's schema (ontokin.c286.ledger/1), its counts by use and its record of the preflights.",
        "The module's description.",
    ],
    "sequence_kept": [
        "Each launch is written to the ledger before it starts and completed from the runner's exit status and the "
        "attempt's record; the stops at client_error and runner_error, at a refused launch, at a runner that ends "
        "without a record, at a tool or server besides the route's, at a second copy that disagrees, at the stop "
        "file, at the time given and at a signal; no stop at time_limit, tool_call_limit or ceiling_exceeded; a "
        "launch that started no attempt; the resume by the owner's decision at the first slot that has not started; "
        "the comparison of the second copy; the line printed for each launch.",
    ],
    "breakdown": "BREAKDOWN-KINDS.md, section 'Differences from C285's breakdown'.",
}
CASE = re.compile(r"(test_\w+) \(([\w.]+)\.(\w+)\.\1\)")
OUTCOME = re.compile(r"\.\.\. ?(ok|FAIL|ERROR|skipped[^\n]*)|^(ok|FAIL|ERROR)$", re.M)


def outcomes(log: str) -> dict:
    found = list(CASE.finditer(log))
    out = {}
    for here, following in zip(found, found[1:] + [None]):
        method, module, cls = here.groups()
        result = OUTCOME.search(log[here.end():following.start() if following else len(log)])
        out[f"{cls}.{method}"] = (result.group(1) or result.group(2)) if result else "?"
    return out


def git(*args: str) -> str:
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True).stdout.strip()


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--log", type=Path, required=True)
    parser.add_argument("--c285-attempts", type=Path, required=True)
    parser.add_argument("--c285-breakdown", type=Path, required=True)
    parser.add_argument("--record", type=Path)
    args = parser.parse_args(argv)
    python = str(ROOT / ".venv/bin/python")
    started = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    began = time.monotonic()
    tests = subprocess.run([python, "-B", "-m", "unittest", "-v", "test_runner.py"], cwd=SCOPE / "runner",
                           capture_output=True, text=True)
    args.log.write_text(tests.stderr + tests.stdout, encoding="utf-8")
    results = outcomes(tests.stderr)
    out = args.log.with_name(args.log.stem + "-breakdown-on-c285.json")
    breakdown = subprocess.run([python, "-I", "-B", str(HERE / "breakdown.py"), "--ledger",
                                str(ROOT / "docs/engineering/measured-pilot-c285/evidence/LEDGER.json"), "--attempts",
                                str(args.c285_attempts), "--use", "measured", "--output", str(out)],
                               cwd=ROOT, capture_output=True, text=True)
    mine, theirs = json.loads(out.read_text(encoding="utf-8")), json.loads(args.c285_breakdown.read_text(encoding="utf-8"))
    before = json.loads((SCOPE / "evidence/BEFORE.json").read_text(encoding="utf-8"))
    sources_kept = {source: subprocess.run(["git", "diff", "--quiet", BASE, "--", source], cwd=ROOT).returncode == 0
                    for source, _ in PAIRS.values()}
    diffs = {}
    for name, (source, copy) in PAIRS.items():
        a = (ROOT / source).read_text(encoding="utf-8").splitlines()
        b = (ROOT / copy).read_text(encoding="utf-8").splitlines()
        lines = [l for l in difflib.unified_diff(a, b, lineterm="", n=0) if l[:1] in "+-" and l[:3] not in ("+++", "---")]
        diffs[name] = {"source": source, "copy": copy, "source_sha256": sha256(ROOT / source),
                       "copy_sha256": sha256(ROOT / copy), "lines_removed": sum(l.startswith("-") for l in lines),
                       "lines_added": sum(l.startswith("+") for l in lines),
                       "source_lines": len(a), "copy_lines": len(b)}
    record = {
        "record": "C286 TASK-016: the scope's runner, sequence script and breakdown, tested without a model",
        "note": "Stand-ins for the client and for the runner; no model is called.",
        "code_revision": git("rev-parse", "HEAD"),
        "uncommitted_at_run": git("status", "--porcelain", "--", str(SCOPE), "ontokin").splitlines(),
        "started_utc": started, "seconds": round(time.monotonic() - began, 1),
        "tests": {"command": "cd docs/engineering/authoring-repair-c286/runner && TMPDIR=... ../../../../.venv/bin/python "
                             "-B -m unittest -v test_runner.py",
                  "exit": tests.returncode,
                  "summary_line": next((l for l in tests.stderr.splitlines()[::-1] if l.startswith("Ran ")), None),
                  "passed": sum(r == "ok" for r in results.values()),
                  "skipped": [k for k, r in results.items() if r.startswith("skipped")],
                  "not_passed": [k for k, r in results.items() if r != "ok"], "cases": results},
        "breakdown_on_c285": {
            "command": ".venv/bin/python -I -B docs/engineering/authoring-repair-c286/checks/breakdown.py --ledger "
                       "docs/engineering/measured-pilot-c285/evidence/LEDGER.json --attempts ../OntoKin-local/c285/attempts "
                       "--use measured --output ../OntoKin-local/c286/runs/<this log's stem>-breakdown-on-c285.json",
            "exit": breakdown.returncode, "attempts": len(mine["rows"]),
            "c285_breakdown_sha256": sha256(args.c285_breakdown),
            "c285_breakdown_sha256_in_before": before["measured_c285"]["output_sha256"],
            "rows_equal": mine["rows"] == theirs["rows"], "by_route_equal": mine["by_route"] == theirs["by_route"],
            "by_route_and_task_kind_equal": mine["by_route_and_task_kind"] == theirs["by_route_and_task_kind"]},
        "sources_keep_their_bytes_against_the_base": sources_kept,
        "c284_tree": git("rev-parse", "HEAD:docs/engineering/route-comparison-c284"),
        "c285_tree": git("rev-parse", "HEAD:docs/engineering/measured-pilot-c285"),
        "c284_tree_at_base": git("rev-parse", f"{BASE}:docs/engineering/route-comparison-c284"),
        "c285_tree_at_base": git("rev-parse", f"{BASE}:docs/engineering/measured-pilot-c285"),
        "differences": DIFFERENCES, "diffs": diffs,
        "breakdown_kinds": "BREAKDOWN-KINDS.md"}
    record["passed"] = (tests.returncode == 0 and not record["tests"]["skipped"] and not record["tests"]["not_passed"]
                        and all(record["breakdown_on_c285"][k] for k in ("rows_equal", "by_route_equal",
                                                                          "by_route_and_task_kind_equal"))
                        and record["breakdown_on_c285"]["c285_breakdown_sha256"]
                        == record["breakdown_on_c285"]["c285_breakdown_sha256_in_before"]
                        and all(sources_kept.values()) and record["c284_tree"] == record["c284_tree_at_base"]
                        and record["c285_tree"] == record["c285_tree_at_base"])
    text = json.dumps(record, indent=1, ensure_ascii=False) + "\n"
    for marker in ("/Users/", "/Volumes/", "/private/"):
        if marker in text:
            raise SystemExit(f"a machine path ({marker}) would be recorded")
    if args.record:
        args.record.write_text(text, encoding="utf-8")
    print(json.dumps({k: record[k] for k in ("passed", "sources_keep_their_bytes_against_the_base")}
                     | {"tests": {k: record["tests"][k] for k in ("exit", "summary_line", "passed", "not_passed")},
                        "breakdown": record["breakdown_on_c285"]}, indent=1))
    return 0 if record["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
