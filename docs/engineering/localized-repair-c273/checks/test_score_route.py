"""Focused tests of the scoring step (C273 TASK-018). Fixtures are labelled test fixtures, never route evidence."""
from __future__ import annotations

import inspect
import math
from pathlib import Path
import sys
import unittest

CHECKS = Path(__file__).resolve().parent
sys.path.insert(0, str(CHECKS))

import c255  # noqa: E402
import fixtures  # noqa: E402
import glb_edit  # noqa: E402
import score_route  # noqa: E402

REV = "sha256:" + "a" * 64
START = fixtures.synthetic_glb("V1", "start")


def score(raw, case="V1", phase="start"):
    return score_route.score_delivery(raw, case, phase, REV)


def failing(result):
    return sorted(r["property"] for r in result["table"] if r.get("outcome") not in ("passed",))


def node_record(doc, key):
    return doc["nodes"][glb_edit.node_by_key(doc, key)]["extras"]["assembly"]


class CorrectDeliveries(unittest.TestCase):
    def test_each_case_and_phase_passes_with_c255s_predicates(self):
        for case, phase in (("V1", "start"), ("V1", "final"), ("V2", "start"), ("V2", "final"), ("N1", "start"), ("N1", "final")):
            with self.subTest(case=case, phase=phase):
                result = score(fixtures.synthetic_glb(case, phase), case, phase)
                self.assertTrue(result["pass"], result["faults"][:3])
                self.assertEqual({k: v["outcome"] for k, v in result["c255"].items()},
                                 {"semantic": "passed", "geometry": "passed", "poses": "passed"})
                self.assertLess(result["largestErrors"]["pose_position_m"]["value"], 1e-6)

    def test_the_other_phase_fails_only_at_the_edit(self):
        result = score(START, "V1", "final")
        self.assertFalse(result["pass"])
        selected = ("keyed-rack/demo/first/fingers/middle",)
        for prop in failing(result):
            self.assertTrue(any(s in prop for s in selected) or prop.startswith("frame"), prop)

    def test_the_table_lists_every_required_property(self):
        result = score(START)
        props = [r["property"] for r in result["table"]]
        self.assertEqual(sum(p.startswith("semantic.objects[") for p in props), 18)
        self.assertEqual(sum(p.startswith("semantic.sites[") for p in props), 34)
        self.assertEqual(sum(p.startswith("semantic.follows[") for p in props), 8)
        self.assertEqual(sum(p.startswith("semantic.hinges[") for p in props), 8)
        self.assertEqual(sum(p.startswith("semantic.actions[") for p in props), 2)
        self.assertEqual(sum(p.startswith("geometry[") for p in props), 18)
        self.assertEqual(sum(p.startswith("poses[") for p in props), 18)
        self.assertEqual(sum(p.endswith("(derived)") for p in props), 20)
        for field in ("units", "frame", "scene", "events"):
            self.assertIn(f"semantic.{field}", props)
        for row in result["table"]:
            self.assertIn("outcome", row)
        self.assertNotIn("TABLE_INCONSISTENT", [f.get("code") for f in result["faults"]])

    def test_poses_carry_origins_bound_to_the_bytes(self):
        result = score(START)
        for pose in result["observation"]["poses"]:
            self.assertEqual(pose["origin"]["sha256"], result["artifact"]["sha256"])
            self.assertEqual(pose["origin"]["programRevision"], REV)


