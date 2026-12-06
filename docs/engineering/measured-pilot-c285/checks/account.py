#!/usr/bin/env python3
"""The account of C285's attempts, computed from their raw records (TASK-009; REQ-006, REQ-015, REQ-016, REQ-017).

    TMPDIR=... .venv/bin/python -B docs/engineering/measured-pilot-c285/checks/account.py --ledger LEDGER \
        --attempts DIR [--use measured] [--second-root DIR] [--compare-with C284-ATTEMPTS.json] \
        [--archive DIR --archive-second DIR] --record OUT.json

Started from a copy of C284's ``checks/account.py``; it reads the driver's ledger (``ontokin.c285.ledger/1``) in place
of C284's. For every attempt that the ledger lists with the given use, the attempt's directory is read: its record
(``ATTEMPT-RECORD.json``), what it was given (``given.json``), its verdicts (``VERDICTS.json``) and its calls. The frozen
scorer (C284's ``scorer/scorer.py``, unchanged) judges the attempt again and the verdicts are compared with those the
runner wrote; the ledger's row is compared with the record.

The checks:

* every attempt has its directory, its record and its verdicts; its second copy agrees (``SECOND-COPY.json``, and file
  by file with ``--second-root``); the record lists no tool or server besides the route's;
* the first message the attempt was given has the SHA-256 that C284's manifest records for its task's statement. This
  check reads no statement: no scored variant's statement is read before the measured run ends, or by this script at
  all. For a practice case it also compares the first message with the statement's bytes;
* a measured attempt's record is marked measured and not a test of the runner, and its task is a scored variant; a
  practice attempt's task is a practice case;
* the ledger counts every started attempt once, within the ceiling of launches, and its entries agree with the attempt
  records (the ledger's own ``counts`` are not read here; the review compared them, F7);
  an attempt that started without a record is listed as unsuccessful and has no verdicts;
* with ``--compare-with``, the verdicts and successes equal those of C284's ``evidence/ATTEMPTS.json`` for the same
  identifiers;
* with ``--archive``, one deterministic archive of every attempt directory is written to both places, with the same
  SHA-256;
* the committed files of C285's scope and task record hold no email address and none of this machine's paths or
  names (``scan``); a hit names the file and the kind, never the value.

It prints counts and problems only: no statement, argument or result of an attempt.
"""
from __future__ import annotations

import argparse
import hashlib
import io
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tarfile

HERE = Path(__file__).resolve().parent
SCOPE = HERE.parent
ROOT = SCOPE.parents[2]
C284 = ROOT / "docs/engineering/route-comparison-c284"
sys.path.insert(0, str(C284 / "scorer"))
import scorer  # noqa: E402  (frozen; imported, never changed)

