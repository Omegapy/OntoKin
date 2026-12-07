"""C286 TASK-021: the repairs after the missed exit measure on construction (the specification's section D12; REQ-009).

On the workbench and the lamp post of C284, with no parts yet: ``components`` gives the request form of
``instantiate`` on every page, with the open project's examples and the rule that a value names the assembly's value
by its path, never by ``self.``; the purposes of ``components`` and ``instantiate`` say so in the card and the tool
descriptions; each derived value in ``design`` has its path; each part that ``instantiate`` adds carries its bindings
in the change result, short or detailed, as ``design`` shows them for ``edit_revision``, ``offset`` first; a change of
one part stays within D10's 1,000 bytes with them, and where they would pass it, or the result bound, they are left
out and ``changed_parts`` says ``bindings: "left_out"``, the change being accepted all the same; and the next step of
an accepted change with ``detail: true`` names the added parts' bindings.
"""
from __future__ import annotations

import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest import mock

from ontokin.authoring import interface as interface_module
from ontokin.authoring import registry
from ontokin.authoring.interface import AuthoringInterface, compact

ROOT = Path(__file__).resolve().parents[1]
C284 = ROOT / "docs/engineering/route-comparison-c284"
for path in (str(C284 / "assemblies"), str(C284 / "routes/ontokin")):
    if path not in sys.path:
        sys.path.insert(0, path)
import reference  # noqa: E402  (C284's scripted reference, read only)

ONE_PART_BOUND = 1000  # the specification's section D10
CASES = {"workbench": ("workbench", ["leg_front_left", "leg_front_right", "rail_front"], "shelf"),
         "lamp-post": ("lamp_post", ["pole", "crossbar"], "base")}


class Project:
    def __init__(self, name: str, listing: str = "model"):
        self._dir = tempfile.TemporaryDirectory(prefix="c286-d12-")
        base = Path(self._dir.name)
        bundle = json.loads((ROOT / f"examples/authoring/{name}/bundle.json").read_text(encoding="utf-8"))
        self.interface = AuthoringInterface.create_project(base / "store", name, bundle, outputs=base / "out",
                                                           listing=listing)

    def __enter__(self):
        return self

    def __exit__(self, *_):
        self.interface.close()
        self._dir.cleanup()

    def call(self, operation: str, args: dict) -> dict:
        return self.interface.call(operation, args)


def part(name: str, role: str) -> dict:
    arguments = reference.instantiate(name, role)["arguments"]
    return {key: arguments[key] for key in ("component", "name", "offset", "set") if key in arguments}


class RequestFormInComponents(unittest.TestCase):
    def test_components_gives_the_form_with_the_projects_examples(self):
        for name, (obj, _, _) in CASES.items():
            with self.subTest(project=name), Project(name) as project:
                answer = project.call("components", {})
                text = answer["instantiate"]
                design = project.call("design", {})
                first = next(v for v in design["objects"][0]["values"] if v["editable"])
                for said in (f'"assembly": "{obj}"', '"parts"', '"set": [{"param", "value"}]', "1 to 16 parts",
                             f'"{first["path"]}"', f'"{first["source"]}"', "self. is not valid here",
                             "each added part's bindings and bounds", "Refusals: help construction"):
                    self.assertIn(said, text)
                self.assertIn(f'"component": "{answer["components"][0]["name"]}"', text)
                self.assertNotIn("‹", text)

    def test_the_form_stands_on_every_page(self):
        with Project("workbench") as project, mock.patch.object(interface_module, "MAX_RESULT_BYTES", 2600):
            first = project.call("components", {})
            self.assertIn("next_cursor", first, first)
            following = project.call("components", {"cursor": first["next_cursor"]})
            self.assertEqual(following["instantiate"], first["instantiate"])
            self.assertTrue(following["components"])

    def test_the_purposes_point_to_components(self):
        components = registry.OPERATIONS["components"]["purpose"]
        instantiate = registry.OPERATIONS["instantiate"]["purpose"]
        self.assertTrue(components.endswith("and the request form of instantiate."))
        self.assertTrue(instantiate.endswith("components gives the request form."))
        tools = {t["name"]: t for t in registry.tool_definitions("model")}
        card = registry.card_text("model")
        for operation, purpose in (("components", components), ("instantiate", instantiate)):
            self.assertEqual(tools[operation]["description"], purpose)
            self.assertIn(purpose, card)
        self.assertLess(len(card.encode("utf-8")), 2560)


class PathOfADerivedValue(unittest.TestCase):
    def test_each_derived_value_has_its_path(self):
        for name, (obj, _, _) in CASES.items():
            with self.subTest(project=name), Project(name) as project:
                (view,) = project.call("design", {})["objects"]
                self.assertTrue(view["derived"])
                for derived in view["derived"]:
                    self.assertEqual(list(derived)[:2], ["name", "path"])
                    self.assertEqual(derived["path"], f"{obj}.{derived['name']}")
                    self.assertIn("self.", derived["source"])  # the expression stays as written