class MappingRules(unittest.TestCase):
    def test_axis_conversions(self):
        self.assertEqual(score_route.pos([1, 2, 3]), [1, 3, -2])
        self.assertEqual(score_route.size([1, 2, 3]), [1, 3, 2])
        self.assertEqual(score_route.rot([1, 2, 3, 4]), [1, 2, 4, -3])
        self.assertEqual(score_route.pos([0, 0, 0.2]), [0, 0.2, 0])
        self.assertEqual(score_route.pos("not a vector"), "not a vector")
        self.assertEqual(score_route._angle({"value": 45, "unit": "deg"}), math.pi / 4)
        self.assertEqual(score_route._angles({"value": [-45, 45], "unit": "deg"}), [-math.pi / 4, math.pi / 4])

    def test_definitions_table(self):
        for name, key in score_route.DEFINITIONS.items():
            self.assertEqual(len(key), 4 if name == "rack" else 5)

    def test_an_unknown_field_is_kept_and_fails(self):
        def change(doc, binary):
            node_record(doc, ["keyed-rack", "demo", "second"])["comment"] = "kept"
        result = score(glb_edit.rewrite(START, change))
        self.assertFalse(result["pass"])
        self.assertIn("semantic.objects[keyed-rack/demo/second]", failing(result))

    def test_a_missing_field_stays_missing(self):
        def change(doc, binary):
            del node_record(doc, ["keyed-rack", "demo", "second"])["appearance_rgba"]
        result = score(glb_edit.rewrite(START, change))
        self.assertIn("semantic.objects[keyed-rack/demo/second]", failing(result))

    def test_a_missing_scene_record_leaves_its_properties_incomplete(self):
        def change(doc, binary):
            del doc["scenes"][0]["extras"]
        result = score(glb_edit.rewrite(START, change))
        rows = {r["property"]: r for r in result["table"]}
        self.assertEqual(rows["semantic.units"]["outcome"], "incomplete")
        self.assertEqual(rows["semantic.actions[keyed-rack/demo/flex]"]["outcome"], "incomplete")


class MalformedRecords(unittest.TestCase):
    def test_unexpected_shapes_are_judged_failures_not_exceptions(self):
        changes = [
            lambda d, b: d["nodes"][0]["extras"]["assembly"].__setitem__("sites", "not a list"),
            lambda d, b: d["nodes"][0]["extras"]["assembly"].__setitem__("hinge", [1, 2]),
            lambda d, b: d["scenes"][0]["extras"]["assembly"].__setitem__("actions", [{"kind": "tween", "joint": 5, "target": "x"}]),
            lambda d, b: d["nodes"][0].__setitem__("extras", {"assembly": {"key": {"a": 1}, "definition": ["x"], "parameters": 3,
                                                                           "primitive": {"kind": "box", "size_m": "big"}}}),
            lambda d, b: d["nodes"][0].__setitem__("extras", "a string"),
        ]
        for change in changes:
            result = score(glb_edit.rewrite(START, change))
            self.assertFalse(result["pass"])
            self.assertTrue(result["faults"])


class ClaimsAgainstDecodedData(unittest.TestCase):
    """A claim that disagrees with decoded data fails its property even where it agrees with the expectation."""

    def only(self, raw, wanted):
        result = score(raw)
        self.assertFalse(result["pass"])
        self.assertEqual(result["c255"]["semantic"]["outcome"], "passed")
        bad = [r for r in result["crossChecks"] + result["profile"] if r["outcome"] == "failed"]
        self.assertTrue(bad and all(wanted in r["check"] for r in bad), [r["check"] for r in bad])

    def test_material_color(self):
        def change(doc, binary):
            doc["materials"][0]["pbrMetallicRoughness"]["baseColorFactor"][0] = 0.46
        self.only(glb_edit.rewrite(START, change), "appearance")

    def test_generator(self):
        def change(doc, binary):
            doc["asset"]["generator"] = "Khronos glTF Blender I/O v4.2.0"
        self.only(glb_edit.rewrite(START, change), "generator")

    def test_extras_beyond_the_two_records(self):
        def change(doc, binary):
            doc["materials"][1]["extras"] = {"note": "x"}
        self.only(glb_edit.rewrite(START, change), "extras")

    def test_placement_claim_on_a_child(self):
        def change(doc, binary):
            node_record(doc, ["keyed-rack", "demo", "second", "fingers", "top"])["placement"] = {
                "frame": "world", "position_m": [1, 0, 1.2], "rotation_wxyz": [1, 0, 0, 0]}
        result = score(glb_edit.rewrite(START, change))
        self.assertIn("objects/keyed-rack/demo/second/fingers/top/placement - placement claim equals the decoded pose at 0 s on a root node",
                      failing(result))

    def test_moved_finger_fails_follow_and_poses(self):
        def change(doc, binary):
            doc["nodes"][glb_edit.node_by_key(doc, ["keyed-rack", "demo", "second", "fingers", "top"])]["translation"][1] += 0.01
        result = score(glb_edit.rewrite(START, change))
        props = failing(result)
        self.assertTrue(any("follows/keyed-rack/demo/second/fingers/top" in p for p in props), props)
        self.assertIn("poses[keyed-rack/demo/second/fingers/top]", props)


