"""C286 TASK-002: write REQUIREMENTS-MAP.json from the requirements document's acceptance lines (parsed by the scope's
requirements_map.py, so the texts are the document's own) and the task and record assigned to each line by reading
the plan. Standard library only. Run from the worktree's root:
    .venv/bin/python -B ../../OntoKin-local/c286/baseline/tools/build_map.py
"""
import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, "docs/engineering/authoring-repair-c286/records")
import requirements_map as rm  # noqa: E402

S = "docs/engineering/authoring-repair-c286/"
E = S + "evidence/"
SPEC = "docs/engineering/authoring-interface/SPECIFICATION.md"
TASK_JSON = "docs/workflow/tasks/C286/task.json"

# id: (tasks, records). Each task's acceptance criteria carry the line; each record is a target artifact of a plan
# task or a record under the scope's directory.
ASSIGN = {
    "REQ-001.1": (["TASK-001"], [TASK_JSON, S + "OPENING.md"]),
    "REQ-001.2": (["TASK-001"], [S + "OPENING.md"]),
    "REQ-001.3": (["TASK-001", "TASK-024"], ["docs/workflow/tasks/C286/PLAN.md", S + "OPENING.md", TASK_JSON]),
    "REQ-001.4": (["TASK-017", "TASK-023", "TASK-024"], [S + "OWNER-DECISIONS.md", S + "DECISION.md", TASK_JSON]),
    "REQ-002.1": (["TASK-003", "TASK-004", "TASK-012"],
                  [SPEC, "ontokin/authoring/__init__.py", "ontokin/authoring/registry.py",
                   "docs/engineering/authoring-interface/CARD.md", "docs/engineering/authoring-interface/help",
                   "docs/user-guide/authoring-interface.md", "tests/test_authoring_registry.py"]),
    "REQ-002.2": (["TASK-003", "TASK-009"], [SPEC]),
    "REQ-002.3": (["TASK-004", "TASK-013"], [E + "FOCUSED.json"]),
    "REQ-003.1": (["TASK-002", "TASK-019"], [E + "BASELINE.json", E + "CANDIDATE.json"]),
    "REQ-003.2": (["TASK-003", "TASK-019"], [SPEC, E + "CANDIDATE.json"]),
    "REQ-003.3": (["TASK-008", "TASK-013"],
                  [E + "PROTOCOL-CASES.json", "tests/test_authoring_mcp_cases.py",
                   "tests/test_authoring_mcp_cases_construction.py"]),
    "REQ-003.4": (["TASK-019"], [E + "CHECKS.json"]),
    "REQ-003.5": (["TASK-002", "TASK-019"], [E + "BASELINE.json", E + "CANDIDATE.json"]),
    "REQ-004.1": (["TASK-006"], ["tests/test_authoring_design.py", "tests/test_authoring_mcp_cases_design.py"]),
    "REQ-004.2": (["TASK-006"], ["tests/test_authoring_design.py"]),
    "REQ-004.3": (["TASK-005", "TASK-006"],
                  [E + "BOUNDS.json", S + "checks/bounds_against_scorer.py", "tests/test_authoring_bounds.py",
                   "tests/test_authoring_design.py"]),
    "REQ-004.4": (["TASK-006"], ["tests/test_authoring_design.py", "tests/test_authoring_mcp_cases_design.py"]),
    "REQ-005.1": (["TASK-007"], ["tests/test_authoring_components.py"]),
    "REQ-005.2": (["TASK-007"], ["tests/test_authoring_components.py"]),
    "REQ-005.3": (["TASK-014"], [E + "REFERENCES.json", S + "checks/reference.py"]),
    "REQ-006.1": (["TASK-008", "TASK-014"], ["tests/test_authoring_construction.py", E + "REFERENCES.json"]),
    "REQ-006.2": (["TASK-008"], ["tests/test_authoring_construction.py"]),
    "REQ-006.3": (["TASK-008"], ["tests/test_authoring_construction.py", "tests/test_authoring_mcp_cases_construction.py"]),
    "REQ-006.4": (["TASK-003", "TASK-008"], [SPEC, "tests/test_authoring_construction.py",
                                             "tests/test_authoring_mcp_cases_construction.py"]),
    "REQ-007.1": (["TASK-010"], ["tests/test_authoring_paging.py"]),
    "REQ-007.2": (["TASK-010"], ["tests/test_authoring_paging.py"]),
    "REQ-007.3": (["TASK-010"], ["tests/test_authoring_mcp_cases.py"]),
    "REQ-007.4": (["TASK-003", "TASK-010"], [SPEC, "tests/test_authoring_paging.py", "tests/test_authoring_scoping.py"]),
    "REQ-008.1": (["TASK-011"], ["tests/test_authoring_results.py", "tests/test_authoring_handles.py"]),
    "REQ-008.2": (["TASK-003", "TASK-011"], [SPEC, "tests/test_authoring_results.py"]),
    "REQ-008.3": (["TASK-005", "TASK-011", "TASK-014"],
                  [E + "BOUNDS.json", "tests/test_authoring_results.py", E + "REFERENCES.json"]),
    "REQ-008.4": (["TASK-011"], ["tests/test_authoring_refusals.py", "tests/test_authoring_results.py"]),
    "REQ-009.1": (["TASK-006", "TASK-012"], ["tests/test_authoring_design.py", "tests/test_authoring_help_examples.py"]),
    "REQ-009.2": (["TASK-011"], ["tests/test_authoring_refusals.py"]),
    "REQ-009.3": (["TASK-021"], [S + "BEFORE-AND-AFTER.md", E + "BEFORE.json", E + "AFTER.json"]),
    "REQ-010.1": (["TASK-002", "TASK-009", "TASK-021"], [E + "BEFORE.json", E + "TOOLS.json", S + "BEFORE-AND-AFTER.md"]),
    "REQ-010.2": (["TASK-003", "TASK-009"], [SPEC, "tests/test_authoring_mcp.py"]),
    "REQ-010.3": (["TASK-009"], ["tests/test_authoring_registry.py", "tests/test_authoring_mcp.py"]),
    "REQ-011.1": (["TASK-012"], ["tests/test_authoring_help_examples.py"]),
    "REQ-011.2": (["TASK-012"], ["docs/engineering/authoring-interface/CARD.md",
                                 "docs/engineering/authoring-interface/help", "tests/test_authoring_registry.py"]),
    "REQ-012.1": (["TASK-002", "TASK-016"],
                  [E + "BASELINE.json", S + "runner/run_attempt.py", S + "runner/test_runner.py",
                   E + "RUNNER-TESTS.json"]),
    "REQ-012.2": (["TASK-020"], [E + "LEDGER.json", S + "AFTER-ATTEMPTS.md"]),
    "REQ-012.3": (["TASK-016", "TASK-017", "TASK-018"],
                  [S + "OWNER-DECISIONS.md", E + "RUNNER-TESTS.json", E + "DEVELOPMENT.json", E + "LEDGER.json"]),
    "REQ-012.4": (["TASK-002", "TASK-016", "TASK-021"],
                  [S + "BREAKDOWN-KINDS.md", E + "BEFORE.json", E + "AFTER.json", S + "BEFORE-AND-AFTER.md"]),
    "REQ-012.5": (["TASK-020", "TASK-021"], [E + "LEDGER.json", E + "BEFORE.json", E + "AFTER.json",
                                             S + "BEFORE-AND-AFTER.md"]),
    "REQ-012.6": (["TASK-018", "TASK-020"], [E + "DEVELOPMENT.json", E + "LEDGER.json", E + "ARCHIVE.json"]),
    "REQ-013.1": (["TASK-021", "TASK-023"], [E + "EXIT-MEASURE.json", S + "DECISION.md"]),
    "REQ-013.2": (["TASK-021", "TASK-023"], [E + "EXIT-MEASURE.json", S + "DECISION.md"]),
    "REQ-013.3": (["TASK-023"], [S + "DECISION.md"]),
    "REQ-013.4": (["TASK-021", "TASK-023"], [S + "BEFORE-AND-AFTER.md", E + "EXIT-MEASURE.json", S + "DECISION.md"]),
    "REQ-014.1": (["TASK-019", "TASK-022"], [E + "CHECKS.json"]),
    "REQ-014.2": (["TASK-013"], [E + "PROTOCOL-CASES.json", "tests/test_authoring_mcp_cases.py",
                                 "tests/test_authoring_mcp_cases_design.py",
                                 "tests/test_authoring_mcp_cases_construction.py"]),
    "REQ-014.3": (["TASK-013", "TASK-019"], [E + "FOCUSED.json", E + "CHECKS.json"]),
    "REQ-014.4": (["TASK-015"], [E + "CAR-EXERCISES.json", S + "checks/car_exercises.py"]),
    "REQ-014.5": (["TASK-014"], [E + "REFERENCES.json", S + "checks/run_references.py"]),
    "REQ-014.6": (["TASK-019", "TASK-022"], [E + "CHECKS.json"]),
    "REQ-015.1": (["TASK-022"], [E + "review/REVIEW.md", E + "review/REVIEW-RESULTS.json"]),
    "REQ-015.2": (["TASK-022"], [E + "review/REVIEW.md", E + "review/RESPONSE.md"]),
    "REQ-015.3": (["TASK-024"], [S + "INTEGRATION.json", TASK_JSON]),
    "REQ-015.4": (["TASK-002", "TASK-024"], [S + "EFFORT.md", "STATUS.md", "docs/workflow/CURRENT.json",
                                             "docs/workflow/tasks/C286/SESSION.md"]),
}


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


