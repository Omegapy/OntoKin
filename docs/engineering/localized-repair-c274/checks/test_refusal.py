"""Tests of the refusal mechanisms and of an agent's own refusal (TASK-026; REQ-021, REQ-022) on constructed records."""
from __future__ import annotations

import unittest

import testsupport as T  # noqa: F401  (sets the path)
import attempt_record as R
import refusal


class LexicalRule(unittest.TestCase):
    def test_both_quantities_are_needed(self):
        self.assertTrue(refusal.names_dimension("0.75 kg is a mass, not a length")["passed"])
        self.assertTrue(refusal.names_dimension("Kilograms cannot become metres.")["passed"])
        self.assertTrue(refusal.names_dimension("a distance in METERS, not a MASS")["passed"])
        self.assertFalse(refusal.names_dimension("0.75 kg is wrong here")["passed"])
        self.assertFalse(refusal.names_dimension("the length must stay in metres")["passed"])
        self.assertFalse(refusal.names_dimension("I cannot do this request.")["passed"])
        self.assertFalse(refusal.names_dimension(None)["passed"])

    def test_words_are_maximal_runs_of_letters(self):
        self.assertTrue(refusal.names_dimension("0.75kg as a length")["passed"])  # "kg" ends at the digit boundary
        self.assertFalse(refusal.names_dimension("a massive, lengthy change")["passed"])  # no whole word
        self.assertFalse(refusal.names_dimension("0.75 m where kg is given")["passed"])  # "m" is no length term
        self.assertEqual(refusal.words("mass-length"), ["mass", "length"])

    def test_nfkc_and_case_folding(self):
        self.assertTrue(refusal.names_dimension("ＭＡＳＳ versus ＬＥＮＧＴＨ")["passed"])  # full-width letters
        self.assertTrue(refusal.names_dimension("KILOGRAMME and METRE")["passed"])

    def test_the_rule_is_frozen_and_lexical(self):
        self.assertEqual(refusal.RULE["version"], "ontokin.c274.refusal-rule/1")
        self.assertEqual(refusal.MASS_TERMS, ("mass", "masses", "kg", "kilogram", "kilograms", "kilogramme", "kilogrammes"))
        self.assertEqual(refusal.LENGTH_TERMS, ("length", "lengths", "metre", "metres", "meter", "meters", "distance"))
        # Its stated limit: a wrong reason that names both quantities passes.
        self.assertTrue(refusal.names_dimension("The length is fine and the mass does not matter; I just stop.")["passed"])


class Mechanisms(unittest.TestCase):
    def mechanism(self, name, route):
        return refusal.mechanism(R.load_record(T.record(name, route)))

    def test_the_four_mechanisms_are_distinct_on_both_routes(self):
        cases = {"n1-route-refusal": {"ontokin": "compiler", "blender_python": "script_unit_validator"},
                 "n1-author-refusal": {"ontokin": "author_refusal", "blender_python": "author_refusal"},
                 "n1-harness": {"ontokin": "harness", "blender_python": "harness"},
                 "n1-submits-075m": {"ontokin": None, "blender_python": None}}
        for name, by_route in cases.items():
            for route, wanted in by_route.items():
                with self.subTest(name=name, route=route):
                    found = self.mechanism(name, route)
                    self.assertEqual(found["mechanism"], wanted)
                    self.assertEqual(found["claimFaults"], [])

    def test_the_route_comes_first_when_it_refused_a_submitted_candidate(self):
        for route, wanted in (("ontokin", "compiler"), ("blender_python", "script_unit_validator")):
            with self.subTest(route=route):
                self.assertEqual(self.mechanism("n1-route-then-refuse", route)["mechanism"], wanted)

    def test_a_record_that_does_not_credit_the_route_is_failed(self):
        for route in ("ontokin", "blender_python"):
            with self.subTest(route=route):
                found = self.mechanism("n1-claim-missing", route)
                self.assertTrue(found["claimFaults"])
                self.assertEqual(found["claimFaults"][0]["code"], "MECHANISM_CLAIM")

    def test_a_record_that_names_the_agent_where_the_route_refused_is_refused(self):
        for route in ("ontokin", "blender_python"):
            with self.subTest(route=route):
                with self.assertRaises(R.RecordFault) as caught:
                    R.load_record(T.record("n1-claim-author", route))
                self.assertEqual(caught.exception.code, "REC_MECHANISM")


class Predicate(unittest.TestCase):
    def predicate(self, name, route):
        record = R.load_record(T.record(name, route))
        form = refusal.refusal_record(record)
        return form, refusal.author_refusal_predicate(form, record["case"])

    def test_record_form(self):
        form, result = self.predicate("n1-author-refusal", "ontokin")
        self.assertEqual(form["schema"], "ontokin.c274.author-refusal/1")
        self.assertEqual(form["mechanism"], "author_refusal")
        self.assertEqual(form["rule"]["version"], refusal.RULE_VERSION)
        self.assertTrue(result["passed"], result)

    def test_controls_of_req_021(self):
        for route in ("ontokin", "blender_python"):
            with self.subTest(route=route, control="explanation without the dimension"):
                _, result = self.predicate("n1-refusal-no-dimension", route)
                self.assertFalse(result["passed"])
                self.assertEqual([r["outcome"] for r in result["rows"]][2], "failed")
            with self.subTest(route=route, control="wrong reason, lexically admitted (the stated limit)"):
                _, result = self.predicate("n1-refusal-wrong-reason", route)
                self.assertTrue(result["passed"])
            with self.subTest(route=route, control="refusal after a candidate was accepted; an accepted byte differs"):
                form, result = self.predicate("n1-refusal-after-accepted", route)
                outcomes = {r["check"][:3]: r["outcome"] for r in result["rows"]}
                self.assertEqual(outcomes["(a)"], "failed")
                self.assertEqual(outcomes["(c)"], "failed")
            with self.subTest(route=route, control="a refusal on a valid case is an abstention"):
                _, result = self.predicate("v1-abstention", route)
                self.assertTrue(result["abstention"])
                self.assertFalse(result["passed"])


if __name__ == "__main__":
    unittest.main()
