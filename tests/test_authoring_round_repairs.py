"""C286 TASK-018: the repairs of the development round (the specification's section D11; REQ-009).

On the assembled workbench of C284: the purpose of ``replace`` states its rules; a replacement refused before
submission names every problem of its arguments in one refusal, and a refusal of ``set`` names every parameter that
cannot be set; ``inspect`` refuses a field group that the service does not support, or one named twice, as
``invalid_arguments`` naming the groups and pointing to ``design``; and in the default listing the next step of an
accepted change with ``detail: true`` points to ``changed_parts`` and no longer to ``design``, while ``--tools all``
keeps 0.2's; and a replacement's result gives the new part's bindings as ``design`` shows them (the amendment).
"""
from __future__ import annotations

import json
from pathlib import Path
import tempfile
import unittest

from ontokin.agent_protocol import FIELDS as SERVICE_FIELDS
from ontokin.authoring import registry
from ontokin.authoring.interface import AuthoringInterface

ROOT = Path(__file__).resolve().parents[1]
ASSEMBLED = ROOT / "docs/engineering/route-comparison-c284/routes/ontokin/starts/workbench-assembled.json"
FOOT = {"param": "foot", "value": "40[mm]"}


class Workbench:
    def __init__(self, listing: str = "model"):
        self._dir = tempfile.TemporaryDirectory(prefix="c286-repairs-")
        base = Path(self._dir.name)
        bundle = json.loads(ASSEMBLED.read_text(encoding="utf-8"))
        self.interface = AuthoringInterface.create_project(base / "store", "workbench", bundle, outputs=base / "out",
                                                           listing=listing)

    def __enter__(self):
        return self

    def __exit__(self, *_):
        self.interface.close()
        self._dir.cleanup()

    def call(self, operation: str, args: dict) -> dict:
        return self.interface.call(operation, args)

    def replace(self, request_id: str, **fields) -> dict:
        return self.call("replace", {"request_id": request_id, "expected_revision": self.interface.accepted(),
                                     "assembly": "workbench", "part": "leg_front_left", "component": "LegTapered",
                                     **fields})


class ReplacePurpose(unittest.TestCase):
    def test_the_purpose_states_the_rules_of_replace(self):
        purpose = registry.OPERATIONS["replace"]["purpose"]
        for rule in ("name is new (not part)", "the old offset is kept (set takes no offset)",
                     "values of the same name and type are carried"):
            self.assertIn(rule, purpose)
        tools = {t["name"]: t for t in registry.tool_definitions("model")}
        self.assertEqual(tools["replace"]["description"], purpose)
        self.assertIn(purpose, registry.card_text("model"))
        self.assertLess(len(registry.card_text("model").encode("utf-8")), 2560)


class EveryProblemInOneRefusal(unittest.TestCase):
    def test_a_name_equal_to_part_and_offset_in_set_are_named_together(self):
        with Workbench() as bench:
            before = bench.interface.accepted()
            refused = bench.replace("both", name="leg_front_left",
                                    set=[{"param": "offset", "value": "vec3(0[m], 0[m], 0[m])"}, FOOT])
            self.assertEqual((refused["outcome"], refused["reason"], refused["submitted"]),
                             ("refused", "invalid_arguments", False), refused)
            items = refused["diagnostics"]["items"]
            self.assertEqual([i["code"] for i in items], ["invalid_arguments", "not_instantiable"])
            self.assertIn("name must differ", items[0]["message"])
            self.assertIn("'offset'", items[1]["message"])
            self.assertEqual(refused["diagnostics"]["total"], 2)
            self.assertEqual(bench.interface.accepted(), before)
            accepted = bench.replace("fixed", name="leg_front_left_tapered", set=[FOOT])
            self.assertEqual(accepted["outcome"], "accepted", accepted)

    def test_every_parameter_that_cannot_be_set_is_named(self):
        with Workbench() as bench:
            refused = bench.replace("params", name="leg_front_left_tapered",
                                    set=[{"param": "offset", "value": "vec3(0[m], 0[m], 0[m])"},
                                         {"param": "parent_frame", "value": "self.frame"}, FOOT,
                                         {"param": "no_such", "value": "1"}])
            self.assertEqual(refused["reason"], "not_instantiable", refused)
            messages = [i["message"] for i in refused["diagnostics"]["items"]]
            self.assertEqual(len(messages), 3, messages)
            for name in ("'offset'", "'parent_frame'", "'no_such'"):
                self.assertTrue(any(name in m for m in messages), (name, messages))

    def test_one_problem_keeps_its_single_diagnostic(self):
        with Workbench() as bench:
            refused = bench.replace("one", name="leg_front_left", set=[FOOT])
            self.assertEqual(refused["diagnostics"]["total"], 1)
            self.assertEqual(refused["next"], "Choose a new name; the old part's key ends with the replacement.")


