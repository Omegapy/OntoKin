"""Tests of the analysis and its methods (C284, TASK-024).

    TMPDIR=... .venv/bin/python -I -B docs/engineering/route-comparison-c284/analysis/test_analyze.py -v

The interval methods against published values (Newcombe 1998, Statistics in Medicine 17:857-872, the examples of
its Tables I and II); the paired summary and the bootstrap; the guardrails read from the scorer's findings; the
pairs and the attempts left out; the order of DECISION-RULE.md section 11's outcomes on synthetic attempts; and, when
the practice records are present, the analysis of the practice attempts compared with ANALYSIS-SPEC.md's list of
tables.
"""
from __future__ import annotations

import json
import os
from pathlib import Path
import re
import sys
import unittest

HERE = Path(__file__).resolve().parent
SCOPE = HERE.parent
sys.path.insert(0, str(HERE))
import stats  # noqa: E402
import analyze  # noqa: E402

PRACTICE = Path(os.environ.get("C284_ATTEMPTS", SCOPE.parents[2].parent / "OntoKin-local/c284/attempts"))  # ../OntoKin-local beside the clone


def row(i, task, route, successful=True, tokens=100, rep=1, flags=None, kind="local-edit"):
    flags = {"G1": False, "G2": False, "G3": False, "G4": False, **(flags or {})}
    return {"id": f"X{i:02d}", "task": task, "assembly": task[:2], "kind": kind, "route": route, "repetition": rep,
            "end": "model_ended", "verdicts": {}, "mechanism": None, "successful": successful, "scoring_error": None,
            "counted_tokens": tokens, "output_tokens": tokens // 10, "cache_read_tokens": tokens // 2,
            "tool_calls": 5, "seconds": 10.0, "guardrails": {k: (["x"] if v else []) for k, v in flags.items()},
            "guardrail_flags": flags, "correct_in_another_form": False, "findings": {}}


def pilot(ratio=10.0, failures=None, flags=None, tasks=10, reps=3):
    """A synthetic pilot: ``tasks`` scored variants, ``reps`` repetitions, OntoKin at ``ratio`` times Blender's tokens
    (a number, or a function of the variant's index)."""
    rows, i = [], 0
    failures = failures or {}
    for t in range(tasks):
        for rep in range(1, reps + 1):
            for route in analyze.ROUTES:
                i += 1
                key = (t, rep, route)
                rows.append(row(i, f"S{t}", route, successful=key not in failures,
                                tokens=int(1000 * ((ratio(t) if callable(ratio) else ratio) if route == "ontokin" else 1)), rep=rep,
                                flags=(flags or {}).get(key)))
    return rows


class Methods(unittest.TestCase):
    def test_wilson_against_newcombe_table_i(self):
        lo, hi = stats.wilson(81, 263)
        self.assertAlmostEqual(lo, 0.2553, places=4)
        self.assertAlmostEqual(hi, 0.3662, places=4)
        lo, hi = stats.wilson(0, 10)
        self.assertEqual(lo, 0.0)
        self.assertAlmostEqual(hi, 0.2775, places=4)

    def test_newcombe_method_10_against_table_ii(self):
        d, lo, hi = stats.newcombe(56, 70, 48, 80)
        self.assertAlmostEqual(d, 0.2, places=6)
        self.assertAlmostEqual(lo, 0.0524, places=4)
        self.assertAlmostEqual(hi, 0.3339, places=4)
        d, lo, hi = stats.newcombe(9, 10, 3, 10)
        self.assertAlmostEqual(lo, 0.1705, places=4)
        self.assertAlmostEqual(hi, 0.8090, places=4)

    def test_precision_statement_of_the_rule(self):
        p = stats.precision()
        first = p["rows"][0]
        self.assertEqual(first["interval_points"], [-11.4, 11.4])
        self.assertFalse(any(r["non_inferiority_shown"] for r in p["rows"]))
        self.assertEqual(p["attempts_per_route_for_margin_without_failures"], 73)

    def test_paired_summary_is_the_median_of_geometric_means(self):
        summary, per = stats.paired_summary({"a": [2.0, 8.0], "b": [3.0], "c": [], "d": [10.0]})
        self.assertAlmostEqual(per["a"], 4.0)
        self.assertNotIn("c", per)
        self.assertAlmostEqual(summary, 4.0)

    def test_bootstrap_is_reproducible(self):
        clusters = [(f"t{i}", [float(i + 1)]) for i in range(10)]
        f = lambda s: stats.paired_summary({str(j): r for j, (_t, r) in enumerate(s)})[0]
        self.assertEqual(stats.cluster_bootstrap(clusters, f), stats.cluster_bootstrap(clusters, f))


