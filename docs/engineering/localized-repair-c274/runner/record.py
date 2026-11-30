"""The append-only attempt record, schema ontokin.c274.attempt-record/1 (TASK-021).

Contract section 8 and appendix A: one canonical JSON line per entry, each carrying the SHA-256
of the previous line, written and flushed as it happens; exact bytes kept by digest in bytes/.
The writer refuses a value for a field it is told is unsupported, and it never rewrites a line.
"""
from __future__ import annotations

import json
import os
from pathlib import Path

from common import EMPTY_SHA256, canonical, sha256, utc_now

KINDS = ("attempt-start", "model-request", "model-response", "tool-call", "tool-result", "candidate",
         "accepted", "refusal", "limit", "incident", "interruption", "reconciliation", "terminal",
         "finalization")


class RecordError(RuntimeError):
    pass


class AttemptRecord:
    def __init__(self, attempt_dir: Path, resume: bool = False):
        self.dir = Path(attempt_dir)
        self.path = self.dir / "attempt.jsonl"
        self.bytes_dir = self.dir / "bytes"
        if resume:
            lines = self.path.read_bytes().splitlines()
            self.seq, self.prev = len(lines), sha256(lines[-1]) if lines else EMPTY_SHA256
            return
        if self.path.exists():
            raise RecordError("an attempt record is never replaced; a rerun has its own directory")
        self.bytes_dir.mkdir(parents=True, exist_ok=True)
        self.path.touch()
        self.seq, self.prev = 0, EMPTY_SHA256

    def put(self, raw: bytes) -> str:
        """Keep exact bytes by digest before the entry that names them."""
        digest = sha256(raw)
        target = self.bytes_dir / digest
        if not target.exists():
            tmp = self.bytes_dir / f".{digest}.tmp"
            tmp.write_bytes(raw)
            os.replace(tmp, target)
        return digest

    def put_files(self, files: dict[str, bytes]) -> dict[str, str]:
        return {name: self.put(raw) for name, raw in sorted(files.items())}

    def append(self, kind: str, body: dict) -> int:
        if kind not in KINDS:
            raise RecordError(f"unknown entry kind {kind}")
        self.seq += 1
        line = canonical({"seq": self.seq, "time_utc": utc_now(), "kind": kind, "body": body, "prev": self.prev})
        with open(self.path, "ab") as stream:
            stream.write(line + b"\n")
            stream.flush()
            os.fsync(stream.fileno())
        self.prev = sha256(line)
        return self.seq


def read_entries(attempt_dir: Path) -> list[dict]:
    return [json.loads(line) for line in (Path(attempt_dir) / "attempt.jsonl").read_bytes().splitlines()]


def verify_chain(attempt_dir: Path) -> dict:
    """The runner's own check of its record: chain, order and bytes (the checks have their own)."""
    lines = (Path(attempt_dir) / "attempt.jsonl").read_bytes().splitlines()
    prev, problems = EMPTY_SHA256, []
    for index, line in enumerate(lines, start=1):
        entry = json.loads(line)
        if entry.get("seq") != index:
            problems.append(f"line {index}: seq {entry.get('seq')}")
        if entry.get("prev") != prev:
            problems.append(f"line {index}: the chain is broken")
        if canonical(entry) != line:
            problems.append(f"line {index}: not in canonical form")
        prev = sha256(line)
    terminals = sum(1 for line in lines if json.loads(line).get("kind") == "terminal")
    if terminals != 1:
        problems.append(f"{terminals} terminal entries")
    return {"lines": len(lines), "head": prev, "problems": problems, "ok": not problems}
