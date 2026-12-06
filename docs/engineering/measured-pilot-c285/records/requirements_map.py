#!/usr/bin/env python3
"""Write or check C285's requirements map (TASK-003, DEC-019; memory-c282-plan-a-record-for-each-requirement-line).

    .venv/bin/python -I -B docs/engineering/measured-pilot-c285/records/requirements_map.py write
    .venv/bin/python -I -B docs/engineering/measured-pilot-c285/records/requirements_map.py check [--existing]

Started from a copy of C284's checks/requirements_map.py (listed in OPENING.md). The acceptance lines are read from
the plan tracker's plan.json, which carries the TRD's lines unchanged (DEC-001). ``write`` builds REQUIREMENTS-MAP.json
from the table below, which names for each line the task and the record that will show it. ``check`` reports every
line without a task or a record, every task that the plan does not give that requirement, and with ``--existing``
every named record that does not exist yet. It exits 1 on a finding.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCOPE = HERE.parent
ROOT = SCOPE.parents[2]
PLAN = ROOT / "Implementation_Plans/Plan_measured-pilot-of-the-frozen-comparison-with-direct-blender_2026-12-06_4E26EF29/plan.json"
MAP = SCOPE / "REQUIREMENTS-MAP.json"
S = "docs/engineering/measured-pilot-c285/"
T = "docs/workflow/tasks/C285/"
C = "docs/engineering/route-comparison-c284/"

# (requirement, line) -> (task, [records])
TABLE = {
    ("REQ-001", 1): ("TASK-001", [T + "task.json"]),
    ("REQ-001", 2): ("TASK-001", [S + "OPENING.md"]),
    ("REQ-001", 3): ("TASK-001", [S + "OPENING.md", T + "REQUIREMENTS.md"]),
    ("REQ-002", 1): ("TASK-001", [T + "PLAN.md", T + "task.json"]),
    ("REQ-002", 2): ("TASK-023", [S + "DECISION.md"]),
    ("REQ-003", 1): ("TASK-016", [S + "evidence/FREEZE-CHECK-BEFORE.json", S + "evidence/FREEZE-CHECK-AFTER.json"]),
    ("REQ-003", 2): ("TASK-003", [S + "evidence/BASELINE.json", S + "evidence/FREEZE-CHECK-AFTER.json"]),
    ("REQ-003", 3): ("TASK-012", [S + "MEASURED-ATTEMPTS.md", S + "evidence/BASELINE.json"]),
    ("REQ-003", 4): ("TASK-016", [S + "evidence/FREEZE-CHECK-AFTER.json"]),
    ("REQ-003", 5): ("TASK-015", [S + "evidence/LEDGER.json", S + "evidence/FREEZE-CHECK-AFTER.json"]),
    ("REQ-004", 1): ("TASK-003", [S + "evidence/CLIENT.json"]),
    ("REQ-004", 2): ("TASK-016", [S + "evidence/CLIENT.json", S + "evidence/FREEZE-CHECK-AFTER.json"]),
    ("REQ-004", 3): ("TASK-016", [S + "evidence/OUTPUTS.json"]),
    ("REQ-004", 4): ("TASK-003", [S + "evidence/CLIENT.json"]),
    ("REQ-004", 5): ("TASK-004", [S + "evidence/CLIENT.json", S + "evidence/requalification/FREEZE-CHECK.json"]),
    ("REQ-005", 1): ("TASK-004", [S + "evidence/requalification/FREEZE-CHECK.json"]),
    ("REQ-005", 2): ("TASK-004", [S + "evidence/requalification/UNIT-TESTS.json", S + "evidence/requalification/SCORER-TESTS.json"]),
    ("REQ-005", 3): ("TASK-005", [S + "evidence/requalification/REFERENCES-PRACTICE.json"]),
    ("REQ-005", 4): ("TASK-005", [S + "evidence/requalification/BOUNDARY-PLANTED.json"]),
    ("REQ-005", 5): ("TASK-005", [S + "evidence/requalification/REFERENCES-PRACTICE.json"]),
    ("REQ-005", 6): ("TASK-006", [S + "REQUALIFICATION.md", S + "evidence/REQUALIFICATION.json"]),
    ("REQ-005", 7): ("TASK-011", [S + "OWNER-DECISIONS.md", C + "FREEZE-CHANGES.json", S + "evidence/FREEZE-CHECK-PERMITTED.json"]),
    ("REQ-005", 8): ("TASK-020", [S + "REPORT.md"]),
    ("REQ-006", 1): ("TASK-012", [S + "evidence/RESERVATION.json"]),
    ("REQ-006", 2): ("TASK-007", [S + "evidence/DRIVER-TESTS.json", S + "evidence/ACCOUNT-PRACTICE.json"]),
    ("REQ-006", 3): ("TASK-017", [S + "ATTEMPTS.md", S + "evidence/ATTEMPTS.json"]),
    ("REQ-006", 4): ("TASK-017", [S + "evidence/RESERVATION.json", S + "ATTEMPTS.md"]),
    ("REQ-006", 5): ("TASK-015", [S + "evidence/LEDGER.json"]),
    ("REQ-007", 1): ("TASK-011", [S + "OWNER-DECISIONS.md"]),
    ("REQ-007", 2): ("TASK-011", [S + "OWNER-DECISIONS.md", S + "MEASURED-ATTEMPTS.md"]),
    ("REQ-007", 3): ("TASK-012", [S + "MEASURED-ATTEMPTS.md"]),
    ("REQ-007", 4): ("TASK-012", [S + "evidence/LEDGER.json"]),
    ("REQ-007", 5): ("TASK-011", [S + "OWNER-DECISIONS.md"]),
    ("REQ-008", 1): ("TASK-010", [S + "FOLLOW-UPS.md"]),
    ("REQ-008", 2): ("TASK-010", [S + "FOLLOW-UPS.md"]),
    ("REQ-008", 3): ("TASK-010", [S + "FOLLOW-UPS.md"]),
    ("REQ-008", 4): ("TASK-011", [S + "OWNER-DECISIONS.md", S + "FOLLOW-UPS.md", S + "MEASURED-ATTEMPTS.md"]),
    ("REQ-008", 5): ("TASK-012", [S + "FOLLOW-UPS.md", S + "evidence/BASELINE.json"]),
    ("REQ-008", 6): ("TASK-012", [S + "MEASURED-ATTEMPTS.md"]),
    ("REQ-009", 1): ("TASK-008", [S + "BREAKDOWN-SPEC.md"]),
    ("REQ-009", 2): ("TASK-008", [S + "evidence/BREAKDOWN-PRACTICE.json"]),
    ("REQ-009", 3): ("TASK-019", [S + "evidence/BREAKDOWN-MEASURED.json"]),
    ("REQ-009", 4): ("TASK-012", [S + "BREAKDOWN-SPEC.md"]),
    ("REQ-010", 1): ("TASK-007", [S + "driver/run_sequence.py", S + "evidence/DRIVER-TESTS.json"]),
    ("REQ-010", 2): ("TASK-007", [S + "evidence/DRIVER-TESTS.json"]),
    ("REQ-010", 3): ("TASK-007", [S + "evidence/DRIVER-TESTS.json"]),
    ("REQ-010", 4): ("TASK-007", [S + "evidence/DRIVER-TESTS.json"]),
    ("REQ-010", 5): ("TASK-007", [S + "evidence/DRIVER-TESTS.json"]),
    ("REQ-011", 1): ("TASK-014", [S + "MEASURED-ATTEMPTS.md"]),
    ("REQ-011", 2): ("TASK-014", [S + "evidence/NOTICES.json"]),
    ("REQ-011", 3): ("TASK-013", [S + "evidence/LAUNCH-CHECK.json"]),
    ("REQ-011", 4): ("TASK-013", [S + "evidence/LAUNCH-CHECK.json"]),
    ("REQ-011", 5): ("TASK-013", [S + "evidence/LAUNCH-CHECK.json", S + "evidence/LEDGER.json"]),
    ("REQ-011", 6): ("TASK-015", [S + "evidence/NOTICES.json", S + "evidence/LEDGER.json"]),
    ("REQ-012", 1): ("TASK-015", [S + "evidence/LEDGER.json"]),
    ("REQ-012", 2): ("TASK-015", [S + "evidence/LEDGER.json", S + "evidence/ATTEMPTS.json"]),
    ("REQ-012", 3): ("TASK-015", [S + "evidence/LEDGER.json"]),
    ("REQ-012", 4): ("TASK-015", [S + "evidence/LEDGER.json"]),
    ("REQ-012", 5): ("TASK-015", [S + "evidence/LEDGER.json"]),
    ("REQ-013", 1): ("TASK-007", [S + "driver/run_sequence.py", S + "evidence/DRIVER-TESTS.json"]),
    ("REQ-013", 2): ("TASK-015", [S + "evidence/LEDGER.json", S + "OWNER-DECISIONS.md"]),
    ("REQ-013", 3): ("TASK-007", [S + "evidence/DRIVER-TESTS.json"]),
    ("REQ-013", 4): ("TASK-020", [S + "REPORT.md"]),
    ("REQ-013", 5): ("TASK-015", [S + "evidence/LEDGER.json"]),
    ("REQ-014", 1): ("TASK-016", [S + "evidence/OUTPUTS.json"]),
    ("REQ-014", 2): ("TASK-016", [S + "evidence/ARCHIVE.json", S + "evidence/OUTPUTS.json"]),
    ("REQ-014", 3): ("TASK-016", [S + "evidence/OUTPUTS.json"]),
    ("REQ-014", 4): ("TASK-012", [S + "MEASURED-ATTEMPTS.md"]),
    ("REQ-015", 1): ("TASK-017", [S + "evidence/ATTEMPTS.json"]),
    ("REQ-015", 2): ("TASK-017", [S + "evidence/ATTEMPTS.json", S + "evidence/ACCOUNT-PRACTICE.json"]),
    ("REQ-015", 3): ("TASK-017", [S + "ATTEMPTS.md"]),
    ("REQ-015", 4): ("TASK-017", [S + "ATTEMPTS.md"]),
    ("REQ-016", 1): ("TASK-018", [S + "evidence/ANALYSIS-MEASURED.json"]),
    ("REQ-016", 2): ("TASK-018", [S + "evidence/ANALYSIS-MEASURED.json"]),
    ("REQ-016", 3): ("TASK-018", [S + "evidence/ANALYSIS-MEASURED.json"]),
    ("REQ-016", 4): ("TASK-018", [S + "OUTCOME.md"]),
    ("REQ-016", 5): ("TASK-018", [S + "OUTCOME.md"]),
    ("REQ-017", 1): ("TASK-017", [S + "ATTEMPTS.md"]),
    ("REQ-017", 2): ("TASK-017", [S + "ATTEMPTS.md"]),
    ("REQ-017", 3): ("TASK-017", [S + "ATTEMPTS.md"]),
    ("REQ-017", 4): ("TASK-017", [S + "ATTEMPTS.md"]),
    ("REQ-018", 1): ("TASK-020", [S + "REPORT.md"]),
    ("REQ-018", 2): ("TASK-020", [S + "REPORT.md"]),
    ("REQ-018", 3): ("TASK-020", [S + "REPORT.md"]),
    ("REQ-018", 4): ("TASK-020", [S + "REPORT.md"]),
    ("REQ-018", 5): ("TASK-020", [S + "REPORT.md"]),
    ("REQ-018", 6): ("TASK-020", [S + "REPORT.md"]),
    ("REQ-018", 7): ("TASK-020", [S + "REPORT.md"]),
    ("REQ-018", 8): ("TASK-020", [S + "evidence/CLAIM-SEARCH.json"]),
    ("REQ-019", 1): ("TASK-019", [S + "EFFORT.md", S + "REPORT.md"]),
    ("REQ-019", 2): ("TASK-020", [S + "REPORT.md", S + "evidence/CLAIM-SEARCH.json"]),
    ("REQ-020", 1): ("TASK-021", [S + "evidence/review/REVIEW.md"]),
    ("REQ-020", 2): ("TASK-021", [S + "evidence/review/REVIEW-RESULTS.json"]),
    ("REQ-020", 3): ("TASK-021", [S + "evidence/review/REVIEW.md"]),
    ("REQ-020", 4): ("TASK-021", [S + "evidence/review/REVIEW.md"]),
    ("REQ-020", 5): ("TASK-021", [S + "evidence/review/REVIEW.md"]),
    ("REQ-020", 6): ("TASK-021", [S + "evidence/review/REVIEW.md", S + "evidence/review/RESPONSE.md"]),
    ("REQ-021", 1): ("TASK-023", [S + "DECISION.md"]),
    ("REQ-021", 2): ("TASK-023", [S + "DECISION.md"]),
    ("REQ-021", 3): ("TASK-025", ["STATUS.md", "docs/workflow/CURRENT.json", S + "REPORT.md"]),
    ("REQ-022", 1): ("TASK-022", [S + "evidence/CHECKS.json"]),
    ("REQ-022", 2): ("TASK-022", [S + "evidence/CHECKS.json"]),
    ("REQ-022", 3): ("TASK-020", [S + "REPORT.md"]),
    ("REQ-023", 1): ("TASK-023", [S + "DECISION.md"]),
    ("REQ-023", 2): ("TASK-023", [S + "DECISION.md"]),
    ("REQ-023", 3): ("TASK-023", [S + "DECISION.md"]),
    ("REQ-023", 4): ("TASK-023", [S + "DECISION.md", S + "OWNER-DECISIONS.md"]),
    ("REQ-024", 1): ("TASK-022", [S + "evidence/CHECKS.json"]),
    ("REQ-024", 2): ("TASK-022", [S + "evidence/CHECKS.json"]),
    ("REQ-024", 3): ("TASK-014", [S + "evidence/NOTICES.json", S + "evidence/LEDGER.json"]),
    ("REQ-024", 4): ("TASK-014", [S + "evidence/NOTICES.json"]),
    ("REQ-025", 1): ("TASK-024", [S + "INTEGRATION.json"]),
    ("REQ-025", 2): ("TASK-025", [T + "task.json"]),
    ("REQ-025", 3): ("TASK-025", [T + "SESSION.md"]),
    ("REQ-026", 1): ("TASK-001", [T + "PLAN.md", S + "EFFORT.md"]),
    ("REQ-026", 2): ("TASK-023", [S + "REQUIREMENTS-AUDIT.md"]),
}


def lines() -> list:
    plan = json.loads(PLAN.read_text())
    tasks = {t["task_id"]: set(t["requirement_ids"]) for t in plan["tasks"]}
    out = []
    for r in plan["requirements"]:
        for i, text in enumerate(r["acceptance_criteria"], 1):
            out.append((r["requirement_id"], i, text, tasks))
    return out


def main() -> int:
    mode = sys.argv[1] if len(sys.argv) > 1 else "check"
    rows, findings = [], []
    for req, i, text, tasks in lines():
        entry = TABLE.get((req, i))
        if not entry:
            findings.append(f"{req} line {i}: no task and no record")
            continue
        task, records = entry
        if req not in tasks.get(task, set()):
            findings.append(f"{req} line {i}: {task} does not carry {req} in the plan")
        if not records:
            findings.append(f"{req} line {i}: no record")
        if "--existing" in sys.argv:
            for rec in records:
                if not (ROOT / rec).exists():
                    findings.append(f"{req} line {i}: record {rec} does not exist")
        rows.append({"requirement": req, "line": i, "text": text, "task": task, "records": records})
    extra = set(TABLE) - {(r, i) for r, i, _, _ in lines()}
    findings += [f"{r} line {i}: in the table but not in the plan" for r, i in sorted(extra)]
    if mode == "write":
        MAP.write_text(json.dumps({"record": "C285 requirements map (TASK-003, DEC-019)",
                                   "source": "TRD-20261206-83403990 revision 2, via plan.json of PLAN-20261206-4E26EF29",
                                   "lines": rows}, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps({"lines": len(rows), "findings": findings}, indent=2))
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
