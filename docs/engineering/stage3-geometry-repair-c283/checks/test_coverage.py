"""Focused tests of the coverage matrix's evaluation, checks/coverage.py (C283, TASK-007; REQ-005, REQ-006).

    .venv/bin/python -B -m unittest discover -s docs/engineering/stage3-geometry-repair-c283/checks -p test_coverage.py -v

An absent evidence file or field, a skipped check and an inconclusive result each give no pass; only passed and
not-applicable entries let the evaluation pass.
"""
from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import coverage as C  # noqa: E402


def matrix(*entries):
    return {"schema": C.SCHEMA, "entries": [C.entry(f"e{i}", "a check", "somewhere", ("readiness",), ["REQ-006"], f, field, **x)
                                            for i, (f, field, x) in enumerate(entries)]}


class Evaluate(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)
        (self.dir / "E.json").write_text(json.dumps({
            "ok": True, "okstr": "passed", "okobj": {"result": "passed"}, "okp": {"passed": True},
            "bad": False, "badobj": {"result": "failed", "reason": "too wide"},
            "skip": "skipped", "skipobj": {"skipped": True, "reason": "no Blender"},
            "unsure": None, "unsurestr": "inconclusive", "unsureobj": {"result": "inconclusive"}, "odd": 3,
            "na": "not applicable: no glazing yet",
            "many": {"a": {"r": True}, "b": {"r": True}}, "mixed": {"a": {"r": True}, "b": {"r": "skipped"}}, "none": {},
            "inspections": {"car": {"result": "passed"}, "car.hood": {"result": "failed"},
                            "car.wheel_front_left": {"result": "passed"}}}))
        self.addCleanup(self.tmp.cleanup)

    def run_(self, *entries):
        return C.evaluate(matrix(*entries), "readiness", self.dir)

    def states(self, *fields):
        return [s["state"] for s in self.run_(*[("E.json", f, {}) for f in fields])["states"]]

    def test_passing_values(self):
        result = self.run_(*[("E.json", f, {}) for f in ("ok", "okstr", "okobj", "okp", "na", "many.*.r")])
        self.assertEqual(result["result"], "passed", result)

    def test_an_absent_file_is_missing_and_no_pass(self):
        result = self.run_(("E.json", "ok", {}), ("NONE.json", "ok", {}))
        self.assertEqual(result["states"][1]["state"], "missing")
        self.assertEqual(result["result"], "not passed")

    def test_an_absent_field_is_missing_and_no_pass(self):
        result = self.run_(("E.json", "ok", {}), ("E.json", "nowhere.deep", {}))
        self.assertEqual(result["states"][1]["state"], "missing")
        self.assertEqual(result["result"], "not passed")

    def test_a_key_that_holds_dots(self):
        # the scripted sequence records each inspected path under its own name (READINESS-SEQUENCE.json inspections)
        self.assertEqual(self.states("inspections.car", "inspections.car.hood", "inspections.car.wheel_front_left",
                                     "inspections.car.boot"), ["passed", "failed", "passed", "missing"])

    def test_a_wildcard_with_no_match_is_missing(self):
        self.assertEqual(self.states("none.*.r"), ["missing"])

    def test_a_skipped_check_gives_no_pass(self):
        self.assertEqual(self.states("skip", "skipobj"), ["skipped", "skipped"])
        self.assertEqual(self.run_(("E.json", "ok", {}), ("E.json", "skip", {}))["result"], "not passed")
        self.assertEqual(self.states("mixed.*.r"), ["skipped"])

    def test_an_inconclusive_result_gives_no_pass(self):
        self.assertEqual(self.states("unsure", "unsurestr", "unsureobj", "odd"), ["inconclusive"] * 4)
        self.assertEqual(self.run_(("E.json", "ok", {}), ("E.json", "unsureobj", {}))["result"], "not passed")

    def test_a_failure_gives_no_pass(self):
        self.assertEqual(self.states("bad", "badobj"), ["failed", "failed"])

    def test_not_applicable_needs_a_reason_and_counts_as_covered(self):
        result = self.run_(("E.json", "ok", {}), ("NONE.json", "x", {"not_applicable": "no wheels stand here"}))
        self.assertEqual(result["states"][1], {"id": "e1", "state": "not applicable", "reason": "no wheels stand here"})
        self.assertEqual(result["result"], "passed")

    def test_present_expectation(self):
        self.assertEqual([s["state"] for s in self.run_(("E.json", "odd", {"expect": "present"}),
                                                        ("E.json", "unsure", {"expect": "present"}))["states"]],
                         ["passed", "inconclusive"])

    def test_an_empty_evaluation_does_not_pass(self):
        self.assertEqual(C.evaluate({"entries": []}, "readiness", self.dir)["result"], "not passed")

    def test_unreadable_evidence_is_inconclusive(self):
        (self.dir / "BAD.json").write_text("{not json")
        self.assertEqual(self.run_(("BAD.json", "x", {}))["states"][0]["state"], "inconclusive")


class Matrix(unittest.TestCase):
    def setUp(self):
        self.built = C.build()
        self.ids = {e["id"]: e for e in self.built["entries"]}

    def test_the_committed_matrix_is_the_build(self):
        self.assertEqual(C.MATRIX.read_text(encoding="utf-8"), C.dumps(self.built))

    def test_every_entry_names_its_file_and_field(self):
        for e in self.built["entries"]:
            self.assertTrue(e["evidence"]["file"] and e["evidence"]["field"], e["id"])
            self.assertTrue(set(e["evaluations"]) <= {"readiness", "result"}, e["id"])

    def test_the_configurations_and_states(self):
        for cfg in ("start", "ex1", "ex2", "ex3", "ex4", "ex5", "crown20", "crown85", "low", "high", "crown60"):
            for row in ("CB", "CV", "T2", "RS"):
                self.assertIn(f"cfg/{cfg}/{row}", self.ids)
        for state in ("assembled", "widened", "replaced"):
            self.assertIn(f"enclosure/{state}/T2", self.ids)

    def test_partial_revisions_carry_their_part_rows(self):
        self.assertIn("not_applicable", self.ids["build/rear_bumper/GZ"])
        self.assertNotIn("not_applicable", self.ids["build/windshield/GZ"])
        self.assertIn("not_applicable", self.ids["build/rear_window/LP"])
        self.assertNotIn("not_applicable", self.ids["build/head_lamps/LP"])
        for row in ("T3", "B2"):
            self.assertIn("not_applicable", self.ids[f"build/tail_lamps/{row}"])
            self.assertNotIn("not_applicable", self.ids[f"build/wheel_front_left/{row}"])

    def test_inspections_of_the_edited_parameters(self):
        for name in ("car.wheelbase", "car.paint", "car.overall_height", "car.ground_clearance"):
            self.assertIn(f"inspect/{name}", self.ids)

    def test_destination_observations(self):
        for dest in ("blender", "web", "unreal"):
            for obs in ("extents", "identities", "material_factors", "glazing_and_lamps"):
                self.assertEqual(self.ids[f"result/destination/{dest}/{obs}"]["evaluations"], ["result"])

    def test_the_record_maps_every_unmet_line_of_t282(self):
        text = (C.SCOPE / "COVERAGE.md").read_text(encoding="utf-8")
        for req in ("004", "005", "008", "009", "012", "021", "024", "026", "027", "029", "031", "038"):
            self.assertIn(f"| T282 REQ-{req} |", text)


if __name__ == "__main__":
    unittest.main(verbosity=2)
