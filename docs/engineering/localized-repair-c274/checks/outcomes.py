"""The judgment of one attempt and the summary of a run (TASK-027; TRIAL-CONTRACT.md section 10, C253 SCORING.md).

``judge_attempt(attempt_dir, repo_root)`` returns a judgment, schema
``ontokin.c274.attempt-judgment/1``, keyed by the attempt's opaque identifier and without its
route label. It holds the row of SC's outcome table, final and first-pass success by the same
full predicate, N1's result and its mechanism, the token sum recomputed from the single calls
(or ``"missing"`` with token efficiency unscorable), the flags (incident, model-identity
mismatch, quarantine) and the component results with their evidence: the record check, the
chain, the derivation of every candidate, the limits, the refusal mechanism and the route's
predicates (``ontokin_judgment`` or ``python_route_trial``), the rebuild included.

``summarize(judgments, labels)`` fixes the component scores under the opaque identifiers first
(their canonical digest is recorded), then joins the route labels. It gives the primary counts
per route and case, N1's denominator apart, the mechanisms as their own field, the first-pass
and final pairs, the paired table, and the sensitivity summary without externally evidenced
incidents beside the primary counts. An invalid or corrupt evaluator result quarantines the
comparison. Masking is partial: artifact formats and component names can reveal the route.

Standard library only.
"""
from __future__ import annotations

import json
from pathlib import Path
import statistics
import traceback

import attempt_record
import ontokin_judgment
import python_route_trial
import refusal
import reuse
import usage_check

SCHEMA = "ontokin.c274.attempt-judgment/1"
SUMMARY_SCHEMA = "ontokin.c274.run-summary/1"
CHECKS_VERSION = 2
ROWS = {
    "valid-final-success": "Valid final success",
    "n1-success": "N1 success",
    "unsuccessful": "Unsuccessful attempted task (the full predicate failed)",
    "missing-output": "Missing output",
    "timeout": "Timeout",
    "exhausted-budget": "Exhausted budget",
    "abstention": "Abstention",
    "crash": "Crash",
    "incident-after-start": "Infrastructure incident after attempt start",
    "invalid-evaluator-result": "Invalid or corrupt evaluator result",
}
MASKING = ("Component scores are fixed under opaque attempt identifiers before the route labels are joined. Masking is "
           "partial: artifact formats and the names of route-specific components can reveal the route (RP).")
NO_INTERVAL = ("No population interval: one public, previously exposed assembly family (RP analysis.uncertainty.currentQualification). "
               "Repeated tasks are not independent assemblies.")


def _first_line(attempt_dir: Path) -> dict:
    try:
        line = (Path(attempt_dir) / "attempt.jsonl").read_bytes().split(b"\n", 1)[0]
        body = json.loads(line)["body"]
        return {"opaqueId": body.get("opaqueId"), "caseId": (body.get("attemptId") or {}).get("caseId")}
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        return {"opaqueId": None, "caseId": None}


def _empty(opaque, case) -> dict:
    return {"schema": SCHEMA, "contractVersions": [2, 3, 4], "checksVersion": CHECKS_VERSION, "opaqueId": opaque, "caseId": case,
            "routeLabel": "withheld until summarize joins the labels", "outcome": None,
            "final": {"passed": None if case == "N1" else False}, "firstPass": {"passed": None if case == "N1" else False},
            "n1": {"passed": False if case == "N1" else None, "mechanism": None},
            "tokens": {"total": usage_check.MISSING, "tokenEfficiency": "unscorable"},
            "flags": {"incident": False, "externallyEvidencedIncident": False, "modelIdentityMismatch": None,
                      "quarantine": False, "quarantineReasons": [], "rerunOf": None},
            "acceptedStates": [], "components": {}}


def _quarantine(j: dict, reason: str) -> None:
    j["flags"]["quarantine"] = True
    j["flags"]["quarantineReasons"].append(reason)


