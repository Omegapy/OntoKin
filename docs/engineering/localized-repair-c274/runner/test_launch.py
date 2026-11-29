"""Focused tests of the launch command's schedule and its authorization ceiling (TASK-042, REQ-007, REQ-031)."""
from __future__ import annotations

from pathlib import Path
import sys
import unittest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import limits  # noqa: E402
import qualify_trial  # noqa: E402


class Schedule(unittest.TestCase):
    def test_the_frozen_order_has_36_attempts(self):
        rows = qualify_trial.schedule()
        self.assertEqual(len(rows), 36)
        self.assertEqual(sum(1 for r in rows if r["caseId"] in ("V1", "V2")), 24)
        self.assertEqual(sum(1 for r in rows if r["caseId"] == "N1"), 12)
        self.assertEqual({(r["routeId"], r["caseId"]) for r in rows if r["repetition"] == 1},
                         {(route, case) for route in ("ontokin", "blender_python") for case in ("V1", "V2", "N1")})


class Ceiling(unittest.TestCase):
    plan = limits.plan_in_force()

    def test_the_upper_bound_follows_the_plan_in_force(self):
        self.assertEqual(qualify_trial.upper_bound(self.plan, 36)["countedTokens"], 36 * 128000)

    def test_an_authorization_without_a_ceiling_is_refused(self):
        problems = qualify_trial.ceiling_problems({"date": "2026-11-29", "method": "cli"}, self.plan, 36)
        self.assertTrue(any("ceiling" in p for p in problems))

    def test_a_ceiling_below_the_upper_bound_is_refused(self):
        auth = {"date": "2026-11-29", "method": "cli", "ceiling": {"countedTokens": 36 * 128000 - 1}}
        self.assertTrue(any("exceeds" in p for p in qualify_trial.ceiling_problems(auth, self.plan, 36)))

    def test_another_method_is_refused(self):
        auth = {"date": "2026-11-29", "method": "api", "ceiling": {"countedTokens": 36 * 128000}}
        self.assertTrue(any("method" in p for p in qualify_trial.ceiling_problems(auth, self.plan, 36)))

    def test_a_sufficient_ceiling_passes(self):
        auth = {"date": "2026-11-29", "method": "cli", "ceiling": {"countedTokens": 36 * 128000}}
        self.assertEqual(qualify_trial.ceiling_problems(auth, self.plan, 36), [])


if __name__ == "__main__":
    unittest.main()
