"""Focused tests of the case judgment (C273, contract 4.1 and 4.5). Fixtures are labelled test fixtures."""
from __future__ import annotations

import copy
from pathlib import Path
import sys
import unittest

CHECKS = Path(__file__).resolve().parent
sys.path.insert(0, str(CHECKS))

import fixtures  # noqa: E402
import glb_edit  # noqa: E402
import judge  # noqa: E402
import route_extension  # noqa: E402

CASES = {case: fixtures.synthetic_case(case) for case in ("V1", "V2", "N1")}


def judged(f, case, authority=None):
    return judge.judge_case(authority or f["authority"], f["manifest"], f["manifest_raw"], case, f["dependency"])


def with_final(case, change):
    """The case's record with the retained, candidate and rebuild GLB bytes all altered alike."""
    f = CASES[case]
    a = copy.deepcopy(f["authority"])
    raw = glb_edit.rewrite(a["retained"]["artifacts"]["assembly.glb"], change)
    for part in ("retained", "candidate", "rebuild"):
        a[part]["artifacts"] = {"assembly.glb": raw}
    return a


class CorrectCases(unittest.TestCase):
    def test_each_case_passes(self):
        for case, f in CASES.items():
            with self.subTest(case=case):
                result = judged(f, case)
                self.assertTrue(result["pass"], result["faults"][:4])
                for key in ("pass", "faults", "rows", "table", "largestErrors", "locality"):
                    self.assertIn(key, result)
                self.assertEqual(set(result["scores"]), {"start", "final", "rebuild"})
                self.assertTrue(all(r["outcome"] == "passed" for r in result["rows"] if r["part"] == "provenance"))


class JudgedFromTheRecordOnly(unittest.TestCase):
    def test_a_stale_artifact_in_the_record_fails_the_final_delivery(self):
        f = CASES["V1"]
        a = copy.deepcopy(f["authority"])
        for part in ("retained", "candidate", "rebuild"):
            a[part]["artifacts"] = dict(a["start"]["artifacts"])
        result = judged(f, "V1", a)
        self.assertFalse(result["pass"])
        self.assertFalse(result["scores"]["final"]["pass"])

    def test_a_recorded_source_revision_that_is_not_the_closures_fails_the_join(self):
        f = CASES["V1"]
        a = copy.deepcopy(f["authority"])
        a["retained"]["sourceRevision"] = "sha256:" + "0" * 64
        result = judged(f, "V1", a)
        self.assertFalse(result["pass"])
        joins = {r["check"]: r["outcome"] for r in result["rows"] if r["part"] == "provenance"}
        self.assertIn("failed", joins.values())
        self.assertIn("SOURCE_REVISION", [x.get("code") for x in result["faults"]])

    def test_a_record_without_the_glb_is_incomplete(self):
        f = CASES["V1"]
        a = copy.deepcopy(f["authority"])
        a["rebuild"]["artifacts"] = {}
        result = judged(f, "V1", a)
        self.assertFalse(result["pass"])
        self.assertIn("incomplete", [r["outcome"] for r in result["rows"] if r["part"] == "scoring"])


class LocalityGate(unittest.TestCase):
    def test_an_unrelated_change_within_c255s_tolerance_fails_the_gate(self):
        def change(doc, binary):
            doc["nodes"][glb_edit.node_by_key(doc, ["keyed-rack", "demo", "second", "fingers", "top"])]["translation"][1] += 1e-4
        result = judged(CASES["V1"], "V1", with_final("V1", change))
        self.assertTrue(result["scores"]["final"]["pass"])  # C255 and the cross-checks accept it ...
        self.assertFalse(result["locality"]["passed"])  # ... the edit's locality does not
        self.assertFalse(result["pass"])
        self.assertIn("keyed-rack/demo/second/fingers/top", result["locality"]["nodes"]["mismatched"])

    def test_an_unrelated_claim_change_within_c255s_tolerance_fails_the_gate(self):
        def change(doc, binary):
            record = doc["nodes"][glb_edit.node_by_key(doc, ["keyed-rack", "demo", "second"])]["extras"]["assembly"]
            record["parameters"]["finger_length"]["value"] = 0.6 + 1e-13
        result = judged(CASES["V1"], "V1", with_final("V1", change))
        self.assertTrue(result["scores"]["final"]["pass"])
        self.assertFalse(result["locality"]["semantic"]["passed"])
        self.assertFalse(result["pass"])

    def test_rotations_equal_up_to_sign_pass_the_gate(self):
        f = CASES["V1"]
        a = copy.deepcopy(f["authority"])
        key = ["keyed-rack", "demo", "second", "fingers", "top", "blade"]

        def identity(sign):
            def change(doc, binary):
                doc["nodes"][glb_edit.node_by_key(doc, key)]["rotation"] = [0, 0, 0, sign]
            return change
        a["start"]["artifacts"] = {"assembly.glb": glb_edit.rewrite(a["start"]["artifacts"]["assembly.glb"], identity(1))}
        final = glb_edit.rewrite(a["retained"]["artifacts"]["assembly.glb"], identity(-1))
        for part in ("retained", "candidate", "rebuild"):
            a[part]["artifacts"] = {"assembly.glb": final}
        result = judged(f, "V1", a)
        self.assertTrue(result["locality"]["passed"], result["locality"])
        self.assertTrue(result["pass"], result["faults"][:3])

    def test_an_extra_unkeyed_node_fails_the_delivery_and_the_gate(self):
        """Review M1: a 19th node with a mesh and no extras, on the actual bytes of the record's final GLB."""
        def change(doc, binary):
            doc["nodes"].append({"mesh": 0, "name": "extra-object", "translation": [0.5, 0.0, 0.0]})
            doc["nodes"][glb_edit.node_by_key(doc, ["keyed-rack", "demo", "second"])]["children"].append(len(doc["nodes"]) - 1)
        result = judged(CASES["V1"], "V1", with_final("V1", change))
        self.assertFalse(result["pass"])
        self.assertFalse(result["scores"]["final"]["pass"])
        self.assertFalse(result["scores"]["rebuild"]["pass"])
        self.assertIn("the node set", result["locality"]["nodes"]["mismatched"])

    def test_n1s_gate_is_the_byte_equality_of_retained_and_start(self):
        result = judged(CASES["N1"], "N1")
        self.assertTrue(result["locality"]["passed"])
        self.assertIn("every byte", result["locality"]["rule"])


if __name__ == "__main__":
    unittest.main()
