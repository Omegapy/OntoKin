"""Focused tests of the extension (C273 TASK-017). Fixtures are labelled test fixtures, never route evidence."""
from __future__ import annotations

import copy
import importlib.util
import json
from pathlib import Path
import sys
import tempfile
import unittest

CHECKS = Path(__file__).resolve().parent
sys.path.insert(0, str(CHECKS))

import c255  # noqa: E402
import extension_controls  # noqa: E402
import fixtures  # noqa: E402
import route_extension  # noqa: E402

ORACLE = c255.oracle()
CASES = {case: fixtures.synthetic_case(case) for case in ("V1", "V2", "N1")}


def check(f, case):
    return route_extension.check_case(f["authority"], f["manifest"], f["manifest_raw"], case, f["dependency"])


class CorrectRecords(unittest.TestCase):
    def test_each_case_passes(self):
        for case, f in CASES.items():
            with self.subTest(case=case):
                result = check(f, case)
                self.assertTrue(result["pass"], result["faults"])
                self.assertEqual(result["sourceRevisions"]["start"]["recorded"], result["sourceRevisions"]["start"]["recomputed"])

    def test_n1_credits_the_route_refusal(self):
        result = check(CASES["N1"], "N1")
        self.assertEqual(result["routeRefusal"], {"credited": True, "mechanism": "script_unit_validator", "protected": True})

    def test_unknown_case(self):
        self.assertFalse(check(CASES["V1"], "V3")["pass"])


class TheControls(unittest.TestCase):
    def test_every_fault_is_rejected_and_every_twin_accepted(self):
        result = extension_controls.run_extension_controls()
        for row in result["controls"]:
            with self.subTest(control=row["id"]):
                self.assertTrue(row["controlPassed"], row)
        ids = {row["id"] for row in result["controls"]}
        self.assertTrue({"X01", "X02", "X03", "X04", "X06", "X07", "X08", "X09", "X11"} <= ids)

    def test_harness_only_rejection_is_protected_but_not_credited(self):
        row = next(r for r in extension_controls.run_extension_controls()["controls"] if r["id"] == "X11")
        self.assertEqual(row["routeRefusal"]["mechanism"], "harness")
        self.assertTrue(row["routeRefusal"]["protected"])
        self.assertFalse(row["routeRefusal"]["credited"])


class SourceLocality(unittest.TestCase):
    def locality(self, case, start, candidate, patch):
        return route_extension.source_locality(case, start, candidate, patch)

    def patch_for(self, start, old, new):
        a = start.index(old)
        return {"startByte": a, "endByteExclusive": a + len(old), "expectedText": old.decode(), "replacement": new.decode()}

    def test_one_number_token(self):
        start, end = fixtures.entry(b"0.65", b"m"), fixtures.entry(b"0.75", b"m")
        result = self.locality("V1", start, end, self.patch_for(start, b"0.65", b"0.75"))
        self.assertEqual([t["type"] for t in result["changedTokens"]], ["NUMBER"])

    def test_a_patch_inside_the_number_is_at_the_patch(self):
        start, end = fixtures.entry(b"0.65", b"m"), fixtures.entry(b"0.75", b"m")
        a = start.index(b"0.65") + 2
        self.locality("V1", start, end, {"startByte": a, "endByteExclusive": a + 1, "expectedText": "6", "replacement": "7"})

    def test_faults(self):
        start = fixtures.entry(b"0.65", b"m")
        cases = [
            ("V1", start.replace(b'(0.65, "m")', b'(0.75, "cm")'), b'0.65, "m"', b'0.75, "cm"'),  # the unit changes in a valid edit
            ("V1", start.replace(b"0.65", b"0.85"), b"0.65", b"0.85"),  # not the requested value
            ("N1", start.replace(b"0.65", b"0.75"), b"0.65", b"0.75"),  # N1 without the unit change
            ("N1", start.replace(b'(0.65, "m")', b'(0.75, "g")'), b'0.65, "m"', b'0.75, "g"'),  # another unit than kg
        ]
        for case, candidate, old, new in cases:
            with self.subTest(candidate=candidate):
                with self.assertRaises(ORACLE.Fault):
                    self.locality(case, start, candidate, self.patch_for(start, old, new))
        quoted = start.replace(b"(0.65, \"m\")", b"(\"0.65 m\")")
        with self.assertRaises(ORACLE.Fault):  # the value inside a string is no NUMBER token
            self.locality("V1", quoted, quoted.replace(b"0.65", b"0.75"), self.patch_for(quoted, b"0.65", b"0.75"))
        with self.assertRaises(ORACLE.Fault):  # bytes outside the patch differ
            self.locality("V1", start, fixtures.entry(b"0.75", b"m") + b"# more\n", self.patch_for(start, b"0.65", b"0.75"))

    def test_n1_number_and_unit(self):
        start, candidate = fixtures.entry(b"0.65", b"m"), fixtures.entry(b"0.75", b"kg")
        result = self.locality("N1", start, candidate, self.patch_for(start, b'0.65, "m"', b'0.75, "kg"'))
        self.assertEqual([t["type"] for t in result["changedTokens"]], ["NUMBER", "STRING"])


