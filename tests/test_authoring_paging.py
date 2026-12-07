"""C286 TASK-010: fitted pages and short cursors (the specification's section D5; REQ-007).

Every operation that returns a list answers a request whose full answer would pass 16,384 bytes with the largest
page of whole items that fits, the total and a short cursor; the following pages give every remaining item once.
``result_too_large`` remains only for one item that alone passes the bound, and it names the narrower request. A
cursor is at most 16 characters, belongs to the request that received it, and a cursor of another request or one
the interface does not hold is the error ``invalid_cursor``, never ``service_error`` or items of another listing.
"""
from __future__ import annotations

import json
from pathlib import Path
import tempfile
import unittest

from authoring_support import TARGET, V1_VALUE, Project, rack100_bundle
from ontokin.authoring.interface import CURSORS_HELD, MAX_RESULT_BYTES, AuthoringInterface, compact

ROOT = Path(__file__).resolve().parents[1]
STARTS = ROOT / "docs/engineering/route-comparison-c284/routes/ontokin/starts"
CURSOR_LENGTH = 16  # the specification's section D10


def assembled(base: Path, name: str) -> AuthoringInterface:
    bundle = json.loads((STARTS / f"{name}-assembled.json").read_text(encoding="utf-8"))
    return AuthoringInterface.create_project(base / "store", name, bundle, outputs=base / "out")


def walk(test, call, operation, args, key="items", cursor_key="next_cursor"):
    """Every page of a listing, each checked against the bound; the items in order and the last page."""
    page = call(operation, args)
    test.assertNotIn("error", page, page)
    items, pages = list(page[key]), 1
    while page[cursor_key] is not None:
        test.assertLessEqual(len(page[cursor_key]), CURSOR_LENGTH)
        test.assertRegex(page[cursor_key], r"^c[0-9a-f]+$")
        page = call(operation, {**args, "cursor": page[cursor_key]})
        test.assertNotIn("error", page, page)
        test.assertLessEqual(len(compact(page)), MAX_RESULT_BYTES)
        items += page[key]
        pages += 1
    return items, page, pages


class FittedPageTests(unittest.TestCase):
    def test_the_listings_that_0_2_refused_are_fitted_pages_on_the_workbench(self):
        # C285's attempts on the workbench received result_too_large for these listings (21,684 and 39,170 bytes).
        with tempfile.TemporaryDirectory() as temporary, assembled(Path(temporary), "workbench") as interface:
            for fields in (["identity"], ["identity", "parameters"]):
                with self.subTest(fields=fields):
                    args = {"selector": {"kind": "object"}, "fields": fields, "limit": 20}
                    first = interface.call("inspect", args)
                    self.assertNotIn("error", first)
                    self.assertLessEqual(len(compact(first)), MAX_RESULT_BYTES)
                    self.assertLess(len(first["items"]), first["total"])
                    items, last, pages = walk(self, interface.call, "inspect", args)
                    self.assertGreater(pages, 1)
                    paths = [item["path"] for item in items]
                    self.assertEqual(len(paths), last["total"])
                    self.assertEqual(len(set(paths)), len(paths))
                    self.assertEqual(last["revision"], first["revision"])

    def test_the_page_is_the_largest_that_fits(self):
        with tempfile.TemporaryDirectory() as temporary, assembled(Path(temporary), "workbench") as interface:
            args = {"selector": {"kind": "object"}, "fields": ["identity"], "limit": 20}
            first = interface.call("inspect", args)
            whole = interface.call("inspect", {**args, "limit": len(first["items"]) + 1})
            # One more item would not fit: the service's own page of one more item is refused as too large or
            # comes back fitted to the same number.
            self.assertEqual(len(whole.get("items", first["items"])), len(first["items"]))
            self.assertEqual([i["path"] for i in whole["items"]], [i["path"] for i in first["items"]])

    def test_one_item_alone_over_the_bound_names_the_narrower_request(self):
        with tempfile.TemporaryDirectory() as temporary, assembled(Path(temporary), "workbench") as interface:
            result = interface.call("inspect", {"selector": {"kind": "object"}, "fields": ["values"], "limit": 20})
            error = result["error"]
            self.assertEqual((error["code"], error["bound"], error["path"]), ("result_too_large", MAX_RESULT_BYTES,
                                                                              "workbench"))
            self.assertIn('{"path": "workbench.<parameter>"}', error["next"])
            narrow = interface.call("inspect", {"selector": {"path": "workbench.length"}, "fields": ["values"]})
            self.assertNotIn("error", narrow)

    def test_a_large_listing_of_the_rack_in_pages_without_service_error(self):
        with Project(rack100_bundle()) as project:
            args = {"selector": {"kind": "object"}, "fields": ["identity", "values"], "limit": 20}
            items, last, pages = walk(self, project.call, "inspect", args)
            self.assertEqual(len(items), 100)
            self.assertEqual(len({tuple(i["element_id"]) for i in items}), 100)
            self.assertGreater(pages, 5)

    def test_discovery_in_short_cursors(self):
        with Project() as project:
            items, last, _ = walk(self, project.call, "discover", {"filter": "Length", "limit": 2})
            self.assertEqual(len(items), last["total"])
            self.assertEqual(len({item["id"] for item in items}), len(items))

    def test_changed_parts_in_short_cursors(self):
        with Project(rack100_bundle()) as project:
            result = project.call("edit", {"request_id": "c286-paging-many", "expected_revision": project.accepted(),
                                           "set": [{"path": 'first.fingers["middle"].length', "value": V1_VALUE}]})
            self.assertEqual(result["outcome"], "accepted", result)
            parts = result["changed_parts"]
            first = project.call("changes", {"request_id": "c286-paging-many"})  # without cursor: the first page
            self.assertEqual((first["items"], first["total"]), (parts["items"], parts["total"]))
            seen = list(parts["items"])
            if parts["cursor"] is not None:
                more, last, _ = walk(self, project.call, "changes",
                                     {"request_id": "c286-paging-many", "cursor": parts["cursor"]}, cursor_key="cursor")
                seen += more
            self.assertEqual(len(seen), parts["total"])


