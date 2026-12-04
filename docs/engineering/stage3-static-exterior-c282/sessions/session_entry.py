#!/usr/bin/env python3
"""Build a session's entry for evidence/SESSIONS.json from its raw records (C282; C277's form; this copy is C282's own, from C281's).

    python3 docs/engineering/stage3-static-exterior-c282/sessions/session_entry.py SESSION_DIR PHASE [EARLIER_SESSION_DIR ...]

EARLIER_SESSION_DIR names each earlier session whose store this session continued (for session 4,
the directories of sessions 1 to 3, in order), so that its edits are attributed to it.

Reads SESSION-RECORD.json, given.json and VERIFY.json (run verify_session.py first) of one session
directory outside the checkout and prints the entry in the form of session 1's: identity, limits,
outcome, the tool sequence, each adapter call's sizes and duration, every edit in the session's store
with who made it (``by``: the model in this session, the model in an earlier session, or the scripted
second client) and the store-read comparison of every part, the session code and whether the final report quotes it, and
the SHA-256 and size of each raw file. It names files by their place under OntoKin-local only.
Standard library only.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import sys


def attribute(edits: list, session: int, earlier: dict, second_client: dict | None) -> None:
    """Name who made each edit in the store: earlier maps a request id to the session that made it."""
    scripted = set()
    if second_client:
        scripted = {v for k, v in second_client.items() if k in ("request_id", "request_ids") for v in ([v] if isinstance(v, str) else v)}
    for edit in edits:
        rid = edit.get("request_id")
        if rid in earlier:
            edit["by"] = f"the model, session {earlier[rid]}"
        elif rid in scripted or (rid or "").startswith("second-client"):
            edit["by"] = "the scripted second client"
        else:
            edit["by"] = f"the model, session {session}"


def entry(directory: Path, phase: str, earlier: dict | None = None) -> dict:
    record = json.loads((directory / "SESSION-RECORD.json").read_text(encoding="utf-8"))
    given = json.loads((directory / "given.json").read_text(encoding="utf-8"))
    verify = json.loads((directory / "VERIFY.json").read_text(encoding="utf-8"))
    calls = [{"server": server, **{k: call.get(k) for k in ("event", "tool", "result_bytes", "envelope_bytes", "duration_s",
                                                             "is_error", "outcome", "image_bytes")}}
             for server, adapter in record.get("adapters", {}).items() for call in adapter.get("calls", [])]
    edits = []
    for server, project in verify["projects"].items():
        for edit in project["edits"]:
            edits.append({"project": server, **{k: edit.get(k) for k in (
                "request_id", "outcome", "source_lines_changed", "nodes", "glb_built_from_stored_source",
                "accepted_unchanged", "candidate_never_accepted", "diagnostic_codes", "expected_revision",
                "accepted_before", "accepted_after") if k in edit}})
    final = record.get("final_text") or ""
    attribute(edits, record["session"], earlier or {}, given.get("second_client"))
    raw = {}
    for name, label in (("stream.jsonl", "stream_jsonl"), ("SESSION-RECORD.json", "session_record"),
                        ("given.json", "given"), ("VERIFY.json", "verify")):
        data = (directory / name).read_bytes()
        raw[label] = {"sha256": hashlib.sha256(data).hexdigest(), "bytes": len(data)}
    return {"session": record["session"], "name": record["name"], "phase": phase, "started_utc": record["started_utc"],
            "model_reported_by_client": record.get("model_reported_by_client"), "client_version": record["client_version"],
            "effort": record["effort"], "repository_revision": record["repository_revision"],
            "interface_code_sha256": record["interface_code_sha256"],
            "interface_served_sha256": record.get("interface_served_sha256"), "projects": record["projects"],
            "contingency_of": record.get("contingency_of"), "contingency_reason": record.get("contingency_reason"),
            "token_ceilings_checked_afterwards": record.get("token_ceilings_checked_afterwards"),
            "start_revisions": record["start_revisions"], "second_client": given.get("second_client"),
            "limits": {"time_s": record["time_limit_s"], "tool_calls": record["tool_call_limit"]},
            "exit_status": record["exit_status"], "stopped_by": record["stopped_by"], "seconds": record["seconds"],
            "turns": record.get("turns"), "result": record.get("result_subtype"), "interventions": record["interventions"],
            "usage_reported_by_client": record.get("usage"),
            "tool_sequence": [step["tool"].replace("mcp__", "", 1) for step in record.get("sequence", []) if "tool" in step],
            "adapter_calls": calls, "edits_in_store": edits, "session_code": record["session_code"],
            "session_code_quoted_in_final_report": record["session_code"] in final,
            "verification": verify.get("record"), "store_checks": {
                server: {"artifact_bytes_match_recorded_sha256": project["artifact_bytes_match_recorded_sha256"],
                         "final_accepted": project["final_accepted"]} for server, project in verify["projects"].items()},
            "final_report": final, "raw": {"location_label": f"OntoKin-local/c282/sessions/{directory.name}/", **raw}}


def earlier_edits(directories: list) -> dict:
    """Map each request id that the model made in an earlier session to that session's number."""
    earlier = {}
    for directory in directories:
        made = entry(Path(directory), "", earlier)
        for edit in made["edits_in_store"]:
            if edit["by"] == f"the model, session {made['session']}":
                earlier[edit["request_id"]] = made["session"]
    return earlier


def main(argv=None) -> int:
    args = sys.argv[1:] if argv is None else argv
    print(json.dumps(entry(Path(args[0]), args[1], earlier_edits(args[2:])), indent=1, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
