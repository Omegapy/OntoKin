"""C286 TASK-006 and TASK-013: executed protocol cases of ``design`` (the specification's section D2).

Each case starts ``python -m ontokin.authoring serve`` with its default listing (the model's) as a child process
and talks to it with a scripted client: no model. The cases: the design of the assembled workbench in one answer;
the static assembly of C277 page by page through short cursors; a cursor of another request and an unknown one,
each its own error; a revision that the project does not hold.
"""
from __future__ import annotations

import json
from pathlib import Path
import tempfile
import unittest

from authoring_support import ROOT
from ontokin.authoring.interface import MAX_RESULT_BYTES, AuthoringInterface
from ontokin.authoring.mcp_client import StdioClient

STARTS = ROOT / "docs/engineering/route-comparison-c284/routes/ontokin/starts"


class Adapter:
    def __init__(self, project: str, bundle_path: Path):
        self._dir = tempfile.TemporaryDirectory(prefix="c286-design-")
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


class DesignCases(unittest.TestCase):
    def test_the_workbench_in_one_answer_through_the_default_listing(self):
        with Adapter("workbench", STARTS / "workbench-assembled.json") as adapter:
            reply, _ = adapter.client.request("tools/list")
            self.assertIn("design", [t["name"] for t in reply["result"]["tools"]])
            answer = adapter.call("design")
            self.assertFalse(answer["is_error"])
            result = answer["structured"]
            self.assertEqual(result["interface"], "ontokin.author/0.3")
            self.assertEqual((result["parts_total"], len(result["parts"])), (10, 10))
            self.assertNotIn("next_cursor", result)
            self.assertLessEqual(len(json.dumps(result, ensure_ascii=False, separators=(",", ":")).encode()),
                                 MAX_RESULT_BYTES)
            self.assertTrue(all(len(p["bounds"]) == 6 for p in result["parts"]))

    def test_the_static_assembly_page_by_page_and_wrong_cursors(self):
        with Adapter("static-assembly", ROOT / "examples/authoring/static-assembly/bundle.json") as adapter:
            first = adapter.call("design")["structured"]
            seen, page = [p["path"] for p in first["parts"]], first
            while "next_cursor" in page:
                answer = adapter.call("design", {"cursor": page["next_cursor"]})
                self.assertFalse(answer["is_error"])
                page = answer["structured"]
                seen += [p["path"] for p in page["parts"]]
            self.assertEqual((len(seen), len(set(seen))), (first["parts_total"], first["parts_total"]))
            other = adapter.call("design", {"cursor": first["next_cursor"], "revision": first["revision"]})
            self.assertTrue(other["is_error"])
            self.assertEqual(other["structured"]["error"]["code"], "invalid_cursor")
            unknown = adapter.call("design", {"cursor": "cffffffff"})
            self.assertEqual(unknown["structured"]["error"]["code"], "invalid_cursor")
            missing = adapter.call("design", {"revision": "sha256:" + "0" * 64})
            self.assertEqual(missing["structured"]["error"]["code"], "not_found")
            again = adapter.call("design")["structured"]
            self.assertEqual([p["path"] for p in again["parts"]], [p["path"] for p in first["parts"]])


if __name__ == "__main__":
    unittest.main()
