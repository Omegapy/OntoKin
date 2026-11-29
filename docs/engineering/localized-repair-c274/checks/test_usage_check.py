"""Tests of the usage recomputation, the limits in force and the model identity (TASK-027) on constructed records."""
from __future__ import annotations

import unittest

import testsupport as T  # noqa: F401  (sets the path)
import attempt_record as R
import reuse
import scenarios
import usage_check as U


class Usage(unittest.TestCase):
    def test_the_sum_is_input_plus_output_over_the_calls(self):
        record = R.load_record(T.record("v1-wrong-then-right", "ontokin"))
        used = U.usage(record)
        calls = record["responses"]
        self.assertEqual(used["tokens"], sum(c["body"]["usage"]["input"] + c["body"]["usage"]["output"] for c in calls))
        self.assertEqual(used["byClass"]["reasoning"], sum(c["body"]["usage"]["reasoning"] for c in calls))
        self.assertTrue(used["agreesWithRunner"])
        self.assertEqual(used["tokenEfficiency"], "scorable")

    def test_missing_usage_is_missing_never_zero(self):
        used = U.usage(R.load_record(T.record("v1-incident", "blender_python")))
        self.assertEqual(used["tokens"], "missing")
        self.assertEqual(used["tokenEfficiency"], "unscorable")
        self.assertEqual(used["missingFromCall"], 1)
        self.assertTrue(used["agreesWithRunner"])

    def test_a_counter_that_disagrees_is_refused(self):
        path = T.copy_record("v1-success", "blender_python", "usage-counter")

        def change(objs):
            response = next(o for o in objs if o["kind"] == "model-response")
            response["body"]["usage"]["output"] += 10
        scenarios.rewrite(path, change)
        with self.assertRaises(R.RecordFault) as caught:
            R.load_record(path)
        self.assertEqual(caught.exception.code, "REC_COUNTERS")

    def test_missing_usage_must_end_the_attempt_as_an_incident(self):
        path = T.copy_record("v1-incident", "ontokin", "usage-ended")

        def change(objs):
            terminal = next(o for o in objs if o["kind"] == "terminal")
            terminal["body"].update(cause="crash", incidentKind=None)
        scenarios.rewrite(path, change)
        R.load_record(path)  # a crash may follow missing usage
        def change2(objs):
            terminal = next(o for o in objs if o["kind"] == "terminal")
            terminal["body"].update(cause="model_ended", incidentKind=None)
        scenarios.rewrite(path, change2)
        with self.assertRaises(R.RecordFault):
            R.load_record(path)


class WallLimitWithoutUsage(unittest.TestCase):
    """A model call ended at the wall limit has no usage: cause limit, the total missing (reading 12)."""

    def test_a_provider_timeout_at_the_wall_limit(self):
        for route in ("ontokin", "blender_python"):
            with self.subTest(route=route):
                record = R.load_record(T.record("v1-wall-provider-timeout", route))
                self.assertEqual((record["terminal"]["cause"], record["terminal"]["limit"]), ("limit", "wallSecondsPerAttempt"))
                used = U.usage(record)
                self.assertEqual(used["tokens"], "missing")
                self.assertEqual(used["tokenEfficiency"], "unscorable")
                j = T.judged("v1-wall-provider-timeout", route)
                self.assertEqual(j["outcome"]["row"], "timeout")
                self.assertFalse(j["final"]["passed"])
                self.assertFalse(j["flags"]["quarantine"], j["flags"]["quarantineReasons"])

    def fault(self, change, label):
        path = T.copy_record("v1-wall-provider-timeout", "ontokin", label)
        scenarios.rewrite(path, change)
        with self.assertRaises(R.RecordFault) as caught:
            R.load_record(path)
        return caught.exception.code

    def test_only_that_case_is_allowed(self):
        def before(objs):
            response = [o for o in objs if o["kind"] == "model-response"][-1]
            response["body"]["counters"]["elapsedS"] = 599.5
        self.assertIn(self.fault(before, "wall-before"), ("REC_TERMINAL", "REC_COUNTERS"))

        def kind(objs):
            [o for o in objs if o["kind"] == "model-response"][-1]["body"]["incident"]["kind"] = "provider_error"
        self.assertEqual(self.fault(kind, "wall-kind"), "REC_TERMINAL")

        def other_limit(objs):
            next(o for o in objs if o["kind"] == "limit")["body"].update(limit="toolCallsPerAttempt", value=24)
            next(o for o in objs if o["kind"] == "terminal")["body"]["limit"] = "toolCallsPerAttempt"
        self.assertEqual(self.fault(other_limit, "wall-other-limit"), "REC_TERMINAL")


class Limits(unittest.TestCase):
    def test_limits_in_force_are_rps(self):
        result = U.limits(R.load_record(T.record("v1-success", "ontokin")), reuse.REPO)
        self.assertEqual(result["faults"], [])
        self.assertTrue(result["allHeld"])
        self.assertEqual(result["inForce"]["toolCallsPerAttempt"], 24)

    def test_another_plan_digest_or_other_limits(self):
        path = T.copy_record("v1-success", "ontokin", "limits-plan")
        scenarios.rewrite(path, lambda objs: objs[0]["body"]["plan"].__setitem__("sha256", "0" * 64))
        result = U.limits(R.load_record(path), reuse.REPO)
        self.assertTrue(result["faults"])
        self.assertFalse(result["allHeld"])
        path = T.copy_record("v1-success", "ontokin", "limits-values")
        scenarios.rewrite(path, lambda objs: objs[0]["body"]["limits"].__setitem__("toolCallsPerAttempt", 99))
        self.assertTrue(U.limits(R.load_record(path), reuse.REPO)["faults"])

    def test_an_exhausted_limit(self):
        result = U.limits(R.load_record(T.record("v1-exhausted-budget", "blender_python")), reuse.REPO)
        self.assertEqual(result["exhausted"], "inputPlusOutputTokensPerAttempt")
        self.assertFalse(result["held"]["inputPlusOutputTokensPerAttempt"])
        result = U.limits(R.load_record(T.record("v1-timeout", "ontokin")), reuse.REPO)
        self.assertEqual(result["exhausted"], "wallSecondsPerAttempt")


class ModelIdentity(unittest.TestCase):
    def test_mismatch_flag(self):
        self.assertTrue(U.model_identity(R.load_record(T.record("v1-identity-mismatch", "ontokin")))["mismatch"])
        self.assertFalse(U.model_identity(R.load_record(T.record("v1-success", "ontokin")))["mismatch"])


if __name__ == "__main__":
    unittest.main()
