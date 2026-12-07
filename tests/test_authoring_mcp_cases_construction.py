"""C277 TASK-041 (REQ-019, REQ-020): executed protocol cases of instantiate through the production adapter.

Each case starts ``python -m ontokin.authoring serve`` as a child process on a store of the
instrument housing and drives it with a scripted client over standard input and output: an
accepted construction with the new part's identity and the existing identities unchanged; a
request outside the declared kinds refused; a stale revision refused with the accepted revision
named; a lost response reconciled by its request identity; and a repeated request applied at most
once. After each refused case the stored accepted source and artifacts are compared on bytes with
their state before. C282 (TASK-011) adds the cases of replace on the housing with a second placeable
component: an accepted replacement read back from the store, refusals, a retry applied at most once and
a stale expected revision. When ``C277_CASES_OUT`` names a directory, each case appends its observed
record to ``construction-cases.jsonl`` there.
"""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import sqlite3
import tempfile
import time
import unittest

from authoring_support import ROOT, variant_housing_bundle
from ontokin.authoring.interface import AuthoringInterface
from ontokin.authoring.mcp_client import StdioClient

BUNDLE = ROOT / "examples/authoring/instrument-housing/bundle.json"
OUT = os.environ.get("C277_CASES_OUT")
DIAL = {"assembly": "housing", "component": "Bezel", "name": "dial", "offset": [0.035, 0.0, 0.15],
        "set": [{"param": "outer_radius", "value": "12[mm]"}, {"param": "inner_radius", "value": "8[mm]"}]}


def record(case: str, **observed) -> None:
    if OUT:
        with (Path(OUT) / "construction-cases.jsonl").open("a", encoding="utf-8") as stream:
            stream.write(json.dumps({"case": case, **observed}, ensure_ascii=False, default=str) + "\n")


class Adapter:
    def __init__(self, *, fault_plan: dict | None = None, bundle: dict | None = None,
                 tool_timeout: float | None = None):
        self._dir = tempfile.TemporaryDirectory(prefix="c277-mcp-construction-")
        self.base = Path(self._dir.name)
        bundle = bundle or json.loads(BUNDLE.read_text(encoding="utf-8"))
        AuthoringInterface.create_project(self.base / "store", "housing", bundle, outputs=self.base / "out").close()
        extra = []
        if fault_plan is not None:
            (self.base / "faults.json").write_text(json.dumps(fault_plan), encoding="utf-8")
            extra += ["--fault-plan", str(self.base / "faults.json")]
        if tool_timeout is not None:
            extra += ["--tool-timeout", str(tool_timeout)]
        self.client = StdioClient.start(store=self.base / "store", project="housing", outputs=self.base / "out",
                                        extra=extra, env={"PATH": "/usr/bin:/bin", "ONTOKIN_AUTHOR_EXECUTED_CASES": "1"},
                                        cwd=ROOT)

    def __enter__(self):
        self.client.initialize()
        return self

    def __exit__(self, *_):
        self.client.close()
        self._dir.cleanup()

    def tool(self, name, arguments=None):
        return self.client.tool(name, arguments or {})["structured"]

    def accepted(self) -> str:
        return self.tool("state")["accepted_revision"]

    def instantiate(self, request_id, base=None, **changes):
        return self.tool("instantiate", {"request_id": request_id, "expected_revision": base or self.accepted(),
                                         **DIAL, **changes})

    def stored(self) -> dict:
        """The accepted revision, the bytes of every stored source and every artifact, read from the store."""
        store = next(p for p in (self.base / "store").rglob("*.sqlite3"))
        db = sqlite3.connect(f"file:{store}?mode=ro", uri=True)
        try:
            accepted = db.execute("SELECT accepted_revision FROM projects").fetchone()[0]
            source = db.execute("SELECT raw FROM sources WHERE revision=?", (accepted,)).fetchone()[0]
            artifacts = sorted(db.execute("SELECT id, sha256 FROM artifacts").fetchall())
        finally:
            db.close()
        return {"accepted": accepted, "source_sha256": hashlib.sha256(bytes(source)).hexdigest(), "artifacts": artifacts}

    def identities(self) -> dict:
        items = self.tool("inspect", {"selector": {"kind": "object"}, "fields": ["identity"], "limit": 20})["items"]
        return {item["path"]: item["element_id"] for item in items}