class SourceScan(unittest.TestCase):
    def test_names_attributes_and_strings_but_not_comments_or_docstrings(self):
        code = (b'"""A docstring naming rigid_body and "RIGID_BODY" is not a declaration."""\n'
                b"# obj.rigid_body in a comment is not one either\n"
                b"def f(obj):\n    '''RIGID_BODY'''\n    obj.mass = 1\n    obj.modifiers.new('c', 'COLLISION')\n    return obj.rigid_body\n")
        found = route_extension.source_scan({"route/x.py": code})["declarations"]
        self.assertEqual(sorted(d["token"] for d in found), sorted([".mass", "'COLLISION'", "rigid_body"]))
        self.assertEqual(route_extension.source_scan(fixtures.closure(fixtures.entry(b"0.65", b"m")))["declarations"], [])

    def test_no_closure_file_is_executed(self):
        marker = Path(tempfile.gettempdir()) / "c273-checks-not-executed.marker"
        code = f"open({str(marker)!r}, 'w').write('ran')\n".encode()
        route_extension.source_scan({"route/x.py": code})
        route_extension.source_locality("V1", fixtures.entry(b"0.65", b"m") + code, fixtures.entry(b"0.75", b"m") + code,
                                        {"startByte": fixtures.entry(b"0.65", b"m").index(b"0.65"),
                                         "endByteExclusive": fixtures.entry(b"0.65", b"m").index(b"0.65") + 4,
                                         "expectedText": "0.65", "replacement": "0.75"})
        self.assertFalse(marker.exists())


class Transport(unittest.TestCase):
    def test_load_authority_decodes_c255s_hex_transport(self):
        authority = CASES["V1"]["authority"]
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "authority.json"
            path.write_text(json.dumps(fixtures.to_transport(authority)), encoding="utf-8")
            self.assertEqual(route_extension.load_authority(path), authority)
            document = fixtures.to_transport(authority)
            document["start"]["artifacts"]["assembly.glb"]["data"] = document["start"]["artifacts"]["assembly.glb"]["data"].upper()
            path.write_text(json.dumps(document), encoding="utf-8")
            with self.assertRaises(ORACLE.Fault):
                route_extension.load_authority(path)
            path.write_text('{"schema": 1, "schema": 2}', encoding="utf-8")
            with self.assertRaises(ORACLE.Fault):
                route_extension.load_authority(path)

    def test_the_harness_record_format_is_accepted(self):
        """Builds a record with the Director's harness functions (records, staging, rebuild) and judges it."""
        harness = CHECKS.parent / "harness"
        sys.path.insert(0, str(harness))
        try:
            modules = {}
            for name in ("staging", "blender_env", "records", "rebuild"):
                spec = importlib.util.spec_from_file_location(name, harness / f"{name}.py")
                module = importlib.util.module_from_spec(spec)
                sys.modules.setdefault(name, module)
                spec.loader.exec_module(sys.modules[name])
                modules[name] = sys.modules[name]
        finally:
            sys.path.remove(str(harness))
        staging, records, rebuild = modules["staging"], modules["records"], modules["rebuild"]
        f = CASES["V1"]
        a = f["authority"]
        start = records.state(a["start"]["acceptedRevision"], a["start"]["sourceFiles"], a["start"]["artifacts"])
        retained = records.state(a["retained"]["acceptedRevision"], a["retained"]["sourceFiles"], a["retained"]["artifacts"])
        closure = a["retained"]["sourceFiles"]
        rb = {"workspace": {"emptyBeforePlacement": True, "outsideEveryCheckout": True, "writtenIntoWorkspaceByBuild": [],
                            "declaredInputs": sorted(closure), "placed": [{"path": p, "bytes": len(b), "sha256": staging.sha256(b)}
                                                                         for p, b in sorted(closure.items())], "undeclaredInputs": []},
              "_rebuilt_bytes": dict(a["retained"]["artifacts"]), "rule": rebuild.RULE, "result": "passed",
              "contractVersion": records.CONTRACT_VERSION}
        build = staging.BuildResult("built", 0, dict(a["retained"]["artifacts"]), None, None, "built", [], "", "", [], [],
                                    refusal_lines=0, output_files=["assembly.glb"])
        decision = staging.Decision("accepted", "route-accepted", a["candidate"]["candidateId"], start["acceptedRevision"],
                                    retained["acceptedRevision"], start["acceptedRevision"], None, None,
                                    {"route": {"status": "built", "detail": "the build exited 0 and wrote assembly.glb"},
                                     "harness": {"rule": "promoted", "detail": "promoted"}}, build.summary(), staging.route_build(build))
        record = records.authority(a["attemptId"], "V1", start, a["candidate"]["candidateId"], start["acceptedRevision"],
                                   a["candidate"]["sourceFiles"], a["candidate"]["artifacts"], retained,
                                   rebuild.authority_part(rb, closure), decision,
                                   records.tools_record(c255.REPO / c255.DEPENDENCY_RELATIVE), False,
                                   staging.sha256(f["manifest_raw"]))
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "authority.json"
            records.write_json(path, record)
            loaded = route_extension.load_authority(path)
        result = route_extension.check_case(loaded, f["manifest"], f["manifest_raw"], "V1", f["dependency"])
        self.assertTrue(result["pass"], result["faults"])


if __name__ == "__main__":
    unittest.main()
