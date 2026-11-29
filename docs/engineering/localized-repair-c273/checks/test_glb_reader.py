"""Focused tests of the GLB reader (C273 TASK-015). Fixtures are labelled test fixtures, never route evidence."""
from __future__ import annotations

import json
import math
from pathlib import Path
import struct
import sys
import unittest

CHECKS = Path(__file__).resolve().parent
sys.path.insert(0, str(CHECKS))

import fixtures  # noqa: E402
import glb_edit  # noqa: E402
import glb_reader  # noqa: E402
from glb_reader import ReaderFault, read_glb  # noqa: E402

RAW = fixtures.synthetic_glb("V1", "start")
BLADE = fixtures.SELECTED_BLADE


def edited(change, raw=RAW):
    return glb_edit.rewrite(raw, change)


def blade_sampler(doc, path):
    node = glb_edit.node_by_key(doc, BLADE)
    return node, glb_edit.channel(doc, node, path)[1]


class ProfileIsRead(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.reading = read_glb(RAW)

    def test_identities_hierarchy_and_counts(self):
        r = self.reading
        self.assertEqual(len(r["nodes"]), 18)
        keys = {tuple(n["key"]) for n in r["nodes"]}
        self.assertEqual(len(keys), 18)
        by_key = {tuple(n["key"]): n for n in r["nodes"]}
        for key, node in by_key.items():
            parent = None if node["parent"] is None else tuple(r["nodes"][node["parent"]]["key"])
            self.assertEqual(parent, None if len(key) == 3 else key[:3] if len(key) == 5 else key[:5])
        self.assertEqual(sorted(tuple(r["nodes"][i]["key"]) for i in r["roots"]),
                         [("keyed-rack", "demo", "first"), ("keyed-rack", "demo", "second")])
        self.assertEqual(r["artifact"]["sha256"], glb_reader.sha256(RAW))

    def test_every_pose_carries_its_origin(self):
        self.assertEqual(len(self.reading["poses"]), 126)
        self.assertEqual(self.reading["missingPoses"], [])
        for pose in self.reading["poses"]:
            self.assertTrue(pose["location"].startswith(f"/nodes/{pose['node']}"))
            self.assertEqual(pose["matrix"][12:], [0.0, 0.0, 0.0, 1.0])
        for g in self.reading["geometry"]:
            self.assertTrue(g["observed"])
            self.assertIn("POSITION accessor", g["location"])

    def test_shared_meshes_and_accessors_are_accepted(self):
        meshes = [n["mesh"] for n in self.reading["nodes"]]
        self.assertLess(len(set(meshes)), len(meshes))
        indices = {p["indices"] for m in self.reading["meshes"] for p in m["primitives"]}
        self.assertLess(len(indices), len(self.reading["meshes"]))

    def test_no_quaternion_is_normalized(self):
        def change(doc, binary):
            _, sampler = blade_sampler(doc, "rotation")
            values = glb_edit.read(doc, binary, sampler["output"])
            glb_edit.write(doc, binary, sampler["output"], 12, [x * 1.0000004 for x in values[12]])
        reading = read_glb(edited(change))
        node = glb_edit.node_by_key(glb_edit.split(RAW)[0], BLADE)
        pose = next(p for p in reading["poses"] if p["node"] == node and p["requested_time_s"] == 0.5)
        self.assertGreater(math.hypot(*pose["rotation_wxyz"]), 1.0000002)

    def test_time_is_the_stored_keyframe_time_of_the_node_or_its_ancestor(self):
        def change(doc, binary):
            rack = glb_edit.node_by_key(doc, ["keyed-rack", "demo", "first"])
            _, sampler = glb_edit.channel(doc, rack, "translation")
            times = glb_edit.read(doc, binary, sampler["input"])
            shifted = [[t + 4e-7] if k == 12 else [t] for k, (t,) in enumerate(times)]
            sampler["input"] = glb_edit.append(doc, binary, shifted, 5126, "SCALAR", minmax=True)
        raw = edited(change)
        reading = read_glb(raw)
        stored = struct.unpack("<f", struct.pack("<f", 0.5 + 4e-7))[0]
        doc = glb_edit.split(raw)[0]
        finger = glb_edit.node_by_key(doc, ["keyed-rack", "demo", "first", "fingers", "lower"])
        blade = glb_edit.node_by_key(doc, BLADE)
        second = glb_edit.node_by_key(doc, ["keyed-rack", "demo", "second"])
        times = {p["node"]: p["time_s"] for p in reading["poses"] if p["requested_time_s"] == 0.5}
        self.assertEqual(times[finger], stored)  # its nearest animated ancestor, the first rack
        self.assertEqual(times[blade], 0.5)  # its own sampler keeps 0.5
        self.assertEqual(times[second], 0.5)  # no animation along the chain: the requested time

    def test_scale_is_reported_and_composed(self):
        def change(doc, binary):
            doc["nodes"][glb_edit.node_by_key(doc, ["keyed-rack", "demo", "second"])]["scale"] = [2, 1, 1]
        reading = read_glb(edited(change))
        node = glb_edit.node_by_key(glb_edit.split(RAW)[0], ["keyed-rack", "demo", "second", "fingers", "top"])
        pose = next(p for p in reading["poses"] if p["node"] == node)
        self.assertAlmostEqual(pose["scale"][0], 2.0)
        self.assertFalse(pose["unitScales"])

    def test_a_missing_time_leaves_the_pose_missing(self):
        def change(doc, binary):
            _, sampler = blade_sampler(doc, "translation")
            times = glb_edit.read(doc, binary, sampler["input"])
            values = glb_edit.read(doc, binary, sampler["output"])
            sampler["input"] = glb_edit.append(doc, binary, times[:12] + times[13:], 5126, "SCALAR", minmax=True)
            sampler["output"] = glb_edit.append(doc, binary, values[:12] + values[13:], 5126, "VEC3")
        reading = read_glb(edited(change))
        self.assertEqual(len(reading["poses"]), 125)
        self.assertEqual([m["time_s"] for m in reading["missingPoses"]], [0.5])

    def test_other_extras_and_generator_are_reported(self):
        def change(doc, binary):
            doc["meshes"][0]["extras"] = {"note": 1}
            doc["asset"]["generator"] = "another exporter"
        reading = read_glb(edited(change))
        self.assertIn("/meshes/0/extras", [e["pointer"] for e in reading["extras"]])
        self.assertEqual(reading["asset"]["generator"], "another exporter")


class FilesOutsideTheProfileAreRefused(unittest.TestCase):
    def fault(self, raw, code):
        with self.assertRaises(ReaderFault) as caught:
            read_glb(raw)
        self.assertEqual(caught.exception.code, code, caught.exception.detail)

    def json_chunk(self, text: bytes, binary=None) -> bytes:
        doc, b = glb_edit.split(RAW)
        binary = bytes(b) if binary is None else binary
        text += b" " * (-len(text) % 4)
        total = 12 + 8 + len(text) + 8 + len(binary)
        return (struct.pack("<III", 0x46546C67, 2, total) + struct.pack("<II", len(text), 0x4E4F534A) + text
                + struct.pack("<II", len(binary), 0x004E4942) + binary)

    def test_container(self):
        self.fault(b"glTX" + RAW[4:], "GLB_HEADER")
        self.fault(RAW[:4] + struct.pack("<I", 1) + RAW[8:], "GLB_HEADER")
        self.fault(RAW + b"\0\0\0\0", "GLB_HEADER")
        self.fault(RAW[:-4], "GLB_TRUNCATED")
        self.fault(RAW[:10], "GLB_TRUNCATED")
        self.fault(b"not bytes".decode(), "GLB_INPUT")
        size = struct.unpack_from("<I", RAW, 12)[0]
        self.fault(RAW[:12] + struct.pack("<II", size, 0x004E4942) + RAW[20:], "GLB_CHUNK")
        self.fault(RAW[:8] + struct.pack("<I", len(RAW) + 12) + RAW[12:] + struct.pack("<II", 4, 0x004E4942) + b"\0" * 4, "GLB_CHUNK")
        odd = RAW[:12] + struct.pack("<I", size - 1) + RAW[16:]
        self.fault(odd, "GLB_CHUNK")

    def test_json(self):
        self.fault(self.json_chunk(b"{"), "JSON_MALFORMED")
        self.fault(self.json_chunk(b'{"asset": {"version": "2.0"}, "asset": {}}'), "JSON_DUPLICATE")
        self.fault(self.json_chunk(b'{"asset": {"version": "2.0"}, "x": NaN}'), "NONFINITE")
        self.fault(self.json_chunk(b'{"asset": {"version": "2.0"}, "x": 1e400}'), "NONFINITE")
        self.fault(self.json_chunk(b'{"asset": {"version": "2.0"}, "x": ' + b"[" * 70 + b"]" * 70 + b"}"), "LIMIT")
        self.fault(self.json_chunk(b"[]"), "JSON_ROOT")
        self.fault(self.json_chunk(b"\xff\xfe"), "JSON_MALFORMED")

    def test_bounds(self):
        doc, binary = glb_edit.split(RAW)
        big = bytes(binary) + b"\0" * (4 * 1024 * 1024)
        doc["buffers"][0]["byteLength"] = len(big)
        self.fault(glb_edit.join(doc, big), "LIMIT")

        def many_nodes(doc, binary):
            doc["nodes"] += [{"name": f"n{i}"} for i in range(60)]
        self.fault(edited(many_nodes), "LIMIT")

    def test_structures(self):
        cases = {
            "EXTERNAL_URI": lambda d, b: d["buffers"][0].__setitem__("uri", "data.bin"),
            "EXTENSION_REQUIRED": lambda d, b: d.__setitem__("extensionsRequired", ["KHR_draco_mesh_compression"]),
            "SPARSE_ACCESSOR": lambda d, b: d["accessors"][0].__setitem__("sparse", {"count": 1}),
            "ACCESSOR_RANGE": lambda d, b: d["accessors"][0].__setitem__("count", d["accessors"][0]["count"] + 1),
            "ACCESSOR_VIEW": lambda d, b: d["accessors"][0].pop("bufferView"),
            "NODE_MATRIX": lambda d, b: d["nodes"][0].__setitem__("matrix", [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1]),
            "PRIMITIVE_MODE": lambda d, b: d["meshes"][0]["primitives"][0].__setitem__("mode", 1),
            "SCENE_INDEX": lambda d, b: d.__setitem__("scene", 1),
            "INTERPOLATION": lambda d, b: d["animations"][0]["samplers"][0].__setitem__("interpolation", "STEP"),
        }
        for code, change in cases.items():
            with self.subTest(code=code):
                self.fault(edited(change), code)

    def test_component_types_and_shapes(self):
        def position_as_short(doc, binary):
            accessor = doc["meshes"][0]["primitives"][0]["attributes"]["POSITION"]
            doc["accessors"][accessor]["componentType"] = 5123
        self.fault(edited(position_as_short), "ACCESSOR_TYPE")

        def rotation_as_vec3(doc, binary):
            _, sampler = blade_sampler(doc, "rotation")
            doc["accessors"][sampler["output"]]["type"] = "VEC3"
        self.fault(edited(rotation_as_vec3), "ACCESSOR_TYPE")

        def normalized(doc, binary):
            doc["accessors"][0]["normalized"] = True
        self.fault(edited(normalized), "ACCESSOR_TYPE")

    def test_nonfinite_stored_number(self):
        def nan(doc, binary):
            accessor = doc["meshes"][0]["primitives"][0]["attributes"]["POSITION"]
            glb_edit.write(doc, binary, accessor, 0, [math.nan, 0.0, 0.0])
        self.fault(edited(nan), "NONFINITE")

        def infinite_keyframe(doc, binary):
            _, sampler = blade_sampler(doc, "translation")
            glb_edit.write(doc, binary, sampler["output"], 3, [math.inf, 0.0, 0.0])
        self.fault(edited(infinite_keyframe), "NONFINITE")

    def test_hierarchy(self):
        def two_parents(doc, binary):
            rack = glb_edit.node_by_key(doc, ["keyed-rack", "demo", "second"])
            blade = glb_edit.node_by_key(doc, BLADE)
            doc["nodes"][rack]["children"].append(blade)
        self.fault(edited(two_parents), "NODE_PARENTS")

        def cycle(doc, binary):
            rack = glb_edit.node_by_key(doc, ["keyed-rack", "demo", "first"])
            finger = doc["nodes"][rack]["children"][0]
            doc["nodes"][finger].setdefault("children", []).append(rack)
        self.fault(edited(cycle), "NODE_CYCLE")

    def test_channels(self):
        def weights(doc, binary):
            doc["animations"][0]["channels"][0]["target"]["path"] = "weights"
        self.fault(edited(weights), "CHANNEL_TARGET")

        def no_node(doc, binary):
            del doc["animations"][0]["channels"][0]["target"]["node"]
        self.fault(edited(no_node), "CHANNEL_TARGET")


class ReaderOnTheBlenderProbe(unittest.TestCase):
    """The reader on the Blender-exported probe GLB against the values the probe scene authored."""

    @classmethod
    def setUpClass(cls):
        cls.raw = (CHECKS / "fixtures" / "probe.glb").read_bytes()
        cls.authored = json.loads((CHECKS / "fixtures" / "probe-authored.json").read_text())
        cls.reading = read_glb(cls.raw, "probe.glb")
        cls.by_name = {n["name"]: n for n in cls.reading["nodes"]}

    def test_the_fixture_is_the_recorded_export(self):
        self.assertEqual(glb_reader.sha256(self.raw), self.authored["runs"][0]["glb"]["sha256"])
        self.assertTrue(self.authored["repeatable"])

    def test_world_matrices_equal_blenders_after_the_axis_change(self):
        c = [[1, 0, 0], [0, 0, 1], [0, -1, 0]]  # Blender (x, y, z) -> glTF (x, z, -y)
        worst = 0.0
        for name, obj in self.authored["authored"]["objects"].items():
            node = self.by_name[name]["index"]
            for frame, m in obj["world_matrices_blender"].items():
                t = int(frame) / 24
                pose = next(p for p in self.reading["poses"] if p["node"] == node and p["requested_time_s"] == t)
                r = [[sum(c[i][k] * m[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
                rot = [[sum(r[i][k] * c[j][k] for k in range(3)) for j in range(3)] for i in range(3)]
                trans = [sum(c[i][k] * m[k][3] for k in range(3)) for i in range(3)]
                expected = rot[0] + [trans[0]] + rot[1] + [trans[1]] + rot[2] + [trans[2]]
                worst = max(worst, max(abs(a - b) for a, b in zip(pose["matrix"][:12], expected)))
                self.assertEqual(pose["time_s"], t)
        self.assertLess(worst, 1e-6)

    def test_local_vertices_colors_and_records(self):
        for name, obj in self.authored["authored"]["objects"].items():
            node = self.by_name[name]
            geometry = next(g for g in self.reading["geometry"] if g["node"] == node["index"])
            authored = {tuple(round(v, 6) for v in (x, z, -y)) for x, y, z in obj["local_vertices_blender"]}
            decoded = {tuple(round(v, 6) for v in p) for p in geometry["vertices_m"]}
            self.assertEqual(decoded, authored, name)
            material = self.reading["materials"][geometry["material"]]
            self.assertEqual(struct.pack("<4f", *obj["base_color"]), struct.pack("<4f", *material["baseColorFactor"]))
            self.assertEqual(node["extras"]["assembly"], obj["record"], name)
        self.assertEqual(self.reading["sceneExtras"]["assembly"], self.authored["authored"]["scene_record"])


if __name__ == "__main__":
    unittest.main()
