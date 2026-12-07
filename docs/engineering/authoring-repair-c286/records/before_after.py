#!/usr/bin/env python3
"""C286 TASK-021: the before-and-after record and the exit measure (REQ-012, REQ-013, REQ-009, REQ-010).

    .venv/bin/python -B docs/engineering/authoring-repair-c286/records/before_after.py \
        --ledger ../OntoKin-local/c286/run/LEDGER.json --attempts ../OntoKin-local/c286/attempts \
        --breakdown ../OntoKin-local/c286/checks/breakdown-after.json \
        --after docs/engineering/authoring-repair-c286/evidence/AFTER.json \
        --exit docs/engineering/authoring-repair-c286/evidence/EXIT-MEASURE.json \
        [--use after|second] [--candidate docs/engineering/authoring-repair-c286/evidence/CANDIDATE.json] \
        [--measurement "the text that names the measurement"]

The after side: every attempt of the after-measurement that the ledger lists (use ``after``), with its figures from the
scope's breakdown (run on the same attempts, ``--use after``), its success by the frozen scorer (the ledger's, checked
against the attempt's ``VERDICTS.json``), its identities checked against ``evidence/CANDIDATE.json`` and the
authorization, and, read from its ``calls.json`` by the rule of BEFORE.json's ``c285_ontokin_calls``, its refusals and
errors for the spelling of a literal (result text containing ``found 'mm'``) and its preview calls. A count that the
client did not report (no result event) is marked as a lower bound. The before side is BEFORE.json: C285's 30 OntoKin
measured attempts on the same ten spent variants through ``ontokin.author/0.2``. The tool definitions of 0.3's default
listing are computed in the checkout, whose interface must have the candidate's code identity.

The exit measure (the plan's DEC-013, fixed in advance): for each of the five kinds, the OntoKin median of counted
tokens over the started attempts of that kind in the after-measurement, against twice the Blender/Python median of
C285 (BEFORE.json ``exit_limits``); met when the ratio is at most 2 for every kind. No kind and no attempt is left out,
and an unsuccessful attempt stays in its median. Every figure is an engineering measurement on development cases that
the interface was tuned on; it states no advantage of either route and no outcome of C284's frozen rule.

``--use`` selects the measurement (``after``: A01 to A30; ``second``: B01 to B30), ``--candidate`` the record of the
candidate it ran on (the first round's is kept as ``evidence/CANDIDATE-FIRST.json``), and ``--measurement`` the text
that both records carry to say what the measurement is: under DEC-013 a measurement after which ontokin/authoring
changed is a development measurement, and the exit measure is applied to the round on the new candidate.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import statistics
import subprocess
import sys

HERE = Path(__file__).resolve().parent
SCOPE = HERE.parent
ROOT = SCOPE.parents[2]
KINDS = ("construction", "local-edit", "dependent-change", "replacement", "recovery")
FACTOR = 2
LITERAL = "found 'mm'"
NOTE = ("Engineering measurement on development cases that the interface was tuned on (C284's spent variants, run "
        "before by C285). It states no advantage of either route and no outcome of C284's frozen rule.")


def sha(path: Path) -> str | None:
    return ("sha256:" + hashlib.sha256(path.read_bytes()).hexdigest()) if path.is_file() else None


def median(values):
    values = list(values)
    return statistics.median(values) if values else None


def call_counts(calls_path: Path) -> dict:
    calls = json.loads(calls_path.read_text(encoding="utf-8"))
    literal, previews = [], 0
    for call in calls:
        text = call["result"] if isinstance(call["result"], str) else json.dumps(call["result"], ensure_ascii=False)
        if call["tool"] == "preview":
            previews += 1
        refused = '"outcome": "refused"' in text or '"outcome":"refused"' in text
        if (refused or call.get("is_error")) and LITERAL in text:
            literal.append({"index": call["index"], "tool": call["tool"], "mark": "refusal" if refused else "error"})
    return {"literal_spelling": literal, "previews": previews}


def tool_definitions(expected_identity: str) -> dict:
    code = ("import json; from ontokin.authoring import interface_code_sha256, registry; "
            "d = registry.tool_definitions('model'); "
            "print(json.dumps({'identity': interface_code_sha256(), 'tools': len(d), 'names': [t['name'] for t in d], "
            "'compact_json_characters': len(json.dumps(d, ensure_ascii=False, separators=(',', ':')))}))")
    out = json.loads(subprocess.run([sys.executable, "-B", "-c", code], cwd=ROOT, capture_output=True, text=True,
                                    check=True).stdout)
    out["equals_the_candidate"] = out.pop("identity") == expected_identity
    return out


def summary(rows: list[dict]) -> dict:
    return {
        "attempts": len(rows),
        "successful": sum(r["successful"] is True for r in rows),
        "success_count": f"{sum(r['successful'] is True for r in rows)}/{len(rows)}",
        "unsuccessful_attempts": [{"attempt": r["id"], "end": r["end"]} for r in rows if r["successful"] is not True],
        "requests_median": median(r["model_requests"] for r in rows),
        "requests_sum": sum(r["model_requests"] for r in rows),
        "context_first_request_median": median(r["context_first_request"] for r in rows),
        "context_last_request_median": median(r["context_last_request"] for r in rows),
        "tool_calls_median": median(r["tool_calls"] for r in rows),
        "calls_that_read_sum": sum(r["calls_that_read"] for r in rows),
        "calls_that_change_or_submit_sum": sum(r["calls_that_change_or_submit"] for r in rows),
        "refusals_sum": sum(r["refusals"] for r in rows),
        "errors_by_code": {code: sum(r["errors_by_code"].get(code, 0) for r in rows)
                           for code in sorted({c for r in rows for c in r["errors_by_code"]})},
        "counted_tokens_median": median(r["counted_tokens"] for r in rows),
        "counted_tokens_sum": sum(r["counted_tokens"] for r in rows),
        "counted_tokens_lower_bound_attempts": [r["id"] for r in rows if r["counted_tokens_is_lower_bound"]],
        "literal_spelling_refusals_and_errors": sum(len(r["literal_spelling"]) for r in rows),
        "attempts_with_literal_spelling": sum(bool(r["literal_spelling"]) for r in rows),
        "previews": sum(r["previews"] for r in rows),
    }


def before_side(before: dict) -> dict:
    out = {}
    for kind in KINDS:
        k = before["measured_c285"]["by_route_and_task_kind"][f"ontokin/{kind}"]
        out[kind] = {f: k.get(f) for f in (
            "attempts", "success_count", "unsuccessful_attempts", "requests_median", "requests_sum",
            "context_first_request_median", "context_last_request_median", "tool_calls_median", "calls_that_read_sum",
            "calls_that_change_or_submit_sum", "refusals_sum", "errors_by_code", "counted_tokens_median",
            "counted_tokens_sum", "counted_tokens_lower_bound_attempts")}
    return out


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--ledger", type=Path, required=True)
    parser.add_argument("--attempts", type=Path, required=True)
    parser.add_argument("--breakdown", type=Path, required=True)
    parser.add_argument("--use", default="after", choices=("after", "second"))
    parser.add_argument("--after", type=Path)
    parser.add_argument("--exit", type=Path)
    parser.add_argument("--candidate", type=Path, default=SCOPE / "evidence/CANDIDATE.json")
    parser.add_argument("--measurement", default=None)
    args = parser.parse_args(argv)
    ledger = json.loads(args.ledger.read_text(encoding="utf-8"))
    breakdown = json.loads(args.breakdown.read_text(encoding="utf-8"))
    rows_by_id = {r["attempt"]: r for r in breakdown["rows"]}
    before = json.loads((SCOPE / "evidence/BEFORE.json").read_text(encoding="utf-8"))
    candidate = json.loads(args.candidate.read_text(encoding="utf-8"))
    authorized = json.loads((SCOPE / "evidence/AUTHORIZATION.json").read_text(encoding="utf-8"))
    problems, rows = [], []
    preflights = [p for p in ledger.get("preflights", [])
                  if p.get("candidate") and str(p.get("label", "")).startswith(args.use + "-")]
    for p in preflights:
        if p.get("client_sha256") != authorized.get("client_sha256") or p.get("tracked_changes") is not False:
            problems.append(f"preflight {p.get('label')}: the client or the checkout is not as authorized")
    if not preflights:
        problems.append("no preflight of the after-measurement names the candidate")
    for entry in [a for a in ledger["attempts"] if a["use"] == args.use]:
        row = rows_by_id.get(entry["id"])
        directory = args.attempts / entry["output"]
        if row is None:
            problems.append(f"{entry['id']}: no row of the breakdown")
            continue
        record = json.loads((directory / "ATTEMPT-RECORD.json").read_text(encoding="utf-8"))
        verdicts = json.loads((directory / "VERDICTS.json").read_text(encoding="utf-8"))
        ids = record.get("identities", {})
        checks = {
            "interface_code_sha256": ids.get("interface_code_sha256") == candidate["interface_code_sha256"],
            "interface": ids.get("interface") == candidate["interface"],
            "model": record.get("model") == authorized.get("model"),
            "effort": record.get("effort") == authorized.get("effort"),
            "client_version": (record.get("client_version") or "").split(" ")[0] == authorized.get("client_version"),
            "tracked_changes": record.get("tracked_changes") is False,
            "verdicts_agree_with_the_ledger": verdicts.get("successful") == entry["successful"],
            "breakdown_agrees_with_the_ledger": row["counted_tokens"] == entry["counted_tokens"],
            "second_copy_agrees": entry.get("second_copy_agrees") is True,
        }
        for name, ok in checks.items():
            if not ok:
                problems.append(f"{entry['id']}: {name}")
        counts = call_counts(directory / "calls.json")
        rows.append({
            "id": entry["id"], "task": entry["task"], "kind": entry["kind"], "repetition": entry.get("repetition"),
            "end": entry["end"], "successful": entry["successful"], "seconds": entry.get("seconds"),
            "model_requests": row["model_requests"], "context_first_request": row["context_first_request"],
            "context_last_request": row["context_last_request"], "tool_calls": row["tool_calls"],
            "calls_that_read": row["calls_that_read"], "calls_that_change_or_submit": row["calls_that_change_or_submit"],
            "calls_by_tool": row["calls_by_tool"], "refusals": row["refusals"], "errors_by_code": row["errors_by_code"],
            "counted_tokens": row["counted_tokens"], "usage_source": row.get("usage_source"),
            "counted_tokens_is_lower_bound": row.get("usage_source") != "result",
            **counts, "checks": checks,
            "raw_sha256": {n: sha(directory / n) for n in ("calls.json", "stream.jsonl", "ATTEMPT-RECORD.json")}})
    by_kind = {kind: summary([r for r in rows if r["kind"] == kind]) for kind in KINDS}
    for kind, s in by_kind.items():
        if s["attempts"] != 6:
            problems.append(f"{kind}: {s['attempts']} started attempts, not 6")
    limits = {k["kind"]: k for k in before["exit_limits"]["kinds"]}
    exit_kinds = []
    for kind in KINDS:
        s, lim = by_kind[kind], limits[kind]
        bp = lim["blender_python_median_expected"]
        om = s["counted_tokens_median"]
        ratio = round(om / bp, 4) if om is not None else None
        exit_kinds.append({
            "kind": kind, "ontokin_after_median_counted_tokens": om, "attempts": s["attempts"],
            "blender_python_c285_median_counted_tokens": bp, "ratio": ratio,
            "ratio_at_most_2": ratio is not None and ratio <= FACTOR, "limit": lim["limit_expected"],
            "median_at_most_the_limit": om is not None and om <= lim["limit_expected"],
            "success_count": s["success_count"], "unsuccessful_attempts": s["unsuccessful_attempts"],
            "median_may_be_a_lower_bound": bool(s["counted_tokens_lower_bound_attempts"]),
            "lower_bound_attempts": s["counted_tokens_lower_bound_attempts"]})
    met = all(k["ratio_at_most_2"] for k in exit_kinds) and len(exit_kinds) == 5
    tools = tool_definitions(candidate["interface_code_sha256"])
    if not tools["equals_the_candidate"]:
        problems.append("the checkout's interface is not the candidate's: its tool definitions are not counted")
    note_rule = ("DEC-013: met when the OntoKin median of counted tokens of every kind is at most twice the "
                 "Blender/Python median of C285; the factor is fixed, no kind and no attempt is left out, and an "
                 "unsuccessful attempt stays in its median.")
    after = {
        "record": f"C286 TASK-021: the after-measurement ({args.use}) through ontokin.author/0.3, beside the before side",
        "note": NOTE, "use": args.use, "measurement": args.measurement,
        "candidate_record": f"evidence/{args.candidate.name}",
        "candidate": {k: candidate[k] for k in ("candidate_revision", "authoring_tree", "interface",
                                                "interface_code_sha256")},
        "before_interface": before["interface_code_identity"],
        "ledger": "OntoKin-local/c286/run/LEDGER.json (beside the clone, outside every checkout)",
        "breakdown": f"OntoKin-local/c286/checks/{args.breakdown.name} (beside the clone)",
        "breakdown_sha256": sha(args.breakdown),
        "ledger_counts": ledger.get("counts"), "stops": ledger.get("stops"),
        "preflights_of_the_measurement": preflights,
        "launches_without_attempt": ledger.get("launches_without_attempt"),
        "attempts": rows,
        "after_by_kind": by_kind,
        "after_all": summary(rows),
        "before_by_kind": before_side(before),
        "before_all": {f: before["measured_c285"]["by_route"]["ontokin"].get(f) for f in (
            "attempts", "success_count", "requests_median", "requests_sum", "context_first_request_median",
            "context_last_request_median", "tool_calls_median", "tool_calls_sum", "calls_that_read_sum",
            "calls_that_change_or_submit_sum", "refusals_sum", "errors_sum", "errors_by_code",
            "counted_tokens_median", "counted_tokens_sum", "counted_tokens_lower_bound_attempts")},
        "literal_spelling": {
            "before": {k: before["c285_ontokin_calls"]["literal_spelling"][k] for k in
                       ("refusals_and_errors", "attempts", "attempt_count")},
            "after": {"refusals_and_errors": sum(len(r["literal_spelling"]) for r in rows),
                      "attempts": [r["id"] for r in rows if r["literal_spelling"]],
                      "attempt_count": sum(bool(r["literal_spelling"]) for r in rows)},
            "rule": "refusals and errors whose result text contains \"found 'mm'\", as BEFORE.json counted them"},
        "previews": {"before": {k: before["c285_ontokin_calls"]["preview"][k] for k in ("calls", "attempts")},
                     "after": {"calls": sum(r["previews"] for r in rows),
                               "attempts": [r["id"] for r in rows if r["previews"]]}},
        "tool_definitions": {"before": {"interface": "ontokin.author/0.2",
                                        "tools": before["tool_definitions_0_2"]["tools"],
                                        "compact_json_characters":
                                            before["tool_definitions_0_2"]["compact_json_characters_ensure_ascii_false"]},
                             "after": {"interface": candidate["interface"], "listing": "model (the default)", **tools}},
        "problems": problems,
    }
    exit_record = {
        "record": "C286 TASK-021: the exit measure (DEC-013), fixed in advance",
        "note": NOTE, "rule": note_rule, "factor": FACTOR,
        "candidate": after["candidate"], "candidate_record": after["candidate_record"], "use": args.use,
        "measurement": args.measurement,
        "kinds": exit_kinds,
        "met": met,
        "kinds_that_miss": [k["kind"] for k in exit_kinds if not k["ratio_at_most_2"]],
        "success_count": after["after_all"]["success_count"],
        "problems": problems,
    }
    for name, obj, path in (("after", after, args.after), ("exit", exit_record, args.exit)):
        text = json.dumps(obj, indent=1, ensure_ascii=False) + "\n"
        for marker in ("/Users/", "/Volumes/", "/private/"):
            if marker in text:
                raise SystemExit(f"a machine path ({marker}) would be recorded in {name}")
        if path:
            path.write_text(text, encoding="utf-8")
    print(json.dumps({"met": met, "kinds": [(k["kind"], k["ontokin_after_median_counted_tokens"],
                                             k["blender_python_c285_median_counted_tokens"], k["ratio"],
                                             k["success_count"]) for k in exit_kinds],
                      "success": after["after_all"]["success_count"], "problems": problems}, indent=1))
    return 0 if not problems else 1


if __name__ == "__main__":
    raise SystemExit(main())
