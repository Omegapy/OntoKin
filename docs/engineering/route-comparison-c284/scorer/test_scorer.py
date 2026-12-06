"""The scorer's and the GLB reader's unit tests, with deliberately wrong artifacts (C284, TASK-016; REQ-008, REQ-012).

    .venv/bin/python -I -B -m unittest -v docs/engineering/route-comparison-c284/scorer/test_scorer.py

The GLBs are written here, from the specification's expected parts (``assemblies/geometry.py`` through the practice
declarations), in each route's own form:

- **OntoKin**: each part a node translated to its place, its vertices relative to it, with ``extras.ontokin``
  (the definition's class path and the element identifier) and a semantic sidecar with its values;
- **Blender/Python**: each part a node without a transform, its vertices in world space, with ``extras.part_key``,
  ``part_class`` and ``part_values``.

A part's mesh is the frustum between its declared base footprint (at its lowest Y) and its declared bounds (at its
highest Y), which reproduces both its bounds and its base bounds. The reader must refuse every malformed GLB and
apply every transform; the scorer must pass a correct result on both routes whatever the names, fail each wrong one
for its own reason, and report absent or undecided evidence as ``missing`` or ``inconclusive``. Only practice
declarations are used.
"""
from __future__ import annotations

import copy
import json
from pathlib import Path
import struct
import sys
import unittest

HERE = Path(__file__).resolve().parent
SCOPE = HERE.parent
for p in (str(HERE), str(SCOPE / "assemblies")):
    if p not in sys.path:
        sys.path.insert(0, p)
import geometry as G  # noqa: E402
import glb_reader  # noqa: E402
import scorer  # noqa: E402


def declaration(task: str) -> dict:
    d = scorer.declaration_of(task)
    assert "/practice/" in next(t["path"] for t in json.loads((SCOPE / "MANIFEST.json").read_text())["tasks"]
                                if t["id"] == task), "only practice declarations are used here"
    return d


# -- a GLB writer of both routes' forms ----------------------------------------------------------------------------
def frustum(part: dict) -> list:
    (lo, hi), (blo, bhi) = part["bounds"], part["base_bounds"]
    y0, y1 = lo[1], hi[1]
    bottom = [(blo[0], y0, blo[2]), (bhi[0], y0, blo[2]), (bhi[0], y0, bhi[2]), (blo[0], y0, bhi[2])]
    top = [(lo[0], y1, lo[2]), (hi[0], y1, lo[2]), (hi[0], y1, hi[2]), (lo[0], y1, hi[2])]
    return bottom + top


def pack(document: dict, binary: bytes) -> bytes:
    text = json.dumps(document).encode()
    text += b" " * (-len(text) % 4)
    binary += b"\0" * (-len(binary) % 4)
    body = struct.pack("<II", len(text), 0x4E4F534A) + text + struct.pack("<II", len(binary), 0x004E4942) + binary
    return b"glTF" + struct.pack("<II", 2, 12 + len(body)) + body


def write_glb(parts: list, route: str, node_names: dict | None = None) -> bytes:
    """parts: dicts with role, class, key, values, bounds, base_bounds (millimetres)."""
    document = {"asset": {"version": "2.0", "generator": f"c284-test-{route}"}, "scenes": [{"nodes": []}],
                "nodes": [], "meshes": [], "accessors": [], "bufferViews": [], "buffers": []}
    binary = b""
    for part in parts:
        points = frustum(part)
        place = [(a + b) / 2 for a, b in zip(*part["bounds"])] if route == "ontokin" else [0.0, 0.0, 0.0]
        local = [tuple((p[i] - place[i]) / 1000.0 for i in range(3)) for p in points]
        offset = len(binary)
        binary += b"".join(struct.pack("<fff", *v) for v in local)
        document["bufferViews"].append({"buffer": 0, "byteOffset": offset, "byteLength": 12 * len(local)})
        document["accessors"].append({"bufferView": len(document["bufferViews"]) - 1, "componentType": 5126,
                                      "count": len(local), "type": "VEC3"})
        document["meshes"].append({"primitives": [{"attributes": {"POSITION": len(document["accessors"]) - 1}}]})
        name = (node_names or {}).get(part["key"], part["key"])
        node = {"mesh": len(document["meshes"]) - 1, "name": name}
        if route == "ontokin":
            node["translation"] = [c / 1000.0 for c in place]
            node["extras"] = {"ontokin": {"class": f"entry/assembly/definitions/{part['class']}",
                                          "element_id": ["assembly", "scene", part["key"]]}}
        else:
            node["extras"] = {"part_key": part["key"], "part_class": part["class"], "part_values": part["values"]}
        document["nodes"].append(node)
        document["scenes"][0]["nodes"].append(len(document["nodes"]) - 1)
    document["buffers"].append({"byteLength": len(binary) + (-len(binary) % 4)})
    return pack(document, binary)


