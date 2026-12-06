#!/usr/bin/env python3
"""Write or check C284's requirements map (TASK-005, DEC-020; memory-c282-plan-a-record-for-each-requirement-line).

    .venv/bin/python -I -B docs/engineering/route-comparison-c284/checks/requirements_map.py write
    .venv/bin/python -I -B docs/engineering/route-comparison-c284/checks/requirements_map.py check [--existing]

The acceptance lines are read from the plan tracker's plan.json (DEC-001 carries the TRD's lines unchanged). ``write``
builds REQUIREMENTS-MAP.json from the table below, which names for each line the task and the record that will show
it. ``check`` reports every line without a task or a record, every task that the plan does not give that
requirement, and with ``--existing`` every named record that does not exist yet. It exits 1 on a finding.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCOPE = HERE.parent
ROOT = SCOPE.parents[2]
PLAN = ROOT / "Implementation_Plans/Plan_runnable-comparison-with-direct-blender-python-on-unfamiliar_2026-12-06_F7AFD82A/plan.json"
MAP = SCOPE / "REQUIREMENTS-MAP.json"
S = "docs/engineering/route-comparison-c284/"
T = "docs/workflow/tasks/C284/"

# (requirement, line) -> (task, [records])
TABLE = {
    ("REQ-001", 1): ("TASK-001", [T + "task.json"]),
    ("REQ-001", 2): ("TASK-001", [S + "OPENING.md"]),
    ("REQ-001", 3): ("TASK-001", [S + "OPENING.md", S + "OWNER-DECISIONS.md"]),
    ("REQ-002", 1): ("TASK-001", [T + "PLAN.md", T + "task.json"]),
    ("REQ-002", 2): ("TASK-031", [S + "DECISION.md"]),
    ("REQ-003", 1): ("TASK-027", [S + "evidence/BASELINE.json", S + "evidence/PRESERVATION.json"]),
    ("REQ-003", 2): ("TASK-014", [S + "REUSE.md"]),
    ("REQ-003", 3): ("TASK-007", [S + "PROTOCOL.md", S + "ADMISSION.json"]),
    ("REQ-004", 1): ("TASK-027", [S + "evidence/BASELINE.json", S + "evidence/PRESERVATION.json"]),
    ("REQ-004", 2): ("TASK-027", [S + "MANIFEST.json", S + "FAMILIARITY.md"]),
    ("REQ-005", 1): ("TASK-006", [S + "SELECTION.md"]),
    ("REQ-005", 2): ("TASK-006", [S + "FAMILIARITY.md"]),
    ("REQ-005", 3): ("TASK-006", [S + "SELECTION.md"]),
    ("REQ-005", 4): ("TASK-006", [S + "SELECTION.md", S + "evidence/ORDER.json"]),
    ("REQ-006", 1): ("TASK-010", [S + "MANIFEST.json"]),
    ("REQ-006", 2): ("TASK-020", [S + "MODEL-ATTEMPTS.md", S + "evidence/ORDER.json"]),
    ("REQ-006", 3): ("TASK-021", [S + "evidence/RESERVATION.json"]),
    ("REQ-006", 4): ("TASK-018", [S + "REPAIRS.md", S + "MANIFEST.json"]),
    ("REQ-007", 1): ("TASK-010", [S + "MANIFEST.json"]),
    ("REQ-007", 2): ("TASK-010", [S + "assemblies"]),
    ("REQ-007", 3): ("TASK-010", [S + "assemblies"]),
    ("REQ-007", 4): ("TASK-010", [S + "assemblies", S + "PROTOCOL.md"]),
    ("REQ-007", 5): ("TASK-010", [S + "MANIFEST.json", S + "OWNER-DECISIONS.md"]),
    ("REQ-008", 1): ("TASK-010", [S + "assemblies", S + "MANIFEST.json"]),
    ("REQ-008", 2): ("TASK-010", [S + "assemblies"]),
    ("REQ-008", 3): ("TASK-017", [S + "evidence/SCORER-TESTS.json"]),
    ("REQ-009", 1): ("TASK-009", [S + "assemblies"]),
    ("REQ-009", 2): ("TASK-013", [S + "evidence/START-STATES.json"]),
    ("REQ-009", 3): ("TASK-013", [S + "REFERENCE-COMPARISON.md"]),
    ("REQ-009", 4): ("TASK-030", [S + "evidence/review/REVIEW.md"]),
    ("REQ-010", 1): ("TASK-010", [S + "MANIFEST.json"]),
    ("REQ-010", 2): ("TASK-007", [S + "PROTOCOL.md", S + "evidence/STATEMENT-SEARCH.json"]),
    ("REQ-010", 3): ("TASK-013", [S + "REFERENCE-COMPARISON.md"]),
    ("REQ-010", 4): ("TASK-030", [S + "evidence/review/REVIEW.md"]),
    ("REQ-011", 1): ("TASK-015", [S + "evidence/BOUNDARY.json"]),
    ("REQ-011", 2): ("TASK-014", [S + "runner", S + "PROTOCOL.md"]),
    ("REQ-011", 3): ("TASK-015", [S + "RECEIVED.md"]),
    ("REQ-011", 4): ("TASK-015", [S + "RECEIVED.md", S + "ADMISSION.json"]),
    ("REQ-012", 1): ("TASK-007", [S + "APPLICABILITY.md"]),
    ("REQ-012", 2): ("TASK-010", [S + "assemblies"]),
    ("REQ-012", 3): ("TASK-016", [S + "scorer"]),
    ("REQ-012", 4): ("TASK-016", [S + "PROTOCOL.md"]),
    ("REQ-012", 5): ("TASK-016", [S + "scorer"]),
    ("REQ-013", 1): ("TASK-017", [S + "evidence/SCORER-TESTS.json"]),
    ("REQ-013", 2): ("TASK-017", [S + "evidence/SCORER-TESTS.json"]),
    ("REQ-013", 3): ("TASK-020", [S + "evidence/ORDER.json"]),
    ("REQ-013", 4): ("TASK-017", [S + "evidence/SCORER-TESTS.json"]),
    ("REQ-014", 1): ("TASK-025", [S + "evidence/FREEZE-CHECK.json", S + "FREEZE-CHANGES.json"]),
    ("REQ-014", 2): ("TASK-025", [S + "REPORT.md"]),
    ("REQ-014", 3): ("TASK-025", [S + "FREEZE.json", S + "ADMISSION.json"]),
    ("REQ-014", 4): ("TASK-004", [S + "OPENING.md"]),
    ("REQ-015", 1): ("TASK-018", [S + "evidence/REFERENCES.json"]),
    ("REQ-015", 2): ("TASK-018", [S + "evidence/REFERENCES.json", S + "REPAIRS.md"]),
    ("REQ-015", 3): ("TASK-018", [S + "evidence/BOUNDARY.json"]),
    ("REQ-016", 1): ("TASK-019", [S + "evidence/MEASURES.json"]),
    ("REQ-016", 2): ("TASK-019", [S + "evidence/MEASURES.json"]),
    ("REQ-016", 3): ("TASK-019", [S + "evidence/MEASURES.json"]),
    ("REQ-016", 4): ("TASK-027", [S + "evidence/PRESERVATION.json"]),
    ("REQ-017", 1): ("TASK-005", [S + "EFFORT.md", S + "evidence/EFFORT.json"]),
    ("REQ-017", 2): ("TASK-005", [S + "EFFORT.md"]),
    ("REQ-017", 3): ("TASK-005", [S + "EFFORT.md"]),
    ("REQ-017", 4): ("TASK-029", [S + "REPORT.md"]),
    ("REQ-018", 1): ("TASK-005", [S + "REPAIRS.md"]),
    ("REQ-018", 2): ("TASK-029", [S + "REPORT.md"]),
    ("REQ-018", 3): ("TASK-030", [S + "evidence/review/REVIEW.md"]),
    ("REQ-019", 1): ("TASK-020", [S + "OWNER-DECISIONS.md", S + "MODEL-ATTEMPTS.md"]),
    ("REQ-019", 2): ("TASK-020", [S + "MODEL-ATTEMPTS.md"]),
    ("REQ-019", 3): ("TASK-021", [S + "evidence/LEDGER.json"]),
    ("REQ-019", 4): ("TASK-021", [S + "evidence/LEDGER.json"]),
    ("REQ-020", 1): ("TASK-021", [S + "evidence/ORDER.json", S + "ACCOUNT.md"]),
    ("REQ-020", 2): ("TASK-021", [S + "ACCOUNT.md"]),
    ("REQ-020", 3): ("TASK-021", [S + "ACCOUNT.md", S + "evidence/ATTEMPTS.json"]),
    ("REQ-020", 4): ("TASK-021", [S + "ACCOUNT.md"]),
    ("REQ-020", 5): ("TASK-021", [S + "ACCOUNT.md", S + "REPORT.md"]),
    ("REQ-021", 1): ("TASK-022", [S + "WORKLOAD.md"]),
    ("REQ-021", 2): ("TASK-022", [S + "PILOT-PLAN.json"]),
    ("REQ-021", 3): ("TASK-022", [S + "PILOT-PLAN.json", S + "DECISION-RULE.md"]),
    ("REQ-022", 1): ("TASK-008", [S + "DECISION-RULE.md"]),
    ("REQ-022", 2): ("TASK-023", [S + "DECISION-RULE.md"]),
    ("REQ-022", 3): ("TASK-008", [S + "DECISION-RULE.md"]),
    ("REQ-022", 4): ("TASK-023", [S + "DECISION-RULE.md"]),
    ("REQ-022", 5): ("TASK-008", [S + "evidence/ORDER.json"]),
    ("REQ-022", 6): ("TASK-023", [S + "OWNER-DECISIONS.md"]),
    ("REQ-023", 1): ("TASK-024", [S + "ANALYSIS-SPEC.md"]),
    ("REQ-023", 2): ("TASK-024", [S + "ANALYSIS-SPEC.md"]),
    ("REQ-023", 3): ("TASK-024", [S + "evidence/ANALYSIS-PRACTICE.json"]),
    ("REQ-024", 1): ("TASK-025", [S + "FREEZE.json"]),
    ("REQ-024", 2): ("TASK-025", [S + "evidence/FREEZE-CHECK.json"]),
    ("REQ-024", 3): ("TASK-014", [S + "runner"]),
    ("REQ-024", 4): ("TASK-012", [S + "evidence/BLENDER-IDENTITY.json"]),
    ("REQ-025", 1): ("TASK-026", [S + "ADMISSION.json"]),
    ("REQ-025", 2): ("TASK-026", [S + "ADMISSION.json"]),
    ("REQ-025", 3): ("TASK-026", [S + "ADMISSION.json"]),
    ("REQ-026", 1): ("TASK-030", [S + "evidence/review/REVIEW.md"]),
    ("REQ-026", 2): ("TASK-030", [S + "evidence/review/REVIEW.md"]),
    ("REQ-026", 3): ("TASK-030", [S + "evidence/review/REVIEW.md"]),
    ("REQ-026", 4): ("TASK-030", [S + "evidence/review/REVIEW.md"]),
    ("REQ-026", 5): ("TASK-030", [S + "evidence/review/REVIEW.md"]),
    ("REQ-026", 6): ("TASK-030", [S + "evidence/review/REVIEW.md"]),
    ("REQ-027", 1): ("TASK-031", [S + "DECISION.md"]),
    ("REQ-027", 2): ("TASK-031", [S + "DECISION.md"]),
    ("REQ-027", 3): ("TASK-033", ["STATUS.md", "docs/workflow/CURRENT.json", S + "REPORT.md"]),
    ("REQ-028", 1): ("TASK-031", [S + "DECISION.md"]),
    ("REQ-028", 2): ("TASK-031", [S + "DECISION.md", S + "REPORT.md"]),
    ("REQ-028", 3): ("TASK-031", [S + "DECISION.md", S + "OWNER-DECISIONS.md"]),
    ("REQ-029", 1): ("TASK-011", [S + "REPAIRS.md"]),
    ("REQ-029", 2): ("TASK-027", [S + "evidence/PRESERVATION.json"]),
    ("REQ-029", 3): ("TASK-027", [S + "evidence/PRESERVATION.json"]),
    ("REQ-029", 4): ("TASK-011", [S + "REPAIRS.md", S + "FREEZE.json"]),
    ("REQ-030", 1): ("TASK-028", [S + "evidence/CHECKS.json"]),
    ("REQ-030", 2): ("TASK-028", [S + "evidence/CHECKS.json"]),
    ("REQ-030", 3): ("TASK-028", [S + "evidence/CHECKS.json"]),
    ("REQ-030", 4): ("TASK-028", [S + "evidence/NOTICES.json"]),
    ("REQ-031", 1): ("TASK-032", [S + "INTEGRATION.json"]),
    ("REQ-031", 2): ("TASK-027", [S + "evidence/OUTPUTS.json"]),
    ("REQ-031", 3): ("TASK-021", [S + "evidence/ARCHIVE.json"]),
    ("REQ-032", 1): ("TASK-029", [S + "REPORT.md", S + "evidence/CLAIM-SEARCH.json"]),
    ("REQ-032", 2): ("TASK-033", [S + "ADMISSION.json", S + "evidence/RESERVATION.json"]),
    ("REQ-032", 3): ("TASK-033", [S + "DECISION.md"]),
    ("REQ-033", 1): ("TASK-029", [S + "REPORT.md", T + "PLAN.md"]),
    ("REQ-033", 2): ("TASK-029", [S + "REPORT.md"]),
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
        MAP.write_text(json.dumps({"record": "C284 requirements map (TASK-005, DEC-020)",
                                   "source": "TRD-20261205-8DCFA7C1 revision 2, via plan.json of PLAN-20261206-F7AFD82A",
                                   "lines": rows}, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps({"lines": len(rows), "findings": findings}, indent=2))
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
