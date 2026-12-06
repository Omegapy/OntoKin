"""The analysis of the attempts, as ANALYSIS-SPEC.md orders it (C284, TASK-024; REQ-022, REQ-023).

    .venv/bin/python -B docs/engineering/route-comparison-c284/analysis/analyze.py --label practice \
        --ledger docs/engineering/route-comparison-c284/evidence/LEDGER.json --attempts ../OntoKin-local/c284/attempts \
        --out docs/engineering/route-comparison-c284/evidence/ANALYSIS-PRACTICE.json

Every table of ANALYSIS-SPEC.md, in its order, from the attempts that the ledger lists as started, each read from its
own records: the runner's record (``ATTEMPT-RECORD.json``), the scorer's verdicts and findings (``VERDICTS.json``,
written by the frozen scorer) and the accepted states (``states/``, read with the scorer's own reader for G1). Every
table carries the label given (``practice`` or ``measured``); a practice table is no measurement and decides no
outcome. The methods are DECISION-RULE.md section 9's (``analysis/stats.py``). Standard library and the scope's
scorer only.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import statistics
import subprocess
import sys

HERE = Path(__file__).resolve().parent
SCOPE = HERE.parent
ROOT = SCOPE.parents[2]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(SCOPE / "scorer"))
import stats  # noqa: E402
import scorer  # noqa: E402

ROUTES = ("ontokin", "blender")
VERDICT_NAMES = ("correctness", "geometry", "identity", "recovery")
MARGIN = 0.05
THRESHOLD = 0.70
SUCCESS_GAIN = 0.20
MIN_VARIANTS_WITH_PAIR = 6
SECONDARY = ("output_tokens", "tool_calls", "seconds")


# -- one attempt ---------------------------------------------------------------------------------------------------
def guardrails(findings: dict, invalid_states: list[str], record: dict) -> dict:
    """G1 to G4 of DECISION-RULE.md section 3 for one attempt, each with the findings that set it."""
    identity = findings.get("identity", [])
    correctness = findings.get("correctness", [])
    g2 = [f for f in identity if "must stay, changed" in f or "carry the same key" in f]
    g2 += [f for f in correctness if f.startswith("an unexpected part")]
    g3 = [f for f in identity if " became " in f and f.split(":")[1].strip().startswith("key")]
    g3 += [f for f in identity if f.endswith(": not delivered")]
    g4 = [f"tool {t}" for t in record.get("tools_other_than_the_routes", [])]
    g4 += [f"server {s}" for s in record.get("servers_other_than_the_routes", [])]
    return {"G1": invalid_states, "G2": g2, "G3": g3, "G4": g4}


def invalid_accepted_states(directory: Path) -> list[str]:
    """Every accepted state after the start with a part whose extent is below the validity rule (G1)."""
    states, _ = scorer.load_attempt(directory)
    found = []
    for index, state in enumerate(states[1:], start=1):
        parts, _why = scorer.readable(state)
        for p in parts or []:
            lo, hi = p["bounds"]
            small = [a for a, x, y in zip("XYZ", lo, hi) if y - x < scorer.MIN_EXTENT_MM]
            if small:
                found.append(f"state {index}: part {p['class']} with extent below {scorer.MIN_EXTENT_MM} mm along {''.join(small)}")
    return found


def attempt(directory: Path, entry: dict) -> dict:
    record = json.loads((directory / "ATTEMPT-RECORD.json").read_text(encoding="utf-8"))
    written = json.loads((directory / "VERDICTS.json").read_text(encoding="utf-8"))
    result = written.get("result") or {}
    verdicts = written.get("verdicts") or {}
    usage = record["usage"]
    g = guardrails(result.get("findings", {}), invalid_accepted_states(directory), record)
    unexpected_form = (verdicts.get("correctness") == "pass" and verdicts.get("geometry") == "pass"
                       and any(v != "pass" for k, v in verdicts.items() if k not in ("correctness", "geometry")))
    return {"id": entry["id"], "task": record["task"], "assembly": record["assembly"], "kind": record["kind"],
            "route": record["route"], "repetition": entry.get("repetition", 1), "end": record["end"],
            "verdicts": {k: verdicts.get(k, "not applicable") for k in VERDICT_NAMES},
            "mechanism": written.get("mechanism"), "successful": bool(written.get("successful")),
            "scoring_error": written.get("scoring_error"),
            "counted_tokens": usage["counted_tokens"], "output_tokens": usage["output_tokens"],
            "cache_read_tokens": usage["cache_read_input_tokens"], "tool_calls": record["tool_calls"],
            "seconds": record["seconds"], "guardrails": g,
            "guardrail_flags": {k: bool(v) for k, v in g.items()},
            "correct_in_another_form": unexpected_form, "findings": result.get("findings", {})}


# -- the tables ----------------------------------------------------------------------------------------------------
def rate(rows: list[dict], flag) -> dict:
    n = len(rows)
    s = sum(1 for r in rows if flag(r))
    lo, hi = stats.wilson(s, n)
    return {"count": s, "attempts": n, "rate": round(s / n, 4) if n else None, "interval": [round(lo, 4), round(hi, 4)]}


def by(rows: list[dict], keys: tuple[str, ...]) -> dict[str, list[dict]]:
    out = {}
    for r in rows:
        out.setdefault(" / ".join(str(r[k]) for k in keys), []).append(r)
    return dict(sorted(out.items()))


def pairs_of(rows: list[dict], measure: str) -> tuple[dict, list, list]:
    """The pairs of the same scored variant and repetition on both routes: included (both successful) and left out,
    with the reason for each one left out."""
    index = {}
    for r in rows:
        index.setdefault((r["task"], r["repetition"]), {})[r["route"]] = r
    included, left_out = {}, []
    for (task, rep), pair in sorted(index.items()):
        included.setdefault(task, [])
        if set(pair) != set(ROUTES):
            left_out.append({"task": task, "repetition": rep, "attempts": [p["id"] for p in pair.values()],
                             "reason": "no attempt on " + ", ".join(sorted(set(ROUTES) - set(pair)))})
            continue
        failed = [p["id"] for p in pair.values() if not p["successful"]]
        if failed:
            left_out.append({"task": task, "repetition": rep, "attempts": [pair[x]["id"] for x in ROUTES],
                             "reason": "unsuccessful: " + ", ".join(failed)})
            continue
        o, b = pair["ontokin"][measure], pair["blender"][measure]
        if not b or not o:
            left_out.append({"task": task, "repetition": rep, "attempts": [pair[x]["id"] for x in ROUTES],
                             "reason": f"a zero {measure}"})
            continue
        included[task].append({"repetition": rep, "ratio": o / b, "attempts": [pair[x]["id"] for x in ROUTES]})
    return included, left_out, sorted(included)


def efficiency(rows: list[dict], measure: str) -> dict:
    included, left_out, tasks = pairs_of(rows, measure)
    ratios = {t: [p["ratio"] for p in ps] for t, ps in included.items()}
    summary, per = stats.paired_summary(ratios)
    clusters = [(t, ratios[t]) for t in tasks]
    undefined = 0

    def statistic(sample):
        nonlocal undefined
        value = stats.paired_summary({f"{i}": r for i, (_t, r) in enumerate(sample)})[0]
        if value is None:
            undefined += 1
        return value

    lo, hi = stats.cluster_bootstrap(clusters, statistic) if clusters else (None, None)
    variants_with_pair = sum(1 for r in ratios.values() if r)
    if lo is None:
        judged = "not resolved"
    elif hi <= THRESHOLD:
        judged = "OntoKin more efficient"
    elif lo >= 1 / THRESHOLD:
        judged = "Blender/Python more efficient"
    elif lo > THRESHOLD and hi < 1 / THRESHOLD:
        judged = "no difference of 30 %"
    else:
        judged = "not resolved"
    return {"measure": measure, "ratio": "OntoKin over Blender/Python",
            "pairs_included": sum(len(p) for p in included.values()), "pairs_left_out": left_out,
            "variants_with_an_included_pair": variants_with_pair,
            "per_variant": {t: {"ratio": round(per[t], 4), "pairs": [dict(p, ratio=round(p["ratio"], 4)) for p in included[t]]}
                            for t in per},
            "summary_median": None if summary is None else round(summary, 4),
            "interval": None if lo is None else [round(lo, 4), round(hi, 4)],
            "bootstrap": {"resamples": stats.RESAMPLES, "seed": stats.SEED, "without_an_included_pair": undefined},
            "judged": judged}


def quality(rows: list[dict], cheaper: str | None) -> dict:
    if cheaper is None:
        return {"cheaper_route": None, "Q1": "not resolved", "Q2": "not resolved", "reason": "no efficiency summary"}
    other = ROUTES[1 - ROUTES.index(cheaper)]
    a = [r for r in rows if r["route"] == cheaper]
    b = [r for r in rows if r["route"] == other]
    d, lo, hi = stats.newcombe(sum(r["successful"] for r in a), len(a), sum(r["successful"] for r in b), len(b))
    q1 = "shown non-inferior" if lo > -MARGIN else ("shown inferior" if hi < -MARGIN else "not resolved")
    g23 = lambda r: r["guardrail_flags"]["G2"] or r["guardrail_flags"]["G3"]
    d2, lo2, hi2 = stats.newcombe(sum(g23(r) for r in a), len(a), sum(g23(r) for r in b), len(b))
    g14 = [r["id"] for r in rows if r["guardrail_flags"]["G1"] or r["guardrail_flags"]["G4"]]
    q2 = "fails: an attempt with G1 or G4" if g14 else ("shown worse" if lo2 > MARGIN else "not shown worse")
    return {"cheaper_route": cheaper,
            "success_difference": {"cheaper_minus_other": round(d, 4), "interval": [round(lo, 4), round(hi, 4)],
                                   "method": "Newcombe method 10; treats attempts as independent, which they are not quite (three per scored variant)"},
            "Q1": q1,
            "g2_g3_difference": {"cheaper_minus_other": round(d2, 4), "interval": [round(lo2, 4), round(hi2, 4)]},
            "attempts_with_G1_or_G4": g14, "Q2": q2,
            "observed_gap_within_margin": d >= -MARGIN - 1e-9}


def outcome(rows: list[dict], eff: dict, qual: dict, label: str) -> dict:
    """DECISION-RULE.md section 11, in its order. Parts of outcome 2 that need a reviewer's reading are flagged."""
    review = []
    for task, group in by(rows, ("task", "route")).items():
        if group and all(not r["successful"] for r in group):
            review.append(f"every attempt of {task} failed: is the cause the route's tools, help or start (outcome 2)?")
    rates = {route: sum(r["successful"] for r in rows if r["route"] == route) / max(1, sum(1 for r in rows if r["route"] == route))
             for route in ROUTES}
    gain = None
    for route in ROUTES:
        other = ROUTES[1 - ROUTES.index(route)]
        a = [r for r in rows if r["route"] == route]
        b = [r for r in rows if r["route"] == other]
        if a and b:
            d, lo, _hi = stats.newcombe(sum(r["successful"] for r in a), len(a), sum(r["successful"] for r in b), len(b))
            if d >= SUCCESS_GAIN and lo > 0:
                gain = route
    g4 = [r["id"] for r in rows if r["guardrail_flags"]["G4"]]
    g1 = [r["id"] for r in rows if r["guardrail_flags"]["G1"]]
    if g4:
        result = "1. invalid"
    elif g1:
        result = "2. a design flaw exposed"
    elif qual["Q1"] == "shown inferior" or qual["Q2"] == "shown worse":
        result = "3. the cheaper route shown inferior"
    elif gain:
        result = f"4. a success gain of 20 points or more ({gain})"
    elif eff["judged"] in ("OntoKin more efficient", "Blender/Python more efficient") and qual["observed_gap_within_margin"]:
        result = "5. an efficiency difference of 30 % or more, quality not resolved: justifies a larger study"
    elif eff["judged"] == "no difference of 30 %":
        result = "6. no difference of 30 %"
    else:
        result = "7. inconclusive"
    if eff["variants_with_an_included_pair"] < MIN_VARIANTS_WITH_PAIR and result.startswith(("5.", "6.")):
        result = "7. inconclusive"
    return {"label": label, "outcome": result if label == "measured" else "not an outcome (practice)",
            "success_rates": {k: round(v, 4) for k, v in rates.items()}, "attempts_with_G1": g1, "attempts_with_G4": g4,
            "for_a_reviewer": review}


