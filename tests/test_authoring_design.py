"""C286 TASK-006: the design view ``design`` (the specification's section D2; REQ-004, REQ-009).

On the assembled workbench and lamp post of C284: one call returns the objects, every authored value with the
path by which it is edited, every derived value with its expression and evaluated value, and every part with its
component, bindings and bounds, within 16,384 bytes and with nothing else. The view's paths and texts are taken by
edit as they stand. Without the revision's GLB no part carries bounds. C277's static assembly is paged.
"""
from __future__ import annotations

import json
from pathlib import Path
import re
import tempfile
import unittest

from ontokin.authoring import bounds
from ontokin.authoring.interface import MAX_RESULT_BYTES, AuthoringInterface, LostResponse, compact

ROOT = Path(__file__).resolve().parents[1]
STARTS = ROOT / "docs/engineering/route-comparison-c284/routes/ontokin/starts"
ASSEMBLIES = {"workbench": ("workbench", "Workbench", 10), "lamp-post": ("lamp_post", "LampPost", 6)}
HEAD = {"interface", "operation", "project", "revision", "accepted_revision", "profile", "parts_total", "objects",
        "bounds", "parts"}


def assembled(base: Path, name: str) -> AuthoringInterface:
    bundle = json.loads((STARTS / f"{name}-assembled.json").read_text(encoding="utf-8"))
    return AuthoringInterface.create_project(base / "store", name, bundle, outputs=base / "out")


def declared(interface, object_name):
    """The param and derive members that the assembly's class declares, read from the stored source."""
    raw = interface.service.read_program(interface.project, interface.accepted()).entry.raw.decode("utf-8")
    params = re.findall(r"public param (\w+) @", raw.split("public class ")[-1])
    derives = re.findall(r"public derive (\w+) @", raw.split("public class ")[-1])
    return params, derives