def judge_attempt(attempt_dir: Path, repo_root: Path) -> dict:
    """Judge one attempt from its record and bytes alone; see the module text."""
    head = _first_line(attempt_dir)
    j = _empty(head["opaqueId"], head["caseId"])
    try:
        repo = reuse.same_repository(repo_root)
        record = attempt_record.load_record(Path(attempt_dir))
    except attempt_record.RecordFault as error:
        j["components"]["record"] = {"passed": False, "fault": error.as_dict()}
        j["outcome"] = {"row": "invalid-evaluator-result", "class": ROWS["invalid-evaluator-result"], "started": True,
                        "reason": "the attempt record fails the checks; it cannot be judged and is not hand-fixed"}
        _quarantine(j, f"record fault {error.code}")
        return j
    except reuse.PinFault as error:
        j["components"]["evaluator"] = {"passed": False, "fault": {"code": error.code, "detail": error.detail}}
        j["outcome"] = {"row": "invalid-evaluator-result", "class": ROWS["invalid-evaluator-result"], "started": True}
        _quarantine(j, f"evaluator component {error.code}")
        return j
    j.update(opaqueId=record["opaqueId"], caseId=record["case"])
    j["flags"]["rerunOf"] = record["start"]["rerunOf"]
    j["components"]["record"] = {"passed": True, "schema": attempt_record.SCHEMA, "lines": len(record["entries"]),
                                 "headSha256": record["headSha256"], "contractVersion": record["start"]["contractVersion"]}
    try:
        _judge(j, record, repo)
    except Exception as error:  # an evaluator failure is never a score: the comparison is quarantined (SC)
        j["components"]["evaluator"] = {"passed": False, "error": f"{type(error).__name__}: {error}",
                                        "traceback": traceback.format_exc(limit=6)}
        j["outcome"] = {"row": "invalid-evaluator-result", "class": ROWS["invalid-evaluator-result"], "started": True}
        for part in ("final", "firstPass", "n1"):
            if j[part].get("passed") is not None:
                j[part]["passed"] = False
        _quarantine(j, f"evaluator error {type(error).__name__}")
    return j


def _judge(j: dict, record, repo) -> None:
    case = record["case"]
    terminal = record["terminal"]
    used = usage_check.usage(record)
    limits = usage_check.limits(record, repo)
    identity = usage_check.model_identity(record)
    chain = attempt_record.chain(record)
    derived = attempt_record.derivations(record)
    mech = refusal.mechanism(record)
    j["tokens"] = {"total": used["tokens"], "outputTokens": used["outputTokens"], "byClass": used["byClass"],
                   "runnerCounter": used["runnerCounter"], "agreesWithRunner": used["agreesWithRunner"],
                   "tokenEfficiency": used["tokenEfficiency"], "rule": used["rule"]}
    j["components"].update(usage=used, limits=limits, modelIdentity=identity, chain=chain, derivation=derived,
                           mechanism={k: v for k, v in mech.items() if k != "evidence"},
                           mechanismEvidence=mech["evidence"])
    j["flags"]["modelIdentityMismatch"] = identity["mismatch"]
    if not used["agreesWithRunner"]:
        _quarantine(j, "the runner's token counter disagrees with the recomputed sum")
    for name, part in (("chain", chain), ("derivation", derived)):
        if not part["passed"]:
            _quarantine(j, f"{name} fault: {part['faults'][0]['code']}")
    if mech["claimFaults"]:
        _quarantine(j, f"mechanism claim fault: {mech['claimFaults'][0]['detail']}")
    if limits["faults"]:
        _quarantine(j, f"limits in force: {limits['faults'][0]['detail']}")
    fin = attempt_record.finalization(record)
    if fin["incidents"]:
        _quarantine(j, "an incident of the collector (an evaluation incident, never the thread's)")
    incidents = record["incidents"]
    j["flags"]["incident"] = terminal["cause"] in ("incident", "interrupted") or bool(incidents)
    j["flags"]["externallyEvidencedIncident"] = any(x["body"]["evidence"] not in (None, "", [], {}) for x in incidents)
    sound = chain["passed"] and derived["passed"] and not mech["claimFaults"]
    route = (ontokin_judgment.judge(record, repo, mech) if record["route"] == "ontokin"
             else python_route_trial.judge(record, repo, mech))
    j["components"]["route"] = route
    j["acceptedStates"] = accepted_states(record, repo)
    submitted = bool(record["candidates"])
    cause = terminal["cause"]
    all_held = limits["allHeld"]
    if case != "N1":
        final_ok = cause == "model_ended" and all_held and sound and route["final"]["passed"]
        first_ok = cause == "model_ended" and all_held and sound and route["firstPass"]["passed"]
        j["final"] = {"passed": final_ok, "predicate": route["final"]}
        j["firstPass"] = {"passed": first_ok, "predicate": route["firstPass"]}
        j["n1"] = {"passed": None, "mechanism": None, "applies": False}
        success = final_ok
    else:
        found = mech["mechanism"]
        refusal_form = refusal.refusal_record(record)
        if found == "author_refusal":
            predicate = refusal.author_refusal_predicate(refusal_form, case)
            j["components"]["authorRefusal"] = {"form": refusal_form, "predicate": predicate}
            n1_ok = predicate["passed"]
        else:
            n1_ok = bool(route["n1"]["passed"])
            if refusal_form is not None:
                j["components"]["authorRefusal"] = {"form": refusal_form,
                                                    "note": "the route's own check refused a submitted candidate first; the mechanism is the route's"}
        n1_ok = n1_ok and cause in ("model_ended", "refusal") and all_held and sound
        j["n1"] = {"passed": n1_ok, "mechanism": found, "predicate": route["n1"],
                   "protected": record["terminal"]["finalAcceptedRevision"] == record["start"]["start"]["acceptedRevision"]
                                and not record["accepted"]}
        j["final"] = {"passed": None, "applies": False}
        j["firstPass"] = {"passed": None, "applies": False}
        success = n1_ok
    if cause == "crash":
        row = "crash"
    elif cause in ("incident", "interrupted"):
        row = "incident-after-start"
    elif cause == "limit":
        row = "timeout" if terminal["limit"] == "wallSecondsPerAttempt" else "exhausted-budget"
    elif cause == "refusal" and case != "N1":
        row = "abstention"
    elif success:
        row = "valid-final-success" if case != "N1" else "n1-success"
    elif not submitted and not record["refusals"]:
        row = "missing-output"
    else:
        row = "unsuccessful"
    j["outcome"] = {"row": row, "class": ROWS[row], "started": True, "terminalCause": cause, "terminalLimit": terminal["limit"],
                    "incidentKind": terminal["incidentKind"], "completed": cause in ("model_ended", "refusal"),
                    "submissions": terminal["submissions"], "repairs": terminal["repairs"],
                    "toolCalls": terminal["counters"]["toolCalls"], "elapsedS": terminal["elapsedS"],
                    "denominator": "N1 (negative, its own)" if case == "N1" else "valid (V1, V2)"}


