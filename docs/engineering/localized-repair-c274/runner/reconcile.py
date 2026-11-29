"""Reconciliation of an interrupted attempt from the actual accepted state (TASK-024).

An attempt whose record has no terminal entry was interrupted. It is not resumed: this step
reads the accepted store (C273's pointer, or the Agent/0.2 service's accepted pointer through a
new request), compares it with the last accepted decision in the record, writes what it found
and what it concluded, and ends the attempt with the terminal cause `interrupted`. Nothing is
repeated before it, and a rerun has its own identifier (contract section 11).
"""
from __future__ import annotations

import datetime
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
    return tools.accepted_revision()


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
    found = store_pointer(attempt_dir, route, f"c274-{start['opaqueId']}")
    if point == "during-decision" and found != last_accepted:
        point = "after-decision"      # the store decided and promoted; the thread never received the decision
    record = AttemptRecord(attempt_dir, resume=True)
    record.append("interruption", {"point": point, "detail": detail})
    if found == last_accepted:
        concluded = "the accepted store holds the last accepted decision of the record; nothing else was accepted"
    else:
        concluded = ("the accepted store moved after the last recorded decision: the interrupted submission was "
                     "accepted; it is recorded here from the store, and no operation is repeated")
    record.append("reconciliation", {"point": point, "found": {"acceptedRevision": found},
                                     "concluded": concluded, "acceptedRevision": found})
    submissions = [e for e in entries if e["kind"] == "tool-call" and e["body"]["kind"] == "submission" and e["body"]["executed"]]
    decided = {e["body"]["toolCallId"] for e in entries if e["kind"] == "candidate"}
    open_call = submissions[-1] if submissions and submissions[-1]["body"]["toolCallId"] not in decided else None
    moved_files = {}
    if found != last_accepted and found is not None:
        if route == "blender_python":
            moved_files = c273_harness("staging").AcceptedStore.retrieve.__get__(_StoreView(attempt_dir))(found)[0]
        else:
            from tools_ontokin import OntoKinTools

            class _Quiet0:
                known: set = set()
            moved_files = OntoKinTools(attempt_dir, _Quiet0(), f"c274-{start['opaqueId']}").program_files(found)
    if open_call is not None:
        derived = [e["seq"] for e in entries if e["kind"] == "tool-call" and e["body"]["name"] == "edit_file"
                   and e["body"]["executed"]] + [open_call["seq"]] if route == "blender_python" else [open_call["seq"]]
        record.append("candidate", {"toolCallId": open_call["body"]["toolCallId"], "submissionNumber": open_call["body"]["submissionNumber"],
                                    "candidateId": None if found == last_accepted else found,
                                    "parentAcceptedRevision": last_accepted, "files": record.put_files(moved_files),
                                    "derivedFrom": derived,
                                    "decision": {"status": "unknown" if found == last_accepted else "accepted",
                                                 "reason": "outcome-unknown", "acceptedRevisionAfter": found,
                                                 "routeDiagnostic": None, "diagnostic": None,
                                                 "decidedBy": {"reconciliation": concluded}}})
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
                                   "candidateId": found, "files": record.put_files(files),
                                   "artifacts": record.put_files(artifacts)})
    counters = {"tokens": None, "outputTokens": None,
                "toolCalls": sum(1 for e in entries if e["kind"] == "tool-call"),
                "submissions": sum(1 for e in entries if e["kind"] == "tool-call" and e["body"]["kind"] == "submission"),
                "elapsedS": _elapsed_before_interruption(entries)}
    responses = [e["body"] for e in entries if e["kind"] == "model-response"]
    if responses:
        counters["tokens"], counters["outputTokens"] = responses[-1]["counters"]["tokens"], responses[-1]["counters"]["outputTokens"]
    # The candidate written by this reconciliation counts: read the record again.
    now = read_entries(attempt_dir)
    candidates = [e["body"] for e in now if e["kind"] == "candidate"]
    record.append("terminal", {"cause": "interrupted", "limit": None, "incidentKind": None,
                               "startAcceptedRevision": start["start"]["acceptedRevision"], "finalAcceptedRevision": found,
                               "counters": counters, "elapsedS": counters["elapsedS"],
                               "firstSubmission": ({"candidateId": candidates[0]["candidateId"],
                                                    "status": candidates[0]["decision"]["status"]} if candidates else None),
                               "submissions": counters["submissions"], "repairs": _repairs(now)})
    lines = (attempt_dir / "attempt.jsonl").read_bytes().splitlines()
    record.append("finalization", {"step": "chain-head", "headSha256": sha256(lines[-1]), "lines": len(lines)})
    return {"reconciled": True, "point": point, "found": found, "concluded": concluded}


