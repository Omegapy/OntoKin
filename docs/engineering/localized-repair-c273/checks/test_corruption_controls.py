"""Focused tests of the corruption controls (C273 TASK-016). Fixtures are labelled test fixtures."""
from __future__ import annotations

from pathlib import Path
import sys
import unittest

CHECKS = Path(__file__).resolve().parent
sys.path.insert(0, str(CHECKS))

import corruption_controls  # noqa: E402
import fixtures  # noqa: E402

REV = "sha256:" + "b" * 64
REQUIRED = {"C01", "C02", "C03", "C04", "C05", "C06", "C07", "C08", "C09", "C10", "P01"}


class OnACorrectDelivery(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = corruption_controls.run_controls(fixtures.synthetic_glb("V2", "final"), "V2", "final", REV)

    def test_every_control_passes(self):
        self.assertTrue(self.result["baseline"]["pass"])
        self.assertEqual({c["id"] for c in self.result["controls"]}, REQUIRED)
        for control in self.result["controls"]:
            with self.subTest(control=control["id"]):
                self.assertTrue(control["controlPassed"], control)

    def test_faults_are_rejected_end_to_end_and_twins_accepted(self):
        for control in self.result["controls"]:
            if control["kind"] == "fault":
                self.assertFalse(control["faulty"]["pass"], control["id"])
                self.assertTrue(control["twin"]["pass"], control["id"])
                self.assertIn(control.get("detectedBy", "reader refusal"), ("scoring step", "reader refusal"), control["id"])

    def test_the_sign_control_changes_the_reading_but_not_the_judgment(self):
        sign = next(c for c in self.result["controls"] if c["id"] == "P01")
        self.assertIn("poses", sign["readerPartsChanged"])
        self.assertTrue(sign["altered"]["pass"])

    def test_the_turn_beyond_the_limit_is_a_rotation_failure(self):
        turn = next(c for c in self.result["controls"] if c["id"] == "C10")
        self.assertIn("POSE_ROTATION", turn["faulty"]["faultCodes"])


class OnTheBlenderProbe(unittest.TestCase):
    def test_each_fault_shows_where_the_probe_allows_and_twins_match(self):
        raw = (CHECKS / "fixtures" / "probe.glb").read_bytes()
        result = corruption_controls.run_controls(raw, "V1", "start", REV)
        self.assertFalse(result["baseline"]["pass"])
        self.assertTrue(result["allControlsPassed"], [c for c in result["controls"] if not c["controlPassed"]])
        labels = {c["id"]: c.get("detectedBy") for c in result["controls"]}
        self.assertEqual(labels["C06"], "reader refusal")
        self.assertEqual(labels["C01"], "scoring step")


if __name__ == "__main__":
    unittest.main()
