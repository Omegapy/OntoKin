"""Tests of the attempt record's checker (TASK-026) on constructed records (labelled; never attempts)."""
from __future__ import annotations

import json
from pathlib import Path
import shutil
import unittest

import testsupport as T  # noqa: F401  (sets the path)
import attempt_record as R
import constructed as C
import deliveries
import scenarios


def lines(path: Path) -> list[dict]:
    return [json.loads(x) for x in (path / "attempt.jsonl").read_text().splitlines()]


class Loading(unittest.TestCase):
    def test_constructed_records_of_both_routes_load(self):
        for route in ("ontokin", "blender_python"):
            with self.subTest(route=route):
                record = R.load_record(T.record("v1-success", route))
                self.assertEqual(record["route"], route)
                self.assertEqual(record["terminal"]["cause"], "model_ended")
                self.assertEqual(record["recomputed"]["tokens"], record["terminal"]["counters"]["tokens"])
                self.assertIn("constructed", record["start"]["model"]["configuration"]["label"])
                self.assertEqual(record["start"]["model"]["provider"], C.PROVIDER)

    def test_contract_version_two_or_later(self):
        path = T.copy_record("v1-success", "ontokin", "version-2")
        scenarios.rewrite(path, lambda objs: objs[0]["body"].__setitem__("contractVersion", 2))
        R.load_record(path)
        scenarios.rewrite(path, lambda objs: objs[0]["body"].__setitem__("contractVersion", 1))
        with self.assertRaises(R.RecordFault) as caught:
            R.load_record(path)
        self.assertEqual(caught.exception.code, "REC_VERSION")


class Chain(unittest.TestCase):
    def fault(self, path) -> str:
        with self.assertRaises(R.RecordFault) as caught:
            R.load_record(path)
        return caught.exception.code

    def test_changed_earlier_entry_is_detected(self):
        self.assertEqual(self.fault(T.record("v1-invalid-record", "ontokin")), "REC_CHAIN")

    def test_removed_earlier_entry_is_detected(self):
        path = T.copy_record("v1-success", "ontokin", "removed")
        raw = (path / "attempt.jsonl").read_bytes().split(b"\n")
        del raw[2]
        (path / "attempt.jsonl").write_bytes(b"\n".join(raw))
        self.assertIn(self.fault(path), ("REC_SEQ", "REC_CHAIN"))

    def test_line_not_canonical(self):
        path = T.copy_record("v1-success", "ontokin", "noncanonical")
        raw = (path / "attempt.jsonl").read_text().splitlines()
        raw[1] = json.dumps(json.loads(raw[1]), indent=1).replace("\n", "")
        (path / "attempt.jsonl").write_text("\n".join(raw) + "\n")
        self.assertEqual(self.fault(path), "REC_CANONICAL")

    def test_duplicate_key_and_nonfinite_number(self):
        path = T.copy_record("v1-success", "ontokin", "duplicate")
        raw = (path / "attempt.jsonl").read_text().splitlines()
        original = raw[1]
        raw[1] = original[:-1] + ',"seq":2}'
        (path / "attempt.jsonl").write_text("\n".join(raw) + "\n")
        self.assertEqual(self.fault(path), "REC_JSON")
        self.assertIn('"timeoutS":60.0', original)
        raw[1] = original.replace('"timeoutS":60.0', '"timeoutS":NaN')
        (path / "attempt.jsonl").write_text("\n".join(raw) + "\n")
        self.assertEqual(self.fault(path), "REC_JSON")

    def test_incomplete_last_line(self):
        path = T.copy_record("v1-success", "ontokin", "incomplete")
        raw = (path / "attempt.jsonl").read_bytes()
        (path / "attempt.jsonl").write_bytes(raw[:-1])
        self.assertEqual(self.fault(path), "REC_LINE")


