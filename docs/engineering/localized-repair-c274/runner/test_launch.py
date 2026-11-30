"""Focused tests of the launch command's schedule and its authorization ceiling (TASK-042, REQ-007, REQ-031)."""
from __future__ import annotations

from pathlib import Path
import sys
import unittest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import argparse  # noqa: E402
import json  # noqa: E402
import os  # noqa: E402
from unittest import mock  # noqa: E402

import limits  # noqa: E402
import qualify_trial  # noqa: E402
from test_runner import tmpdir  # noqa: E402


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

    BOUND = 36 * (128000 + 128000 + 24 * (12000 + 100) + 8000)

    def test_the_upper_bound_follows_the_plan_in_force(self):
        bound = qualify_trial.upper_bound(self.plan, 36)
        self.assertEqual(bound["countedTokens"], self.BOUND)
        self.assertEqual(bound["outputTokens"], 36 * 16000)

    def test_an_authorization_without_a_ceiling_is_refused(self):
        problems = qualify_trial.ceiling_problems({"date": "2026-11-29", "method": "cli"}, self.plan, 36)
        self.assertTrue(any("ceiling" in p for p in problems))

    def test_a_ceiling_below_the_upper_bound_is_refused(self):
        auth = {"date": "2026-11-29", "method": "cli", "ceiling": {"countedTokens": self.BOUND - 1}}
        self.assertTrue(any("exceeds" in p for p in qualify_trial.ceiling_problems(auth, self.plan, 36)))

    def test_another_method_is_refused(self):
        auth = {"date": "2026-11-29", "method": "api", "ceiling": {"countedTokens": self.BOUND}}
        self.assertTrue(any("method" in p for p in qualify_trial.ceiling_problems(auth, self.plan, 36)))

    def test_a_sufficient_ceiling_passes(self):
        auth = {"date": "2026-11-29", "method": "cli", "ceiling": {"countedTokens": self.BOUND}}
        self.assertEqual(qualify_trial.ceiling_problems(auth, self.plan, 36), [])


class Interrupted(unittest.TestCase):
    """A run stopped at its third attempt is reconciled, or continued, by command (review 1, M6)."""
    SLOTS = qualify_trial.schedule()[:4]

    def _patches(self, interrupt_at=None):
        calls = {"n": 0}
        real = qualify_trial.frozen_edit_script

        def script(route, case):
            calls["n"] += 1
            return [{"raise": KeyboardInterrupt()}] if calls["n"] == interrupt_at else real(route, case)
        canned = {"problems": [], "checks": [{"check": "stubbed in this test", "state": "not_run", "problems": []}],
                  "measured": {"tools": {}}, "boundaryPassed": True}
        return [mock.patch.object(qualify_trial, "schedule", lambda *a: [dict(s) for s in self.SLOTS]),
                mock.patch.object(qualify_trial, "frozen_edit_script", script),
                mock.patch.object(qualify_trial, "preflight", lambda *a: dict(canned))]

    def _interrupted_run(self):
        base = tmpdir()
        admission = base / "admission.json"
        admission.write_text("{}")
        args = argparse.Namespace(admission=str(admission), provider="fake", out=str(base / "run"))
        patches = self._patches(interrupt_at=3)
        for p in patches:
            p.start()
        try:
            with self.assertRaises(KeyboardInterrupt):
                qualify_trial.run(args)
        finally:
            for p in patches:
                p.stop()
        state = json.loads((base / "run" / "run-state.json").read_bytes())
        self.assertEqual([s["state"] for s in state["slots"]], ["finished", "finished", "started", None])
        return base, args

    def test_reconcile_closes_the_run_with_the_rest_not_run(self):
        base, args = self._interrupted_run()
        with self._patches()[2]:
            self.assertEqual(qualify_trial.reconcile_run(argparse.Namespace(out=args.out)), 0)
        results = json.loads((base / "run" / "results.json").read_bytes())
        self.assertEqual(len(results["attempts"]), 3)
        self.assertEqual([r["n"] for r in results["notRun"]], [4])
        self.assertFalse(results["complete"])
        third = next(r for r in results["attempts"] if r["n"] == 3)
        self.assertEqual(third["terminal"], "interrupted")
        self.assertEqual(third["row"], "incident-after-start")

    def test_continue_runs_the_remaining_slot_and_keeps_the_interrupted_one(self):
        base, args = self._interrupted_run()
        patches = self._patches()
        for p in patches:
            p.start()
        try:
            self.assertEqual(qualify_trial.continue_run(args), 0)
        finally:
            for p in patches:
                p.stop()
        results = json.loads((base / "run" / "results.json").read_bytes())
        self.assertTrue(results["complete"])
        self.assertEqual(sorted(r["n"] for r in results["attempts"]), [1, 2, 3, 4])
        self.assertEqual(next(r for r in results["attempts"] if r["n"] == 3)["terminal"], "interrupted")
        self.assertEqual(next(r for r in results["attempts"] if r["n"] == 4)["state"], "passed")

    def test_an_interruption_during_setup_frees_the_slot(self):
        """Review 2, M7: interrupted before its attempt-start entry, the attempt never started; continue runs the slot."""
        import tools_blender
        import tools_ontokin
        base = tmpdir()
        admission = base / "admission.json"
        admission.write_text("{}")
        args = argparse.Namespace(admission=str(admission), provider="fake", out=str(base / "run"))
        calls = {"n": 0}
        originals = {cls: cls.setup for cls in (tools_ontokin.OntoKinTools, tools_blender.BlenderTools)}

        def setup_for(cls):
            def setup(self):
                calls["n"] += 1
                if calls["n"] == 3:
                    raise KeyboardInterrupt()
                return originals[cls](self)
            return setup
        patches = self._patches() + [mock.patch.object(cls, "setup", setup_for(cls)) for cls in originals]
        for p in patches:
            p.start()
        try:
            with self.assertRaises(KeyboardInterrupt):
                qualify_trial.run(args)
        finally:
            for p in patches:
                p.stop()
        patches = self._patches()
        for p in patches:
            p.start()
        try:
            self.assertEqual(qualify_trial.continue_run(args), 0)
        finally:
            for p in patches:
                p.stop()
        results = json.loads((base / "run" / "results.json").read_bytes())
        self.assertTrue(results["complete"])
        self.assertEqual(sorted(r["n"] for r in results["attempts"]), [1, 2, 3, 4])
        self.assertEqual([a["n"] for a in results["abandonedBeforeStart"]], [3])
        self.assertTrue(all(r["state"] == "passed" for r in results["attempts"]))


class RelativeOutput(unittest.TestCase):
    def test_the_access_boundary_runs_with_a_relative_path(self):
        import access_boundary
        base = tmpdir()
        cwd = os.getcwd()
        os.chdir(base)
        try:
            result = access_boundary.run(Path("relative-boundary"))
        finally:
            os.chdir(cwd)
        self.assertTrue(result["passed"])


if __name__ == "__main__":
    unittest.main()
