#!/usr/bin/env python3
"""Write evidence/SESSIONS.json from the judged sessions' raw records (C283, TASK-030; REQ-020, REQ-021).

    python3 docs/engineering/stage3-geometry-repair-c283/sessions/write_sessions.py --sessions ../OntoKin-local/c283/sessions \
        --record docs/engineering/stage3-geometry-repair-c283/evidence/SESSIONS.json [--archive FILE]

C282's SESSIONS.json in C283's form. Each session's entry is ``session_entry.entry`` (run ``verify_session.py`` first);
the counts are ``session_counts.counts``, read independently from the client's own stream; the second copy of each
session's raw records is its ``SECOND-COPY.json``; ``--archive`` adds the archive's inventory (a JSON object).

``ceilings_derived_from`` names the measured sessions that the ceilings derive from (REQ-020): C282's five judged
sessions, read here from C282's own SESSIONS.json (which keeps its bytes): each one's tool calls, seconds, output and
cache-read tokens, beside the C283 ceilings of ``launch_session.SESSIONS``. ``within_ceilings`` gives, for each C283
session, each measure beside its ceiling.

Standard library only. Names no machine path.
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
SCOPE = HERE.parent
C282_SESSIONS = SCOPE.parent / "stage3-static-exterior-c282" / "evidence" / "SESSIONS.json"
PHASES = {1: "body", 2: "detail", 3: "edits", 4: "recoveries", 5: "enclosure"}


def load(name: str):
    spec = importlib.util.spec_from_file_location(name, HERE / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def measured(entry: dict) -> dict:
    usage = entry.get("usage_reported_by_client") or {}
    return {"tool_calls": len(entry.get("tool_sequence") or []), "seconds": entry.get("seconds"),
            "output_tokens": usage.get("output_tokens"), "cache_read_tokens": usage.get("cache_read_input_tokens")}


def derived_from(launcher) -> dict:
    c282 = json.loads(C282_SESSIONS.read_text(encoding="utf-8"))
    return {"source": "C282's evidence/SESSIONS.json (keeps its bytes), its five judged sessions as measured",
            "source_sha256": "sha256:" + hashlib.sha256(C282_SESSIONS.read_bytes()).hexdigest(),
            "c282_measured": [{"session": e["session"], "name": e["name"], **measured(e)} for e in c282["sessions"]],
            "c283_ceilings": {str(n): {"name": s["name"], "time_limit_s": s["time_limit_s"],
                                       "tool_call_limit": s["tool_call_limit"], "tokens": s["tokens"]}
                              for n, s in launcher.SESSIONS.items()},
            "rule": "each ceiling stands above the measured session of the same plan (OWNER-DECISIONS.md, TASK-002)"}


def within(entry: dict, ceilings: dict) -> dict:
    m = measured(entry)
    limits = {"tool_calls": ceilings["tool_call_limit"], "seconds": ceilings["time_limit_s"],
              "output_tokens": ceilings["tokens"]["output"], "cache_read_tokens": ceilings["tokens"]["cache_read"]}
    return {k: {"measured": m[k], "ceiling": limits[k], "within": m[k] is not None and m[k] <= limits[k]} for k in limits}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--sessions", type=Path, required=True)
    parser.add_argument("--record", type=Path, required=True)
    parser.add_argument("--archive", type=Path)
    args = parser.parse_args(argv)
    launcher, entry_mod, counts_mod = load("launch_session"), load("session_entry"), load("session_counts")
    dirs = []
    for d in sorted(p for p in args.sessions.iterdir() if (p / "SESSION-RECORD.json").is_file()):
        record = json.loads((d / "SESSION-RECORD.json").read_text(encoding="utf-8"))
        dirs.append((record["started_utc"], d, record))
    dirs.sort(key=lambda x: x[0])
    entries, earlier = [], {}
    for _, d, record in dirs:
        planned = record.get("contingency_of") or record["session"]
        made = entry_mod.entry(d, PHASES.get(planned, ""), dict(earlier))
        for edit in made["edits_in_store"]:
            if edit["by"] == f"the model, session {made['session']}":
                earlier[edit["request_id"]] = made["session"]
        spec = launcher.SESSIONS.get(planned)
        made["within_ceilings"] = within(made, spec) if spec else None
        second = d / "SECOND-COPY.json"
        made["second_copy"] = ({k: v for k, v in json.loads(second.read_text(encoding="utf-8")).items()
                                if k != "sha256_second"} if second.is_file() else None)
        entries.append(made)
    used = len(entries)
    contingency = [e for e in entries if e.get("contingency_of")]
    car = [e for e in entries if "car" in e["projects"]]
    record = {"schema": "ontokin.c283.sessions/1",
              "statement": (f"{used} sessions of {launcher.MODEL} at effort {launcher.EFFORT} through Claude Code on the "
                            "owner's subscription, under the owner's authorization (OWNER-DECISIONS.md, TASK-002); "
                            "engineering evidence, not a comparative benchmark."),
              "ceiling": {"sessions_authorized": launcher.SESSION_CEILING, "planned": 5, "contingency_authorized": 1,
                          "used": used, "contingency_used": bool(contingency),
                          "remaining": launcher.SESSION_CEILING - used,
                          "rule": ("a failed, repeated or interrupted session counts; the contingency session only on a "
                                   "failure, interruption or ceiling of a planned session")},
              "ceilings_derived_from": derived_from(launcher),
              "counts": {"derived_by": "sessions/session_counts.py from each session's stream.jsonl and SESSION-RECORD.json",
                         **counts_mod.counts([d for _, d, _ in dirs])},
              "car_sessions": [e["session"] for e in car],
              "archive": json.loads(args.archive.read_text(encoding="utf-8")) if args.archive else None,
              "second_copies_agree": all((e["second_copy"] or {}).get("agree") is True for e in entries),
              "sessions": entries}
    text = json.dumps(record, indent=1, ensure_ascii=False) + "\n"
    for marker in ("/Users/", "/Volumes/", "/private/"):
        if marker in text:
            raise SystemExit(f"a machine path ({marker}) would be recorded")
    args.record.write_text(text, encoding="utf-8")
    print(json.dumps({"sessions": used, "contingency": bool(contingency), "second_copies_agree": record["second_copies_agree"],
                      "within": {e["session"]: all(v["within"] for v in (e["within_ceilings"] or {}).values())
                                 for e in entries}}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
