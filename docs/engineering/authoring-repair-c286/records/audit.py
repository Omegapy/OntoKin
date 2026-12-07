#!/usr/bin/env python3
"""Write REQUIREMENTS-AUDIT.md from the requirements map and the verdicts below (C286, TASK-023; REQ-013, REQ-015).

    .venv/bin/python -I -B docs/engineering/authoring-repair-c286/records/audit.py [--check]

Started from a copy of C285's records/audit.py. Each of the 59 acceptance lines of REQUIREMENTS-MAP.json gets a
verdict from VERDICTS: ``met``, ``met, with a note``, ``not met`` or ``pending`` (a line whose task has not run when
the audit is written; the closing records replace it), with the records that show it. A line without a verdict, a
verdict without a line, or a named record that does not exist is a finding, and ``--check`` exits 1 on one. Without
``--check`` it also writes REQUIREMENTS-AUDIT.md. Standard library only.
"""
from __future__ import annotations

import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
SCOPE = HERE.parent
ROOT = SCOPE.parents[2]
S = "docs/engineering/authoring-repair-c286/"
T = "docs/workflow/tasks/C286/"
I = "docs/engineering/authoring-interface/"
E = S + "evidence/"
R = S + "evidence/review/"

M, N, X, P = "met", "met, with a note", "not met", "pending"
# (requirement, line) -> (verdict, the records that show it, note)
VERDICTS = {
    ("REQ-001", 1): (M, [T + "task.json", S + "OPENING.md"], "execution_mode local; base 7bba2214 with its ls-remote observation; TRD-20261206-1B10A61C revision 2 with its SHA-256; nothing of C286 existed before the owner's /goal instruction"),
    ("REQ-001", 2): (M, [S + "OPENING.md"], "none: the documents cite 7bba2214 itself; the opening commit d7f68104 added the opening records only"),
    ("REQ-001", 3): (M, [T + "PLAN.md", T + "task.json"], "box of two working days with an estimate per phase (DEC-005); time_tallies counts 2026-12-06 and 2026-12-07 (America/Denver) as D284 counts them"),
    ("REQ-001", 4): (N, [S + "DECISION.md", T + "task.json", R + "REREAD.md"], "the condition did not arise: the owner authorized the attempts, the review accepted (after one further reading) and the closing falls within the box; no further working day or model attempt is used"),
    ("REQ-002", 1): (M, [I + "SPECIFICATION.md", "ontokin/authoring/__init__.py", "ontokin/authoring/registry.py", I + "CARD.md", I + "help", "docs/user-guide/authoring-interface.md", "tests/test_authoring_registry.py"], ""),
    ("REQ-002", 2): (N, [I + "SPECIFICATION.md", R + "REVIEW.md"], "c0899160 (21:29:48 America/Denver, 2026-12-06) precedes the first code d974cbd5 (21:42:23), and D11 and D12 (e0a8da8d) precede their code (de223570); one exception, which the specification states: D1's rule that a next step names only listed operations (1341aed3) followed the code that applied it (081e4b07) by about 36 minutes (the review's F4)"),
    ("REQ-002", 3): (M, [E + "FOCUSED-CANDIDATE.json", E + "FOCUSED.json"], "every changed method of an existing test has an item naming the specification's entry; changed_without_an_item is empty at 39f57ea6"),
    ("REQ-003", 1): (M, [E + "BASELINE.json", E + "CANDIDATE.json"], "ontokin_files_changed_outside_authoring is empty; pyproject.toml fc84233c… at base and candidate"),
    ("REQ-003", 2): (M, [I + "SPECIFICATION.md", E + "CANDIDATE.json"], "declared_bounds: the specification's table and the code's constants equal at base and candidate"),
    ("REQ-003", 3): (M, [E + "PROTOCOL-CASES.json", E + "PROTOCOL-CASES-FINAL.json", E + "CHECKS.json", "tests/test_authoring_mcp_cases.py", "tests/test_authoring_mcp_cases_construction.py"], "run again at the final candidate d93b9638 (CHECKS.json, the executed protocol cases)"),
    ("REQ-003", 4): (N, [E + "CHECKS.json"], "the tests of the routes and of the command line's default (tests/test_agent.py, test_agent_catalog.py, test_agent_transactions.py, test_agent_cli.py) run unchanged in the routine driver's unit suite at 39f57ea6, whose only failures are main's known ones"),
    ("REQ-003", 5): (M, [E + "BASELINE.json", E + "CANDIDATE.json"], "the trees of C283's, C284's and C285's records are equal at base and candidate; C284's freeze check observed and not repaired: no entry added to FREEZE-CHANGES.json, no new freeze or admission"),
    ("REQ-004", 1): (M, ["tests/test_authoring_design.py", "tests/test_authoring_mcp_cases_design.py", E + "FOCUSED-CANDIDATE.json"], ""),
    ("REQ-004", 2): (M, ["tests/test_authoring_design.py", "tests/test_authoring_exit_repairs.py"], "a derived value's path added by D12"),
    ("REQ-004", 3): (M, [E + "BOUNDS.json", S + "checks/bounds_against_scorer.py", "tests/test_authoring_bounds.py", "tests/test_authoring_design.py"], "within 0.5 mm of C284's scorer reader"),
    ("REQ-004", 4): (M, ["tests/test_authoring_design.py", "tests/test_authoring_mcp_cases_design.py"], ""),
    ("REQ-005", 1): (M, ["tests/test_authoring_components.py"], ""),
    ("REQ-005", 2): (M, ["tests/test_authoring_components.py"], ""),
    ("REQ-005", 3): (M, [E + "REFERENCES.json", S + "checks/reference.py", E + "CHECKS.json"], "run again at the candidate"),
    ("REQ-006", 1): (M, ["tests/test_authoring_construction.py", E + "REFERENCES.json", E + "CHECKS.json"], ""),
    ("REQ-006", 2): (M, ["tests/test_authoring_construction.py"], ""),
    ("REQ-006", 3): (M, ["tests/test_authoring_construction.py", "tests/test_authoring_mcp_cases_construction.py"], ""),
    ("REQ-006", 4): (M, [I + "SPECIFICATION.md", "tests/test_authoring_construction.py", "tests/test_authoring_mcp_cases_construction.py"], "1 to 16 parts in one request"),
    ("REQ-007", 1): (M, ["tests/test_authoring_paging.py"], ""),
    ("REQ-007", 2): (M, ["tests/test_authoring_paging.py"], ""),
    ("REQ-007", 3): (M, ["tests/test_authoring_mcp_cases.py"], ""),
    ("REQ-007", 4): (M, [I + "SPECIFICATION.md", "tests/test_authoring_paging.py", "tests/test_authoring_scoping.py"], "at most 16 characters, declared in c0899160 before its test"),
    ("REQ-008", 1): (M, ["tests/test_authoring_results.py", "tests/test_authoring_handles.py"], ""),
    ("REQ-008", 2): (M, [I + "SPECIFICATION.md", "tests/test_authoring_results.py", "tests/test_authoring_exit_repairs.py"], "1,000 bytes for a change of one part (D10), below 1,428; D12's bindings stay within it or are left out"),
    ("REQ-008", 3): (M, [E + "BOUNDS.json", "tests/test_authoring_results.py", E + "REFERENCES.json"], ""),
    ("REQ-008", 4): (M, ["tests/test_authoring_refusals.py", "tests/test_authoring_results.py"], ""),
    ("REQ-009", 1): (M, ["tests/test_authoring_design.py", "tests/test_authoring_help_examples.py"], ""),
    ("REQ-009", 2): (M, ["tests/test_authoring_refusals.py"], ""),
    ("REQ-009", 3): (M, [S + "BEFORE-AND-AFTER.md", E + "BEFORE.json", E + "AFTER.json"], "8 in 8 of 30 attempts before; 0 after"),
    ("REQ-010", 1): (M, [E + "BEFORE.json", E + "TOOLS.json", E + "AFTER.json", S + "BEFORE-AND-AFTER.md"], "13 tools and 6,578 characters before; 9 tools and 3,860 after; median context at the first request 4,523.5 before and 2,975 after"),
    ("REQ-010", 2): (M, [I + "SPECIFICATION.md", "tests/test_authoring_mcp.py"], ""),
    ("REQ-010", 3): (M, ["tests/test_authoring_registry.py", "tests/test_authoring_mcp.py"], ""),
    ("REQ-011", 1): (M, ["tests/test_authoring_help_examples.py"], ""),
    ("REQ-011", 2): (M, [I + "CARD.md", I + "help", "tests/test_authoring_registry.py", E + "CHECKS.json"], ""),
    ("REQ-012", 1): (M, [E + "BASELINE.json", S + "runner/run_attempt.py", S + "runner/test_runner.py", E + "RUNNER-TESTS.json"], "20 cases equal to C284's manifest and start-state record; C284's runner and C285's driver keep their bytes"),
    ("REQ-012", 2): (N, [E + "LEDGER.json", S + "AFTER-ATTEMPTS.md", E + "AFTER.json"], "two after-measurements of 30 attempts each with the identities of C285: A01 to A30 on edc05a91 became a development measurement under DEC-013 when the design was revised; B01 to B30 on 39f57ea6 is the measurement of the exit measure"),
    ("REQ-012", 3): (M, [S + "OWNER-DECISIONS.md", E + "AUTHORIZATION.json", E + "RUNNER-TESTS.json", E + "DEVELOPMENT.json", E + "LEDGER.json"], "authorized at 13:51:46Z on 2026-12-07; first attempt after it; 76 attempts and 1,840,974 counted tokens of the ceiling of 12,000,000"),
    ("REQ-012", 4): (M, [S + "BREAKDOWN-KINDS.md", E + "BEFORE.json", E + "AFTER.json", S + "BEFORE-AND-AFTER.md"], "the kinds were committed before the first after attempt"),
    ("REQ-012", 5): (M, [E + "LEDGER.json", E + "BEFORE.json", E + "AFTER.json", S + "BEFORE-AND-AFTER.md"], ""),
    ("REQ-012", 6): (M, [E + "DEVELOPMENT.json", E + "LEDGER.json", E + "ARCHIVE.json", E + "ARCHIVE-FIRST.json"], "OntoKin-local/c286/attempts beside the clone, a second copy on the internal disk, and two archives in two places"),
    ("REQ-013", 1): (M, [E + "EXIT-MEASURE.json", S + "DECISION.md"], ""),
    ("REQ-013", 2): (M, [E + "EXIT-MEASURE.json", S + "DECISION.md"], "30 of 30 successful; no unsuccessful attempt to name"),
    ("REQ-013", 3): (M, [S + "DECISION.md"], "a proposal only; it selects nothing"),
    ("REQ-013", 4): (N, [S + "BEFORE-AND-AFTER.md", E + "EXIT-MEASURE-FIRST.json", E + "EXIT-MEASURE.json", S + "DECISION.md"], "the first after-measurement missed construction (ratio 2.2825); the design was revised (D12) and measured again within the box and the ceiling; the factor and the attempts stayed as they were"),
    ("REQ-014", 1): (M, [E + "CHECKS.json"], "the routine driver (with the unit suite and the conformance run), the documentation verifier, the workflow check, and the scope's tools' tests, each with command, revision and result"),
    ("REQ-014", 2): (N, [E + "PROTOCOL-CASES.json", E + "PROTOCOL-CASES-FINAL.json", E + "CHECKS.json", "tests/test_authoring_mcp_cases.py", "tests/test_authoring_mcp_cases_design.py", "tests/test_authoring_mcp_cases_construction.py", "tests/test_authoring_mcp_cases_components.py", R + "RESPONSE.md"], "at the review, no executed case called components (F1, mandatory); the cases of components added in d93b9638 close it, and the record at the final candidate counts every operation of 0.3 (evidence/PROTOCOL-CASES-FINAL.json: 56 methods beside the 39 of the capture; components 2, design 13); PROTOCOL-CASES.json stays TASK-013's record at add88b89 (the review's F9)"),
    ("REQ-014", 3): (M, [E + "FOCUSED-CANDIDATE.json", E + "CHECKS.json"], ""),
    ("REQ-014", 4): (M, [E + "CAR-EXERCISES.json", S + "checks/car_exercises.py", E + "CHECKS.json"], "run again at the candidate"),
    ("REQ-014", 5): (M, [E + "REFERENCES.json", S + "checks/run_references.py", E + "CHECKS.json"], "run again at the candidate"),
    ("REQ-014", 6): (X, [E + "CHECKS.json", E + "CHECKS-MEASURED.json", E + "CHECKS-FIRST.json", S + "AFTER-ATTEMPTS.md", S + "DEVELOPMENT-ROUND.md", S + "EFFORT.md", R + "RESPONSE.md"], "the comparison is met: each driver run compared by test ID and reason with main's recorded run, nothing new or worse; test_a_timeout_is_unknown_until_reconciled errs intermittently in its cleanup at main as at the candidate (the review's F7: 1 in 81 runs at main, 4 in 92 at the candidate) and is recorded as main's intermittent known failure. The notices are not met in full: a notice in a message of its own preceded each routine-driver run with the checks beside it, each round of model attempts and the review (16:59:25Z), but the focused subset at the implementation checkpoints a47b1a68, 5f1cc404 and 7ecd03ab (about 20 to 25 minutes each) and the fresh unit suite at 05:32Z were announced only after they had started, in messages that went on with other work (the session record)"),
    ("REQ-015", 1): (M, [R + "REVIEW.md", R + "REVIEW-RESULTS.json"], "a subagent with fresh context in its own detached worktree and environment at 1e2e711e, no model attempt; it recomputed both rounds with the scope's scripts and with its own code (differences: only the field measurement, which the commands did not give, and the first round's ledger_counts, written at 44 attempts) and rescored all 76 attempts with no difference; accepted on condition of F1 and F2"),
    ("REQ-015", 2): (M, [R + "REVIEW.md", R + "RESPONSE.md", R + "REREAD.md"], "one reading (74476fb6); F1 and F2 corrected in d93b9638 and read again in one further reading of what they changed (1b80cdec, at 45ee85aa): both closed, accepted; its advisory F8 and F9 answered before integration"),
    ("REQ-015", 3): (M, [S + "INTEGRATION.json", T + "task.json"], "lease ce675708 against the observed main d7f68104; PR323 merged at 6314a933 against the exact head 57401a07 without force, read back with git ls-remote; the resulting main's checks show main's known TRD link only; the branches and the three worktrees resolved and observed; the learning closeout follows as a records commit of its own, recorded in the task record"),
    ("REQ-015", 4): (M, [S + "EFFORT.md", "STATUS.md", "docs/workflow/CURRENT.json", T + "SESSION.md"], "STATUS, CURRENT and the session checkpoint name what was delivered, the checks, the limits and the one proposed next action (the owner's direction on the second measurement); no step arose that would have cost far more than what it protects: the one decision put to the owner was the authorization of the model attempts (OWNER-DECISIONS.md)"),
}


