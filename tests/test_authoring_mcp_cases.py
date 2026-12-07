"""C276 TASK-018: executed protocol cases against the running adapter (REQ-012, -015, -016, -019, -038).

Every case starts ``python -m ontokin.authoring serve`` as a child process, the entry point that a
model's client uses, and talks to it over standard input and output with a scripted client (no
model). When the environment names ``C276_CASES_OUT``, each case appends its observed record to
``cases.jsonl`` there, for the scope's evidence.
"""
from __future__ import annotations

import json
import os
from pathlib import Path
import re
import tempfile
import time
import unittest

from authoring_support import ROOT, TARGET, V1_VALUE, frozen_bundle, sha256
from ontokin.authoring.interface import AuthoringInterface, compact
from ontokin.authoring.mcp_client import StdioClient

SPEC = ROOT / "docs/engineering/authoring-interface/SPECIFICATION.md"
OUT = os.environ.get("C276_CASES_OUT")


def record(case: str, **observed) -> None:
    if OUT:
        with (Path(OUT) / "cases.jsonl").open("a", encoding="utf-8") as stream:
            stream.write(json.dumps({"case": case, **observed}, ensure_ascii=False, default=str) + "\n")


class Adapter:
    def __init__(self, *, fault_plan: dict | None = None, tool_timeout: float | None = None):
        self._dir = tempfile.TemporaryDirectory(prefix="c276-mcp-")
        self.base = Path(self._dir.name)
        AuthoringInterface.create_project(self.base / "store", "rack", frozen_bundle(), outputs=self.base / "out").close()
        extra = []
        if fault_plan is not None:
            (self.base / "faults.json").write_text(json.dumps(fault_plan), encoding="utf-8")
            extra += ["--fault-plan", str(self.base / "faults.json")]
        if tool_timeout is not None:
            extra += ["--tool-timeout", str(tool_timeout)]
        self.client = StdioClient.start(store=self.base / "store", project="rack", outputs=self.base / "out",
                                        extra=extra, env={"PATH": "/usr/bin:/bin", "ONTOKIN_AUTHOR_EXECUTED_CASES": "1"}, cwd=ROOT)

    def __enter__(self):
        self.client.initialize()
        return self

    def __exit__(self, *_):
        self.client.close()
        self._dir.cleanup()

    def tool(self, name, arguments=None):
        return self.client.tool(name, arguments or {})

    def accepted(self) -> str:
        return self.tool("state")["structured"]["accepted_revision"]

    def resources(self) -> list:
        reply, _ = self.client.request("resources/list")
        return sorted(r["uri"] for r in reply["result"]["resources"])


class VersionCases(unittest.TestCase):
    def test_a_supported_version_is_confirmed(self):
        with Adapter() as adapter:
            reply = adapter.client.initialize("2025-11-25")
            self.assertEqual(reply["result"]["protocolVersion"], "2025-11-25")
            record("version-supported", requested="2025-11-25", answered=reply["result"]["protocolVersion"])

    def test_an_unsupported_version_is_answered_with_the_implemented_one(self):
        adapter = Adapter()
        try:
            for requested in ("2024-11-05", "2026-07-28", "1900-01-01"):
                reply = adapter.client.initialize(requested)
                self.assertEqual(reply["result"]["protocolVersion"], "2025-11-25")
                record("version-unsupported-initialize", requested=requested, answered=reply["result"]["protocolVersion"])
        finally:
            adapter.client.close()
            adapter._dir.cleanup()

    def test_a_per_request_version_that_is_not_supported_is_an_error_listing_the_supported(self):
        adapter = Adapter()
        try:
            reply, _ = adapter.client.request("tools/list", {"_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28"}})
            self.assertEqual(reply["error"]["code"], -32022)
            self.assertEqual(reply["error"]["data"]["supported"], ["2025-11-25"])
            self.assertEqual(reply["error"]["data"]["requested"], "2026-07-28")
            self.assertIn("2025-11-25", reply["error"]["data"]["next"])
            record("version-unsupported-meta", error=reply["error"])
            reply, _ = adapter.client.request("tools/list")
            self.assertEqual(reply["error"]["code"], -32600)
            record("not-initialized", error=reply["error"])
        finally:
            adapter.client.close()
            adapter._dir.cleanup()


