"""The official and derived tables of a C274 run, as ANALYSIS-SPEC.md section 2 fixes them (C275 TASK-018, TASK-019).

    tables.py RUN_DIR --out-dir DIR [--watch FILE...] [--launch-log FILE]

Writes SLOTS.json (T1) and RUN-SUMMARY.json (T2 to T8, T10, T11 and the run's identity) with host paths
replaced. Every official outcome, row, success, mechanism and token total is read from the run's results and
judgments as they stand; nothing here recomputes one. The script adds sums of the recorded usage, the paired
differences of T8 and cross-checks, and it reports any disagreement instead of changing a figure.
Standard library only.
"""
from __future__ import annotations

import argparse
import json
import statistics
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import runread as rr  # noqa: E402

SCHEMA_SLOTS = "ontokin.c275.slots/1"
SCHEMA_SUMMARY = "ontokin.c275.run-summary/1"
FIRST_PASS_NOTE = ("On the Blender route the thread can build and see its unit check before it submits; on the OntoKin "
                   "route the first edit is itself the first checked candidate.")
EFFICIENCY_NOTE = "These figures describe three cases of one public, previously used family and decide nothing about investment."
NO_INTERVAL = ("No population interval is computed or printed: one public assembly family, and repetitions are not "
               "independent assemblies (RP analysis.uncertainty.currentQualification).")
USAGE_FIELDS = ("input", "cachedInput", "cacheCreationInput", "output", "reasoning")


def usage_sums(record: list[dict]) -> dict:
    """Sums of the recorded usage over the attempt's calls; a field missing in any call is 'missing'."""
    responses = [e["body"] for e in record if e["kind"] == "model-response"]
    out = {"calls": len(responses)}
    for field in USAGE_FIELDS:
        values = [(r.get("usage") or {}).get(field) for r in responses]
        out[field] = sum(values) if values and all(rr.is_count(v) for v in values) else ("missing" if values else 0)
    complete = rr.is_count(out["input"]) and rr.is_count(out["output"])
    out["inputPlusOutput"] = out["input"] + out["output"] if complete else "missing"
    return out


def reason(attempt: dict, j: dict) -> str | None:
    """For an unsuccessful attempt: the row, the limit or incident, the first fault, the quarantine reasons, as they stand."""
    if attempt.get("state") == "passed":
        return None
    parts = [f"row {attempt.get('row')}"]
    if attempt.get("terminalLimit"):
        parts.append(f"limit {attempt['terminalLimit']}")
    if attempt.get("incidentKind"):
        parts.append(f"incident {attempt['incidentKind']}")
    for part in ("final", "n1"):
        faults = ((j.get(part) or {}).get("predicate") or {}).get("faults") or []
        if faults:
            parts.append(f"{part} fault: {json.dumps(faults[0])[:300]}")
    reasons = (j.get("flags") or {}).get("quarantineReasons") or []
    if reasons:
        parts.append(f"quarantine: {', '.join(reasons)}")
    return "; ".join(parts)


def route_diagnostics_before_refusal(record: list[dict]) -> list[dict]:
    """Added after results were seen (named in the report): route diagnostics that a thread met before its own refusal.

    Recorded facts only: each tool result before the refusal entry whose text carries the OntoKin service's
    OKL-E-UNIT code or the Blender route's C273-REFUSAL line with incompatible-dimension. They do not change the
    official mechanism, which the checks derive from submitted candidates only (trial contract, section 10).
    """
    refusal_seq = next((e["seq"] for e in record if e["kind"] == "refusal"), None)
    names = {e["body"].get("toolCallId"): e["body"].get("name") for e in record if e["kind"] == "tool-call"}
    found = []
    for e in record:
        if e["kind"] != "tool-result" or (refusal_seq is not None and e["seq"] > refusal_seq):
            continue
        text = e["body"].get("text") or ""
        kinds = []
        if "OKL-E-UNIT" in text:
            kinds.append("OntoKin service diagnostic OKL-E-UNIT")
        if "C273-REFUSAL" in text and "incompatible-dimension" in text:
            kinds.append("Blender route unit check C273-REFUSAL incompatible-dimension")
        if kinds:
            found.append({"seq": e["seq"], "tool": names.get(e["body"].get("toolCallId")), "diagnostics": kinds})
    return found


