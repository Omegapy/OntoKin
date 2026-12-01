"""C279 TASK-020 (REQ-016): the body's named dimensions and their declared dependencies.

Drives the concise interface ``ontokin.author/0.2`` with a scripted client on the body section, whose
object ``car`` authors every design target and whose class derives the body's dimensions. Each derived
value is reported as derived, equals its expression and changes with an edit of one of its inputs.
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
    @classmethod
    def setUpClass(cls):
        from ontokin.authoring.interface import AuthoringInterface
        cls._dir = tempfile.TemporaryDirectory(prefix="c279-dims-")
        base = Path(cls._dir.name)
        cls.ui = AuthoringInterface.create_project(base / "store", "dims", json.loads(BUNDLE.read_text(encoding="utf-8")),
                                                   outputs=base / "out")
        cls.start = cls.ui.accepted()

    @classmethod
    def tearDownClass(cls):
        cls.ui.close()
        cls._dir.cleanup()

    def value(self, name: str, revision: str | None = None) -> dict:
        args = {"selector": {"path": f"car.{name}"}, "fields": ["values"]}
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


if __name__ == "__main__":
    unittest.main()
