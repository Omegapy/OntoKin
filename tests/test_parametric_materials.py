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
import json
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


class ExteriorSubset(unittest.TestCase):
    """C282 TASK-015 (REQ-007): the documented subset, the help topic, the swatch set and the exterior agree.

    The subset is stated here once more, independently of the generators, as the parametric specification's
    section 11 and the help topic ``materials`` give it: name, base color, metallic, roughness.
    """

    SUBSET = {
        "paint": ((0.1, 0.22, 0.42, 1.0), 0.0, 0.35),
        "glass": ((0.04, 0.06, 0.08, 1.0), 0.0, 0.05),
        "lamp-clear": ((0.92, 0.92, 0.86, 1.0), 0.0, 0.1),
        "lamp-red": ((0.7, 0.05, 0.04, 1.0), 0.0, 0.15),
        "rubber": ((0.05, 0.05, 0.05, 1.0), 0.0, 0.9),
        "chrome": ((0.9, 0.9, 0.92, 1.0), 1.0, 0.15),
    }
    HELP = {
        "paint": "paint (the project's paint color; 0, 0.35)",
        "glass": "glass (rgba(0.04, 0.06, 0.08, 1); 0, 0.05",
        "lamp-clear": "lamp-clear (rgba(0.92, 0.92, 0.86, 1); 0, 0.1)",
        "lamp-red": "lamp-red (rgba(0.7, 0.05, 0.04, 1); 0, 0.15)",
        "rubber": "rubber (rgba(0.05, 0.05, 0.05, 1); 0, 0.9)",
        "chrome": "chrome (rgba(0.9, 0.9, 0.92, 1); 1, 0.15)",
    }

    def test_the_help_lists_every_material_with_its_factors(self):
        from ontokin.authoring import registry
        text = " ".join(registry.help_text("materials").split())
        for name, entry in self.HELP.items():
            with self.subTest(name):
                self.assertIn(entry, text)

    def test_each_swatch_delivers_its_materials_factors(self):
        project = SpecimenProject("exterior-material-set")
        try:
            delivered = materials(project.glb())
            document, _ = decode(project.glb())
        finally:
            project.close()
        self.assertEqual(set(delivered), {name.replace("-", "_") for name in self.SUBSET})
        for name, (color, metallic, roughness) in self.SUBSET.items():
            with self.subTest(name):
                regions = delivered[name.replace("-", "_")]
                self.assertEqual(set(regions), {name})
                self.assertEqual(regions[name], {"baseColorFactor": list(color), "metallicFactor": metallic,
                                                 "roughnessFactor": roughness})
        self.assertNotIn("extensionsUsed", document)
        self.assertNotIn("textures", document)

    def test_the_exterior_and_the_enclosure_name_only_the_subset(self):
        import re
        from specimen_support import EXAMPLES
        sources = {name: json.loads((EXAMPLES / name / "bundle.json").read_text(encoding="utf-8"))
                   for name in ("static-exterior", "static-exterior-engineering", "instrument-enclosure")}
        for name, bundle in sources.items():
            texts = [bundle["entry"]["source"]] + [m["source"] for m in bundle["modules"]
                                                   if m["package_id"] == "ontokin.wheel-tire-components"]
            named = {m for text in texts for m in re.findall(r'material\("([^"]+)"', text)}
            with self.subTest(name):
                self.assertTrue(named, name)
                self.assertLessEqual(named, set(self.SUBSET))
        # the authored factors of each literal material equal the subset's
        for name, bundle in sources.items():
            for mat, color, metallic, roughness in re.findall(
                    r'material\("([^"]+)", rgba\(([^)]*)\), ([0-9.]+), ([0-9.]+)\)', bundle["entry"]["source"]):
                with self.subTest(f"{name}: {mat}"):
                    expected = self.SUBSET[mat]
                    self.assertEqual(tuple(float(c) for c in color.split(",")), expected[0])
                    self.assertEqual((float(metallic), float(roughness)), expected[1:])


if __name__ == "__main__":
    unittest.main()
