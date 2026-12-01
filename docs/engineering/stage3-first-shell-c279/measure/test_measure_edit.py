"""Focused test of the counting harness (C279, TASK-009).

Runs the harness on C277's 103-part assembly. It checks that the harness restores every product
attribute it wraps, that the counted operations of a request add up over its phases, and that it
records the outcome the service gives, whether the edit is accepted or stopped at the ceiling.

    .venv/bin/python -B -m unittest docs/engineering/stage3-first-shell-c279/measure/test_measure_edit.py
"""
from __future__ import annotations

import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

spec = importlib.util.spec_from_file_location("c279_measure_edit", HERE / "measure_edit.py")
measure = importlib.util.module_from_spec(spec)
spec.loader.exec_module(measure)

ASSEMBLY = ROOT / "examples" / "authoring" / "static-assembly" / "bundle.json"


class MeasureEditTest(unittest.TestCase):
    def test_instrumentation_is_restored(self):
        from ontokin.parametric import entry
        from ontokin.parametric.service import ParametricService
        original_materialize = entry.materialize
        with tempfile.TemporaryDirectory() as tmp:
            service = ParametricService(Path(tmp) / "store.sqlite3")
            try:
                runtime = service._runtime
                with measure.instrumented(service, measure.Counter()):
                    self.assertIsNot(entry.materialize, original_materialize)
                    self.assertIn("_identity_gate", vars(service))
                self.assertIs(entry.materialize, original_materialize)
                for name in ("_identity_gate", "_export", "_make_check"):
                    self.assertNotIn(name, vars(service))
                for name in ("apply_patches", "validate_revision"):
                    self.assertNotIn(name, vars(runtime))
            finally:
                service.close()

    def test_phases_add_up_on_the_assembly(self):
        with tempfile.TemporaryDirectory() as tmp:
            results = measure.run(ASSEMBLY, "ordinary", Path(tmp))
        for case in ("edit", "instantiate"):
            steps = results[case]["steps"]
            self.assertEqual(steps[0]["status"], "succeeded")
            changed = steps[1]
            phase_ops = sum(v["operations"] for v in changed["phases"].values())
            self.assertEqual(phase_ops + changed["other"]["operations"], changed["operations_total"])
            self.assertIn("prepare", changed["phases"])
            self.assertIn("validate", changed["phases"])
            # The comparison runs only when validation succeeded; the outcome is the service's own.
            if changed["status"] == "succeeded":
                self.assertIn("comparison", changed["phases"])
                self.assertLessEqual(changed["operations_total"], 100_000)
            else:
                self.assertEqual(changed["diagnostics"][0]["code"], "OKL-E-RESOURCE")
            export = steps[-1]
            self.assertEqual(export["operation"], "export")
            self.assertEqual(export["status"], "succeeded")
            self.assertGreater(export["tessellation_units_total"], 0)
            json.dumps(results)


if __name__ == "__main__":
    unittest.main()
