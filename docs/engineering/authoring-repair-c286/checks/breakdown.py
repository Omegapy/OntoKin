#!/usr/bin/env python3
"""C286's cost breakdown for ontokin.author/0.3 (TASK-016; REQ-012): C285's breakdown with the kinds of 0.3's tools.

    .venv/bin/python -I -B docs/engineering/authoring-repair-c286/checks/breakdown.py --ledger LEDGER --attempts DIR \
        [--use after] --output OUT.json
    .venv/bin/python -I -B docs/engineering/authoring-repair-c286/checks/breakdown.py --dirs DIR [DIR ...] --output OUT.json

A copy of C285's ``checks/breakdown.py`` (which keeps its bytes). Its differences, all named here: the kind of action
of 0.3's two new tools, ``design`` and ``components`` (inspection), declared in BREAKDOWN-KINDS.md before the first
attempt of a model; the record's schema; and the default use of ``--ledger``, ``after`` (the scope's ledger marks its
attempts ``development`` or ``after``). Every other kind, group, figure and rule is C285's, so that run on C285's
attempts it gives C285's figures.

With ``--ledger`` it reads the attempts that the ledger lists with the given use, each in ``DIR/<output>``; with
``--dirs`` it reads the attempt directories given. From each it reads ``stream.jsonl`` (the client's events),
``calls.json`` (the runner's list of tool calls) and ``ATTEMPT-RECORD.json``. It writes one row per attempt and the
sums and medians by route and by route and kind of task, and prints the totals by route. It prints no content of an
attempt: no statement, no argument and no result. It decides nothing and feeds no analysis.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import statistics
import sys

SCHEMA = "ontokin.c286.breakdown/1"
# The kind of action of every tool of both routes, from C284's PROTOCOL.md section 2 (DEC-011); 0.3's design and
# components are inspection (BREAKDOWN-KINDS.md).
KINDS = {
    "ontokin": {"card": "reference", "help": "reference", "state": "inspection", "discover": "inspection",
                "design": "inspection", "components": "inspection",
                "inspect": "inspection", "changes": "inspection", "reconcile": "inspection", "edit": "editing",
                "instantiate": "editing", "replace": "editing", "preview": "looking", "artifact": "artifacts",
                "cancel": "cancelling"},
    "blender": {"card": "reference", "help": "reference", "state": "inspection", "read": "inspection",
                "write": "editing", "edit": "editing", "build": "checking", "preview": "looking",
                "submit": "submission"},
}
# The two groups of LR's table: calls that read, and calls that change, check or submit the design.
READING = ("reference", "inspection", "looking", "artifacts")
CHANGING = ("editing", "checking", "submission", "cancelling")
INPUT_FIELDS = ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens")
SUMMED = ("model_requests", "tool_calls", "calls_that_read", "calls_that_change_or_submit", "refusals", "errors",
          "counted_tokens")
MEDIANS = ("context_first_request", "context_last_request", "model_requests", "tool_calls", "counted_tokens")


def requests_of(stream: Path) -> tuple[list[int], int]:
    """The context of each model request in order (its input fields as the client reports them), and the number of
    events whose input fields differ from the first event of the same request."""
    order, seen, inconsistent = [], {}, 0
    for line in stream.read_bytes().splitlines():
        try:
            event = json.loads(line)
        except ValueError:
            continue
        message = event.get("message") or {}
        usage = message.get("usage")
        if event.get("type") != "assistant" or not message.get("id") or not isinstance(usage, dict):
            continue
        context = sum(int(usage.get(k) or 0) for k in INPUT_FIELDS)
        if message["id"] in seen:
            inconsistent += seen[message["id"]] != context
            continue
        seen[message["id"]] = context
        order.append(context)
    return order, inconsistent


def classify(route: str, call: dict) -> tuple[str, str | None]:
    """The call's kind of action, and ``refusal``, ``error:<code>`` or None."""
    kind = KINDS[route].get(call["tool"], "other")
    text = call.get("result") or ""
    try:
        parsed = json.loads(text)
    except ValueError:
        parsed = None
    if route == "ontokin" and isinstance(parsed, dict) and parsed.get("outcome") == "refused":
        return kind, "refusal"                                   # OntoKin: a refused edit, which accepts nothing
    if call.get("is_error"):
        if route == "blender" and "C273-REFUSAL" in text:
            return kind, "refusal"                               # Blender/Python: the build refused the design
        code = None
        if isinstance(parsed, dict) and isinstance(parsed.get("error"), dict):
            code = parsed["error"].get("code")
        return kind, f"error:{code or 'unspecified'}"
    return kind, None