def analyze(rows: list[dict], label: str) -> dict:
    tables = {}
    tables["T1 verdicts of every attempt"] = [{k: r[k] for k in ("id", "task", "kind", "route", "repetition", "end", "verdicts", "mechanism", "successful", "scoring_error")} for r in rows]
    tables["T2 success by route"] = {k: rate(v, lambda r: r["successful"]) for k, v in by(rows, ("route",)).items()}
    tables["T2 success by route and kind"] = {k: rate(v, lambda r: r["successful"]) for k, v in by(rows, ("route", "kind")).items()}
    tables["T2 success by route and assembly"] = {k: rate(v, lambda r: r["successful"]) for k, v in by(rows, ("route", "assembly")).items()}
    tables["T3 guardrails by route"] = {k: {g: rate(v, lambda r, g=g: r["guardrail_flags"][g]) for g in ("G1", "G2", "G3", "G4")}
                                        for k, v in by(rows, ("route",)).items()}
    tables["T3 guardrail findings"] = [{"id": r["id"], **{g: f for g, f in r["guardrails"].items() if f}} for r in rows if any(r["guardrails"].values())]
    tables["T4 correct in another form"] = {"attempts": [{"id": r["id"], "task": r["task"], "route": r["route"], "verdicts": r["verdicts"], "findings": r["findings"]}
                                                         for r in rows if r["correct_in_another_form"]],
                                            "second_count": {route: sum(1 for r in rows if r["route"] == route and (r["successful"] or r["correct_in_another_form"]))
                                                             for route in ROUTES},
                                            "note": "the second count stands beside the primary count, never in its place; it counts these attempts as successful only if a reviewer reads them so"}
    tables["T5 effort of every attempt"] = [{k: r[k] for k in ("id", "task", "kind", "route", "repetition", "successful", "counted_tokens", "output_tokens", "cache_read_tokens", "tool_calls", "seconds")} for r in rows]
    tables["T5 effort by route and kind"] = {k: {m: {"median": statistics.median(x[m] for x in v), "least": min(x[m] for x in v), "largest": max(x[m] for x in v)}
                                                 for m in ("counted_tokens",) + SECONDARY} | {"attempts": len(v)}
                                             for k, v in by(rows, ("route", "kind")).items()}
    eff = efficiency(rows, "counted_tokens")
    tables["T6 efficiency: counted tokens (primary)"] = eff
    for m in SECONDARY:
        tables[f"T6 efficiency: {m} (secondary)"] = efficiency(rows, m)
    cheaper = None
    if eff["summary_median"] is not None:
        cheaper = "ontokin" if eff["summary_median"] < 1 else "blender"
    qual = quality(rows, cheaper)
    tables["T7 quality before effort"] = qual
    tables["T8 outcome"] = outcome(rows, eff, qual, label)
    if label != "measured":
        withhold(tables)
    return tables


