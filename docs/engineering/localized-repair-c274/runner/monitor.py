"""Follow an attempt's record while it grows, read-only (TASK-025, REQ-027).

    .venv/bin/python docs/engineering/localized-repair-c274/runner/monitor.py ATTEMPT_DIR [--once]

It opens `attempt.jsonl` for reading only and prints one line for each entry as it is written.
It holds no means to send anything to the model, to edit a workspace or to change the accepted
store: it imports none of the runner's tools, provider or store, and its only file handle is
opened read-only.
"""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import sys
import time


def describe(entry: dict) -> str:
    k, b = entry["kind"], entry["body"]
    if k == "model-response":
        calls = [x["name"] for x in b.get("blocks", []) if x.get("type") == "tool_call"]
        return f"model call {b['call']}: {', '.join(calls) or 'no tool call'}; tokens so far {b['counters']['tokens']}"
    if k == "tool-call":
        return f"tool {b['toolCallNumber']}: {b['name']} {json.dumps(b['arguments'], ensure_ascii=False)[:160]}" + ("" if b["executed"] else f" (not executed: {b['notExecutedReason']})")
    if k == "tool-result":
        return f"  result{' (error)' if b['isError'] else ''}: {b['text'][:160]!r}"
    if k == "candidate":
        return f"candidate {b['candidateId']}: {b['decision']['status']} ({b['decision']['reason']})"
    if k == "terminal":
        return f"END: {b['cause']} {b.get('limit') or b.get('incidentKind') or ''}; final {b['finalAcceptedRevision']}"
    return k


def follow(attempt_dir: Path, out=sys.stdout, once: bool = False, poll: float = 0.5, timeout: float | None = None):
    path = Path(attempt_dir) / "attempt.jsonl"
    started = time.monotonic()
    while not path.exists():
        if once or (timeout and time.monotonic() - started > timeout):
            return
        time.sleep(poll)
    fd = os.open(path, os.O_RDONLY)
    with os.fdopen(fd, "rb") as stream:
        buffer, done = b"", False
        while not done:
            chunk = stream.read()
            if chunk:
                buffer += chunk
                *lines, buffer = buffer.split(b"\n")
                for line in lines:
                    entry = json.loads(line)
                    print(f"{entry['seq']:4d} {entry['time_utc'][11:19]} {describe(entry)}", file=out, flush=True)
                    done = done or entry["kind"] == "finalization" and entry["body"].get("step") == "chain-head"
            elif once or (timeout and time.monotonic() - started > timeout):
                return
            else:
                time.sleep(poll)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("attempt_dir")
    parser.add_argument("--once", action="store_true", help="print what is there and stop")
    args = parser.parse_args()
    follow(Path(args.attempt_dir), once=args.once)
