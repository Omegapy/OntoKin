#!/usr/bin/env python3
"""C286 TASK-013: the executed protocol cases of 0.3, run and counted by what they send and receive (REQ-014).

    TMPDIR=... .venv/bin/python -B docs/engineering/authoring-repair-c286/checks/protocol_cases.py \
        --log ../OntoKin-local/c286/runs/protocol-cases-N.log \
        --record docs/engineering/authoring-repair-c286/evidence/PROTOCOL-CASES.json

Runs the executed protocol cases (``tests/test_authoring_mcp_cases*.py``: each starts the adapter as a child process
and talks to it with a scripted client; no model) in a child Python process, verbosely, with the scripted client's
``send`` and ``receive`` observed: every ``tools/call`` that a case sends, every ``notifications/cancelled``, and for
each answer its outcome, reason and error code. A case is counted under each operation that it called, and under each
failure or retry that its own traffic shows:

- stale revision: an answer refused with reason ``stale_revision``;
- invalid candidate refused whole: an answer refused with reason ``invalid_candidate``;
- outcome not known, settled: an answer with outcome ``unknown`` for a request_id, and a later answer for the same
  request_id that is accepted, refused or cancelled;
- same request at most once: a request_id sent again after an accepted answer for it, or refused as
  ``request_id_reused``;
- cancellation: a ``notifications/cancelled`` sent, or an answer with outcome ``cancelled``;
- time limit: an answer whose error code or reason is ``timeout``;
- result bound or paging: an answer with ``next_cursor``, or the error ``result_too_large`` or ``invalid_cursor``;
- protocol error: a JSON-RPC error answer.

The count stands beside the 39 test methods of the capture (the base revision ``7bba2214``). A skipped case proves
nothing and is listed as skipped.
"""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import time
import unittest

HERE = Path(__file__).resolve().parent
SCOPE = HERE.parent
ROOT = SCOPE.parents[2]
BASE = "7bba2214"
PATTERN = "test_authoring_mcp_cases*.py"
KINDS = ("stale revision", "invalid candidate refused whole", "outcome not known, settled",
         "same request at most once", "cancellation", "time limit", "result bound or paging", "protocol error")
CHANGING = ("edit", "instantiate", "replace")


# -- the child: run the cases with the client observed ------------------------------------------------------------
def child(observations: Path) -> int:
    sys.path.insert(0, str(ROOT))
    sys.path.insert(0, str(ROOT / "tests"))
    from ontokin.authoring.mcp_client import StdioClient
    seen: dict = {"current": None, "cases": {}}
    send, receive = StdioClient.send, StdioClient.receive

    def log(entry: dict) -> None:
        if seen["current"] is not None:
            seen["cases"].setdefault(seen["current"], []).append(entry)

    def observed_send(self, message: dict) -> None:
        params = message.get("params") or {}
        if message.get("method") == "tools/call":
            arguments = params.get("arguments") or {}
            self.__dict__.setdefault("_sent", {})[message.get("id")] = (params.get("name"), arguments.get("request_id")
                                                                        if isinstance(arguments, dict) else None)
            log({"sent": params.get("name"), "id": message.get("id"),
                 "request_id": arguments.get("request_id") if isinstance(arguments, dict) else None})
        elif message.get("method") == "notifications/cancelled":
            log({"sent": "notifications/cancelled"})
        return send(self, message)

    def observed_receive(self):
        reply, raw = receive(self)
        tool, request_id = self.__dict__.get("_sent", {}).get(reply.get("id"), (None, None))
        if tool is not None:
            if "error" in reply:
                log({"received": tool, "request_id": request_id, "rpc_error": reply["error"].get("code")})
            else:
                body = (reply.get("result") or {}).get("structuredContent") or {}
                log({"received": tool, "request_id": request_id, "outcome": body.get("outcome"),
                     "reason": body.get("reason"), "error": (body.get("error") or {}).get("code"),
                     "next_cursor": bool(body.get("next_cursor") or (body.get("changed_parts") or {}).get("next_cursor"))})
        return reply, raw

    StdioClient.send, StdioClient.receive = observed_send, observed_receive

    class Result(unittest.TextTestResult):
        def startTest(self, test):
            seen["current"] = test.id()
            super().startTest(test)

        def stopTest(self, test):
            super().stopTest(test)
            seen["current"] = None

    suite = unittest.defaultTestLoader.discover(str(ROOT / "tests"), pattern=PATTERN, top_level_dir=str(ROOT / "tests"))
    every = [t.id() for t in _tests(suite)]  # before the run: a suite lets go of each test once it has run
    runner = unittest.TextTestRunner(verbosity=2, resultclass=Result)
    result = runner.run(suite)
    outcomes = {}
    for test, _ in result.failures:
        outcomes[test.id()] = "FAIL"
    for test, _ in result.errors:
        outcomes[test.id()] = "ERROR"
    for test, reason in result.skipped:
        outcomes[test.id()] = f"skipped: {reason}"
    observations.write_text(json.dumps({"tests": every, "outcomes": outcomes, "traffic": seen["cases"],
                                        "ran": result.testsRun}), encoding="utf-8")
    return 0 if result.wasSuccessful() else 1


def _tests(suite):
    for item in suite:
        if isinstance(item, unittest.TestSuite):
            yield from _tests(item)
        else:
            yield item


