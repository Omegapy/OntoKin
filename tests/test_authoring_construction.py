"""C277 TASK-040 (REQ-020, DEC-012): the construction action instantiate, in process; C282 TASK-011
(REQ-016): the replacement, replace, on the same specimen with a second placeable component.

On the instrument housing a chrome Bezel is added as a new part "dial" of the assembly "housing":
it gets its own stable identity, the existing parts keep theirs, its delivered GLB passes the
independent checks, and its values can then be edited like any part's. Requests outside the
declared bounds are refused before submission, an invalid candidate by the service; each refusal
names the accepted revision and leaves the stored source and artifacts as they were.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import tempfile
import unittest

from authoring_support import variant_housing_bundle
from ontokin.authoring.interface import AuthoringInterface
from specimen_support import SpecimenProject, load_tool

DIAL = {"assembly": "housing", "component": "Bezel", "name": "dial", "offset": [0.035, 0.0, 0.15],
        "set": [{"param": "outer_radius", "value": "12[mm]"}, {"param": "inner_radius", "value": "8[mm]"}]}


def snapshot(project: SpecimenProject) -> dict:
    """The accepted revision, its source bytes and every stored artifact, read from the store directly."""
    service = project.ui.service
    accepted = project.ui.accepted()
    program = service.read_program(project.ui.project, accepted)
    files = {program.entry.filename: hashlib.sha256(program.entry.raw).hexdigest()}
    with service._store.connection() as db:
        stored = sorted((row[0], row[1]) for row in db.execute(
            "SELECT id, sha256 FROM artifacts WHERE project_id=?", (project.ui.project,)))
    return {"accepted": accepted, "files": files, "artifacts": stored}



def parts_only(result: dict) -> list:
    """The changed parts without their bounds (C286, section D6 adds bounds to each)."""
    return [{"part": item["part"], "fields": item["fields"]} for item in result["changed_parts"]["items"]]

class Construction(unittest.TestCase):
    def setUp(self):
        self.project = SpecimenProject("instrument-housing")

    def tearDown(self):
        self.project.close()

    def instantiate(self, request_id="dial-1", **changes):
        arguments = {"request_id": request_id, "expected_revision": self.project.ui.accepted(), **DIAL, **changes}
        return self.project.ui.call("instantiate", arguments)

    def test_a_new_part_with_its_own_identity_and_the_others_unchanged(self):
        before = {path: element for path, (element, _) in self.project.objects().items()}
        result = self.instantiate()
        self.assertEqual(result["outcome"], "accepted", result)
        # C286, section D6: each changed part carries its bounds; the GLB's handle comes with detail: true.
        self.assertEqual(parts_only(result), [{"part": "housing.dial", "fields": ["added"]}])
        self.assertEqual(len(result["changed_parts"]["items"][0]["bounds"]), 6)
        after = {path: element for path, (element, _) in self.project.objects().items()}
        self.assertEqual({k: after[k] for k in before}, before)
        self.assertEqual(after["housing.dial"], ["instrument-housing", "instrument-housing-specimen", "housing", "dial"])
        glb = self.project.glb()
        verify, bound = load_tool("verify_parametric_glb"), load_tool("parametric_deviation_bound")
        document, binary = verify.read_glb(glb)
        self.assertTrue(verify.check(document, binary)["passed"])
        self.assertTrue(verify.check_normals(document, binary, self.project.sidecar())["passed"])
        self.assertTrue(bound.judge(self.project.sidecar(), glb)["passed"])

    def test_the_new_part_is_then_edited_like_any_part(self):
        self.assertEqual(self.instantiate()["outcome"], "accepted")
        radius = self.project.edit("dial-radius", "housing.dial.outer_radius", "14[mm]")
        self.assertEqual(radius["outcome"], "accepted", radius)
        self.assertEqual(parts_only(radius), [{"part": "housing.dial", "fields": ["geometry"]}])
        moved = self.project.edit("dial-offset", "housing.dial.offset", "vec3(0.03[m], 0.01[m], 0.15[m])")
        self.assertEqual(moved["outcome"], "accepted", moved)
        self.assertAlmostEqual(self.project.value("housing.dial.outer_radius"), 0.014, places=12)

    def assert_refused(self, result, reason, before):
        self.assertEqual((result["outcome"], result["reason"]), ("refused", reason), result)
        self.assertEqual(result["accepted_revision"], before["accepted"])
        self.assertEqual(snapshot(self.project), before)

    def test_requests_outside_the_declared_bounds_are_refused_before_submission(self):
        before = snapshot(self.project)
        self.assert_refused(self.instantiate("shell", component="Shell"), "not_instantiable", before)
        self.assert_refused(self.instantiate("nobody", assembly="nobody"), "not_instantiable", before)
        self.assert_refused(self.instantiate("twice", name="bezel"), "duplicate_name", before)
        self.assert_refused(self.instantiate("unknown", set=[{"param": "mass", "value": "1[kg]"}]),
                            "not_instantiable", before)
        self.assert_refused(self.instantiate("frame", set=[{"param": "parent_frame", "value": "world"}]),
                            "not_instantiable", before)
        comment = self.instantiate("comment", set=[{"param": "outer_radius", "value": "12[mm] // x"}])
        self.assertEqual((comment["outcome"], comment["reason"]), ("refused", "invalid_arguments"), comment)
        self.assertEqual(snapshot(self.project), before)
        for name, value in (("name", "Dial"), ("component", "bezel"), ("offset", [0, 0, 9])):
            with self.subTest(name):
                result = self.instantiate("bad-" + name, **{name: value})
                self.assertEqual(result["error"]["code"], "invalid_arguments", result)
                self.assertEqual(snapshot(self.project), before)

    def test_an_invalid_candidate_and_a_stale_revision_are_refused_by_the_service(self):
        before = snapshot(self.project)
        wrong = self.instantiate("wrong-unit", set=[{"param": "outer_radius", "value": "12[kg]"}])
        self.assert_refused(wrong, "invalid_candidate", before)
        start = self.project.ui.accepted()
        self.assertEqual(self.instantiate("first")["outcome"], "accepted")
        late = self.project.ui.call("instantiate", {"request_id": "late", "expected_revision": start, **DIAL,
                                                    "name": "dial_two"})
        self.assertEqual((late["outcome"], late["reason"]), ("refused", "stale_revision"), late)
        self.assertEqual(late["accepted_revision"], self.project.ui.accepted())

    def test_a_repeated_request_is_applied_once(self):
        start = self.project.ui.accepted()
        first = self.instantiate("once")
        self.assertEqual(first["outcome"], "accepted")
        accepted = self.project.ui.accepted()
        again = self.project.ui.call("instantiate", {"request_id": "once", "expected_revision": start,
                                                     **DIAL})
        self.assertEqual(self.project.ui.accepted(), accepted)
        source = self.project.ui.service.read_program(self.project.ui.project, self.project.ui.accepted()).entry.raw
        self.assertEqual(source.count(b'public part dial @ "dial"'), 1)
        self.assertIn(again.get("outcome"), ("accepted", "refused"), again)


if __name__ == "__main__":
    unittest.main()


# -- C282 TASK-011 (REQ-016): the replacement, in process --------------------------------------------------
class VariantProject(SpecimenProject):
    """The instrument housing with the second placeable component Knob (authoring_support)."""

    def __init__(self):
        self.dir = Path(tempfile.mkdtemp(prefix="c282-replace-"))
        self.bundle = variant_housing_bundle()
        self.ui = AuthoringInterface.create_project(self.dir / "store.sqlite3", "instrument-housing", self.bundle,
                                                    outputs=self.dir / "out")


KNOB = {"assembly": "housing", "part": "dial", "component": "Knob", "name": "knob",
        "set": [{"param": "height", "value": "12[mm]"}]}


class Replacement(unittest.TestCase):
    def setUp(self):
        self.project = VariantProject()
        placed = self.project.ui.call("instantiate", {"request_id": "dial-1",
                                                      "expected_revision": self.project.ui.accepted(), **DIAL})
        self.assertEqual(placed["outcome"], "accepted", placed)

    def tearDown(self):
        self.project.close()

    def occurrences(self) -> dict:
        items = self.project.ui.call("inspect", {"selector": {"kind": "object"}, "fields": ["identity"],
                                                 "limit": 20})["items"]
        return {item["path"]: (item["element_id"], item["identity"]["class_name"]) for item in items}

    def replace(self, request_id="knob-1", **changes):
        arguments = {"request_id": request_id, "expected_revision": self.project.ui.accepted(), **KNOB, **changes}
        return self.project.ui.call("replace", arguments)

    def source(self) -> str:
        ui = self.project.ui
        return ui.service.read_program(ui.project, ui.accepted()).entry.raw.decode("utf-8")

    def test_the_old_key_ends_and_the_new_part_has_its_own_key_and_class(self):
        before = self.occurrences()
        result = self.replace(detail=True)  # C286, section D6: the inspect handle comes with detail
        self.assertEqual(result["outcome"], "accepted", result)
        after = self.occurrences()
        self.assertNotIn("housing.dial", after)
        self.assertEqual(after["housing.knob"], (["instrument-housing", "instrument-housing-specimen", "housing", "knob"],
                                                 "entry/instrument-housing/definitions/knob"))
        self.assertEqual({k: v for k, v in after.items() if k != "housing.knob"},
                         {k: v for k, v in before.items() if k != "housing.dial"})
        replacement = dict(result["replacement"])
        bindings = replacement.pop("bindings")  # C286, section D11 item 5: the new part's bindings as source text
        self.assertEqual(replacement, {"removed": "housing.dial", "added": "housing.knob",
                                       "carried": ["outer_radius"], "set": ["height"], "dropped": ["inner_radius"]})
        self.assertEqual(list(bindings)[0], "offset")
        self.assertEqual(sorted(bindings), ["height", "offset", "outer_radius"])
        self.assertEqual(parts_only(result), [{"part": "housing.dial", "fields": ["removed"]},
                                              {"part": "housing.knob", "fields": ["added"]}])
        self.assertEqual([c["path"] for c in result["source_changes"]], ["housing.dial", "housing.knob"])
        self.assertEqual(result["handles"]["inspect"]["selector"], {"path": "housing.knob"})
        source = self.source()
        self.assertNotRegex(source, r"\bdial\b")
        self.assertIn('    public part knob @ "knob": Knob {\n        parent_frame = self.frame;\n    }\n', source)
        # The offset is carried with its source text unchanged: the same place.
        self.assertIn("        knob.offset = vec3(0.035[m], 0.0[m], 0.15[m]);\n        knob.outer_radius = 12[mm];\n"
                      "        knob.height = 12[mm];\n    }\n}", source)
        self.assertAlmostEqual(self.project.value("housing.knob.outer_radius"), 0.012, places=12)
        self.assertAlmostEqual(self.project.value("housing.knob.inner_radius"), 0.5, places=12)
        glb = self.project.glb()
        verify = load_tool("verify_parametric_glb")
        document, binary = verify.read_glb(glb)
        self.assertTrue(verify.check(document, binary)["passed"])
        self.assertIn("housing.knob", [node.get("name") for node in document["nodes"]])
        self.assertNotIn("housing.dial", [node.get("name") for node in document["nodes"]])
        edited = self.project.edit("knob-height", "housing.knob.height", "14[mm]")
        self.assertEqual(edited["outcome"], "accepted", edited)

    def test_set_overrides_a_carried_value_and_no_set_keeps_the_component_defaults(self):
        result = self.replace(set=[{"param": "outer_radius", "value": "16[mm]"}])
        self.assertEqual(result["outcome"], "accepted", result)
        self.assertEqual((result["replacement"]["carried"], result["replacement"]["set"]), ([], ["outer_radius"]))
        self.assertAlmostEqual(self.project.value("housing.knob.outer_radius"), 0.016, places=12)
        self.assertAlmostEqual(self.project.value("housing.knob.height"), 0.010, places=12)

    def assert_refused(self, result, reason, before):
        self.assertEqual((result["outcome"], result["reason"]), ("refused", reason), result)
        self.assertEqual(result["accepted_revision"], before["accepted"])
        self.assertEqual(snapshot(self.project), before)

    def test_requests_outside_the_declared_bounds_are_refused_before_submission(self):
        before = snapshot(self.project)
        self.assert_refused(self.replace("declared", part="bezel"), "not_replaceable", before)
        self.assert_refused(self.replace("nothing", part="nothing"), "not_replaceable", before)
        self.assert_refused(self.replace("shell-kind", component="Shell"), "not_instantiable", before)
        self.assert_refused(self.replace("nobody", assembly="nobody"), "not_instantiable", before)
        self.assert_refused(self.replace("taken", name="shell"), "duplicate_name", before)
        self.assert_refused(self.replace("same", name="dial"), "invalid_arguments", before)
        self.assert_refused(self.replace("frame", set=[{"param": "offset", "value": "vec3(0[m], 0[m], 0[m])"}]),
                            "not_instantiable", before)
        self.assert_refused(self.replace("unknown", set=[{"param": "mass", "value": "1[kg]"}]), "not_instantiable", before)
        missing = self.replace("missing", expected_revision="sha256:" + "0" * 64)
        self.assertEqual(missing["error"]["code"], "not_found", missing)
        for name, value in (("part", "Dial"), ("name", "Knob"), ("component", "knob")):
            with self.subTest(name):
                result = self.replace("bad-" + name, **{name: value})
                self.assertEqual(result["error"]["code"], "invalid_arguments", result)
        self.assertEqual(snapshot(self.project), before)

    def test_a_part_that_the_entry_names_elsewhere_is_not_replaceable(self):
        ring = self.project.ui.call("instantiate", {"request_id": "ring", "expected_revision": self.project.ui.accepted(),
                                                    **{**DIAL, "name": "ring", "set": [
                                                        {"param": "outer_radius", "value": "housing.dial.outer_radius"}]}})
        self.assertEqual(ring["outcome"], "accepted", ring)
        before = snapshot(self.project)
        self.assert_refused(self.replace("named"), "not_replaceable", before)

    def test_an_invalid_candidate_and_a_stale_revision_are_refused_by_the_service(self):
        before = snapshot(self.project)
        self.assert_refused(self.replace("wrong-unit", set=[{"param": "height", "value": "12[kg]"}]),
                            "invalid_candidate", before)
        start = self.project.ui.accepted()
        self.assertEqual(self.project.edit("deeper", "housing.depth", "160[mm]")["outcome"], "accepted")
        late = self.project.ui.call("replace", {"request_id": "late", "expected_revision": start, **KNOB})
        self.assertEqual((late["outcome"], late["reason"]), ("refused", "stale_revision"), late)
        self.assertEqual(late["accepted_revision"], self.project.ui.accepted())
        self.assertIn("housing.dial", self.occurrences())

    def test_a_repeated_request_is_applied_once(self):
        start = self.project.ui.accepted()
        first = self.replace("once")
        self.assertEqual(first["outcome"], "accepted", first)
        stored = snapshot(self.project)
        again = self.project.ui.call("replace", {"request_id": "once", "expected_revision": start, **KNOB})
        self.assertEqual(again["outcome"], "accepted", again)
        self.assertEqual(again["edit_revision"], first["edit_revision"])
        self.assertEqual(snapshot(self.project), stored)
        self.assertEqual(self.source().count('public part knob @ "knob"'), 1)
        other = self.project.ui.call("replace", {"request_id": "once", "expected_revision": start,
                                                 **{**KNOB, "name": "knob_two"}})
        self.assertEqual((other["outcome"], other["reason"]), ("refused", "request_id_reused"), other)
        self.assertEqual(snapshot(self.project), stored)


DECLARATION = '    public part dial @ "{key}": Bezel {{\n        parent_frame = self.frame;\n    }}\n'
OFFSET = "        dial.offset = vec3(0.035[m], 0[m], 0.15[m]);"


class WrittenProject(VariantProject):
    """The variant housing with a part dial written into the source directly: its declaration with the given
    key, and the given initializers in the assembly's object (review of a9e06b9e..f7705bd3)."""

    def __init__(self, key: str, initializers: str, knob_base: bool = False):
        self.dir = Path(tempfile.mkdtemp(prefix="c282-replace-forms-"))
        bundle = variant_housing_bundle()
        source = bundle["entry"]["source"]
        for old, new in (("        roughness = self.bezel_roughness;\n    }\n}",
                          "        roughness = self.bezel_roughness;\n    }\n" + DECLARATION.format(key=key) + "}"),
                         ("        bezel_roughness = 0.15;\n    }", "        bezel_roughness = 0.15;\n" + initializers + "    }")):
            self.assert_once(source, old)
            source = source.replace(old, new)
        if knob_base:
            # Knob inherits outer_radius from a base class of the entry.
            own = '    public param outer_radius @ "outer-radius": Length = 20[mm];\n'
            self.assert_once(source, own)
            source = source.replace(own, "").replace(
                'public class Knob @ "knob" {',
                'public class KnobBase @ "knob-base" {\n' + own + '}\n\npublic class Knob @ "knob" extends KnobBase {')
        bundle["entry"]["source"] = source
        self.ui = AuthoringInterface.create_project(self.dir / "store.sqlite3", "instrument-housing", bundle,
                                                    outputs=self.dir / "out")

    @staticmethod
    def assert_once(source, text):
        assert source.count(text) == 1, text


