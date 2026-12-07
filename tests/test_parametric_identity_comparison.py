"""C279 (TASK-011, TASK-012; REQ-004 to REQ-006): the identity comparison of the parametric binding.

The concise interface's ``ParametricService`` compares, for an edit, the class definition of every
object occurrence of the accepted revision with the candidate's. These tests show:

- that the pairs of occurrence key and definition which the binding's comparison uses equal the
  pairs that the generic inspection reads, on every parametric fixture and on C277's 103-part
  assembly (the generic reading inspects one revision at a time, outside a service request);
- that an edit and an instantiate of the 103-part assembly complete under the unchanged ceilings;
- the five failure paths of REQ-005, on a small project and on the 103-part assembly: an invalid
  candidate, a stale revision, a class substitution under an existing occurrence key, a cancellation
  and an exhausted operation budget, the last two at each boundary that the design note lists
  (B1: the base's compilation; B2: the candidate's compilation; B3: the pass over the candidate's
  occurrences). Each leaves the accepted revision, the accepted source bytes and every stored
  artifact as they were.

When the environment names ``C279_CASES_OUT``, each case appends its observed record to
``identity-cases.jsonl`` there.
"""
from __future__ import annotations

import hashlib
import json
import os
import sqlite3
import tempfile
import time
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROTOCOL = "ontokin.agent/0.2"
ASSEMBLY = ROOT / "examples/authoring/static-assembly/bundle.json"
FIXTURES = sorted(p for p in (ROOT / "examples/authoring").glob("*/bundle.json")
                  if 'profile \\"parametric-0.1\\"' in p.read_text(encoding="utf-8"))
OUT = os.environ.get("C279_CASES_OUT")

SMALL = '''ontokin "0.2";
module Probe @ "probe";
profile "parametric-0.1";

public class Block @ "block" {
    public param parent_frame @ "parent-frame": FrameRef = world;
    public param offset @ "offset": Vec3<Length> = vec3(0[m], 0[m], 0[m]);
    public param size @ "size": Vec3<Length> = vec3(0.1[m], 0.1[m], 0.1[m]);
    geometry = box(self.size);
    appearance = rgba(0.12, 0.12, 0.13, 1);
    public follow mounting @ "mounting" {
        parent = self.parent_frame;
        child = self;
        offset = pose(self.parent_frame, self.offset, quat(1, 0, 0, 0));
    }
}

public class Slab @ "slab" {
    public param parent_frame @ "parent-frame": FrameRef = world;
    public param offset @ "offset": Vec3<Length> = vec3(0[m], 0[m], 0[m]);
    public param size @ "size": Vec3<Length> = vec3(0.3[m], 0.02[m], 0.3[m]);
    geometry = box(self.size);
    appearance = rgba(0.6, 0.6, 0.62, 1);
    public follow mounting @ "mounting" {
        parent = self.parent_frame;
        child = self;
        offset = pose(self.parent_frame, self.offset, quat(1, 0, 0, 0));
    }
}

public class Pair @ "pair" {
    geometry = empty();
    public part left @ "left": Block {
        parent_frame = self.frame;
        offset = vec3(-0.2[m], 0[m], 0[m]);
    }
    public part right @ "right": Block {
        parent_frame = self.frame;
        offset = vec3(0.2[m], 0[m], 0[m]);
    }
}

scene Probe @ "probe" {
    duration = 1[s];
    gravity = vector(world, 0[m/s^2], 0[m/s^2], 0[m/s^2]);
    object pair @ "pair": Pair {
        placement = pose(world, vec3(0[m], 0.5[m], 0[m]), quat(1, 0, 0, 0));
        left.size = vec3(0.1[m], 0.1[m], 0.1[m]);
    }
}
'''

# Each project: (bundle, the valid edit, the invalid edit, the class substitution).
# The class substitution keeps an occurrence key and names another placeable class of the entry.
PROJECTS = {
    "small": {"bundle": {"schema_version": "ontokin.bundle/0.1",
                         "entry": {"filename": "main.ok", "source": SMALL}, "modules": []},
              "edit": ("pair.left.size", "vec3(0.12[m], 0.1[m], 0.1[m])"),
              "invalid": ("pair.left.size", "vec3(0.12, 0.1, 0.1)"),
              "substitute": (("entry", "probe", "definitions", "pair", "right"),
                             'public part right @ "right": Block', "Block", "Slab")},
    "assembly": {"bundle": None,
                 "edit": ("exterior.tire_section_width", "215[mm]"),
                 "invalid": ("exterior.tire_section_width", "215"),
                 "substitute": (("entry", "static-assembly", "definitions", "exterior-parts", "roof"),
                                'public part roof @ "roof": RoofPanel', "RoofPanel", "DoorPanel")},
}


