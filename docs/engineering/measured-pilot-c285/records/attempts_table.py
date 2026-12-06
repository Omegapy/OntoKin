#!/usr/bin/env python3
"""The table of the 60 slots of C285's measured run (TASK-017, REQ-016).

    .venv/bin/python -I -B docs/engineering/measured-pilot-c285/records/attempts_table.py \
        --account docs/engineering/measured-pilot-c285/evidence/ACCOUNT-MEASURED.json \
        --ledger docs/engineering/measured-pilot-c285/evidence/LEDGER.json \
        --json docs/engineering/measured-pilot-c285/evidence/ATTEMPTS.json \
        --markdown docs/engineering/measured-pilot-c285/ATTEMPTS-TABLE.md

One row for each slot of C284's ``PILOT-PLAN.json`` sequence, in its order: the scored variant, its kind, the route,
the repetition, the launches of the slot, whether an attempt started, its end, the four verdicts, the success, the
counted, output and cache-read tokens, the tool calls, the seconds and, for an unsuccessful attempt, the reason as
the records give it (an end other than the model's, a verdict that did not pass). The figures come from the account
(``checks/account.py``, computed again from the attempts' raw records), the launches from the ledger. A figure that
the client did not report is written as missing. Counts are given by route, by kind and by assembly.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCOPE = HERE.parent
ROOT = SCOPE.parents[2]
C284 = ROOT / "docs/engineering/route-comparison-c284"
VERDICTS = ("correctness", "geometry", "identity", "recovery")
ROUTE = {"ontokin": "OntoKin", "blender": "Blender/Python"}


def reason(row: dict) -> str | None:
    if row is None:
        return "no attempt started"
    if row.get("successful"):
        return None
    parts = []
    if row.get("end") != "model_ended":
        parts.append(f"ended as {row.get('end')}")
    for name in VERDICTS:
        value = (row.get("verdicts") or {}).get(name)
        if value not in (None, "pass"):
            parts.append(f"{name} {value}")
    for name, value in (row.get("missing_or_inconclusive") or {}).items():
        parts.append(f"{name}: {value}" if isinstance(value, str) else f"{name} missing or inconclusive")
    return "; ".join(parts) or "unsuccessful (see the attempt's verdicts)"


def tally(rows: list[dict], key: str) -> dict:
    out = {}
    for r in rows:
        t = out.setdefault(r[key], {"slots": 0, "started": 0, "successful": 0, "ends": {}})
        t["slots"] += 1
        if r["started"]:
            t["started"] += 1
            t["successful"] += 1 if r["successful"] else 0
            t["ends"][r["end"]] = t["ends"].get(r["end"], 0) + 1
    return dict(sorted(out.items()))


def fmt(value) -> str:
    if value is None:
        return "missing"
    if isinstance(value, bool):
        return "yes" if value else "no"
    if isinstance(value, int):
        return f"{value:,}"
    return str(value)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--account", type=Path, required=True)
    parser.add_argument("--ledger", type=Path, required=True)
    parser.add_argument("--json", type=Path, required=True)
    parser.add_argument("--markdown", type=Path, required=True)
    args = parser.parse_args(argv)
    plan = json.loads((C284 / "PILOT-PLAN.json").read_text(encoding="utf-8"))
    manifest = {t["id"]: t for t in json.loads((C284 / "MANIFEST.json").read_text(encoding="utf-8"))["tasks"]}
    account = json.loads(args.account.read_text(encoding="utf-8"))
    ledger = json.loads(args.ledger.read_text(encoding="utf-8"))
    by_id = {r["id"]: r for r in account["attempts"]}
    launches = [e for e in ledger["launches"] if e.get("use") == "measured"]
    rows = []
    for slot in plan["sequence"]:
        mine = [e for e in launches if e.get("slot") == slot["n"]]
        started = [e for e in mine if e.get("started")]
        if len(started) > 1:
            raise SystemExit(f"slot {slot['n']}: more than one started attempt")
        a = by_id.get(started[0]["id"]) if started else None
        if started and a is None:
            raise SystemExit(f"slot {slot['n']}: {started[0]['id']} started but the account has no row")
        usage = (a or {}).get("usage") or {}
        rows.append({
            "slot": slot["n"], "task": slot["task"], "kind": slot["kind"], "assembly": manifest[slot["task"]]["assembly"],
            "route": slot["route"], "repetition": slot["repetition"],
            "launches": [e["id"] for e in mine], "attempt": started[0]["id"] if started else None,
            "started": bool(started), "end": (a or {}).get("end"),
            "verdicts": {v: ((a or {}).get("verdicts") or {}).get(v) for v in VERDICTS} if a else None,
            "mechanism": (a or {}).get("mechanism"), "successful": (a or {}).get("successful") if a else None,
            "counted_tokens": usage.get("counted_tokens"), "output_tokens": usage.get("output_tokens"),
            "cache_read_tokens": usage.get("cache_read_input_tokens"), "usage_source": usage.get("source"),
            "tool_calls": (a or {}).get("tool_calls"), "seconds": (a or {}).get("seconds"),
            "reason_unsuccessful": reason(a) if started else ("no attempt started" if mine else "not launched")})
    for r in rows:
        if r["started"] and r["successful"]:
            r["reason_unsuccessful"] = None
    record = {"schema": "ontokin.c285.attempts/1", "task": "TASK-017", "requirements": ["REQ-016"],
              "how": __doc__.split("\n\n", 1)[1].strip().replace("\n", " "),
              "slots": len(rows), "started": sum(r["started"] for r in rows),
              "successful": sum(bool(r["successful"]) for r in rows if r["started"]),
              "by_route": tally(rows, "route"), "by_kind": tally(rows, "kind"), "by_assembly": tally(rows, "assembly"),
              "rows": rows}
    args.json.write_text(json.dumps(record, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    head = ("| Slot | Variant | Kind | Route | Rep. | Attempt | End | Correctness | Geometry | Identity | Recovery | "
            "Successful | Counted tokens | Output tokens | Cache-read tokens | Tool calls | Seconds | Reason if unsuccessful |\n"
            "| ---: | --- | --- | --- | ---: | --- | --- | --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |\n")
    lines = []
    for r in rows:
        v = r["verdicts"] or {}
        lines.append("| " + " | ".join([
            str(r["slot"]), r["task"], r["kind"], ROUTE[r["route"]], str(r["repetition"]),
            ", ".join(r["launches"]) or "none", fmt(r["end"]) if r["started"] else "not started",
            *[("n/a" if v.get(k) is None and k == "recovery" else fmt(v.get(k))) for k in VERDICTS],
            fmt(r["successful"]), fmt(r["counted_tokens"]), fmt(r["output_tokens"]), fmt(r["cache_read_tokens"]),
            fmt(r["tool_calls"]), fmt(r["seconds"]), r["reason_unsuccessful"] or ""]) + " |")
    counts = ["", "| Group | Slots | Started | Successful | Ends |", "| --- | ---: | ---: | ---: | --- |"]
    for label, key in (("route", "by_route"), ("kind", "by_kind"), ("assembly", "by_assembly")):
        for name, t in record[key].items():
            shown = ROUTE.get(name, name) if label == "route" else name
            ends = ", ".join(f"{k} {n}" for k, n in sorted(t["ends"].items()))
            counts.append(f"| {label}: {shown} | {t['slots']} | {t['started']} | {t['successful']} | {ends} |")
    args.markdown.write_text(head + "\n".join(lines) + "\n" + "\n".join(counts) + "\n", encoding="utf-8")
    print(json.dumps({k: record[k] for k in ("slots", "started", "successful")}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