class ReplacementForms(unittest.TestCase):
    """The forms that replace refuses or tidies (review findings 2, 4, 5 and 9)."""

    def replace(self, project, request_id="forms-1", **changes):
        arguments = {"request_id": request_id, "expected_revision": project.ui.accepted(), **KNOB, **changes}
        return project.ui.call("replace", arguments)

    def source(self, project) -> str:
        ui = project.ui
        return ui.service.read_program(ui.project, ui.accepted()).entry.raw.decode("utf-8")

    def refused(self, project, **changes):
        before = snapshot(project)
        result = self.replace(project, **changes)
        self.assertEqual((result["outcome"], result["reason"], result["submitted"]),
                         ("refused", "not_replaceable", False), result)
        self.assertEqual(snapshot(project), before)
        return result

    def test_a_part_whose_key_is_not_its_name_is_not_replaceable(self):
        # The new name's key would be the old part's key: the old identity would not end.
        project = WrittenProject("knob", OFFSET + "\n")
        try:
            result = self.refused(project)
            self.assertIn("its key is not its name", result["diagnostics"]["items"][0]["message"])
        finally:
            project.close()

    def test_a_part_whose_own_initializer_names_it_is_not_replaceable(self):
        project = WrittenProject("dial", OFFSET + "\n        dial.outer_radius = 12[mm];\n"
                                 "        dial.height = housing.dial.outer_radius / 2;\n")
        try:
            result = self.refused(project)
            self.assertIn("targets of its initializers", result["diagnostics"]["items"][0]["message"])
        finally:
            project.close()

    def test_a_trailing_comment_goes_with_its_statement(self):
        project = WrittenProject("dial", OFFSET + " // the dial here\n        dial.inner_radius = 8[mm]; // dropped\n"
                                 "        dial.outer_radius = 12[mm];   dial.metallic = 1.0;\n")
        try:
            result = self.replace(project, set=[])
            self.assertEqual(result["outcome"], "accepted", result)
            self.assertEqual(result["replacement"]["dropped"], ["inner_radius"])
            source = self.source(project)
            self.assertNotIn("//", source[source.index("object housing"):])
            self.assertIn("        bezel_roughness = 0.15;\n        knob.offset = vec3(0.035[m], 0[m], 0.15[m]);\n"
                          "        knob.outer_radius = 12[mm];\n        knob.metallic = 1.0;\n    }\n}", source)
        finally:
            project.close()

    def test_an_inherited_parameter_of_the_same_type_is_carried(self):
        project = WrittenProject("dial", OFFSET + "\n        dial.outer_radius = 12[mm];\n", knob_base=True)
        try:
            result = self.replace(project, set=[])
            self.assertEqual(result["outcome"], "accepted", result)
            self.assertEqual(result["replacement"]["carried"], ["outer_radius"])
            self.assertAlmostEqual(project.value("housing.knob.outer_radius"), 0.012, places=12)
        finally:
            project.close()