class BoundCases(unittest.TestCase):
    def test_a_request_over_the_message_bound_is_refused_and_changes_nothing(self):
        with Adapter() as adapter:
            before = (adapter.accepted(), adapter.resources())
            big = {"jsonrpc": "2.0", "id": 99, "method": "tools/call", "params": {"name": "edit", "arguments": {
                "request_id": "big", "expected_revision": before[0], "set": [{"path": TARGET, "value": "x" * 300000}]}}}
            adapter.client.send(big)
            reply, _ = adapter.client.receive()
            self.assertEqual(reply["error"]["code"], -32600)
            self.assertEqual(reply["error"]["data"]["bound"], 262144)
            self.assertEqual((adapter.accepted(), adapter.resources()), before)
            record("request-over-bound", error=reply["error"])

    def test_a_tool_result_over_its_bound_is_an_error_naming_the_bound(self):
        # C286, section D5: the listing that 0.2 refused is a fitted page within the bound; one item alone over
        # the bound stays result_too_large (tests/test_authoring_mcp_cases_paging.py shows it).
        with Adapter() as adapter:
            result = adapter.tool("inspect", {"selector": {"kind": "object"}, "fields": ["values"], "limit": 20})
            self.assertFalse(result["is_error"], result["structured"])
            page = result["structured"]
            self.assertLessEqual(len(compact(page)), 16384)
            self.assertLess(len(page["items"]), page["total"])
            self.assertIsNotNone(page["next_cursor"])
            record("result-over-bound-fitted", items=len(page["items"]), total=page["total"],
                   envelope_bytes=len(result["envelope"]))


class SchemaCases(unittest.TestCase):
    def test_missing_extra_and_wrongly_typed_arguments_are_refused_before_the_service(self):
        with Adapter() as adapter:
            accepted = adapter.accepted()
            before = (accepted, adapter.resources())
            cases = {"missing": ({"request_id": "s1", "expected_revision": accepted}, "arguments.set"),
                     "extra": ({"request_id": "s2", "expected_revision": accepted,
                                "set": [{"path": TARGET, "value": V1_VALUE}], "force": True}, "arguments.force"),
                     "wrong-type": ({"request_id": "s3", "expected_revision": 42,
                                     "set": [{"path": TARGET, "value": V1_VALUE}]}, "arguments.expected_revision")}
            for label, (arguments, argument) in cases.items():
                result = adapter.tool("edit", arguments)
                error = result["structured"]["error"]
                self.assertEqual((error["code"], error["argument"]), ("invalid_arguments", argument))
                self.assertTrue(error["expected"])
                self.assertEqual(error["accepted_revision"], accepted)
                self.assertTrue(error["next"])
                record("schema-" + label, error=error)
            for request_id in ("s1", "s2", "s3"):
                self.assertEqual(adapter.tool("reconcile", {"request_id": request_id})["structured"]["outcome"], "not_found")
            self.assertEqual((adapter.accepted(), adapter.resources()), before)

    def test_json_rpc_errors(self):
        with Adapter() as adapter:
            adapter.client.send_raw(b"{not json\n")
            parse, _ = adapter.client.receive()
            unknown_method, _ = adapter.client.request("tools/destroy")
            unknown_tool, _ = adapter.client.request("tools/call", {"name": "delete", "arguments": {}})
            unknown_resource, _ = adapter.client.request("resources/read", {"uri": "ontokin-author://rack/glb/" + "0" * 64})
            ping, _ = adapter.client.request("ping")
            self.assertEqual([parse["error"]["code"], unknown_method["error"]["code"], unknown_tool["error"]["code"],
                              unknown_resource["error"]["code"]], [-32700, -32601, -32602, -32602])
            self.assertEqual(ping["result"], {})
            for reply in (parse, unknown_method, unknown_tool, unknown_resource):
                self.assertTrue(reply["error"]["data"]["next"])  # review 1, O5
            record("json-rpc-errors", codes=[parse["error"], unknown_method["error"], unknown_tool["error"],
                                             unknown_resource["error"]])


