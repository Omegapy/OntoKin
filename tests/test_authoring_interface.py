"""C276 TASK-013: the identified interface and the concise edit result (REQ-010, -011, -012, -039, -040)."""
from __future__ import annotations

import json
from pathlib import Path
import tempfile
import unittest

from authoring_support import (N1_VALUE, ROOT, SERVICE_IDENTITY, TARGET, V1_VALUE, Project, agent02_v1, rack100_bundle,
                               sha256)
from ontokin.authoring import INTERFACE_ID, interface_code_sha256
from ontokin.authoring.interface import EDIT_DIAGNOSTICS, MAX_RESULT_BYTES, PAGE, compact

EDIT_FIELDS = {"request_id", "outcome", "base_revision", "edit_revision", "accepted_revision", "validation", "source_changes",
               "changed_parts", "diagnostics", "handles", "next"}
# C286, section D6: without detail an accepted change keeps these fields only.
SHORT_FIELDS = {"interface", "operation", "request_id", "outcome", "edit_revision", "accepted_revision", "source_changes",
                "changed_parts"}
BULK = ("last_valid_state", "run_state", "data_base64", "frames", "joints", "source_manifest")


class ConciseEditTests(unittest.TestCase):
    def test_v1_result_is_at_most_2048_bytes_with_every_named_field(self):
        with Project() as project:
            base = project.accepted()
            result = project.edit("v1", V1_VALUE)
            size = len(compact(result))
            self.assertLessEqual(size, 2048, f"the V1 edit result is {size} bytes")
            self.assertEqual(result["outcome"], "accepted")
            # C286, section D6: the short result; detail: true gives 0.2's fields (read through reconcile below).
            self.assertEqual(set(result), SHORT_FIELDS)
            self.assertEqual(result["interface"], INTERFACE_ID)
            self.assertNotEqual(result["accepted_revision"], base)
            self.assertEqual(result["source_changes"], [{"path": TARGET, "from": "0.65[m]", "to": V1_VALUE}])
            (part,) = result["changed_parts"]["items"]
            self.assertEqual({k: part[k] for k in ("part", "fields")},
                             {"part": 'first.fingers["middle"].blade', "fields": ["geometry", "position_m"]})
            self.assertEqual(len(part["bounds"]), 6)
        # C286, section D6: the routine result above is the short one, which the 2,048-byte target applies to;
        # detail: true adds 0.2's fields, the semantic handle and the bounds, within the result bound.
        with Project() as project:
            base = project.accepted()
            result = project.edit("v1", V1_VALUE, detail=True)
            self.assertLessEqual(len(compact(result)), MAX_RESULT_BYTES)
            self.assertTrue(EDIT_FIELDS <= set(result), EDIT_FIELDS - set(result))
            self.assertEqual(result["base_revision"], base)
            self.assertTrue(result["diagnostics"]["complete"])
            self.assertEqual(result["validation"]["stages"]["evaluated"], "valid")
            glb = result["handles"]["glb"]
            self.assertEqual((glb["state"], glb["revision"], glb["media_type"]),
                             ("ready", result["accepted_revision"], "model/gltf-binary"))
            self.assertEqual(sha256(Path(glb["path"]).read_bytes()), glb["sha256"].split(":")[1])

    def test_result_holds_no_unchanged_part_state_and_no_artifact_bytes(self):
        with Project() as project:
            text = compact(project.edit("v1", V1_VALUE)).decode("utf-8")
            for word in BULK:
                self.assertNotIn(word, text)
            for unchanged in ('first.fingers[\\"lower\\"]', 'second.fingers[\\"top\\"]', '"second"'):
                self.assertNotIn(unchanged, text)

    def test_same_bytes_revision_and_artifact_as_agent02(self):
        with tempfile.TemporaryDirectory() as temporary:
            reference = agent02_v1(Path(temporary) / "store")
        with Project() as project:
            result = project.edit("v1", V1_VALUE, detail=True)
            self.assertEqual(result["accepted_revision"], reference["revision"])
            program = project.interface.service.read_program("rack", result["accepted_revision"])
            self.assertEqual(program.entry.raw, reference["entry"])
            glb = Path(result["handles"]["glb"]["path"]).read_bytes()
            self.assertEqual(sha256(glb), sha256(reference["glb"]))

    def test_historical_route_and_identity_are_unchanged(self):
        with tempfile.TemporaryDirectory() as temporary:
            reference = agent02_v1(Path(temporary) / "store")
        self.assertEqual(reference["implementation"]["source_code_sha256"], SERVICE_IDENTITY)
        source = (ROOT / "ontokin/agent_cli.py").read_text(encoding="utf-8")
        self.assertIn('"ontokin.agent/0.1"', source)
        self.assertNotIn(INTERFACE_ID, source)
        self.assertNotIn("authoring", (ROOT / "ontokin/cli.py").read_text(encoding="utf-8"))

    def test_card_and_state_name_both_identities(self):
        with Project() as project:
            for operation in ("card", "state"):
                result = project.call(operation)
                self.assertEqual(result["interface"], INTERFACE_ID)
                self.assertEqual(result["interface_code_sha256"], interface_code_sha256())
                self.assertEqual(result["service_implementation"]["source_code_sha256"], SERVICE_IDENTITY)
            self.assertEqual(project.call("state")["parts"], 18)

    def test_a_change_list_longer_than_a_page_is_paged(self):
        mounts = ", ".join(f'"m{i + 1:02d}": vec3(0[m], {round((i - 22.5) * 0.65, 3)}[m], 0[m])' for i in range(46))
        with Project(rack100_bundle()) as project:
            result = project.edit("many", "keyed<Vec3<Length>> {" + mounts + "}", path="second.mounts")
            self.assertEqual(result["outcome"], "accepted")
            parts = result["changed_parts"]
            self.assertGreater(parts["total"], PAGE)
            self.assertEqual(len(parts["items"]), PAGE)
            self.assertLessEqual(len(compact(result)), MAX_RESULT_BYTES)
            seen, cursor = list(parts["items"]), parts["cursor"]
            while cursor is not None:
                page = project.call("changes", {"request_id": "many", "cursor": cursor})
                self.assertLessEqual(len(page["items"]), PAGE)
                seen += page["items"]
                cursor = page["cursor"]
            self.assertEqual(len(seen), parts["total"])
            self.assertEqual(len({p["part"] for p in seen}), parts["total"])

    def test_shortened_diagnostics_carry_a_handle_to_the_complete_list(self):
        # The service gave one diagnostic for every invalid candidate tried; this case injects a
        # service response with eight copies of N1's real diagnostic to exercise the handle path.
        with Project() as project:
            real = project.interface.service.handle

            def many(request):
                response = real(request)
                if request["request_id"] == "n1-many" and request["operation"] == "edit":
                    response = json.loads(json.dumps(response))
                    response["diagnostics"] = response["diagnostics"] * 8
                return response
            project.interface._transport = many
            result = project.edit("n1-many", N1_VALUE)
            self.assertEqual(result["outcome"], "refused")
            diagnostics = result["diagnostics"]
            self.assertEqual((len(diagnostics["items"]), diagnostics["total"], diagnostics["complete"]),
                             (EDIT_DIAGNOSTICS, 8, False))
            self.assertEqual(diagnostics["more"], {"operation": "reconcile", "request_id": "n1-many", "view": "diagnostics"})
            project.interface._transport = real
            full = project.call("reconcile", {"request_id": "n1-many", "view": "diagnostics"})
            self.assertEqual(full["total"], 1)  # the service's own record holds the one real diagnostic
            self.assertEqual(full["diagnostics"][0]["code"], "OKL-E-UNIT")

    def test_no_result_is_cut_in_the_middle(self):
        # C286, section D5: the request that 0.2 refused as result_too_large returns a fitted page of whole
        # items with a cursor, and the following pages give every remaining item once.
        with Project() as project:
            args = {"selector": {"kind": "object"}, "fields": ["values"], "limit": 20}
            page = project.call("inspect", args)
            self.assertNotIn("error", page)
            self.assertLessEqual(len(compact(page)), MAX_RESULT_BYTES)
            self.assertLess(len(page["items"]), min(20, page["total"]))
            seen = [tuple(item["element_id"]) for item in page["items"]]
            while page["next_cursor"] is not None:
                page = project.call("inspect", {**args, "cursor": page["next_cursor"]})
                self.assertNotIn("error", page)
                self.assertLessEqual(len(compact(page)), MAX_RESULT_BYTES)
                seen += [tuple(item["element_id"]) for item in page["items"]]
            self.assertEqual(len(seen), page["total"])
            self.assertEqual(len(set(seen)), len(seen))

    def test_a_lower_budget_is_refused_with_the_services_diagnostic_and_no_effect(self):
        with Project() as project:
            before = project.snapshot()
            result = project.edit("tight", V1_VALUE, budgets={"max_operations": 5})
            self.assertEqual((result["outcome"], result["reason"]), ("failed", "limit"))
            self.assertEqual(result["diagnostics"]["items"][0]["code"], "OKL-E-RESOURCE")
            self.assertEqual(project.snapshot(), before)

    def test_no_larger_ceiling_than_the_service_grants(self):
        with Project() as project:
            for budgets in ({"max_operations": 100001}, {"max_elapsed_ms": 30001}, {"max_result_items": 5}):
                result = project.edit("wide", V1_VALUE, budgets=budgets)
                self.assertEqual(result["error"]["code"], "invalid_arguments", budgets)

    def test_arguments_are_validated_before_the_service(self):
        with Project() as project:
            seen = []
            real = project.interface._transport
            project.interface._transport = lambda request: (seen.append(request), real(request))[1]
            cases = [({"request_id": "x", "expected_revision": project.accepted()}, "arguments.set"),
                     ({"request_id": "x", "expected_revision": project.accepted(), "set": [{"path": TARGET, "value": V1_VALUE}],
                       "extra": 1}, "arguments.extra"),
                     ({"request_id": 7, "expected_revision": project.accepted(), "set": []}, "arguments.request_id")]
            for arguments, argument in cases:
                result = project.call("edit", arguments)
                self.assertEqual(result["error"]["code"], "invalid_arguments")
                self.assertEqual(result["error"]["argument"], argument)
                self.assertIn("next", result["error"])
            self.assertEqual(seen, [])

    def test_no_edit_result_reports_a_candidate_as_accepted_source(self):
        with Project() as project:
            refused = project.edit("n1", N1_VALUE)
            self.assertNotEqual(refused["accepted_revision"], refused.get("candidate_revision"))
            self.assertEqual(project.accepted(), refused["accepted_revision"])


if __name__ == "__main__":
    unittest.main()