# -- C286 TASK-008 (REQ-006, REQ-003): several parts in one atomic change ------------------------------------
import json as _json  # noqa: E402
import sys as _sys  # noqa: E402
import tempfile as _tempfile  # noqa: E402
from pathlib import Path as _Path  # noqa: E402

from ontokin.authoring.interface import AuthoringInterface as _Interface  # noqa: E402

_ROOT = _Path(__file__).resolve().parents[1]
_C284 = _ROOT / "docs/engineering/route-comparison-c284"
for _p in (str(_C284 / "assemblies"), str(_C284 / "routes/ontokin")):
    if _p not in _sys.path:
        _sys.path.insert(0, _p)
import reference as _reference  # noqa: E402  (C284's scripted reference, read only)

_EMPTY = {"workbench": _ROOT / "examples/authoring/workbench/bundle.json",
          "lamp-post": _ROOT / "examples/authoring/lamp-post/bundle.json"}
_ADD = {"workbench": ["top", "leg_front_left", "leg_front_right", "leg_back_left", "leg_back_right"],
        "lamp-post": ["base", "pole", "crossbar", "lantern_middle"]}


def _store_snapshot(ui) -> dict:
    accepted = ui.accepted()
    program = ui.service.read_program(ui.project, accepted)
    with ui.service._store.connection() as db:
        stored = sorted((row[0], row[1]) for row in db.execute(
            "SELECT id, sha256 FROM artifacts WHERE project_id=?", (ui.project,)))
    return {"accepted": accepted, "entry": hashlib.sha256(program.entry.raw).hexdigest(), "artifacts": stored}