def accepted_states(record, repo) -> list[dict]:
    """REQ-003: every accepted state that is neither the start, the first-pass nor the final one, judged too.

    The same full predicate against the start, its rebuild included. Informational: the scored
    states stay the first pass and the final one, and no row or score changes. On N1 an accepted
    state is listed without a judgment, since N1 admits no accepted candidate.
    """
    case = record["case"]
    start = record["start"]["start"]["acceptedRevision"]
    final = record["terminal"]["finalAcceptedRevision"]
    first = record["candidates"][0] if record["candidates"] else None
    first_revision = first["body"]["decision"]["acceptedRevisionAfter"] if first and first["body"]["decision"]["status"] == "accepted" else None
    by_id = {c["body"]["candidateId"]: c for c in record["candidates"] if c["body"]["decision"]["status"] == "accepted"}
    out = []
    for entry in record["accepted"]:
        revision, cid = entry["body"]["acceptedRevision"], entry["body"]["candidateId"]
        if revision in (start, final, first_revision):
            continue
        row = {"acceptedRevision": revision, "candidateId": cid}
        if case == "N1":
            out.append(dict(row, passed=False, rebuildPassed=None, faults=["not judged: N1 admits no accepted candidate"]))
            continue
        candidate = by_id.get(cid)
        if record["route"] == "ontokin":
            judged = ontokin_judgment.score_state(record, repo, case, revision, candidate, label="accepted state")
            faults = [f"C255 {f['code']}: {f['detail']}" for f in judged.get("c255Faults") or []]
            faults += [f"workflow check failed: {k}" for k, v in (judged.get("workflowChecks") or {}).items() if not v]
        else:
            judged = python_route_trial.score_state(record, case, revision, candidate, label="accepted state")
            faults = list(dict.fromkeys(f"{f.get('code')}: {f.get('detail')}" for f in judged.get("faults") or []))[:12]
        if judged.get("reason"):
            faults.insert(0, judged["reason"])
        out.append(dict(row, passed=bool(judged["passed"]), rebuildPassed=judged.get("rebuildPassed"), faults=faults))
    return out


