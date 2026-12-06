#!/usr/bin/env python3
"""The search of each measured attempt for reserved content that was not its own (TASK-017; REQ-006, REQ-016).

    .venv/bin/python -I -B docs/engineering/measured-pilot-c285/checks/contamination.py --ledger LEDGER \
        --attempts DIR --record docs/engineering/measured-pilot-c285/evidence/CONTAMINATION.json

Run only after the last measured attempt has ended: it reads the scored variants' reserved files, as the account
and the reviewer may then do. Written while the run went on and run only after it.

For each scored variant it derives search terms as ``records/reservation.py`` does: from its statement and its
declaration (the two files of its directory in C284's manifest) the whole text and each line of at least 24
characters, and from its rows of C284's ``evidence/REFERENCES.json`` (its scripted references' requests and results)
each string of at least 16 characters. A term that also occurs in a file of C284 that is not reserved is dropped.

For an attempt on variant V the terms searched are those of every other scored variant (statement, declaration,
reference rows) and V's own declaration and reference rows; V's own statement is what the attempt was given, so a
term that occurs in V's statement is dropped from the attempt's search.

Where a term is found matters, so each attempt's files are searched in three parts:

* ``received``: what the model was given or got back: ``given.json`` and, in ``stream.jsonl``, the system event and
  every tool result. A term found here that the model had itself written before (in the input of an earlier tool
  call of the same attempt) is counted apart as an echo of its own writing;
* ``written``: the model's own messages and tool calls in ``stream.jsonl``;
* ``after``: every other file of the attempt's directory, which the runner, the route or the scorer wrote.

A term of V's own reference rows found in ``received`` is also compared with the attempt's own states, as the runner
recorded them in ``ATTEMPT-RECORD.json`` (the start revision and each accepted state's revision and GLB SHA-256). The
route reports the revision and the GLB hash of the state the attempt is in, so a reference's hash that equals one of
the attempt's own states is the attempt's own result coming back to it, and is counted apart. For each such term the
record names the field of the reference row it comes from (its path, never its value).

A sign that the attempt saw what it should not is a term of another variant anywhere in ``received``, a term of V's
own declaration in ``received``, or a term of V's own reference rows in ``received`` that is neither an echo of the
attempt's own writing nor one of its own states. The record gives counts, files and parts:
no term and no byte of a reserved file.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent
SCOPE = HERE.parent
ROOT = SCOPE.parents[2]
C284 = ROOT / "docs/engineering/route-comparison-c284"
RESERVED_PATH = "tasks/reserved/"
KINDS = ("statement", "declaration", "reference rows")


def tracked(prefix: str) -> list[str]:
    return subprocess.run(["git", "ls-files", "--", prefix], cwd=ROOT, capture_output=True, text=True).stdout.splitlines()


def strings(value) -> list[str]:
    if isinstance(value, str):
        return [value]
    if isinstance(value, dict):
        return [s for v in value.values() for s in strings(v)]
    if isinstance(value, list):
        return [s for v in value for s in strings(v)]
    return []


def row_fields(value, path: str = "") -> list[tuple[str, str]]:
    if isinstance(value, str):
        return [(path, value)]
    if isinstance(value, dict):
        return [f for k, v in value.items() for f in row_fields(v, f"{path}.{k}")]
    if isinstance(value, list):
        return [f for i, v in enumerate(value) for f in row_fields(v, f"{path}[{i}]")]
    return []


FIELDS: dict = {}  # (variant, term) -> the paths of the reference-row fields that hold it


def variant_terms() -> tuple[dict, dict, dict]:
    """Terms by variant and kind, each variant's statement text, and a tally."""
    manifest = json.loads((C284 / "MANIFEST.json").read_text(encoding="utf-8"))
    scored = [t for t in manifest["tasks"] if t["set"] != "practice"]
    c284_files = tracked("docs/engineering/route-comparison-c284")
    references = json.loads((C284 / "evidence/REFERENCES.json").read_text(encoding="utf-8"))
    corpus = b"\n".join((ROOT / f).read_bytes() for f in c284_files
                        if RESERVED_PATH not in f and not f.endswith("evidence/REFERENCES.json"))
    terms, statements, tally = {}, {}, {}
    for task in scored:
        found = {k: set() for k in KINDS}
        prefix = f"docs/engineering/route-comparison-c284/{task['path']}/"
        files = [f for f in c284_files if f.startswith(prefix)]
        for name in files:
            data = (ROOT / name).read_bytes()
            text = data.decode("utf-8")
            digest = hashlib.sha256(data).hexdigest()
            if digest == task["statement_sha256"]:
                kind = "statement"
                statements[task["id"]] = text
            elif digest == task["declaration_sha256"]:
                kind = "declaration"
            else:
                raise SystemExit(f"{task['id']}: a reserved file matches neither recorded SHA-256")
            found[kind].add(text.strip())
            found[kind] |= {line.strip() for line in text.splitlines() if len(line.strip()) >= 24}
        for row in references["rows"]:
            if row.get("task") == task["id"]:
                for path, s in row_fields({k: v for k, v in row.items()
                                           if k not in ("task", "set", "assembly", "kind", "route")}):
                    if len(s) >= 16:
                        found["reference rows"].add(s)
                        FIELDS.setdefault((task["id"], s), set()).add(f"{row.get('route')}{path}")
        terms[task["id"]] = {k: {t for t in v if t and t.encode("utf-8") not in corpus} for k, v in found.items()}
        tally[task["id"]] = {"files": len(files), **{k: len(terms[task["id"]][k]) for k in KINDS}}
    return terms, statements, tally


