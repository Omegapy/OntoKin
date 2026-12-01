"""Focused tests of compare_driver.py (C277, TASK-032).

    .venv/bin/python -B -m unittest docs/engineering/stage2-geometry-c277/checks/test_compare_driver.py
"""
from __future__ import annotations

import importlib.util
from pathlib import Path
import unittest

HERE = Path(__file__).resolve().parent


def load():
    spec = importlib.util.spec_from_file_location("compare_driver", HERE / "compare_driver.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


LOG = """\
test_a (m.C.test_a) ... ok
test_b (m.C.test_b) ... FAIL
test_c (m.C.test_c) ... skipped 'no node'
"""


class CompareDriver(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tool = load()

    def test_unit_lines_are_read_with_kind_and_reason(self):
        self.assertEqual(self.tool.unit_not_passing(LOG),
                         {"m.C.test_b": {"kind": "FAIL"}, "m.C.test_c": {"kind": "skipped", "reason": "'no node'"}})

    def test_a_known_failure_is_baseline_and_a_new_one_or_a_changed_skip_reason_is_not(self):
        base = self.tool.unit_not_passing(LOG)
        same = self.tool.classify_unit(base, dict(base))
        self.assertEqual(set(same["known_baseline"]), {"m.C.test_b", "m.C.test_c"})
        self.assertEqual(same["new_or_worsened"], {})
        worse = dict(base, **{"m.C.test_a": {"kind": "ERROR"}, "m.C.test_c": {"kind": "skipped", "reason": "'other'"}})
        result = self.tool.classify_unit(base, worse)
        self.assertEqual(set(result["new_or_worsened"]), {"m.C.test_a", "m.C.test_c"})

    def test_volatile_fields_are_masked_and_identity_is_reported(self):
        base = {"generated_at_utc": "t1", "implementation": {"source_code_sha256": "a"},
                "cases": [{"elapsed_seconds": 1.0, "run_id": "r1", "answer": 3}]}
        candidate = {"generated_at_utc": "t2", "implementation": {"source_code_sha256": "b"},
                     "cases": [{"elapsed_seconds": 2.0, "run_id": "r2", "answer": 3}]}
        result = self.tool.compare_report(base, candidate, set())
        self.assertTrue(result["same_answers"])
        self.assertIn("/implementation", result["identity_fields"])

    def test_an_answer_that_differs_fails_with_its_path(self):
        result = self.tool.compare_report({"cases": [{"answer": 3}]}, {"cases": [{"answer": 4}]}, set())
        self.assertFalse(result["same_answers"])
        self.assertEqual(result["answer_differences"][0]["path"], "/cases[0]/answer")

    def test_an_evidence_file_may_differ_only_when_the_revisions_changed_it(self):
        base = {"evidence_files": [{"path": "x.py", "sha256": "1"}], "evidence_inventory_sha256": "i1"}
        candidate = {"evidence_files": [{"path": "x.py", "sha256": "2"}], "evidence_inventory_sha256": "i2"}
        self.assertTrue(self.tool.compare_report(base, candidate, {"x.py"})["same_answers"])
        self.assertFalse(self.tool.compare_report(base, candidate, set())["same_answers"])
        unchanged_digest = dict(candidate, evidence_inventory_sha256="i1")
        self.assertFalse(self.tool.compare_report(base, unchanged_digest, {"x.py"})["same_answers"])
        without_digest = ({"evidence_files": base["evidence_files"]}, {"evidence_files": candidate["evidence_files"]})
        self.assertTrue(self.tool.compare_report(*without_digest, {"x.py"})["same_answers"])


if __name__ == "__main__":
    unittest.main()