class ConstructionCases(unittest.TestCase):
    def test_an_accepted_construction_with_its_identity(self):
        with Adapter() as adapter:
            before = adapter.identities()
            result = adapter.instantiate("dial-1")
            self.assertEqual(result["outcome"], "accepted", result)
            after = adapter.identities()
            self.assertEqual({k: after[k] for k in before}, before)
            self.assertEqual(after["housing.dial"], ["instrument-housing", "instrument-housing-specimen", "housing", "dial"])
            edited = adapter.tool("edit", {"request_id": "dial-radius", "expected_revision": adapter.accepted(),
                                           "set": [{"path": "housing.dial.outer_radius", "value": "14[mm]"}]})
            self.assertEqual(edited["outcome"], "accepted", edited)
            record("accepted-construction", changed_parts=result["changed_parts"]["items"],
                   new_identity=after["housing.dial"], existing_unchanged=True, follow_up_edit=edited["outcome"],
                   result_bytes=len(json.dumps(result)))

    def test_a_request_outside_the_declared_kinds_is_refused(self):
        with Adapter() as adapter:
            before = adapter.stored()
            result = adapter.instantiate("shell", component="Shell")
            self.assertEqual((result["outcome"], result["reason"]), ("refused", "not_instantiable"), result)
            self.assertEqual(result["accepted_revision"], before["accepted"])
            self.assertEqual(adapter.stored(), before)
            bad = adapter.tool("instantiate", {"request_id": "bad", "expected_revision": before["accepted"],
                                               **DIAL, "name": "Dial"})
            self.assertEqual(bad["error"]["code"], "invalid_arguments", bad)
            self.assertEqual(adapter.stored(), before)
            record("outside-declared-kinds", reason=result["reason"], schema_error=bad["error"]["code"],
                   stored_unchanged=True)

    def test_a_stale_revision_is_refused_and_names_the_accepted_one(self):
        with Adapter() as adapter:
            start = adapter.accepted()
            self.assertEqual(adapter.instantiate("first")["outcome"], "accepted")
            before = adapter.stored()
            late = adapter.instantiate("late", base=start, name="dial_two")
            self.assertEqual((late["outcome"], late["reason"]), ("refused", "stale_revision"), late)
            self.assertEqual(late["accepted_revision"], before["accepted"])
            self.assertEqual(adapter.stored(), before)
            record("stale-revision", reason=late["reason"], stored_unchanged=True)

    def test_a_lost_response_is_reconciled_and_a_repeat_is_applied_once(self):
        with Adapter(fault_plan={"lose": ["lost-1"]}) as adapter:
            start = adapter.accepted()
            first = adapter.instantiate("lost-1", base=start)
            self.assertEqual((first["outcome"], first["reason"]), ("unknown", "lost"), first)
            reconciled = adapter.tool("reconcile", {"request_id": "lost-1"})
            self.assertEqual(reconciled["outcome"], "accepted", reconciled)
            stored = adapter.stored()
            again = adapter.instantiate("lost-1", base=start)
            self.assertEqual(adapter.stored(), stored)
            self.assertEqual(adapter.identities().get("housing.dial"),
                             ["instrument-housing", "instrument-housing-specimen", "housing", "dial"])
            record("lost-response-and-repeat", first=first["outcome"], reconciled=reconciled["outcome"],
                   repeated=again.get("outcome"), applied_once=True)


