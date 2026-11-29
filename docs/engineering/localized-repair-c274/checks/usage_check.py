"""The usage recomputation and the limits in force (TASK-027; TRIAL-CONTRACT.md version 2, sections 4 and 6).

``usage(record)`` recomputes the attempt's token sum from the single calls' records by RP's rule
(input, cached input included once, plus output, reasoning included once inside output) and
compares it with the runner's counter. When any call's usage lacks ``input`` or ``output`` the
total is ``"missing"``, never zero or an estimate, and token efficiency is unscorable.

``limits(record, repo_root)`` checks that the limits in force were read from the admitted plan
(RP, or a reviewed amendment named with its SHA-256) and that every limit held: the counts of the
record never pass a limit with an executed call, and the attempt ended at the first exhausted
one. ``load_record`` already refuses a record that executes a call beyond a limit; this module
states the result.

Standard library only.
"""
from __future__ import annotations

import json
from pathlib import Path

import attempt_record
import reuse

MISSING = "missing"


def usage(record: dict) -> dict:
    """Tokens by class and the sum compared with the limit, recomputed from the calls' records."""
    calls, total, output = [], 0, 0
    classes = {"input": 0, "cachedInput": 0, "cacheCreationInput": 0, "output": 0, "reasoning": 0}
    complete, missing_at = True, None
    for entry in record["responses"]:
        b = entry["body"]
        u = b["usage"]
        row = {"call": b["call"], "status": b["status"], "usage": u, "rawReported": b["usageRaw"] is not None}
        if u is None or u["input"] is None or u["output"] is None:
            complete = False
            missing_at = missing_at or b["call"]
            row["sum"] = MISSING
        else:
            row["sum"] = u["input"] + u["output"]
            total += row["sum"]
            output += u["output"]
            for name in classes:
                if u[name] is not None and type(classes[name]) is int:
                    classes[name] += u[name]
                elif u[name] is None and name in ("cachedInput", "cacheCreationInput", "reasoning"):
                    classes[name] = classes[name] if type(classes[name]) is str else "not reported in every call"
        calls.append(row)
    recomputed = total if complete else MISSING
    counter = record["terminal"]["counters"]["tokens"]
    agrees = (counter is None and recomputed == MISSING) or counter == recomputed
    return {"rule": "sum over all calls of input (cached input included exactly once) plus output (reasoning included once)",
            "tokens": recomputed, "outputTokens": output if complete else MISSING, "byClass": classes, "calls": calls,
            "runnerCounter": counter, "agreesWithRunner": agrees, "missingFromCall": missing_at,
            "tokenEfficiency": "scorable" if complete else "unscorable",
            "limit": record["limits"]["inputPlusOutputTokensPerAttempt"]}


def _plan(repo: Path, plan: dict) -> tuple[dict | None, list]:
    faults = []
    path = repo / plan["path"]
    try:
        raw = path.read_bytes()
    except OSError:
        return None, [{"code": "PLAN", "detail": f"the plan {plan['path']} cannot be read"}]
    if attempt_record.sha256(raw) != plan["sha256"]:
        faults.append({"code": "PLAN", "detail": "the plan's bytes are not the SHA-256 the record names"})
    if plan["path"] == reuse.RUN_PLAN and plan["sha256"] != reuse.DATA_PINS[reuse.RUN_PLAN]:
        faults.append({"code": "PLAN", "detail": "the record names another SHA-256 for the frozen run plan"})
    document = None
    try:
        document = attempt_record.parse_json(raw)
    except attempt_record.RecordFault:
        faults.append({"code": "PLAN", "detail": "the plan is not strict JSON"})
    return document, faults


def limits(record: dict, repo_root: Path) -> dict:
    """The limits in force read from the admitted plan, and whether each held (contract section 4)."""
    repo = Path(repo_root)
    plan = record["start"]["plan"]
    faults = []
    source = plan["amendment"] or {"path": plan["path"], "sha256": plan["sha256"]}
    document, found = _plan(repo, {"path": plan["path"], "sha256": plan["sha256"]})
    faults += found
    if plan["amendment"] is not None:
        document, found = _plan(repo, plan["amendment"])
        faults += found
    budgets = (document or {}).get("budgets") if type(document) is dict else None
    if type(budgets) is not dict:
        faults.append({"code": "PLAN", "detail": "the plan in force has no budgets"})
        budgets = {}
    in_force = {name: budgets.get(name) for name in attempt_record.LIMITS}
    if in_force != record["limits"]:
        faults.append({"code": "PLAN", "detail": f"the record's limits {record['limits']} are not the plan's {in_force}"})
    terminal = record["terminal"]
    counters = terminal["counters"]
    executed = [t for t in record["toolCalls"] if t["body"]["executed"]]
    submissions = [t for t in executed if t["body"]["kind"] == "submission"]
    observed = {
        "inputPlusOutputTokensPerAttempt": counters["tokens"],
        "outputTokensPerAttempt": counters["outputTokens"],
        "toolCallsPerAttempt": len(executed),
        "candidateSubmissionsPerAttempt": len(submissions),
        "wallSecondsPerAttempt": terminal["elapsedS"],
        "toolWallSecondsPerCall": max((r["result"]["body"]["durationS"] for r in record["results"].values()), default=0.0),
    }
    held = {}
    for name in attempt_record.LIMITS:
        value, limit = observed[name], record["limits"][name]
        if value is None:
            held[name] = None if name.startswith(("input", "output")) else True
        elif name == "toolWallSecondsPerCall":
            held[name] = all(r["result"]["body"]["durationS"] <= limit or r["result"]["body"]["timedOut"] for r in record["results"].values())
        else:
            held[name] = value <= limit
    exhausted = terminal["limit"] if terminal["cause"] == "limit" else None
    return {"source": source, "inForce": in_force, "observed": observed, "held": held,
            "allHeld": all(v is True for k, v in held.items()) and not faults, "exhausted": exhausted,
            "tokensShownToHold": counters["tokens"] is not None, "faults": faults,
            "humanCorrections": 0, "note": "nothing but tool results is sent after the first request (contract section 2)"}


def model_identity(record: dict) -> dict:
    """REQ-005: a returned model identity that differs from the pinned one flags the attempt.

    The pinned identity is the configuration's ``model`` field; a configuration without one
    leaves the comparison undetermined, which the judgment reports.
    """
    configuration = record["start"]["model"]["configuration"]
    pinned = configuration.get("model") if type(configuration.get("model")) is str else None
    returned = sorted({r["body"]["modelIdentity"] for r in record["responses"] if r["body"]["modelIdentity"] is not None})
    if pinned is None:
        return {"pinned": None, "returned": returned, "mismatch": None,
                "reason": "the configuration names no model field; the comparison is undetermined"}
    return {"pinned": pinned, "returned": returned, "mismatch": any(x != pinned for x in returned),
            "unreported": sum(1 for r in record["responses"] if r["body"]["modelIdentity"] is None)}


def dump(value) -> str:
    return json.dumps(value, sort_keys=True)