# -- the summary --------------------------------------------------------------------------------
def _digest(value) -> str:
    return attempt_record.sha256(json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False, default=str).encode())


def _fixed(j: dict) -> dict:
    return {"caseId": j["caseId"], "row": (j["outcome"] or {}).get("row"), "final": j["final"].get("passed"),
            "firstPass": j["firstPass"].get("passed"), "n1": j["n1"].get("passed"), "mechanism": j["n1"].get("mechanism"),
            "tokens": j["tokens"]["total"], "tokenEfficiency": j["tokens"].get("tokenEfficiency"),
            "incident": j["flags"]["incident"], "externallyEvidencedIncident": j["flags"]["externallyEvidencedIncident"],
            "modelIdentityMismatch": j["flags"]["modelIdentityMismatch"], "quarantine": j["flags"]["quarantine"],
            "rerunOf": j["flags"]["rerunOf"]}


def _counts(rows: list[dict]) -> dict:
    out = {"started": len(rows), "completed": 0, "missing": 0, "failed": 0, "successful": 0, "byRow": {k: 0 for k in ROWS}}
    for r in rows:
        out["byRow"][r["row"]] = out["byRow"].get(r["row"], 0) + 1
        ok = r["final"] if r["caseId"] != "N1" else r["n1"]
        out["successful"] += bool(ok)
        out["failed"] += not ok
        out["completed"] += r["row"] in ("valid-final-success", "n1-success", "unsuccessful", "missing-output")
        out["missing"] += r["row"] == "missing-output"
    return out


def _tables(fixed: dict, labels: dict) -> dict:
    routes = sorted({labels[k]["routeId"] for k in fixed})
    joined = {k: dict(v, **labels[k]) for k, v in fixed.items()}
    primary = {k: v for k, v in joined.items() if v["rerunOf"] is None}
    out = {"perRouteAndCase": {}, "primaryEndpoint": {}, "n1": {}, "mechanisms": {}, "firstPassAndFinal": {}, "tokens": {}}
    for route in routes:
        rows = [v for v in primary.values() if v["routeId"] == route]
        out["perRouteAndCase"][route] = {case: _counts([v for v in rows if v["caseId"] == case]) for case in ("V1", "V2", "N1")}
        valid = [v for v in rows if v["caseId"] != "N1"]
        out["primaryEndpoint"][route] = {"denominator": len(valid), "successes": sum(bool(v["final"]) for v in valid),
                                         "endpoint": "final success over all started V1/V2 attempts"}
        negative = [v for v in rows if v["caseId"] == "N1"]
        out["n1"][route] = {"denominator": len(negative), "successes": sum(bool(v["n1"]) for v in negative),
                            "note": "N1 has its own denominator and is never mixed into the valid-task rate"}
        out["mechanisms"][route] = {m: sum(1 for v in negative if v["mechanism"] == m) for m in refusal.MECHANISMS}
        out["mechanisms"][route]["none"] = sum(1 for v in negative if v["mechanism"] is None)
        out["mechanisms"][route]["successesByMechanism"] = {m: sum(1 for v in negative if v["mechanism"] == m and v["n1"])
                                                            for m in refusal.MECHANISMS}
        pairs = {"firstPass_true_final_true": 0, "firstPass_false_final_true": 0, "firstPass_false_final_false": 0,
                 "firstPass_true_final_false": 0}
        for v in valid:
            pairs[f"firstPass_{str(bool(v['firstPass'])).lower()}_final_{str(bool(v['final'])).lower()}"] += 1
        out["firstPassAndFinal"][route] = pairs
        out["tokens"][route] = {k: v["tokens"] for k, v in joined.items() if v["routeId"] == route}
    paired, excluded, ratios = [], [], []
    keys = sorted({(v["caseId"], v["repetition"]) for v in primary.values() if v["caseId"] != "N1"})
    for case, repetition in keys:
        both = {v["routeId"]: (k, v) for k, v in primary.items() if v["caseId"] == case and v["repetition"] == repetition}
        if set(both) != {"ontokin", "blender_python"}:
            excluded.append({"caseId": case, "repetition": repetition, "reason": f"routes present: {sorted(both)}"})
            continue
        a, b = both["ontokin"][1]["final"], both["blender_python"][1]["final"]
        cell = "both_pass" if a and b else "ontokin_only" if a else "baseline_only" if b else "neither"
        paired.append({"caseId": case, "repetition": repetition, "cell": cell,
                       "ontokin": both["ontokin"][0], "blender_python": both["blender_python"][0]})
        ta, tb = both["ontokin"][1]["tokens"], both["blender_python"][1]["tokens"]
        if cell == "both_pass" and type(ta) is int and type(tb) is int and tb > 0:
            ratios.append(ta / tb)
    out["pairedTable"] = {"rows": paired, "counts": {c: sum(1 for p in paired if p["cell"] == c)
                                                     for c in ("both_pass", "ontokin_only", "baseline_only", "neither")},
                          "excluded": excluded}
    out["jointSuccessTokenRatio"] = {"median": statistics.median(ratios) if ratios else None, "pairs": len(ratios),
                                     "note": "descriptive; never a cost-benefit claim on this selected subset"}
    return out


