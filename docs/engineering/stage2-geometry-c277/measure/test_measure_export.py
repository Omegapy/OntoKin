"""Focused tests of the export phase-timing harness (C277, TASK-012).

Run from the repository root:

    .venv/bin/python -B -m unittest docs/engineering/stage2-geometry-c277/measure/test_measure_export.py
"""
from __future__ import annotations

import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
SMALL = ROOT / "examples/authoring/second-object/bundle.json"
STATED_DIFFERENCE = 0.05   # the phases account for the measured total within 5 %


def load():
    spec = importlib.util.spec_from_file_location("measure_export", HERE / "measure_export.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class PhaseTimes(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.harness = load()
        cls.timers = cls.harness.Timers()
        cls.result = cls.harness.run_direct(json.loads(SMALL.read_text(encoding="utf-8")), cls.timers)
        cls.phases = cls.harness.phase_record(cls.timers, cls.result["total_s"])

    def test_phases_add_up_to_the_measured_total_within_the_stated_difference(self):
        measured = sum(p["seconds"] for name, p in self.phases.items() if name != "other" and "seconds" in p)
        self.assertGreater(self.result["total_s"], 0)
        self.assertLessEqual(abs(self.result["total_s"] - measured) / self.result["total_s"], STATED_DIFFERENCE,
                             self.phases)

    def test_each_expected_phase_is_present_and_render_is_absent(self):
        for phase in ("compile_evaluate", "tessellate", "sample_motion", "encode", "validate"):
            self.assertIn("seconds", self.phases[phase], phase)
        self.assertEqual(self.phases["render"], {"status": "absent"})

    def test_timers_leave_the_product_functions_as_they_were(self):
        from ontokin import gltf, program_runtime, scene
        before = (program_runtime.compile_program, scene.sampled_states, gltf._encode, gltf._validate_export)
        with self.harness.installed(self.harness.Timers()):
            self.assertIsNot(program_runtime.compile_program, before[0])
        after = (program_runtime.compile_program, scene.sampled_states, gltf._encode, gltf._validate_export)
        self.assertEqual(before, after)

    def test_timed_export_gives_the_same_bytes_as_an_untimed_one(self):
        plain = self.harness.run_direct(json.loads(SMALL.read_text(encoding="utf-8")), None)
        self.assertEqual(plain["glb_sha256"], self.result["glb_sha256"])

    def test_output_inside_the_checkout_is_refused(self):
        with tempfile.TemporaryDirectory(dir=ROOT / "docs") as inside:
            self.assertEqual(self.harness.main(["--bundle", str(SMALL), "--output-dir", str(Path(inside) / "x")]), 2)


if __name__ == "__main__":
    unittest.main()
