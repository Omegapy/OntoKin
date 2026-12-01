"""Specimen 1, the wheel and the tire (C277, TASK-021, REQ-008, REQ-012, REQ-014, REQ-015)."""
from __future__ import annotations

import hashlib
import json
import unittest

from specimen_support import ROOT, SpecimenProject, decode, load_tool, radial

TIRE, WHEEL = "wheel_tire.tire", "wheel_tire.wheel"


class WheelAndTire(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.project = SpecimenProject("wheel-tire")

    @classmethod
    def tearDownClass(cls):
        cls.project.close()

    def test_the_bundle_is_the_committed_source(self):
        bundles = load_tool_bundles()
        self.assertEqual(bundles.main(["--check"]), 0)

    def test_two_components_with_their_own_identities_and_the_axle_frame(self):
        tire, wheel = self.project.identity(TIRE), self.project.identity(WHEEL)
        self.assertNotEqual(tire["element_id"], wheel["element_id"])
        for path in ("outer_radius", "inner_radius", "section_width", "sidewall_bulge"):
            self.assertIsNotNone(self.project.value(f"{TIRE}.{path}"), path)
        for path in ("rim_radius", "rim_width", "flange_height", "dish_depth"):
            self.assertIsNotNone(self.project.value(f"{WHEEL}.{path}"), path)
        site = self.project.ui.call("inspect", {"selector": {"path": "wheel_tire.axle"}, "fields": ["identity", "values"],
                                                "limit": 1})
        self.assertEqual(site["total"], 1, site)

    def test_nominal_diameter_is_631_9_mm(self):
        nominal = self.project.value("wheel_tire.tire_nominal_diameter")
        self.assertAlmostEqual(nominal, 0.6319, delta=max(1e-12, 1e-12 * 0.6319))
        self.assertAlmostEqual(self.project.value(f"{TIRE}.outer_radius") * 2, 0.6319, delta=1e-12)

    def test_both_rings_have_a_real_inner_opening_and_pass_the_independent_checkers(self):
        data = self.project.glb()
        document, primitive = decode(data)
        positions, _ = primitive(TIRE, "tire")
        self.assertGreaterEqual(min(radial(p) for p in positions), 0.2032 - 1e-6)
        positions, _ = primitive(WHEEL, "wheel")
        self.assertGreaterEqual(min(radial(p) for p in positions), 0.030 - 1e-6)
        verify = load_tool("verify_parametric_glb")
        result = verify.check(*verify.read_glb(data))
        self.assertTrue(result["passed"], result)
        bound = load_tool("parametric_deviation_bound").judge(self.project.sidecar(), data)
        self.assertTrue(bound["passed"], bound)
        for row in bound["regions"]:
            self.assertLessEqual(row["bound_m"], 0.001)
            self.assertLessEqual(row["observed_max_m"], row["bound_m"])



class ComponentEdits(unittest.TestCase):
    """Edits run on their own project, so that the other tests read the committed source."""

    @classmethod
    def setUpClass(cls):
        cls.project = SpecimenProject("wheel-tire")

    @classmethod
    def tearDownClass(cls):
        cls.project.close()

    def test_each_component_edit_leaves_the_other_component_unchanged(self):
        cases = [("tire radius", "wheel_tire.tire_aspect_ratio", "0.5", TIRE, WHEEL),
                 ("tire width", "wheel_tire.tire_section_width", "215[mm]", TIRE, WHEEL),
                 ("tire profile", "wheel_tire.sidewall_bulge", "0.5", TIRE, WHEEL),
                 ("wheel radius", "wheel_tire.flange_height", "14[mm]", WHEEL, TIRE),
                 ("wheel width", "wheel_tire.rim_width", "170[mm]", WHEEL, TIRE),
                 ("wheel profile", "wheel_tire.dish_depth", "22[mm]", WHEEL, TIRE)]
        for label, path, value, changed, sibling in cases:
            with self.subTest(label):
                before = self.project.objects()
                glb_before = hashlib.sha256(self.project.glb()).hexdigest()
                result = self.project.edit("e-" + label.replace(" ", "-"), path, value)
                self.assertEqual(result["outcome"], "accepted", result)
                after = self.project.objects()
                self.assertEqual(after[sibling], before[sibling])
                self.assertEqual(after[changed][0], before[changed][0])
                self.assertNotEqual(after[changed][1], before[changed][1])
                self.assertNotEqual(hashlib.sha256(self.project.glb()).hexdigest(), glb_before)


def load_tool_bundles():
    import importlib.util
    spec = importlib.util.spec_from_file_location(
        "bundles", ROOT / "docs/engineering/stage2-geometry-c277/specimens/bundles.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


if __name__ == "__main__":
    unittest.main()
