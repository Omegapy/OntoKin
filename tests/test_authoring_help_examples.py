"""C286 TASK-012: help examples from the open project (the specification's section D9; REQ-011).

On the workbench, the lamp post and the car's prepared project (closed-exterior), no served card or help topic names
wheel_tire, the car's paint or any other path that the open project does not have: every example path in the served
text is inspected in the open project and found, and the edit help's example path and value are accepted by edit
as they stand. The edit help states the literal form. The committed card and help carry the placeholders and say so
in their first line.
"""
from __future__ import annotations

import json
from pathlib import Path
import re
import tempfile
import unittest

from ontokin.authoring import registry
from ontokin.authoring.interface import AuthoringInterface

ROOT = Path(__file__).resolve().parents[1]
STARTS = ROOT / "docs/engineering/route-comparison-c284/routes/ontokin/starts"
PROJECTS = {"workbench": STARTS / "workbench-assembled.json", "lamp-post": STARTS / "lamp-post-assembled.json",
            "closed-exterior": ROOT / "examples/authoring/closed-exterior/bundle.json"}
FOREIGN = ("wheel_tire", "first.fingers", "panel.color", "the car's", "housing.")
PATH = re.compile(r'\{"path": "([^"]+)"\}')


def served(interface) -> dict:
    texts = {"card": interface.call("card", {})["card"]}
    for topic in sorted(registry.HELP):
        texts[topic] = interface.call("help", {"topic": topic})["text"]
    return texts


class HelpExampleTests(unittest.TestCase):
    def test_every_served_example_is_the_open_projects_own(self):
        for name, path in PROJECTS.items():
            with self.subTest(project=name), tempfile.TemporaryDirectory() as temporary:
                bundle = json.loads(path.read_text(encoding="utf-8"))
                base = Path(temporary)
                with AuthoringInterface.create_project(base / "store", name, bundle, outputs=base / "out") as ui:
                    texts = served(ui)
                    joined = "\n".join(texts.values())
                    for foreign in FOREIGN:
                        self.assertNotIn(foreign, joined)
                    self.assertNotIn("‹object›", joined)
                    self.assertNotIn("‹value›", joined)
                    paths = set(PATH.findall(joined))
                    self.assertTrue(paths, "no example path is served")
                    for example in paths:
                        found = ui.call("inspect", {"selector": {"path": example}, "fields": ["identity"]})
                        self.assertEqual(found.get("total"), 1, (example, found))
                    edit = texts["edit"]
                    path_value = re.search(r'"set": \[\{"path": "([^"]+)", "value": "([^"]+)"\}\]', edit)
                    self.assertIsNotNone(path_value, edit)
                    result = ui.call("edit", {"request_id": f"c286-help-{name}", "expected_revision": ui.accepted(),
                                              "set": [{"path": path_value.group(1), "value": path_value.group(2)}]})
                    self.assertEqual(result["outcome"], "accepted", result)
                    self.assertIn("220[mm], never 220 mm", edit)
                    design = ui.call("design", {})
                    self.assertEqual(path_value.group(1), next(v["path"] for v in design["objects"][0]["values"]
                                                               if v["editable"]))

    def test_the_committed_documents_carry_the_placeholders_and_say_so(self):
        directory = ROOT / "docs/engineering/authoring-interface"
        for document in [directory / "CARD.md", *sorted((directory / "help").glob("*.md"))]:
            first = document.read_text(encoding="utf-8").splitlines()[0]
            self.assertIn("Examples are placeholders", first, document.name)
        edit = (directory / "help/edit.md").read_text(encoding="utf-8")
        self.assertIn('"path": "‹object›.‹parameter›", "value": "‹value›"', edit)
        for document in [directory / "CARD.md", *(directory / "help").glob("*.md")]:
            text = document.read_text(encoding="utf-8")
            for foreign in FOREIGN:
                self.assertNotIn(foreign, text, document.name)


if __name__ == "__main__":
    unittest.main()