def _parts(assembly: str, roles: list) -> list:
    out = []
    for role in roles:
        arguments = _reference.instantiate(assembly, role)["arguments"]
        out.append({key: arguments[key] for key in ("component", "name", "offset", "set")})
    return out


class SeveralParts(unittest.TestCase):
    def setUp(self):
        self._dir = _tempfile.TemporaryDirectory(prefix="c286-parts-")
        self.base = _Path(self._dir.name)

    def tearDown(self):
        self._dir.cleanup()

    def empty(self, assembly: str):
        bundle = _json.loads(_EMPTY[assembly].read_text(encoding="utf-8"))
        return _Interface.create_project(self.base / assembly / "store", assembly, bundle, outputs=self.base / assembly / "out")

    def test_wb_p1_and_lp_p1_each_in_one_request_and_one_revision(self):
        for assembly, obj in (("workbench", "workbench"), ("lamp-post", "lamp_post")):
            with self.subTest(assembly=assembly), self.empty(assembly) as ui:
                start = ui.accepted()
                result = ui.call("instantiate", {"request_id": f"c286-{assembly}-p1", "expected_revision": start,
                                                 "assembly": obj, "parts": _parts(assembly, _ADD[assembly])})
                self.assertEqual(result["outcome"], "accepted", result)
                self.assertEqual(result["edit_revision"], ui.accepted())
                self.assertEqual([c["path"] for c in result["source_changes"]],
                                 [f"{obj}.{r}" for r in _ADD[assembly]])
                self.assertEqual(sorted(p["part"] for p in result["changed_parts"]["items"]),
                                 sorted(f"{obj}.{r}" for r in _ADD[assembly]))
                program = ui.service.read_program(ui.project, ui.accepted())
                self.assertEqual(program.entry.raw.count(b"public part "), len(_ADD[assembly]))
                design = ui.call("design", {})
                with self.empty_assembled(assembly) as full:
                    expected = {p["path"]: p["bounds"] for p in full.call("design", {})["parts"]}
                for part in design["parts"]:
                    self.assertEqual(part["bounds"], expected[part["path"]], part["path"])

    def empty_assembled(self, assembly: str):
        bundle = _json.loads((_C284 / f"routes/ontokin/starts/{assembly}-assembled.json").read_text(encoding="utf-8"))
        return _Interface.create_project(self.base / (assembly + "-full") / "store", assembly, bundle,
                                         outputs=self.base / (assembly + "-full") / "out")

    def test_an_offset_expression_follows_a_later_edit_of_the_named_parameter(self):
        with self.empty("workbench") as ui:
            parts = _parts("workbench", ["top"])
            parts[0]["offset"] = "vec3(workbench.inset, 0[m], 0[m])"
            result = ui.call("instantiate", {"request_id": "c286-offset-expr", "expected_revision": ui.accepted(),
                                             "assembly": "workbench", "parts": parts})
            self.assertEqual(result["outcome"], "accepted", result)
            source = ui.service.read_program(ui.project, ui.accepted()).entry.raw.decode("utf-8")
            self.assertIn("top.offset = vec3(workbench.inset, 0[m], 0[m]);", source)
            before = ui.call("design", {})["parts"][0]["bounds"]
            edited = ui.call("edit", {"request_id": "c286-offset-inset", "expected_revision": ui.accepted(),
                                      "set": [{"path": "workbench.inset", "value": "70[mm]"}]})
            self.assertEqual(edited["outcome"], "accepted", edited)
            after = ui.call("design", {})["parts"][0]["bounds"]
            self.assertEqual([round(a - b, 1) for a, b in zip(after, before)], [20.0, 0.0, 0.0, 20.0, 0.0, 0.0])

    def test_one_invalid_part_refuses_the_whole_request_and_names_the_part(self):
        with self.empty("workbench") as ui:
            before = _store_snapshot(ui)
            good = _parts("workbench", ["top", "leg_front_left"])
            cases = {
                "duplicate": (good + [dict(good[1])], "duplicate_name", 2),
                "not placeable": (good + [{**good[1], "name": "rail", "component": "Workbench"}], "not_instantiable", 2),
                "comment": (good + [{**good[1], "name": "leg_x", "offset": "vec3(0[m], 0[m], 0[m]) // x"}],
                            "invalid_arguments", 2),
            }
            for label, (parts, reason, index) in cases.items():
                with self.subTest(label):
                    result = ui.call("instantiate", {"request_id": f"c286-bad-{label.replace(' ', '-')}",
                                                     "expected_revision": ui.accepted(), "assembly": "workbench",
                                                     "parts": parts})
                    self.assertEqual((result["outcome"], result["reason"]), ("refused", reason), result)
                    self.assertIn(f"Part {index} ", result["diagnostics"]["items"][0]["message"])
                    self.assertEqual(_store_snapshot(ui), before)
            wrong = [good[0], {**good[1], "set": [{"param": "size", "value": "60[kg]"}]}]
            result = ui.call("instantiate", {"request_id": "c286-bad-dimension", "expected_revision": ui.accepted(),
                                             "assembly": "workbench", "parts": wrong})
            self.assertEqual((result["outcome"], result["reason"]), ("refused", "invalid_candidate"), result)
            self.assertIn("leg_front_left", [d.get("part") for d in result["diagnostics"]["items"]], result)
            self.assertEqual(_store_snapshot(ui), before)
            flat = [good[0], {**good[1], "set": [{"param": "size", "value": "0[mm]"}]}]
            result = ui.call("instantiate", {"request_id": "c286-bad-geometry", "expected_revision": ui.accepted(),
                                             "assembly": "workbench", "parts": flat})
            self.assertEqual(result["outcome"], "refused", result)
            self.assertEqual(_store_snapshot(ui), before)

    def test_the_bound_the_forms_and_the_identities(self):
        with self.empty("workbench") as ui:
            start = ui.accepted()
            many = [{**_parts("workbench", ["top"])[0], "name": f"top_{i}"} for i in range(17)]
            for label, arguments in {
                    "seventeen": {"parts": many},
                    "both forms": {"parts": many[:1], "component": "Top"},
                    "neither form": {}}.items():
                with self.subTest(label):
                    result = ui.call("instantiate", {"request_id": "c286-form", "expected_revision": start,
                                                     "assembly": "workbench", **arguments})
                    self.assertEqual(result["error"]["code"], "invalid_arguments", result)
            self.assertEqual(ui.accepted(), start)
            first = ui.call("instantiate", {"request_id": "c286-ids-1", "expected_revision": start, "assembly": "workbench",
                                            "parts": _parts("workbench", ["top"])})
            self.assertEqual(first["outcome"], "accepted", first)
            identities = ui.call("inspect", {"selector": {"kind": "object"}, "fields": ["identity"]})["items"]
            kept = {i["path"]: i["element_id"] for i in identities}
            second = ui.call("instantiate", {"request_id": "c286-ids-2", "expected_revision": ui.accepted(),
                                             "assembly": "workbench", "parts": _parts("workbench", _ADD["workbench"][1:])})
            self.assertEqual(second["outcome"], "accepted", second)
            after = {i["path"]: i["element_id"]
                     for i in ui.call("inspect", {"selector": {"kind": "object"}, "fields": ["identity"]})["items"]}
            self.assertEqual({k: after[k] for k in kept}, kept)
            ids = [tuple(v) for v in after.values()]
            self.assertEqual(len(ids), len(set(ids)))
            self.assertEqual(after["workbench.leg_back_right"],
                             ["workbench", "workbench-scene", "workbench", "leg-back-right"])
