#!/usr/bin/env python3
"""Add an entry to C284's effort record, or render it (TASK-005, DEC-020, REQ-017).

    .venv/bin/python -I -B docs/engineering/route-comparison-c284/checks/effort.py add ID ROUTE CATEGORY START END WHO "WORK" ["NOTE"]
    .venv/bin/python -I -B docs/engineering/route-comparison-c284/checks/effort.py correct ID START END "REASON"
    .venv/bin/python -I -B docs/engineering/route-comparison-c284/checks/effort.py render

evidence/EFFORT.json is the canonical list; ``render`` rewrites the table and the totals between the markers of
EFFORT.md. START and END are UTC times (YYYY-MM-DDTHH:MM:SSZ). ROUTE is ontokin, blender or shared. CATEGORY is one
of the four categories or ``review-records-administration``. ``correct`` changes an entry's times and keeps the
earlier times with the reason in the entry's ``corrected_from`` list, which the table shows in the entry's note.
"""
from __future__ import annotations

import json
import sys
from datetime import datetime
from pathlib import Path

SCOPE = Path(__file__).resolve().parents[1]
DATA = SCOPE / "evidence/EFFORT.json"
DOC = SCOPE / "EFFORT.md"
ROUTES = ("ontokin", "blender", "shared")
CATEGORIES = ("reusable-tooling", "preparation-of-one-object", "maintenance-of-one-object", "effort-of-an-attempt",
              "review-records-administration")
BEGIN, END = "<!-- effort-table:begin -->", "<!-- effort-table:end -->"


def minutes(e: dict) -> float:
    f = "%Y-%m-%dT%H:%M:%SZ"
    return round((datetime.strptime(e["end"], f) - datetime.strptime(e["start"], f)).total_seconds() / 60, 1)


def render() -> None:
    data = json.loads(DATA.read_text())
    rows = ["| ID | Route | Category | Start (UTC) | End (UTC) | Minutes | Who | Work | Note |",
            "| --- | --- | --- | --- | --- | ---: | --- | --- | --- |"]
    totals: dict = {}
    for e in data["entries"]:
        m = minutes(e)
        totals.setdefault(e["route"], {}).setdefault(e["category"], 0.0)
        totals[e["route"]][e["category"]] += m
        note = e.get("note", "")
        for c in e.get("corrected_from", []):
            note += (" " if note else "") + f"Corrected from {c['start']} to {c['end']}: {c['reason']}"
        rows.append(f"| {e['id']} | {e['route']} | {e['category']} | {e['start']} | {e['end']} | {m} | {e['who']} | "
                    f"{e['work']} | {note} |")
    rows += ["", "Totals in minutes, by route and category (computed from the entries):", "",
             "| Route | " + " | ".join(CATEGORIES) + " | All |", "| --- |" + " ---: |" * (len(CATEGORIES) + 1)]
    for r in ROUTES:
        vals = [round(totals.get(r, {}).get(c, 0.0), 1) for c in CATEGORIES]
        rows.append(f"| {r} | " + " | ".join(str(v) for v in vals) + f" | {round(sum(vals), 1)} |")
    data["totals_minutes"] = {r: {c: round(totals.get(r, {}).get(c, 0.0), 1) for c in CATEGORIES} for r in ROUTES}
    DATA.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
    text = DOC.read_text()
    head, rest = text.split(BEGIN)
    _, tail = rest.split(END)
    DOC.write_text(head + BEGIN + "\n" + "\n".join(rows) + "\n" + END + tail)


def main() -> int:
    if sys.argv[1] == "add":
        _, _, eid, route, cat, start, end, who, work, *note = sys.argv
        assert route in ROUTES and cat in CATEGORIES, (route, cat)
        data = json.loads(DATA.read_text())
        assert eid not in {e["id"] for e in data["entries"]}, eid
        e = {"id": eid, "route": route, "category": cat, "start": start, "end": end, "who": who, "work": work}
        if note:
            e["note"] = note[0]
        assert minutes(e) >= 0
        data["entries"].append(e)
        DATA.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
    elif sys.argv[1] == "correct":
        _, _, eid, start, end, reason = sys.argv
        data = json.loads(DATA.read_text())
        (e,) = [x for x in data["entries"] if x["id"] == eid]
        e.setdefault("corrected_from", []).append({"start": e["start"], "end": e["end"], "reason": reason})
        e["start"], e["end"] = start, end
        assert minutes(e) >= 0
        DATA.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
    render()
    return 0


if __name__ == "__main__":
    sys.exit(main())