class BindingsOfTheAddedParts(unittest.TestCase):
    def test_several_parts_carry_their_bindings_as_design_shows_them(self):
        for name, (obj, roles, _) in CASES.items():
            for detail in (False, True):
                with self.subTest(project=name, detail=detail), Project(name) as project:
                    result = project.call("instantiate", {"request_id": "several", "expected_revision":
                                                          project.interface.accepted(), "assembly": obj,
                                                          "parts": [part(name, r) for r in roles],
                                                          **({"detail": True} if detail else {})})
                    self.assertEqual(result["outcome"], "accepted", result)
                    design = project.call("design", {"revision": result["edit_revision"]})
                    shown = {p["path"]: p for p in design["parts"]}
                    items = result["changed_parts"]["items"]
                    self.assertEqual(sorted(i["part"] for i in items), sorted(f"{obj}.{r}" for r in roles))
                    self.assertNotIn("bindings", result["changed_parts"])
                    for item in items:
                        self.assertEqual(item["fields"], ["added"])
                        self.assertEqual(item["bindings"], shown[item["part"]]["bindings"])
                        self.assertEqual(list(item["bindings"])[0], "offset")
                        self.assertEqual(item["bounds"], shown[item["part"]]["bounds"])
                        given = next(p for p in [part(name, r) for r in roles] if f"{obj}.{p['name']}" == item["part"])
                        for entry in given.get("set", []):
                            self.assertEqual(item["bindings"][entry["param"]], entry["value"])

    def test_a_change_of_one_part_stays_within_its_bound_with_bindings(self):
        for name, (obj, _, role) in CASES.items():
            with self.subTest(project=name), Project(name) as project:
                result = project.call("instantiate", {"request_id": "one", "expected_revision":
                                                      project.interface.accepted(), "assembly": obj, **part(name, role)})
                self.assertEqual(result["outcome"], "accepted", result)
                self.assertLessEqual(len(compact(result)), ONE_PART_BOUND, compact(result))
                (item,) = result["changed_parts"]["items"]
                self.assertIn("bindings", item)
                self.assertEqual(len(item["bounds"]), 6)

    def test_bindings_that_would_pass_the_bound_are_left_out_and_the_change_stands(self):
        long = " + 0[mm]" * 8
        values = {"length": "workbench.length", "depth": "workbench.depth", "thickness": "workbench.top_thickness",
                  "elevation": "workbench.leg_length"}
        arguments = {"assembly": "workbench", "component": "Top", "name": "top",
                     "offset": "vec3(0[m]" + " + 0[mm]" * 16 + ", 0[m], 0[m])",
                     "set": [{"param": k, "value": v + long} for k, v in values.items()]}
        with Project("workbench") as project:
            result = project.call("instantiate", {"request_id": "long", "expected_revision":
                                                  project.interface.accepted(), **arguments})
            self.assertEqual(result["outcome"], "accepted", result)
            self.assertNotIn("error", result)
            self.assertLessEqual(len(compact(result)), ONE_PART_BOUND, compact(result))
            self.assertEqual(result["changed_parts"]["bindings"], "left_out")
            (item,) = result["changed_parts"]["items"]
            self.assertNotIn("bindings", item)
            self.assertEqual(len(item["bounds"]), 6)
            design = project.call("design", {})
            top = next(p for p in design["parts"] if p["path"] == "workbench.top")
            self.assertEqual(top["bindings"]["thickness"], "workbench.top_thickness" + long)
            self.assertGreater(len(compact({**result, "changed_parts": {
                **result["changed_parts"], "items": [{**item, "bindings": top["bindings"]}]}})), ONE_PART_BOUND)

    def test_several_parts_over_the_result_bound_leave_their_bindings_out(self):
        with Project("workbench") as project:
            item = {"part": "workbench.a", "fields": ["added"], "bounds": [0, 0, 0, 1, 1, 1],
                    "bindings": {"offset": "x" * 9000}}
            result = {"request_id": "r", "outcome": "accepted", "changed_parts": {
                "items": [dict(item), {**item, "part": "workbench.b"}], "total": 2, "cursor": None}}
            args = {"parts": [{"component": "Top", "name": "a", "offset": [0, 0, 0]},
                              {"component": "Top", "name": "b", "offset": [0, 0, 0]}]}
            fitted = project.interface._fit_bindings("instantiate", args, result)
            self.assertEqual(fitted["changed_parts"]["bindings"], "left_out")
            self.assertTrue(all("bindings" not in i and i["bounds"] for i in fitted["changed_parts"]["items"]))
            small = {"request_id": "r", "outcome": "accepted", "changed_parts": {
                "items": [{**item, "bindings": {"offset": "vec3(0[m], 0[m], 0[m])"}}], "total": 1, "cursor": None}}
            kept = project.interface._fit_bindings("instantiate", args, small)
            self.assertNotIn("bindings", kept["changed_parts"])
            self.assertIn("bindings", kept["changed_parts"]["items"][0])


class NextStepNamesTheBindings(unittest.TestCase):
    def test_the_detailed_next_step_names_the_added_parts_bindings(self):
        texts = {"model": "Applied: changed_parts holds each changed part's bounds and each added part's bindings; "
                          "preview renders the result.",
                 "all": "Call preview to look at the result, or inspect a changed part."}
        for listing, text in texts.items():
            with self.subTest(listing=listing), Project("lamp-post", listing) as project:
                result = project.call("instantiate", {"request_id": "detail", "detail": True, "assembly": "lamp_post",
                                                      "expected_revision": project.interface.accepted(),
                                                      **part("lamp-post", "pole")})
                self.assertEqual((result["outcome"], result["next"]), ("accepted", text), result)
                self.assertIn("bindings", result["changed_parts"]["items"][0])


if __name__ == "__main__":
    unittest.main()