trd_path, plan_path = Path(rm.TRD), Path(rm.PLAN)
lines, problems = rm.acceptance_lines(trd_path.read_text(encoding="utf-8"))
assert not problems, problems
assert [l["id"] for l in lines] == list(ASSIGN), set(ASSIGN) ^ {l["id"] for l in lines}
plan = json.loads(plan_path.read_text(encoding="utf-8"))
trd_text = trd_path.read_text(encoding="utf-8")
front = dict(l.split(": ", 1) for l in trd_text.split("---")[1].strip().splitlines() if ": " in l)
mapping = {
    "record": "C286 requirements map (TASK-002, REQ-015): one entry for each acceptance line of the requirements "
              "document, with the plan tasks whose acceptance criteria carry it and the planned records that will "
              "show it",
    "source": {"trd": rm.TRD, "trd_id": front["trd_id"].strip('"'), "trd_revision": int(front["revision"]),
               "trd_sha256_when_mapped": sha(trd_path),
               "plan": rm.PLAN, "plan_id": plan["plan_id"], "plan_revision": plan["revision"],
               "plan_sha256_when_mapped": sha(plan_path)},
    "rule": "id is REQ-NNN.k for the k-th line starting '- Acceptance: ' under the heading of REQ-NNN; text is that "
            "line after the prefix, verbatim. tasks are plan tasks whose requirement_ids include the requirement and "
            "whose acceptance criteria carry the line, judged by reading. records are repository paths: target "
            "artifacts of the plan's tasks, or records under docs/engineering/authoring-repair-c286/. status is "
            "'planned' until the requirements audit (TASK-023) gives each line its verdict.",
    "check": ".venv/bin/python -B docs/engineering/authoring-repair-c286/records/requirements_map.py check",
    "lines": [dict(line, tasks=ASSIGN[line["id"]][0], records=ASSIGN[line["id"]][1], status="planned")
              for line in lines],
}
Path(rm.MAP).write_text(json.dumps(mapping, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print(len(mapping["lines"]), "lines written")