def slot_rows(run: rr.Run) -> tuple[list[dict], list[str]]:
    problems, rows = [], []
    by_n = {a["n"]: a for a in run.attempts()}
    not_run = {s["n"]: s for s in run.results.get("notRun", [])}
    for slot in sorted(run.state["slots"], key=lambda s: s["n"]):
        n = slot["n"]
        base = {k: slot[k] for k in ("n", "routeId", "caseId", "repetition")}
        a = by_n.get(n)
        if a is None:
            rows.append({**base, "started": False, "state": "not_run", "notRunReason": (not_run.get(n) or {}).get("state", "not run")})
            continue
        j = run.judgment(a["opaqueId"])
        record = run.entries(a["opaqueId"])
        usage = usage_sums(record)
        official = a.get("tokens")
        counted = official if rr.is_count(official) else "missing"
        if rr.is_count(counted) and usage["inputPlusOutput"] != counted:
            problems.append(f"slot {n}: recorded usage sums to {usage['inputPlusOutput']} but the official total is {counted}")
        invalid = a["caseId"] == "N1"
        rows.append({**base, "opaqueId": a["opaqueId"], "started": bool((j.get("outcome") or {}).get("started")),
                     "terminal": a.get("terminal"), "terminalLimit": a.get("terminalLimit"), "incidentKind": a.get("incidentKind"),
                     "row": a.get("row"), "state": a.get("state"),
                     "firstSubmissionPassed": None if invalid else (j.get("firstPass") or {}).get("passed"),
                     "finalPassed": (j.get("n1") or {}).get("passed") if invalid else (j.get("final") or {}).get("passed"),
                     "mechanism": a.get("mechanism"),
                     "tokens": {"input": usage["input"], "cachedInput": usage["cachedInput"],
                                "cacheCreationInput": usage["cacheCreationInput"], "output": usage["output"],
                                "reasoning": usage["reasoning"], "countedTotal": counted, "calls": usage["calls"],
                                "note": "input counts cached and cache-creation input once; output includes reasoning once"},
                     "elapsedS": a.get("elapsedS"), "slotSeconds": a.get("seconds"),
                     "toolCalls": a.get("toolCalls"), "submissions": a.get("submissions"), "repairs": a.get("repairs"),
                     "reason": reason(a, j),
                     "flags": {k: (j.get("flags") or {}).get(k) for k in ("incident", "externallyEvidencedIncident",
                                                                          "modelIdentityMismatch", "quarantine", "rerunOf")},
                     "chainOk": a.get("chainOk")})
    return rows, problems


def n1_rows(run: rr.Run, slots: list[dict]) -> list[dict]:
    out = []
    for s in slots:
        if s["caseId"] != "N1" or not s.get("opaqueId"):
            continue
        j = run.judgment(s["opaqueId"])
        record = run.entries(s["opaqueId"])
        n1 = j.get("n1") or {}
        author = ((j.get("components") or {}).get("authorRefusal") or {}).get("predicate") or {}
        kept = next((r["outcome"] for r in author.get("rows", []) if r["check"].startswith("(c)")), None)
        locality = (n1.get("predicate") or {}).get("locality")
        out.append({"n": s["n"], "routeId": s["routeId"], "repetition": s["repetition"], "opaqueId": s["opaqueId"],
                    "passed": n1.get("passed"), "mechanism": n1.get("mechanism"),
                    "acceptedStateUnchanged": {"protected": n1.get("protected"),
                                               "authorRefusalCheckC": kept,
                                               "routeLocality": (locality or {}).get("passed") if isinstance(locality, dict) else None,
                                               "note": "protected: the final accepted revision is the start's and nothing was accepted; "
                                                       "check (c): the retained source, dependencies and artifacts equal the start's in every byte"},
                    "mechanismBasis": ((j.get("components") or {}).get("mechanism") or {}).get("basis"),
                    "routeDiagnosticsBeforeRefusal": route_diagnostics_before_refusal(record)})
    return out


