#!/usr/bin/env python3
"""C286 TASK-018: the record of the development round and its further attempts (REQ-012; DEC-012), with the two
further attempts of TASK-021 after the repairs of D12.

    .venv/bin/python -B docs/engineering/authoring-repair-c286/checks/development_record.py \
        --ledger ../OntoKin-local/c286/run/LEDGER.json --attempts ../OntoKin-local/c286/attempts \
        --breakdown ../OntoKin-local/c286/checks/breakdown-development-N.json \
        --record docs/engineering/authoring-repair-c286/evidence/DEVELOPMENT.json

For every development attempt that the ledger lists, it gives the end, the frozen scorer's success (as the ledger
completed it from the attempt's record), the model requests, the tool calls by tool, the refusals, the errors by
code and the counted tokens (from the scope's breakdown, run on the same attempts), what was read from the attempt
and the repair that was made or the reason for none (``READ`` below, written after reading the attempt's calls).
It checks that every attempt is a practice case, that its second copy agreed, and it records the SHA-256 of each
attempt's raw files (``calls.json``, ``stream.jsonl``, ``ATTEMPT-RECORD.json``), which lie outside every checkout.
Every figure is a development figure: it enters no exit figure (DEC-012). The medians by kind of task are given
beside the exit limits only to say where the round stood, not as a measurement of the candidate.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import statistics
import subprocess

HERE = Path(__file__).resolve().parent
SCOPE = HERE.parent
ROOT = SCOPE.parents[2]
MANIFEST = ROOT / "docs/engineering/route-comparison-c284/MANIFEST.json"
RAW = ("calls.json", "stream.jsonl", "ATTEMPT-RECORD.json")
D11 = "specification D11 (commit 05f87b80), code 5f1cc404"
AMENDED = "the amendment of D11 (specification a115132e), code 7ecd03ab"
D12 = "specification D12 (commit e0a8da8d), code de223570"
READ = {  # attempt: (what was read from it, the repair or the reason for none)
    "D01": ("card, design, components, help parametric, help construction, then one instantiate of the top and four "
            "legs; accepted at once. Two help reads before the change.",
            "None: the construction came in one change, and its figure stood below the limit of its kind."),
    "D02": ("card, design, one edit; accepted.", "None: three calls."),
    "D03": ("card, design, one edit of the driving value; accepted.", "None: three calls."),
    "D04": ("card, design, components, then three replace requests: refused invalid_arguments (name equal to part), "
            "refused not_instantiable ('offset' in set), accepted. Two requests spent on rules that the card did not "
            "state and that the first refusal named one at a time.",
            f"D11.1 (the purpose of replace states its rules) and D11.2 (one refusal names every problem); {D11}. "
            f"The run again is D11, then D13 after {AMENDED}."),
    "D05": ("card, design, the statement's preferred value refused (invalid_candidate), which the recovery case "
            "intends, then its fallback value; accepted.",
            "None: the one refusal is the case's own."),
    "D06": ("card, design, components, help parametric, help construction, one instantiate of four parts; accepted.",
            "None: as D01."),
    "D07": ("card, design, one edit; accepted.", "None: three calls."),
    "D08": ("card, design, one edit; accepted.", "None: three calls."),
    "D09": ("card, design, components, help replace, replace with detail: true (accepted; its next step: 'Call preview "
            "to look at the result, or inspect a changed part.'), inspect with fields ['bindings'] answered "
            "service_error with the service's message, which names no group, then inspect with fields ['values'] "
            "(12,681 bytes) to read the new part's values.",
            f"D11.1, D11.3 (inspect names the field groups and points to design) and D11.4 (the detailed next step "
            f"points to changed_parts and design); {D11}. The run again is D12, then D14 after {AMENDED}, which "
            f"withdrew the pointer to design from D11.4 and added the new part's bindings (D11.5)."),
    "D10": ("card, design, the preferred value refused (invalid_candidate), as the case intends, then its "
            "fallback value; accepted.", "None: as D05."),
    "D11": ("WB-P4 again after D11.1 to D11.4: card, design, components, one replace with detail: true, accepted "
            "at once (no refusal; the two requests of D04 are gone). Its next step pointed to changed_parts and to "
            "design for every part's bindings; the model then read inspect with fields ['parameters'] (2,253 "
            "bytes) for the new part's values.",
            f"D11.5 (the replacement gives the new part's bindings in design's form) and D11.4 amended (no pointer "
            f"to design); {AMENDED}."),
    "D12": ("LP-P4 again after D11.1 to D11.4: card, design, components, one replace with detail: true, accepted "
            "at once. inspect with fields ['bindings'] was refused invalid_arguments naming the groups (D11.3 seen "
            "to work), then inspect with fields ['source'], then design, which the next step had pointed to: three "
            "reads after the change to verify the new part's values.",
            f"As D11: D11.5 and D11.4 amended; {AMENDED}."),
    "D13": ("WB-P4 after the amendment: card, design, components, help replace, one replace with detail: true, "
            "accepted at once with replacement.bindings; no read after the change.",
            "None: the last repair of the round; the case's figure stood below the limit of its kind."),
    "D14": ("LP-P4 after the amendment: card, design, components, help replace, one replace with detail: true, "
            "accepted at once with replacement.bindings; no read after the change.",
            "None: as D13."),
    "D15": ("WB-P1 again after D12, which the first after-measurement's construction attempts called for (TASK-021): "
            "card, design and components in the first request, then one instantiate of the top and four legs, "
            "accepted at once with each added part's bindings; no help read and no read after the change. Three "
            "model requests where D01 made five.",
            f"None: {D12} is the repair; this attempt checks it on a practice case before the new candidate is "
            "fixed."),
    "D16": ("LP-P1 again after D12: card, design with detail: true and components in the first request, then one "
            "instantiate of four parts with detail: true, accepted at once; its next step named the added parts' "
            "bindings (D12.4); no help read and no read after the change. Three model requests where D06 made five.",
            "None: as D15."),
}


def sha(path: Path) -> str | None:
    return hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else None


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--ledger", type=Path, required=True)
    parser.add_argument("--attempts", type=Path, required=True)
    parser.add_argument("--breakdown", type=Path, required=True)
    parser.add_argument("--record", type=Path)
    args = parser.parse_args(argv)
    ledger = json.loads(args.ledger.read_text(encoding="utf-8"))
    rows = {r["attempt"]: r for r in json.loads(args.breakdown.read_text(encoding="utf-8"))["rows"]}
    practice = {t["id"] for t in json.loads(MANIFEST.read_text(encoding="utf-8"))["tasks"] if t["set"] == "practice"}
    before = json.loads((SCOPE / "evidence/BEFORE.json").read_text(encoding="utf-8"))
    limits = {k["kind"]: k["limit_expected"] for k in before["exit_limits"]["kinds"]}
    attempts, problems = [], []
    for entry in [a for a in ledger["attempts"] if a["use"] == "development"]:
        row = rows.get(entry["id"])
        if row is None:
            problems.append(f"{entry['id']}: no row of the breakdown")
            continue
        if entry["task"] not in practice:
            problems.append(f"{entry['id']}: {entry['task']} is not a practice case")
        if entry.get("second_copy_agrees") is not True:
            problems.append(f"{entry['id']}: the second copy does not agree")
        read, repair = READ.get(entry["id"], (None, None))
        if read is None:
            problems.append(f"{entry['id']}: nothing recorded as read")
        directory = args.attempts / entry["output"]
        own = json.loads((directory / "ATTEMPT-RECORD.json").read_text(encoding="utf-8"))
        if own.get("tracked_changes") is not False:
            problems.append(f"{entry['id']}: the checkout had tracked changes or did not say")
        attempts.append({
            "id": entry["id"], "task": entry["task"], "kind": entry["kind"], "end": entry["end"],
            "repository_revision": own.get("repository_revision"), "tracked_changes": own.get("tracked_changes"),
            "successful_by_the_frozen_scorer": entry["successful"], "seconds": entry["seconds"],
            "model_requests": row["model_requests"], "context_first_request": row["context_first_request"],
            "context_last_request": row["context_last_request"], "tool_calls": row["tool_calls"],
            "calls_by_tool": row["calls_by_tool"], "calls_that_read": row["calls_that_read"],
            "calls_that_change_or_submit": row["calls_that_change_or_submit"], "refusals": row["refusals"],
            "errors_by_code": row["errors_by_code"], "counted_tokens": row["counted_tokens"],
            "counted_tokens_in_the_ledger": entry["counted_tokens"], "read": read, "repair": repair,
            "raw_sha256": {name: sha(directory / name) for name in RAW}})
        if row["counted_tokens"] != entry["counted_tokens"]:
            problems.append(f"{entry['id']}: the breakdown's counted tokens differ from the ledger's")
    by_kind = {}
    for a in attempts:
        by_kind.setdefault(a["kind"], []).append(a)
    last = {}
    for a in attempts:  # the last run of each practice case, on the code that the round ended with
        last[a["task"]] = a
    last_by_kind = {}
    for a in last.values():
        last_by_kind.setdefault(a["kind"], []).append(a)

    def medians_of(groups):
        return {kind: {"attempts": [a["id"] for a in group],
                       "counted_tokens_median": statistics.median(a["counted_tokens"] for a in group),
                       "model_requests_median": statistics.median(a["model_requests"] for a in group),
                       "exit_limit_for_reference": limits.get(kind)}
                for kind, group in groups.items()}
    medians = medians_of(by_kind)
    medians_last = medians_of(last_by_kind)
    record = {
        "record": ("C286 TASK-018: the development round on the practice cases through ontokin.author/0.3, with "
                   "the two further attempts of TASK-021 after D12"),
        "note": ("Development figures (DEC-012): the practice cases are development fixtures, the attempts tuned the "
                 "interface, and no figure here enters an exit figure. The exit limits stand beside the medians only "
                 "for reference."),
        "code_revision": subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True,
                                        text=True).stdout.strip(),
        "ledger": "../OntoKin-local/c286/run/LEDGER.json (outside every checkout)",
        "ledger_counts": ledger.get("counts"), "stops": ledger.get("stops"),
        "breakdown": f"../OntoKin-local/c286/checks/{args.breakdown.name}",
        "attempts": attempts, "by_kind": medians,
        "by_kind_last_run_of_each_case": medians_last,
        "by_kind_note": ("by_kind takes every attempt of the round, on every revision of the code that it ran; "
                         "by_kind_last_run_of_each_case takes each practice case's last attempt only."),
        "problems": problems,
        "every_attempt_a_practice_case": all(a["task"] in practice for a in attempts),
        "attempts_successful": sum(a["successful_by_the_frozen_scorer"] is True for a in attempts),
        "counted_tokens_sum": sum(a["counted_tokens"] for a in attempts)}
    text = json.dumps(record, indent=1, ensure_ascii=False) + "\n"
    for marker in ("/Users/", "/Volumes/", "/private/"):
        if marker in text:
            raise SystemExit(f"a machine path ({marker}) would be recorded")
    if args.record:
        args.record.write_text(text, encoding="utf-8")
    print(json.dumps({k: record[k] for k in ("attempts_successful", "counted_tokens_sum", "by_kind_last_run_of_each_case", "problems")},
                     indent=1))
    return 0 if not problems else 1


if __name__ == "__main__":
    raise SystemExit(main())
