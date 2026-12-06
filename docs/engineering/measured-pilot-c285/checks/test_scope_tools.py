"""Focused tests of C285's tools after the driver (TASK-022, REQ-024).

    TMPDIR=... .venv/bin/python -B -m unittest -v docs/engineering/measured-pilot-c285/checks/test_scope_tools.py

They use practice attempts, practice cases and stand-ins only: no scored variant's statement, declaration or
reference is read by a test. The breakdown and the account run on C284's 20 practice attempts, which lie outside Git
beside the clone (``OntoKin-local/c284/attempts``); the contamination search runs on stand-in terms and a stand-in
attempt directory; the table, the archive, the claim search and the audit run on stand-ins or on the scope's own
records.
"""
from __future__ import annotations

import importlib.util
import io
import json
import os
from pathlib import Path
import contextlib
import tempfile
import unittest

HERE = Path(__file__).resolve().parent
SCOPE = HERE.parent
ROOT = SCOPE.parents[2]
C284 = ROOT / "docs/engineering/route-comparison-c284"
C284_ATTEMPTS = ROOT.parent / "OntoKin-local/c284/attempts"
if not C284_ATTEMPTS.is_dir():  # a worktree beside the clone: ../OntoKin-local from the clone's parent
    C284_ATTEMPTS = ROOT.parents[1] / "OntoKin-local/c284/attempts"
PRACTICE = [f"P{n:02d}" for n in range(1, 21)]


def load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def quiet(func, *args):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = func(*args)
    return code, out.getvalue()


def practice_ledger(work: Path) -> Path:
    rehearse = load("c285_rehearse", HERE / "rehearse_analysis.py")
    c284 = json.loads((C284 / "evidence/LEDGER.json").read_text(encoding="utf-8"))
    path = work / "driver-form.json"
    path.write_text(json.dumps(rehearse.driver_form(c284)), encoding="utf-8")
    return path


class PracticeTools(unittest.TestCase):
    """The breakdown and the account on C284's 20 practice attempts."""

    @classmethod
    def setUpClass(cls):
        if not C284_ATTEMPTS.is_dir():
            raise AssertionError(f"C284's practice attempts are needed beside the clone: {C284_ATTEMPTS.name}")
        cls.tmp = tempfile.TemporaryDirectory()
        cls.work = Path(cls.tmp.name)
        cls.ledger = practice_ledger(cls.work)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_breakdown_gives_req_009_figures_on_practice(self):
        breakdown = load("c285_breakdown", HERE / "breakdown.py")
        out = self.work / "breakdown.json"
        code, _ = quiet(breakdown.main, ["--ledger", str(self.ledger), "--attempts", str(C284_ATTEMPTS),
                                         "--use", "practice", "--output", str(out)])
        self.assertEqual(code, 0)
        by = json.loads(out.read_text(encoding="utf-8"))["by_route"]
        expected = {"sum_model_requests": (128, 39), "sum_tool_calls": (152, 51), "sum_calls_that_read": (124, 27),
                    "sum_calls_that_change_or_submit": (28, 24), "median_context_first_request": (4525, 2124.5),
                    "median_context_last_request": (20637, 5255.5)}
        for figure, (ontokin, blender) in expected.items():
            self.assertEqual(by["ontokin"][figure], ontokin, figure)
            self.assertEqual(by["blender"][figure], blender, figure)

    def test_account_agrees_with_c284_on_practice(self):
        account = load("c285_account", HERE / "account.py")
        out = self.work / "account.json"
        code, _ = quiet(account.main, ["--ledger", str(self.ledger), "--attempts", str(C284_ATTEMPTS), "--use", "practice",
                                       "--compare-with", str(C284 / "evidence/ATTEMPTS.json"), "--record", str(out)])
        record = json.loads(out.read_text(encoding="utf-8"))
        self.assertEqual(record["attempts_with_records"], 20)
        self.assertTrue(record["comparison"]["equal"])
        self.assertEqual(code, 0 if record["all_agree"] else 1)
        self.assertTrue(all(r["verdicts_agree"] and r["first_message_matches_manifest"] for r in record["attempts"]))


