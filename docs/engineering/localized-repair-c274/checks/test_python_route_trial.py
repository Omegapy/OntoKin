"""Tests of the trial extension of the Python route and of the OntoKin authority (REQ-002, REQ-021, REQ-023).

The scripted formats stay readable by C273's and C255's unchanged checks, and the trial's record of
the Python route is not one of C273's. Records are constructed (labelled) or the scripted runs'.
"""
from __future__ import annotations

import copy
import unittest

import testsupport as T  # noqa: F401  (sets the path)
import attempt_record as R
import deliveries
import ontokin_judgment
import python_route_trial as P
import reuse


class TrialRecordOfThePythonRoute(unittest.TestCase):
    def built(self, name="v1-success"):
        record = R.load_record(T.record(name, "blender_python"))
        last = [c for c in record["candidates"] if c["body"]["decision"]["status"] == "accepted"][-1]
        authority, problems = P.build_authority(record, record["case"], record["terminal"]["finalAcceptedRevision"], last)
        self.assertEqual(problems, [])
        return authority

    def test_its_own_schema_and_real_model_fields(self):
        authority = self.built()
        self.assertEqual(authority["schema"], "ontokin.c274.python-route-trial-authority/1")
        self.assertNotIn("notApplicable", authority)
        self.assertEqual(authority["model"]["method"], "fake")
        self.assertEqual(authority["chain"]["standsFor"], P.CHAIN)

    def test_c273s_unchanged_extension_refuses_a_trial_record(self):
        c273 = reuse.c273()
        manifest, raw = P.manifest()
        dependency, _ = c273["c255"].committed_dependency()
        result = c273["route_extension"].check_case(self.built(), manifest, raw, "V1", dependency)
        self.assertFalse(result["pass"])
        self.assertEqual(result["rows"][0]["outcome"], "failed")  # the record's schema and fields

    def test_the_scripted_records_stay_readable_by_c273s_unchanged_checks(self):
        c273 = reuse.c273()
        manifest, raw = P.manifest()
        dependency, _ = c273["c255"].committed_dependency()
        for case, d in deliveries.scripted("blender_python")["cases"].items():
            with self.subTest(case=case):
                self.assertTrue(c273["judge"].judge_case(d["authority"], manifest, raw, case, dependency)["pass"])

    def test_the_trial_extension_keeps_c273s_rows(self):
        judged = P.judge_trial_case(self.built(), "V1")
        self.assertTrue(judged["pass"], judged["faults"][:3])
        checks = [r["check"] for r in judged["rows"]]
        for row in ("source locality by tokens (A.3)", "definitions unchanged", "rebuild under the byte-identity rule (3.6)",
                    "locality gate (contract 4.5)", "tools and the real model fields (trial extension)"):
            self.assertIn(row, checks)

    def test_a_correct_change_in_another_textual_form_is_scored_by_the_frozen_rule(self):
        authority = self.built()
        other = copy.deepcopy(authority)
        for part in ("candidate", "retained", "rebuild"):
            entry = other[part]["sourceFiles"]["assembly.py"]
            other[part]["sourceFiles"]["assembly.py"] = entry.replace(b"(0.75, \"m\")", b"(0.750, \"m\")", 1)
        judged = P.judge_trial_case(other, "V1")
        self.assertFalse(judged["pass"])
        self.assertIn("SOURCE_BYTES", {f["code"] for f in judged["faults"]})

    def test_a_trial_record_with_another_tool_identity(self):
        authority = self.built()
        authority["tools"]["executableSha256"] = "0" * 64
        judged = P.judge_trial_case(authority, "V1")
        self.assertFalse(judged["pass"])
        self.assertTrue(any(r["check"].startswith("tools") and r["outcome"] == "failed" for r in judged["rows"]))

    def test_n1_route_refusal_keeps_c273s_full_predicate(self):
        record = R.load_record(T.record("n1-route-refusal", "blender_python"))
        authority, problems = P.build_authority(record, "N1", record["terminal"]["finalAcceptedRevision"], record["candidates"][0])
        self.assertEqual(problems, [])
        judged = P.judge_trial_case(authority, "N1")
        self.assertTrue(judged["pass"], judged["faults"][:3])
        self.assertTrue(judged["routeRefusal"]["credited"])
        harness = copy.deepcopy(authority)
        harness["decision"]["diagnostic"]["mechanism"] = "harness"
        self.assertIn("N1_ROUTE_REJECTION", {f["code"] for f in P.judge_trial_case(harness, "N1")["faults"]})


class OntoKinAuthority(unittest.TestCase):
    def test_c255s_own_form_built_by_the_checks(self):
        record = R.load_record(T.record("v1-success", "ontokin"))
        last = record["candidates"][-1]
        authority, problems = ontokin_judgment.authority(record, "V1", record["terminal"]["finalAcceptedRevision"], last, None, False)
        self.assertEqual(problems, [])
        self.assertEqual(authority["schema"], "ontokin.c255.inert-authority/0.1")
        self.assertEqual(authority["attemptId"], record["opaqueId"])
        self.assertEqual(authority["decision"]["boundary"], "staged-before-accepted-replacement")

    def test_c272s_scripted_records_stay_readable_by_c255(self):
        oracle = reuse.oracle_c272()
        corpus = oracle.load_corpus(reuse.REPO)
        score = reuse.c272()["score"]
        cases = deliveries.scripted("ontokin")["cases"]
        for case, d in ((c, cases[c]) for c in ("V1", "V2", "N1")):
            with self.subTest(case=case):
                authority = {"schema": "ontokin.c255.inert-authority/0.1", "attemptId": f"c272-{case}", "caseId": case,
                             "start": d["start"], "candidate": d["candidate"], "retained": d["retained"], "decision": d["decision"]}
                authority = copy.deepcopy(authority)
                authority["rebuild"] = {"sourceFiles": dict(d["retained"]["sourceFiles"]), "artifacts": dict(d["retained"]["artifacts"]),
                                        "cleanWorkspace": True, "declaredInputs": ["hinges.ok", "main.ok"], "determinism": "byte-exact"}
                self.assertIs(oracle.authority_check(corpus, case, authority), authority["retained"])
                self.assertTrue(score)


if __name__ == "__main__":
    unittest.main()
