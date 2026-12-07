"""C286 TASK-011 and TASK-013: executed protocol cases of the short change result and the literal form (sections D6
and D7; REQ-008, REQ-009).

Each case starts ``python -m ontokin.authoring serve`` with its default listing as a child process and talks to it
with a scripted client: no model. On the lamp post's empty starting state one part is added: the result is short
(at most 1,000 bytes, no handle, URI or path) and gives the part's bounds; ``detail: true`` gives the handles. An
edit with ``220 mm`` is refused, its first diagnostic is ``literal_form`` naming ``220[mm]``, and the accepted
revision is unchanged.
"""
from __future__ import annotations

import json
from pathlib import Path
import sys
import tempfile
import unittest

from authoring_support import ROOT
from ontokin.authoring.interface import AuthoringInterface
from ontokin.authoring.mcp_client import StdioClient

C284 = ROOT / "docs/engineering/route-comparison-c284"
for path in (str(C284 / "assemblies"), str(C284 / "routes/ontokin")):
    if path not in sys.path:
        sys.path.insert(0, path)
import reference  # noqa: E402  (C284's scripted reference, read only)

SHORT = {"interface", "operation", "request_id", "outcome", "edit_revision", "accepted_revision", "source_changes",
         "changed_parts"}


def compact_length(value) -> int:
    return len(json.dumps(value, ensure_ascii=False, separators=(",", ":")).encode("utf-8"))


class ResultCases(unittest.TestCase):
    def test_a_short_result_with_bounds_detail_on_request_and_the_literal_form(self):
        with tempfile.TemporaryDirectory(prefix="c286-results-") as temporary:
            base = Path(temporary)
            bundle = json.loads((ROOT / "examples/authoring/lamp-post/bundle.json").read_text(encoding="utf-8"))
            AuthoringInterface.create_project(base / "store", "lamp-post", bundle, outputs=base / "out").close()
            client = StdioClient.start(store=base / "store", project="lamp-post", outputs=base / "out",
                                       env={"PATH": "/usr/bin:/bin"}, cwd=ROOT, tools=None)
            try:
                client.initialize()
                start = client.tool("design", {})["structured"]["accepted_revision"]
                arguments = reference.instantiate("lamp-post", "pole")["arguments"]
                added = client.tool("instantiate", {"request_id": "c286-results-pole", "expected_revision": start,
                                                    **{k: arguments[k] for k in ("assembly", "component", "name",
                                                                                 "offset", "set")}})
                self.assertFalse(added["is_error"], added["structured"])
                result = added["structured"]
                self.assertEqual((result["outcome"], set(result)), ("accepted", SHORT))
                self.assertLessEqual(compact_length(result), 1000)
                (part,) = result["changed_parts"]["items"]
                self.assertEqual((part["part"], len(part["bounds"])), ("lamp_post.pole", 6))
                design = client.tool("design", {})["structured"]
                self.assertEqual(part["bounds"], next(p["bounds"] for p in design["parts"] if p["path"] == "lamp_post.pole"))
                accepted = result["accepted_revision"]
                detailed = client.tool("edit", {"request_id": "c286-results-detail", "expected_revision": accepted,
                                                "detail": True,
                                                "set": [{"path": "lamp_post.pole_height", "value": "2900[mm]"}]})
                self.assertEqual(sorted(detailed["structured"]["handles"]), ["glb", "inspect", "semantic"])
                self.assertEqual(detailed["structured"]["base_revision"], accepted)
                accepted = detailed["structured"]["accepted_revision"]
                spaced = client.tool("edit", {"request_id": "c286-results-spaced", "expected_revision": accepted,
                                              "set": [{"path": "lamp_post.pole_height", "value": "220 mm"}]})
                refused = spaced["structured"]
                self.assertEqual((refused["outcome"], refused["accepted_revision"]), ("refused", accepted))
                first = refused["diagnostics"]["items"][0]
                self.assertEqual((first["code"], first["accepted_form"], first["path"]),
                                 ("literal_form", "220[mm]", "lamp_post.pole_height"))
                self.assertEqual(client.tool("design", {})["structured"]["accepted_revision"], accepted)
            finally:
                self.assertEqual(client.close(), 0)


if __name__ == "__main__":
    unittest.main()
