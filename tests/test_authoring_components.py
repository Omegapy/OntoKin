"""C286 TASK-007: the component view ``components`` (the specification's section D3; REQ-005).

On the workbench, the lamp post and the car's prepared project of C283 one call lists every placeable component
with its public parameters, their types and their defaults as source text, and the expression by which the
component places itself: the offset of its one follow member. A component without one follow member is marked so.
"""
from __future__ import annotations

import json
from pathlib import Path
import re
import tempfile
import unittest

from ontokin.authoring.interface import MAX_RESULT_BYTES, AuthoringInterface, compact

ROOT = Path(__file__).resolve().parents[1]
PROJECTS = {"workbench": ROOT / "examples/authoring/workbench/bundle.json",
            "lamp-post": ROOT / "examples/authoring/lamp-post/bundle.json",
            "closed-exterior": ROOT / "examples/authoring/closed-exterior/bundle.json"}
# A class without a visibility word is public in the language, as instantiate's rule reads it.
PLACEABLE = re.compile(r"(?:public )?class (\w+) @ \"[^\"]+\"(?: extends [\w.]+)? \{\n"
                       r"(?:(?!\n\}).)*?public param parent_frame @ \"parent-frame\": FrameRef"
                       r"(?:(?!\n\}).)*?public param offset @ \"offset\": Vec3<Length>", re.S)


def created(base: Path, name: str, bundle: dict) -> AuthoringInterface:
    return AuthoringInterface.create_project(base / "store", name, bundle, outputs=base / "out")


class ComponentViewTests(unittest.TestCase):
    def test_every_placeable_component_with_parameters_and_placement(self):
        for name, path in PROJECTS.items():
            with self.subTest(project=name), tempfile.TemporaryDirectory() as temporary:
                bundle = json.loads(path.read_text(encoding="utf-8"))
                with created(Path(temporary), name, bundle) as interface:
                    result = interface.call("components", {})
                self.assertNotIn("error", result)
                self.assertLessEqual(len(compact(result)), MAX_RESULT_BYTES)
                expected = PLACEABLE.findall(bundle["entry"]["source"])
                self.assertEqual([c["name"] for c in result["components"]], expected)
                self.assertEqual(result["total"], len(expected))
                self.assertNotIn("next_cursor", result)
                for component in result["components"]:
                    names = [p["name"] for p in component["params"]]
                    self.assertIn("offset", names)
                    self.assertNotIn("parent_frame", names)
                    for param in component["params"]:
                        self.assertTrue(param["type"])
                        self.assertIn(param["default"], bundle["entry"]["source"] if param["default"] else [None])
                    self.assertIsNotNone(component["placement"], component["name"])
                    self.assertIn("self.offset", component["placement"])

    def test_the_legs_placement_is_the_offset_of_its_member_mounting(self):
        bundle = json.loads(PROJECTS["workbench"].read_text(encoding="utf-8"))
        source = bundle["entry"]["source"]
        leg = source[source.index("public class Leg @"):]
        mounting = leg[leg.index("public follow mounting"):]
        written = re.search(r"\n\s*offset = (.*?);\n", mounting, re.S).group(1)
        with tempfile.TemporaryDirectory() as temporary, created(Path(temporary), "workbench", bundle) as interface:
            components = {c["name"]: c for c in interface.call("components", {})["components"]}
        self.assertEqual(components["Leg"]["placement"], written)
        self.assertEqual(components["Leg"]["placement"],
                         "pose(self.parent_frame, self.offset + vec3(self.x_side * self.span_x / 2, 0[m], "
                         "self.z_side * self.span_z / 2), quat(1, 0, 0, 0))")
        self.assertEqual({p["name"]: (p["type"], p["default"]) for p in components["Leg"]["params"]}["x_side"],
                         ("Real", "-1"))

    def test_a_component_without_one_follow_member_is_marked_and_nothing_is_guessed(self):
        bundle = json.loads(PROJECTS["workbench"].read_text(encoding="utf-8"))
        peg = ('public class Peg @ "peg" {\n'
               '    public param parent_frame @ "parent-frame": FrameRef = world;\n'
               '    public param offset @ "offset": Vec3<Length> = vec3(0[m], 0[m], 0[m]);\n'
               '    public param size @ "size": Length = 10[mm];\n}\n\n')
        source = bundle["entry"]["source"]
        bundle["entry"]["source"] = source.replace("public class Leg @", peg + "public class Leg @", 1)
        with tempfile.TemporaryDirectory() as temporary, created(Path(temporary), "workbench", bundle) as interface:
            components = {c["name"]: c for c in interface.call("components", {})["components"]}
        self.assertIsNone(components["Peg"]["placement"])
        self.assertEqual(components["Peg"]["placement_note"], "0 follow members")
        self.assertEqual([p["name"] for p in components["Peg"]["params"]], ["offset", "size"])

    def test_an_unknown_cursor_is_its_own_error(self):
        bundle = json.loads(PROJECTS["lamp-post"].read_text(encoding="utf-8"))
        with tempfile.TemporaryDirectory() as temporary, created(Path(temporary), "lamp-post", bundle) as interface:
            result = interface.call("components", {"cursor": "c0badc0de"})
        self.assertEqual(result["error"]["code"], "invalid_cursor")


if __name__ == "__main__":
    unittest.main()