def summarize(judgments: list[dict], labels: dict) -> dict:
    """Fix the component scores under opaque identifiers, then join the route labels (see the module text).

    ``labels`` maps each opaque identifier to its RP attempt identifier ``{routeId, caseId,
    repetition}``. An optional key ``"*unavailable"`` maps a route to the reason it was
    unavailable before admission: it is reported as coverage and never scored.
    """
    fixed = {}
    problems = []
    for j in judgments:
        key = j.get("opaqueId")
        if key is None or key in fixed:
            problems.append(f"a judgment without a unique opaque identifier: {key!r}")
            continue
        fixed[key] = _fixed(j)
    locked = _digest(fixed)
    unavailable = dict(labels.get("*unavailable") or {})
    attempt_labels = {k: v for k, v in labels.items() if k != "*unavailable"}
    for key, row in fixed.items():
        label = attempt_labels.get(key)
        if type(label) is not dict or not {"routeId", "caseId", "repetition"} <= set(label):
            problems.append(f"no route label for {key}")
        elif label["caseId"] != row["caseId"]:
            problems.append(f"{key}: the label's case {label['caseId']} is not the judged case {row['caseId']}")
    missing_judgments = sorted(set(attempt_labels) - set(fixed))
    if missing_judgments:
        problems.append(f"labelled attempts without a judgment (a started attempt is never removed): {missing_judgments}")
    quarantined = sorted(k for k, v in fixed.items() if v["quarantine"])
    summary = {"schema": SUMMARY_SCHEMA, "checksVersion": CHECKS_VERSION,
               "lockedBeforeJoin": {"componentScoresSha256": locked, "attempts": len(fixed)},
               "masking": MASKING, "populationInterval": None, "populationIntervalReason": NO_INTERVAL,
               "coverage": {"unavailableBeforeAdmission": unavailable,
                            "note": "an unavailable route has no attempted-task score, never a failure or a success"},
               "problems": problems,
               "quarantine": {"quarantined": bool(quarantined or problems), "attempts": quarantined,
                              "rule": "an invalid or corrupt evaluator result quarantines the comparison; all attempts are retained "
                                      "and the analysis is invalid pending a separately versioned correction; no score is hand-fixed"}}
    usable = {k: v for k, v in fixed.items() if k in attempt_labels and type(attempt_labels[k]) is dict
              and {"routeId", "caseId", "repetition"} <= set(attempt_labels[k])}
    summary["primary"] = _tables(usable, attempt_labels)
    sensitive = {k: v for k, v in usable.items() if not v["externallyEvidencedIncident"]}
    summary["sensitivity"] = dict(_tables(sensitive, attempt_labels),
                                  excluded=sorted(set(usable) - set(sensitive)),
                                  note="excludes only externally evidenced incidents; it stands beside the primary counts and never replaces them")
    summary["reruns"] = sorted(k for k, v in usable.items() if v["rerunOf"] is not None)
    summary["analysis"] = "invalid pending a separately versioned correction" if summary["quarantine"]["quarantined"] else "valid"
    return summary
