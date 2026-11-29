"""Tests of the end-to-end tolerance boundary controls (TASK-028; REQ-025), on actual delivered bytes."""
from __future__ import annotations

from fractions import Fraction
import json
import unittest

import testsupport as T  # noqa: F401  (sets the path)
import boundary_controls as B

_RESULT = []


def result() -> dict:
    if not _RESULT:
        _RESULT.append(B.run())
    return _RESULT[0]


class BinaryValues(unittest.TestCase):
    def test_position_pair_straddles_the_limit(self):
        at, beyond = B.position_pair()
        self.assertEqual(B.f32(at), at)
        self.assertEqual(B.step(at, 1), beyond)
        self.assertLessEqual(Fraction(at), Fraction(B.POSITION))
        self.assertGreater(Fraction(beyond), Fraction(B.POSITION))

    def test_rotation_pair_straddles_the_limit_by_every_measure(self):
        at, beyond = B.rotation_pair()
        self.assertTrue(all(v <= B.ANGLE for v in B.rotation_angles(at).values()))
        self.assertTrue(all(v > B.ANGLE for v in B.rotation_angles(beyond).values()))
        w = B.unit_w(at)
        self.assertLess(abs(at * at + w * w - 1), 1.2e-7)

    def test_time_pair_straddles_the_limit(self):
        at, beyond = B.time_pair()
        self.assertEqual(Fraction(at) - 1, Fraction(8, 2 ** 23))
        self.assertEqual(Fraction(beyond) - 1, Fraction(9, 2 ** 23))
        self.assertLessEqual(at - 1.0, B.TIME)
        self.assertGreater(beyond - 1.0, B.TIME)


class EndToEnd(unittest.TestCase):
    def test_every_control_passes(self):
        r = result()
        self.assertTrue(r["allPassed"], [(c["id"], c["atLimit"]["verdict"], c["beyondLimit"]["verdict"]) for c in r["controls"]])
        self.assertEqual(sorted(c["id"] for c in r["controls"]), ["B-B1", "B-B2", "B-B3", "B-O1", "B-O2", "B-O3"])

    def test_verdicts_sides_and_fault_codes(self):
        for c in result()["controls"]:
            with self.subTest(control=c["id"]):
                self.assertEqual(c["cleanTwin"]["verdict"], "passed")
                self.assertTrue(c["atLimit"]["side"].startswith("inside"))
                self.assertTrue(c["beyondLimit"]["side"].startswith("outside"))
                self.assertEqual(c["atLimit"]["verdict"], "passed")
                if c["id"] == "B-O3":
                    self.assertEqual(c["beyondLimit"]["verdict"], "passed")
                    self.assertIn("Not applied on this route", c["finding"])
                else:
                    self.assertEqual(c["beyondLimit"]["verdict"], "failed")
                    self.assertIn(c["assertedFaultCode"], c["beyondLimit"]["faultCodes"])

    def test_the_committed_result_is_this_result(self):
        committed = json.loads(B.RESULT.read_text())
        fresh = json.loads(json.dumps(result()))
        strip = lambda r: [{k: c[k] for k in ("id", "atLimit", "beyondLimit", "cleanTwin", "passed")} for c in r["controls"]]
        self.assertEqual(strip(committed), strip(fresh))
        self.assertNotIn("/Volumes", B.RESULT.read_text())
        self.assertNotIn("/Users", B.RESULT.read_text())


if __name__ == "__main__":
    unittest.main()