# -- C282 TASK-011 (REQ-016): executed protocol cases of replace through the production adapter ---------------
KNOB = {"assembly": "housing", "part": "dial", "component": "Knob", "name": "knob",
        "set": [{"param": "height", "value": "12[mm]"}]}


def stored_parts(adapter: Adapter) -> dict:
    """The assembly class's parts in the stored accepted source: name -> (key, class), read from the store."""
    from ontokin.bundle import load_bundle
    from ontokin.syntax02 import parse_source_unit
    store = next(p for p in (adapter.base / "store").rglob("*.sqlite3"))
    db = sqlite3.connect(f"file:{store}?mode=ro", uri=True)
    try:
        accepted = db.execute("SELECT accepted_revision FROM projects").fetchone()[0]
        raw = bytes(db.execute("SELECT raw FROM sources WHERE revision=?", (accepted,)).fetchone()[0])
    finally:
        db.close()
    program = load_bundle(json.loads(raw.decode("utf-8")))  # the store's own payload of the accepted program
    assert program.program_revision == accepted
    tree = parse_source_unit(program.entry)
    housing = next(c for c in tree.data["classes"] if c.data["name"] == "Housing")
    return {m.data["name"]: (m.data["key"], m.data["class_name"]) for m in housing.data["members"] if m.kind == "part"}


