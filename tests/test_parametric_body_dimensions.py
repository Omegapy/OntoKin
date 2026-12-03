"""C279 TASK-020 (REQ-016): the body's named dimensions and their declared dependencies.

Drives the concise interface ``ontokin.author/0.2`` with a scripted client on the body section, whose
object ``car`` authors every design target and whose class derives the body's dimensions. Each derived
value is reported as derived, equals its expression and changes with an edit of one of its inputs.

C280 TASK-021 (REQ-018, REQ-019) runs the same tests on the corrected shell's engineering copy, whose
assembly places the three body components, and adds: the design targets are authored at RH4's starting
values, and each body component's dimension parameter equals the car's named dimension and follows its
edit (in the second form of DEC-010 the rear body's roof height follows the overall height).
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
BUNDLE = ROOT / "examples/authoring/body-section/bundle.json"
TARGETS = ROOT / "examples/authoring/design-targets/targets.ok"
TARGETS_SHA256 = "0dd8f5785fe2416250412aaeb437f1e46baec1fa62378cef159efc8af240667d"


class BodyDimensionsTest(unittest.TestCase):
    BUNDLE = BUNDLE

    @classmethod
    def setUpClass(cls):
        from ontokin.authoring.interface import AuthoringInterface
        cls._dir = tempfile.TemporaryDirectory(prefix="c279-dims-")
        base = Path(cls._dir.name)
        cls.ui = AuthoringInterface.create_project(base / "store", "dims", json.loads(cls.BUNDLE.read_text(encoding="utf-8")),
                                                   outputs=base / "out")
        cls.start = cls.ui.accepted()

    @classmethod
    def tearDownClass(cls):
        cls.ui.close()
        cls._dir.cleanup()

    def value(self, name: str, revision: str | None = None, owner: str = "car") -> dict:
        args = {"selector": {"path": f"{owner}.{name}"}, "fields": ["values"]}
        if revision:
            args["revision"] = revision
        result = self.ui.call("inspect", args)
        return result["items"][0]["values"][name]

    def test_the_targets_module_keeps_its_bytes(self):
        self.assertEqual(hashlib.sha256(TARGETS.read_bytes()).hexdigest(), TARGETS_SHA256)

    def test_the_derived_values_equal_their_expressions(self):
        expected = {
            "overall_length": 4.300, "tire_nominal_diameter": 0.6319, "tire_radius": 0.31595, "hub_height": 0.31595,
            "rear_axle_station": 0.850, "front_axle_station": 3.450, "front_wheel_offset": 0.775,
            "rear_wheel_offset": 0.775, "half_width": 0.900, "roof_height": 1.450, "underside_height": 0.140,
            "arch_radius": 0.31595 + 0.045,
        }
        for name, value in expected.items():
            with self.subTest(name=name):
                observed = self.value(name, self.start)
                self.assertEqual(observed["origin"]["category"], "derived")
                self.assertAlmostEqual(observed["value"], value, places=12)

    def test_each_derived_value_follows_an_edit_of_an_input(self):
        start = self.start
        edits = [("car.wheelbase", "2700[mm]", {"overall_length": 4.400, "front_axle_station": 3.550,
                                                 "rear_axle_station": 0.850}),
                 ("car.rim_diameter_inches", "17", {"tire_nominal_diameter": 0.6573, "tire_radius": 0.32865,
                                                     "arch_radius": 0.32865 + 0.045}),
                 ("car.overall_height", "1500[mm]", {"roof_height": 1.500}),
                 ("car.front_track", "1600[mm]", {"front_wheel_offset": 0.800, "rear_wheel_offset": 0.775})]
        revision = start
        for path, value, after in edits:
            with self.subTest(edit=path):
                result = self.ui.call("edit", {"request_id": "dims-" + path, "expected_revision": revision,
                                               "set": [{"path": path, "value": value}]})
                self.assertEqual(result["outcome"], "accepted", result)
                revision = result["edit_revision"]
                for name, expected in after.items():
                    self.assertAlmostEqual(self.value(name, revision)["value"], expected, places=12, msg=name)


class CorrectedShellDimensionsTest(BodyDimensionsTest):
    """C280 TASK-021: the corrected shell's engineering copy keeps the targets and binds its body to them."""
    BUNDLE = ROOT / "examples/authoring/corrected-shell-engineering/bundle.json"
    TARGETS = {"wheelbase": 2.600, "body_width": 1.800, "overall_height": 1.450, "front_track": 1.550,
               "rear_track": 1.550, "front_overhang": 0.850, "rear_overhang": 0.850, "ground_clearance": 0.140,
               "tire_section_width": 0.205, "tire_aspect_ratio": 0.55, "rim_diameter_inches": 16}
    # Each body component's parameters bound to the car's named dimension of the same name.
    BOUND = {"front_body": ["front_axle_station", "front_overhang", "half_width", "ground_clearance", "hub_height",
                            "arch_radius"],
             "cabin": ["rear_axle_station", "front_axle_station", "half_width", "roof_height", "ground_clearance",
                       "arch_radius"],
             "rear_body": ["rear_axle_station", "half_width", "roof_height", "ground_clearance", "hub_height",
                           "arch_radius"]}

    def test_the_design_targets_are_authored_at_the_starting_values(self):
        for name, value in self.TARGETS.items():
            with self.subTest(name=name):
                observed = self.value(name, self.start)
                self.assertNotEqual(observed["origin"]["category"], "derived")
                self.assertAlmostEqual(observed["value"], value, places=12)

    def test_the_body_components_take_the_cars_dimensions(self):
        for part, names in self.BOUND.items():
            for name in names:
                with self.subTest(part=part, name=name):
                    self.assertAlmostEqual(self.value(name, self.start, f"car.{part}")["value"],
                                           self.value(name, self.start)["value"], places=12)

    def test_the_body_follows_an_edit_of_the_wheelbase_and_of_the_height(self):
        # Edited from the starting values: the source's edits are set back to the start's first.
        result = self.ui.call("edit", {"request_id": "c280-dims", "expected_revision": self.ui.accepted(),
                                       "set": [{"path": "car.wheelbase", "value": "2700[mm]"},
                                               {"path": "car.overall_height", "value": "1500[mm]"},
                                               {"path": "car.rim_diameter_inches", "value": "16"},
                                               {"path": "car.front_track", "value": "1550[mm]"}]})
        self.assertEqual(result["outcome"], "accepted", result)
        revision = result["edit_revision"]
        self.assertAlmostEqual(self.value("overall_length", revision)["value"], 4.400, places=12)
        self.assertAlmostEqual(self.value("front_axle_station", revision, "car.front_body")["value"], 3.550, places=12)
        self.assertAlmostEqual(self.value("front_axle_station", revision, "car.cabin")["value"], 3.550, places=12)
        for part in ("cabin", "rear_body"):
            with self.subTest(part=part):
                self.assertAlmostEqual(self.value("roof_height", revision, f"car.{part}")["value"], 1.500, places=12)


if __name__ == "__main__":
    unittest.main()
