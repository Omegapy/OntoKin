#!/usr/bin/env python3
"""Derive the committed evidence of the C276 model sessions from their raw records (TASK-033).

Reads each session directory's given.json, SESSION-RECORD.json, adapter.log and VERIFY.json (all
outside Git) and writes evidence/SESSIONS.json: for each session the model identity that the
client reports, every tool call with its result bytes, envelope bytes and duration, every
refusal, error and repeated call, the time from each accepted edit to the delivery of the preview
that followed it, the verification of the stored bytes, and the SHA-256 of each raw file. It
refuses to write when the output would contain an email address or a home-directory path.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
EVIDENCE = HERE.parent / "evidence" / "SESSIONS.json"
EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
HOME = re.compile(r"/Users/[^/\s\"]+|/home/[^/\s\"]+")


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def session(directory: Path) -> dict:
    given = json.loads((directory / "given.json").read_text())
    record = json.loads((directory / "SESSION-RECORD.json").read_text())
    verify = json.loads((directory / "VERIFY.json").read_text())
    log = [json.loads(line) for line in (directory / "adapter.log").read_text().splitlines() if line.strip()]
    calls, edits, seen = [], [], {}
    for entry in log:
        if entry.get("event") != "tool-call":
            continue
        calls.append({"tool": entry["tool"], "result_bytes": entry["result_bytes"], "envelope_bytes": entry["envelope_bytes"],
                      "duration_s": entry["duration_s"], "is_error": entry["is_error"], "outcome": entry.get("outcome"),
                      "image_bytes": entry.get("image_bytes"), "t": entry["t"]})
    arguments = [c for c in record["sequence"] if "tool" in c]
    for index, call in enumerate(calls):
        if index < len(arguments):
            call["arguments"] = arguments[index]["arguments"]
            key = json.dumps([call["tool"], call["arguments"]], sort_keys=True)
            call["repeat_of_call"] = seen.get(key)
            seen.setdefault(key, index + 1)
    latency = []
    for index, call in enumerate(calls):
        if call["tool"] == "edit" and call.get("outcome") == "accepted":
            following = next((c for c in calls[index + 1:] if c["tool"] == "preview" and not c["is_error"]), None)
            if following is not None:
                latency.append({"edit_call": index + 1, "preview_call": calls.index(following) + 1,
                                "seconds_from_edit_result_to_preview_delivery": round(following["t"] - call["t"], 2),
                                "preview_render_s": following["duration_s"]})
    for call in calls:
        call.pop("t")
    texts = [c["text"] for c in record["sequence"] if "text" in c]
    out = {"session": given["session"], "name": given["name"], "instructions_file": given["instructions_file"],
           "model_reported_by_client": record["model_reported_by_client"], "client_version": record["client_version"],
           "effort": record["effort"], "protocol": record["protocol"], "start_revision": given["start_revision"],
           "accepted_before_session": given["accepted_before_session"], "second_client": given["second_client"],
           "limits": {"time_s": given["time_limit_s"], "tool_calls": given["tool_call_limit"]},
           "exit_status": record["exit_status"], "stopped_by": record["stopped_by"], "seconds": record["seconds"],
           "turns": record["turns"], "result": record["result_subtype"], "interventions": record["interventions"],
           "usage_reported_by_client": record.get("usage"),
           "tool_calls": calls, "tool_call_count": len(calls),
           "errors": [{"call": i + 1, "tool": c["tool"]} for i, c in enumerate(calls) if c["is_error"]],
           "refusals": [{"call": i + 1, "outcome": c["outcome"]} for i, c in enumerate(calls)
                        if c["tool"] == "edit" and c["outcome"] not in ("accepted", None)],
           "edit_to_preview": latency, "model_text_between_calls": texts,
           "final_report": record["final_text"], "session_code_quoted_in_final_report": record["session_code"] in (record["final_text"] or ""),
           "verification_of_stored_bytes": verify,
           "raw_files": {name: sha(directory / name) for name in ("given.json", "stream.jsonl", "stderr.log", "adapter.log",
                                                                   "SESSION-RECORD.json", "VERIFY.json", "mcp.json")}}
    return out


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("session_dirs", nargs="+", type=Path)
    args = parser.parse_args(argv)
    sessions = [session(d) for d in args.session_dirs]
    document = {"schema": "ontokin.c276.sessions/1", "location_label": "../OntoKin-local/c276/sessions/",
                "note": "Usability evidence of one model on one host with these objects; not a comparison with any other workflow.",
                "sessions": sessions}
    text = json.dumps(document, indent=1, ensure_ascii=False)
    for pattern, what in ((EMAIL, "an email address"), (HOME, "a home-directory path")):
        if pattern.search(text):
            raise SystemExit(f"refused: the derived evidence would contain {what}: {pattern.search(text).group(0)[:12]}...")
    EVIDENCE.write_text(text + "\n", encoding="utf-8")
    for s in sessions:
        print(s["session"], s["name"], s["tool_call_count"], "calls", s["seconds"], "s", s["result"],
              "code quoted:", s["session_code_quoted_in_final_report"], "latency:", s["edit_to_preview"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
