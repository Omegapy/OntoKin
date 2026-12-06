#!/usr/bin/env python3
"""The reservation record of C285 (TASK-012, REQ-006): no scored variant reached a session, a test or a log.

    .venv/bin/python -I -B docs/engineering/measured-pilot-c285/records/reservation.py \
        --sessions DIR --session ID=LABEL [--session ID=LABEL ...] --since 2026-12-06T06:16:42Z \
        --logs DIR [--logs DIR ...] --record docs/engineering/measured-pilot-c285/evidence/RESERVATION.json

What is reserved: the statement and the declaration of each of the ten scored variants (the 20 files under
``assemblies/*/tasks/reserved/`` of C284) and the rows of the scored variants in C284's ``evidence/REFERENCES.json``,
which hold their scripted references' requests and their results.

How it is searched. The script reads those bytes in its own process, as ``checks/freeze.py`` reads them to hash
them, and derives search terms from them: each file's whole text, each of its lines of at least 24 characters, and
each string of at least 16 characters in the scored rows of REFERENCES.json. A term that also occurs in a file of
C284 that is not reserved (a practice case, the manifest, a template) says nothing about a scored variant and is
dropped. It then searches, for each term:

* every event, from ``--since`` on, of each session record given (``--sessions/ID.jsonl`` and its subagents'
  records). The event's message is what the model received or wrote: the tool calls, their results as the model
  got them, the model's text and the owner's messages; a term there is a content hit. The client also keeps fields
  for its own display beside the message, such as the full result of a tool that a program of the session called
  (a REPL's own reads); a term found only there did not reach the model and is listed apart, with the tool and the
  number of characters that the model received from it;
* every file under the ``--logs`` directories (links are not followed);
* the committed files of C285's scope, its task record, the requirements document and the plan.

It also lists every tool call of those sessions whose input names a reserved path, and counts those whose input
names a scored variant's identifier.

Limits. It searches only the sessions that its operator names. A call that names the path pattern is listed
whatever its tool; whether it opened a reserved file is judged for the client's file tools by their input, and for
a shell call by the operator's note in records/reservation-notes.json. A read of a part shorter than a term (a line
under 24 characters, a string under 16) is not found. It writes and prints counts, sessions, files and times: no term and no byte of
a reserved file.
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys

HERE = Path(__file__).resolve().parent
SCOPE = HERE.parent
ROOT = SCOPE.parents[2]
C284 = ROOT / "docs/engineering/route-comparison-c284"
SCORED_ID = re.compile(r"\b(?:WB|LP)-S[1-5]\b")
RESERVED_PATH = "tasks/reserved/"
TRD = "TRDs/trd_measured-pilot-of-the-frozen-comparison-with-direct-blender_2026-12-06.md"
PLAN_DIR = "Implementation_Plans/Plan_measured-pilot-of-the-frozen-comparison-with-direct-blender_2026-12-06_4E26EF29"
OPENING_TOOLS = {"Read", "Edit", "Write", "NotebookEdit", "Grep", "Glob"}


def tracked(prefix: str) -> list[str]:
    return subprocess.run(["git", "ls-files", "--", prefix], cwd=ROOT, capture_output=True, text=True).stdout.splitlines()


def strings(value) -> list[str]:
    out = []
    if isinstance(value, str):
        out.append(value)
    elif isinstance(value, dict):
        for v in value.values():
            out += strings(v)
    elif isinstance(value, list):
        for v in value:
            out += strings(v)
    return out


def reserved_terms() -> tuple[dict, dict]:
    """The search terms by source kind, and how many were kept and dropped."""
    c284_files = tracked("docs/engineering/route-comparison-c284")
    reserved = [f for f in c284_files if RESERVED_PATH in f]
    references = json.loads((C284 / "evidence/REFERENCES.json").read_text(encoding="utf-8"))
    scored_rows = [r for r in references["rows"] if r.get("set") != "practice"]
    candidates: dict[str, set] = {"statement": set(), "declaration": set(), "scored reference rows": set()}
    for name in reserved:
        text = (ROOT / name).read_text(encoding="utf-8")
        kind = "statement" if name.endswith("statement.md") else "declaration"
        candidates[kind].add(text.strip())
        for line in text.splitlines():
            if len(line.strip()) >= 24:
                candidates[kind].add(line.strip())
    for row in scored_rows:
        for s in strings({k: v for k, v in row.items() if k not in ("task", "set", "assembly", "kind", "route")}):
            if len(s) >= 16:
                candidates["scored reference rows"].add(s)
    corpus = b"\n".join((ROOT / f).read_bytes() for f in c284_files
                        if RESERVED_PATH not in f and not f.endswith("evidence/REFERENCES.json"))
    terms, tally = {}, {}
    for kind, found in candidates.items():
        kept = {t for t in found if t.encode("utf-8") not in corpus}
        terms[kind] = kept
        tally[kind] = {"kept": len(kept), "dropped_as_not_distinctive": len(found) - len(kept)}
    tally["reserved_files"] = len(reserved)
    tally["scored_reference_rows"] = len(scored_rows)
    return terms, tally


def search(text: str, terms: dict) -> dict:
    hits = {}
    for kind, found in terms.items():
        n = sum(1 for t in found if t in text)
        if n:
            hits[kind] = n
    return hits


def parse_time(value: str) -> dt.datetime:
    return dt.datetime.fromisoformat(value.replace("Z", "+00:00"))


def scan_session(path: Path, since: dt.datetime, terms: dict) -> dict:
    events = scanned = 0
    hits, transcript_only, named_paths, named_ids, uses = [], [], [], 0, {}
    first = last = None
    for line in path.read_bytes().splitlines():
        try:
            event = json.loads(line)
        except ValueError:
            continue
        events += 1
        stamp = event.get("timestamp")
        if not stamp or parse_time(stamp) < since:
            continue
        scanned += 1
        first, last = first or stamp, stamp
        message = event.get("message") or {}
        visible = search("\n".join(strings(message)), terms)
        elsewhere = search("\n".join(strings({k: v for k, v in event.items() if k != "message"})), terms)
        if visible:
            hits.append({"timestamp": stamp, "type": event.get("type"), "terms_found": visible})
        if elsewhere and not visible:
            answered = [b for b in (message.get("content") or []) if isinstance(b, dict) and b.get("type") == "tool_result"]
            transcript_only.append({"timestamp": stamp, "type": event.get("type"), "terms_found": elsewhere,
                                    "tool": [uses.get(b.get("tool_use_id")) for b in answered],
                                    "chars_the_model_received": sum(len("\n".join(strings(b.get("content")))) for b in answered)})
        for block in ((event.get("message") or {}).get("content") or []) if isinstance((event.get("message") or {}).get("content"), list) else []:
            if block.get("type") != "tool_use":
                continue
            uses[block.get("id")] = block.get("name")
            given = json.dumps(block.get("input"), ensure_ascii=False)
            if SCORED_ID.search(given):
                named_ids += 1
            if RESERVED_PATH in given:
                target = " ".join(str(v) for k, v in (block.get("input") or {}).items() if k in ("file_path", "path", "pattern"))
                named_paths.append({"timestamp": stamp, "tool": block.get("name"),
                                    "opens_a_reserved_path": block.get("name") in OPENING_TOOLS and RESERVED_PATH in target})
    return {"events": events, "events_from_since": scanned, "first": first, "last": last, "content_hits": hits,
            "transcript_only_hits": transcript_only,
            "tool_calls_naming_a_reserved_path": named_paths, "tool_calls_naming_a_scored_identifier": named_ids}


def scan_files(paths: list[Path], terms: dict, base: Path | None = None) -> dict:
    files, hits = 0, []
    for p in paths:
        if p.is_symlink() or not p.is_file():
            continue
        files += 1
        text = p.read_bytes().decode("utf-8", errors="replace")
        found = search(text, terms)
        if found:
            hits.append({"file": (p.relative_to(base).as_posix() if base else p.name), "terms_found": found})
    return {"files": files, "content_hits": hits}


def walk(directory: Path) -> list[Path]:
    out = []
    for top, dirs, names in os.walk(directory, followlinks=False):
        out += [Path(top) / n for n in names]
    return out


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--sessions", type=Path, required=True)
    parser.add_argument("--session", action="append", required=True, help="ID=LABEL")
    parser.add_argument("--since", required=True)
    parser.add_argument("--logs", type=Path, action="append", default=[])
    parser.add_argument("--notes", type=Path, help="JSON: {timestamp: note} for tool calls that name a reserved path")
    parser.add_argument("--record", type=Path)
    args = parser.parse_args(argv)
    notes = json.loads(args.notes.read_text(encoding="utf-8")) if args.notes else {}
    since = parse_time(args.since)
    terms, tally = reserved_terms()
    sessions = []
    for item in args.session:
        ident, label = item.split("=", 1)
        records = [args.sessions / f"{ident}.jsonl"] + sorted((args.sessions / ident / "subagents").glob("*.jsonl"))
        for path in records:
            result = scan_session(path, since, terms)
            for call in result["tool_calls_naming_a_reserved_path"]:
                call["note"] = notes.get(call["timestamp"])
            sessions.append({"session": ident, "record": "main" if path.parent == args.sessions else f"subagent {path.stem}",
                             "label": label, "sha256_at_scan": hashlib.sha256(path.read_bytes()).hexdigest()} | result)
    logs = []
    for directory in args.logs:
        files = walk(directory)
        name = directory.resolve().name
        label = {"c285": "OntoKin-local/c285: this scope's logs and outputs",
                 "memory": "the client's memory of this project, which its sessions load"}.get(name, name)
        logs.append({"directory": name, "label": label}
                    | scan_files(files, terms, directory))
    committed = tracked(str(SCOPE.relative_to(ROOT))) + tracked("docs/workflow/tasks/C285") + tracked(TRD) + tracked(PLAN_DIR)
    repo = scan_files([ROOT / f for f in committed], terms, ROOT)
    content_hits = sum(len(s["content_hits"]) for s in sessions) + sum(len(l["content_hits"]) for l in logs) + len(repo["content_hits"])
    opened = [p for s in sessions for p in s["tool_calls_naming_a_reserved_path"] if p["opens_a_reserved_path"]]
    transcript_only = sum(len(s["transcript_only_hits"]) for s in sessions)
    unexplained = [p for s in sessions for p in s["tool_calls_naming_a_reserved_path"] if not p["note"]]
    record = {"schema": "ontokin.c285.reservation/1", "task": "TASK-012", "requirements": ["REQ-006"],
              "made_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
              "since": args.since, "since_is": "C284's last commit (b6304a40, its learning closeout), after its closing",
              "reserved": {"files": "the statement and the declaration of each scored variant (assemblies/*/tasks/reserved/)",
                           "rows": "the scored variants' rows of C284's evidence/REFERENCES.json (their scripted references' requests and results)"},
              "how": __doc__.split("\n\n")[2].replace("\n", " ") + " " + __doc__.split("\n\n")[3].replace("\n", " "),
              "terms": tally, "sessions": sessions, "logs": logs,
              "committed_files": {"scope": str(SCOPE.relative_to(ROOT)), "with": ["docs/workflow/tasks/C285", TRD, PLAN_DIR]} | repo,
              "content_hits": content_hits, "transcript_only_hits": transcript_only,
              "tool_calls_opening_a_reserved_path": len(opened),
              "tool_calls_naming_a_reserved_path_without_a_note": len(unexplained),
              "holds": content_hits == 0 and not opened and not unexplained}
    text = json.dumps(record, indent=1, ensure_ascii=False) + "\n"
    if args.record:
        args.record.write_text(text, encoding="utf-8")
    print(json.dumps({"terms": tally, "content_hits": content_hits, "transcript_only_hits": transcript_only,
                      "tool_calls_opening_a_reserved_path": len(opened),
                      "tool_calls_naming_a_reserved_path": sum(len(s["tool_calls_naming_a_reserved_path"]) for s in sessions),
                      "sessions": [(s["session"][:8], s["record"], s["events_from_since"], len(s["content_hits"]))
                                   for s in sessions],
                      "logs": [(l["directory"], l["files"], len(l["content_hits"])) for l in logs],
                      "committed_files": repo["files"], "holds": record["holds"]}, indent=1))
    return 0 if record["holds"] else 1


if __name__ == "__main__":
    sys.exit(main())