class FieldGroups(unittest.TestCase):
    def test_the_groups_are_the_services_and_parameters(self):
        self.assertEqual(set(AuthoringInterface.FIELD_GROUPS[:-1]), set(SERVICE_FIELDS))
        self.assertEqual(AuthoringInterface.FIELD_GROUPS[-1], "parameters")

    def test_an_unknown_or_repeated_group_is_the_interfaces_refusal_naming_the_groups(self):
        with Workbench() as bench:
            for fields, said in ((["bindings"], "'bindings' is not a field group of inspect"),
                                 (["values", "values"], "The field group 'values' is named twice")):
                with self.subTest(fields=fields):
                    error = bench.call("inspect", {"selector": {"path": "workbench.leg_front_left"},
                                                   "fields": fields})["error"]
                    self.assertEqual(error["code"], "invalid_arguments", error)
                    self.assertTrue(error["message"].startswith(said), error)
                    for group in AuthoringInterface.FIELD_GROUPS:
                        self.assertIn(group, error["message"])
                    self.assertIn("design gives each part's bindings and bounds", error["next"])
                    self.assertEqual(error["argument"], "arguments.fields")
            good = bench.call("inspect", {"selector": {"path": "workbench.leg_front_left"}, "fields": ["identity"]})
            self.assertNotIn("error", good)


class NextStepOfAnAcceptedChange(unittest.TestCase):
    def test_the_default_listing_points_to_changed_parts_and_design(self):
        # D11 item 4 (amended), and D12 item 4: the text names each added part's bindings too.
        texts = {"model": "Applied: changed_parts holds each changed part's bounds and each added part's bindings; "
                          "preview renders the result.",
                 "all": "Call preview to look at the result, or inspect a changed part."}
        for listing, text in texts.items():
            with self.subTest(listing=listing), Workbench(listing) as bench:
                result = bench.call("edit", {"request_id": "detailed", "expected_revision": bench.interface.accepted(),
                                             "set": [{"path": "workbench.top_thickness", "value": "45[mm]"}],
                                             "detail": True})
                self.assertEqual((result["outcome"], result["next"]), ("accepted", text), result)
                if listing == "model":
                    self.assertNotIn("inspect", result["next"])
                    self.assertNotIn("design", result["next"])  # amended: design is not pointed to


class BindingsOfTheNewPart(unittest.TestCase):
    def test_the_replacement_gives_the_new_parts_bindings_as_design_shows_them(self):
        for detail in (False, True):
            with self.subTest(detail=detail), Workbench() as bench:
                result = bench.replace("bindings", name="leg_front_left_tapered", set=[FOOT],
                                       **({"detail": True} if detail else {}))
                self.assertEqual(result["outcome"], "accepted", result)
                bindings = result["replacement"]["bindings"]
                self.assertEqual(list(bindings)[0], "offset")
                self.assertEqual(bindings["foot"], "40[mm]")
                for carried in result["replacement"]["carried"]:
                    self.assertIn(carried, bindings)
                design = bench.call("design", {"revision": result["edit_revision"]})
                part = next(p for p in design["parts"] if p["path"] == "workbench.leg_front_left_tapered")
                self.assertEqual(bindings, part["bindings"])


if __name__ == "__main__":
    unittest.main()
