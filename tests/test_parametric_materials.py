"""C277 TASK-036 (REQ-017, REQ-019): rubber, basic paint and chrome through the concise interface.

Each material is a source value of three opaque factors (base color, metallic, roughness). For
each, one factor is edited through ontokin.author/0.2 and the delivered GLB is decoded with this
test's own reader: the edited factor equals the source value under the documented conversion (a
JSON number whose binary64 value is the evaluated source value, SPECIFICATION section 8), the
other factors and the other materials are unchanged, and no texture, clearcoat or other extension
appears. A factor outside [0, 1] is refused and the accepted revision keeps its bytes.
"""
from __future__ import annotations

import hashlib
import unittest

from specimen_support import SpecimenProject, decode

FACTORS = ("baseColorFactor", "metallicFactor", "roughnessFactor")


def materials(data: bytes) -> dict:
    """Each node's region materials: {node: {region material name: pbrMetallicRoughness}}."""
    document, _ = decode(data)
    out = {}
    for node in document["nodes"]:
        if "mesh" not in node:
            continue
        for primitive in document["meshes"][node["mesh"]]["primitives"]:
            material = document["materials"][primitive["material"]]
            out.setdefault(node["name"], {})[material["name"]] = material["pbrMetallicRoughness"]
    return out


class MaterialEdits(unittest.TestCase):
    CASES = [
        # (specimen, edited path, value, node, material, factor, expected)
        ("wheel-tire", "wheel_tire.tire_roughness", "0.8", "wheel_tire.tire", "rubber", "roughnessFactor", 0.8),
        ("wheel-tire", "wheel_tire.wheel_color", "rgba(0.8, 0.82, 0.85, 1)", "wheel_tire.wheel", "chrome",
         "baseColorFactor", [0.8, 0.82, 0.85, 1.0]),
        ("curved-panel", "panel.metallic", "0.3", "panel", "paint", "metallicFactor", 0.3),
        ("instrument-housing", "housing.bezel_roughness", "0.25", "housing.bezel", "chrome", "roughnessFactor", 0.25),
        ("instrument-housing", "housing.shell_color", "rgba(0.6, 0.1, 0.1, 1)", "housing.shell", "paint",
         "baseColorFactor", [0.6, 0.1, 0.1, 1.0]),
    ]

    def test_each_material_factor_is_edited_and_delivered(self):
        by_specimen = {}
        for case in self.CASES:
            by_specimen.setdefault(case[0], []).append(case)
        seen = set()
        for name, cases in by_specimen.items():
            project = SpecimenProject(name)
            try:
                for path, value, node, material, factor, expected in (c[1:] for c in cases):
                    with self.subTest(path):
                        before = materials(project.glb())
                        geometry_before = project.objects()
                        result = project.edit("m-" + path.replace(".", "-"), path, value)
                        self.assertEqual(result["outcome"], "accepted", result)
                        after = materials(project.glb())
                        self.assertEqual(after[node][material][factor], expected)
                        for other in FACTORS:
                            if other != factor:
                                self.assertEqual(after[node][material][other], before[node][material][other])
                        for other_node, regions in after.items():
                            if other_node != node:
                                self.assertEqual(regions, before[other_node], other_node)
                        recipes = project.objects()
                        self.assertEqual({k: v[1].get("operation") for k, v in recipes.items()},
                                         {k: v[1].get("operation") for k, v in geometry_before.items()})
                        seen.add(material)
            finally:
                project.close()
        self.assertEqual(seen, {"rubber", "paint", "chrome"})

    def test_no_texture_clearcoat_or_extension_is_delivered(self):
        for name in ("wheel-tire", "curved-panel", "instrument-housing"):
            project = SpecimenProject(name)
            try:
                document, _ = decode(project.glb())
            finally:
                project.close()
            with self.subTest(name):
                self.assertNotIn("extensionsUsed", document)
                self.assertNotIn("textures", document)
                self.assertNotIn("images", document)
                for material in document["materials"]:
                    self.assertEqual(set(material["pbrMetallicRoughness"]), set(FACTORS))
                    self.assertNotIn("extensions", material)

    def test_a_factor_outside_its_range_is_refused_and_nothing_changes(self):
        project = SpecimenProject("curved-panel")
        try:
            accepted = project.ui.accepted()
            glb_before = hashlib.sha256(project.glb()).hexdigest()
            result = project.edit("bad-roughness", "panel.roughness", "1.5")
            self.assertEqual(result["outcome"], "refused", result)
            codes = [d["code"] for d in result["diagnostics"]["items"]]
            self.assertIn("OKL-E-PARAMETRIC-MATERIAL", codes)
            self.assertEqual(result["accepted_revision"], accepted)
            self.assertEqual(project.ui.accepted(), accepted)
            self.assertEqual(hashlib.sha256(project.glb()).hexdigest(), glb_before)
        finally:
            project.close()


if __name__ == "__main__":
    unittest.main()
