"""C282 (DEC-016's narrow repair; REQ-037): the candidate's compilation handed from validation to the comparison.

docs/engineering/stage3-static-exterior-c282/COMPILE-HANDOVER.md specifies it. These tests are its
verification list:

1. the edit path of ``ParametricRuntime.validate_revision`` equals ``program_runtime.validate_revision``
   at every level, on every parametric example and on invalid and unsupported sources, with the same
   counted operations;
2. the pairs taken from the handed compiler equal those of a fresh compilation;
3. an edit compiles three times where it compiled four, and the other operations as before;
4. an edit with and without the handover gives equal responses, apart from counts and time;
5. (C279's identity-comparison tests and the parametric suites, run unchanged);
6. the slot is used only for its revision and limits, and only after the support check.
"""
from __future__ import annotations

import json
import tempfile
import types
import unittest
from pathlib import Path
from unittest import mock

from ontokin import program_runtime
from ontokin.agent import _Check
from ontokin.bundle import load_bundle
from ontokin.diagnostics import OntoKinError
from ontokin.parametric import entry
from ontokin.parametric.service import ParametricRuntime, ParametricService, _EditCheck

ROOT = Path(__file__).resolve().parents[1]
PROTOCOL = "ontokin.agent/0.2"
FIXTURES = sorted(p for p in (ROOT / "examples/authoring").glob("*/bundle.json")
                  if 'profile \\"parametric-0.1\\"' in p.read_text(encoding="utf-8"))
LEVELS = ("represented", "constructed", "evaluated", "delivered", "bogus")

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
    geometry = box(vec3(0.3[m], 0.02[m], 0.3[m]));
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
    public part right @ "right": Slab {
        parent_frame = self.frame;
        offset = vec3(0.2[m], 0[m], 0[m]);
    }
}

