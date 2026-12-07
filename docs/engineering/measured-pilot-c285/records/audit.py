#!/usr/bin/env python3
"""Write REQUIREMENTS-AUDIT.md from the requirements map and the verdicts below (C285, TASK-023; DEC-020).

    .venv/bin/python -I -B docs/engineering/measured-pilot-c285/records/audit.py [--check]

Started from a copy of C284's records/audit.py. Each acceptance line of REQUIREMENTS-MAP.json gets a verdict from
VERDICTS: ``met``, ``met, with a note``, ``not met`` or ``pending`` (a line whose task has not run when the audit is
written), with the record that shows it. A line without a verdict, a verdict without a line, or a named record that
does not exist is a finding, and ``--check`` exits 1 on one; ``pending`` lines are counted and listed apart.
"""
from __future__ import annotations

import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
SCOPE = HERE.parent
ROOT = SCOPE.parents[2]
S = "docs/engineering/measured-pilot-c285/"
T = "docs/workflow/tasks/C285/"
C = "docs/engineering/route-comparison-c284/"

M, N, X, P = "met", "met, with a note", "not met", "pending"
# (requirement, line) -> (verdict, the records that show it, note)
VERDICTS = {
    ("REQ-001", 1): (M, [T + "task.json"], "execution_mode local; base b2953acb with its ls-remote observation; the TRD's ID, revision and SHA-256"),
    ("REQ-001", 2): (M, [S + "OPENING.md"], ""),
    ("REQ-001", 3): (M, [S + "OPENING.md", T + "task.json"], "the task record, branch and worktree were made after the owner's /goal instruction (E001)"),
    ("REQ-002", 1): (M, [T + "PLAN.md", T + "task.json"], ""),
    ("REQ-002", 2): (M, [S + "DECISION.md", S + "evidence/review/REREAD.md"], "the box was not exhausted: the review accepted at 23:17:40Z (16:17 America/Denver) on 2026-12-06"),
    ("REQ-003", 1): (M, [S + "evidence/FREEZE-CHECK-BEFORE.json", S + "evidence/FREEZE-CHECK-AFTER.json"], "334 and 334, the platform only, permitted, before the first launch and after the last attempt"),
    ("REQ-003", 2): (M, [S + "evidence/BASELINE.json", S + "evidence/FREEZE-CHECK-AFTER.json"], "the freeze check after the last attempt compares every frozen file; the closing re-checks the named hashes on main"),
    ("REQ-003", 3): (M, [S + "MEASURED-ATTEMPTS.md", S + "evidence/BASELINE.json"], "of C284's records only FREEZE-CHANGES.json changed (git diff of the work branch)"),
    ("REQ-003", 4): (M, [S + "evidence/FREEZE-CHECK-AFTER.json"], ""),
    ("REQ-003", 5): (N, [S + "evidence/LEDGER.json", S + "evidence/FREEZE-CHECK-AFTER.json", S + "MEASURED-ATTEMPTS.md"], "no tracked file, environment, system or client changed between the two runs; the session wrote three untracked scripts and an after-run shell script outside the checkout meanwhile (REQ-011 line 6); the second run found no new difference"),
    ("REQ-004", 1): (M, [S + "evidence/CLIENT.json"], ""),
    ("REQ-004", 2): (M, [S + "evidence/CLIENT.json", S + "evidence/FREEZE-CHECK-AFTER.json", S + "ATTEMPTS.md"], "SHA-256 5b8214f8... before the first launch and after the last attempt"),
    ("REQ-004", 3): (M, [S + "evidence/OUTPUTS.json", S + "evidence/ACCOUNT-MEASURED.json"], "60 of 60 attempt records"),
    ("REQ-004", 4): (M, [S + "evidence/CLIENT.json"], ""),
    ("REQ-004", 5): (M, [S + "evidence/CLIENT.json", S + "evidence/requalification/FREEZE-CHECK.json"], "the executable was present and equal; the condition did not arise"),
    ("REQ-005", 1): (M, [S + "evidence/requalification/FREEZE-CHECK.json"], ""),
    ("REQ-005", 2): (N, [S + "evidence/requalification/UNIT-TESTS.json", S + "evidence/requalification/SCORER-TESTS.json", S + "REQUALIFICATION.md"], "the analysis suite at the frozen revision fails one test on C284's own later ledger entries R01/R02 (Q4, Q5); at 47eb65db, byte-identical code, it passes 12 of 12 (Q6); put to the owner before D1"),
    ("REQ-005", 3): (M, [S + "evidence/requalification/REFERENCES-PRACTICE.json"], ""),
    ("REQ-005", 4): (M, [S + "evidence/requalification/BOUNDARY-PLANTED.json"], ""),
    ("REQ-005", 5): (M, [S + "evidence/requalification/REFERENCES-PRACTICE.json", S + "evidence/REQUALIFICATION.json"], ""),
    ("REQ-005", 6): (M, [S + "REQUALIFICATION.md", S + "evidence/REQUALIFICATION.json"], ""),
    ("REQ-005", 7): (M, [S + "OWNER-DECISIONS.md", C + "FREEZE-CHANGES.json", S + "evidence/FREEZE-CHECK-PERMITTED.json"], "D1 at 18:54:09Z"),
    ("REQ-005", 8): (M, [S + "REPORT.md"], "section 11, Platform"),
    ("REQ-006", 1): (M, [S + "evidence/RESERVATION.json", S + "MEASURED-ATTEMPTS.md"], "made at 19:03Z and again at 22:19:12Z, 31 s before the first launch"),
    ("REQ-006", 2): (M, [S + "evidence/DRIVER-TESTS.json", S + "evidence/ACCOUNT-PRACTICE.json"], ""),
    ("REQ-006", 3): (M, [S + "ATTEMPTS.md", S + "evidence/ACCOUNT-MEASURED.json", S + "evidence/CONTAMINATION.json"], "first messages 60/60; the contamination search's first run counted the attempts' own state hashes as signs and was corrected before its record (ATTEMPTS.md)"),
    ("REQ-006", 4): (M, [S + "evidence/RESERVATION.json", S + "ATTEMPTS.md"], "no sign was found, during or after the run"),
    ("REQ-006", 5): (M, [S + "evidence/LEDGER.json", S + "evidence/OUTPUTS.json"], "one revision, one client, the frozen limits for all 60"),
    ("REQ-007", 1): (M, [S + "OWNER-DECISIONS.md"], "D2 at 18:54:09Z"),
    ("REQ-007", 2): (M, [S + "OWNER-DECISIONS.md", S + "MEASURED-ATTEMPTS.md"], ""),
    ("REQ-007", 3): (M, [S + "MEASURED-ATTEMPTS.md", S + "evidence/USAGE-WINDOW.json"], "the subscription's client; usage credits off from 22:18:31Z (NOTICES.json)"),
    ("REQ-007", 4): (M, [S + "evidence/LEDGER.json"], "60 of 60 measured launched, 6 further unused, 2 of 4 launch-check used"),
    ("REQ-007", 5): (M, [S + "OWNER-DECISIONS.md"], ""),
    ("REQ-008", 1): (M, [S + "FOLLOW-UPS.md"], ""),
    ("REQ-008", 2): (M, [S + "FOLLOW-UPS.md"], ""),
    ("REQ-008", 3): (M, [S + "FOLLOW-UPS.md"], ""),
    ("REQ-008", 4): (M, [S + "OWNER-DECISIONS.md", S + "FOLLOW-UPS.md", S + "MEASURED-ATTEMPTS.md"], "commit 2976d544 precedes the first launch at 22:19:43Z"),
    ("REQ-008", 5): (M, [S + "FOLLOW-UPS.md", S + "evidence/FREEZE-CHECK-AFTER.json"], ""),
    ("REQ-008", 6): (M, [S + "OUTCOME.md"], ""),
    ("REQ-009", 1): (M, [S + "BREAKDOWN-SPEC.md"], "c58b3970"),
    ("REQ-009", 2): (M, [S + "evidence/BREAKDOWN-PRACTICE.json"], ""),
    ("REQ-009", 3): (M, [S + "evidence/BREAKDOWN-MEASURED.json", S + "REPORT.md"], "per attempt in the report's appendix; every figure measured"),
    ("REQ-009", 4): (M, [S + "BREAKDOWN-SPEC.md", S + "REPORT.md"], ""),
    ("REQ-010", 1): (M, [S + "driver/run_sequence.py", S + "evidence/DRIVER-TESTS.json", S + "evidence/LEDGER.json"], ""),
    ("REQ-010", 2): (M, [S + "evidence/DRIVER-TESTS.json"], ""),
    ("REQ-010", 3): (M, [S + "evidence/DRIVER-TESTS.json", S + "evidence/LEDGER.json"], ""),
    ("REQ-010", 4): (M, [S + "evidence/LEDGER.json", S + "evidence/ANALYSIS-MEASURED.json"], ""),
    ("REQ-010", 5): (M, [S + "evidence/DRIVER-TESTS.json"], ""),
    ("REQ-011", 1): (M, [S + "MEASURED-ATTEMPTS.md", S + "evidence/USAGE-WINDOW.json"], ""),
    ("REQ-011", 2): (M, [S + "evidence/NOTICES.json"], "notice 19:06:42Z; agreement 21:56:44Z; first launch 22:19:43Z"),
    ("REQ-011", 3): (M, [S + "evidence/LAUNCH-CHECK.json"], ""),
    ("REQ-011", 4): (M, [S + "evidence/LAUNCH-CHECK.json"], "practice attempts were authorized and two ran; the condition did not arise"),
    ("REQ-011", 5): (M, [S + "evidence/LAUNCH-CHECK.json", S + "evidence/LEDGER.json"], ""),
    ("REQ-011", 6): (X, [S + "MEASURED-ATTEMPTS.md", S + "REPORT.md", S + "evidence/NOTICES.json"], "the session wrote three untracked scripts, the reviewer's brief and an after-run shell script outside the checkout while the run went on (no check, build, test, worker or model work; no tracked change), and the notice did not say that other heavy sessions compete with the run"),
    ("REQ-012", 1): (M, [S + "evidence/LEDGER.json", S + "ATTEMPTS.md"], ""),
    ("REQ-012", 2): (M, [S + "evidence/ACCOUNT-MEASURED.json", S + "ATTEMPTS.md"], ""),
    ("REQ-012", 3): (M, [S + "evidence/OUTPUTS.json"], "OntoKin-local/c285/attempts, beside the clone"),
    ("REQ-012", 4): (M, [S + "evidence/LEDGER.json", S + "ATTEMPTS.md"], ""),
    ("REQ-012", 5): (M, [S + "evidence/LEDGER.json"], ""),
    ("REQ-013", 1): (M, [S + "driver/run_sequence.py", S + "evidence/DRIVER-TESTS.json"], ""),
    ("REQ-013", 2): (M, [S + "evidence/LEDGER.json"], "no stop occurred"),
    ("REQ-013", 3): (M, [S + "evidence/LEDGER.json", S + "ATTEMPTS.md"], "M01 ended at the tool-call limit; the sequence went on"),
    ("REQ-013", 4): (M, [S + "REPORT.md"], "none such; section 7"),
    ("REQ-013", 5): (M, [S + "evidence/LEDGER.json"], "none occurred"),
    ("REQ-014", 1): (M, [S + "evidence/OUTPUTS.json", S + "evidence/ACCOUNT-MEASURED.json"], "60 of 60 second copies agree"),
    ("REQ-014", 2): (N, [S + "evidence/ARCHIVE.json", S + "evidence/OUTPUTS.json", S + "evidence/review/RESPONSE.md"], "the manifest's entry for CONTAMINATION.json named the search's first, overwritten record; corrected after the review (F2)"),
    ("REQ-014", 3): (M, [S + "evidence/OUTPUTS.json"], ""),
    ("REQ-014", 4): (M, [S + "evidence/ACCOUNT-MEASURED.json"], "the account's scan; the checks repeat it on the candidate"),
    ("REQ-015", 1): (M, [S + "evidence/ACCOUNT-MEASURED.json"], ""),
    ("REQ-015", 2): (M, [S + "evidence/ACCOUNT-MEASURED.json", S + "evidence/ACCOUNT-PRACTICE.json"], ""),
    ("REQ-015", 3): (M, [S + "ATTEMPTS.md"], ""),
    ("REQ-015", 4): (M, [S + "evidence/FREEZE-CHECK-AFTER.json"], "the scorer did not change"),
    ("REQ-016", 1): (M, [S + "evidence/ANALYSIS-MEASURED.json", S + "OUTCOME.md"], ""),
    ("REQ-016", 2): (M, [S + "evidence/ANALYSIS-MEASURED.json"], ""),
    ("REQ-016", 3): (M, [S + "evidence/ANALYSIS-MEASURED.json"], "29 included, 1 left out with its reason"),
    ("REQ-016", 4): (M, [S + "OUTCOME.md"], "ten of ten with an included pair"),
    ("REQ-016", 5): (M, [S + "OUTCOME.md"], ""),
    ("REQ-017", 1): (M, [S + "ATTEMPTS.md", S + "evidence/ATTEMPTS.json"], ""),
    ("REQ-017", 2): (M, [S + "ATTEMPTS.md"], ""),
    ("REQ-017", 3): (M, [S + "ATTEMPTS.md", S + "evidence/LEDGER.json"], "none occurred"),
    ("REQ-017", 4): (X, [S + "ATTEMPTS.md", S + "REPORT.md", S + "evidence/review/REVIEW.md"], "the client did not report M01's final output count (no result event); the runner's sum of its messages' usage, a lower bound, entered the totals and the frozen analysis's output as a number. Found by the review (F1); the records now state it as a lower bound; no pair, ratio or outcome condition includes M01"),
    ("REQ-018", 1): (M, [S + "REPORT.md"], ""),
    ("REQ-018", 2): (M, [S + "REPORT.md"], ""),
    ("REQ-018", 3): (M, [S + "REPORT.md"], ""),
    ("REQ-018", 4): (M, [S + "REPORT.md"], ""),
    ("REQ-018", 5): (M, [S + "REPORT.md"], "none; T4 is empty"),
    ("REQ-018", 6): (M, [S + "REPORT.md"], ""),
    ("REQ-018", 7): (M, [S + "REPORT.md"], ""),
    ("REQ-018", 8): (M, [S + "evidence/CLAIM-SEARCH.json"], ""),
    ("REQ-019", 1): (M, [S + "EFFORT.md", S + "REPORT.md"], ""),
    ("REQ-019", 2): (M, [S + "REPORT.md", S + "evidence/CLAIM-SEARCH.json"], ""),
    ("REQ-020", 1): (M, [S + "evidence/review/REVIEW.md"], "a separate subagent in its own worktree and environment at cc16ae1c; accepted on condition of F1 and F2"),
    ("REQ-020", 2): (M, [S + "evidence/review/REVIEW-RESULTS.json"], "62 attempts rescored, no difference; the analysis equal except code_revision"),
    ("REQ-020", 3): (M, [S + "evidence/review/REVIEW.md"], "one difference in the manifest (F2), corrected"),
    ("REQ-020", 4): (M, [S + "evidence/review/REVIEW.md"], "section 12 lists no attempt and T8 names no variant; the reviewer's reading of M01 is the model's own work"),
    ("REQ-020", 5): (M, [S + "evidence/review/REVIEW.md"], "started 22:56:14Z, after M60 ended at 22:48:49Z; no model attempt"),
    ("REQ-020", 6): (N, [S + "evidence/review/REVIEW.md", S + "evidence/review/RESPONSE.md", S + "evidence/review/REREAD.md"], "one further reading, of the corrections of F1 to F8 and of the Director's own corrections made after the candidate (a4bc8694, 6f2a232b); accepted at 6fe382a8"),
    ("REQ-021", 1): (M, [S + "DECISION.md"], "outcome 5 in the rule's words; FOLLOW-UPS row 1 as a proposal, with its difference from the rule stated"),
    ("REQ-021", 2): (M, [S + "DECISION.md"], ""),
    ("REQ-021", 3): (M, ["STATUS.md", "docs/workflow/CURRENT.json", S + "REPORT.md"], "CURRENT names the proposal as awaiting the owner's direction"),
    ("REQ-022", 1): (M, [S + "evidence/CHECKS.json"], "the branch changes only the scope's paths and the one permitted entry of FREEZE-CHANGES.json"),
    ("REQ-022", 2): (M, [S + "evidence/CHECKS.json"], "nothing under ontokin/, tools/, tests/, examples/ or pyproject.toml changes; no task, assembly, model or stage work"),
    ("REQ-022", 3): (M, [S + "REPORT.md"], "the breakdown's errors and M01 are reported; nothing is repaired here"),
    ("REQ-023", 1): (N, [S + "DECISION.md"], "no miss: the 60 attempts ran and the review accepted within the box; the decision record still names each unmet line and the spent variants"),
    ("REQ-023", 2): (N, [S + "DECISION.md"], "no miss: the 60 attempts ran and the review accepted within the box; the decision record still names each unmet line and the spent variants"),
    ("REQ-023", 3): (N, [S + "DECISION.md"], "no miss: the 60 attempts ran and the review accepted within the box; the decision record still names each unmet line and the spent variants"),
    ("REQ-023", 4): (M, [S + "DECISION.md", S + "OWNER-DECISIONS.md"], "no further measured or practice attempt and no further working day was used; the follow-up awaits the owner"),
    ("REQ-024", 1): (M, [S + "evidence/CHECKS.json"], "the routine driver, the documentation verifier, the workflow check, the focused tests (29, 3 and 12, none skipped), the freeze and admission checks"),
    ("REQ-024", 2): (M, [S + "evidence/CHECKS.json"], "compared by test ID and reason with the run of main's code (C284's driver at af00d6ce): the same two failures and three skips, nothing new; the documents step's one failure is main's head's own. Neither failure appeared only on the upgraded Mac, so no run of main there was needed"),
    ("REQ-024", 3): (M, [S + "evidence/NOTICES.json", S + "evidence/LEDGER.json", S + "MEASURED-ATTEMPTS.md"], "no check, build or test ran between 22:19:43Z and 22:48:53Z"),
    ("REQ-024", 4): (X, [S + "evidence/NOTICES.json", S + "evidence/CHECKS.json"], "the measured run's notice is recorded; the review (about 14 minutes) started at 22:56:14Z with no notice to the owner; the checks' notice is in CHECKS.json"),
    ("REQ-025", 1): (M, [S + "INTEGRATION.json"], "lease c3247d5d; PR321 merged at a2666e4a against the head a7b8524c; read back; the resulting main's checks: main's known TRD link only"),
    ("REQ-025", 2): (N, [T + "task.json", S + "INTEGRATION.json", T + "SESSION.md"], "the branches and the four worktrees are resolved; at the closing commit 918a9517 task.json did not agree with the acceptance (done beside 26 requirements not_done, which the workflow check refused) and the learning closeout was not yet applied: both hold from the records commit eeff0725 on (disposition updated), and the correction commit after it restores the opening check's failed result"),
    ("REQ-025", 3): (M, [T + "SESSION.md"], ""),
    ("REQ-026", 1): (M, [T + "PLAN.md", S + "EFFORT.md"], "no phase exceeded its estimate materially except the wait for the owner, which the owner chose"),
    ("REQ-026", 2): (M, [S + "REQUIREMENTS-AUDIT.md"], ""),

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
        missing = [x for x in records if not (ROOT / x).exists()]
        if missing and verdict != P:
            findings.append(f"{key[0]} line {key[1]}: record missing: {missing}")
        rows.append((key, r["text"], r["task"], verdict, records, note))
    counts = {v: sum(1 for x in rows if x[3] == v) for v in (M, N, X, P)}
    if "--check" not in sys.argv:
        out = ["# C285 requirements audit", "",
               "TASK-023; DEC-020. Each acceptance line of the requirements document, as the requirements map "
               "([REQUIREMENTS-MAP.json](REQUIREMENTS-MAP.json)) lists it, with its verdict and the record that shows it. "
               "Written by `records/audit.py`; `pending` marks a line whose task (named in the note) had not run when "
               "the audit was written, and the closing records replace it.", "",
               f"Lines: {len(rows)}. Met: {counts[M]}. Met, with a note: {counts[N]}. Not met: {counts[X]}. Pending: {counts[P]}.", ""]
        current = None
        for (req, line), text, task, verdict, records, note in rows:
            if req != current:
                out += ["", f"## {req}", "", "| Line | Acceptance | Task | Verdict | Record | Note |", "| ---: | --- | --- | --- | --- | --- |"]
                current = req
            recs = ", ".join(f"`{x.replace(S, '')}`" for x in records)
            cell = lambda s: s.replace("|", "\\|").replace("\n", " ")
            out.append(f"| {line} | {cell(text)} | {task} | {verdict} | {recs} | {cell(note)} |")
        (SCOPE / "REQUIREMENTS-AUDIT.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print(json.dumps({"lines": len(rows), "counts": counts, "findings": findings}, indent=1))
    return 1 if findings else 0


if __name__ == "__main__":
    raise SystemExit(main())
