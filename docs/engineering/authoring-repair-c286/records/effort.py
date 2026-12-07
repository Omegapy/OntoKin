#!/usr/bin/env python3
"""Add an entry to C286's effort record, correct one, or render it (TASK-002, REQ-015).

    .venv/bin/python -I -B docs/engineering/authoring-repair-c286/records/effort.py add ID CATEGORY START END WHO "WORK" ["NOTE"]
    .venv/bin/python -I -B docs/engineering/authoring-repair-c286/records/effort.py correct ID START END "REASON"
    .venv/bin/python -I -B docs/engineering/authoring-repair-c286/records/effort.py render

Copied from C285's records/effort.py (listed in OPENING.md); only the categories differ, which are the ones
that EFFORT.md states. evidence/EFFORT.json is the canonical list; ``render`` rewrites the table and the totals between the
markers of EFFORT.md. START and END are UTC times (YYYY-MM-DDTHH:MM:SSZ). ``correct`` changes an entry's times and
keeps the earlier times with the reason in the entry's ``corrected_from`` list, which the table shows in the note.
"""
from __future__ import annotations

import json
import sys
from datetime import datetime
from pathlib import Path

SCOPE = Path(__file__).resolve().parents[1]
DATA = SCOPE / "evidence/EFFORT.json"
DOC = SCOPE / "EFFORT.md"
CATEGORIES = ("specification", "implementation", "programs", "run", "analysis", "review", "records-and-administration")
BEGIN, END = "<!-- effort-table:begin -->", "<!-- effort-table:end -->"


def minutes(e: dict) -> float:
    f = "%Y-%m-%dT%H:%M:%SZ"
    return round((datetime.strptime(e["end"], f) - datetime.strptime(e["start"], f)).total_seconds() / 60, 1)


def render() -> None:
    data = json.loads(DATA.read_text())
    rows = ["| ID | Category | Start (UTC) | End (UTC) | Minutes | Who | Work | Note |",
            "| --- | --- | --- | --- | ---: | --- | --- | --- |"]
    totals = {c: 0.0 for c in CATEGORIES}
    for e in data["entries"]:
        m = minutes(e)
        totals[e["category"]] += m
        note = e.get("note", "")
        for c in e.get("corrected_from", []):
            note += (" " if note else "") + f"Corrected from {c['start']} to {c['end']}: {c['reason']}"
        rows.append(f"| {e['id']} | {e['category']} | {e['start']} | {e['end']} | {m} | {e['who']} | {e['work']} | {note} |")
    rows += ["", "Totals in minutes, by category (computed from the entries):", "",
             "| " + " | ".join(CATEGORIES) + " | All |", "|" + " ---: |" * (len(CATEGORIES) + 1),
             "| " + " | ".join(str(round(totals[c], 1)) for c in CATEGORIES) + f" | {round(sum(totals.values()), 1)} |"]
    data["totals_minutes"] = {c: round(totals[c], 1) for c in CATEGORIES}
    DATA.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
    text = DOC.read_text()
    head, rest = text.split(BEGIN)
    _, tail = rest.split(END)
    DOC.write_text(head + BEGIN + "\n" + "\n".join(rows) + "\n" + END + tail)


def main() -> int:
    if sys.argv[1] == "add":
        _, _, eid, cat, start, end, who, work, *note = sys.argv
        assert cat in CATEGORIES, cat
        data = json.loads(DATA.read_text())
        assert eid not in {e["id"] for e in data["entries"]}, eid
        e = {"id": eid, "category": cat, "start": start, "end": end, "who": who, "work": work}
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