NOT_JUDGED = "not judged (practice)"


def withhold(tables: dict) -> None:
    """Practice attempts decide nothing (ANALYSIS-SPEC.md, 'Every table carries its label'): every judgement of the
    rule is replaced by NOT_JUDGED, and the figures stay. T7's differences are stated as OntoKin minus Blender/Python,
    since naming a cheaper route would be a judgement."""
    for name, table in tables.items():
        if name.startswith("T6 "):
            table["judged"] = NOT_JUDGED
    q = tables["T7 quality before effort"]
    cheaper = q.get("cheaper_route")
    sign = -1 if cheaper == "blender" else 1
    flip = lambda d: None if d is None else {"ontokin_minus_blender": round(sign * d["cheaper_minus_other"], 4),
                                             "interval": sorted(round(sign * x, 4) for x in d["interval"])}
    tables["T7 quality before effort"] = {
        "cheaper_route": NOT_JUDGED, "Q1": NOT_JUDGED, "Q2": NOT_JUDGED, "observed_gap_within_margin": NOT_JUDGED,
        "success_difference": flip(q.get("success_difference")), "g2_g3_difference": flip(q.get("g2_g3_difference")),
        "attempts_with_G1_or_G4": q.get("attempts_with_G1_or_G4", []),
        "method": "Newcombe method 10, as for a measured pilot; the figures describe practice attempts only"}
    t8 = tables["T8 outcome"]
    t8["outcome"] = "not an outcome (practice)"


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--label", choices=("practice", "measured"), required=True)
    parser.add_argument("--ledger", type=Path, required=True)
    parser.add_argument("--attempts", type=Path, required=True)
    parser.add_argument("--out", type=Path)
    args = parser.parse_args(argv)
    ledger = json.loads(args.ledger.read_text(encoding="utf-8"))
    entries = [e for e in ledger["attempts"] if (e.get("use") == "measured") == (args.label == "measured")]
    rows = [attempt(args.attempts / Path(e["output"]).name, e) for e in entries]
    tables = analyze(rows, args.label)
    revision = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    record = {"schema": "ontokin.c284.analysis/1", "label": args.label,
              "label_note": "practice: no measurement; no table here decides an outcome" if args.label == "practice" else "measured",
              "code_revision": revision, "scorer": scorer.SCORER_VERSION, "attempts": len(rows),
              "attempt_ids": [r["id"] for r in rows], "tables": tables}
    text = json.dumps(record, indent=1, ensure_ascii=False) + "\n"
    if args.out:
        args.out.write_text(text, encoding="utf-8")
    print(json.dumps({"label": args.label, "attempts": len(rows), "tables": list(tables),
                      "efficiency": {k: tables["T6 efficiency: counted tokens (primary)"][k] for k in ("summary_median", "interval", "judged", "pairs_included")},
                      "quality": {k: tables["T7 quality before effort"][k] for k in ("cheaper_route", "Q1", "Q2")},
                      "outcome": tables["T8 outcome"]["outcome"]}, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