class OutcomeCases(unittest.TestCase):
    def test_v1_sizes_of_result_and_envelope(self):
        with Adapter() as adapter:
            result = adapter.tool("edit", {"request_id": "v1", "expected_revision": adapter.accepted(),
                                           "set": [{"path": TARGET, "value": V1_VALUE}]})
            structured = result["structured"]
            self.assertEqual(structured["outcome"], "accepted")
            size, envelope = len(compact(structured)), len(result["envelope"])
            self.assertLessEqual(size, 2048)
            record("v1-sizes", result_bytes=size, envelope_bytes=envelope, outcome=structured["outcome"])

    def test_a_call_past_its_time_limit_is_an_unknown_outcome_reconciled_by_identity(self):
        with Adapter(fault_plan={"delay": {"slow-1": 4}}, tool_timeout=3) as adapter:
            accepted = adapter.accepted()
            started = time.monotonic()
            result = adapter.tool("edit", {"request_id": "slow-1", "expected_revision": accepted,
                                           "set": [{"path": TARGET, "value": V1_VALUE}]})
            waited = time.monotonic() - started
            structured = result["structured"]
            self.assertEqual(structured["outcome"], "unknown")
            self.assertIn("reconcile", json.dumps(structured))
            self.assertNotIn("did not commit", json.dumps(structured))
            time.sleep(5)
            reconciled = adapter.tool("reconcile", {"request_id": "slow-1"})["structured"]
            self.assertEqual(reconciled["outcome"], "accepted")
            self.assertNotEqual(reconciled["accepted_revision"], accepted)
            # The injected delay applies to the retry as well; it may again end unknown. Either way the
            # same identity applies the edit at most once.
            again = adapter.tool("edit", {"request_id": "slow-1", "expected_revision": accepted,
                                          "set": [{"path": TARGET, "value": V1_VALUE}]})["structured"]
            self.assertIn(again["outcome"], ("accepted", "unknown"))
            time.sleep(5)
            self.assertEqual(adapter.accepted(), reconciled["accepted_revision"])
            self.assertEqual(adapter.tool("reconcile", {"request_id": "slow-1"})["structured"]["accepted_revision"],
                             reconciled["accepted_revision"])
            record("timeout-unknown-reconciled", waited_s=round(waited, 2), first=structured["outcome"],
                   reconciled=reconciled["outcome"], retry_same_identity=again["outcome"])

    def test_a_lost_response_is_an_unknown_outcome_reconciled_by_identity(self):
        with Adapter(fault_plan={"lose": ["lost-1"]}) as adapter:
            accepted = adapter.accepted()
            first = adapter.tool("edit", {"request_id": "lost-1", "expected_revision": accepted,
                                          "set": [{"path": TARGET, "value": V1_VALUE}]})["structured"]
            self.assertEqual((first["outcome"], first["reason"]), ("unknown", "lost"))
            reconciled = adapter.tool("reconcile", {"request_id": "lost-1"})["structured"]
            self.assertEqual(reconciled["outcome"], "accepted")
            stale = adapter.tool("edit", {"request_id": "lost-2", "expected_revision": accepted,
                                          "set": [{"path": TARGET, "value": V1_VALUE}]})["structured"]
            self.assertEqual((stale["outcome"], stale["reason"]), ("refused", "stale_revision"))
            record("lost-response-reconciled", first=first["outcome"], reconciled=reconciled["outcome"],
                   new_request_against_old_base=stale["reason"])

    def test_a_cancelled_call_gets_no_response_and_its_edit_is_reconciled(self):
        with Adapter(fault_plan={"delay": {"cancel-1": 3}}, tool_timeout=10) as adapter:
            accepted = adapter.accepted()
            adapter.client.send({"jsonrpc": "2.0", "id": 500, "method": "tools/call", "params": {
                "name": "edit", "arguments": {"request_id": "cancel-1", "expected_revision": accepted,
                                              "set": [{"path": TARGET, "value": V1_VALUE}]}}})
            time.sleep(0.3)
            adapter.client.send({"jsonrpc": "2.0", "method": "notifications/cancelled",
                                 "params": {"requestId": 500, "reason": "test"}})
            time.sleep(4)
            ping, _ = adapter.client.request("ping")
            self.assertEqual(ping["result"], {})
            self.assertFalse(any(m.get("id") == 500 for m in adapter.client.unsolicited))
            reconciled = adapter.tool("reconcile", {"request_id": "cancel-1"})["structured"]
            self.assertIn(reconciled["outcome"], ("accepted", "cancelled", "not_found"))
            current = adapter.accepted()
            self.assertEqual(current != accepted, reconciled["outcome"] == "accepted")
            record("cancelled-call", response_for_cancelled_id=False, reconciled=reconciled["outcome"],
                   accepted_changed=current != accepted)


class ResourceCases(unittest.TestCase):
    def test_an_artifact_is_read_as_a_resource_without_a_path(self):
        with Adapter() as adapter:
            handle = adapter.tool("artifact", {"kind": "glb"})["structured"]["handle"]
            through_path = Path(handle["path"]).read_bytes()
            read = adapter.client.read_resource(handle["uri"])
            self.assertEqual(read["data"], through_path)
            self.assertEqual(read["mime_type"], "model/gltf-binary")
            self.assertEqual(sha256(read["data"]), handle["sha256"].split(":")[1])
            self.assertIn(handle["uri"], adapter.resources())
            record("resource-read", bytes=len(read["data"]), envelope_bytes=len(read["envelope"]))


class WorkedExampleCases(unittest.TestCase):
    def test_the_specifications_worked_examples_run_through_the_adapter(self):
        text = SPEC.read_text(encoding="utf-8")
        examples = [json.loads(block) for block in re.findall(r"Example `\w+`:\n\n```json\n(.*?)\n```", text, re.S)]
        self.assertEqual([e["operation"] for e in examples],
                         ["card", "help", "state", "discover", "inspect", "edit", "changes", "reconcile", "cancel",
                          "artifact", "preview"])
        with Adapter() as adapter:
            accepted = adapter.accepted()
            observed = {}
            for example in examples:
                if example["operation"] == "preview":
                    continue  # needs the renderer; its example runs in the scope's render checks
                arguments = json.loads(json.dumps(example["arguments"]).replace("<accepted>", accepted))
                result = adapter.tool(example["operation"], arguments)
                self.assertFalse(result["is_error"], (example, result["structured"]))
                observed[example["operation"]] = len(compact(result["structured"]))
            record("worked-examples", result_bytes=observed)


if __name__ == "__main__":
    unittest.main()