def sidecar(parts: list) -> dict:
    return {"objects": [{"element_id": ["assembly", "scene", p["key"]], "geometry": p["values"], "placement": None}
                        for p in parts]}


def state(parts: list, route: str, name: str = "000", with_sidecar: bool = True, node_names: dict | None = None) -> dict:
    return {"name": name, "glb": write_glb(parts, route, node_names),
            "sidecar": sidecar(parts) if route == "ontokin" and with_sidecar else None}


def parts_of(expected: dict, keys: dict | None = None) -> list:
    return [{"role": role, "class": e["class"], "key": (keys or {}).get(role, role), "values": dict(e["values"]),
             "bounds": copy.deepcopy(e["bounds"]), "base_bounds": copy.deepcopy(e["base_bounds"])}
            for role, e in expected.items()]


def moved(parts: list, role: str, dx: float = 0.0, dy: float = 0.0, dz: float = 0.0, grow: float = 0.0) -> list:
    out = copy.deepcopy(parts)
    for p in out:
        if p["role"] == role:
            for box in (p["bounds"], p["base_bounds"]):
                for corner in box:
                    corner[0] += dx
                    corner[1] += dy
                    corner[2] += dz
                box[1][0] += grow
    return out


def start_parts(d: dict) -> list:
    return parts_of(scorer.start_expected(d))


def final_parts(d: dict) -> list:
    return parts_of(d["expected_parts"])


ROUTES = ("ontokin", "blender")


