"""Focused tests of token_parts.py (C275 TASK-018): the partition on C274's test run and on a made-up attempt."""
from __future__ import annotations

import json
import os
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import runread as rr  # noqa: E402
import token_parts as tp  # noqa: E402
from test_tables import TEST_RUN, small_run  # noqa: E402


@unittest.skipUnless(TEST_RUN.is_dir(), "C274's test run is not beside the clone")
class TestRunParts(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.doc = tp.build(TEST_RUN)

    def test_the_parts_add_up_to_each_attempts_official_total(self):
        self.assertEqual(self.doc["crossChecks"], {"problems": [], "passed": True})
        for row in self.doc["attempts"]:
            self.assertTrue(row["complete"])
            m, e = row["measured"], row["estimate"]
            self.assertEqual(m["F0"] + e["F1"] + e["H0"] + e["H1"] + m["O"], row["officialTotal"])

    def test_byte_divisions_add_up_to_their_part(self):
        for row in self.doc["attempts"]:
            e = row["estimate"]
            self.assertAlmostEqual(sum(e["F0byBytes"].values()), row["measured"]["F0"], places=6)
            if e["F1"]:
                self.assertAlmostEqual(sum(e["F1byBytes"].values()), e["F1"], places=6)
            self.assertAlmostEqual(sum(e["H1byBytes"].values()), e["H1"], places=6)

    def test_the_reference_pack_is_located_in_the_system_text(self):
        for row in self.doc["attempts"]:
            fb = row["estimate"]["fixedBytes"]
            self.assertIsInstance(fb["referenceMaterial"], int, row["n"])
            self.assertGreater(fb["instructions"], 0)

    def test_route_totals_and_labels(self):
        for route in ("ontokin", "blender_python"):
            r = self.doc["routes"][route]
            self.assertEqual(r["attemptsWithCompleteUsage"], 18)
            self.assertAlmostEqual(sum(r["shares"].values()), 1.0, places=3)
            self.assertEqual(r["toolResponsesFirstPlusRepeated"]["kind"], "estimate (byte division of F1 and H1)")

    def test_no_host_path_is_published(self):
        text = json.dumps(self.doc)
        self.assertNotIn(str(TEST_RUN), text)
        self.assertNotIn(os.path.expanduser("~") + "/", text)


class PairedDifferenceTests(unittest.TestCase):
    """The paired differences by part (added after the results; review 2, N3), on two made-up pairs."""

    def row(self, route, case, rep, f0, tool1, out1, h0, tool2, out2, o):
        return {"routeId": route, "caseId": case, "repetition": rep, "complete": True,
                "measured": {"F0": f0, "O": o, "T": f0 + tool1 + out1 + h0 + tool2 + out2 + o},
                "estimate": {"H0": h0, "F1byBytes": {"toolResponses": tool1, "earlierOutput": out1},
                             "H1byBytes": {"toolResponses": tool2, "earlierOutput": out2}}}

    def test_ratio_of_medians_summed_share_and_per_pair_range(self):
        rows = [self.row("ontokin", "V1", 1, 100, 70, 0, 200, 30, 0, 10),   # T 410
                self.row("blender_python", "V1", 1, 90, 10, 0, 180, 0, 0, 10),   # T 290; difference T 120, tool 90
                self.row("ontokin", "V2", 1, 100, 40, 0, 200, 0, 0, 10),    # T 350
                self.row("blender_python", "V2", 1, 90, 0, 0, 180, 0, 0, 10),    # T 280; difference T 70, tool 40
                self.row("ontokin", "N1", 1, 100, 0, 0, 0, 0, 0, 10)]       # N1 is not paired
        d = tp.paired_part_differences(rows)
        self.assertEqual(d["pairs"], 2)
        self.assertEqual(d["medianDifferenceByPart"]["T"], 95.0)
        # medians of the parts: F1.tool (60+40)/2 = 50, H1.tool (30+0)/2 = 15 -> 65 / 95
        self.assertAlmostEqual(d["toolResponsesShareOfMedianDifference"], round(65 / 95, 4))
        self.assertAlmostEqual(d["toolResponsesShareOfSummedDifference"], round(130 / 190, 4))
        self.assertEqual(d["toolResponsesSharePerPair"], {"min": round(40 / 70, 4), "max": 0.75})
        self.assertIn("estimate", d["kind"])
        self.assertTrue(d["addedAfterResults"])


class PartitionTests(unittest.TestCase):
    def test_three_calls_by_hand(self):
        # in = 100, 160, 230; out = 10, 20, 30 -> T = 550; F0 = 100; F1 = 130; H0 = 200; H1 = 60; O = 60
        ins, outs = [100, 160, 230], [10, 20, 30]
        n = len(ins)
        F0, F1, H0 = ins[0], ins[-1] - ins[0], (n - 1) * ins[0]
        H1 = sum(ins[:-1]) - H0
        self.assertEqual((F0, F1, H0, H1, sum(outs)), (100, 130, 200, 60, 60))
        self.assertEqual(F0 + F1 + H0 + H1 + sum(outs), sum(ins) + sum(outs))


@unittest.skipUnless(TEST_RUN.is_dir(), "C274's test run is not beside the clone")
class MissingUsageTests(unittest.TestCase):
    def test_an_attempt_with_missing_usage_enters_no_sum(self):
        run = small_run(TEST_RUN, keep=4, missing_n=2)
        doc = tp.build(run)
        row = next(r for r in doc["attempts"] if r["n"] == 2)
        self.assertFalse(row["complete"])
        route = doc["routes"][row["routeId"]]
        self.assertEqual(route["leftOutForMissingUsage"], [2])
        self.assertEqual(route["T"], sum(r["measured"]["T"] for r in doc["attempts"] if r["routeId"] == row["routeId"] and r.get("complete")))


if __name__ == "__main__":
    unittest.main()
