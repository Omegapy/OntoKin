"""C279 TASK-013: executed protocol cases of ontokin.author/0.2 on C277's 103-part assembly (REQ-004, REQ-005).

Each case starts ``python -m ontokin.authoring serve`` as a child process on a project of
``examples/authoring/static-assembly`` (profile parametric-0.1) and talks to it with a scripted client
(no model). The cases: an edit of a delivered dimension and an ``instantiate`` of a placeable
component, each followed by a valid edit and a fresh delivery; and a lost response, a call past its
time limit, a repeated request and a reused identity. After each accepted request a comparison that
reads the stored sources directly shows that every part the request did not address kept its stable
identity, its geometry recipe (with its material) and its placement.

When the environment names ``C279_CASES_OUT``, each case appends its observed record to
``protocol-cases.jsonl`` there and copies the delivered GLB and sidecar of its final revision.
"""
from __future__ import annotations

import json
import os
import shutil
from pathlib import Path
import tempfile
import time
import unittest

from authoring_support import ROOT, sha256
from ontokin.authoring.interface import AuthoringInterface
from ontokin.authoring.mcp_client import StdioClient

BUNDLE = ROOT / "examples/authoring/static-assembly/bundle.json"
PROJECT = "static-assembly"
OUT = os.environ.get("C279_CASES_OUT")
WIDTH = "exterior.tire_section_width"
TIRES = {f"exterior.wheels[{key!r}]".replace("'", '"') for key in ("front-left", "front-right", "rear-left", "rear-right")}


def record(case: str, **observed) -> None:
    if OUT:
        with (Path(OUT) / "protocol-cases.jsonl").open("a", encoding="utf-8") as stream:
            stream.write(json.dumps({"case": case, **observed}, ensure_ascii=False, default=str) + "\n")


