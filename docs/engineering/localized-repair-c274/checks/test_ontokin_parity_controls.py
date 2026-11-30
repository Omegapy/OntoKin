"""Tests of the OntoKin route's end-to-end parity controls (TASK-029; REQ-026), through the real Agent/0.2 service."""
from __future__ import annotations

import json
import unittest

import testsupport as T
import ontokin_parity_controls as P
import reuse

_RESULT = []


def result() -> dict:
    if not _RESULT:
        _RESULT.append(P.run_controls(T.root() / "parity", reuse.REPO))
    return _RESULT[0]


class Variants(unittest.TestCase):
    def test_requests_are_fixed_from_the_frozen_start(self):
        rows = {v["name"]: v for v in P.variants()}
        self.assertEqual(sorted(rows), ["P-A1", "P-A2", "P-B1", "P-B2", "P-CLEAN", "P-D09"])
        clean = rows["P-CLEAN"]["requests"][0]["patches"][0]
        self.assertEqual((clean["start_byte"], clean["end_byte"], clean["expected_text"], clean["replacement"]),
                         (1044, 1051, "0.65[m]", "0.75[m]"))
        self.assertNotIn("digest", rows["P-B2"]["requests"][0]["entry_source"])
        self.assertEqual(rows["P-A1"]["toolCalls"][0]["name"], "edit")


class EndToEnd(unittest.TestCase):
    def test_each_fault_is_rejected_with_its_code_and_the_clean_twin_passes(self):
        r = result()
        rows = {c["id"]: c for c in r["controls"]}
        self.assertTrue(r["allPassed"], {k: v["checks"] for k, v in rows.items()})
        self.assertEqual(rows["P-CLEAN"]["row"], "valid-final-success")
        for name in ("P-A1", "P-A2"):
            self.assertIn({"code": "SEMANTIC", "detail": "retained/programRevision"}, rows[name]["faultCodes"]["c255"])
            self.assertIn("SOURCE_SIZE", rows[name]["faultCodes"]["observers"])
            self.assertTrue(rows[name]["cleanTwin"]["passed"])
        self.assertIn("OKL-E-SYNTAX", rows["P-B1"]["faultCodes"]["service"])
        self.assertIn("OKL-E-SYNTAX", rows["P-B2"]["check"])
        self.assertIsNone(rows["P-B2"]["judgment"])

    def test_the_committed_result_matches(self):
        committed = json.loads(P.RESULT.read_text())
        self.assertTrue(committed["allPassed"])
        fresh = {c["id"]: c["checks"] for c in result()["controls"]}
        self.assertEqual({c["id"]: c["checks"] for c in committed["controls"]}, fresh)
        text = P.RESULT.read_text()
        self.assertNotIn("/Volumes", text)
        self.assertNotIn("/Users", text)


if __name__ == "__main__":
    unittest.main()
