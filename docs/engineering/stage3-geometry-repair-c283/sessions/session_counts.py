#!/usr/bin/env python3
"""Count the sessions' tool calls, errors, refusals, rejected candidates and interventions from their raw records (C283's copy of C282's; C283 TASK-030).

    python3 docs/engineering/stage3-geometry-repair-c283/sessions/session_counts.py SESSION_DIR [SESSION_DIR ...]

Reads each session directory's raw event stream (``stream.jsonl``: every tool_use of the client and the
tool_result that answered it) and its session record (``SESSION-RECORD.json``: the interventions and the
adapter's call log), outside the checkout, and prints the counts that evidence/SESSIONS.json states, with
each counted call listed by its number in the session. Independent of session_entry.py: it reads the
client's own stream, not the adapter's log, and checks that the two agree on the number of calls and on
the calls flagged as errors.

* an *error* is a tool_result with ``is_error`` set (the interface answered with an ``error`` object);
* a *refusal* is a result whose ``outcome`` is ``refused``; a *rejected candidate* is a refusal that names
  a ``candidate_revision`` (the candidate was built and validated, and not accepted);
* a *not found* is a ``reconcile`` whose outcome is ``not_found``;
* an *intervention* is an entry of the session record's ``interventions``.

Standard library only.
"""
from __future__ import annotations

import json
from pathlib import Path
import sys


def session(directory: Path) -> dict:
    record = json.loads((directory / "SESSION-RECORD.json").read_text(encoding="utf-8"))
    calls, results = [], {}
    for line in (directory / "stream.jsonl").read_text(encoding="utf-8").splitlines():
        event = json.loads(line)
        if event.get("type") == "assistant":
            calls += [c for c in event["message"]["content"] if c.get("type") == "tool_use"]
        elif event.get("type") == "user" and isinstance(event["message"]["content"], list):
            for c in event["message"]["content"]:
                if isinstance(c, dict) and c.get("type") == "tool_result":
                    content = c["content"]
                    text = content if isinstance(content, str) else "".join(x.get("text", "") for x in content)
                    results[c["tool_use_id"]] = (bool(c.get("is_error")), text)
    out = {"session": record["session"], "name": record["name"], "tool_calls": len(calls), "errors": [],
           "refusals": [], "rejected_candidates": [], "not_found": [], "unanswered": [],
           "interventions": len(record.get("interventions") or [])}
    for number, call in enumerate(calls, 1):
        if call["id"] not in results:
            out["unanswered"].append(number)
            continue
        flagged, text = results[call["id"]]
        try:
            body = json.loads(text)
        except ValueError:
            body = {}
        tool = call["name"].split("__")[-1]
        if flagged:
            out["errors"].append({"call": number, "tool": tool, "code": (body.get("error") or {}).get("code")})
        if body.get("outcome") == "refused":
            out["refusals"].append({"call": number, "tool": tool, "reason": body.get("reason")})
            if body.get("candidate_revision"):
                out["rejected_candidates"].append({"call": number, "candidate_revision": body["candidate_revision"]})
        if tool == "reconcile" and body.get("outcome") == "not_found":
            out["not_found"].append(number)
    log = [c for adapter in record.get("adapters", {}).values() for c in adapter.get("calls", [])
           if c.get("event") == "tool-call"]
    out["adapter_log_agrees"] = (len(log) == len(calls)
                                 and sum(1 for c in log if c.get("is_error")) == len(out["errors"]))
    return out


def counts(directories: list[Path]) -> dict:
    sessions = [session(d) for d in directories]
    total = {key: sum(len(s[key]) for s in sessions) for key in ("errors", "refusals", "rejected_candidates", "not_found")}
    return {"sessions": len(sessions), "tool_calls": sum(s["tool_calls"] for s in sessions), **total,
            "interventions": sum(s["interventions"] for s in sessions),
            "every_call_answered": all(not s["unanswered"] for s in sessions),
            "adapter_logs_agree": all(s["adapter_log_agrees"] for s in sessions), "by_session": sessions}


def main(argv: list[str]) -> int:
    print(json.dumps(counts([Path(a) for a in argv]), indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
