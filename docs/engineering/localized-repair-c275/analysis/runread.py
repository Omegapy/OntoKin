"""Read-only access to a run directory of the C274 launch command, and the publication scrub (C275, ANALYSIS-SPEC).

Every file is opened for reading only. Nothing here computes an outcome: the official results and judgments
are read as they stand.
"""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
C274 = ROOT / "docs" / "engineering" / "localized-repair-c274"


def sha256_file(path: Path) -> str:
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def load_json(path: Path):
    with open(path, "rb") as f:
        return json.loads(f.read())


def entries(attempt_dir: Path) -> list[dict]:
    with open(Path(attempt_dir) / "attempt.jsonl", "rb") as f:
        return [json.loads(line) for line in f if line.strip()]


def blob(attempt_dir: Path, digest: str) -> bytes | None:
    path = Path(attempt_dir) / "bytes" / digest
    if not path.is_file():
        return None
    with open(path, "rb") as f:
        return f.read()


class Run:
    def __init__(self, run_dir: Path):
        self.dir = Path(run_dir).resolve()
        self.results = load_json(self.dir / "results.json")
        self.state = load_json(self.dir / "run-state.json")
        self.preflight_path = self.dir / "preflight.json"

    def attempts(self) -> list[dict]:
        return sorted(self.results["attempts"], key=lambda a: a["n"])

    def attempt_dir(self, opaque: str) -> Path:
        return self.dir / "attempts" / opaque

    def judgment(self, opaque: str) -> dict:
        return load_json(self.attempt_dir(opaque) / "judgment.json")

    def entries(self, opaque: str) -> list[dict]:
        return entries(self.attempt_dir(opaque))


def is_count(value) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def calls(record: list[dict]) -> list[dict]:
    """The model calls of an attempt in order: each with its request and response entries."""
    out, pending = [], {}
    for e in record:
        if e["kind"] == "model-request":
            pending[e["body"]["call"]] = e
        elif e["kind"] == "model-response":
            out.append({"call": e["body"]["call"], "request": pending.get(e["body"]["call"]), "response": e})
    return out


def first_request(attempt_dir: Path, record: list[dict]) -> dict | None:
    """The first request as the runner composed it, from bytes/ (cli: system, firstMessage, tools; fake: messages)."""
    first = next((e for e in record if e["kind"] == "model-request"), None)
    if first is None:
        return None
    raw = blob(attempt_dir, first["body"].get("requestSha256") or "")
    if raw is None:
        return None
    g = json.loads(raw)
    message = g.get("firstMessage")
    if message is None:
        try:
            message = g["messages"][0]["content"][0]["text"]
        except (KeyError, IndexError, TypeError):
            message = None
    return {"system": g.get("system"), "firstMessage": message, "tools": g.get("tools"), "bytes": len(raw),
            "sha256": first["body"].get("requestSha256")}


def replacements(run_dir: Path, checkout: Path = ROOT) -> list[tuple[str, str]]:
    run_dir = Path(run_dir).resolve()
    local = next((p for p in [run_dir, *run_dir.parents] if p.name == "OntoKin-local"), None)
    pairs = [(str(Path(checkout).resolve()), "<checkout>"), (str(run_dir), "<run>")]
    if local is not None:
        pairs += [(str(local), "<OntoKin-local>"), (str(local.parent), "<clone-parent>")]
    home = os.path.expanduser("~")
    if home and home != "/":
        pairs.append((home, "~"))
    pairs.append(("/private/tmp/thread-", "<thread-cwd>/thread-"))
    return pairs


def scrub(value, pairs: list[tuple[str, str]]):
    if isinstance(value, dict):
        return {k: scrub(v, pairs) for k, v in value.items()}
    if isinstance(value, list):
        return [scrub(v, pairs) for v in value]
    if isinstance(value, str):
        for old, new in pairs:
            if old:
                value = value.replace(old, new)
        return value
    return value


def write_json(path: Path, value) -> None:
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(json.dumps(value, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