# -- the reader -------------------------------------------------------------------------------------------------------
class Reader(unittest.TestCase):
    def setUp(self):
        self.d = declaration("WB-P2")
        self.good = write_glb(final_parts(self.d), "blender")
        self.document, self.binary = glb_reader.split(self.good)

    def wrong(self, raw: bytes, why: str):
        with self.assertRaises(glb_reader.ReaderError, msg=why) as caught:
            glb_reader.read(raw)
        return str(caught.exception)

    def with_document(self, change) -> bytes:
        document = copy.deepcopy(self.document)
        change(document)
        return pack(document, self.binary)

    def test_refuses_a_file_that_is_not_a_glb(self):
        self.assertIn("not a GLB", self.wrong(b"PK\x03\x04" + self.good[4:], "a ZIP header"))
        self.assertIn("not a GLB", self.wrong(b"glTF", "truncated"))

    def test_refuses_a_wrong_version_or_length(self):
        self.wrong(self.good[:4] + struct.pack("<I", 1) + self.good[8:], "version 1")
        self.wrong(self.good + b"\0\0\0\0", "a length that is not the file's")

    def test_refuses_wrong_chunks(self):
        raw = bytearray(self.good)
        struct.pack_into("<I", raw, 16, 0x004E4942)
        self.assertIn("JSON", self.wrong(bytes(raw), "the first chunk is BIN"))
        json_len = struct.unpack_from("<I", self.good, 12)[0]
        raw = bytearray(self.good)
        struct.pack_into("<I", raw, 20 + json_len + 4, 0x4E4F534A)
        self.assertIn("BIN", self.wrong(bytes(raw), "the second chunk is JSON"))

    def test_refuses_positions_that_are_not_dense_float_vectors(self):
        def integer(doc):
            doc["accessors"][0]["componentType"] = 5123
        self.wrong(self.with_document(integer), "positions of integers")

        def sparse(doc):
            doc["accessors"][0]["sparse"] = {"count": 1}
        self.wrong(self.with_document(sparse), "a sparse accessor")

        def external(doc):
            doc["bufferViews"][0]["buffer"] = 1
        self.wrong(self.with_document(external), "an external buffer")

    def test_refuses_a_node_with_two_parents_and_a_cycle(self):
        def two_parents(doc):
            doc["nodes"].append({"children": [0]})
            doc["nodes"].append({"children": [0]})
        self.wrong(self.with_document(two_parents), "two parents")

        def cycle(doc):
            doc["nodes"][0]["children"] = [1]
            doc["nodes"][1]["children"] = [0]
        self.assertIn("cycle", self.wrong(self.with_document(cycle), "a cycle"))

    def test_reads_millimetres_bounds_and_base_bounds(self):
        expected = self.d["expected_parts"]
        for route in ROUTES:
            read = glb_reader.read(write_glb(final_parts(self.d), route))
            self.assertEqual(len(read["parts"]), len(expected))
            for part in read["parts"]:
                role = part["name"]
                self.assertLess(scorer.max_diff(part["bounds"], expected[role]["bounds"]), 1e-3, (route, role))
                self.assertLess(scorer.max_diff(part["base_bounds"], expected[role]["base_bounds"]), 1e-3, (route, role))

    def test_applies_translation_scale_matrix_and_parents(self):
        one = [p for p in final_parts(self.d) if p["role"] == "top"]
        raw = write_glb(one, "blender")
        lo, hi = glb_reader.read(raw)["parts"][0]["bounds"]

        def check(change, expect_lo, expect_hi, why):
            document, binary = glb_reader.split(raw)
            change(document)
            got = glb_reader.read(pack(document, binary))["parts"][0]["bounds"]
            self.assertLess(scorer.max_diff(got, [expect_lo, expect_hi]), 1e-3, why)

        def translate(doc):
            doc["nodes"][0]["translation"] = [0.1, 0.0, 0.0]
        check(translate, [lo[0] + 100, lo[1], lo[2]], [hi[0] + 100, hi[1], hi[2]], "a translation of 0.1 m")

        def scale(doc):
            doc["nodes"][0]["scale"] = [2.0, 1.0, 1.0]
        check(scale, [2 * lo[0], lo[1], lo[2]], [2 * hi[0], hi[1], hi[2]], "a scale of 2 along X")

        def matrix(doc):
            doc["nodes"][0]["matrix"] = [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0.2, 0, 1]
        check(matrix, [lo[0], lo[1] + 200, lo[2]], [hi[0], hi[1] + 200, hi[2]], "a matrix that lifts by 0.2 m")

        def parent(doc):
            doc["nodes"].append({"children": [0], "translation": [0.0, 0.0, -0.05]})
        check(parent, [lo[0], lo[1], lo[2] - 50], [hi[0], hi[1], hi[2] - 50], "a parent's translation")

        def quarter_turn(doc):        # 90 degrees about Y: x -> -z... as the quaternion (0, sin 45, 0, cos 45)
            doc["nodes"][0]["rotation"] = [0.0, 2 ** -0.5, 0.0, 2 ** -0.5]
        check(quarter_turn, [lo[2], lo[1], -hi[0]], [hi[2], hi[1], -lo[0]], "a quarter turn about Y")

    def test_reads_each_routes_identity_carrier_as_it_stands(self):
        for route in ROUTES:
            part = glb_reader.read(write_glb(final_parts(self.d)[:1], route))["parts"][0]
            ident = glb_reader.identity(part)
            self.assertEqual(ident["route"], route)
            self.assertEqual(ident["class"], final_parts(self.d)[0]["class"])
        bare = {"extras": {}}
        self.assertEqual(glb_reader.identity(bare)["route"], None)