class Contamination(unittest.TestCase):
    """The search classifies stand-in terms by where they occur."""

    def setUp(self):
        self.mod = load("c285_contamination", HERE / "contamination.py")
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name) / "X01"
        self.dir.mkdir()

    def tearDown(self):
        self.tmp.cleanup()

    def attempt(self, results: list[str], writes: list[str], states: list[str]):
        events = [{"type": "system", "subtype": "init"}]
        for w, r in zip(writes, results):
            events.append({"type": "assistant", "message": {"role": "assistant", "content": [
                {"type": "tool_use", "id": "t", "name": "edit", "input": {"value": w}}]}})
            events.append({"type": "user", "message": {"role": "user", "content": [
                {"type": "tool_result", "tool_use_id": "t", "content": r}]}})
        (self.dir / "stream.jsonl").write_text("\n".join(json.dumps(e) for e in events), encoding="utf-8")
        (self.dir / "given.json").write_text(json.dumps({"prompt": "the own statement"}), encoding="utf-8")
        (self.dir / "ATTEMPT-RECORD.json").write_text(json.dumps(
            {"start_revision": "sha256:start", "states": [{"revision": s, "glb_sha256": s} for s in states]}),
            encoding="utf-8")

    def terms(self):
        return {("other", "statement"): {"another variant's sentence"}, ("own", "declaration"): {"own declared part"},
                ("own", "reference rows"): {"sha256:reached-state", "written value 12[mm]"}}

    def test_another_variants_term_received_is_a_sign(self):
        self.attempt(["here is another variant's sentence"], ["x"], [])
        r = self.mod.search_attempt(self.dir, self.terms(), "SX")
        self.assertTrue(r["sign"])
        self.assertEqual(r["received"], {"other statement": 1})

    def test_own_declaration_received_is_a_sign(self):
        self.attempt(["own declared part"], ["x"], [])
        self.assertTrue(self.mod.search_attempt(self.dir, self.terms(), "SX")["sign"])

    def test_echo_of_own_writing_is_no_sign(self):
        self.attempt(["accepted: written value 12[mm]"], ["written value 12[mm]"], [])
        r = self.mod.search_attempt(self.dir, self.terms(), "SX")
        self.assertFalse(r["sign"])
        self.assertEqual(r["received_echo_of_own_writing"], {"own reference rows": 1})

    def test_hash_of_own_state_is_no_sign(self):
        self.attempt(["state is sha256:reached-state"], ["x"], ["sha256:reached-state"])
        r = self.mod.search_attempt(self.dir, self.terms(), "SX")
        self.assertFalse(r["sign"])
        self.assertEqual(r["received_own_state"], {"own reference rows": 1})

    def test_hash_of_a_state_not_reached_is_a_sign(self):
        self.attempt(["state is sha256:reached-state"], ["x"], ["sha256:other"])
        self.assertTrue(self.mod.search_attempt(self.dir, self.terms(), "SX")["sign"])

    def test_forbidden_drops_terms_of_the_own_statement(self):
        terms = {"SX": {"statement": {"s"}, "declaration": {"shared line", "own only"}, "reference rows": set()},
                 "SY": {"statement": {"shared line"}, "declaration": set(), "reference rows": set()}}
        f = self.mod.forbidden("SX", terms, {"SX": "text with shared line", "SY": "y"})
        self.assertNotIn(("own", "statement"), f)
        self.assertEqual(f[("own", "declaration")], {"own only"})
        self.assertEqual(f[("other", "statement")], set())


class Table(unittest.TestCase):
    def test_every_slot_has_a_row_and_a_reason(self):
        mod = load("c285_table", ROOT / "docs/engineering/measured-pilot-c285/records/attempts_table.py")
        plan = json.loads((C284 / "PILOT-PLAN.json").read_text(encoding="utf-8"))
        first = plan["sequence"][0]
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            (tmp / "account.json").write_text(json.dumps({"attempts": [
                {"id": "Z01", "end": "tool_call_limit", "successful": False,
                 "verdicts": {"correctness": "fail", "geometry": "pass", "identity": "pass"}, "missing_or_inconclusive": {},
                 "usage": {"counted_tokens": 10, "output_tokens": 2, "cache_read_input_tokens": 5}, "tool_calls": 3,
                 "seconds": 1.5}]}), encoding="utf-8")
            (tmp / "ledger.json").write_text(json.dumps({"launches": [
                {"id": "Z01", "use": "measured", "slot": first["n"], "started": True},
                {"id": "Z02", "use": "measured", "slot": 2, "started": False}]}), encoding="utf-8")
            code, _ = quiet(mod.main, ["--account", str(tmp / "account.json"), "--ledger", str(tmp / "ledger.json"),
                                       "--json", str(tmp / "a.json"), "--markdown", str(tmp / "a.md")])
            self.assertEqual(code, 0)
            rows = json.loads((tmp / "a.json").read_text(encoding="utf-8"))["rows"]
            self.assertEqual(len(rows), 60)
            self.assertEqual(rows[0]["reason_unsuccessful"], "ended as tool_call_limit; correctness fail")
            self.assertEqual(rows[1]["reason_unsuccessful"], "no attempt started")
            self.assertEqual(rows[2]["reason_unsuccessful"], "not launched")
            self.assertIn("| 1 | " + first["task"], (tmp / "a.md").read_text(encoding="utf-8"))