def record(case: str, **observed) -> None:
    if OUT:
        with (Path(OUT) / "identity-cases.jsonl").open("a", encoding="utf-8") as stream:
            stream.write(json.dumps({"case": case, **observed}, ensure_ascii=False, default=str) + "\n")


def bundle_of(name: str) -> dict:
    data = PROJECTS[name]["bundle"]
    return data if data is not None else json.loads(ASSEMBLY.read_text(encoding="utf-8"))


class Project:
    """One ``ParametricService`` store with one accepted project, driven as the concise interface drives it."""

    def __init__(self, name: str):
        from ontokin.parametric.service import ParametricService
        self.name = name
        self._dir = tempfile.TemporaryDirectory(prefix="c279-identity-")
        self.service = ParametricService(Path(self._dir.name) / "store")
        self.path = self.service._store.database_path
        self.project = "p-" + name
        self._ids = 0
        created = self.request("create", bundle=bundle_of(name), expected_program_revision=None,
                               requested_level="evaluated")
        assert created["status"] == "succeeded", created
        self.base = created["accepted_program_revision"]

    def close(self):
        self.service.close()
        self._dir.cleanup()

    def __enter__(self):
        return self

    def __exit__(self, *_):
        self.close()

    def rid(self, prefix: str) -> str:
        self._ids += 1
        return f"{prefix}-{self._ids}"

    def request(self, operation: str, request_id: str | None = None, **fields) -> dict:
        return self.service.handle({"schema_version": PROTOCOL, "project_id": self.project,
                                    "request_id": request_id or self.rid(operation), "operation": operation, **fields})

    def accepted(self) -> str:
        return self.service.accepted_revision(self.project)

    def value_patch(self, base: str, path: str, value: str) -> list:
        from ontokin.authoring.interface import AuthoringInterface
        shim = AuthoringInterface.__new__(AuthoringInterface)
        shim.service, shim.project, shim._transport, shim.call_timeout = self.service, self.project, self.service.handle, 600.0
        patch, _ = AuthoringInterface._target(shim, self.rid("target"), 0, base, path, value)
        return [patch]

    def substitute_patch(self, base: str) -> list:
        element_id, declaration, old, new = PROJECTS[self.name]["substitute"]
        entry = self.service.read_program(self.project, base).entry
        start = entry.raw.index(declaration.encode("utf-8")) + len(declaration) - len(old)
        return [{"source_id": entry.source_id, "source_revision": entry.revision, "element_id": list(element_id),
                 "start_byte": start, "end_byte": start + len(old), "expected_text": old, "replacement": new}]

    def instantiate_patches(self, base: str) -> list:
        from ontokin.authoring.interface import AuthoringInterface
        args = {"assembly": "exterior", "component": "Block", "name": "c279_block",
                "offset": [0.0, 1.0, 0.0], "set": [{"param": "size", "value": "vec3(0.1[m], 0.05[m], 0.1[m])"}]}
        patches, _, _ = AuthoringInterface._construction_patch(self.service.read_program(self.project, base),
                                                               args["assembly"], AuthoringInterface._instantiate_parts(args))
        return patches

    def edit(self, patches: list, base: str | None = None, request_id: str | None = None, **fields) -> dict:
        return self.request("edit", request_id, expected_program_revision=base or self.accepted(),
                            requested_level="evaluated", patches=patches, **fields)

    def snapshot(self) -> dict:
        """The accepted revision, every accepted source's bytes and every stored artifact, read from the store."""
        db = sqlite3.connect(self.path)
        try:
            tables = {row[0] for row in db.execute("SELECT name FROM sqlite_master WHERE type='table'")}
            accepted = db.execute("SELECT id, accepted_revision FROM projects ORDER BY id").fetchall()
            sources = [(r[0], r[1], hashlib.sha256(r[2]).hexdigest()) for r in
                       db.execute("SELECT project_id, revision, raw FROM sources WHERE accepted_once=1 ORDER BY 1, 2")]
            artifacts = [(r[0], r[1], r[2], hashlib.sha256(r[3]).hexdigest()) for r in
                         db.execute("SELECT project_id, id, sha256, data FROM artifacts ORDER BY 1, 2")]
            extra = {}
            for table in sorted(tables - {"metadata", "projects", "sources", "sessions", "requests", "runs", "artifacts",
                                          "sqlite_sequence"}):
                rows = db.execute(f"SELECT * FROM {table}").fetchall()
                extra[table] = hashlib.sha256(repr(sorted(map(repr, rows))).encode()).hexdigest()
            return {"accepted": accepted, "sources": sources, "artifacts": artifacts, "other_tables": extra}
        finally:
            db.close()

    def cancel_running(self, request_id: str) -> None:
        """What the service's cancel operation does to a running request (``agent.py``), done directly."""
        db = sqlite3.connect(self.path, timeout=30)
        try:
            with db:
                db.execute("UPDATE requests SET cancel_requested=1 WHERE project_id=? AND id=?", (self.project, request_id))
        finally:
            db.close()


