#!/usr/bin/env python3
"""C286's requirements map check (TASK-002, REQ-015): every acceptance line of the requirements document has a plan
task and a planned record.

    .venv/bin/python -B docs/engineering/authoring-repair-c286/records/requirements_map.py check \
        [--trd TRD.md] [--plan plan.json] [--map REQUIREMENTS-MAP.json]

It parses the lines that start with ``- Acceptance: `` under each ``### REQ-NNN`` heading of the requirements document,
numbers them REQ-NNN.1, REQ-NNN.2 and so on, and loads the map and the plan. It fails (exit 1, listing every problem)
on a line that is missing from the map, a map entry whose text differs from the document's line, an entry that is not
a line of the document, a line without a task or without a record, a task that is not in the plan, a task whose
``requirement_ids`` do not include the line's requirement, a record that is neither a target artifact of a plan task
nor under the scope's records directory, and an entry without a status. Otherwise it prints a summary and exits 0.
Standard library only. It changes no file.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[4]
TRD = "TRDs/trd_authoring-interface-repair-ontokin-author-0-3_2026-12-06.md"
PLAN = "Implementation_Plans/Plan_authoring-interface-repair-ontokin-author-0-3_2026-12-07_F8DC3C7B/plan.json"
MAP = "docs/engineering/authoring-repair-c286/REQUIREMENTS-MAP.json"
SCOPE_RECORDS = "docs/engineering/authoring-repair-c286/"
PREFIX = "- Acceptance: "
HEADING = re.compile(r"^### (REQ-\d{3})\b")
FIELDS = ("id", "requirement", "line", "text", "tasks", "records", "status")


def acceptance_lines(text: str) -> tuple[list[dict], list[str]]:
    """The document's acceptance lines in order, and the problems of its structure (a line outside a requirement)."""
    lines, problems, requirement, number = [], [], None, 0
    for at, line in enumerate(text.splitlines(), 1):
        heading = HEADING.match(line)
        if heading:
            requirement, number = heading.group(1), 0
            continue
        if line.startswith("## ") or (line.startswith("### ") and not heading):
            requirement = None
            continue
        if line.startswith(PREFIX):
            if requirement is None:
                problems.append(f"the document's line {at} is an acceptance line outside a requirement")
                continue
            number += 1
            lines.append({"id": f"{requirement}.{number}", "requirement": requirement, "line": number,
                          "text": line[len(PREFIX):]})
    return lines, problems


def planned_paths(plan: dict) -> set[str]:
    return {path for task in plan["tasks"] for path in task.get("target_artifacts", [])}


def problems_of(lines: list[dict], mapping: dict, plan: dict) -> list[str]:
    """Every problem of the map against the document's lines and the plan, in a stable order."""
    problems: list[str] = []
    tasks = {task["task_id"]: task for task in plan["tasks"]}
    planned = planned_paths(plan)
    entries = mapping.get("lines")
    if not isinstance(entries, list):
        return ["the map has no list 'lines'"]
    by_id: dict = {}
    for position, entry in enumerate(entries):
        ident = entry.get("id") if isinstance(entry, dict) else None
        if not isinstance(ident, str):
            problems.append(f"map entry {position} has no id")
            continue
        if ident in by_id:
            problems.append(f"{ident}: listed more than once in the map")
            continue
        by_id[ident] = entry
        missing = [f for f in FIELDS if f not in entry]
        if missing:
            problems.append(f"{ident}: the entry lacks {', '.join(missing)}")
    known = {line["id"] for line in lines}
    for ident in by_id:
        if ident not in known:
            problems.append(f"{ident}: in the map but not an acceptance line of the document")
    for line in lines:
        ident = line["id"]
        entry = by_id.get(ident)
        if entry is None:
            problems.append(f"{ident}: missing from the map")
            continue
        if entry.get("text") != line["text"]:
            problems.append(f"{ident}: the map's text differs from the document's line")
        if entry.get("requirement") != line["requirement"] or entry.get("line") != line["line"]:
            problems.append(f"{ident}: requirement or line number does not match the id")
        listed = entry.get("tasks") or []
        if not isinstance(listed, list) or not listed:
            problems.append(f"{ident}: no task")
            listed = []
        for task_id in listed:
            task = tasks.get(task_id)
            if task is None:
                problems.append(f"{ident}: task {task_id} is not in the plan")
            elif line["requirement"] not in task.get("requirement_ids", []):
                problems.append(f"{ident}: task {task_id} does not list {line['requirement']}")
        records = entry.get("records") or []
        if not isinstance(records, list) or not records:
            problems.append(f"{ident}: no record")
            records = []
        for record in records:
            if not isinstance(record, str) or not record or record.startswith(("/", "~")) or ".." in record.split("/"):
                problems.append(f"{ident}: record {record!r} is not a repository path")
            elif record not in planned and not record.startswith(SCOPE_RECORDS):
                problems.append(f"{ident}: record {record} is neither a plan task's target artifact nor a scope record")
        status = entry.get("status")
        if not isinstance(status, str) or not status:
            problems.append(f"{ident}: no status")
    return problems


def summary(lines: list[dict], mapping: dict, root: Path) -> dict:
    by_requirement: dict = {}
    for line in lines:
        by_requirement[line["requirement"]] = by_requirement.get(line["requirement"], 0) + 1
    entries = [e for e in mapping["lines"] if isinstance(e, dict)]
    records = sorted({r for e in entries for r in e.get("records", [])})
    statuses: dict = {}
    for e in entries:
        statuses[e.get("status")] = statuses.get(e.get("status"), 0) + 1
    return {"acceptance_lines": len(lines), "by_requirement": by_requirement,
            "tasks_named": sorted({t for e in entries for t in e.get("tasks", [])}),
            "records_named": len(records), "records_present_now": sum((root / r).exists() for r in records),
            "status": statuses, "problems": []}


def check(trd: Path, plan: Path, map_path: Path, root: Path = ROOT) -> tuple[int, dict]:
    lines, problems = acceptance_lines(trd.read_text(encoding="utf-8"))
    mapping = json.loads(map_path.read_text(encoding="utf-8"))
    plan_doc = json.loads(plan.read_text(encoding="utf-8"))
    problems += problems_of(lines, mapping, plan_doc)
    if not lines:
        problems.append("the document has no acceptance line")
    if problems:
        return 1, {"problems": problems}
    return 0, summary(lines, mapping, root)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    commands = parser.add_subparsers(dest="command", required=True)
    run = commands.add_parser("check", help="check the map against the requirements document and the plan")
    run.add_argument("--trd", type=Path, default=ROOT / TRD)
    run.add_argument("--plan", type=Path, default=ROOT / PLAN)
    run.add_argument("--map", type=Path, default=ROOT / MAP)
    args = parser.parse_args(argv)
    code, result = check(args.trd, args.plan, args.map)
    print(json.dumps(result, indent=1, ensure_ascii=False))
    return code


if __name__ == "__main__":
    sys.exit(main())
