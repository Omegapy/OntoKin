"""Reconciliation of an interrupted attempt from the actual accepted state (TASK-024).

An attempt whose record has no terminal entry was interrupted. It is not resumed: this step
reads the accepted store (C273's pointer, or the Agent/0.2 service's accepted pointer through a
new request), compares it with the last accepted decision in the record, writes what it found
and what it concluded, and ends the attempt with the terminal cause `interrupted`. Nothing is
repeated before it, and a rerun has its own identifier (contract section 11).
"""
from __future__ import annotations

import json
from pathlib import Path

from common import c273_harness, sha256
from record import AttemptRecord, read_entries


def _point(entries: list[dict]) -> str:
    calls = [e for e in entries if e["kind"] == "tool-call" and e["body"]["executed"]]
    if not calls:
        return "before-submission"
    last = calls[-1]["body"]
    if last["kind"] != "submission":
        return "before-submission"
    done = any(e["kind"] == "candidate" and e["body"]["toolCallId"] == last["toolCallId"] for e in entries)
    return "after-decision" if done else "during-decision"


def store_pointer(attempt_dir: Path, route: str, project: str | None = None) -> str | None:
    if route == "blender_python":
        pointer = Path(attempt_dir) / "store" / "CURRENT"
        return pointer.read_text(encoding="utf-8").strip() if pointer.is_file() else None
    from tools_ontokin import OntoKinTools

    class _Quiet:
        known: set = set()
    tools = OntoKinTools(attempt_dir, _Quiet(), project)
    return tools.accepted_revision(30.0)


def reconcile_unfinished(attempt_dir: Path, detail: str = "the runner stopped before the attempt's terminal entry") -> dict:
    attempt_dir = Path(attempt_dir)
    entries = read_entries(attempt_dir)
    if any(e["kind"] == "terminal" for e in entries):
        return {"reconciled": False, "reason": "the attempt has its terminal entry"}
    start = next(e["body"] for e in entries if e["kind"] == "attempt-start")
    route = start["attemptId"]["routeId"]
    last_accepted = ([e["body"]["acceptedRevision"] for e in entries if e["kind"] == "accepted"]
                     or [start["start"]["acceptedRevision"]])[-1]
    point = _point(entries)
    record = AttemptRecord(attempt_dir, resume=True)
    record.append("interruption", {"point": point, "detail": detail})
    found = store_pointer(attempt_dir, route, f"c274-{start['opaqueId']}")
    if found == last_accepted:
        concluded = "the accepted store holds the last accepted decision of the record; nothing else was accepted"
    else:
        concluded = ("the accepted store moved after the last recorded decision: the interrupted submission was "
                     "accepted; it is recorded here from the store, and no operation is repeated")
    record.append("reconciliation", {"point": point, "found": {"acceptedRevision": found},
                                     "concluded": concluded, "acceptedRevision": found})
    if found != last_accepted and found is not None:
        if route == "blender_python":
            files, artifacts = c273_harness("staging").AcceptedStore.retrieve.__get__(_StoreView(attempt_dir))(found)
        else:
            from tools_ontokin import OntoKinTools

            class _Quiet:
                known: set = set()
            files, artifacts = OntoKinTools(attempt_dir, _Quiet(), f"c274-{start['opaqueId']}").program_files(found), {}
        record.append("accepted", {"acceptedRevision": found, "sourceRevision": found if route == "ontokin" else
                                   c273_harness("staging").source_revision(files), "parent": last_accepted,
                                   "candidateId": None, "files": record.put_files(files),
                                   "artifacts": record.put_files(artifacts)})
    counters = {"tokens": None, "outputTokens": None,
                "toolCalls": sum(1 for e in entries if e["kind"] == "tool-call"),
                "submissions": sum(1 for e in entries if e["kind"] == "tool-call" and e["body"]["kind"] == "submission"),
                "elapsedS": None}
    responses = [e["body"] for e in entries if e["kind"] == "model-response"]
    if responses:
        counters["tokens"], counters["outputTokens"] = responses[-1]["counters"]["tokens"], responses[-1]["counters"]["outputTokens"]
    candidates = [e["body"] for e in entries if e["kind"] == "candidate"]
    record.append("terminal", {"cause": "interrupted", "limit": None, "incidentKind": None,
                               "startAcceptedRevision": start["start"]["acceptedRevision"], "finalAcceptedRevision": found,
                               "counters": counters, "elapsedS": None,
                               "firstSubmission": ({"candidateId": candidates[0]["candidateId"],
                                                    "status": candidates[0]["decision"]["status"]} if candidates else None),
                               "submissions": counters["submissions"], "repairs": 0})
    lines = (attempt_dir / "attempt.jsonl").read_bytes().splitlines()
    record.append("finalization", {"step": "chain-head", "headSha256": sha256(lines[-1]), "lines": len(lines)})
    return {"reconciled": True, "point": point, "found": found, "concluded": concluded}


class _StoreView:
    """Just enough of C273's AcceptedStore to call its unchanged retrieve() on an existing store."""
    def __init__(self, attempt_dir: Path):
        self.root = Path(attempt_dir) / "store"
