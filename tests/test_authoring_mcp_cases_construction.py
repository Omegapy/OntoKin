"""C277 TASK-041 (REQ-019, REQ-020): executed protocol cases of instantiate through the production adapter.

Each case starts ``python -m ontokin.authoring serve`` as a child process on a store of the
instrument housing and drives it with a scripted client over standard input and output: an
accepted construction with the new part's identity and the existing identities unchanged; a
request outside the declared kinds refused; a stale revision refused with the accepted revision
named; a lost response reconciled by its request identity; and a repeated request applied at most
once. After each refused case the stored accepted source and artifacts are compared on bytes with
their state before. When ``C277_CASES_OUT`` names a directory, each case appends its observed
record to ``construction-cases.jsonl`` there.
"""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import sqlite3
import tempfile
import unittest

from authoring_support import ROOT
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
    def __init__(self, *, fault_plan: dict | None = None):
        self._dir = tempfile.TemporaryDirectory(prefix="c277-mcp-construction-")
        self.base = Path(self._dir.name)
        bundle = json.loads(BUNDLE.read_text(encoding="utf-8"))
        AuthoringInterface.create_project(self.base / "store", "housing", bundle, outputs=self.base / "out").close()
        extra = []
        if fault_plan is not None:
            (self.base / "faults.json").write_text(json.dumps(fault_plan), encoding="utf-8")
            extra += ["--fault-plan", str(self.base / "faults.json")]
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


if __name__ == "__main__":
    unittest.main()
