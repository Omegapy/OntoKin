"""C282 TASK-010 (REQ-012): the field group ``parameters`` of inspect (the specification's section B).

The group returns, for each selected object whose class the entry declares, the parameters that the
class declares (param and derive members) with name, type, scalar value, unit, origin, source text,
editable and depends_on; never evaluated geometry. It is answered from one inspection of the service
and may be combined with identity only.
"""
from __future__ import annotations

import json
import shutil
import tempfile
import unittest
from pathlib import Path

from authoring_support import DIAL, variant_housing_bundle
from ontokin.authoring.interface import (MAX_RESULT_BYTES, PARAMETER_DEPENDENCIES, PARAMETER_SOURCE_CHARS,
                                         AuthoringInterface, _parameters_of, compact)

KNOB = ["parent_frame", "offset", "outer_radius", "inner_radius", "height", "color", "metallic", "roughness", "grip"]
BEZEL = ["parent_frame", "offset", "inner_radius", "outer_radius", "height", "color", "metallic", "roughness"]
GEOMETRY_WORDS = ("knots", "position_m", "profile", "sections", "declared_kind", "quality")


class Parameters(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.dir = Path(tempfile.mkdtemp(prefix="c282-parameters-"))
        cls.ui = AuthoringInterface.create_project(cls.dir / "store", "housing", variant_housing_bundle(),
                                                   outputs=cls.dir / "out")
        placed = cls.ui.call("instantiate", {"request_id": "knob-1", "expected_revision": cls.ui.accepted(),
                                             **{**DIAL, "component": "Knob", "name": "knob",
                                                "set": [{"param": "outer_radius", "value": "14[mm]"}]}})
        assert placed["outcome"] == "accepted", placed

    @classmethod
    def tearDownClass(cls):
        cls.ui.close()
        shutil.rmtree(cls.dir, ignore_errors=True)

    def parameters(self, path, fields=("parameters",)):
        result = self.ui.call("inspect", {"selector": {"path": path}, "fields": list(fields)})
        self.assertNotIn("error", result, result)
        return result

    def test_the_declared_parameters_without_geometry(self):
        result = self.parameters("housing.knob")
        item = result["items"][0]
        self.assertEqual([p["name"] for p in item["parameters"]], KNOB)
        self.assertNotIn("values", item)
        text = compact(result).decode("utf-8")
        for word in GEOMETRY_WORDS:
            self.assertNotIn(word, text)
        self.assertLess(len(compact(result)), MAX_RESULT_BYTES)
        for parameter in item["parameters"]:
            self.assertEqual(set(parameter) - {"name", "type", "value", "kind", "unit", "origin", "source",
                                               "source_truncated", "editable", "depends_on", "depends_on_total"}, set())

    def test_each_parameter_has_its_type_value_unit_origin_source_and_dependencies(self):
        by_name = {p["name"]: p for p in self.parameters("housing.knob")["items"][0]["parameters"]}
        self.assertEqual(by_name["outer_radius"], {
            "name": "outer_radius", "type": "Length", "value": 0.014, "unit": "m", "origin": "authored",
            "source": "14[mm]", "editable": True, "depends_on": [], "depends_on_total": 0})
        self.assertEqual((by_name["offset"]["type"], by_name["offset"]["value"], by_name["offset"]["unit"]),
                         ("Vec3<Length>", [0.035, 0.0, 0.15], "m"))
        self.assertEqual(by_name["offset"]["source"], "vec3(0.035[m], 0.0[m], 0.15[m])")
        self.assertEqual((by_name["color"]["type"], by_name["color"]["value"], by_name["color"]["origin"]),
                         ("Color", [0.7, 0.05, 0.04, 1.0], "defaulted"))
        self.assertFalse(by_name["color"]["editable"])
        self.assertEqual((by_name["inner_radius"]["type"], by_name["inner_radius"]["value"]), ("Real", 0.5))
        self.assertNotIn("unit", by_name["inner_radius"])
        grip = by_name["grip"]
        self.assertEqual((grip["origin"], grip["source"], grip["value"]), ("derived", "self.outer_radius - 2[mm]", 0.012))
        self.assertEqual((grip["depends_on"], grip["depends_on_total"]), (["housing.knob.outer_radius"], 1))
        frame = by_name["parent_frame"]
        self.assertEqual((frame["type"], frame["value"], frame["kind"]), ("FrameRef", None, "FrameRef"))

    def test_editable_names_what_edit_accepts(self):
        # The bezel's values are set in the class Housing, which the occurrence does not own: edit refuses them.
        bezel = {p["name"]: p for p in self.parameters("housing.bezel")["items"][0]["parameters"]}
        self.assertEqual(list(bezel), BEZEL)
        self.assertEqual((bezel["outer_radius"]["origin"], bezel["outer_radius"]["editable"]), ("authored", False))
        self.assertEqual(bezel["outer_radius"]["depends_on"], ["housing.bezel_radius"])
        housing = {p["name"]: p for p in self.parameters("housing")["items"][0]["parameters"]}
        self.assertTrue(housing["depth"]["editable"])
        edited = self.ui.call("edit", {"request_id": "probe-bezel", "expected_revision": self.ui.accepted(),
                                       "set": [{"path": "housing.bezel.outer_radius", "value": "27[mm]"}]})
        self.assertEqual(edited["outcome"], "refused", edited)

    def test_identity_may_be_combined_and_paging_applies_to_objects(self):
        result = self.ui.call("inspect", {"selector": {"kind": "object"}, "fields": ["identity", "parameters"],
                                          "limit": 2})
        self.assertNotIn("error", result, result)
        self.assertEqual(len(result["items"]), 2)
        self.assertEqual(result["total"], 4)
        self.assertIsNotNone(result["next_cursor"])
        for item in result["items"]:
            self.assertIn("class_name", item["identity"])
            self.assertIsInstance(item["parameters"], list)
        rest = self.ui.call("inspect", {"selector": {"kind": "object"}, "fields": ["parameters"], "limit": 2,
                                        "cursor": result["next_cursor"]})
        self.assertEqual(len(rest["items"]), 2)
        self.assertNotIn("identity", rest["items"][0])

    def test_any_other_group_with_parameters_is_invalid(self):
        for fields in (["parameters", "values"], ["source", "parameters"], ["parameters", "parameters"],
                       ["identity", "parameters", "state"]):
            with self.subTest(fields=fields):
                result = self.ui.call("inspect", {"selector": {"path": "housing.knob"}, "fields": fields})
                self.assertEqual(result["error"]["code"], "invalid_arguments", result)
                self.assertEqual(result["error"]["argument"], "arguments.fields")

    def test_one_inspection_of_the_service(self):
        sent = []
        transport = self.ui._transport

        def counting(request):
            sent.append((request["operation"], request.get("fields")))
            return transport(request)
        self.ui._transport = counting
        try:
            self.parameters("housing.knob")
        finally:
            self.ui._transport = transport
        self.assertEqual(sent, [("inspect", ["identity", "values"])])

    def test_a_record_that_is_no_object_has_no_parameters(self):
        item = self.parameters("housing.knob.outer_radius")["items"][0]
        self.assertEqual((item["kind"], item["parameters"]), ("property", None))

    def test_values_without_the_group_are_answered_as_before(self):
        result = self.ui.call("inspect", {"selector": {"path": "housing.knob.outer_radius"}, "fields": ["values"]})
        self.assertEqual(result["items"][0]["values"]["outer_radius"]["value"], 0.014)
        self.assertNotIn("parameters", result["items"][0])


class Bounds(unittest.TestCase):
    """The source text and the dependencies are bounded (a synthetic service record)."""

    def test_long_source_is_cut_and_dependencies_are_limited(self):
        class Unit:
            raw = ("x" * 400).encode("utf-8")

        class Program:
            sources = {"entry": Unit()}
        record = {"type": "Length", "value": 1.0, "canonical_unit": "m",
                  "origin": {"category": "derived", "source": {"source_id": "entry", "start_byte": 0, "end_byte": 400}},
                  "dependencies": [{"path": f"a.p{i}", "relationship": "effective_value_dependency"} for i in range(25)]
                  + [{"element_id": ["f"], "relationship": "called_definition"}]}
        item = {"kind": "object", "path": "a", "identity": {"class_name": "entry/m/definitions/c"}, "values": {"p": record}}
        declared = {"classes": {"entry/m/definitions/c": ["p"]}, "objects": {"a": (0, 400)}, "entry": "entry"}
        parameter = _parameters_of(item, Program(), declared)["parameters"][0]
        self.assertEqual(len(parameter["source"]), PARAMETER_SOURCE_CHARS)
        self.assertTrue(parameter["source"].endswith("…"))
        self.assertTrue(parameter["source_truncated"])
        self.assertEqual(len(parameter["depends_on"]), PARAMETER_DEPENDENCIES)
        self.assertEqual(parameter["depends_on_total"], 25)
        self.assertFalse(parameter["editable"])
        self.assertIsNone(_parameters_of({**item, "identity": {"class_name": "elsewhere"}}, Program(),
                                         declared)["parameters"])
        whole = json.dumps(_parameters_of(item, Program(), declared))
        self.assertNotIn("called_definition", whole)


if __name__ == "__main__":
    unittest.main()