def forbidden(variant: str, terms: dict, statements: dict) -> dict:
    """(label, kind) -> terms that an attempt on ``variant`` should not have received."""
    own = statements[variant]
    out = {}
    for other, by_kind in terms.items():
        for kind, found in by_kind.items():
            if other == variant and kind == "statement":
                continue
            label = "own" if other == variant else "other"
            out.setdefault((label, kind), set()).update(t for t in found if t not in own)
    return out


def count(text: str, terms: dict) -> dict:
    out = {}
    for (label, kind), found in terms.items():
        n = sum(1 for t in found if t in text)
        if n:
            out[f"{label} {kind}"] = n
    return out


def stream_parts(path: Path) -> tuple[list[str], list[str]]:
    """The texts the model received and wrote, in order (tool results; system; messages and tool inputs)."""
    received, written = [], []
    for line in path.read_bytes().splitlines():
        try:
            event = json.loads(line)
        except ValueError:
            continue
        if event.get("type") == "system":
            received.append("\n".join(strings(event)))
            continue
        message = event.get("message") or {}
        content = message.get("content")
        blocks = content if isinstance(content, list) else [{"type": "text", "text": content}] if content else []
        for block in blocks:
            if not isinstance(block, dict):
                continue
            text = "\n".join(strings(block))
            if block.get("type") == "tool_result" or message.get("role") == "user":
                received.append(text)
            else:
                # (how many received texts preceded it, what the model wrote)
                written.append((len(received),
                                "\n".join(strings(block.get("input"))) if block.get("type") == "tool_use" else text))
    return received, written


def own_states(directory: Path) -> set:
    path = directory / "ATTEMPT-RECORD.json"
    if not path.is_file():
        return set()
    record = json.loads(path.read_text(encoding="utf-8"))
    out = {record.get("start_revision")}
    for state in record.get("states") or []:
        out |= {state.get("revision"), state.get("glb_sha256")}
    return {s for s in out if s}


def search_attempt(directory: Path, terms: dict, variant: str) -> dict:
    result = {"received": {}, "received_echo_of_own_writing": {}, "received_own_state": {},
              "received_own_state_fields": [], "written": {}, "after": {}, "after_files": []}
    states = own_states(directory)
    given = directory / "given.json"
    if given.is_file():
        result["received"] = count(given.read_text(encoding="utf-8", errors="replace"), terms)
    stream = directory / "stream.jsonl"
    if stream.is_file():
        received, written = stream_parts(stream)
        for i, text in enumerate(received):
            before = "\n".join(w for pos, w in written if pos <= i)
            for key, n in count(text, terms).items():
                label, kind = key.split(" ", 1)
                hits = [t for t in terms[(label, kind)] if t in text]
                echo = [t for t in hits if t in before]
                state = [t for t in hits if t not in before and label == "own" and kind == "reference rows"
                         and t in states]
                rest = len(hits) - len(echo) - len(state)
                for name, group in (("received", rest), ("received_echo_of_own_writing", len(echo)),
                                    ("received_own_state", len(state))):
                    if group:
                        result[name][key] = result[name].get(key, 0) + group
                for t in state:
                    result["received_own_state_fields"] += sorted(FIELDS.get((variant, t), set()))
        result["written"] = count("\n".join(w for _, w in written), terms)
    for p in sorted(directory.rglob("*")):
        if p.is_symlink() or not p.is_file() or p.name in ("given.json", "stream.jsonl"):
            continue
        found = count(p.read_bytes().decode("utf-8", errors="replace"), terms)
        if found:
            result["after_files"].append({"file": p.relative_to(directory).as_posix(), "found": found})
            for k, n in found.items():
                result["after"][k] = result["after"].get(k, 0) + n
    result["received_own_state_fields"] = sorted(set(result["received_own_state_fields"]))
    received = result["received"]
    result["sign"] = any(k.startswith("other ") for k in received) or any(k.startswith("own ") for k in received)
    return result


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--ledger", type=Path, required=True)
    parser.add_argument("--attempts", type=Path, required=True)
    parser.add_argument("--use", default="measured")
    parser.add_argument("--record", type=Path)
    args = parser.parse_args(argv)
    ledger = json.loads(args.ledger.read_text(encoding="utf-8"))
    terms, statements, tally = variant_terms()
    rows = []
    for entry in ledger["attempts"]:
        if entry.get("use") != args.use:
            continue
        directory = args.attempts / entry["output"]
        if not directory.is_dir():
            rows.append({"id": entry["id"], "task": entry["task"], "route": entry["route"], "missing": True, "sign": None})
            continue
        rows.append({"id": entry["id"], "task": entry["task"], "route": entry["route"]}
                    | search_attempt(directory, forbidden(entry["task"], terms, statements), entry["task"]))
    record = {"schema": "ontokin.c285.contamination/1", "task": "TASK-017", "requirements": ["REQ-006", "REQ-016"],
              "use": args.use, "how": __doc__.split("\n\n", 1)[1].strip().replace("\n", " "),
              "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              "terms_by_variant": tally, "attempts_searched": len(rows),
              "attempts_with_a_sign": [r["id"] for r in rows if r.get("sign")],
              "attempts_missing": [r["id"] for r in rows if r.get("missing")],
              "attempts": rows}
    if args.record:
        args.record.write_text(json.dumps(record, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({k: record[k] for k in ("attempts_searched", "attempts_with_a_sign", "attempts_missing")}, indent=1))
    return 0 if not record["attempts_with_a_sign"] and not record["attempts_missing"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
