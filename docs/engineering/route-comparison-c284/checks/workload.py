"""The practice attempts' workload, the limits of a measured attempt and the pilot's plan (C284, TASK-022; REQ-016,
REQ-017, REQ-021).

    .venv/bin/python -B docs/engineering/route-comparison-c284/checks/workload.py \
        --attempts ../OntoKin-local/c284/attempts \
        --record docs/engineering/route-comparison-c284/evidence/WORKLOAD.json \
        --plan docs/engineering/route-comparison-c284/PILOT-PLAN.json

**The workload.** Every started practice attempt of the ledger, read from its own record (``ATTEMPT-RECORD.json``):
its counted tokens (input, cache creation, cache read and output, each once; PROTOCOL section 7), output tokens,
cache-read tokens, tool calls and wall time. For each route and kind, and for each route, assembly and kind: the
number of attempts, the successful ones, and the least, the median and the largest value of each measure. Every
attempt counts, whatever its end.

**The limits of a measured attempt.** The owner's ceilings of a practice attempt (DEC-014) are kept for the pilot,
the same on both routes, when the largest practice value of each measure on either route stays at or below
``KEEP_AT`` of its ceiling; a measure above that is reported for a decision, never raised here. Beside each limit
stand the largest practice value on each route and the margin.

**The pilot's plan.** DEC-007's three repetitions of each scored variant on each route (60 measured attempts). The
order: three rounds, each over the scored variants in the manifest's order, the route that goes first alternating
from case to case and from round to round. The upper bound in attempts, counted tokens and time: the counted
tokens bounded by each attempt's ceilings (cache-read and output) plus the largest practice input and
cache-creation tokens of its kind times ``INPUT_FACTOR`` (an estimate, labelled as one, since input is not capped);
the time by each attempt's wall-time limit plus the largest practice overhead of the runner. The expected values
from the practice medians stand beside the bound. No figure is in money.

Standard library only.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import statistics
import subprocess
from datetime import datetime

HERE = Path(__file__).resolve().parent
SCOPE = HERE.parent
ROOT = SCOPE.parents[2]
MEASURES = ("counted_tokens", "output_tokens", "cache_read_tokens", "tool_calls", "seconds")
KEEP_AT = 0.7          # the largest practice value may reach 70 % of a ceiling and the ceiling is kept
INPUT_FACTOR = 3       # the input and cache-creation tokens of an attempt, bounded by three times the largest seen
REPETITIONS = 3        # DEC-007
# A limit above KEEP_AT that the owner decided, with the decision (OWNER-DECISIONS.md); never raised here.
OWNER_DECIDED = {"construction tool_call_limit": "kept at 50 by the owner's decision answered at 04:30:18Z on 2026-12-06 (OWNER-DECISIONS.md)"}
ROUTES = ("ontokin", "blender")


def group_of(kind: str) -> str:
    return "construction" if kind == "construction" else "other_kinds"


def values(record: dict, launched: str, ended: str) -> dict:
    usage = record["usage"]
    f = "%Y-%m-%dT%H:%M:%SZ"
    overhead = (datetime.strptime(ended, f) - datetime.strptime(launched, f)).total_seconds() - record["seconds"]
    return {"counted_tokens": usage["counted_tokens"], "output_tokens": usage["output_tokens"],
            "cache_read_tokens": usage["cache_read_input_tokens"], "tool_calls": record["tool_calls"],
            "seconds": record["seconds"],
            "input_and_cache_creation_tokens": usage["input_tokens"] + usage["cache_creation_input_tokens"],
            "runner_overhead_s": round(max(overhead, 0.0), 2)}


def summary(rows: list[dict]) -> dict:
    out = {"attempts": len(rows), "successful": sum(1 for r in rows if r["successful"]),
           "ends": {e: sum(1 for r in rows if r["end"] == e) for e in sorted({r["end"] for r in rows})}}
    for m in MEASURES:
        xs = [r[m] for r in rows]
        out[m] = {"least": min(xs), "median": statistics.median(xs), "largest": max(xs), "values": xs}
    return out


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--attempts", type=Path, required=True)
    parser.add_argument("--record", type=Path)
    parser.add_argument("--plan", type=Path)
    args = parser.parse_args(argv)
    ledger = json.loads((SCOPE / "evidence/LEDGER.json").read_text(encoding="utf-8"))
    manifest = json.loads((SCOPE / "MANIFEST.json").read_text(encoding="utf-8"))
    ceilings = ledger["ceilings"]
    rows = []
    for entry in ledger["attempts"]:
        directory = args.attempts / Path(entry["output"]).name
        record = json.loads((directory / "ATTEMPT-RECORD.json").read_text(encoding="utf-8"))
        verdicts = json.loads((directory / "VERDICTS.json").read_text(encoding="utf-8"))
        rows.append({"id": entry["id"], "task": record["task"], "route": record["route"], "assembly": record["assembly"],
                     "kind": record["kind"], "end": record["end"], "successful": verdicts["successful"],
                     **values(record, entry["launched_utc"], entry["ended_utc"])})
    by_route_kind, by_route_assembly_kind = {}, {}
    for r in rows:
        by_route_kind.setdefault(f"{r['route']} / {r['kind']}", []).append(r)
        by_route_assembly_kind.setdefault(f"{r['route']} / {r['assembly']} / {r['kind']}", []).append(r)
    limit_of = {"counted_tokens": None, "output_tokens": "output_tokens", "cache_read_tokens": "cache_read_tokens",
                "tool_calls": "tool_call_limit", "seconds": "time_limit_s"}
    limits, to_decide = {}, []  # to_decide: a limit above KEEP_AT, which only the owner keeps or changes
    for group, cap in ceilings.items():
        members = [r for r in rows if group_of(r["kind"]) == group]
        entries = {}
        for m, key in limit_of.items():
            if key is None:
                continue
            largest = {route: max((r[m] for r in members if r["route"] == route), default=None) for route in ROUTES}
            measured = [v for v in largest.values() if v is not None]
            entry = {"limit": cap[key], "largest_practice": largest,
                     "margin": {route: (None if v is None else round(cap[key] - v, 2)) for route, v in largest.items()},
                     "largest_share_of_limit": round(max(measured) / cap[key], 3) if measured else None,
                     "rests_on_measurement": len(measured) == len(ROUTES)}
            entry["kept"] = bool(measured) and max(measured) <= KEEP_AT * cap[key]
            if not entry["kept"]:
                to_decide.append(f"{group} {key}")
            entries[key] = entry
        limits[group] = entries
    measured_limits = {group: {k: e["limit"] for k, e in entries.items()} for group, entries in limits.items()}
    # the pilot's plan
    scored = [t for t in manifest["tasks"] if t["set"] == "scored"]
    order = []
    for rep in range(1, REPETITIONS + 1):
        for i, t in enumerate(scored):
            first = ROUTES[(i + rep - 1) % 2]  # alternating from case to case, and flipped from round to round
            for route in (first, ROUTES[1 - ROUTES.index(first)]):
                order.append({"n": len(order) + 1, "repetition": rep, "task": t["id"], "kind": t["kind"], "route": route})
    input_bound = {g: max((r["input_and_cache_creation_tokens"] for r in rows if group_of(r["kind"]) == g), default=None)
                   for g in ceilings}
    overhead = max((r["runner_overhead_s"] for r in rows), default=None)
    counted_bound = time_bound = 0
    expected_tokens = expected_seconds = 0.0
    for item in order:
        g = group_of(item["kind"])
        counted_bound += measured_limits[g]["cache_read_tokens"] + measured_limits[g]["output_tokens"] + INPUT_FACTOR * input_bound[g]
        time_bound += measured_limits[g]["time_limit_s"] + overhead
        same = by_route_kind.get(f"{item['route']} / {item['kind']}", [])
        expected_tokens += statistics.median(r["counted_tokens"] for r in same)
        expected_seconds += statistics.median(r["seconds"] for r in same) + statistics.median(r["runner_overhead_s"] for r in same)
    revision = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    record = {"schema": "ontokin.c284.workload/1", "task": "TASK-022", "requirements": ["REQ-016", "REQ-017", "REQ-021"],
              "code_revision": revision,
              "how": "every started practice attempt of the ledger, from its ATTEMPT-RECORD.json and VERDICTS.json",
              "counted_tokens": "input + cache creation + cache read + output, each once (PROTOCOL section 7), as the client reports them at the end",
              "attempts": len(rows), "by_route_and_kind": {k: summary(v) for k, v in sorted(by_route_kind.items())},
              "by_route_assembly_and_kind": {k: summary(v) for k, v in sorted(by_route_assembly_kind.items())},
              "limits_of_a_measured_attempt": limits, "keep_at": KEEP_AT, "to_decide": to_decide,
              "largest_input_and_cache_creation_tokens": input_bound, "largest_runner_overhead_s": overhead,
              "rows": rows}
    plan = {"schema": "ontokin.c284.pilot-plan/1", "task": "TASK-022", "requirements": ["REQ-017", "REQ-021"],
            "workload_code_revision": revision,
            "scored_variants": [t["id"] for t in scored], "routes": list(ROUTES), "repetitions": REPETITIONS,
            "repetitions_reason": "DEC-007's three repetitions of each scored variant on each route: the decision rule's thresholds are justified for three repetitions (DECISION-RULE.md section 6), and the practice workload leaves the bound below within the owner's order of effort",
            "attempts": len(order),
            "limits_of_a_measured_attempt": measured_limits,
            "limits_reason": (f"the owner's practice ceilings (DEC-014), the same on both routes; every largest practice value is at or below {int(KEEP_AT * 100)} % of its ceiling"
                              + ("" if not to_decide else ", except: " + "; ".join(f"{k}, {OWNER_DECIDED.get(k, 'for the owner, not yet decided')}" for k in to_decide))),
            "limits_decided_by_the_owner": {k: OWNER_DECIDED[k] for k in to_decide if k in OWNER_DECIDED},
            "limits_awaiting_the_owner": [k for k in to_decide if k not in OWNER_DECIDED],
            "same_limits_on_both_routes": True,
            "order": "three rounds over the scored variants in the manifest's order; within a round the route that goes first alternates from case to case, OntoKin first on WB-S1 in rounds 1 and 3 and Blender/Python first on it in round 2, so that each scored variant has each route first at least once",
            "sequence": order,
            "upper_bound": {"attempts": len(order), "counted_tokens": int(counted_bound), "seconds": round(time_bound),
                            "how": f"each attempt at its cache-read and output ceilings plus {INPUT_FACTOR} times the largest practice input and cache-creation tokens of its kind (an estimate: input is not capped); each at its wall-time limit plus the largest practice runner overhead"},
            "expected_from_practice": {"counted_tokens": int(expected_tokens), "seconds": round(expected_seconds),
                                       "how": "the practice median of each route and kind, once for each attempt of the plan; an estimate"},
            "money": "no figure in money: the attempts run on the owner's subscription"}
    if args.record:
        args.record.write_text(json.dumps(record, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    if args.plan:
        args.plan.write_text(json.dumps(plan, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"attempts": len(rows), "to_decide": to_decide, "upper_bound": plan["upper_bound"],
                      "expected": plan["expected_from_practice"],
                      "by_route_and_kind": {k: {m: v[m]["largest"] for m in MEASURES} | {"successful": v["successful"], "attempts": v["attempts"]}
                                            for k, v in record["by_route_and_kind"].items()}}, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