def _utc(text: str) -> datetime.datetime:
    return datetime.datetime.strptime(text, "%Y-%m-%dT%H:%M:%S.%fZ").replace(tzinfo=datetime.timezone.utc)


def _elapsed_before_interruption(entries: list[dict]) -> float:
    """The attempt's elapsed time up to its last entry before the interruption (contract section 11).

    The runner's own clock died with it, so the time is taken from the record: from the
    attempt-start entry to the last entry written before the interruption, by their `time_utc`,
    and never less than the last elapsed time that a counter recorded. The reconciliation's own
    time, which can be much later, is not counted.
    """
    start = next(e for e in entries if e["kind"] == "attempt-start")
    by_clock = (_utc(entries[-1]["time_utc"]) - _utc(start["time_utc"])).total_seconds()
    recorded = [e["body"]["counters"]["elapsedS"] for e in entries
                if e["kind"] == "model-response" and isinstance(e["body"].get("counters", {}).get("elapsedS"), (int, float))]
    return round(max([by_clock, *recorded]), 6)


def _repairs(entries: list[dict]) -> int:
    """Submissions that follow a rejected candidate, executed or not: the rule of the attempt's hooks."""
    by_call = {e["body"]["toolCallId"]: e["body"] for e in entries if e["kind"] == "candidate"}
    repairs, previous = 0, None
    for e in entries:
        if e["kind"] == "tool-call" and e["body"]["kind"] == "submission":
            if previous is not None and previous["decision"]["status"] == "rejected":
                repairs += 1
            previous = by_call.get(e["body"]["toolCallId"])
    return repairs


class _StoreView:
    """Just enough of C273's AcceptedStore to call its unchanged retrieve() on an existing store."""
    def __init__(self, attempt_dir: Path):
        self.root = Path(attempt_dir) / "store"


def finish_rebuild(attempt_dir: Path, collector) -> dict:
    """An interruption during the collector's rebuild: run it again in a new workspace, with its cause."""
    attempt_dir = Path(attempt_dir)
    entries = read_entries(attempt_dir)
    final = next(e["body"] for e in entries if e["kind"] == "terminal")["finalAcceptedRevision"]
    if any(e["kind"] == "finalization" and e["body"].get("step") == "rebuild" for e in entries):
        return {"rebuilt": False, "reason": "the rebuild is recorded"}
    route = next(e["body"] for e in entries if e["kind"] == "attempt-start")["attemptId"]["routeId"]
    delivery = next(e["body"] for e in entries if e["kind"] == "finalization" and e["body"].get("step") == "delivery"
                    and e["body"]["acceptedRevision"] == final)
    load = lambda m: {n: (attempt_dir / "bytes" / d).read_bytes() for n, d in m.items()}
    record = AttemptRecord(attempt_dir, resume=True)
    record.append("interruption", {"point": "during-rebuild", "detail": "the collector stopped before the rebuild was recorded"})
    record.append("reconciliation", {"point": "during-rebuild", "found": {"rebuildRecorded": False},
                                     "concluded": "the rebuild is run again in a new workspace; the first one left no record",
                                     "acceptedRevision": final})
    collector._rebuild(attempt_dir, record, route, final, (load(delivery["files"]), load(delivery["artifacts"])))
    lines = (attempt_dir / "attempt.jsonl").read_bytes().splitlines()
    record.append("finalization", {"step": "chain-head", "headSha256": sha256(lines[-1]), "lines": len(lines)})
    return {"rebuilt": True}