def paired(run: rr.Run, slots: list[dict]) -> dict:
    p = run.results["summary"]["primary"]
    rows = p["pairedTable"]["rows"]
    by_opaque = {s.get("opaqueId"): s for s in slots}
    six = {}
    for s in slots:
        if s["caseId"] == "N1":
            continue
        six.setdefault(s["routeId"], {}).setdefault(s["caseId"], []).append(
            {"repetition": s["repetition"], "row": s.get("row"), "state": s.get("state")})
    joint, left_out = [], []
    for r in rows:
        o, b = by_opaque.get(r.get("ontokin")), by_opaque.get(r.get("blender_python"))
        key = {"caseId": r["caseId"], "repetition": r["repetition"], "cell": r["cell"]}
        if r["cell"] != "both_pass" or o is None or b is None:
            left_out.append({**key, "reason": "not both_pass"})
            continue
        to, tb = o["tokens"]["countedTotal"], b["tokens"]["countedTotal"]
        if not (rr.is_count(to) and rr.is_count(tb)):
            left_out.append({**key, "reason": "missing usage"})
            continue
        joint.append({**key, "ontokinTokens": to, "blenderTokens": tb, "tokenDifference": to - tb, "tokenRatio": to / tb,
                      "ontokinElapsedS": o["elapsedS"], "blenderElapsedS": b["elapsedS"],
                      "elapsedDifferenceS": round(o["elapsedS"] - b["elapsedS"], 6)})
    diffs = [x["tokenDifference"] for x in joint]
    times = [x["elapsedDifferenceS"] for x in joint]
    median_check = statistics.median([x["tokenRatio"] for x in joint]) if joint else None
    return {"T5": {"rows": rows, "sixOutcomesPerCase": six},
            "T8": {"official": p["jointSuccessTokenRatio"], "medianRatioRecomputed": median_check,
                   "pairs": joint, "pairedTokenDifference": {"median": statistics.median(diffs) if diffs else None,
                                                             "min": min(diffs) if diffs else None, "max": max(diffs) if diffs else None},
                   "pairedElapsedDifferenceS": {"median": statistics.median(times) if times else None,
                                                "min": min(times) if times else None, "max": max(times) if times else None},
                   "leftOut": left_out, "note": EFFICIENCY_NOTE,
                   "direction": "OntoKin minus Blender; ratio OntoKin over Blender"}}


def route_totals(slots: list[dict]) -> dict:
    out = {}
    for s in slots:
        if not s.get("opaqueId"):
            continue
        out.setdefault(s["routeId"], {})
        for scope in ("all", "valid" if s["caseId"] != "N1" else "N1"):
            t = out[s["routeId"]].setdefault(scope, {"attempts": 0, "countedTotal": 0, "missing": 0, "elapsedS": 0.0,
                                                    "toolCalls": 0, "submissions": 0, "repairs": 0})
            t["attempts"] += 1
            c = s["tokens"]["countedTotal"]
            if rr.is_count(c):
                t["countedTotal"] += c
            else:
                t["missing"] += 1
            t["elapsedS"] = round(t["elapsedS"] + (s["elapsedS"] or 0), 6)
            for k in ("toolCalls", "submissions", "repairs"):
                t[k] += s[k] or 0
    for route in out.values():
        for scope in route.values():
            counted = scope["attempts"] - scope["missing"]
            scope["meanCountedTotal"] = round(scope["countedTotal"] / counted, 1) if counted else None
    return out


def decision_state(summary: dict) -> str:
    quarantined = (summary.get("quarantine") or {}).get("quarantined")
    if summary.get("analysis") != "valid" or quarantined:
        return "study_invalid_due_to_evaluator_fault"
    return "qualification_pass_or_faults_identified"