class Bodies(unittest.TestCase):
    def fault(self, name, route, change) -> R.RecordFault:
        path = T.copy_record(name, route, f"body-{route}-{change.__name__}")
        scenarios.rewrite(path, change)
        with self.assertRaises(R.RecordFault) as caught:
            R.load_record(path)
        return caught.exception

    def test_counters_are_recomputed(self):
        def tokens(objs):
            next(o for o in objs if o["kind"] == "terminal")["body"]["counters"]["tokens"] += 1
        self.assertEqual(self.fault("v1-success", "ontokin", tokens).code, "REC_COUNTERS")

        def repairs(objs):
            next(o for o in objs if o["kind"] == "terminal")["body"]["repairs"] = 0
        self.assertEqual(self.fault("v1-wrong-then-right", "blender_python", repairs).code, "REC_COUNTERS")

        def first(objs):
            next(o for o in objs if o["kind"] == "terminal")["body"]["firstSubmission"]["status"] = "accepted"
        self.assertEqual(self.fault("v1-wrong-then-right", "ontokin", first).code, "REC_COUNTERS")

    def test_exactly_one_terminal(self):
        def second(objs):
            terminal = next(o for o in objs if o["kind"] == "terminal")
            objs.insert(objs.index(terminal) + 1, json.loads(json.dumps(terminal)))
            for i, o in enumerate(objs, 1):
                o["seq"] = i
        self.assertEqual(self.fault("v1-success", "ontokin", second).code, "REC_ORDER")

        def none(objs):
            objs[:] = [o for o in objs if o["kind"] not in ("terminal", "finalization")]
            for i, o in enumerate(objs, 1):
                o["seq"] = i
        self.assertEqual(self.fault("v1-success", "blender_python", none).code, "REC_TERMINAL")

    def test_missing_and_wrong_bytes(self):
        path = T.copy_record("v1-success", "ontokin", "bytes-missing")
        digest = R.load_record(path)["start"]["start"]["files"]["main.ok"]
        (path / "bytes" / digest).unlink()
        with self.assertRaises(R.RecordFault) as caught:
            R.load_record(path)
        self.assertEqual(caught.exception.code, "REC_BYTES")
        path = T.copy_record("v1-success", "ontokin", "bytes-wrong")
        (path / "bytes" / digest).write_bytes(b"other bytes")
        with self.assertRaises(R.RecordFault) as caught:
            R.load_record(path)
        self.assertEqual(caught.exception.code, "REC_BYTES")

    def test_fields_and_values(self):
        def extra(objs):
            objs[0]["body"]["extra"] = 1
        self.assertEqual(self.fault("v1-success", "ontokin", extra).code, "REC_BODY")

        def opaque(objs):
            objs[0]["body"]["opaqueId"] = "attempt-1"
        self.assertEqual(self.fault("v1-success", "ontokin", opaque).code, "REC_BODY")

        def kind(objs):
            next(o for o in objs if o["kind"] == "tool-call")["body"]["kind"] = "inspection"
        self.assertEqual(self.fault("v1-success", "blender_python", kind).code, "REC_TOOL_CALL")

        def arguments(objs):
            next(o for o in objs if o["kind"] == "tool-call")["body"]["arguments"] = {"path": "other"}
        self.assertEqual(self.fault("v1-success", "blender_python", arguments).code, "REC_TOOL_CALL")

        def mechanism(objs):
            d = next(o for o in objs if o["kind"] == "candidate")["body"]["decision"]["diagnostic"]
            d["mechanism"] = "author_refusal"
        self.assertEqual(self.fault("n1-route-refusal", "ontokin", mechanism).code, "REC_MECHANISM")

        def text(objs):
            next(o for o in objs if o["kind"] == "tool-result")["body"]["text"] += " (changed)"
        self.assertEqual(self.fault("v1-success", "ontokin", text).code, "REC_SHORTENING")

    def test_executed_calls_beyond_a_limit_are_refused(self):
        def executed(objs):
            call = next(o for o in objs if o["kind"] == "tool-call")
            call["body"].update(executed=True, notExecutedReason=None)
        self.assertEqual(self.fault("v1-exhausted-budget", "ontokin", executed).code, "REC_LIMIT")

    def test_accepted_state_without_a_decision(self):
        def orphan(objs):
            c = next(o for o in objs if o["kind"] == "candidate")
            c["body"]["decision"].update(status="rejected", reason="route-refused")
        self.assertEqual(self.fault("v1-success", "blender_python", orphan).code, "REC_CHAIN_STATE")

    def test_refusal_is_the_threads_own_words(self):
        def words(objs):
            next(o for o in objs if o["kind"] == "refusal")["body"]["explanation"] = "something else"
        self.assertEqual(self.fault("n1-author-refusal", "ontokin", words).code, "REC_REFUSAL")