def row(directory: Path, name: str) -> dict:
    record = json.loads((directory / "ATTEMPT-RECORD.json").read_text(encoding="utf-8"))
    route = record["route"]
    contexts, inconsistent = requests_of(directory / "stream.jsonl")
    calls = json.loads((directory / "calls.json").read_text(encoding="utf-8")) if (directory / "calls.json").is_file() else []
    by_kind: dict = {}
    by_tool: dict = {}
    refusals, errors = 0, {}
    for call in calls:
        kind, mark = classify(route, call)
        by_kind[kind] = by_kind.get(kind, 0) + 1
        by_tool[call["tool"]] = by_tool.get(call["tool"], 0) + 1
        if mark == "refusal":
            refusals += 1
        elif mark:
            errors[mark[6:]] = errors.get(mark[6:], 0) + 1
    return {"attempt": name, "task": record["task"], "route": route, "task_kind": record["kind"], "end": record["end"],
            "model_requests": len(contexts),
            "context_first_request": contexts[0] if contexts else None,
            "context_last_request": contexts[-1] if contexts else None,
            "tool_calls": len(calls),
            "calls_that_read": sum(n for k, n in by_kind.items() if k in READING),
            "calls_that_change_or_submit": sum(n for k, n in by_kind.items() if k in CHANGING),
            "calls_of_another_kind": sum(n for k, n in by_kind.items() if k not in READING + CHANGING),
            "calls_by_kind": dict(sorted(by_kind.items())), "calls_by_tool": dict(sorted(by_tool.items())),
            "refusals": refusals, "errors": sum(errors.values()), "errors_by_code": dict(sorted(errors.items())),
            "counted_tokens": record["usage"].get("counted_tokens"), "usage_source": record["usage"].get("source"),
            "events_with_differing_input_fields": inconsistent}


def summary(rows: list[dict]) -> dict:
    out = {"attempts": len(rows)}
    for k in SUMMED:
        out[f"sum_{k}"] = sum(r[k] or 0 for r in rows)
    for k in MEDIANS:
        values = [r[k] for r in rows if r[k] is not None]
        out[f"median_{k}"] = statistics.median(values) if values else None
    kinds: dict = {}
    for r in rows:
        for k, n in r["calls_by_kind"].items():
            kinds[k] = kinds.get(k, 0) + n
    out["calls_by_kind"] = dict(sorted(kinds.items()))
    codes: dict = {}
    for r in rows:
        for k, n in r["errors_by_code"].items():
            codes[k] = codes.get(k, 0) + n
    out["errors_by_code"] = dict(sorted(codes.items()))
    return out


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--ledger", type=Path)
    source.add_argument("--dirs", type=Path, nargs="+")
    parser.add_argument("--attempts", type=Path)
    parser.add_argument("--use", default="after")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args(argv)
    if args.ledger:
        if not args.attempts:
            parser.error("--ledger needs --attempts")
        ledger = json.loads(args.ledger.read_text(encoding="utf-8"))
        targets = [(args.attempts / e["output"], e["id"]) for e in ledger["attempts"] if e["use"] == args.use]
    else:
        targets = [(d, d.name) for d in args.dirs]
    rows = [row(d, name) for d, name in targets]
    routes = sorted({r["route"] for r in rows})
    result = {"schema": SCHEMA, "specification": "BREAKDOWN-SPEC.md",
              "note": "Descriptive. It decides no outcome, enters no judgement of the frozen rule and feeds no analysis.",
              "rows": rows,
              "by_route": {route: summary([r for r in rows if r["route"] == route]) for route in routes},
              "by_route_and_task_kind": {f"{route}/{kind}": summary([r for r in rows if r["route"] == route
                                                                     and r["task_kind"] == kind])
                                         for route in routes for kind in sorted({r["task_kind"] for r in rows})
                                         if any(r["route"] == route and r["task_kind"] == kind for r in rows)}}
    args.output.write_text(json.dumps(result, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({route: {k: v for k, v in s.items() if k not in ("calls_by_kind", "errors_by_code")}
                      for route, s in result["by_route"].items()}, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