class NodeStatements(unittest.TestCase):
    """Contract 3.4's node statements, judged as profile rows (review M1)."""

    def rows(self, change):
        result = score(glb_edit.rewrite(START, change))
        self.assertFalse(result["pass"])
        self.codes = {f["code"] for f in result["faults"]}
        return {r["check"]: r for r in result["profile"] if r["outcome"] == "failed"}

    def extra(self, as_root):
        def change(doc, binary):
            doc["nodes"].append({"mesh": 0, "name": "extra-object", "translation": [0.5, 0.0, 0.0]})
            new = len(doc["nodes"]) - 1
            if as_root:
                doc["scenes"][0]["nodes"].append(new)
            else:
                doc["nodes"][glb_edit.node_by_key(doc, ["keyed-rack", "demo", "second"])]["children"].append(new)
        return change

    def test_an_unkeyed_extra_child_with_a_mesh(self):
        failed = self.rows(self.extra(False))
        self.assertEqual(failed["exactly 18 nodes, one for each object, and no other node"]["detail"], "19 nodes")
        self.assertIn("node 18 ('extra-object')", failed["every node carries its object record with a key in extras.assembly"]["detail"])
        self.assertNotIn("scene 0's root nodes are exactly the two racks", failed)
        self.assertEqual(self.codes, {"NODE_COUNT", "NODE_UNKEYED"})

    def test_an_unkeyed_extra_root_with_a_mesh(self):
        failed = self.rows(self.extra(True))
        self.assertIn("scene 0's root nodes are exactly the two racks", failed)
        self.assertIn("exactly 18 nodes, one for each object, and no other node", failed)
        self.assertEqual(self.codes, {"NODE_COUNT", "NODE_UNKEYED", "SCENE_ROOTS"})

    def test_a_node_whose_record_lost_its_key(self):
        def change(doc, binary):
            del doc["nodes"][glb_edit.node_by_key(doc, ["keyed-rack", "demo", "second", "fingers", "top", "blade"])]["extras"]["assembly"]["key"]
        failed = self.rows(change)
        self.assertIn("every node carries its object record with a key in extras.assembly", failed)

    def test_a_removed_node(self):
        def change(doc, binary):
            glb_edit.delete_node(doc, glb_edit.node_by_key(doc, ["keyed-rack", "demo", "second", "fingers", "top", "blade"]))
        failed = self.rows(change)
        self.assertEqual(failed["exactly 18 nodes, one for each object, and no other node"]["detail"], "17 nodes")

    def test_a_rack_that_is_not_a_root(self):
        def change(doc, binary):
            first = glb_edit.node_by_key(doc, ["keyed-rack", "demo", "first"])
            second = glb_edit.node_by_key(doc, ["keyed-rack", "demo", "second"])
            doc["scenes"][0]["nodes"] = [first]
            doc["nodes"][first]["children"].append(second)
        failed = self.rows(change)
        self.assertIn("scene 0's root nodes are exactly the two racks", failed)

    def test_a_second_scene(self):
        failed = self.rows(lambda doc, binary: doc["scenes"].append({"nodes": []}))
        self.assertIn("scene 0 is the only scene and the default scene", failed)

    def test_the_clean_file_passes_every_node_row(self):
        result = score(START)
        checks = {r["check"]: r["outcome"] for r in result["profile"]}
        for check in ("exactly 18 nodes, one for each object, and no other node",
                      "every node carries its object record with a key in extras.assembly",
                      "scene 0's root nodes are exactly the two racks"):
            self.assertEqual(checks[check], "passed")