class Tables(unittest.TestCase):
    def test_guardrails_from_findings(self):
        findings = {"identity": ["leg: must stay, changed values", "top: key a became b", "shelf: not delivered",
                                 "x: class A became B", "two delivered parts carry the same key"],
                    "correctness": ["an unexpected part of class Leg at [0, 0, 0]", "top: nearest part of its class is 3 mm"]}
        g = analyze.guardrails(findings, ["state 1: part Shelf with extent below 0.1 mm along Y"],
                               {"tools_other_than_the_routes": ["mcp__x__y"], "servers_other_than_the_routes": []})
        self.assertEqual(len(g["G1"]), 1)
        self.assertEqual(sorted(g["G2"]), sorted(["leg: must stay, changed values", "two delivered parts carry the same key",
                                                  "an unexpected part of class Leg at [0, 0, 0]"]))
        self.assertEqual(sorted(g["G3"]), ["shelf: not delivered", "top: key a became b"])
        self.assertEqual(g["G4"], ["tool mcp__x__y"])

    def test_pairs_leave_out_unsuccessful_and_unmatched_attempts_with_reasons(self):
        rows = [row(1, "S0", "ontokin", tokens=500), row(2, "S0", "blender", tokens=50),
                row(3, "S1", "ontokin", successful=False), row(4, "S1", "blender"),
                row(5, "S2", "ontokin")]
        included, left_out, _ = analyze.pairs_of(rows, "counted_tokens")
        self.assertEqual([p["ratio"] for p in included["S0"]], [10.0])
        reasons = {o["task"]: o["reason"] for o in left_out}
        self.assertEqual(reasons["S1"], "unsuccessful: X03")
        self.assertEqual(reasons["S2"], "no attempt on blender")

    def test_outcomes_in_their_order(self):
        cases = [
            (pilot(flags={(0, 1, "ontokin"): {"G4": True}}), "1."),
            (pilot(flags={(0, 1, "blender"): {"G1": True}}), "2."),
            (pilot(failures={(t, r, "blender") for t in range(3) for r in (1, 2, 3)}), "3."),
            (pilot(ratio=0.9, failures={(t, r, "blender") for t in range(4) for r in (1, 2)}), "4."),
            (pilot(ratio=10.0), "5."),
            (pilot(ratio=1.05), "6."),
            (pilot(ratio=lambda t: 1.2 if t % 2 else 1.7), "7."),
            (pilot(ratio=10.0, tasks=5), "7."),
        ]
        for rows, expected in cases:
            with self.subTest(expected=expected):
                tables = analyze.analyze(rows, "measured")
                self.assertTrue(tables["T8 outcome"]["outcome"].startswith(expected), tables["T8 outcome"]["outcome"])

    def test_practice_label_decides_no_outcome(self):
        tables = analyze.analyze(pilot(ratio=10.0), "practice")
        self.assertEqual(tables["T8 outcome"]["outcome"], "not an outcome (practice)")

    def test_practice_label_states_no_judgement(self):
        for rows in (pilot(ratio=10.0), pilot(ratio=0.1), pilot(ratio=1.05),
                     pilot(failures={(t, r, "blender") for t in range(3) for r in (1, 2, 3)})):
            tables = analyze.analyze(rows, "practice")
            text = json.dumps(tables)
            for phrase in ("more efficient", "shown inferior", "shown worse", "not shown worse", "shown non-inferior",
                           "no difference of 30", "the rule would read", '"cheaper_route": "'):
                self.assertNotIn(phrase, text.replace('"cheaper_route": "not judged', ""))
            self.assertTrue(all(t["judged"] == analyze.NOT_JUDGED for n, t in tables.items() if n.startswith("T6 ")))
            self.assertEqual(tables["T7 quality before effort"]["Q1"], analyze.NOT_JUDGED)
        measured = analyze.analyze(pilot(ratio=10.0), "measured")
        self.assertEqual(measured["T6 efficiency: counted tokens (primary)"]["judged"], "Blender/Python more efficient")

    def test_every_failed_route_of_a_variant_is_flagged_for_a_reviewer(self):
        rows = pilot(ratio=10.0, failures={(2, r, "ontokin") for r in (1, 2, 3)})
        review = analyze.analyze(rows, "measured")["T8 outcome"]["for_a_reviewer"]
        self.assertEqual(len(review), 1)
        self.assertIn("S2 / ontokin", review[0])


@unittest.skipUnless((PRACTICE / "P01-WB-P1-ontokin" / "ATTEMPT-RECORD.json").is_file(), "the practice records are absent")
class Practice(unittest.TestCase):
    def test_practice_analysis_gives_every_table_of_the_specification(self):
        ledger = json.loads((SCOPE / "evidence/LEDGER.json").read_text(encoding="utf-8"))
        rows = [analyze.attempt(PRACTICE / Path(e["output"]).name, e) for e in ledger["attempts"] if e["use"] != "measured"]
        tables = analyze.analyze(rows, "practice")
        spec = (SCOPE / "ANALYSIS-SPEC.md").read_text(encoding="utf-8")
        listed = re.findall(r"^\| `(T\d[^`]*)` \|", spec, flags=re.M)
        self.assertEqual(listed, list(tables))
        self.assertEqual(len(rows), 20)
        self.assertEqual(tables["T8 outcome"]["outcome"], "not an outcome (practice)")
        self.assertEqual(tables["T6 efficiency: counted tokens (primary)"]["judged"], analyze.NOT_JUDGED)


if __name__ == "__main__":
    unittest.main()