EMAIL = re.compile(rb"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
ALLOWED_EMAILS = {b"noreply@anthropic.com"}


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def tasks() -> dict:
    return {t["id"]: t for t in json.loads((C284 / "MANIFEST.json").read_text(encoding="utf-8"))["tasks"]}


def files_of(base: Path) -> dict:
    found = {}
    for p in base.rglob("*"):
        if p.is_symlink():
            found[p.relative_to(base).as_posix()] = "link:" + os.readlink(p)
        elif p.is_file():
            found[p.relative_to(base).as_posix()] = sha256(p.read_bytes())
    return found


def attempt_row(directory: Path, entry: dict, use: str, catalogue: dict, second_root: Path | None) -> dict:
    problems = []
    for name in ("ATTEMPT-RECORD.json", "given.json", "VERDICTS.json"):
        if not (directory / name).is_file():
            return {"id": entry["id"], "problems": [f"{name} is missing"]}
    record = json.loads((directory / "ATTEMPT-RECORD.json").read_text(encoding="utf-8"))
    given = json.loads((directory / "given.json").read_text(encoding="utf-8"))
    written = json.loads((directory / "VERDICTS.json").read_text(encoding="utf-8"))
    calls = json.loads((directory / "calls.json").read_text(encoding="utf-8")) if (directory / "calls.json").is_file() else []
    copy = json.loads((directory / "SECOND-COPY.json").read_text(encoding="utf-8")) if (directory / "SECOND-COPY.json").is_file() else None
    task = catalogue.get(record["task"])
    first = given["first_message"].encode("utf-8")
    first_matches = None
    if task is None:
        problems.append("the task is not in the manifest")
    else:
        first_matches = "sha256:" + sha256(first) == task["statement_sha256"] or sha256(first) == task["statement_sha256"]
        if not first_matches:
            problems.append("the first message's SHA-256 differs from the manifest's statement_sha256")
        if task["set"] == "practice" and first != (C284 / task["path"] / "statement.md").read_bytes():
            problems.append("the first message differs from the practice case's statement")
        if use == "measured" and task["set"] == "practice":
            problems.append("a measured attempt's task is a practice case")
        if use != "measured" and task["set"] != "practice":
            problems.append("an attempt that is not measured has a scored variant")
    if use == "measured" and (record.get("measured") is not True or record.get("test_of_runner")):
        problems.append("the record of a measured attempt is not marked measured, or is marked a test of the runner")
    again = scorer.score_attempt(directory, record["task"])
    verdicts_agree = again["verdicts"] == written.get("verdicts")
    if not verdicts_agree:
        problems.append("the verdicts computed again differ from VERDICTS.json")
    successful = bool(again["passed"] and record["end"] == "model_ended")
    if successful != written.get("successful"):
        problems.append("success computed again differs from VERDICTS.json")
    for key, value in (("task", record["task"]), ("route", record["route"]), ("end", record["end"]),
                       ("counted_tokens", record["usage"]["counted_tokens"]), ("successful", successful)):
        if key in entry and entry[key] != value:
            problems.append(f"the ledger's {key} differs from the raw record")
    copy_agrees = bool(copy and copy.get("agree"))
    if second_root is not None:
        other = second_root / directory.name
        copy_agrees = copy_agrees and other.is_dir() and files_of(directory) == files_of(other)
    if not copy_agrees:
        problems.append("the second copy is missing or does not agree")
    if record["tools_other_than_the_routes"] or record["servers_other_than_the_routes"]:
        problems.append("the record lists a tool or a server besides the route's")
    errors = [c["index"] for c in calls if c.get("is_error")]
    return {"id": entry["id"], "slot": entry.get("slot"), "task": record["task"], "assembly": record["assembly"],
            "kind": record["kind"], "route": record["route"], "repetition": entry.get("repetition"),
            "use": entry["use"], "started_utc": record["started_utc"], "ended_utc": record["ended_utc"],
            "end": record["end"], "successful": successful, "verdicts": again["verdicts"],
            "mechanism": (again.get("mechanism") or {}).get("mechanism"),
            "findings": again.get("findings", {}), "missing_or_inconclusive": again.get("missing_or_inconclusive", {}),
            "seconds": record["seconds"], "tool_calls": record["tool_calls"], "tool_errors": len(errors),
            "tool_error_calls": errors, "usage": record["usage"], "within_ceilings": record["within_ceilings"],
            "limits": record["limits"], "accepted_states": record["accepted_states"],
            "model_reported_by_client": record["model_reported_by_client"], "client_version": record["client_version"],
            "measured": record.get("measured"), "test_of_runner": record.get("test_of_runner"),
            "first_message_matches_manifest": first_matches, "second_copy_agrees": copy_agrees,
            "verdicts_agree": verdicts_agree, "problems": problems}


def ledger_problems(ledger: dict, rows: list[dict], use: str) -> list[str]:
    found = []
    ids = [r["id"] for r in rows] + [s["id"] for s in ledger.get("started_without_records", []) if s.get("use") == use]
    if len(set(ids)) != len(ids):
        found.append("an attempt is counted twice")
    launches = [l for l in ledger["launches"] if l["use"] == use]
    started = [l for l in launches if l.get("started") is True]
    if len(started) != len(ids):
        found.append("the started launches differ from the attempts and the attempts started without records")
    a = ledger["authorized"]
    if use == "measured" and len(launches) > a["measured"] + a["further_launches"]:
        found.append("more measured launches than the ceiling")
    if use == "measured" and len(started) > a["measured"] + a["further_launches"]:
        found.append("more started attempts than the ceiling")
    for s in ledger.get("started_without_records", []):
        if s.get("successful") not in (None, False):
            found.append(f"{s['id']}: an attempt that started without a record is listed as successful")
    return found


def deterministic_tar(directories: list[Path], base: Path) -> bytes:
    buffer = io.BytesIO()
    with tarfile.open(fileobj=buffer, mode="w", format=tarfile.PAX_FORMAT) as tar:
        for directory in directories:
            for path in sorted([directory, *directory.rglob("*")]):
                info = tar.gettarinfo(str(path), arcname=path.relative_to(base).as_posix())
                info.mtime, info.uid, info.gid, info.uname, info.gname = 0, 0, 0, "", ""
                info.pax_headers = {}
                if path.is_file() and not path.is_symlink():
                    with path.open("rb") as handle:
                        tar.addfile(info, handle)
                else:
                    tar.addfile(info)
    return buffer.getvalue()


def identifiers(extra: list[Path]) -> dict[str, bytes]:
    """This machine's own paths and names, by kind; their values are never written."""
    found = {}
    home = os.environ.get("HOME")
    if home and len(home) > 1:
        found["home directory"] = home.encode()
        found["home directory (resolved)"] = os.path.realpath(home).encode()
    user = os.environ.get("USER")
    if user and len(user) > 2:
        found["user name"] = user.encode()
    found["checkout"] = str(ROOT).encode()
    found["checkout's disk"] = ("/" + "/".join(ROOT.parts[1:3])).encode() if ROOT.parts[1] == "Volumes" else str(ROOT).encode()
    temporary = os.environ.get("TMPDIR")
    if temporary:
        found["temporary root"] = os.path.realpath(temporary).rstrip("/").encode()
    for i, path in enumerate(extra):
        found[f"run directory {i + 1}"] = str(path.resolve()).encode()
    return found


def scan(extra: list[Path] | None = None) -> dict:
    listed = subprocess.run(["git", "ls-files", "--", str(SCOPE), "docs/workflow/tasks/C285"], cwd=ROOT,
                            capture_output=True, text=True).stdout.splitlines()
    kinds = identifiers(extra or [])
    found = []
    for name in listed:
        data = (ROOT / name).read_bytes()
        emails = len({m.group(0) for m in EMAIL.finditer(data)} - ALLOWED_EMAILS)
        hits = sorted(kind for kind, value in kinds.items() if value in data)
        if emails or hits:
            found.append({"file": name, "email_addresses": emails, "identifiers": hits})
    return {"files": len(listed), "identifier_kinds": sorted(kinds), "found": found, "clean": not found}


def compare(rows: list[dict], path: Path) -> dict:
    theirs = {a["id"]: a for a in json.loads(path.read_text(encoding="utf-8"))["attempts"]}
    differing = [r["id"] for r in rows if r["id"] not in theirs
                 or theirs[r["id"]]["verdicts"] != r["verdicts"] or theirs[r["id"]]["successful"] != r["successful"]]
    return {"with": path.name, "compared": len(rows), "differing": differing, "equal": not differing}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--ledger", type=Path, required=True)
    parser.add_argument("--attempts", type=Path, required=True)
    parser.add_argument("--use", default="measured")
    parser.add_argument("--second-root", type=Path)
    parser.add_argument("--compare-with", type=Path)
    parser.add_argument("--archive", type=Path)
    parser.add_argument("--archive-second", type=Path)
    parser.add_argument("--record", type=Path)
    args = parser.parse_args(argv)
    ledger = json.loads(args.ledger.read_text(encoding="utf-8"))
    catalogue = tasks()
    entries = [e for e in ledger["attempts"] if e["use"] == args.use]
    rows = [attempt_row(args.attempts / e["output"], e, args.use, catalogue, args.second_root) for e in entries]
    unrecorded = [s for s in ledger.get("started_without_records", []) if s.get("use") == args.use]
    problems = ledger_problems(ledger, rows, args.use)
    groups = {}
    for r in rows:
        if "route" not in r:
            continue
        g = groups.setdefault(f"{r['route']} / {r['kind']}", {"started": 0, "successful": 0, "ends": {}})
        g["started"] += 1
        g["successful"] += int(r["successful"])
        g["ends"][r["end"]] = g["ends"].get(r["end"], 0) + 1
    archive = None
    if args.archive is not None:
        if args.archive_second is None:
            parser.error("--archive needs --archive-second")
        data = deterministic_tar([args.attempts / e["output"] for e in entries], args.attempts)
        name = f"c285-{args.use}-attempts-{len(rows)}.tar"
        places = [args.archive / name, args.archive_second / name]
        for place in places:
            if place.exists():
                raise SystemExit(f"the archive {place.name} exists already in one of its places")
            place.parent.mkdir(parents=True, exist_ok=True)
            place.write_bytes(data)
        archive = {"name": name, "bytes": len(data), "sha256": sha256(data),
                   "same_in_both": all(sha256(p.read_bytes()) == sha256(data) for p in places)}
    comparison = compare(rows, args.compare_with) if args.compare_with else None
    found = scan([p for p in (args.attempts, args.second_root, args.archive, args.archive_second) if p])
    revision = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    record = {"schema": "ontokin.c285.account/1", "task": "TASK-009", "use": args.use,
              "requirements": ["REQ-006", "REQ-015", "REQ-016", "REQ-017"], "code_revision": revision,
              "scorer": scorer.SCORER_VERSION, "ledger_schema": ledger.get("schema"),
              "how": "every attempt of the ledger with this use, read from its raw records and judged again by the frozen scorer",
              "authorized": ledger.get("authorized"), "attempts_with_records": len(rows),
              "started_without_records": [{"id": s["id"], "task": s.get("task"), "route": s.get("route"),
                                           "successful": False} for s in unrecorded],
              "by_route_and_kind": dict(sorted(groups.items())), "attempts": rows, "ledger_problems": problems,
              "comparison": comparison, "archive": archive, "scan": found,
              "all_agree": (not problems and all(not r["problems"] for r in rows) and found["clean"]
                            and (comparison is None or comparison["equal"])
                            and (archive is None or archive["same_in_both"]))}
    pairs = [(str(p.resolve()), f"<{label}>") for p, label in ((args.attempts, "attempts"),
             (args.second_root, "second-copies"), (args.archive, "archive"), (args.archive_second, "archive-second")) if p]
    text = json.dumps(record, indent=1, ensure_ascii=False)
    for old, new in sorted(pairs, key=lambda p: -len(p[0])):
        text = text.replace(old, new)
    if args.record:
        args.record.write_text(text + "\n", encoding="utf-8")
    print(json.dumps({k: record[k] for k in ("attempts_with_records", "by_route_and_kind", "ledger_problems",
                                            "comparison", "all_agree")}
                     | {"problems": {r["id"]: r["problems"] for r in rows if r["problems"]},
                        "started_without_records": len(unrecorded), "scan_clean": found["clean"]}, indent=1))
    return 0 if record["all_agree"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