def generic_pairs(program) -> dict:
    """The generic inspection's reading (``AgentService._identity_gate``) of one revision.

    ``inspect_revision`` is called with the generic gate's selector, fields and limit, outside any
    service request (no request check), each revision on its own budget. The generic gate reads two
    revisions within one request's ceiling, which is what fails; one revision's reading fits.
    """
    from ontokin import program_runtime
    inspected = program_runtime.inspect_revision(program, selector={"kind": "object"}, fields=["identity"],
                                                 limit=1000, budgets=None, check=None, profile="parametric-0.1")
    assert inspected["outcome"] == "valid" and not inspected.get("truncated"), inspected.get("diagnostics")
    return {tuple(item["element_id"]): item["identity"].get("definition_id") for item in inspected["items"]}


class DifferentialReading(unittest.TestCase):
    """The binding's identity data equals the generic inspection's on every parametric fixture."""

    def test_pairs_equal_the_generic_inspection_on_every_parametric_fixture(self):
        from ontokin.bundle import load_bundle
        from ontokin.parametric.service import ParametricService
        self.assertIn(ASSEMBLY, FIXTURES)
        self.assertGreaterEqual(len(FIXTURES), 4)
        for path in FIXTURES:
            with self.subTest(fixture=path.parent.name), tempfile.TemporaryDirectory() as tmp:
                program = load_bundle(json.loads(path.read_text(encoding="utf-8")))
                service = ParametricService(Path(tmp) / "s.sqlite3")
                try:
                    pairs = service._occurrence_definitions(program, check=lambda: None, budgets=None)
                finally:
                    service.close()
                generic = generic_pairs(program)
                self.assertEqual(pairs, generic)
                record("differential", fixture=path.parent.name, occurrences=len(pairs), equal=pairs == generic,
                       generic_reading="one revision on its own ordinary budget, outside a service request")


class LargeAssemblyEditing(unittest.TestCase):
    """REQ-004 at the service: an edit and an instantiate of the 103-part assembly complete."""

    def test_an_edit_and_an_instantiate_complete_under_the_ordinary_ceilings(self):
        for kind in ("edit", "instantiate"):
            with self.subTest(kind=kind), Project("assembly") as project:
                base = project.accepted()
                patches = (project.value_patch(base, "exterior.tire_section_width", "215[mm]") if kind == "edit"
                           else project.instantiate_patches(base))
                started = time.monotonic()
                response = project.edit(patches, base)
                elapsed = time.monotonic() - started
                self.assertEqual(response["status"], "succeeded", response.get("diagnostics"))
                self.assertNotEqual(project.accepted(), base)
                follow = project.edit(project.value_patch(project.accepted(), "exterior.tire_section_width", "225[mm]"))
                self.assertEqual(follow["status"], "succeeded", follow.get("diagnostics"))
                record("large-assembly-" + kind, status=response["status"], elapsed_s=round(elapsed, 3),
                       follow_up=follow["status"])


