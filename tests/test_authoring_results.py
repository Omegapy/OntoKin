"""C286 TASK-011: the short change result and the literal form (the specification's sections D6 and D7; REQ-008,
REQ-009).

An accepted change returns its request identity, outcome, the two revisions, the source changes and each changed
part with its bounds, and nothing else: no artifact handle, URI or path, no base revision, validation or reason,
unless the request asks with ``detail: true``. The result of a change of one part is at most 1,000 bytes. When the
revision's GLB is not available within the wait, the changed parts say ``bounds: not_ready``. A refused change keeps
0.2's form. A refused value written as a number, a space and a unit is named first, with its accepted form, by the
interface's diagnostic ``literal_form``; nothing is rewritten and nothing changes.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import sys
import tempfile
import unittest

from ontokin.authoring.interface import AuthoringInterface, LostResponse, compact

ROOT = Path(__file__).resolve().parents[1]
C284 = ROOT / "docs/engineering/route-comparison-c284"
STARTS = C284 / "routes/ontokin/starts"
for path in (str(C284 / "assemblies"), str(C284 / "routes/ontokin")):
    if path not in sys.path:
        sys.path.insert(0, path)
import reference  # noqa: E402  (C284's scripted reference, read only)

ONE_PART_BOUND = 1000  # the specification's section D10
SHORT = {"interface", "operation", "request_id", "outcome", "edit_revision", "accepted_revision", "source_changes",
         "changed_parts"}


def created(base: Path, name: str, bundle_path: Path, **options) -> AuthoringInterface:
    bundle = json.loads(bundle_path.read_text(encoding="utf-8"))
    return AuthoringInterface.create_project(base / "store", name, bundle, outputs=base / "out", **options)


def one_part(assembly: str, role: str) -> dict:
    arguments = reference.instantiate(assembly, role)["arguments"]
    return {key: arguments[key] for key in ("assembly", "component", "name", "offset", "set") if key in arguments}


def snapshot(ui) -> dict:
    accepted = ui.accepted()
    program = ui.service.read_program(ui.project, accepted)
    with ui.service._store.connection() as db:
        stored = sorted((row[0], row[1]) for row in db.execute(
            "SELECT id, sha256 FROM artifacts WHERE project_id=?", (ui.project,)))
    return {"accepted": accepted, "entry": hashlib.sha256(program.entry.raw).hexdigest(), "artifacts": stored}


class ShortResultTests(unittest.TestCase):
    def test_a_one_part_change_is_short_and_gives_the_parts_bounds(self):
        cases = [("workbench", "workbench", "top"), ("lamp-post", "lamp_post", "pole")]
        for name, obj, role in cases:
            with self.subTest(assembly=name), tempfile.TemporaryDirectory() as temporary:
                with created(Path(temporary), name, ROOT / f"examples/authoring/{name}/bundle.json") as ui:
                    result = ui.call("instantiate", {"request_id": f"c286-short-{name}",
                                                     "expected_revision": ui.accepted(), **one_part(name, role)})
                    design = {p["path"]: p["bounds"] for p in ui.call("design", {})["parts"]}
                self.assertEqual(result["outcome"], "accepted", result)
                self.assertEqual(set(result), SHORT)
                self.assertLessEqual(len(compact(result)), ONE_PART_BOUND, compact(result))
                (part,) = result["changed_parts"]["items"]
                self.assertEqual(part["part"], f"{obj}.{role}")
                self.assertEqual(part["bounds"], design[f"{obj}.{role}"])
                text = compact(result).decode("utf-8")
                for absent in ("handles", "uri", "path\":\"/", "base_revision", "validation", "reason"):
                    self.assertNotIn(absent, text)

    def test_every_changed_part_carries_its_bounds_from_the_new_revision(self):
        with tempfile.TemporaryDirectory() as temporary:
            with created(Path(temporary), "workbench", STARTS / "workbench-assembled.json") as ui:
                result = ui.call("edit", {"request_id": "c286-short-thick", "expected_revision": ui.accepted(),
                                          "set": [{"path": "workbench.top_thickness", "value": "45[mm]"}]})
                design = {p["path"]: p["bounds"] for p in ui.call("design", {})["parts"]}
        self.assertEqual(set(result), SHORT)
        self.assertGreater(result["changed_parts"]["total"], 1)
        for item in result["changed_parts"]["items"]:
            self.assertEqual(item["bounds"], design[item["part"]], item["part"])
        top = next(i for i in result["changed_parts"]["items"] if i["part"] == "workbench.top")
        self.assertEqual(round(top["bounds"][4] - top["bounds"][1], 1), 45.0)

    def test_detail_adds_the_base_revision_validation_handles_and_next(self):
        with tempfile.TemporaryDirectory() as temporary:
            with created(Path(temporary), "lamp-post", STARTS / "lamp-post-assembled.json") as ui:
                base = ui.accepted()
                result = ui.call("edit", {"request_id": "c286-short-detail", "expected_revision": base, "detail": True,
                                          "set": [{"path": "lamp_post.pole_height", "value": "2900[mm]"}]})
                self.assertEqual(result["outcome"], "accepted", result)
                self.assertEqual(result["base_revision"], base)
                self.assertEqual(result["validation"]["stages"]["evaluated"], "valid")
                self.assertEqual(sorted(result["handles"]), ["glb", "inspect", "semantic"])
                for kind in ("glb", "semantic"):
                    handle = result["handles"][kind]
                    self.assertEqual((handle["state"], handle["revision"]), ("ready", result["edit_revision"]))
                    raw = Path(handle["path"]).read_bytes()
                    self.assertEqual("sha256:" + hashlib.sha256(raw).hexdigest(), handle["sha256"])
                self.assertIn("next", result)

    def test_without_the_new_revisions_glb_the_parts_bounds_are_not_ready(self):
        with tempfile.TemporaryDirectory() as temporary:
            base = Path(temporary)
            created(base, "workbench", STARTS / "workbench-assembled.json").close()
            ui = AuthoringInterface(base / "store", "workbench", base / "out")
            service = ui.service

            def lossy(request):
                if request["operation"] == "export":
                    raise LostResponse()
                return service.handle(request)
            ui._transport = lossy
            try:
                result = ui.call("edit", {"request_id": "c286-short-lost-glb", "expected_revision": ui.accepted(),
                                          "set": [{"path": "workbench.top_thickness", "value": "45[mm]"}]})
            finally:
                ui.close()
        self.assertEqual(result["outcome"], "accepted", result)
        self.assertEqual(result["changed_parts"]["bounds"], "not_ready")
        self.assertFalse(any("bounds" in item for item in result["changed_parts"]["items"]))

    def test_a_refused_change_keeps_its_reason_revision_and_diagnostics(self):
        with tempfile.TemporaryDirectory() as temporary:
            with created(Path(temporary), "workbench", STARTS / "workbench-assembled.json") as ui:
                accepted = ui.accepted()
                stale = ui.call("edit", {"request_id": "c286-short-stale", "expected_revision": "sha256:" + "0" * 64,
                                         "set": [{"path": "workbench.length", "value": "1500[mm]"}]})
                self.assertEqual(stale["error"]["code"], "not_found")
                ui.call("edit", {"request_id": "c286-short-first", "expected_revision": accepted,
                                 "set": [{"path": "workbench.length", "value": "1500[mm]"}]})
                late = ui.call("edit", {"request_id": "c286-short-late", "expected_revision": accepted,
                                        "set": [{"path": "workbench.depth", "value": "650[mm]"}]})
        self.assertEqual((late["outcome"], late["reason"]), ("refused", "stale_revision"))
        self.assertNotEqual(late["accepted_revision"], accepted)
        self.assertIn("diagnostics", late)
        self.assertIn("next", late)


class LiteralFormTests(unittest.TestCase):
    def test_220_mm_is_refused_named_and_changes_nothing(self):
        with tempfile.TemporaryDirectory() as temporary:
            with created(Path(temporary), "workbench", STARTS / "workbench-assembled.json") as ui:
                before = snapshot(ui)
                result = ui.call("edit", {"request_id": "c286-literal", "expected_revision": ui.accepted(),
                                          "set": [{"path": "workbench.length", "value": "220 mm"}]})
                self.assertEqual(snapshot(ui), before)
        self.assertEqual(result["outcome"], "refused", result)
        first = result["diagnostics"]["items"][0]
        self.assertEqual((first["code"], first["value"], first["accepted_form"], first["path"]),
                         ("literal_form", "220 mm", "220[mm]", "workbench.length"))
        self.assertTrue(result["diagnostics"]["items"][1]["code"].startswith("OKL-"))  # the service's, unchanged
        self.assertEqual(result["source_changes"][0]["to"], "220 mm")  # nothing rewritten

    def test_a_spaced_offset_or_value_of_a_part_is_named_with_its_part(self):
        with tempfile.TemporaryDirectory() as temporary:
            with created(Path(temporary), "workbench", ROOT / "examples/authoring/workbench/bundle.json") as ui:
                before = snapshot(ui)
                top = one_part("workbench", "top")
                spaced = {**top, "offset": "vec3(0 mm, 0[m], 0[m])"}
                result = ui.call("instantiate", {"request_id": "c286-literal-offset", "expected_revision": ui.accepted(),
                                                 **spaced})
                self.assertEqual(result["outcome"], "refused", result)
                first = result["diagnostics"]["items"][0]
                self.assertEqual((first["code"], first["part"], first["accepted_form"]),
                                 ("literal_form", "top", "vec3(0[mm], 0[m], 0[m])"))
                legs = [{key: v for key, v in one_part("workbench", role).items() if key != "assembly"}
                        for role in ("leg_front_left", "leg_front_right")]
                legs[1]["set"] = [{**entry, "value": "40 mm"} if entry["param"] == "size" else entry
                                  for entry in legs[1]["set"]]
                several = ui.call("instantiate", {"request_id": "c286-literal-parts", "expected_revision": ui.accepted(),
                                                  "assembly": "workbench", "parts": legs})
                self.assertEqual(several["outcome"], "refused", several)
                first = several["diagnostics"]["items"][0]
                self.assertEqual((first["code"], first["part"], first["value"]), ("literal_form", "leg_front_right", "40 mm"))
                self.assertEqual(snapshot(ui), before)

    def test_an_accepted_value_is_not_named(self):
        with tempfile.TemporaryDirectory() as temporary:
            with created(Path(temporary), "workbench", STARTS / "workbench-assembled.json") as ui:
                bad_other = ui.call("edit", {"request_id": "c286-literal-none", "expected_revision": ui.accepted(),
                                             "set": [{"path": "workbench.length", "value": "220[kg]"}]})
        self.assertEqual(bad_other["outcome"], "refused", bad_other)
        self.assertNotIn("literal_form", [d["code"] for d in bad_other["diagnostics"]["items"]])


if __name__ == "__main__":
    unittest.main()
