"""The account of the practice attempts, computed from their raw records (C284, TASK-021; REQ-019, REQ-020, REQ-031).

    TMPDIR=... .venv/bin/python -B docs/engineering/route-comparison-c284/checks/account.py \
        --attempts ../OntoKin-local/c284/attempts --second-root "$INTERNAL_DISK_DIR/OntoKin-c284-attempt-records" \
        --archive ../OntoKin-local/c284/archive --record docs/engineering/route-comparison-c284/evidence/ATTEMPTS.json

For every attempt that the ledger (``evidence/LEDGER.json``) lists as started, the attempt's directory is read: its
record (``ATTEMPT-RECORD.json``), its calls (``calls.json``) and its accepted states. The scorer judges the attempt
again from those files (``scorer.score_attempt``) and the verdicts are compared with the ones the runner wrote
(``VERDICTS.json``); the ledger's row is compared with the record. Nothing is taken from the ledger that the raw
records can give.

The checks:

* every started attempt has its directory, its record, its verdicts and its second copy, and the second copy agrees
  file by file;
* every attempt is a practice case: its task is in the manifest's practice set, and the first message it was given
  is that case's statement, byte for byte; no scored variant's statement appears in any file of any attempt;
* the ledger counts every started attempt once, none beyond the allowance;
* with ``--archive``, one archive of every attempt directory (a tar with sorted names and fixed times, so that the
  same files give the same bytes) is written to ``--archive`` and to ``--second-root``'s parent, and its SHA-256 is the
  same in both places;
* the committed records of the scope hold no email address and none of this machine's paths or names: the home
  directory, the user name, the checkout and its disk, the temporary root and the run's directories (``scan``).

Standard library and the scope's scorer only.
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
sys.path.insert(0, str(SCOPE / "scorer"))
import scorer  # noqa: E402

EMAIL = re.compile(rb"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
# Addresses that a committed record may name: the commit trailer's and the reference's placeholder.
ALLOWED_EMAILS = {b"noreply@anthropic.com"}


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def manifest() -> dict:
    return json.loads((SCOPE / "MANIFEST.json").read_text(encoding="utf-8"))


def statement(entry: dict) -> bytes:
    return (SCOPE / entry["path"] / "statement.md").read_bytes()


def attempt_row(directory: Path, ledger_row: dict, tasks: dict, scored_statements: dict) -> dict:
    problems = []
    record = json.loads((directory / "ATTEMPT-RECORD.json").read_text(encoding="utf-8"))
    given = json.loads((directory / "given.json").read_text(encoding="utf-8"))
    written = json.loads((directory / "VERDICTS.json").read_text(encoding="utf-8"))
    calls = json.loads((directory / "calls.json").read_text(encoding="utf-8"))
    copy = json.loads((directory / "SECOND-COPY.json").read_text(encoding="utf-8")) if (directory / "SECOND-COPY.json").is_file() else None
    entry = tasks.get(record["task"])
    if entry is None or entry["set"] != "practice":
        problems.append("the task is not a practice case")
    elif given["first_message"].encode("utf-8") != statement(entry):
        problems.append("the first message differs from the case's statement")
    leaked = [t for t, text in scored_statements.items()
              for p in directory.rglob("*") if p.is_file() and text in p.read_bytes()]
    if leaked:
        problems.append(f"a scored variant's statement appears in the attempt: {sorted(set(leaked))}")
    again = scorer.score_attempt(directory, record["task"])
    verdicts_agree = again["verdicts"] == written.get("verdicts")
    if not verdicts_agree:
        problems.append("the verdicts computed again differ from VERDICTS.json")
    successful = again["passed"] and record["end"] == "model_ended"
    if successful != written.get("successful"):
        problems.append("success computed again differs from VERDICTS.json")
    for key, value in (("task", record["task"]), ("route", record["route"]), ("end", record["end"]),
                       ("tool_calls", record["tool_calls"]), ("counted_tokens", record["usage"]["counted_tokens"]),
                       ("successful", successful)):
        if ledger_row.get(key) != value:
            problems.append(f"the ledger's {key} differs from the raw record")
    if copy is None or not copy.get("agree"):
        problems.append("the second copy is missing or does not agree")
    errors = [c["index"] for c in calls if c.get("is_error")]
    unanswered = [c["index"] for c in calls if c.get("result") is None]
    return {"id": ledger_row["id"], "task": record["task"], "assembly": record["assembly"], "kind": record["kind"],
            "route": record["route"], "use": ledger_row["use"], "started_utc": record["started_utc"],
            "ended_utc": record["ended_utc"], "end": record["end"], "successful": successful,
            "verdicts": again["verdicts"], "mechanism": (again.get("mechanism") or {}).get("mechanism"),
            "findings": again.get("findings", {}), "missing_or_inconclusive": again.get("missing_or_inconclusive", {}),
            "seconds": record["seconds"], "tool_calls": record["tool_calls"], "tool_errors": len(errors),
            "tool_error_calls": errors, "unanswered_calls": unanswered,
            "calls": [{"index": c["index"], "tool": c["tool"], "is_error": c["is_error"]} for c in calls],
            "usage": record["usage"], "within_ceilings": record["within_ceilings"], "limits": record["limits"],
            "accepted_states": record["accepted_states"],
            "states": [{"index": s["index"], "glb_sha256": s.get("glb_sha256")} for s in record["states"]],
            "model_reported_by_client": record["model_reported_by_client"], "turns": record.get("turns"),
            "tools_other_than_the_routes": record["tools_other_than_the_routes"],
            "servers_other_than_the_routes": record["servers_other_than_the_routes"],
            "second_copy_agrees": bool(copy and copy.get("agree")), "verdicts_agree": verdicts_agree,
            "problems": problems}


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
    """The committed files of the scope and its task record: no email address and none of this machine's paths or
    names (``identifiers``). A hit names the file and the kind of identifier, never its value."""
    listed = subprocess.run(["git", "ls-files", "--", str(SCOPE), "docs/workflow/tasks/C284"], cwd=ROOT,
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


def label(text: str, pairs: list[tuple[str, str]]) -> str:
    for old, new in sorted(pairs, key=lambda p: -len(p[0])):
        text = text.replace(old, new)
    return text


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--attempts", type=Path, required=True)
    parser.add_argument("--second-root", type=Path, required=True)
    parser.add_argument("--archive", type=Path, help="a new directory for the archive (the end of the attempts)")
    parser.add_argument("--record", type=Path)
    args = parser.parse_args(argv)
    ledger = json.loads((SCOPE / "evidence/LEDGER.json").read_text(encoding="utf-8"))
    tasks = {t["id"]: t for t in manifest()["tasks"]}
    scored = {t["id"]: statement(t) for t in tasks.values() if t["set"] != "practice"}
    rows, directories = [], []
    for entry in ledger["attempts"]:
        directory = args.attempts / Path(entry["output"]).name
        directories.append(directory)
        rows.append(attempt_row(directory, entry, tasks, scored))
    ids = [r["id"] for r in rows]
    ledger_problems = []
    if len(set(ids)) != len(ids):
        ledger_problems.append("an attempt is counted twice")
    if ledger["started"] != len(rows) or ledger["remaining"] != ledger["allowance"]["authorized"] - len(rows):
        ledger_problems.append("the ledger's counts differ from its attempts")
    if len(rows) > ledger["allowance"]["authorized"]:
        ledger_problems.append("more attempts than the allowance")
    groups = {}
    for r in rows:
        g = groups.setdefault(f"{r['route']} / {r['kind']}", {"started": 0, "successful": 0, "ends": {}})
        g["started"] += 1
        g["successful"] += int(r["successful"])
        g["ends"][r["end"]] = g["ends"].get(r["end"], 0) + 1
    archive = None
    if args.archive is not None:
        data = deterministic_tar(directories, args.attempts)
        digest = sha256(data)
        name = f"c284-practice-attempts-{len(rows)}.tar"
        places = [args.archive / name, args.second_root.parent / "OntoKin-c284-attempt-archive" / name]
        for place in places:
            if place.exists():
                raise SystemExit(f"the archive {place.name} exists already in one of its places")
            place.parent.mkdir(parents=True, exist_ok=True)
            place.write_bytes(data)
        archive = {"name": name, "bytes": len(data), "sha256": digest,
                   "places": ["../OntoKin-local/c284/archive", "the Mac internal disk: OntoKin-c284-attempt-archive"],
                   "same_in_both": all(sha256(p.read_bytes()) == digest for p in places)}
    found = scan([args.attempts, args.second_root] + ([args.archive] if args.archive else []))
    revision = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    record = {"schema": "ontokin.c284.attempts/1", "task": "TASK-021", "requirements": ["REQ-019", "REQ-020", "REQ-031"],
              "code_revision": revision, "scorer": scorer.SCORER_VERSION,
              "how": "every started attempt of the ledger, read from its raw records and judged again by the scorer",
              "allowance": ledger["allowance"], "started": len(rows),
              "remaining": ledger["allowance"]["authorized"] - len(rows),
              "by_route_and_kind": dict(sorted(groups.items())), "attempts": rows,
              "ledger_problems": ledger_problems, "archive": archive, "scan": found,
              "all_agree": not ledger_problems and all(not r["problems"] for r in rows) and found["clean"]
                           and (archive is None or archive["same_in_both"])}
    pairs = [(str(args.attempts.resolve()), "<attempts>"), (str(args.second_root.resolve()), "<second-copies>")]
    text = label(json.dumps(record, indent=1, ensure_ascii=False), pairs) + "\n"
    if args.record:
        args.record.write_text(text, encoding="utf-8")
    print(json.dumps({k: record[k] for k in ("started", "remaining", "by_route_and_kind", "ledger_problems", "all_agree")}
                     | {"problems": {r["id"]: r["problems"] for r in rows if r["problems"]},
                        "archive": archive, "scan_clean": found["clean"]}, indent=1))
    return 0 if record["all_agree"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
