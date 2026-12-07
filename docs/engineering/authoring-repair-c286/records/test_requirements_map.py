#!/usr/bin/env python3
"""Focused tests of requirements_map.py (C286 TASK-002).

    .venv/bin/python -B -m unittest discover -s docs/engineering/authoring-repair-c286/records -p 'test_*.py' -v
"""
from __future__ import annotations

import contextlib
import copy
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import requirements_map as rm  # noqa: E402

TRD = rm.ROOT / rm.TRD
PLAN = rm.ROOT / rm.PLAN
MAP = rm.ROOT / rm.MAP
DECLARED = {"REQ-001": 4, "REQ-002": 3, "REQ-003": 5, "REQ-004": 4, "REQ-005": 3, "REQ-006": 4, "REQ-007": 4,
            "REQ-008": 4, "REQ-009": 3, "REQ-010": 3, "REQ-011": 2, "REQ-012": 6, "REQ-013": 4, "REQ-014": 6,
            "REQ-015": 4}


class RequirementsMapTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.lines, cls.structure = rm.acceptance_lines(TRD.read_text(encoding="utf-8"))
        cls.mapping = json.loads(MAP.read_text(encoding="utf-8"))
        cls.plan = json.loads(PLAN.read_text(encoding="utf-8"))

    def problems(self, mapping):
        return rm.problems_of(self.lines, mapping, self.plan)

    def entry(self, mapping, ident):
        return next(e for e in mapping["lines"] if e["id"] == ident)

    def run_main(self, map_path):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = rm.main(["check", "--map", str(map_path)])
        return code, json.loads(out.getvalue())

    def test_document_has_the_declared_59_lines(self):
        self.assertEqual(self.structure, [])
        self.assertEqual(len(self.lines), 59)
        counts = {}
        for line in self.lines:
            counts[line["requirement"]] = counts.get(line["requirement"], 0) + 1
        self.assertEqual(counts, DECLARED)

    def test_real_map_passes(self):
        self.assertEqual(self.problems(self.mapping), [])
        code, result = self.run_main(MAP)
        self.assertEqual(code, 0)
        self.assertEqual(result["acceptance_lines"], 59)
        self.assertEqual(result["status"], {"planned": 59})

    def test_removed_line_fails(self):
        broken = copy.deepcopy(self.mapping)
        broken["lines"] = [e for e in broken["lines"] if e["id"] != "REQ-004.3"]
        self.assertIn("REQ-004.3: missing from the map", self.problems(broken))
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "map.json"
            path.write_text(json.dumps(broken), encoding="utf-8")
            code, result = self.run_main(path)
        self.assertEqual(code, 1)
        self.assertEqual(result["problems"], ["REQ-004.3: missing from the map"])

    def test_altered_text_fails(self):
        broken = copy.deepcopy(self.mapping)
        entry = self.entry(broken, "REQ-009.2")
        entry["text"] = entry["text"].replace("`220 mm`", "`220[mm]`")
        self.assertEqual(self.problems(broken), ["REQ-009.2: the map's text differs from the document's line"])

    def test_unknown_task_fails(self):
        broken = copy.deepcopy(self.mapping)
        self.entry(broken, "REQ-007.1")["tasks"] = ["TASK-099"]
        self.assertEqual(self.problems(broken), ["REQ-007.1: task TASK-099 is not in the plan"])

    def test_task_that_does_not_list_the_requirement_fails(self):
        broken = copy.deepcopy(self.mapping)
        self.entry(broken, "REQ-004.1")["tasks"] = ["TASK-001"]
        self.assertEqual(self.problems(broken), ["REQ-004.1: task TASK-001 does not list REQ-004"])

    def test_line_without_task_or_record_fails(self):
        broken = copy.deepcopy(self.mapping)
        self.entry(broken, "REQ-011.1")["tasks"] = []
        self.entry(broken, "REQ-011.2")["records"] = []
        self.assertEqual(self.problems(broken), ["REQ-011.1: no task", "REQ-011.2: no record"])

    def test_unplanned_record_and_extra_entry_fail(self):
        broken = copy.deepcopy(self.mapping)
        self.entry(broken, "REQ-005.1")["records"] = ["docs/somewhere/else.md"]
        extra = dict(self.entry(broken, "REQ-011.2"), id="REQ-011.3", line=3)
        broken["lines"].append(extra)
        self.assertEqual(self.problems(broken), [
            "REQ-011.3: in the map but not an acceptance line of the document",
            "REQ-005.1: record docs/somewhere/else.md is neither a plan task's target artifact nor a scope record"])

    def test_acceptance_line_outside_a_requirement_is_reported(self):
        text = ("## Task requirements\n\n### REQ-001 — One\n\n- Acceptance: First.\n- Acceptance: Second.\n\n"
                "## Decisions\n\n- Acceptance: Stray.\n")
        lines, problems = rm.acceptance_lines(text)
        self.assertEqual([(l["id"], l["text"]) for l in lines], [("REQ-001.1", "First."), ("REQ-001.2", "Second.")])
        self.assertEqual(problems, ["the document's line 10 is an acceptance line outside a requirement"])


if __name__ == "__main__":
    unittest.main()