class Adapter:
    def __init__(self, *, fault_plan: dict | None = None, tool_timeout: float | None = None):
        self._dir = tempfile.TemporaryDirectory(prefix="c279-mcp-")
        self.base = Path(self._dir.name)
        bundle = json.loads(BUNDLE.read_text(encoding="utf-8"))
        AuthoringInterface.create_project(self.base / "store", PROJECT, bundle, outputs=self.base / "out").close()
        extra = []
        if fault_plan is not None:
            (self.base / "faults.json").write_text(json.dumps(fault_plan), encoding="utf-8")
            extra += ["--fault-plan", str(self.base / "faults.json")]
        if tool_timeout is not None:
            extra += ["--tool-timeout", str(tool_timeout)]
        self.client = StdioClient.start(store=self.base / "store", project=PROJECT, outputs=self.base / "out",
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

    def edit(self, request_id, value, base=None):
        return self.tool("edit", {"request_id": request_id, "expected_revision": base or self.accepted(),
                                  "set": [{"path": WIDTH, "value": value}]})

    def instantiate(self, request_id, base=None):
        return self.tool("instantiate", {"request_id": request_id, "expected_revision": base or self.accepted(),
                                         "assembly": "exterior", "component": "Block", "name": "c279_block",
                                         "offset": [0.0, 1.0, 0.0],
                                         "set": [{"param": "size", "value": "vec3(0.1[m], 0.05[m], 0.1[m])"}]})

    def parts(self, revision: str) -> dict:
        """Every object of a stored revision, read from the store with its definition, recipe and placement."""
        from ontokin.parametric.service import ParametricService
        service = ParametricService(self.base / "store")
        try:
            compiler = service._runtime.compile_program(service.read_program(PROJECT, revision))
            model = compiler.model
            return {path: {"element_id": list(obj.element_id),
                           "definition_id": list(compiler.occurrence_provenance[path]["definition_id"] or []),
                           "geometry": json.dumps(obj.geometry, sort_keys=True, default=repr),
                           "appearance": repr(obj.appearance),
                           "placement": repr(obj.placement),
                           "owner": obj.owner}
                    for path, obj in model.objects.items()}
        finally:
            service.close()

    def keep_delivery(self, case: str, revision: str) -> dict:
        glb = self.tool("artifact", {"kind": "glb", "revision": revision})["handle"]
        semantic = self.tool("artifact", {"kind": "semantic", "revision": revision})["handle"]
        kept = {"glb": glb["state"], "semantic": semantic["state"]}
        if OUT and glb["state"] == "ready" and semantic["state"] == "ready":
            target = Path(OUT) / case
            target.mkdir(parents=True, exist_ok=True)
            for handle, name in ((glb, "shell.glb"), (semantic, "shell.semantic.json")):
                shutil.copyfile(handle["path"], target / name)
                kept[name] = sha256(Path(handle["path"]).read_bytes())
        return kept


class LargeAssemblyCases(unittest.TestCase):
    def assert_unaddressed_parts_kept(self, before: dict, after: dict, addressed: set, added: set = frozenset()):
        self.assertEqual(set(after) - set(before), set(added))
        self.assertFalse(set(before) - set(after))
        for path in before:
            if path in addressed:
                continue
            self.assertEqual(before[path], after[path], path)

    def test_an_edit_of_a_delivered_dimension_then_a_follow_up_and_a_fresh_delivery(self):
        with Adapter() as adapter:
            start = adapter.accepted()
            started = time.monotonic()
            first = adapter.edit("width-215", "215[mm]", base=start)
            first_s = time.monotonic() - started
            self.assertEqual(first["outcome"], "accepted", first)
            self.assertNotIn("bounds", first["changed_parts"])  # the GLB was ready: no bounds not_ready (C286, D6)
            self.assertTrue(all(len(p["bounds"]) == 6 for p in first["changed_parts"]["items"]))
            changed = {part["part"] for part in first["changed_parts"]["items"]}
            follow = adapter.edit("width-225", "225[mm]", base=first["edit_revision"])
            self.assertEqual(follow["outcome"], "accepted", follow)
            final = follow["edit_revision"]
            delivery = adapter.keep_delivery("edit", final)
            self.assertEqual((delivery["glb"], delivery["semantic"]), ("ready", "ready"))
            before, after = adapter.parts(start), adapter.parts(final)
            addressed = {p for p in before if p in TIRES or p.startswith(tuple(t + "." for t in TIRES))} | {"exterior"}
            self.assert_unaddressed_parts_kept(before, after, addressed)
            self.assertTrue(any(before[p] != after[p] for p in addressed if p in before), "the edit changed the tires")
            record("edit-follow-up-delivery", first=first["outcome"], first_elapsed_s=round(first_s, 3),
                   changed_parts=sorted(changed), follow_up=follow["outcome"], final_revision=final, delivery=delivery,
                   parts=len(after), unaddressed_kept=True)

    def test_an_instantiate_then_a_follow_up_and_a_fresh_delivery(self):
        with Adapter() as adapter:
            start = adapter.accepted()
            started = time.monotonic()
            added = adapter.instantiate("add-block", base=start)
            added_s = time.monotonic() - started
            self.assertEqual(added["outcome"], "accepted", added)
            follow = adapter.edit("width-215", "215[mm]", base=added["edit_revision"])
            self.assertEqual(follow["outcome"], "accepted", follow)
            final = follow["edit_revision"]
            delivery = adapter.keep_delivery("instantiate", final)
            self.assertEqual((delivery["glb"], delivery["semantic"]), ("ready", "ready"))
            before, middle = adapter.parts(start), adapter.parts(added["edit_revision"])
            self.assert_unaddressed_parts_kept(before, middle, {"exterior"}, added={"exterior.c279_block"})
            record("instantiate-follow-up-delivery", instantiate=added["outcome"], elapsed_s=round(added_s, 3),
                   follow_up=follow["outcome"], final_revision=final, delivery=delivery, parts=len(middle),
                   unaddressed_kept=True)

    def test_a_lost_response_is_reconciled_by_identity(self):
        with Adapter(fault_plan={"lose": ["lost-1"]}) as adapter:
            start = adapter.accepted()
            first = adapter.edit("lost-1", "215[mm]", base=start)
            self.assertEqual((first["outcome"], first["reason"]), ("unknown", "lost"))
            reconciled = adapter.tool("reconcile", {"request_id": "lost-1"})
            self.assertEqual(reconciled["outcome"], "accepted")
            again = adapter.edit("lost-1", "215[mm]", base=start)
            self.assertEqual(adapter.accepted(), reconciled["accepted_revision"])
            record("lost-response", first=first["outcome"], reconciled=reconciled["outcome"],
                   repeated_same_identity=again["outcome"])

    def test_a_call_past_its_time_limit_is_reconciled_by_identity(self):
        with Adapter(fault_plan={"delay": {"slow-1": 6}}, tool_timeout=4) as adapter:
            start = adapter.accepted()
            result = adapter.edit("slow-1", "215[mm]", base=start)
            self.assertEqual(result["outcome"], "unknown")
            time.sleep(10)
            reconciled = adapter.tool("reconcile", {"request_id": "slow-1"})
            self.assertEqual(reconciled["outcome"], "accepted")
            self.assertNotEqual(reconciled["accepted_revision"], start)
            record("timeout", first=result["outcome"], reconciled=reconciled["outcome"])

    def test_a_repeated_request_is_applied_once_and_a_reused_identity_is_refused(self):
        with Adapter() as adapter:
            start = adapter.accepted()
            first = adapter.edit("same-1", "215[mm]", base=start)
            self.assertEqual(first["outcome"], "accepted")
            committed = adapter.accepted()
            repeated = adapter.edit("same-1", "215[mm]", base=start)
            self.assertEqual(adapter.accepted(), committed)
            self.assertEqual(repeated.get("edit_revision"), first["edit_revision"])
            reused = adapter.edit("same-1", "230[mm]", base=committed)
            self.assertEqual((reused["outcome"], reused["reason"]), ("refused", "request_id_reused"))
            self.assertEqual(adapter.accepted(), committed)
            record("repeat-and-reuse", first=first["outcome"], repeated=repeated["outcome"],
                   repeated_revision_equal=repeated.get("edit_revision") == first["edit_revision"],
                   reused=(reused["outcome"], reused["reason"]))


if __name__ == "__main__":
    unittest.main()