class DesignViewTests(unittest.TestCase):
    def test_one_call_returns_the_whole_design_of_both_assembled_states(self):
        for name, (obj, cls, count) in ASSEMBLIES.items():
            with self.subTest(assembly=name), tempfile.TemporaryDirectory() as temporary:
                with assembled(Path(temporary), name) as interface:
                    result = interface.call("design", {})
                    params, derives = declared(interface, obj)
                self.assertNotIn("error", result)
                self.assertLessEqual(len(compact(result)), MAX_RESULT_BYTES)
                self.assertEqual(set(result), HEAD)
                self.assertEqual((result["profile"], result["parts_total"], len(result["parts"])),
                                 ("parametric-0.1", count, count))
                self.assertEqual(result["bounds"], {"unit": "mm", "frame": "scene", "state": "ready"})
                (view,) = result["objects"]
                self.assertEqual((view["name"], view["class"]), (obj, cls))
                self.assertEqual([v["name"] for v in view["values"]], params)
                for value in view["values"]:
                    self.assertEqual(value["path"], f"{obj}.{value['name']}")
                    self.assertTrue(value["editable"])
                    self.assertRegex(value["source"], r"^-?[0-9.]+(\[[a-z]+\])?$")
                self.assertEqual([d["name"] for d in view["derived"]], derives)
                for derived in view["derived"]:
                    self.assertIn("self.", derived["source"])
                    self.assertRegex(derived["value"], r"^-?[0-9.]+\[mm\]$")
                for part in result["parts"]:
                    self.assertEqual(set(part), {"path", "component", "bindings", "bounds"})
                    self.assertTrue(part["path"].startswith(obj + "."))
                    self.assertIn("offset", part["bindings"])
                    self.assertEqual(len(part["bounds"]), 6)
                    self.assertTrue(all(lo <= hi for lo, hi in zip(part["bounds"][:3], part["bounds"][3:])))

    def test_the_views_paths_and_texts_are_taken_by_edit_as_they_stand(self):
        with tempfile.TemporaryDirectory() as temporary, assembled(Path(temporary), "workbench") as interface:
            view = interface.call("design", {})["objects"][0]
            for index, value in enumerate(view["values"]):
                result = interface.call("edit", {"request_id": f"c286-design-same-{index}",
                                                 "expected_revision": interface.accepted(),
                                                 "set": [{"path": value["path"], "value": value["source"]}]})
                self.assertEqual(result["outcome"], "accepted", (value, result))
            length = next(v for v in view["values"] if v["name"] == "length")
            number, unit = re.match(r"^([0-9.]+)(\[[a-z]+\])$", length["source"]).groups()
            changed = f"{int(float(number)) - 100}{unit}"
            result = interface.call("edit", {"request_id": "c286-design-changed", "expected_revision": interface.accepted(),
                                             "set": [{"path": length["path"], "value": changed}]})
            self.assertEqual(result["outcome"], "accepted", result)
            after = interface.call("design", {})
            self.assertEqual(next(v for v in after["objects"][0]["values"] if v["name"] == "length")["source"], changed)
            top = next(p for p in after["parts"] if p["path"] == "workbench.top")
            self.assertEqual(top["bounds"][3] - top["bounds"][0], float(number) - 100)
            spans = {d["name"]: d["value"] for d in after["objects"][0]["derived"]}
            self.assertEqual(spans["span_x"], "1340[mm]")

    def test_without_the_revisions_glb_no_part_carries_bounds(self):
        with tempfile.TemporaryDirectory() as temporary:
            base = Path(temporary)
            assembled(base, "workbench").close()
            interface = AuthoringInterface(base / "store", "workbench", base / "out")
            service = interface.service

            def lossy(request):
                if request["operation"] == "export":
                    raise LostResponse()
                return service.handle(request)
            interface._transport = lossy
            try:
                result = interface.call("design", {})
            finally:
                interface.close()
            self.assertEqual(result["bounds"]["state"], "not_ready")
            self.assertEqual(len(result["parts"]), 10)
            self.assertFalse(any("bounds" in part for part in result["parts"]))

    def test_detail_adds_the_glb_and_sidecar_handles(self):
        with tempfile.TemporaryDirectory() as temporary, assembled(Path(temporary), "lamp-post") as interface:
            result = interface.call("design", {"detail": True})
            self.assertEqual({k: h["state"] for k, h in result["handles"].items()}, {"glb": "ready", "semantic": "ready"})
            self.assertNotIn("handles", interface.call("design", {}))

    def test_the_static_assembly_is_paged_and_every_part_comes_once(self):
        bundle = json.loads((ROOT / "examples/authoring/static-assembly/bundle.json").read_text(encoding="utf-8"))
        with tempfile.TemporaryDirectory() as temporary:
            base = Path(temporary)
            with AuthoringInterface.create_project(base / "store", "static-assembly", bundle,
                                                   outputs=base / "out") as interface:
                first = interface.call("design", {})
                self.assertNotIn("error", first)
                self.assertIn("objects", first)
                self.assertLessEqual(len(compact(first)), MAX_RESULT_BYTES)
                self.assertLess(len(first["parts"]), first["parts_total"])
                self.assertLessEqual(len(first["next_cursor"]), 16)
                seen, page = [p["path"] for p in first["parts"]], first
                while "next_cursor" in page:
                    page = interface.call("design", {"cursor": page["next_cursor"]})
                    self.assertNotIn("error", page)
                    self.assertNotIn("objects", page)
                    self.assertEqual(page["revision"], first["revision"])
                    self.assertLessEqual(len(compact(page)), MAX_RESULT_BYTES)
                    seen += [p["path"] for p in page["parts"]]
                self.assertEqual(len(seen), first["parts_total"])
                self.assertEqual(len(set(seen)), len(seen))
                self.assertIn('exterior.wheels["front-left"]', seen)
                self.assertIn("exterior.roof", seen)
                wrong = interface.call("design", {"cursor": first["next_cursor"], "detail": True})
                self.assertEqual((wrong["error"]["code"], wrong["error"]["cause"]), ("invalid_cursor", "other_request"))
                unknown = interface.call("design", {"cursor": "c00000000"})
                self.assertEqual((unknown["error"]["code"], unknown["error"]["cause"]), ("invalid_cursor", "unknown_cursor"))
                self.assertIn("without cursor", unknown["error"]["next"])

    def test_part_bounds_follow_the_reader(self):
        with tempfile.TemporaryDirectory() as temporary, assembled(Path(temporary), "lamp-post") as interface:
            result = interface.call("design", {})
            _, nodes = interface._bounds_nodes(result["revision"])
            for part in result["parts"]:
                self.assertEqual(part["bounds"], bounds.part_bounds(nodes, part["path"]))


if __name__ == "__main__":
    unittest.main()
