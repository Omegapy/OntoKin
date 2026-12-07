"""C286 TASK-010 and TASK-013: executed protocol cases of fitted pages and short cursors (section D5; REQ-007).

Each case starts ``python -m ontokin.authoring serve`` with its default listing as a child process and talks to it
with a scripted client: no model. On the workbench's assembled state it repeats, in 0.3's form, the listing of all
objects that 0.2 answered with ``result_too_large`` in C285's attempts (``inspect`` of every object with the field
group ``identity`` and limit 20, 21,684 bytes under 0.2), and receives a fitted page and then every remaining
object once; a cursor sent with another request, and one the adapter does not hold, are each their own error; the
object whose values alone pass the bound is refused as ``result_too_large`` naming the narrower request.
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
C285_REQUEST = {"fields": ["identity"], "limit": 20, "selector": {"kind": "object"}}


def compact_length(value) -> int:
    return len(json.dumps(value, ensure_ascii=False, separators=(",", ":")).encode("utf-8"))


class PagingCases(unittest.TestCase):
    def test_the_listing_that_0_2_refused_is_a_fitted_page_through_the_default_listing(self):
        with tempfile.TemporaryDirectory(prefix="c286-paging-") as temporary:
            base = Path(temporary)
            bundle = json.loads((STARTS / "workbench-assembled.json").read_text(encoding="utf-8"))
            AuthoringInterface.create_project(base / "store", "workbench", bundle, outputs=base / "out").close()
            client = StdioClient.start(store=base / "store", project="workbench", outputs=base / "out",
                                       env={"PATH": "/usr/bin:/bin"}, cwd=ROOT, tools=None)
            try:
                client.initialize()
                first = client.tool("inspect", C285_REQUEST)
                self.assertFalse(first["is_error"], first["structured"])
                page = first["structured"]
                self.assertEqual(page["interface"], "ontokin.author/0.3")
                self.assertLessEqual(compact_length(page), MAX_RESULT_BYTES)
                self.assertLess(len(page["items"]), page["total"])
                self.assertLessEqual(len(page["next_cursor"]), 16)
                paths = [item["path"] for item in page["items"]]
                cursor = page["next_cursor"]
                while cursor is not None:
                    answer = client.tool("inspect", {**C285_REQUEST, "cursor": cursor})
                    self.assertFalse(answer["is_error"], answer["structured"])
                    self.assertLessEqual(compact_length(answer["structured"]), MAX_RESULT_BYTES)
                    paths += [item["path"] for item in answer["structured"]["items"]]
                    cursor = answer["structured"]["next_cursor"]
                self.assertEqual((len(paths), len(set(paths))), (page["total"], page["total"]))
                other = client.tool("inspect", {**C285_REQUEST, "fields": ["identity", "parameters"],
                                                "cursor": page["next_cursor"]})
                self.assertTrue(other["is_error"])
                self.assertEqual((other["structured"]["error"]["code"], other["structured"]["error"]["cause"]),
                                 ("invalid_cursor", "other_request"))
                unknown = client.tool("inspect", {**C285_REQUEST, "cursor": "c12345678"})
                self.assertEqual((unknown["structured"]["error"]["code"], unknown["structured"]["error"]["cause"]),
                                 ("invalid_cursor", "unknown_cursor"))
                self.assertNotIn("items", unknown["structured"])
                alone = client.tool("inspect", {**C285_REQUEST, "fields": ["values"]})
                self.assertTrue(alone["is_error"])
                error = alone["structured"]["error"]
                self.assertEqual((error["code"], error["bound"], error["path"]),
                                 ("result_too_large", MAX_RESULT_BYTES, "workbench"))
                narrower = client.tool("inspect", {"selector": {"path": "workbench.length"}, "fields": ["values"]})
                self.assertFalse(narrower["is_error"], narrower["structured"])
            finally:
                self.assertEqual(client.close(), 0)


if __name__ == "__main__":
    unittest.main()