class InterruptedAfterDecision(unittest.TestCase):
    """Contract section 11: a call interrupted after its decision has no tool-result (reading 13)."""

    NAME = "v1-interrupted-after-submission"

    def test_accepted_on_both_routes(self):
        for route in ("ontokin", "blender_python"):
            with self.subTest(route=route):
                record = R.load_record(T.record(self.NAME, route))
                self.assertEqual(record["terminal"]["cause"], "interrupted")
                pending = [t for t in record["toolCalls"] if t["body"]["executed"] and t["body"]["toolCallId"] not in record["results"]]
                self.assertEqual(len(pending), 1)
                self.assertTrue(R.chain(record)["passed"])
                j = T.judged(self.NAME, route)
                self.assertEqual(j["outcome"]["row"], "incident-after-start")
                self.assertFalse(j["final"]["passed"])
                self.assertTrue(j["flags"]["incident"])
                self.assertFalse(j["flags"]["quarantine"], j["flags"]["quarantineReasons"])

    def fault(self, route, label, change) -> str:
        path = T.copy_record(self.NAME, route, f"interrupted-{route}-{label}")
        scenarios.rewrite(path, change)
        with self.assertRaises(R.RecordFault) as caught:
            R.load_record(path)
        return caught.exception.code

    def test_refused_otherwise(self):
        def crash(objs):
            next(o for o in objs if o["kind"] == "terminal")["body"]["cause"] = "crash"

        def no_interruption(objs):
            objs[:] = [o for o in objs if o["kind"] != "interruption"]

        def model_request(objs):
            call = [o for o in objs if o["kind"] == "tool-call"][-1]
            request = json.loads(json.dumps([o for o in objs if o["kind"] == "model-request"][-1]))
            request["body"]["call"] += 1
            request["time_utc"] = call["time_utc"]
            request["body"]["maxOutputTokens"] = 0
            objs.insert(objs.index(call) + 1, request)
        for route in ("ontokin", "blender_python"):
            for label, change in (("crash", crash), ("no-interruption", no_interruption), ("model-request", model_request)):
                with self.subTest(route=route, case=label):
                    self.assertEqual(self.fault(route, label, change), "REC_ORDER")


class ScriptedFormats(unittest.TestCase):
    def test_scripted_records_are_not_trial_records(self):
        for route in ("ontokin", "blender_python"):
            run = deliveries.scripted(route)
            case_dir = run["dir"] / ("cases/V1" if route == "ontokin" else "V1")
            for where in (case_dir, case_dir / "record"):
                with self.subTest(route=route, where=where.name):
                    with self.assertRaises(R.RecordFault) as caught:
                        R.load_record(where)
                    self.assertEqual(caught.exception.code, "SCRIPTED_RECORD")

    def test_a_scripted_schema_in_a_trial_line(self):
        path = T.copy_record("v1-success", "blender_python", "scripted-schema")
        scenarios.rewrite(path, lambda objs: objs[0]["body"].__setitem__("schema", "ontokin.c273.python-route-authority/1"))
        with self.assertRaises(R.RecordFault) as caught:
            R.load_record(path)
        self.assertEqual(caught.exception.code, "SCRIPTED_RECORD")

    def test_exchange_log_lines_are_refused(self):
        run = deliveries.scripted("blender_python")
        target = T.fresh("exchange-log")
        target.mkdir()
        (target / "bytes").mkdir()
        shutil.copy(run["dir"] / "V1/record/exchanges.jsonl", target / "attempt.jsonl")
        with self.assertRaises(R.RecordFault) as caught:
            R.load_record(target)
        self.assertEqual(caught.exception.code, "SCRIPTED_RECORD")


class RecordLevel(unittest.TestCase):
    def test_chain_and_derivation_of_both_routes(self):
        for route in ("ontokin", "blender_python"):
            for name in ("v1-success", "v1-wrong-then-right", "v1-right-then-reverted", "n1-route-refusal"):
                with self.subTest(route=route, name=name):
                    record = R.load_record(T.record(name, route))
                    self.assertTrue(R.chain(record)["passed"])
                    derived = R.derivations(record)
                    self.assertTrue(derived["passed"], derived["faults"])
                    self.assertTrue(all(row["rederived"] and row["equal"] for row in derived["candidates"]), derived)

    def test_a_staged_candidate_that_the_edits_do_not_give(self):
        path = T.copy_record("v1-success", "blender_python", "derivation")

        def change(objs):
            call = next(o for o in objs if o["kind"] == "tool-call" and o["body"]["name"] == "edit_file")
            call["body"]["arguments"]["new_text"] = '"middle": {"length": (0.85, "m")}'
            response = next(o for o in objs if o["kind"] == "model-response" and o["body"]["call"] == call["body"]["call"])
            response["body"]["blocks"][0]["arguments"]["new_text"] = '"middle": {"length": (0.85, "m")}'
        scenarios.rewrite(path, change)
        derived = R.derivations(R.load_record(path))
        self.assertFalse(derived["passed"])
        self.assertEqual(derived["faults"][0]["code"], "DERIVATION")


if __name__ == "__main__":
    unittest.main()