def build(run_dir: Path, watch: list[Path] | None = None, schedule: list[dict] | None = None) -> tuple[dict, dict]:
    run = rr.Run(run_dir)
    pairs = rr.replacements(run.dir)
    slots, problems = slot_rows(run)
    res, s = run.results, run.results["summary"]
    p = s["primary"]
    if schedule is not None:
        order = [(x["n"], x["routeId"], x["caseId"], x["repetition"]) for x in schedule]
        if order != [(x["n"], x["routeId"], x["caseId"], x["repetition"]) for x in slots]:
            problems.append("the slots' order differs from the frozen schedule")
    for route, cases in p["perRouteAndCase"].items():
        for case, cell in cases.items():
            mine = [x for x in slots if x["routeId"] == route and x["caseId"] == case and x.get("opaqueId")]
            if cell["started"] != len(mine) or cell["successful"] != sum(1 for x in mine if x["state"] == "passed"):
                problems.append(f"{route} {case}: the slot table's counts differ from the official counts")
    valid_totals = {}
    for route, cases in p["perRouteAndCase"].items():
        keys = ("started", "completed", "missing", "failed", "successful")
        valid_totals[route] = {"eligible": 12, **{k: sum(cases[c][k] for c in ("V1", "V2") if c in cases) for k in keys}}
    preflight = rr.load_json(run.preflight_path)
    watches = [rr.load_json(w) for w in (watch or [])]
    t10 = []
    for w in watches:
        t10.append({"kind": "launch", "command": w.get("command"), "startedUtc": w.get("startedUtc"), "endedUtc": w.get("endedUtc"),
                    "childExit": w.get("childExit"), "finishedAttempts": w.get("finishedAttempts"), "halted": w.get("halted"),
                    "halt": w.get("halt")})
    for r in res.get("reconciliations", []):
        t10.append({"kind": "reconciliation", **r})
    summary = {
        "schema": SCHEMA_SUMMARY,
        "source": {"resultsSha256": rr.sha256_file(run.dir / "results.json"), "preflightSha256": rr.sha256_file(run.preflight_path),
                   "resultsSchema": res.get("schema"), "summarySchema": s.get("schema"), "kind": res.get("kind"),
                   "lockedBeforeJoin": s.get("lockedBeforeJoin"), "checksVersion": s.get("checksVersion"), "masking": s.get("masking")},
        "identity": {"admission": res.get("admission"), "runner": res.get("runner"), "complete": res.get("complete"),
                     "preflightSeconds": res.get("preflightSeconds"),
                     "preflight": [{"check": c["check"], "state": c["state"]} for c in res.get("preflight", [])],
                     "model": (preflight.get("measured") or {}).get("model")},
        "analysis": s.get("analysis"), "quarantine": s.get("quarantine"), "problems": s.get("problems"),
        "decisionState": decision_state(s),
        "advantageState": "advantage_inconclusive_ineligible_population",
        "populationInterval": None, "populationIntervalReason": NO_INTERVAL,
        "T2": {"primary": p["perRouteAndCase"], "validTotals": valid_totals, "sensitivity": s["sensitivity"]["perRouteAndCase"],
               "note": "N1 has its own denominator and is never added to the valid cases; the sensitivity table leaves out only externally evidenced incidents"},
        "T3": p["primaryEndpoint"],
        "T4": {"firstPassAndFinal": p["firstPassAndFinal"], "note": FIRST_PASS_NOTE},
        **paired(run, slots),
        "T6": {"denominator": {r: sum(1 for x in slots if x["routeId"] == r and x["caseId"] == "N1") for r in ("ontokin", "blender_python")},
               "rows": n1_rows(run, slots), "officialN1": p["n1"],
               "addedAfterResults": "the column routeDiagnosticsBeforeRefusal was added after the results were seen; it reports recorded tool results and changes no mechanism"},
        "T7": {"mechanisms": p["mechanisms"], "note": "a refusal by the runner alone (harness) protects the accepted state and earns no credit"},
        "T7abstentions": [x["n"] for x in slots if x.get("row") == "abstention"],
        "T10": t10 or [{"kind": "none", "note": "no launch record given"}],
        "T11": {"notRun": res.get("notRun", []), "abandonedBeforeStart": res.get("abandonedBeforeStart", [])},
        "routeTotals": route_totals(slots),
        "crossChecks": {"problems": problems, "passed": not problems},
    }
    slots_doc = {"schema": SCHEMA_SLOTS, "resultsSha256": summary["source"]["resultsSha256"], "slots": slots,
                 "note": "one row for each slot of the frozen schedule; official outcomes as judged"}
    return rr.scrub(slots_doc, pairs), rr.scrub(summary, pairs)


def frozen_schedule() -> list[dict]:
    sys.path.insert(0, str(rr.C274 / "runner"))
    import qualify_trial  # noqa: E402  (its schedule() reads RUN-PLAN.json; nothing else is run)
    return qualify_trial.schedule()


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("run_dir")
    parser.add_argument("--out-dir", required=True)
    parser.add_argument("--watch", nargs="*", default=[])
    args = parser.parse_args(argv)
    slots, summary = build(Path(args.run_dir), [Path(w) for w in args.watch], frozen_schedule())
    out = Path(args.out_dir)
    rr.write_json(out / "SLOTS.json", slots)
    rr.write_json(out / "RUN-SUMMARY.json", summary)
    print(json.dumps({"slots": len(slots["slots"]), "crossChecks": summary["crossChecks"], "decisionState": summary["decisionState"]}))
    return 0 if summary["crossChecks"]["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