class FailurePaths(unittest.TestCase):
    """REQ-005: every failure path leaves the accepted design unchanged and publishes nothing as ready."""

    def assert_unchanged(self, project: Project, before: dict, response: dict, case: str):
        after = project.snapshot()
        self.assertEqual(after, before, case)
        self.assertNotEqual(response["status"], "succeeded", case)
        self.assertIn(response.get("accepted_program_revision"), (None, before["accepted"][0][1]), case)
        self.assertEqual(project.accepted(), before["accepted"][0][1])
        result = response.get("result") or {}
        self.assertNotIn("artifact_id", result, case)

    def test_an_invalid_candidate(self):
        for name in PROJECTS:
            with self.subTest(project=name), Project(name) as project:
                path, value = PROJECTS[name]["invalid"]
                before = project.snapshot()
                response = project.edit(project.value_patch(project.accepted(), path, value))
                self.assert_unchanged(project, before, response, "invalid")
                self.assertEqual(response["status"], "rejected")
                record("invalid-candidate", project=name, status=response["status"],
                       codes=[d.get("code") for d in response.get("diagnostics", [])][:3])

    def test_a_stale_revision(self):
        for name in PROJECTS:
            with self.subTest(project=name), Project(name) as project:
                base = project.accepted()
                path, value = PROJECTS[name]["edit"]
                accepted = project.edit(project.value_patch(base, path, value), base)
                self.assertEqual(accepted["status"], "succeeded", accepted.get("diagnostics"))
                before = project.snapshot()
                stale = project.edit(project.value_patch(base, path, value), base)
                self.assert_unchanged(project, before, stale, "stale")
                self.assertTrue(any(d.get("category") == "stale" for d in stale.get("diagnostics", [])))
                record("stale-revision", project=name, status=stale["status"],
                       codes=[d.get("code") for d in stale.get("diagnostics", [])][:3])

    def test_a_class_substitution_under_an_existing_key(self):
        for name in PROJECTS:
            with self.subTest(project=name), Project(name) as project:
                before = project.snapshot()
                response = project.edit(project.substitute_patch(project.accepted()))
                self.assert_unchanged(project, before, response, "substitution")
                codes = [d.get("code") for d in response.get("diagnostics", [])]
                self.assertIn("OKL-E-ID", codes)
                diagnostic = next(d for d in response["diagnostics"] if d.get("code") == "OKL-E-ID")
                self.assertEqual(diagnostic.get("category"), "invalid")
                self.assertEqual(diagnostic.get("phase"), "binding")
                self.assertIn("LANG-007", diagnostic.get("rule_ids") or [])
                element_id = list(PROJECTS[name]["substitute"][0])
                occurrence = (["probe", "probe", "pair", "right"] if name == "small"
                              else ["static-assembly", "static-assembly", "exterior", "roof"])
                self.assertEqual(diagnostic["details"]["changed_occurrences"], [occurrence], element_id)
                record("class-substitution", project=name, status=response["status"], code="OKL-E-ID",
                       changed=diagnostic["details"]["changed_occurrences"])

    def _at_boundary(self, project: Project, boundary: str, action):
        """Run a valid edit and act at a boundary of the comparison: B1, B2 or B3 (IDENTITY-COMPARISON.md)."""
        service = project.service
        runtime = service._runtime
        original_compile = runtime.compile_program
        original_gate = service._identity_gate
        state = {"in_gate": False, "compiles": 0}

        def gate(*args, **kwargs):
            state["in_gate"] = True
            try:
                return original_gate(*args, **kwargs)
            finally:
                state["in_gate"] = False

        def compile_program(source, **kwargs):
            if state["in_gate"]:
                state["compiles"] += 1
                if (boundary, state["compiles"]) in (("B1", 1), ("B2", 2)):
                    action(kwargs.get("check"))
                result = original_compile(source, **kwargs)
                if (boundary, state["compiles"]) == ("B3", 2):
                    action(kwargs.get("check"))
                return result
            return original_compile(source, **kwargs)
        service._identity_gate = gate
        runtime.compile_program = compile_program
        try:
            path, value = PROJECTS[project.name]["edit"]
            request_id = project.rid("boundary-" + boundary)
            patches = project.value_patch(project.accepted(), path, value)
            state["request_id"] = request_id
            self._request_id = request_id
            return project.edit(patches, request_id=request_id), state
        finally:
            del service._identity_gate
            del runtime.compile_program

    def test_a_cancellation_at_each_boundary(self):
        for name in PROJECTS:
            for boundary in ("B1", "B2", "B3"):
                with self.subTest(project=name, boundary=boundary), Project(name) as project:
                    before = project.snapshot()

                    def cancel(_check, project=project):
                        project.cancel_running(self._request_id)
                        time.sleep(0.02)  # past the check's 5 ms polling interval
                    response, state = self._at_boundary(project, boundary, cancel)
                    self.assertGreaterEqual(state["compiles"], 1 if boundary == "B1" else 2,
                                            "the comparison compiles both revisions")
                    self.assert_unchanged(project, before, response, f"cancel {boundary}")
                    self.assertEqual(response["status"], "cancelled")
                    record("cancellation", project=name, boundary=boundary, status=response["status"])

    def test_an_exhausted_budget_at_each_boundary(self):
        for name in PROJECTS:
            for boundary in ("B1", "B2", "B3"):
                with self.subTest(project=name, boundary=boundary), Project(name) as project:
                    before = project.snapshot()

                    def exhaust(check):
                        # Leave the request a few operations: the next stretch of work exhausts it.
                        check.limits["max_operations"] = check.operations + 3
                    response, state = self._at_boundary(project, boundary, exhaust)
                    self.assert_unchanged(project, before, response, f"exhaust {boundary}")
                    self.assertEqual(response["status"], "failed")
                    diagnostic = response["diagnostics"][0]
                    self.assertEqual((diagnostic["code"], diagnostic["details"]["budget"]),
                                     ("OKL-E-RESOURCE", "max_operations"))
                    record("exhausted-budget", project=name, boundary=boundary, status=response["status"],
                           code=diagnostic["code"])


if __name__ == "__main__":
    unittest.main()
