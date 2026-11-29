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
REQUIRED = {"C01", "C02", "C03", "C04", "C05", "C06", "C07", "C08", "C09", "C10", "C11", "C12", "C13", "C14", "C15",
            "C16", "C17", "C18", "P01"}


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

    def test_each_control_raises_its_intended_fault_code(self):
        """Review addendum: a control passes only when its intended code is among the faults it raises."""
        for control in self.result["controls"]:
            with self.subTest(control=control["id"]):
                self.assertTrue(control["intendedCodeRaised"], control)
        by_id = {c["id"]: c for c in self.result["controls"]}
        self.assertIn("RAW_REFLECTION", by_id["C18"]["faulty"]["faultCodes"])
        self.assertEqual(by_id["P01"]["altered"]["faultCodes"], [])
        for cid, codes in (("C11", {"NODE_COUNT", "NODE_UNKEYED"}), ("C12", {"NODE_COUNT", "NODE_UNKEYED", "SCENE_ROOTS"}),
                           ("C16", {"INPUT_TIMES"}), ("C17", {"ROTATION_NORM"}), ("C14", {"IDENTITY_SET"})):
            self.assertTrue(codes <= set(by_id[cid]["faulty"]["faultCodes"]), cid)

    def test_a_missing_intended_code_fails_the_control(self):
        import glb_edit
        original = corruption_controls._edits

        def wrong(document, binary):
            edits = original(document, binary)
            for edit in edits:
                if edit["id"] == "C03":
                    edit["codes"] = [{"RAW_REFLECTION"}]
            return edits
        corruption_controls._edits = wrong
        try:
            result = corruption_controls.run_controls(fixtures.synthetic_glb("V2", "final"), "V2", "final", REV)
        finally:
            corruption_controls._edits = original
        c03 = next(c for c in result["controls"] if c["id"] == "C03")
        self.assertFalse(c03["controlPassed"])
        self.assertFalse(result["allControlsPassed"])

    def test_each_fault_shows_its_expected_rows(self):
        for control in self.result["controls"]:
            if control["kind"] == "fault" and control["id"] != "C09":
                self.assertTrue(control["expectedShown"], control["id"])

    def test_identity_controls(self):
        """Review M2: extra, missing, renamed and new identities, on actual bytes, each with its clean twin."""
        by_id = {c["id"]: c for c in self.result["controls"]}
        new_rows = {cid: [p for p, _, _ in by_id[cid]["newFailures"]] for cid in ("C11", "C12", "C13", "C14", "C15")}
        for cid in ("C11", "C12"):
            self.assertTrue(any("every node carries its object record" in p for p in new_rows[cid]), cid)
        self.assertTrue(any("root nodes are exactly the two racks" in p for p in new_rows["C12"]))
        for cid in ("C13", "C15"):
            self.assertTrue(any("exactly 18 nodes" in p for p in new_rows[cid]), cid)
        for cid in ("C13", "C14", "C15"):
            self.assertIn("IDENTITY_SET", by_id[cid]["faulty"]["faultCodes"], cid)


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