class StoredAnimationStatements(unittest.TestCase):
    """Strictly increasing input times and every stored rotation's norm (review O2, parity with C256)."""

    def test_swapped_times_between_the_observation_times(self):
        def change(doc, binary):
            _, sampler = glb_edit.channel(doc, glb_edit.node_by_key(doc, fixtures.SELECTED_BLADE), "translation")
            times = glb_edit.read(doc, binary, sampler["input"])
            glb_edit.write(doc, binary, sampler["input"], 1, times[2])
            glb_edit.write(doc, binary, sampler["input"], 2, times[1])
        result = score(glb_edit.rewrite(START, change))
        self.assertEqual(result["c255"]["poses"]["outcome"], "passed")
        self.assertIn("profile (contract 3.4) - every channel's sampler input times strictly increase", failing(result))
        self.assertEqual({f["code"] for f in result["faults"]}, {"INPUT_TIMES"})

    def test_a_rotation_keyframe_off_unit_between_the_observation_times(self):
        def change(doc, binary):
            _, sampler = glb_edit.channel(doc, glb_edit.node_by_key(doc, fixtures.SELECTED_BLADE), "rotation")
            value = glb_edit.read(doc, binary, sampler["output"])[1]
            glb_edit.write(doc, binary, sampler["output"], 1, [x * 1.000002 for x in value])
        result = score(glb_edit.rewrite(START, change))
        self.assertEqual(result["c255"]["poses"]["outcome"], "passed")
        self.assertTrue(any("unit norm within 1e-6" in p for p in failing(result)))
        self.assertEqual({f["code"] for f in result["faults"]}, {"ROTATION_NORM"})

    def test_a_static_rotation_off_unit(self):
        def change(doc, binary):
            doc["nodes"][glb_edit.node_by_key(doc, ["keyed-rack", "demo", "second"])]["rotation"] = [0, 0, 0, 1.00001]
        self.assertTrue(any("unit norm within 1e-6" in p for p in failing(score(glb_edit.rewrite(START, change)))))


class Matter(unittest.TestCase):
    def test_a_mass_key_in_an_object_record_is_a_declaration(self):
        def change(doc, binary):
            node_record(doc, ["keyed-rack", "demo", "first"])["mass_kg"] = 1.0
        result = score(glb_edit.rewrite(START, change))
        self.assertFalse(result["pass"])
        self.assertIn("matter and initial velocities (derived)", failing(result))

    def test_a_physics_extension_is_a_declaration(self):
        def change(doc, binary):
            doc["extensionsUsed"] = ["KHR_physics_rigid_bodies"]
        result = score(glb_edit.rewrite(START, change))
        self.assertIn("matter and initial velocities (derived)", failing(result))
        self.assertIn("semantic.objects[keyed-rack/demo/first]", failing(result))

    def test_the_source_scan_is_left_to_the_case_judgment(self):
        result = score(START)
        self.assertTrue(any("source scan" in n for n in result["notEvaluated"]))


class NoCallerTolerance(unittest.TestCase):
    def test_no_public_function_takes_a_tolerance(self):
        import corruption_controls, glb_reader, judge, route_extension  # noqa: E401
        for module in (score_route, glb_reader, judge, route_extension, corruption_controls):
            for name, function in inspect.getmembers(module, inspect.isfunction):
                if function.__module__ != module.__name__ or name.startswith("_"):
                    continue  # private helpers only record C255's constants in their rows
                for parameter in inspect.signature(function).parameters:
                    self.assertFalse(any(word in parameter.lower() for word in ("tol", "epsilon", "limit", "eps")),
                                     f"{module.__name__}.{name}({parameter})")
        self.assertEqual(score_route.P, c255.oracle().DELIVERY_POSITION)
        self.assertEqual(score_route.A, c255.oracle().DELIVERY_ANGLE)
        self.assertEqual(score_route.T, c255.oracle().DELIVERY_TIME)


class TheBlenderProbeDelivery(unittest.TestCase):
    def test_a_probe_that_is_not_the_assembly_fails_with_reasons(self):
        raw = (CHECKS / "fixtures" / "probe.glb").read_bytes()
        result = score_route.score_delivery(raw, "V1", "start", REV, "probe.glb")
        self.assertFalse(result["pass"])
        self.assertNotIn("reader", [f["part"] for f in result["faults"]])
        incomplete = [r for r in result["table"] if r.get("outcome") == "incomplete"]
        self.assertTrue(incomplete)
        for row in incomplete:
            self.assertTrue(row.get("reason"), row["property"])
        decoded = {r["check"]: r["outcome"] for r in result["crossChecks"] if r["property"].startswith("objects/probe/checks/post")}
        self.assertEqual(decoded.get("placement claim equals the decoded pose at 0 s on a root node"), "passed")


if __name__ == "__main__":
    unittest.main()