class ReplacementCases(unittest.TestCase):
    def adapter(self, **options) -> Adapter:
        adapter = Adapter(bundle=variant_housing_bundle(), **options).__enter__()
        self.addCleanup(adapter.__exit__)
        placed = adapter.instantiate("dial-1")
        self.assertEqual(placed["outcome"], "accepted", placed)
        return adapter

    def replace(self, adapter, request_id, base=None, **changes):
        return adapter.tool("replace", {"request_id": request_id, "expected_revision": base or adapter.accepted(),
                                        **KNOB, **changes})

    def test_an_accepted_replacement_ends_the_old_key(self):
        adapter = self.adapter()
        before, parts_before = adapter.identities(), stored_parts(adapter)
        result = self.replace(adapter, "knob-1")
        self.assertEqual(result["outcome"], "accepted", result)
        after, parts_after = adapter.identities(), stored_parts(adapter)
        # The store: the old key is gone, the new key holds the variant's class, every other part is unchanged.
        self.assertNotIn("dial", parts_after)
        self.assertEqual(parts_after["knob"], ("knob", "Knob"))
        self.assertEqual({k: v for k, v in parts_after.items() if k != "knob"},
                         {k: v for k, v in parts_before.items() if k != "dial"})
        self.assertNotIn("housing.dial", after)
        self.assertEqual(after["housing.knob"], ["instrument-housing", "instrument-housing-specimen", "housing", "knob"])
        self.assertEqual({k: v for k, v in after.items() if k != "housing.knob"},
                         {k: v for k, v in before.items() if k != "housing.dial"})
        classes = {item["path"]: item["identity"]["class_name"] for item in adapter.tool(
            "inspect", {"selector": {"kind": "object"}, "fields": ["identity"], "limit": 20})["items"]}
        self.assertEqual(classes["housing.knob"], "entry/instrument-housing/definitions/knob")
        record("replace-accepted", replacement=result["replacement"], changed_parts=result["changed_parts"]["items"],
               stored_parts=parts_after, others_unchanged=True, result_bytes=len(json.dumps(result)))

    def test_a_refusal_leaves_the_accepted_revision_unchanged(self):
        adapter = self.adapter()
        before = adapter.stored()
        declared = self.replace(adapter, "declared", part="bezel")
        self.assertEqual((declared["outcome"], declared["reason"]), ("refused", "not_replaceable"), declared)
        wrong = self.replace(adapter, "wrong-unit", set=[{"param": "height", "value": "12[kg]"}])
        self.assertEqual((wrong["outcome"], wrong["reason"]), ("refused", "invalid_candidate"), wrong)
        for result in (declared, wrong):
            self.assertEqual(result["accepted_revision"], before["accepted"])
        self.assertEqual(adapter.stored(), before)
        self.assertIn("dial", stored_parts(adapter))
        record("replace-refused", reasons=[declared["reason"], wrong["reason"]], stored_unchanged=True)

    def test_a_retry_with_the_same_request_id_is_applied_at_most_once(self):
        adapter = self.adapter(fault_plan={"lose": ["knob-lost"]})
        start = adapter.accepted()
        first = self.replace(adapter, "knob-lost", base=start)
        self.assertEqual((first["outcome"], first["reason"]), ("unknown", "lost"), first)
        reconciled = adapter.tool("reconcile", {"request_id": "knob-lost"})
        self.assertEqual(reconciled["outcome"], "accepted", reconciled)
        stored = adapter.stored()
        again = self.replace(adapter, "knob-lost", base=start)
        # The fault plan loses every answer to knob-lost, so the repeated call is unknown again; the
        # service answered it with the first call's edit, which reconcile names, and applied nothing.
        self.assertEqual((again["outcome"], again["reason"], again["request_id"]), ("unknown", "lost", "knob-lost"),
                         again)
        again_reconciled = adapter.tool("reconcile", {"request_id": "knob-lost"})
        self.assertEqual(again_reconciled["outcome"], "accepted", again_reconciled)
        self.assertEqual(again_reconciled["edit_revision"], reconciled["edit_revision"])
        self.assertEqual(reconciled["edit_revision"], stored["accepted"])
        self.assertEqual(adapter.stored(), stored)
        self.assertEqual(list(stored_parts(adapter)).count("knob"), 1)
        self.assertNotIn("dial", stored_parts(adapter))
        record("replace-retry", first=first["outcome"], reconciled=reconciled["outcome"], repeated=again.get("outcome"),
               applied_once=True)

    def test_a_replacement_past_the_call_limit_is_unknown_with_its_request_id(self):
        # The adapter's own limit (review finding 7, as edit): the base validation and the edit each take
        # 2.5 s, under the service call's limit (3 s) but together past the tool's (5 s).
        adapter = self.adapter(fault_plan={"delay": {"knob-slow#base": 2.5, "knob-slow": 2.5}}, tool_timeout=5)
        start = adapter.accepted()
        result = self.replace(adapter, "knob-slow", base=start)
        self.assertEqual(result["error"]["code"], "timeout", result)
        self.assertEqual((result["outcome"], result["request_id"]), ("unknown", "knob-slow"), result)
        self.assertIn("reconcile", result["error"]["next"])
        time.sleep(1.0)
        reconciled = adapter.tool("reconcile", {"request_id": "knob-slow"})
        self.assertEqual(reconciled["outcome"], "accepted", reconciled)
        self.assertNotIn("dial", stored_parts(adapter))
        record("replace-timeout", outcome=result["outcome"], request_id=result["request_id"],
               reconciled=reconciled["outcome"])

    def test_a_cancelled_replacement_is_forwarded_and_reconciled(self):
        adapter = self.adapter(fault_plan={"delay": {"knob-cancel": 3}}, tool_timeout=10)
        accepted = adapter.accepted()
        adapter.client.send({"jsonrpc": "2.0", "id": 500, "method": "tools/call", "params": {
            "name": "replace", "arguments": {"request_id": "knob-cancel", "expected_revision": accepted, **KNOB}}})
        time.sleep(0.5)
        adapter.client.send({"jsonrpc": "2.0", "method": "notifications/cancelled",
                             "params": {"requestId": 500, "reason": "test"}})
        time.sleep(4)
        self.assertFalse(any(m.get("id") == 500 for m in adapter.client.unsolicited))
        forwarded = [json.loads(line) for line in adapter.client.stderr_text().splitlines()
                     if '"cancel-forwarded"' in line]
        self.assertEqual([(f["tool"], f["request_id"]) for f in forwarded], [("replace", "knob-cancel")], forwarded)
        reconciled = adapter.tool("reconcile", {"request_id": "knob-cancel"})
        self.assertIn(reconciled["outcome"], ("accepted", "cancelled", "not_found"))
        self.assertEqual(adapter.accepted() != accepted, reconciled["outcome"] == "accepted")
        record("replace-cancelled", forwarded=True, reconciled=reconciled["outcome"])

    def test_a_stale_expected_revision_is_refused(self):
        adapter = self.adapter()
        start = adapter.accepted()
        deeper = adapter.tool("edit", {"request_id": "deeper", "expected_revision": start,
                                       "set": [{"path": "housing.depth", "value": "160[mm]"}]})
        self.assertEqual(deeper["outcome"], "accepted", deeper)
        before = adapter.stored()
        late = self.replace(adapter, "late", base=start)
        self.assertEqual((late["outcome"], late["reason"]), ("refused", "stale_revision"), late)
        self.assertEqual(late["accepted_revision"], before["accepted"])
        self.assertEqual(adapter.stored(), before)
        record("replace-stale", reason=late["reason"], stored_unchanged=True)