# -- the parent: count ---------------------------------------------------------------------------------------------
def kinds_of(traffic: list) -> dict:
    """{operation: [kind, ...]} and the case's kinds, from its traffic."""
    by_op: dict = {}
    answers: dict = {}
    for entry in traffic:
        if entry.get("sent") == "notifications/cancelled":
            by_op.setdefault("(cancellation)", set()).add("cancellation")
            continue
        if "sent" in entry:
            rid = entry.get("request_id")
            if rid and any(a.get("outcome") == "accepted" for a in answers.get(rid, [])):
                by_op.setdefault(entry["sent"], set()).add("same request at most once")
            by_op.setdefault(entry["sent"], set())
            continue
        op, rid = entry["received"], entry.get("request_id")
        kinds = by_op.setdefault(op, set())
        if entry.get("rpc_error") is not None:
            kinds.add("protocol error")
            continue
        if entry.get("reason") == "stale_revision":
            kinds.add("stale revision")
        if entry.get("reason") == "invalid_candidate":
            kinds.add("invalid candidate refused whole")
        if entry.get("reason") == "request_id_reused":
            kinds.add("same request at most once")
        if entry.get("outcome") == "cancelled":
            kinds.add("cancellation")
        if "timeout" in (entry.get("error"), entry.get("reason")):
            kinds.add("time limit")
        if entry.get("next_cursor") or entry.get("error") in ("result_too_large", "invalid_cursor"):
            kinds.add("result bound or paging")
        if rid and entry.get("outcome") in ("accepted", "refused", "cancelled") and \
                any(a.get("outcome") == "unknown" for a in answers.get(rid, [])):
            kinds.add("outcome not known, settled")
        if rid:
            answers.setdefault(rid, []).append(entry)
    return {op: sorted(k) for op, k in by_op.items()}


def base_methods() -> int:
    names = subprocess.run(["git", "ls-tree", "--name-only", BASE, "tests/"], cwd=ROOT, capture_output=True,
                           text=True).stdout.split()
    count = 0
    for name in names:
        if Path(name).match(PATTERN):
            text = subprocess.run(["git", "show", f"{BASE}:{name}"], cwd=ROOT, capture_output=True, text=True).stdout
            count += len(re.findall(r"^    def test_", text, flags=re.M))
    return count


def git(*args: str) -> str:
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True).stdout.strip()


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--log", type=Path, help="the verbose log, outside every checkout")
    parser.add_argument("--record", type=Path)
    parser.add_argument("--child", type=Path, help=argparse.SUPPRESS)
    args = parser.parse_args(argv)
    if args.child:
        return child(args.child)
    if args.log is None:
        parser.error("--log is required")
    sys.path.insert(0, str(ROOT))
    from ontokin.authoring import INTERFACE_ID, interface_code_sha256, registry
    observations = args.log.resolve().with_suffix(".observed.json")
    started = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    began = time.monotonic()
    run = subprocess.run([str(ROOT / ".venv/bin/python"), "-B", str(Path(__file__).resolve()), "--child",
                          str(observations)], cwd=ROOT, capture_output=True, text=True, env=os.environ.copy())
    args.log.write_text(run.stderr + run.stdout, encoding="utf-8")
    seen = json.loads(observations.read_text(encoding="utf-8"))
    cases = []
    for test in seen["tests"]:
        per_op = kinds_of(seen["traffic"].get(test, []))
        cases.append({"case": test, "result": seen["outcomes"].get(test, "ok"),
                      "operations": sorted(op for op in per_op if not op.startswith("(")),
                      "kinds": sorted({k for ks in per_op.values() for k in ks}), "by_operation": per_op,
                      "tool_calls": sum("sent" in e and e["sent"] != "notifications/cancelled"
                                        for e in seen["traffic"].get(test, []))})
    record = {
        "record": "C286 TASK-013: the executed protocol cases of ontokin.author/0.3, counted by their traffic",
        "note": "Each case starts the adapter as a child process and talks to it with a scripted client; no model.",
        "interface": INTERFACE_ID, "interface_code_sha256": interface_code_sha256(),
        "code_revision": git("rev-parse", "HEAD"),
        "uncommitted_at_run": git("status", "--porcelain", "--", "ontokin", "tests").splitlines(),
        "command": "TMPDIR=... .venv/bin/python -B docs/engineering/authoring-repair-c286/checks/protocol_cases.py "
                   "--log ../OntoKin-local/c286/runs/protocol-cases-N.log --record "
                   "docs/engineering/authoring-repair-c286/evidence/PROTOCOL-CASES.json",
        "cases_run": f"tests/{PATTERN}, verbose, with the scripted client observed (this script's child)",
        "started_utc": started, "seconds": round(time.monotonic() - began, 1), "exit": run.returncode,
        "summary_line": next((l for l in run.stderr.splitlines()[::-1] if l.startswith("Ran ")), None),
        "methods_now": len(cases), "methods_of_the_capture": base_methods(), "capture_revision": BASE,
        "passed": sum(c["result"] == "ok" for c in cases),
        "skipped": [c["case"] for c in cases if c["result"].startswith("skipped")],
        "not_passed": [c["case"] for c in cases if c["result"] != "ok"],
        "listed_operations": registry.operations("model"),
        "cases_by_operation": {op: sum(op in c["operations"] for c in cases) for op in registry.OPERATIONS},
        "cases_by_kind": {kind: sum(kind in c["kinds"] for c in cases) for kind in KINDS},
        "changing_operations": {op: {kind: sum(kind in c["by_operation"].get(op, []) for c in cases) for kind in KINDS}
                                for op in CHANGING},
        "cases": cases}
    text = json.dumps(record, indent=1, ensure_ascii=False) + "\n"
    for marker in ("/Users/", "/Volumes/", "/private/"):
        if marker in text:
            raise SystemExit(f"a machine path ({marker}) would be recorded")
    if args.record:
        args.record.write_text(text, encoding="utf-8")
    print(json.dumps({k: record[k] for k in ("methods_now", "methods_of_the_capture", "passed", "skipped", "exit",
                                             "summary_line", "changing_operations")}, indent=1))
    return 0 if run.returncode == 0 and not record["skipped"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
