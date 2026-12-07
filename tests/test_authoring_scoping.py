"""C276 TASK-014: the 100-part fixture; results stay scoped and paged (REQ-013)."""
from __future__ import annotations

import json
from pathlib import Path
import re
import unittest

from authoring_support import RACK_100, ROOT, TARGET, V1_VALUE, Project, rack100_bundle, sha256
from ontokin.authoring.interface import compact

FIXTURE = RACK_100.parent


def normalized(result: dict) -> str:
    """The result with the values that must differ between fixtures replaced by their kind."""
    text = json.dumps(result, sort_keys=True)
    text = re.sub(r"sha256:[0-9a-f]{64}", "sha256:H", text)
    text = re.sub(r"[0-9a-f]{64}", "H", text)
    text = re.sub(r'"bytes": \d+', '"bytes": N', text)
    text = re.sub(r'"path": "[^"]*"', '"path": "P"', text)
    return text


class FixtureTests(unittest.TestCase):
    def test_the_fixture_reuses_the_frozen_hinges_module_byte_for_byte(self):
        frozen = (ROOT / "docs/engineering/semantic-export-c210/evidence/proof/hinges.ok").read_bytes()
        self.assertEqual((FIXTURE / "hinges.ok").read_bytes(), frozen)
        bundle = rack100_bundle()
        self.assertEqual(bundle["entry"]["source"], (FIXTURE / "main.ok").read_text(encoding="utf-8"))
        self.assertEqual(bundle["modules"][0]["source"].encode("utf-8"), frozen)
        self.assertEqual(sha256(frozen), "1516e53179a7b9deecf593ab48afdcd72fba8124ea77868327c25a28a654681a")

    def test_the_fixture_holds_exactly_100_source_objects(self):
        with Project(rack100_bundle()) as project:
            self.assertEqual(project.call("state")["parts"], 100)


class ScopedResultTests(unittest.TestCase):
    def test_the_same_one_part_edit_returns_no_unchanged_part_at_18_and_100(self):
        results = {}
        for name, bundle in (("rack-18", None), ("rack-100", rack100_bundle())):
            with Project(bundle) as project:
                results[name] = project.edit("v1", V1_VALUE)
        for name, result in results.items():
            with self.subTest(fixture=name):
                self.assertEqual(result["outcome"], "accepted")
                self.assertEqual(result["changed_parts"]["total"], 1)
                text = compact(result).decode("utf-8")
                self.assertNotIn('second.fingers', text)
                self.assertNotIn('first.fingers[\\"lower\\"]', text)
        # The two results differ only in values that differ between the fixtures (identities,
        # hashes, sizes, paths) and in the GLB's readiness: the 100-part export is slower, so the
        # changed part's bounds (C286, section D6) may be ready for one and not_ready for the other.
        a, b = (json.loads(json.dumps(r)) for r in (results["rack-18"], results["rack-100"]))
        for result in (a, b):
            result["changed_parts"].pop("bounds", None)
            for item in result["changed_parts"]["items"]:
                item.pop("bounds", None)
        self.assertEqual(normalized(a), normalized(b))
        print(f"\nC276 edit result bytes: 18 parts {len(compact(results['rack-18']))}, "
              f"100 parts {len(compact(results['rack-100']))}")

    def test_inspection_scoped_to_the_changed_part_returns_it_without_its_siblings(self):
        with Project(rack100_bundle()) as project:
            project.edit("v1", V1_VALUE)
            result = project.call("inspect", {"selector": {"path": 'first.fingers["middle"].blade'},
                                              "fields": ["identity"], "limit": 20})
            self.assertEqual(result["total"], 1)
            self.assertEqual(len(result["items"]), 1)
            self.assertEqual(result["items"][0]["identity"]["name"], "blade")

    def test_filtered_discovery_returns_only_matches_with_a_cursor(self):
        with Project() as project:
            first = project.call("discover", {"filter": "Length", "limit": 2})
            self.assertEqual(first["interface_state"]["state"], "experimental")
            for key in ("supported", "limits", "known_failures"):
                self.assertTrue(first["interface_state"][key])
            self.assertEqual(len(first["items"]), 2)
            self.assertGreater(first["total"], 2)
            self.assertIsNotNone(first["next_cursor"])
            for item in first["items"]:
                self.assertIn("length", json.dumps(item).lower())
            second = project.call("discover", {"filter": "Length", "limit": 2, "cursor": first["next_cursor"]})
            self.assertNotEqual(first["items"], second["items"])

    def test_the_full_state_is_available_in_pages(self):
        for parts, bundle in ((18, None), (100, rack100_bundle())):
            with self.subTest(parts=parts), Project(bundle) as project:
                names, cursor = [], None
                while True:
                    args = {"selector": {"kind": "object"}, "fields": ["identity"], "limit": 5}
                    if cursor:
                        args["cursor"] = cursor
                    page = project.call("inspect", args)
                    self.assertNotIn("error", page)
                    names += [tuple(item["element_id"]) for item in page["items"]]
                    cursor = page["next_cursor"]
                    if cursor is None:
                        break
                self.assertEqual(len(names), parts)
                self.assertEqual(len(set(names)), parts)

    def test_cursors_and_selectors_are_the_services_own(self):
        # C286, section D5: the interface gives a short cursor in place of the service's, which it keeps and
        # sends back to the service; the selector is the service's own.
        with Project() as project:
            sent, answered = [], []
            real = project.interface._transport

            def recording(request):
                sent.append(request)
                answered.append(real(request))
                return answered[-1]
            project.interface._transport = recording
            first = project.call("inspect", {"selector": {"kind": "object"}, "fields": ["identity"], "limit": 5})
            service_cursor = [r for r in answered if r.get("next_cursor")][-1]["next_cursor"]
            self.assertLessEqual(len(first["next_cursor"]), 16)
            self.assertNotEqual(first["next_cursor"], service_cursor)
            project.call("inspect", {"selector": {"kind": "object"}, "fields": ["identity"], "limit": 5,
                                     "cursor": first["next_cursor"]})
            inspects = [r for r in sent if r["operation"] == "inspect"]
            self.assertEqual(inspects[-1]["cursor"], service_cursor)
            self.assertEqual(inspects[-1]["selector"], {"kind": "object"})
        source = (ROOT / "ontokin/authoring/interface.py").read_text(encoding="utf-8")
        for own in ("fnmatch", "next_offset +", "hmac"):
            self.assertNotIn(own, source)


if __name__ == "__main__":
    unittest.main()