class Archive(unittest.TestCase):
    def test_archive_is_deterministic_and_the_same_in_both_places(self):
        mod = load("c285_archive", ROOT / "docs/engineering/measured-pilot-c285/records/archive.py")
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            attempts = tmp / "attempts"
            (attempts / "Z01-T-r").mkdir(parents=True)
            (attempts / "Z01-T-r" / "ATTEMPT-RECORD.json").write_text('{"repository_revision": "abc"}', encoding="utf-8")
            (attempts / "Z01.out").write_text("log", encoding="utf-8")
            ledger = tmp / "ledger.json"
            ledger.write_text(json.dumps({"launches": [{"id": "Z01", "use": "measured", "output": "Z01-T-r",
                                                       "argv": ["run"], "second_copy": "Z01-T-r"}]}), encoding="utf-8")
            digests = []
            for n in (1, 2):
                code, _ = quiet(mod.main, ["--ledger", str(ledger), "--attempts", str(attempts),
                                           "--archive", str(tmp / f"a{n}"), "--archive-second", str(tmp / f"b{n}"),
                                           "--record", str(tmp / f"r{n}.json"), "--outputs", str(tmp / f"o{n}.json")])
                self.assertEqual(code, 0)
                r = json.loads((tmp / f"r{n}.json").read_text(encoding="utf-8"))
                self.assertTrue(r["same_in_both"])
                digests.append(r["sha256"])
            self.assertEqual(digests[0], digests[1])
            outputs = json.loads((tmp / "o1.json").read_text(encoding="utf-8"))["outputs"]
            self.assertEqual(outputs[0]["revision"], "abc")
            self.assertFalse(any(str(tmp) in json.dumps(o) for o in outputs))


class ClaimSearchAndAudit(unittest.TestCase):
    def test_claim_search_holds_with_the_judgements_and_not_without(self):
        mod = load("c285_claims", ROOT / "docs/engineering/measured-pilot-c285/records/claim_search.py")
        code, _ = quiet(mod.main, ["--judgements", str(SCOPE / "records/claim-judgements.json")])
        self.assertEqual(code, 0)
        with tempfile.TemporaryDirectory() as tmp:
            empty = Path(tmp) / "j.json"
            empty.write_text('{"judgements": []}', encoding="utf-8")
            code, out = quiet(mod.main, ["--judgements", str(empty)])
            self.assertEqual(code, 1)
            self.assertTrue(json.loads(out)["unjudged"])
            # A judgement without a phrase clears nothing (after the review, F6).
            loose = Path(tmp) / "loose.json"
            judgements = json.loads((SCOPE / "records/claim-judgements.json").read_text(encoding="utf-8"))
            for j in judgements["judgements"]:
                j["phrase"] = ""
            loose.write_text(json.dumps(judgements), encoding="utf-8")
            code, out = quiet(mod.main, ["--judgements", str(loose)])
            self.assertEqual(code, 1)
            self.assertEqual(len(json.loads(out)["unjudged"]), json.loads(out)["hits"])

    def test_audit_check_finds_no_line_without_a_verdict(self):
        mod = load("c285_audit", ROOT / "docs/engineering/measured-pilot-c285/records/audit.py")
        import sys
        argv = sys.argv
        sys.argv = ["audit.py", "--check"]
        try:
            code, out = quiet(mod.main)
        finally:
            sys.argv = argv
        self.assertEqual(json.loads(out)["findings"], [])
        self.assertEqual(code, 0)


if __name__ == "__main__":
    unittest.main()