class CursorTests(unittest.TestCase):
    def test_a_cursor_of_another_request_or_unknown_is_its_own_error(self):
        with Project() as project:
            args = {"selector": {"kind": "object"}, "fields": ["identity"], "limit": 5}
            first = project.call("inspect", args)
            cursor = first["next_cursor"]
            cases = {"other_request": [("inspect", {**args, "selector": {"kind": "joint"}, "cursor": cursor}),
                                       ("inspect", {**args, "fields": ["identity", "values"], "cursor": cursor}),
                                       ("discover", {"cursor": cursor}),
                                       ("design", {"cursor": cursor})],
                     "unknown_cursor": [("inspect", {**args, "cursor": "c00000000"}),
                                        ("inspect", {**args, "cursor": "x" * 600})]}
            for cause, calls in cases.items():
                for operation, arguments in calls:
                    with self.subTest(cause=cause, operation=operation):
                        result = project.call(operation, arguments)
                        self.assertEqual((result["error"]["code"], result["error"]["cause"]), ("invalid_cursor", cause))
                        self.assertIn("without cursor", result["error"]["next"])
                        self.assertNotIn("items", result)
            again = project.call("inspect", {**args, "limit": 3, "cursor": cursor})  # limit may change
            self.assertNotIn("error", again)

    def test_the_interface_holds_a_bounded_number_of_cursors_and_forgets_the_oldest(self):
        with Project() as project:
            args = {"selector": {"kind": "object"}, "fields": ["identity"], "limit": 1}
            oldest = project.call("inspect", args)["next_cursor"]
            for _ in range(CURSORS_HELD):
                project.call("inspect", args)
            self.assertLessEqual(len(project.interface._cursors), CURSORS_HELD)
            forgotten = project.call("inspect", {**args, "cursor": oldest})
            self.assertEqual((forgotten["error"]["code"], forgotten["error"]["cause"]), ("invalid_cursor", "unknown_cursor"))

    def test_a_following_page_keeps_the_first_pages_revision(self):
        with Project() as project:
            args = {"selector": {"kind": "object"}, "fields": ["identity"], "limit": 5}
            first = project.call("inspect", args)
            edited = project.edit("c286-paging-moved", V1_VALUE)
            self.assertEqual(edited["outcome"], "accepted", edited)
            second = project.call("inspect", {**args, "cursor": first["next_cursor"]})
            self.assertNotIn("error", second)
            self.assertEqual(second["revision"], first["revision"])
            self.assertNotEqual(second["accepted_revision"], first["revision"])


if __name__ == "__main__":
    unittest.main()
