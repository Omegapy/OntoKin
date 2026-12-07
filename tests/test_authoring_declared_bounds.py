"""C286 TASK-022, the review's finding F3: three bounds of the specification's section D10 that no test checked.

An offset given as a source expression has at most 160 characters: one of 160 is accepted, one of 161 is refused as
``invalid_arguments`` and changes nothing. Source text that ``design`` and ``components`` show for one value is cut at
160 characters with ``…``. The default listing offers nine operations.
"""
from __future__ import annotations

import json
from pathlib import Path
import tempfile
import unittest

from ontokin.authoring import interface as interface_module
from ontokin.authoring import registry
from ontokin.authoring.interface import AuthoringInterface

ROOT = Path(__file__).resolve().parents[1]
OFFSET_CHARS = 160  # "Offset given as a source expression"
SHOWN_CHARS = 160  # "Source text shown by design and components for one value", longer cut with …
LISTED = 9  # "Listed operations (default listing)"


def offset_of(length: int) -> str:
    head, tail = "vec3(0[m]", ", 0[m], 0[m])"
    return head + " " * (length - len(head) - len(tail)) + tail


class OffsetExpressionBound(unittest.TestCase):
    def test_an_offset_of_160_characters_is_accepted_and_one_of_161_refused(self):
        with tempfile.TemporaryDirectory(prefix="c286-bounds-") as temporary:
            base = Path(temporary)
            bundle = json.loads((ROOT / "examples/authoring/lamp-post/bundle.json").read_text(encoding="utf-8"))
            with AuthoringInterface.create_project(base / "store", "lamp-post", bundle, outputs=base / "out") as api:
                before = api.accepted()
                request = {"assembly": "lamp_post", "component": "Base", "name": "base"}
                refused = api.call("instantiate", {"request_id": "long", "expected_revision": before, **request,
                                                   "offset": offset_of(OFFSET_CHARS + 1)})
                self.assertEqual(refused["error"]["code"], "invalid_arguments", refused)
                self.assertEqual(api.accepted(), before)
                accepted = api.call("instantiate", {"request_id": "bound", "expected_revision": before, **request,
                                                    "offset": offset_of(OFFSET_CHARS)})
                self.assertEqual(accepted["outcome"], "accepted", accepted)
                self.assertNotEqual(api.accepted(), before)

    def test_the_schema_declares_the_bound(self):
        self.assertEqual(registry.OFFSET["maxLength"], OFFSET_CHARS)
        self.assertEqual(len(offset_of(OFFSET_CHARS)), OFFSET_CHARS)


class ShownSourceBound(unittest.TestCase):
    def test_source_text_is_cut_at_160_characters_with_a_mark(self):
        self.assertEqual(interface_module.SHOWN_SOURCE_CHARS, SHOWN_CHARS)
        kept = "x" * SHOWN_CHARS
        self.assertEqual(interface_module._shown(kept), {"source": kept})
        self.assertEqual(interface_module._binding_text(kept), kept)
        longer = "y" * (SHOWN_CHARS + 1)
        cut = interface_module._shown(longer)
        self.assertEqual((len(cut["source"]), cut["source"][-1], cut["truncated"]), (SHOWN_CHARS, "…", True))
        self.assertEqual(cut["source"][:-1], longer[:SHOWN_CHARS - 1])
        binding = interface_module._binding_text(longer)
        self.assertEqual((len(binding), binding[-1]), (SHOWN_CHARS, "…"))


class ListedOperationsBound(unittest.TestCase):
    def test_the_default_listing_offers_nine_operations(self):
        self.assertEqual(len(registry.operations("model")), LISTED)
        self.assertEqual(len(registry.tool_definitions("model")), LISTED)
        self.assertGreater(len(registry.operations("all")), LISTED)


if __name__ == "__main__":
    unittest.main()
