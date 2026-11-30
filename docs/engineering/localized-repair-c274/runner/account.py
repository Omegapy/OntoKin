"""The account of how a thread used its route's functions, from its record alone (TASK-025, REQ-028).

    .venv/bin/python docs/engineering/localized-repair-c274/runner/account.py ATTEMPT_DIR [--json]

It lists in order each function the thread called with its arguments, what came back, each
diagnostic, and what the thread did next, and the offered functions that it never used. The
form is the same for both routes. Everything in it is a recorded fact; a reading of why the
model acted belongs in `readings`, which this command leaves empty and marks as the local
agent's reading when one is added.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import re

OFFERED = {"ontokin": ["read_file", "inspect", "validate", "edit", "refuse"],
           "blender_python": ["read_file", "edit_file", "build", "submit", "refuse"]}


def diagnostics_of(text: str) -> list[str]:
    found = []
    try:
        doc = json.loads(text)
        found += [f"{d.get('code')}: {d.get('message')}" for d in doc.get("diagnostics") or []]
        if doc.get("protocol_error"):
            found.append(f"protocol_error: {doc['protocol_error']}")
    except (ValueError, AttributeError):
        pass
    found += [line for line in text.splitlines() if "C273-REFUSAL" in line or line.startswith("error:")]
    return found


def account(attempt_dir: Path) -> dict:
    entries = [json.loads(l) for l in (Path(attempt_dir) / "attempt.jsonl").read_bytes().splitlines()]
    start = next(e["body"] for e in entries if e["kind"] == "attempt-start")
    # The toy task's record (schema ontokin.c274.toy-task/1) has no attempt identifier and offers its own tool.
    toy = "attemptId" not in start
    route = "toy task" if toy else start["attemptId"]["routeId"]
    offered = [t["name"] for t in start.get("tools", [])] if toy else OFFERED[route]
    calls = [e["body"] for e in entries if e["kind"] == "tool-call"]
    results = {e["body"]["toolCallId"]: e["body"] for e in entries if e["kind"] == "tool-result"}
    candidates = {e["body"]["toolCallId"]: e["body"] for e in entries if e["kind"] == "candidate"}
    terminal = next((e["body"] for e in entries if e["kind"] == "terminal"), None)
    steps = []
    for i, c in enumerate(calls):
        r = results.get(c["toolCallId"])
        nxt = calls[i + 1]["name"] if i + 1 < len(calls) else (f"ended: {terminal['cause']}" if terminal else "unfinished")
        steps.append({"n": c["toolCallNumber"], "function": c["name"], "kind": c["kind"], "arguments": c["arguments"],
                      "executed": c["executed"], "notExecutedReason": c.get("notExecutedReason"),
                      "returned": (r["text"][:600] if r else None), "error": (r["isError"] if r else None),
                      "shortened": (r.get("shortened") if r else None),
                      "diagnostics": diagnostics_of(r["text"]) if r else [],
                      "decision": (candidates[c["toolCallId"]]["decision"]["status"] + " (" +
                                   candidates[c["toolCallId"]]["decision"]["reason"] + ")") if c["toolCallId"] in candidates else None,
                      "next": nxt})
    used = {c["name"] for c in calls}
    texts = [b["text"] for e in entries if e["kind"] == "model-response" for b in e["body"]["blocks"] if b.get("type") == "text"]
    return {"schema": "ontokin.c274.usage-account/1", "opaqueId": start.get("opaqueId", "toy task"), "route": route,
            "case": "toy" if toy else start["attemptId"]["caseId"], "steps": steps,
            "offeredNeverUsed": [name for name in offered if name not in used],
            "modelText": texts, "terminal": terminal,
            "readings": {"note": "statements about why the model acted are the local agent's reading, not recorded facts", "items": []}}


def render(doc: dict) -> str:
    lines = [f"# Account of {doc['opaqueId']} ({doc['route']}, {doc['case']})", ""]
    for s in doc["steps"]:
        lines.append(f"{s['n']}. `{s['function']}` ({s['kind']}) {json.dumps(s['arguments'], ensure_ascii=False)[:300]}")
        if not s["executed"]:
            lines.append(f"   not executed: {s['notExecutedReason']}")
        else:
            returned = re.sub(r"\s+", " ", s["returned"] or "")[:240]
            lines.append(f"   returned{' an error' if s['error'] else ''}{' (shortened)' if s['shortened'] else ''}: {returned}")
        for d in s["diagnostics"][:5]:
            lines.append(f"   diagnostic: {d[:240]}")
        if s["decision"]:
            lines.append(f"   decision: {s['decision']}")
        lines.append(f"   next: {s['next']}")
    lines += ["", f"Offered and never used: {', '.join(doc['offeredNeverUsed']) or 'none'}",
              f"End: {doc['terminal']['cause'] if doc['terminal'] else 'unfinished'}", "",
              "Readings (the local agent's, not recorded facts): none"]
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("attempt_dir")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    doc = account(Path(args.attempt_dir))
    print(json.dumps(doc, indent=1, ensure_ascii=False) if args.json else render(doc))
