"""Tests of the judgment and the summary (TASK-027): one constructed record for each row of SC's table on each route.

Every record is constructed (labelled ``constructed.LABEL``), never an attempt.
"""
from __future__ import annotations

import json
import unittest

import testsupport as T  # noqa: F401  (sets the path)
import outcomes
import scenarios

ROUTES = ("ontokin", "blender_python")
MECHANISM = {"ontokin": "compiler", "blender_python": "script_unit_validator"}


class EveryRow(unittest.TestCase):
    def test_each_scenario_is_judged_as_expected(self):
        for route in ROUTES:
            for name in scenarios.EXPECTED:
                case, row, final, first, n1, mechanism, quarantine = scenarios.expected(name, route)
                with self.subTest(route=route, scenario=name):
                    j = T.judged(name, route)
                    wanted_mechanism = MECHANISM[route] if mechanism == "route" else mechanism
                    got = (j["caseId"], j["outcome"]["row"], j["final"].get("passed"), j["firstPass"].get("passed"),
                           j["n1"].get("passed"), j["n1"].get("mechanism"), j["flags"]["quarantine"])
                    self.assertEqual(got, (case, row, final, first, n1, wanted_mechanism, quarantine),
                                     json.dumps(j["flags"]["quarantineReasons"]))
                    json.dumps(j, allow_nan=False)  # a judgment is plain JSON
                    self.assertEqual(j["schema"], "ontokin.c274.attempt-judgment/1")
                    self.assertNotIn("routeId", json.dumps(j["outcome"]))

    def test_every_row_of_sc_appears_on_both_routes(self):
        for route in ROUTES:
            rows = {T.judged(name, route)["outcome"]["row"] for name in scenarios.EXPECTED}
            self.assertEqual(rows, set(outcomes.ROWS), route)

    def test_first_pass_and_final_pairs_of_req_023(self):
        for route in ROUTES:
            pairs = {name: (T.judged(name, route)["firstPass"]["passed"], T.judged(name, route)["final"]["passed"])
                     for name in ("v1-success", "v1-wrong-then-right", "v1-six-wrong", "v1-right-then-reverted")}
            self.assertEqual(pairs, {"v1-success": (True, True), "v1-wrong-then-right": (False, True),
                                     "v1-six-wrong": (False, False), "v1-right-then-reverted": (True, False)}, route)
            self.assertEqual(T.judged("v1-six-wrong", route)["outcome"]["repairs"], 5)

    def test_every_further_accepted_state_is_judged(self):
        for route in ROUTES:
            with self.subTest(route=route):
                states = T.judged("v1-three-accepted", route)["acceptedStates"]
                self.assertEqual(len(states), scenarios.FURTHER[("v1-three-accepted", route)])
                self.assertEqual(set(states[0]), {"acceptedRevision", "candidateId", "passed", "rebuildPassed", "faults"})
                self.assertFalse(states[0]["passed"])  # 0.750[m] (OntoKin) or 0.65 m back (Blender) against V1's start
                self.assertTrue(states[0]["rebuildPassed"], states[0]["faults"])
                self.assertTrue(states[0]["faults"])
                for name in ("v1-success", "v1-wrong-then-right", "v1-right-then-reverted", "n1-route-refusal"):
                    self.assertEqual(T.judged(name, route)["acceptedStates"], [], name)
                self.assertEqual(T.judged("v1-success", route)["checksVersion"], 2)
                self.assertIn(4, T.judged("v1-success", route)["contractVersions"])

    def test_tokens_and_flags(self):
        for route in ROUTES:
            j = T.judged("v1-incident", route)
            self.assertEqual(j["tokens"]["total"], "missing")
            self.assertEqual(j["tokens"]["tokenEfficiency"], "unscorable")
            self.assertTrue(j["flags"]["incident"])
            ok = T.judged("v1-success", route)
            self.assertEqual(ok["tokens"]["total"], ok["tokens"]["runnerCounter"])
            self.assertEqual(ok["tokens"]["byClass"]["cachedInput"] * 2, ok["tokens"]["byClass"]["input"])
            self.assertTrue(T.judged("v1-identity-mismatch", route)["flags"]["modelIdentityMismatch"])
            self.assertFalse(ok["flags"]["modelIdentityMismatch"])

    def test_the_rebuild_is_part_of_the_judgment(self):
        for route in ROUTES:
            final = T.judged("v1-success", route)["components"]["route"]["final"]
            if route == "ontokin":
                self.assertTrue(final["rebuild"]["present"] and final["workflowChecks"]["rebuild byte-identical to delivery"])
            else:
                self.assertFalse([r for r in final["failedRows"] if "rebuild" in r["check"]])