def main() -> int:
    mapping = json.loads((SCOPE / "REQUIREMENTS-MAP.json").read_text(encoding="utf-8"))
    findings, rows = [], []
    keys = {(r["requirement"], r["line"]) for r in mapping["lines"]}
    findings += [f"{k[0]} line {k[1]}: a verdict without a line" for k in sorted(set(VERDICTS) - keys)]
    for r in mapping["lines"]:
        key = (r["requirement"], r["line"])
        if key not in VERDICTS:
            findings.append(f"{key[0]} line {key[1]}: no verdict")
            continue
        verdict, records, note = VERDICTS[key]
        if verdict not in (M, N, X, P):
            findings.append(f"{key[0]} line {key[1]}: unknown verdict {verdict!r}")
        missing = [x for x in records if not (ROOT / x).exists()]
        if missing and verdict != P:
            findings.append(f"{key[0]} line {key[1]}: record missing: {missing}")
        if not records:
            findings.append(f"{key[0]} line {key[1]}: no record named")
        rows.append((key, r["text"], ", ".join(r["tasks"]), verdict, records, note))
    counts = {v: sum(1 for x in rows if x[3] == v) for v in (M, N, X, P)}
    if "--check" not in sys.argv:
        out = ["# C286 requirements audit", "",
               "TASK-023; REQ-013 and REQ-015. Each acceptance line of the requirements document "
               "(TRD-20261206-1B10A61C, revision 2), as the requirements map "
               "([REQUIREMENTS-MAP.json](REQUIREMENTS-MAP.json)) lists it, with its verdict and the records that show "
               "it. Written by [records/audit.py](records/audit.py); `pending` marks a line whose task (named in the "
               "note) had not run when the audit was written, and the closing records replace it.", "",
               f"Lines: {len(rows)}. Met: {counts[M]}. Met, with a note: {counts[N]}. Not met: {counts[X]}. "
               f"Pending: {counts[P]}.", ""]
        current = None
        for (req, line), text, tasks, verdict, records, note in rows:
            if req != current:
                out += ["", f"## {req}", "", "| Line | Acceptance | Tasks | Verdict | Records | Note |",
                        "| ---: | --- | --- | --- | --- | --- |"]
                current = req
            recs = ", ".join(f"`{x.replace(S, '')}`" for x in records)
            cell = lambda s: s.replace("|", "\\|").replace("\n", " ")
            out.append(f"| {line} | {cell(text)} | {tasks} | {verdict} | {recs} | {cell(note)} |")
        (SCOPE / "REQUIREMENTS-AUDIT.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print(json.dumps({"lines": len(rows), "counts": counts, "findings": findings}, indent=1))
    return 1 if findings else 0


if __name__ == "__main__":
    raise SystemExit(main())
