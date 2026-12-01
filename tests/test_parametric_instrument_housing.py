"""Specimen 3, the non-car object (C277, TASK-023, REQ-010)."""
from __future__ import annotations

import unittest

from specimen_support import SpecimenProject, decode, load_tool


class InstrumentHousing(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.project = SpecimenProject("instrument-housing")
        cls.data = cls.project.glb()

    @classmethod
    def tearDownClass(cls):
        cls.project.close()

    def test_it_is_no_part_of_the_car(self):
        self.assertEqual(self.project.bundle["modules"], [])
        self.assertNotIn("targets", self.project.bundle["entry"]["source"].split("scene")[0].lower().replace("car's", ""))
        card = self.project.ui.call("card")["card"].lower()
        self.assertNotIn("housing", card)

    def test_it_uses_the_same_operations_as_the_car_specimens(self):
        operations = {o["geometry"].get("operation") for o in self.project.sidecar()["objects"]} - {None}
        self.assertEqual(operations, {"loft", "revolve"})

    def test_the_shell_has_a_real_display_window_and_the_bezel_is_a_ring(self):
        document, primitive = decode(self.data)
        entry = next(o for o in document["extras"]["ontokin"]["objects"] if o["path"] == "housing.shell")
        self.assertEqual(entry["declared_kind"], "open_surface")
        names = {c["name"] for c in entry["curves"] if c["kind"] == "opening"}
        self.assertEqual(names, {"display:window-rear", "display:window-front", "display:top-right", "display:top-left"})
        bezel = next(o for o in document["extras"]["ontokin"]["objects"] if o["path"] == "housing.bezel")
        self.assertEqual(bezel["declared_kind"], "closed_solid")
        verify = load_tool("verify_parametric_glb")
        result = verify.check(*verify.read_glb(self.data))
        self.assertTrue(result["passed"], result)
        bound = load_tool("parametric_deviation_bound").judge(self.project.sidecar(), self.data)
        self.assertTrue(bound["passed"], bound)

    def test_one_dimension_is_edited_through_the_interface(self):
        project = SpecimenProject("instrument-housing")
        try:
            before = project.objects()
            result = project.edit("deeper", "housing.depth", "170[mm]")
            self.assertEqual(result["outcome"], "accepted", result)
            after = project.objects()
            self.assertNotEqual(after["housing.shell"][1], before["housing.shell"][1])
            self.assertEqual(after["housing.bezel"][0], before["housing.bezel"][0])
            self.assertAlmostEqual(project.value("housing.shell.depth"), 0.17, places=12)
        finally:
            project.close()


class OpenSurfaceSides(unittest.TestCase):
    """Review 2, M3: every region of the shell, a declared open surface, is delivered double-sided."""

    def test_the_shell_and_its_caps_are_double_sided_and_the_bezel_is_not(self):
        project = SpecimenProject("instrument-housing")
        try:
            document, _ = decode(project.glb())
        finally:
            project.close()
        sides = {}
        for node in document["nodes"]:
            if "mesh" in node:
                for primitive in document["meshes"][node["mesh"]]["primitives"]:
                    sides.setdefault(node["name"], set()).add(document["materials"][primitive["material"]]["doubleSided"])
        self.assertEqual(sides["housing.shell"], {True})
        self.assertEqual(sides["housing.bezel"], {False})


if __name__ == "__main__":
    unittest.main()