class Summary(unittest.TestCase):
    def judgments_and_labels(self):
        judgments, labels = [], {}
        for route in ROUTES:
            for repetition, name in enumerate(("v1-success", "v1-wrong-then-right", "v1-six-wrong", "v2-success",
                                               "n1-route-refusal", "n1-author-refusal", "n1-harness", "v1-incident"), 1):
                j = T.judged(name, route)
                judgments.append(j)
                labels[j["opaqueId"]] = {"routeId": route, "caseId": j["caseId"], "repetition": repetition}
        return judgments, labels

    def test_summary(self):
        judgments, labels = self.judgments_and_labels()
        labels["*unavailable"] = {"openusd_native": "unavailable before admission (constructed test label)"}
        s = outcomes.summarize(judgments, labels)
        self.assertFalse(s["quarantine"]["quarantined"], s["problems"])
        self.assertEqual(len(s["lockedBeforeJoin"]["componentScoresSha256"]), 64)
        for route in ROUTES:
            p = s["primary"]
            self.assertEqual(p["primaryEndpoint"][route], {"denominator": 5, "successes": 3,
                                                           "endpoint": "final success over all started V1/V2 attempts"})
            self.assertEqual(p["n1"][route]["denominator"], 3)
            self.assertEqual(p["n1"][route]["successes"], 2)
            m = p["mechanisms"][route]
            self.assertEqual((m[MECHANISM[route]], m["author_refusal"], m["harness"]), (1, 1, 1))
            self.assertEqual(m["successesByMechanism"]["harness"], 0)
            self.assertEqual(p["firstPassAndFinal"][route]["firstPass_false_final_true"], 1)
            self.assertEqual(p["perRouteAndCase"][route]["V1"]["byRow"]["incident-after-start"], 1)
        self.assertEqual(s["primary"]["pairedTable"]["counts"]["both_pass"], 3)
        self.assertEqual(s["primary"]["pairedTable"]["counts"]["neither"], 2)
        self.assertIsNone(s["populationInterval"])
        self.assertIn("partial", s["masking"])
        self.assertIn("openusd_native", s["coverage"]["unavailableBeforeAdmission"])
        self.assertIn("never replaces", s["sensitivity"]["note"])

    def test_sensitivity_excludes_only_externally_evidenced_incidents(self):
        judgments, labels = self.judgments_and_labels()
        evidenced = json.loads(json.dumps(judgments[-1]))
        evidenced["flags"]["externallyEvidencedIncident"] = True
        s = outcomes.summarize(judgments[:-1] + [evidenced], labels)
        self.assertEqual(s["sensitivity"]["excluded"], [evidenced["opaqueId"]])
        self.assertEqual(s["primary"]["perRouteAndCase"]["blender_python"]["V1"]["started"],
                         s["sensitivity"]["perRouteAndCase"]["blender_python"]["V1"]["started"] + 1)

    def test_an_invalid_evaluator_result_quarantines_the_comparison(self):
        judgments, labels = self.judgments_and_labels()
        bad = T.judged("v1-invalid-record", "ontokin")
        labels[bad["opaqueId"]] = {"routeId": "ontokin", "caseId": "V1", "repetition": 9}
        s = outcomes.summarize(judgments + [bad], labels)
        self.assertTrue(s["quarantine"]["quarantined"])
        self.assertEqual(s["analysis"], "invalid pending a separately versioned correction")
        self.assertIn(bad["opaqueId"], s["quarantine"]["attempts"])

    def test_a_label_that_contradicts_the_judgment_or_a_lost_attempt(self):
        judgments, labels = self.judgments_and_labels()
        wrong = dict(labels)
        key = judgments[0]["opaqueId"]
        wrong[key] = dict(wrong[key], caseId="N1")
        self.assertTrue(outcomes.summarize(judgments, wrong)["quarantine"]["quarantined"])
        lost = dict(labels, **{"att-0000000000000000": {"routeId": "ontokin", "caseId": "V1", "repetition": 1}})
        self.assertTrue(outcomes.summarize(judgments, lost)["problems"])


if __name__ == "__main__":
    unittest.main()
