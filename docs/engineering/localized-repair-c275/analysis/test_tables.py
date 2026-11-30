"""Focused tests of tables.py on C274's test run with the fake provider (C275 TASK-018).

The fake provider's usage figures are scripted, so these tests show that the script reads the records' form
correctly and reproduces the official counts, not what a model consumes.
"""
from __future__ import annotations

import json
import os
from pathlib import Path
import shutil
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import runread as rr  # noqa: E402
import tables  # noqa: E402

TEST_RUN = rr.ROOT.parent.parent / "OntoKin-local" / "c274" / "schedule" / "run-baca68bb" if rr.ROOT.parent.name == "OntoKin-worktrees" \
    else rr.ROOT.parent / "OntoKin-local" / "c274" / "schedule" / "run-baca68bb"


def small_run(source: Path, keep: int, missing_n: int | None) -> Path:
    """A copy of KEEP attempts of SOURCE; with MISSING_N, that attempt's first call loses its input figure."""
    target = Path(tempfile.mkdtemp(prefix="c275-tables-")) / "run"
    target.mkdir()
    results = rr.load_json(source / "results.json")
    attempts = sorted(results["attempts"], key=lambda a: a["n"])[:keep]
    results["attempts"] = attempts
    state = rr.load_json(source / "run-state.json")
    state["slots"] = [s for s in state["slots"] if s["n"] <= keep]
    for a in attempts:
        shutil.copytree(source / "attempts" / a["opaqueId"], target / "attempts" / a["opaqueId"],
                        ignore=shutil.ignore_patterns("store", "workspace", "scratch"))
        if a["n"] == missing_n:
            a["tokens"] = "missing"
            log = target / "attempts" / a["opaqueId"] / "attempt.jsonl"
            lines = [json.loads(l) for l in log.read_text().splitlines()]
            first = next(e for e in lines if e["kind"] == "model-response")
            first["body"]["usage"]["input"] = None
            log.write_text("".join(json.dumps(e) + "\n" for e in lines))
    (target / "results.json").write_text(json.dumps(results))
    (target / "run-state.json").write_text(json.dumps(state))
    shutil.copy(source / "preflight.json", target / "preflight.json")
    return target


@unittest.skipUnless(TEST_RUN.is_dir(), "C274's test run is not beside the clone")
class TestRunTables(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.before = sorted((str(p), p.lstat().st_mtime_ns) for p in (TEST_RUN / "attempts").rglob("*"))
        cls.slots, cls.summary = tables.build(TEST_RUN, [], tables.frozen_schedule())
        cls.results = rr.load_json(TEST_RUN / "results.json")

    def test_cross_checks_pass_and_every_slot_is_listed_in_the_frozen_order(self):
        self.assertEqual(self.summary["crossChecks"], {"problems": [], "passed": True})
        self.assertEqual(len(self.slots["slots"]), 36)
        self.assertEqual([s["n"] for s in self.slots["slots"]], list(range(1, 37)))

    def test_the_official_counts_are_reproduced(self):
        p = self.results["summary"]["primary"]
        self.assertEqual(self.summary["T3"], p["primaryEndpoint"])
        self.assertEqual(self.summary["T2"]["primary"], p["perRouteAndCase"])
        for route in ("ontokin", "blender_python"):
            started = [s for s in self.slots["slots"] if s["routeId"] == route and s["caseId"] != "N1"]
            self.assertEqual(sum(1 for s in started if s["state"] == "passed"), p["primaryEndpoint"][route]["successes"])

    def test_counted_totals_equal_the_official_ones(self):
        official = {a["n"]: a["tokens"] for a in self.results["attempts"]}
        for s in self.slots["slots"]:
            self.assertEqual(s["tokens"]["countedTotal"], official[s["n"]])
            self.assertEqual(s["tokens"]["input"] + s["tokens"]["output"], official[s["n"]])

    def test_the_paired_table_and_median_ratio_are_the_official_ones(self):
        p = self.results["summary"]["primary"]
        self.assertEqual(self.summary["T5"]["rows"], p["pairedTable"]["rows"])
        self.assertEqual(self.summary["T8"]["official"], p["jointSuccessTokenRatio"])
        self.assertAlmostEqual(self.summary["T8"]["medianRatioRecomputed"], p["jointSuccessTokenRatio"]["median"])

    def test_n1_has_its_own_denominator(self):
        self.assertEqual(self.summary["T6"]["denominator"], {"ontokin": 6, "blender_python": 6})
        self.assertEqual(len(self.summary["T6"]["rows"]), 12)

    def test_statements_and_no_interval(self):
        self.assertIsNone(self.summary["populationInterval"])
        self.assertIn("Blender route the thread can build", self.summary["T4"]["note"])
        self.assertIn("decide nothing about investment", self.summary["T8"]["note"])

    def test_nothing_in_the_run_directory_changes_and_no_host_path_is_published(self):
        self.assertEqual(self.before, sorted((str(p), p.lstat().st_mtime_ns) for p in (TEST_RUN / "attempts").rglob("*")))
        text = json.dumps([self.slots, self.summary])
        self.assertNotIn(str(TEST_RUN), text)
        self.assertNotIn(os.path.expanduser("~") + "/", text)


@unittest.skipUnless(TEST_RUN.is_dir(), "C274's test run is not beside the clone")
class MissingUsageTests(unittest.TestCase):
    def test_a_missing_figure_is_shown_as_missing_and_enters_no_sum(self):
        run = small_run(TEST_RUN, keep=4, missing_n=2)
        slots, summary = tables.build(run, [], None)
        row = next(s for s in slots["slots"] if s["n"] == 2)
        self.assertEqual(row["tokens"]["countedTotal"], "missing")
        self.assertEqual(row["tokens"]["input"], "missing")
        route = summary["routeTotals"][row["routeId"]]["all"]
        self.assertEqual(route["missing"], 1)
        others = [s["tokens"]["countedTotal"] for s in slots["slots"] if s["routeId"] == row["routeId"] and s["n"] != 2 and s.get("opaqueId")]
        self.assertEqual(route["countedTotal"], sum(others))


if __name__ == "__main__":
    unittest.main()
