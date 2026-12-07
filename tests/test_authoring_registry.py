"""C276 TASK-012: one capability registry generates the card, the help topics and the tool list."""
from __future__ import annotations

import ast
from pathlib import Path
import unittest

from ontokin.authoring import __main__ as entry, registry

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs/engineering/authoring-interface"


class RegistryTests(unittest.TestCase):
    def test_committed_card_and_help_equal_their_regeneration(self):
        generated = entry.generated_docs()
        for name, text in generated.items():
            with self.subTest(name=name):
                self.assertEqual((DOCS / name).read_text(encoding="utf-8"), text)
        committed = {p.relative_to(DOCS).as_posix() for p in (DOCS / "help").glob("*.md")} | {"CARD.md"}
        self.assertEqual(committed, set(generated))

    def test_a_differing_committed_copy_fails_the_check(self):
        import tempfile
        with tempfile.TemporaryDirectory() as temporary:
            target = Path(temporary)
            self.assertEqual(entry.docs_command(target, check=False), 0)
            self.assertEqual(entry.docs_command(target, check=True), 0)
            (target / "CARD.md").write_text("changed by hand\n", encoding="utf-8")
            self.assertEqual(entry.docs_command(target, check=True), 1)

    def test_every_entry_has_exactly_one_state_and_the_interface_is_experimental(self):
        self.assertEqual(registry.INTERFACE["state"], "experimental")
        for name, item in {**registry.OPERATIONS, **registry.FEATURES}.items():
            self.assertIn(item["state"], registry.STATES, name)
        card = registry.card_text("all")
        for name, item in registry.OPERATIONS.items():
            self.assertIn(f"| {name} | {item['state']} |", card)
        self.assertIn("(experimental)", card.splitlines()[0])

    def test_card_names_each_operation_with_its_purpose_and_required_arguments(self):
        card = registry.card_text("all")
        for name, item in registry.OPERATIONS.items():
            required = ", ".join(item["schema"]["required"]) or "none"
            self.assertIn(f"| {item['purpose']} | {required} |", card)

    def test_help_returns_the_named_topic_only(self):
        for topic in registry.HELP:
            text = registry.help_text(topic)
            self.assertTrue(text.startswith(f"# {topic}\n"))
            for other in registry.HELP:
                if other != topic:
                    self.assertNotIn(registry.HELP[other], text)
        with self.assertRaises(KeyError):
            registry.help_text("nothing")

    def test_bindings_are_stated_and_not_derived_from_profile_membership(self):
        source = (ROOT / "ontokin/authoring/registry.py").read_text(encoding="utf-8")
        imported = {node.module for node in ast.walk(ast.parse(source)) if isinstance(node, ast.ImportFrom)}
        imported |= {alias.name for node in ast.walk(ast.parse(source)) if isinstance(node, ast.Import) for alias in node.names}
        self.assertFalse(any("profile_capabilities" in (name or "") for name in imported))
        for name, feature in registry.FEATURES.items():
            for key in ("source_profile", "service_operation", "store", "artifact"):
                self.assertIn(key, feature, name)
        self.assertEqual(registry.INTERFACE["service_binding"], "ontokin.agent/0.2")

    def test_one_tool_per_operation_each_with_an_input_schema(self):
        tools = registry.tool_definitions("all")
        self.assertEqual([t["name"] for t in tools], list(registry.OPERATIONS))
        for tool in tools:
            self.assertEqual(tool["inputSchema"]["type"], "object")
            self.assertFalse(tool["inputSchema"]["additionalProperties"])

    def test_the_model_listing_holds_the_marked_operations_and_the_card_names_them_only(self):
        # C286, section D1: two listings; the card of a listing names its operations and no other.
        marked = [name for name, entry in registry.OPERATIONS.items() if entry["listed"]]
        self.assertEqual([t["name"] for t in registry.tool_definitions("model")], marked)
        self.assertEqual(registry.operations("model"), marked)
        self.assertEqual(registry.operations("all"), list(registry.OPERATIONS))
        for listing in registry.LISTINGS:
            card = registry.card_text(listing)
            named = [line.split("|")[1].strip() for line in card.splitlines()
                     if line.startswith("| ") and not line.startswith("| operation") and not line.startswith("| ---")]
            self.assertEqual(named, registry.operations(listing), listing)
        with self.assertRaises(ValueError):
            registry.operations("everything")

    def test_the_model_listing_shows_lean_schemas_and_no_state_prefix(self):
        # C286, section D1: lean schemas (types, properties, items, enumerations, required) for a model; the
        # whole schemas, which the interface checks, for --tools all.
        bounds = {"minLength", "maxLength", "minItems", "maxItems", "minimum", "maximum", "pattern",
                  "additionalProperties"}

        def keywords(schema):
            found = set(schema)
            for entry in schema.get("properties", {}).values():
                found |= keywords(entry)
            if isinstance(schema.get("items"), dict):
                found |= keywords(schema["items"])
            return found
        lean = {t["name"]: t for t in registry.tool_definitions("model")}
        whole = {t["name"]: t for t in registry.tool_definitions("all")}
        for name, tool in lean.items():
            self.assertFalse(keywords(tool["inputSchema"]) & bounds, name)
            self.assertEqual(tool["inputSchema"], registry.lean_schema(whole[name]["inputSchema"]))
            self.assertEqual(sorted(tool["inputSchema"].get("properties", {})),
                             sorted(registry.OPERATIONS[name]["schema"]["properties"]), name)
            self.assertEqual(tool["inputSchema"].get("required", []), registry.OPERATIONS[name]["schema"]["required"])
            self.assertFalse(tool["description"].startswith("["), name)
            self.assertEqual(whole[name]["inputSchema"], registry.OPERATIONS[name]["schema"])
        self.assertEqual(lean["help"]["inputSchema"]["properties"]["topic"]["enum"], sorted(registry.HELP))

    def test_card_reports_state_supported_behavior_limits_and_known_failures(self):
        card = registry.card_text()
        for label in ("(experimental)", "Supported: ", "Limits: ", "Known failures: "):
            self.assertIn(label, card)
        self.assertTrue(registry.STANDING["known_failures"])

    def test_card_and_help_stay_short(self):
        self.assertLess(len(registry.card_text().encode("utf-8")), 2560)
        for topic in registry.HELP:
            self.assertLess(len(registry.help_text(topic).encode("utf-8")), 1024, topic)

    def test_c282_additions_are_in_the_card_help_and_schemas(self):
        card = registry.card_text()
        self.assertIn("| replace | experimental |", card)
        for word in ("compare_with", "[\"parameters\"]"):
            self.assertIn(word, card)
        self.assertIn("compare_with", registry.help_text("preview"))
        self.assertIn("[\"parameters\"]", registry.help_text("inspect"))
        self.assertIn("not_replaceable", registry.help_text("replace"))
        self.assertEqual(registry.OPERATIONS["replace"]["topic"], "replace")
        self.assertEqual(registry.OPERATIONS["preview"]["schema"]["properties"]["compare_with"], registry.REVISION)
        self.assertEqual(registry.OPERATIONS["replace"]["schema"]["properties"]["set"],
                         registry.OPERATIONS["instantiate"]["schema"]["properties"]["set"])

    def test_materials_help_lists_the_material_subset(self):
        text = registry.help_text("materials")
        # C286, section D9: the committed help names no project's parts; the open project's names replace the
        # placeholders when it is served (test_authoring_help_examples.py).
        for material in ("paint (the project's paint color; 0, 0.35)",
                         "glass (rgba(0.04, 0.06, 0.08, 1); 0, 0.05; the glazing is opaque)",
                         "lamp-clear (rgba(0.92, 0.92, 0.86, 1); 0, 0.1)",
                         "lamp-red (rgba(0.7, 0.05, 0.04, 1); 0, 0.15)",
                         "rubber (rgba(0.05, 0.05, 0.05, 1); 0, 0.9)",
                         "chrome (rgba(0.9, 0.9, 0.92, 1); 1, 0.15)"):
            self.assertIn(material, text)
        for phrase in ("opaque", "three factors", "double-sided", "transparency, transmission or emission",
                       '{"path": "‹object›.‹parameter›"}', "outside 0 to 1 is refused"):
            self.assertIn(phrase, text)


if __name__ == "__main__":
    unittest.main()