# -- C286 TASK-008 (REQ-006): the form with several parts, through the adapter ---------------------------------
TWO = [{"component": "Bezel", "name": "dial", "offset": [0.035, 0.0, 0.15],
        "set": [{"param": "outer_radius", "value": "12[mm]"}, {"param": "inner_radius", "value": "8[mm]"}]},
       {"component": "Bezel", "name": "dial_two", "offset": "vec3(-0.035[m], 0[m], 0.15[m])",
        "set": [{"param": "outer_radius", "value": "10[mm]"}, {"param": "inner_radius", "value": "6[mm]"}]}]


class SeveralPartsCases(unittest.TestCase):
    def parts(self, adapter, request_id, base=None, parts=None):
        return adapter.tool("instantiate", {"request_id": request_id, "expected_revision": base or adapter.accepted(),
                                            "assembly": "housing", "parts": parts or TWO})

    def test_a_stale_revision_refuses_the_whole_request(self):
        with Adapter() as adapter:
            start = adapter.accepted()
            first = self.parts(adapter, "parts-first")
            self.assertEqual(first["outcome"], "accepted", first)
            before = adapter.stored()
            late = self.parts(adapter, "parts-late", base=start,
                              parts=[{**TWO[0], "name": "dial_three"}, {**TWO[1], "name": "dial_four"}])
            self.assertEqual((late["outcome"], late["reason"]), ("refused", "stale_revision"), late)
            self.assertEqual(late["accepted_revision"], before["accepted"])
            self.assertEqual(adapter.stored(), before)
            record("parts-stale-revision", reason=late["reason"], stored_unchanged=True)

    def test_a_lost_response_is_settled_and_the_request_is_applied_at_most_once(self):
        with Adapter(fault_plan={"lose": ["parts-lost"]}) as adapter:
            start = adapter.accepted()
            first = self.parts(adapter, "parts-lost", base=start)
            self.assertEqual((first["outcome"], first["reason"]), ("unknown", "lost"), first)
            self.assertIn("parts-lost", first["next"])
            again = self.parts(adapter, "parts-lost", base=start)
            accepted = adapter.accepted()
            self.assertNotEqual(accepted, start)
            reconciled = adapter.tool("reconcile", {"request_id": "parts-lost"})
            self.assertEqual(reconciled["outcome"], "accepted", reconciled)
            third = self.parts(adapter, "parts-lost", base=start)
            self.assertEqual(adapter.accepted(), accepted)
            source = adapter.stored()
            identities = adapter.identities()
            self.assertIn("housing.dial", identities)
            self.assertIn("housing.dial_two", identities)
            record("parts-lost-settled", first=first["outcome"], again=again.get("outcome"),
                   reconciled=reconciled["outcome"], third=third.get("outcome"), applied_once=True,
                   accepted=source["accepted"])


if __name__ == "__main__":
    unittest.main()
