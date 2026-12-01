"""The compact car's design targets as named source parameters (C277, TASK-020, REQ-012)."""
from __future__ import annotations

import unittest

from specimen_support import SpecimenProject

T1 = lambda reference: max(1e-12, 1e-12 * abs(reference))   # tolerance T1 of C277's requirements
TARGETS = {"wheelbase": 2.6, "front_overhang": 0.85, "rear_overhang": 0.85, "body_width": 1.8, "overall_height": 1.45,
           "front_track": 1.55, "rear_track": 1.55, "ground_clearance": 0.14, "tire_section_width": 0.205,
           "tire_aspect_ratio": 0.55, "rim_diameter_inches": 16}


def nominal(rim_inches, width, aspect):
    return rim_inches * 0.0254 + 2 * width * aspect


class DesignTargets(unittest.TestCase):
    def setUp(self):
        self.project = SpecimenProject("design-targets")

    def tearDown(self):
        self.project.close()

    def test_the_eight_targets_are_named_parameters_with_units(self):
        for name, expected in TARGETS.items():
            with self.subTest(name):
                self.assertAlmostEqual(self.project.value(f"targets.{name}"), expected, delta=T1(expected))

    def test_the_declared_dependencies_evaluate_from_their_inputs(self):
        self.assertAlmostEqual(self.project.value("targets.tire_nominal_diameter"), 0.6319, delta=T1(0.6319))
        self.assertAlmostEqual(self.project.value("targets.overall_length"), 4.3, delta=T1(4.3))
        self.assertAlmostEqual(self.project.value("targets.rim_diameter"), 0.4064, delta=T1(0.4064))

    def test_an_edit_of_each_input_changes_its_dependent_value(self):
        rim, width, aspect = 16, 0.205, 0.55
        for path, value, update in (("rim_diameter_inches", "17", lambda: (17, width, aspect)),
                                    ("tire_section_width", "215[mm]", lambda: (17, 0.215, aspect)),
                                    ("tire_aspect_ratio", "0.5", lambda: (17, 0.215, 0.5))):
            with self.subTest(path):
                result = self.project.edit("e-" + path, f"targets.{path}", value)
                self.assertEqual(result["outcome"], "accepted", result)
                rim, width, aspect = update()
                expected = nominal(rim, width, aspect)
                self.assertAlmostEqual(self.project.value("targets.tire_nominal_diameter"), expected, delta=1e-12)
        result = self.project.edit("e-wheelbase", "targets.wheelbase", "2700[mm]")
        self.assertEqual(result["outcome"], "accepted")
        self.assertAlmostEqual(self.project.value("targets.overall_length"), 4.4, delta=1e-12)

    def test_a_derived_value_has_no_authored_literal(self):
        for path in ("tire_nominal_diameter", "overall_length"):
            with self.subTest(path):
                result = self.project.edit("e-" + path, f"targets.{path}", "1[m]")
                self.assertEqual((result["outcome"], result["reason"]), ("refused", "not_editable"))


if __name__ == "__main__":
    unittest.main()
