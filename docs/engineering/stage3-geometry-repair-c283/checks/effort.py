"""The scope's effort record (C283, TASK-006; REQ-028, DEC-019).

    .venv/bin/python -I -B docs/engineering/stage3-geometry-repair-c283/checks/effort.py add \
        --work TEXT --category CATEGORY --start UTC --end UTC --actor TEXT [--task TASK-NNN]
    .venv/bin/python -I -B docs/engineering/stage3-geometry-repair-c283/checks/effort.py render

``evidence/EFFORT.json`` is the record; ``EFFORT.md`` is rendered from it, with the totals per category. An entry is
added when its work ends, with its start and end as observed then (UTC), never derived later from commit times.
"""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
RECORD = HERE / "evidence/EFFORT.json"
PAGE = HERE / "EFFORT.md"
CATEGORIES = {
    "capability": "Work that creates a reusable capability (product, checks or tools that serve any object)",
    "preparation": "Work that only prepares one object (a prepared project, its generator or its declarations)",
    "dimension-corrections": "Corrections required when that object's dimensions change",
    "model": "The model's execution and recovery (judged sessions, their launch and their recovery)",
    "validation": "Validation and review (checks, readiness, reviews, records and the scope's administration)",
}


def parse(value: str) -> datetime:
    return datetime.strptime(value, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)


def load() -> dict:
    if RECORD.exists():
        return json.loads(RECORD.read_text(encoding="utf-8"))
    return {"schema": "ontokin.c283.effort/1", "task": "C283", "requirement": "REQ-028", "categories": CATEGORIES,
            "rule": "An entry is written when its work ends, with its start, its end (UTC, as observed then) and who did it. "
                    "A parallel worker or a reviewer enters its own work in its report, and the Director copies the entry.",
            "entries": []}


def render(record: dict) -> None:
    totals = {k: 0.0 for k in CATEGORIES}
    for e in record["entries"]:
        totals[e["category"]] += e["minutes"]
    lines = ["# C283 effort record", "",
             "The scope's effort by REQ-028's five categories (DEC-019). The record is",
             "[evidence/EFFORT.json](evidence/EFFORT.json); this page is rendered from it by `checks/effort.py render`.", "",
             "Rule: " + record["rule"], "", "## Categories", "", "| Category | Meaning | Minutes |", "| --- | --- | ---: |"]
    lines += [f"| `{k}` | {v} | {totals[k]:.0f} |" for k, v in CATEGORIES.items()]
    lines += ["", f"Total: {sum(totals.values()):.0f} minutes.", "", "## Entries", "",
              "| # | Work | Task | Category | Start (UTC) | End (UTC) | Minutes | Actor |",
              "| ---: | --- | --- | --- | --- | --- | ---: | --- |"]
    lines += [f"| {i} | {e['work']} | {e.get('task') or '—'} | `{e['category']}` | {e['start']} | {e['end']} | {e['minutes']:.0f} | {e['actor']} |"
              for i, e in enumerate(record["entries"], 1)]
    PAGE.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = parser.add_subparsers(dest="command", required=True)
    add = sub.add_parser("add")
    add.add_argument("--work", required=True)
    add.add_argument("--category", required=True, choices=sorted(CATEGORIES))
    add.add_argument("--start", required=True)
    add.add_argument("--end", required=True)
    add.add_argument("--actor", required=True)
    add.add_argument("--task")
    sub.add_parser("render")
    args = parser.parse_args(argv)
    record = load()
    if args.command == "add":
        start, end = parse(args.start), parse(args.end)
        if end < start:
            raise SystemExit("the end precedes the start")
        record["entries"].append({"work": args.work, "task": args.task, "category": args.category,
                                  "start": args.start, "end": args.end,
                                  "minutes": round((end - start).total_seconds() / 60, 1), "actor": args.actor,
                                  "written_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")})
        RECORD.write_text(json.dumps(record, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    render(record)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
