"""C286 TASK-022, the review's finding F1: executed protocol cases of ``components`` (the specification's sections D3,
D10 and D12; REQ-005, REQ-014).

Each case starts ``python -m ontokin.authoring serve`` with its default listing (the model's) as a child process and
talks to it with a scripted client: no model. The cases: the default listing offers nine operations, components among
them; on the workbench with no parts yet, ``components`` answers in one page within the result bound with every
placeable component, its parameters and its placement, and the request form of ``instantiate`` with the open
project's examples; a cursor of another request, an unknown cursor and an argument that the schema does not have are
each refused with their own code, and the same call without them then answers as before.
"""
from __future__ import annotations

import json
from pathlib import Path
import tempfile
import unittest

from authoring_support import ROOT
from ontokin.authoring.interface import MAX_RESULT_BYTES, AuthoringInterface
from ontokin.authoring.mcp_client import StdioClient

LISTED_OPERATIONS = 9  # the specification's section D10, "Listed operations (default listing)"


class Adapter:
    def __init__(self, project: str, bundle_path: Path):
        self._dir = tempfile.TemporaryDirectory(prefix="c286-components-")
        self.base = Path(self._dir.name)
        bundle = json.loads(bundle_path.read_text(encoding="utf-8"))
        AuthoringInterface.create_project(self.base / "store", project, bundle, outputs=self.base / "out").close()
        self.client = StdioClient.start(store=self.base / "store", project=project, outputs=self.base / "out",
                                        env={"PATH": "/usr/bin:/bin"}, cwd=ROOT, tools=None)

    def __enter__(self):
        self.client.initialize()
        return self

    def __exit__(self, *_):
        self.client.close()
        self._dir.cleanup()

    def call(self, name, arguments=None):
        return self.client.tool(name, arguments or {})


def size(result: dict) -> int:
    return len(json.dumps(result, ensure_ascii=False, separators=(",", ":")).encode())


class ComponentsCases(unittest.TestCase):
    def test_the_workbench_components_in_one_answer_through_the_default_listing(self):
        with Adapter("workbench", ROOT / "examples/authoring/workbench/bundle.json") as adapter:
            reply, _ = adapter.client.request("tools/list")
            names = [t["name"] for t in reply["result"]["tools"]]
            self.assertEqual(len(names), LISTED_OPERATIONS, names)
            self.assertIn("components", names)
            answer = adapter.call("components")
            self.assertFalse(answer["is_error"], answer)
            result = answer["structured"]
            self.assertEqual(result["interface"], "ontokin.author/0.3")
            self.assertLessEqual(size(result), MAX_RESULT_BYTES)
            self.assertNotIn("next_cursor", result)
            self.assertEqual(result["total"], len(result["components"]))
            self.assertIn("Leg", [c["name"] for c in result["components"]])
            for component in result["components"]:
                self.assertIn("offset", [p["name"] for p in component["params"]])
                self.assertIn("self.offset", component["placement"])
            form = result["instantiate"]
            self.assertIn('"assembly": "workbench"', form)
            self.assertIn("self. is not valid here", form)
            self.assertNotIn("‹", form)

    def test_wrong_cursors_and_arguments_each_refused_then_the_same_answer(self):
        with Adapter("static-assembly", ROOT / "examples/authoring/static-assembly/bundle.json") as adapter:
            first = adapter.call("components")
            self.assertFalse(first["is_error"], first)
            design = adapter.call("design")["structured"]
            self.assertIn("next_cursor", design)
            other = adapter.call("components", {"cursor": design["next_cursor"]})
            self.assertTrue(other["is_error"])
            self.assertEqual(other["structured"]["error"]["code"], "invalid_cursor")
            self.assertIn("another request", other["structured"]["error"]["message"])
            unknown = adapter.call("components", {"cursor": "cffffffff"})
            self.assertTrue(unknown["is_error"])
            self.assertEqual(unknown["structured"]["error"]["code"], "invalid_cursor")
            self.assertIn("not issued", unknown["structured"]["error"]["message"])
            extra = adapter.call("components", {"revision": design["revision"]})
            self.assertTrue(extra["is_error"])
            self.assertEqual(extra["structured"]["error"]["code"], "invalid_arguments")
            again = adapter.call("components")
            self.assertFalse(again["is_error"], again)
            self.assertEqual(again["structured"]["components"], first["structured"]["components"])
            self.assertEqual(again["structured"]["revision"], first["structured"]["revision"])


if __name__ == "__main__":
    unittest.main()