scene Probe @ "probe" {
    duration = 1[s];
    gravity = vector(world, 0[m/s^2], 0[m/s^2], 0[m/s^2]);
    object pair @ "pair": Pair {
        placement = pose(world, vec3(0[m], 0.5[m], 0[m]), quat(1, 0, 0, 0));
    }
}
'''


def bundle_of(text):
    return {"schema_version": "ontokin.bundle/0.1",
            "entry": {"filename": "main.ok", "source": text}, "modules": []}


class CountingEditCheck(_EditCheck):
    """An edit's check outside a service: it counts, and never cancels."""

    def __init__(self):  # noqa: D401 - no service, no store
        self.validated = None
        self.operations = 0

    def __call__(self):
        self.operations += 1


class LimitedEditCheck(CountingEditCheck):
    """An edit's check that refuses past ``limit`` operations, as ``_Check`` does."""

    def __init__(self, limit):
        super().__init__()
        self.limit = limit

    def __call__(self):
        self.operations += 1
        if self.operations > self.limit:
            raise OntoKinError("OKL-E-RESOURCE", "The request exhausted max_operations.", category="resource_limit",
                               phase="support", details={"budget": "max_operations", "limit": self.limit})


class Counting:
    def __init__(self):
        self.operations = 0

    def __call__(self):
        self.operations += 1


def plain(value):
    return json.loads(json.dumps(value, sort_keys=True))


class DifferentialValidation(unittest.TestCase):
    def sources(self):
        for path in FIXTURES:
            yield path.parent.name, load_bundle(json.loads(path.read_text(encoding="utf-8")))
        yield "small", load_bundle(bundle_of(SMALL))
        yield "invalid", load_bundle(bundle_of(SMALL.replace("geometry = box(self.size);", "geometry = box(self.nothing);")))
        yield "syntax", load_bundle(bundle_of(SMALL.replace("scene Probe", "scene Probe Probe")))
        yield "other-profile", load_bundle(bundle_of(SMALL.replace('profile "parametric-0.1";', 'profile "construction-0.1";')))

    def test_the_edit_path_equals_the_generic_validation(self):
        self.assertTrue(FIXTURES, "parametric examples exist")
        runtime = ParametricRuntime()
        for name, source in self.sources():
            for level in LEVELS:
                with self.subTest(source=name, level=level):
                    entry.MEMO.clear()
                    generic_check = Counting()
                    generic = program_runtime.validate_revision(source, level=level, check=generic_check,
                                                                profile=runtime.profile)
                    entry.MEMO.clear()
                    edit_check = CountingEditCheck()
                    handed = runtime.validate_revision(source, level=level, check=edit_check)
                    self.assertEqual(plain(handed), plain(generic))
                    self.assertEqual(edit_check.operations, generic_check.operations)
                    if generic["achieved_level"] is not None:
                        self.assertEqual(edit_check.validated[0], source.program_revision)

    def test_exhaustion_during_validation_ends_both_paths_alike(self):
        """The paths after compilation (support, evaluation, results) under an exhausted budget, at chosen points."""
        source = load_bundle(bundle_of(SMALL))
        runtime = ParametricRuntime()
        total = CountingEditCheck()
        runtime.validate_revision(source, level="evaluated", check=total)
        compiled = CountingEditCheck()
        program_runtime.compile_program(source, check=compiled, profile=runtime.profile)
        self.assertLess(compiled.operations, total.operations, "evaluation ticks after the compilation")
        points = sorted({1, compiled.operations // 2, compiled.operations, compiled.operations + 1,
                         (compiled.operations + total.operations) // 2, total.operations - 1})
        for limit in points:
            with self.subTest(limit=limit):
                outcomes = []
                for edit in (False, True):
                    check = LimitedEditCheck(limit)
                    generic = (lambda c=check: LimitedEditCheck.__call__(c))
                    try:
                        if edit:
                            result = runtime.validate_revision(source, level="evaluated", check=check)
                        else:
                            result = program_runtime.validate_revision(source, level="evaluated", check=generic,
                                                                       profile=runtime.profile)
                        outcomes.append(("result", plain(result)))
                    except OntoKinError as error:
                        outcomes.append(("raised", error.diagnostic.code, error.diagnostic.details.get("budget")))
                    outcomes[-1] += (check.operations,)
                self.assertEqual(outcomes[0], outcomes[1])
                self.assertEqual(outcomes[0][0], "raised")

    def test_without_an_edit_check_it_is_the_generic_validation(self):
        source = load_bundle(bundle_of(SMALL))
        with mock.patch.object(program_runtime, "validate_revision", wraps=program_runtime.validate_revision) as generic:
            ParametricRuntime().validate_revision(source, level="evaluated", check=Counting())
        generic.assert_called_once()


class HandedPairs(unittest.TestCase):
    def test_pairs_from_the_handed_compiler_equal_a_fresh_compilation(self):
        with tempfile.TemporaryDirectory() as tmp:
            service = ParametricService(Path(tmp) / "s.sqlite3")
            try:
                for path in FIXTURES + [None]:
                    text = bundle_of(SMALL) if path is None else json.loads(path.read_text(encoding="utf-8"))
                    source = load_bundle(text)
                    with self.subTest(source="small" if path is None else path.parent.name):
                        fresh = service._occurrence_definitions(source, check=Counting(), budgets=None)
                        check = CountingEditCheck()
                        service._runtime.validate_revision(source, level="evaluated", check=check)
                        with mock.patch.object(program_runtime, "_compile", side_effect=AssertionError("compiled again")):
                            handed = service._occurrence_definitions(source, check=check, budgets=None, kept=True)
                        self.assertEqual(handed, fresh)
            finally:
                service.close()


class ComparisonBoundary(unittest.TestCase):
    def test_a_stop_at_b2_falls_inside_the_candidates_pass(self):
        """C279's B2 (the candidate's compilation) has no compilation now: the next check is B3's first."""
        with tempfile.TemporaryDirectory() as tmp:
            service = ParametricService(Path(tmp) / "s.sqlite3")
            try:
                source = load_bundle(bundle_of(SMALL))
                check = LimitedEditCheck(10 ** 9)
                service._runtime.validate_revision(source, level="evaluated", check=check)
                check.limit = check.operations          # the next check exhausts the request
                with self.assertRaises(OntoKinError) as raised:
                    service._occurrence_definitions(source, check=check, budgets=None, kept=True)
                self.assertEqual(raised.exception.diagnostic.code, "OKL-E-RESOURCE")
                self.assertEqual(check.operations, check.limit + 1, "stopped at the pass's first check")
            finally:
                service.close()


class Service:
    def __init__(self, tmp):
        self.service = ParametricService(Path(tmp) / "s.sqlite3")
        self.n = 0

    def send(self, operation, **fields):
        self.n += 1
        return self.service.handle({"schema_version": PROTOCOL, "project_id": "p", "request_id": f"r{self.n}",
                                    "operation": operation, **fields})

    def value_patch(self, base, old, new):
        program = self.service.read_program("p", base)
        unit = program.sources["entry"]
        raw = unit.encode("utf-8") if isinstance(unit, str) else program.units[0].raw
        start = raw.index(old.encode("utf-8"))
        inspected = program_runtime.inspect_revision(program, fields=["identity", "source"], limit=1000,
                                                     profile="parametric-0.1")
        owner = min((item for item in inspected["items"]
                     for span in item["source"]["writable_spans"]
                     if span["source_id"] == "entry" and span["start_byte"] <= start
                     and start + len(old) <= span["end_byte"]),
                    key=lambda item: min(s["end_byte"] - s["start_byte"] for s in item["source"]["writable_spans"]))
        return [{"source_id": "entry", "source_revision": program.units[0].revision, "element_id": owner["element_id"],
                 "start_byte": start, "end_byte": start + len(old.encode("utf-8")),
                 "expected_text": old, "replacement": new}]


VARYING = {"request_id", "run_id", "elapsed_ms", "elapsed_seconds", "operations", "work"}


def strip(value):
    """A response without its counts, times and random run identities."""
    if isinstance(value, dict):
        return {k: strip(v) for k, v in value.items() if k not in VARYING}
    if isinstance(value, list):
        return [strip(v) for v in value]
    return value


class CompilationCount(unittest.TestCase):
    def run_requests(self, *, handover=True):
        compiles = []
        with tempfile.TemporaryDirectory() as tmp:
            service = Service(tmp)
            original = program_runtime._compile

            def counting(source, budget):
                compiles.append(source.program_revision)
                return original(source, budget)
            make = service.service._make_check
            if not handover:
                service.service._make_check = lambda task: _Check(service.service, task.request)
            try:
                with mock.patch.object(program_runtime, "_compile", side_effect=counting):
                    counts, responses = {}, {}
                    created = service.send("create", bundle=bundle_of(SMALL), expected_program_revision=None,
                                           requested_level="evaluated")
                    counts["create"], responses["create"] = len(compiles), created
                    base = created["accepted_program_revision"]
                    patches = service.value_patch(base, "-0.2[m]", "-0.25[m]")
                    del compiles[:]
                    edited = service.send("edit", expected_program_revision=base, requested_level="evaluated",
                                          patches=patches)
                    counts["edit"], responses["edit"] = len(compiles), edited
                    revision = edited["accepted_program_revision"]
                    for label, old, new in (("noop", "-0.25[m]", "-0.25[m]"),
                                            ("substitution", '"left": Block', '"left": Slab')):
                        patches = service.value_patch(revision, old, new)
                        del compiles[:]
                        responses[label] = service.send("edit", expected_program_revision=revision,
                                                        requested_level="evaluated", patches=patches)
                        counts[label] = len(compiles)
                    for operation, fields in (("validate", {"requested_level": "evaluated"}),
                                              ("inspect", {"selector": {"kind": "object"}, "fields": ["identity"], "limit": 100}),
                                              ("export", {"destination": "ontokin.parametric-glb/0.1"})):
                        del compiles[:]
                        responses[operation] = service.send(operation, program_revision=revision, **fields)
                        counts[operation] = len(compiles)
            finally:
                service.service._make_check = make
                service.service.close()
        return counts, responses

    def test_an_edit_compiles_three_times_and_the_rest_as_before(self):
        after, responses = self.run_requests()
        before, generic = self.run_requests(handover=False)
        for name, response in responses.items():
            if name != "substitution":
                self.assertEqual(response["status"], "succeeded", (name, response.get("diagnostics")))
        self.assertEqual(responses["substitution"]["diagnostics"][0]["code"], "OKL-E-ID")
        self.assertNotEqual(responses["substitution"]["status"], "succeeded")
        self.assertEqual(responses["substitution"]["accepted_program_revision"],
                         responses["noop"]["accepted_program_revision"], "the refused edit leaves the accepted revision")
        for edit in ("edit", "noop", "substitution"):
            self.assertEqual(before[edit], 4, edit)
            self.assertEqual(after[edit], 3, edit)
        for operation in ("create", "validate", "inspect", "export"):
            self.assertEqual(after[operation], before[operation], operation)
        for name in responses:
            self.assertEqual(strip(responses[name]), strip(generic[name]), name)


class SlotGuards(unittest.TestCase):
    def setUp(self):
        self.runtime = ParametricRuntime()
        self.source = load_bundle(bundle_of(SMALL))
        self.check = CountingEditCheck()
        self.runtime.validate_revision(self.source, level="evaluated", check=self.check)
        self.handed = self.check.validated[2]

    def test_it_is_handed_for_its_revision_and_limits(self):
        self.assertIs(self.runtime.compile_program(self.source, kept=True, check=self.check), self.handed)

    def test_not_without_kept(self):
        self.assertIsNot(self.runtime.compile_program(self.source, check=self.check), self.handed)

    def test_not_for_another_revision(self):
        other = load_bundle(bundle_of(SMALL.replace("-0.2[m]", "-0.3[m]")))
        compiled = self.runtime.compile_program(other, kept=True, check=self.check)
        self.assertIsNot(compiled, self.handed)
        self.assertEqual(len(compiled.model.objects), len(self.handed.model.objects))

    def test_not_under_other_limits(self):
        compiled = self.runtime.compile_program(self.source, kept=True, budgets={"max_operations": 90000}, check=self.check)
        self.assertIsNot(compiled, self.handed)

    def test_not_for_a_plain_check(self):
        plain_check = Counting()
        plain_check.validated = self.check.validated
        self.assertIsNot(self.runtime.compile_program(self.source, kept=True, check=plain_check), self.handed)

    def test_the_support_check_still_applies(self):
        unsupported = types.SimpleNamespace(
            model=types.SimpleNamespace(diagnostics=[], requested_capabilities=["probe.capability"],
                                        profile="parametric-0.1"),
            linked_program=types.SimpleNamespace(capabilities=[None]))
        self.check.validated = (self.check.validated[0], self.check.validated[1], unsupported)
        with self.assertRaises(OntoKinError) as raised:
            self.runtime.compile_program(self.source, kept=True, check=self.check)
        self.assertEqual(raised.exception.diagnostic.code, "OKL-E-CAPABILITY-UNSUPPORTED")


if __name__ == "__main__":
    unittest.main()