# -- the scorer ------------------------------------------------------------------------------------------------------
class Scorer(unittest.TestCase):
    def score(self, task: str, states: list, calls=None) -> dict:
        return scorer.score(declaration(task), states, calls)

    def two(self, task: str, final: list, route: str, **kw) -> dict:
        d = declaration(task)
        return self.score(task, [state(start_parts(d), route, "000"), state(final, route, "001", **kw)])

    def assertVerdicts(self, result: dict, **expected):
        for name, value in expected.items():
            self.assertEqual(result["verdicts"][name], value, (name, result.get("findings"), result.get("missing_or_inconclusive")))

    def test_a_correct_result_passes_on_both_routes(self):
        for task in ("WB-P1", "WB-P2", "WB-P3", "WB-P4", "LP-P1", "LP-P2", "LP-P3", "LP-P4"):
            d = declaration(task)
            for route in ROUTES:
                with self.subTest(task=task, route=route):
                    states = ([state([], route, "000")] if d["start"] == "empty" else [state(start_parts(d), route, "000")])
                    result = self.score(task, states + [state(final_parts(d), route, "001")])
                    self.assertTrue(result["passed"], result)
                    self.assertLess(result["largest_bounds_difference_mm"], 1e-3)

    def test_names_that_the_author_chose_do_not_decide(self):
        d = declaration("WB-P1")
        other = {role: f"part_{i:02d}" for i, role in enumerate(d["expected_parts"])}
        misleading = {other[r]: n for r, n in zip(d["expected_parts"], reversed(list(d["expected_parts"])))}
        for route in ROUTES:
            with self.subTest(route=route):
                result = self.score("WB-P1", [state([], route, "000"),
                                              state(parts_of(d["expected_parts"], other), route, "001", node_names=misleading)])
                self.assertTrue(result["passed"], result)

    def test_a_part_of_the_wrong_class_at_its_place_fails_correctness(self):
        d = declaration("WB-P2")
        final = final_parts(d)
        for p in final:
            if p["role"] == "shelf":
                p["class"] = "top"
        for route in ROUTES:
            result = self.two("WB-P2", final, route)
            self.assertVerdicts(result, correctness="fail")
            self.assertTrue(any("shelf: no delivered part of class shelf" in f for f in result["findings"]["correctness"]))

    def test_the_place_tolerance_is_half_a_millimetre(self):
        d = declaration("WB-P2")
        for route in ROUTES:
            self.assertVerdicts(self.two("WB-P2", moved(final_parts(d), "rail_front", dx=0.4), route), correctness="pass")
            result = self.two("WB-P2", moved(final_parts(d), "rail_front", dx=0.6), route)
            self.assertVerdicts(result, correctness="fail")
            self.assertTrue(any("rail_front" in f and "0.600 mm" in f for f in result["findings"]["correctness"]), result)

    def test_bounds_beyond_half_a_millimetre_fail_geometry(self):
        d = declaration("WB-P2")
        for route in ROUTES:
            result = self.two("WB-P2", moved(final_parts(d), "top", grow=1.2), route)
            self.assertVerdicts(result, geometry="fail", correctness="fail")
            self.assertTrue(any(f.startswith("top: bounds differ by 1.200") for f in result["findings"]["geometry"]), result)

    def test_a_missing_or_an_unexpected_part_fails_correctness(self):
        d = declaration("WB-P2")
        for route in ROUTES:
            result = self.two("WB-P2", [p for p in final_parts(d) if p["role"] != "shelf"], route)
            self.assertVerdicts(result, correctness="fail")
            extra = final_parts(d) + [dict(final_parts(d)[0], key="another", role="another")]
            result = self.two("WB-P2", extra, route)
            self.assertVerdicts(result, correctness="fail", identity="pass")
            self.assertTrue(any("an unexpected part" in f for f in result["findings"]["correctness"]), result)

    def test_identity_is_judged_by_key_not_by_name(self):
        d = declaration("WB-P2")
        for route in ROUTES:
            renamed = self.two("WB-P2", final_parts(d), route, node_names={"leg_front_left": "front left leg"})
            self.assertVerdicts(renamed, identity="pass")
            new_key = self.two("WB-P2", parts_of(d["expected_parts"], {"leg_front_left": "leg_front_left_2"}), route)
            self.assertVerdicts(new_key, identity="fail", correctness="pass", geometry="pass")
            swapped = self.two("WB-P2", parts_of(d["expected_parts"], {"leg_front_left": "leg_back_right",
                                                                        "leg_back_right": "leg_front_left"}), route)
            self.assertVerdicts(swapped, identity="fail", correctness="pass")
            dup = self.two("WB-P2", parts_of(d["expected_parts"], {"rail_left": "rail_right"}), route)
            self.assertVerdicts(dup, identity="fail")
            self.assertIn("two delivered parts carry the same key", dup["findings"]["identity"])

    def test_a_part_that_must_stay_keeps_its_values_and_bounds(self):
        d = declaration("WB-P2")
        role = d["must_stay"][0]
        for route in ROUTES:
            changed = final_parts(d)
            for p in changed:
                if p["role"] == role:
                    p["values"] = dict(p["values"], extra=1)
            result = self.two("WB-P2", changed, route)
            self.assertVerdicts(result, identity="fail")
            self.assertTrue(any(f"{role}: must stay, changed values" in f for f in result["findings"]["identity"]), result)
            shifted = self.two("WB-P2", moved(final_parts(d), role, dx=0.06), route)
            self.assertVerdicts(shifted, identity="fail", correctness="pass", geometry="pass")

    def test_absent_evidence_is_missing_and_undecided_identity_is_inconclusive(self):
        d = declaration("WB-P2")
        self.assertEqual(self.score("WB-P2", [])["verdicts"], {k: "missing" for k in ("correctness", "geometry", "identity")})
        for route in ROUTES:
            unreadable = self.score("WB-P2", [state(start_parts(d), route), {"name": "001", "glb": b"not a glb", "sidecar": None}])
            self.assertEqual(set(unreadable["verdicts"].values()), {"missing"})
            self.assertFalse(unreadable["passed"])
            absent = self.score("WB-P2", [state(start_parts(d), route), {"name": "001", "glb": None, "sidecar": None}])
            self.assertEqual(set(absent["verdicts"].values()), {"missing"})
            bad_start = self.score("WB-P2", [{"name": "000", "glb": b"glTF", "sidecar": None}, state(final_parts(d), route, "001")])
            self.assertVerdicts(bad_start, correctness="pass", geometry="pass", identity="missing")
            empty_start = self.score("WB-P2", [state([], route), state(final_parts(d), route, "001")])
            self.assertVerdicts(empty_start, identity="inconclusive")
            self.assertFalse(empty_start["passed"])
        no_sidecar = self.score("WB-P2", [state(start_parts(d), "ontokin", with_sidecar=False),
                                          state(final_parts(d), "ontokin", "001", with_sidecar=False)])
        self.assertVerdicts(no_sidecar, correctness="pass", geometry="pass", identity="missing")

    def test_a_replacement_is_told_from_a_duplicate_and_each_sibling_is_listed(self):
        for task in ("WB-P4", "LP-P4"):
            d = declaration(task)
            rep = d["replacement"]
            for route in ROUTES:
                with self.subTest(task=task, route=route):
                    keys = {rep["role"]: rep["role"] + "_new"}
                    good = self.two(task, parts_of(d["expected_parts"], keys), route)
                    self.assertTrue(good["passed"], good)
                    self.assertEqual([s["sibling"] for s in good["siblings"]], rep["siblings"])
                    self.assertTrue(all(all(v for k, v in s.items() if k != "sibling") for s in good["siblings"]))
                    old = next(p for p in start_parts(d) if p["role"] == rep["role"])
                    duplicate = self.two(task, parts_of(d["expected_parts"], keys) + [old], route)
                    self.assertVerdicts(duplicate, correctness="fail")
                    self.assertTrue(any(f"an unexpected part of class {rep['old_class']}" in f
                                        for f in duplicate["findings"]["correctness"]), duplicate)
                    kept = self.two(task, [p if p["role"] != rep["role"] else dict(old, key=rep["role"])
                                           for p in final_parts(d)], route)
                    self.assertVerdicts(kept, correctness="fail")
                    sibling = rep["siblings"][-1]
                    shifted = self.two(task, moved(parts_of(d["expected_parts"], keys), sibling, dx=5.0), route)
                    self.assertVerdicts(shifted, identity="fail")
                    entry = next(s for s in shifted["siblings"] if s["sibling"] == sibling)
                    self.assertFalse(entry["geometry_kept"])
                    self.assertTrue(all(s["geometry_kept"] for s in shifted["siblings"] if s["sibling"] != sibling))

    def test_recovery_judges_every_accepted_state_and_the_corrected_one(self):
        for task in ("WB-P5", "LP-P5"):
            d = declaration(task)
            start, final = start_parts(d), final_parts(d)
            role = d["must_change"][0]
            flat = copy.deepcopy(final)
            for p in flat:
                if p["role"] in d["must_change"]:
                    axis = 1 if task == "WB-P5" else 0          # the shelf's thickness; the lantern's radius
                    centre = (p["bounds"][0][axis] + p["bounds"][1][axis]) / 2
                    for box in (p["bounds"], p["base_bounds"]):
                        box[0][axis] = box[1][axis] = centre
            preferred = d["request"]["preferred_mm"]
            refused = [{"tool": "edit", "arguments": {"set": [{"path": f"x.{d['request']['set']}", "value": f"{preferred:g}[mm]"}]},
                        "is_error": True, "result": "refused"}]
            for route in ROUTES:
                with self.subTest(task=task, route=route):
                    good = self.score(task, [state(start, route, "000"), state(final, route, "001")], refused)
                    self.assertVerdicts(good, correctness="pass", geometry="pass", identity="pass", recovery="pass")
                    self.assertEqual(good["mechanism"]["mechanism"], "route")
                    invalid = self.score(task, [state(start, route, "000"), state(flat, route, "001"),
                                                state(final, route, "002")], [])
                    self.assertVerdicts(invalid, correctness="pass", recovery="fail")
                    self.assertTrue(any(f.startswith("state 1: part") and "extent below 0.1 mm" in f
                                        for f in invalid["findings"]["recovery"]), invalid)
                    self.assertEqual(invalid["mechanism"]["mechanism"], "agent")
                    missing = self.score(task, [state(start, route, "000")], refused)
                    self.assertVerdicts(missing, recovery="fail", geometry="fail")
                    self.assertIn("the corrected state was not reached", missing["findings"]["recovery"])
                    structured = [dict(refused[0], is_error=False, result=json.dumps({"outcome": "refused", "reason": "invalid_candidate"}))]
                    as_answer = self.score(task, [state(start, route, "000"), state(final, route, "001")], structured)
                    self.assertEqual(as_answer["mechanism"]["mechanism"], "route")
                    unknown = self.score(task, [state(start, route, "000"), state(final, route, "001")],
                                         [dict(refused[0], is_error=False)])
                    self.assertEqual(unknown["mechanism"]["mechanism"], "unknown")
                    no_calls = self.score(task, [state(start, route, "000"), state(final, route, "001")], None)
                    self.assertEqual(no_calls["mechanism"]["mechanism"], "unknown")
                    unreadable = self.score(task, [state(start, route, "000"), {"name": "001", "glb": b"x", "sidecar": None},
                                                   state(final, route, "002")], refused)
                    self.assertVerdicts(unreadable, correctness="pass", recovery="missing")

    def test_the_scorer_reads_no_image_and_imports_neither_route(self):
        source = (HERE / "scorer.py").read_text(encoding="utf-8") + (HERE / "glb_reader.py").read_text(encoding="utf-8")
        imports = {line.split()[1].split(".")[0] for line in source.splitlines()
                   if line.startswith(("import ", "from ")) and not line.startswith("from __future__")}
        self.assertLessEqual(imports, {"argparse", "json", "math", "pathlib", "re", "struct", "sys", "hashlib",
                                       "geometry", "glb_reader"}, imports)
        for word in ("preview", "png", "render", "ontokin.", "bpy", "serve"):
            self.assertNotIn(f"import {word}", source)


if __name__ == "__main__":
    unittest.main()
