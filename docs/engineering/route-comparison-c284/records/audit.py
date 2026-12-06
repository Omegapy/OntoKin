"""Write REQUIREMENTS-AUDIT.md from the requirements map and the verdicts below (C284, TASK-029; DEC-020).

    .venv/bin/python -I -B docs/engineering/route-comparison-c284/records/audit.py [--check]

Each acceptance line of REQUIREMENTS-MAP.json gets a verdict from VERDICTS: ``met``, ``met, with a note``, ``not met``
or ``pending`` (a line whose task has not run when the audit is written), with the record that shows it. A line
without a verdict, a verdict without a line, or a named record that does not exist is a finding, and ``--check``
exits 1 on one; ``pending`` lines are counted and listed apart.
"""
from __future__ import annotations

import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
SCOPE = HERE.parent
ROOT = SCOPE.parents[2]
S = "docs/engineering/route-comparison-c284/"

M, N, X, P = "met", "met, with a note", "not met", "pending"
# (requirement, line) -> (verdict, the records that show it, note)
VERDICTS = {
    ("REQ-001", 1): (M, ["docs/workflow/tasks/C284/task.json"], "execution_mode local, base 6baa9228 with its ls-remote observation, TRD-20261205-8DCFA7C1 revision and SHA-256"),
    ("REQ-001", 2): (M, [S + "OPENING.md"], ""),
    ("REQ-001", 3): (M, [S + "OPENING.md", S + "OWNER-DECISIONS.md"], ""),
    ("REQ-002", 1): (M, ["docs/workflow/tasks/C284/PLAN.md", "docs/workflow/tasks/C284/task.json"], "task.json time_tallies: the definition, the phase estimates in hours and the days used"),
    ("REQ-002", 2): (N, [S + "DECISION.md"], "the box was not exhausted: the review accepted on the first working day of four (DECISION.md)"),
    ("REQ-003", 1): (M, [S + "evidence/BASELINE.json", S + "evidence/PRESERVATION.json"], "51 paths identical at the base, the first freeze's revision and the candidate"),
    ("REQ-003", 2): (M, [S + "REUSE.md"], ""),
    ("REQ-003", 3): (M, [S + "PROTOCOL.md", S + "ADMISSION.json"], "C284-CMP-PROTOCOL-1, C284-FREEZE-2, C284-ADMISSION-2"),
    ("REQ-004", 1): (M, [S + "evidence/BASELINE.json", S + "evidence/PRESERVATION.json"], "N015; REGENERATE.json byte-identical to the baseline run's"),
    ("REQ-004", 2): (M, [S + "MANIFEST.json", S + "FAMILIARITY.md"], ""),
    ("REQ-005", 1): (M, [S + "SELECTION.md"], ""),
    ("REQ-005", 2): (M, [S + "FAMILIARITY.md"], ""),
    ("REQ-005", 3): (M, [S + "SELECTION.md"], ""),
    ("REQ-005", 4): (M, [S + "SELECTION.md", S + "evidence/ORDER.json"], ""),
    ("REQ-006", 1): (M, [S + "MANIFEST.json"], ""),
    ("REQ-006", 2): (M, [S + "MODEL-ATTEMPTS.md", S + "evidence/ORDER.json"], ""),
    ("REQ-006", 3): (M, [S + "evidence/RESERVATION.json"], "the scored variants' scripted references (TASK-018) and their second run in N009, both without a model, are the permitted executions"),
    ("REQ-006", 4): (M, [S + "REPAIRS.md", S + "MANIFEST.json"], "R001 to R006 each name their cause; none was caused by a scored variant's reference"),
    ("REQ-007", 1): (M, [S + "MANIFEST.json"], "kinds_table"),
    ("REQ-007", 2): (M, [S + "assemblies"], ""),
    ("REQ-007", 3): (M, [S + "assemblies"], ""),
    ("REQ-007", 4): (M, [S + "assemblies", S + "PROTOCOL.md"], ""),
    ("REQ-007", 5): (M, [S + "MANIFEST.json", S + "OWNER-DECISIONS.md"], "no kind changed since the variants were fixed (evidence/ORDER.json: the manifest unchanged since 6f47e257)"),
    ("REQ-008", 1): (M, [S + "assemblies", S + "MANIFEST.json"], ""),
    ("REQ-008", 2): (M, [S + "assemblies"], ""),
    ("REQ-008", 3): (M, [S + "evidence/SCORER-TESTS.json"], ""),
    ("REQ-009", 1): (M, [S + "assemblies"], ""),
    ("REQ-009", 2): (M, [S + "evidence/START-STATES.json"], ""),
    ("REQ-009", 3): (M, [S + "REFERENCE-COMPARISON.md"], "and evidence/WORKED-SOLUTIONS.json"),
    ("REQ-009", 4): (M, [S + "evidence/review/REVIEW.md", S + "evidence/review/REVIEW-2.md"], ""),
    ("REQ-010", 1): (M, [S + "MANIFEST.json"], ""),
    ("REQ-010", 2): (M, [S + "PROTOCOL.md", S + "evidence/MANIFEST-CHECK.json"], ""),
    ("REQ-010", 3): (M, [S + "REFERENCE-COMPARISON.md"], ""),
    ("REQ-010", 4): (N, [S + "evidence/review/REVIEW.md", S + "evidence/review/REVIEW-2.md"], "the OntoKin route's help topics give the car's examples (F7), stated in REPORT.md's limits"),
    ("REQ-011", 1): (M, [S + "evidence/BOUNDARY.json"], ""),
    ("REQ-011", 2): (M, [S + "runner", S + "PROTOCOL.md"], ""),
    ("REQ-011", 3): (M, [S + "RECEIVED.md"], ""),
    ("REQ-011", 4): (M, [S + "RECEIVED.md", S + "ADMISSION.json"], ""),
    ("REQ-012", 1): (M, [S + "APPLICABILITY.md"], ""),
    ("REQ-012", 2): (M, [S + "assemblies"], ""),
    ("REQ-012", 3): (M, [S + "scorer"], ""),
    ("REQ-012", 4): (M, [S + "PROTOCOL.md"], "no verdict is visual"),
    ("REQ-012", 5): (M, [S + "scorer"], "checks/glb_reader.py, tested with wrong artifacts in scorer/test_scorer.py"),
    ("REQ-013", 1): (M, [S + "evidence/SCORER-TESTS.json"], ""),
    ("REQ-013", 2): (M, [S + "evidence/SCORER-TESTS.json"], ""),
    ("REQ-013", 3): (M, [S + "evidence/ORDER.json"], ""),
    ("REQ-013", 4): (M, [S + "evidence/SCORER-TESTS.json"], "and evidence/RESERVATION.json"),
    ("REQ-014", 1): (M, [S + "evidence/FREEZE-CHECK.json", S + "FREEZE-CHANGES.json"], ""),
    ("REQ-014", 2): (M, [S + "REPORT.md"], "no change of the scorer after a practice attempt was scored, so no earlier verdicts to keep"),
    ("REQ-014", 3): (M, [S + "FREEZE.json", S + "ADMISSION.json"], ""),
    ("REQ-014", 4): (M, [S + "OPENING.md"], ""),
    ("REQ-015", 1): (M, [S + "evidence/REFERENCES.json"], "the measures of REQ-016 in evidence/MEASURES.json"),
    ("REQ-015", 2): (M, [S + "evidence/REFERENCES.json", S + "REPAIRS.md"], "no reference failed"),
    ("REQ-015", 3): (M, [S + "evidence/BOUNDARY.json"], ""),
    ("REQ-016", 1): (M, [S + "evidence/MEASURES.json"], ""),
    ("REQ-016", 2): (M, [S + "evidence/MEASURES.json"], ""),
    ("REQ-016", 3): (M, [S + "evidence/MEASURES.json"], "98,870 operations and 193,140 triangles"),
    ("REQ-016", 4): (M, [S + "evidence/PRESERVATION.json"], "nothing under ontokin/ changed"),
    ("REQ-017", 1): (N, [S + "EFFORT.md", S + "evidence/EFFORT.json"], "each entry was written when its work ended, but several times were written ahead of the clock or estimated: E001-E006, E035, E036 and E037 were corrected from the session record and Git, each correction kept in corrected_from; E030-E034 carry minute-precision times without a note of how they were taken (the separate reviewer's finding F3)"),
    ("REQ-017", 2): (M, [S + "EFFORT.md"], ""),
    ("REQ-017", 3): (N, [S + "EFFORT.md"], "no preparation was abandoned; the probe's discarded scratch code is E005. The 20 practice attempts share one entry (E030), and each attempt's usage is in evidence/ATTEMPTS.json"),
    ("REQ-017", 4): (M, [S + "REPORT.md"], ""),
    ("REQ-018", 1): (M, [S + "REPAIRS.md"], ""),
    ("REQ-018", 2): (M, [S + "REPORT.md"], ""),
    ("REQ-018", 3): (M, [S + "evidence/review/REVIEW.md", S + "evidence/review/REVIEW-2.md"], ""),
    ("REQ-019", 1): (M, [S + "OWNER-DECISIONS.md", S + "MODEL-ATTEMPTS.md"], ""),
    ("REQ-019", 2): (M, [S + "MODEL-ATTEMPTS.md"], ""),
    ("REQ-019", 3): (M, [S + "evidence/LEDGER.json"], ""),
    ("REQ-019", 4): (M, [S + "evidence/LEDGER.json"], ""),
    ("REQ-020", 1): (M, [S + "evidence/ORDER.json", S + "ACCOUNT.md"], ""),
    ("REQ-020", 2): (M, [S + "ACCOUNT.md"], ""),
    ("REQ-020", 3): (M, [S + "ACCOUNT.md", S + "evidence/ATTEMPTS.json"], ""),
    ("REQ-020", 4): (M, [S + "ACCOUNT.md"], "no attempt failed, was interrupted or reached a ceiling"),
    ("REQ-020", 5): (N, [S + "ACCOUNT.md", S + "REPORT.md"], "met after repair R006: the practice analysis had stated the rule's judgements; DECISION-RULE.md section 10 uses the practice figures for the pilot's precision only (evidence/CLAIM-SEARCH.json)"),
    ("REQ-021", 1): (M, [S + "WORKLOAD.md"], ""),
    ("REQ-021", 2): (M, [S + "PILOT-PLAN.json"], ""),
    ("REQ-021", 3): (M, [S + "PILOT-PLAN.json", S + "DECISION-RULE.md"], ""),
    ("REQ-022", 1): (M, [S + "DECISION-RULE.md"], ""),
    ("REQ-022", 2): (M, [S + "DECISION-RULE.md"], ""),
    ("REQ-022", 3): (M, [S + "DECISION-RULE.md"], ""),
    ("REQ-022", 4): (M, [S + "DECISION-RULE.md"], ""),
    ("REQ-022", 5): (M, [S + "evidence/ORDER.json"], ""),
    ("REQ-022", 6): (M, [S + "OWNER-DECISIONS.md"], "04:30:18Z, before the freeze"),
    ("REQ-023", 1): (M, [S + "ANALYSIS-SPEC.md"], ""),
    ("REQ-023", 2): (M, [S + "ANALYSIS-SPEC.md"], ""),
    ("REQ-023", 3): (M, [S + "evidence/ANALYSIS-PRACTICE.json"], "written again after R006, before the second freeze"),
    ("REQ-024", 1): (M, [S + "FREEZE.json"], "C284-FREEZE-2"),
    ("REQ-024", 2): (M, [S + "evidence/FREEZE-CHECK.json"], ""),
    ("REQ-024", 3): (M, [S + "runner"], "runner/test_run_attempt.py"),
    ("REQ-024", 4): (M, [S + "evidence/BLENDER-IDENTITY.json"], ""),
    ("REQ-025", 1): (M, [S + "ADMISSION.json"], "the acceptance entered by 986257d3, which changes nothing else"),
    ("REQ-025", 2): (M, [S + "ADMISSION.json"], ""),
    ("REQ-025", 3): (M, [S + "ADMISSION.json"], ""),
    ("REQ-026", 1): (M, [S + "evidence/review/REVIEW.md", S + "evidence/review/REVIEW-2.md"], ""),
    ("REQ-026", 2): (M, [S + "evidence/review/REVIEW.md", S + "evidence/review/REVIEW-2.md"], ""),
    ("REQ-026", 3): (N, [S + "evidence/review/REVIEW.md", S + "evidence/review/REVIEW-2.md"], "no difference to report: the reviewer's two attempts on WB-P5 ended as the preparation's P09 and P10"),
    ("REQ-026", 4): (N, [S + "evidence/review/REVIEW.md", S + "evidence/review/REVIEW-2.md", S + "evidence/RESERVATION.json"], "the boundary test's use of one reserved declaration as a target is disclosed (F5)"),
    ("REQ-026", 5): (M, [S + "evidence/review/REVIEW.md", S + "evidence/review/REVIEW-2.md"], ""),
    ("REQ-026", 6): (N, [S + "evidence/review/REVIEW.md", S + "evidence/review/REVIEW-2.md", S + "evidence/review/RESPONSE.md"], "the one mandatory finding, F1, was corrected and read again"),
    ("REQ-027", 1): (M, [S + "DECISION.md"], ""),
    ("REQ-027", 2): (M, [S + "DECISION.md"], ""),
    ("REQ-027", 3): (P, ["STATUS.md", "docs/workflow/CURRENT.json", S + "REPORT.md"], "TASK-033"),
    ("REQ-028", 1): (N, [S + "DECISION.md"], "no miss: the result is committed and preserved, and no requirement is unmet"),
    ("REQ-028", 2): (M, [S + "REPORT.md"], "both assemblies were prepared on both routes, so there is nothing to report under this line; DECISION.md (TASK-031) restates it"),
    ("REQ-028", 3): (N, [S + "DECISION.md", S + "OWNER-DECISIONS.md"], "no miss; the eight remaining practice attempts are not used, and none is planned"),
    ("REQ-029", 1): (M, [S + "REPAIRS.md"], "no product change: nothing under ontokin/ changed"),
    ("REQ-029", 2): (M, [S + "evidence/PRESERVATION.json"], ""),
    ("REQ-029", 3): (M, [S + "evidence/PRESERVATION.json"], "dependencies = []; no expectation, tolerance or frozen evidence changed to pass a test"),
    ("REQ-029", 4): (M, [S + "REPAIRS.md", S + "FREEZE.json"], "no change of the interface; the served hash is frozen"),
    ("REQ-030", 1): (M, [S + "evidence/CHECKS.json"], ""),
    ("REQ-030", 2): (M, [S + "evidence/CHECKS.json"], ""),
    ("REQ-030", 3): (M, [S + "evidence/CHECKS.json"], ""),
    ("REQ-030", 4): (N, [S + "evidence/NOTICES.json"], "one miss: C283's regeneration at the base (N000) started without its notice, found and reported at 02:38Z; every later run was announced first"),
    ("REQ-031", 1): (P, [S + "INTEGRATION.json"], "TASK-032"),
    ("REQ-031", 2): (M, [S + "evidence/OUTPUTS.json"], ""),
    ("REQ-031", 3): (M, [S + "evidence/ARCHIVE.json"], ""),
    ("REQ-032", 1): (M, [S + "REPORT.md", S + "evidence/CLAIM-SEARCH.json"], ""),
    ("REQ-032", 2): (P, [S + "ADMISSION.json", S + "evidence/RESERVATION.json"], "TASK-033; at the report: no measured attempt, and the admission says the pilot has not started"),
    ("REQ-032", 3): (P, [S + "DECISION.md"], "TASK-033"),
    ("REQ-033", 1): (M, [S + "REPORT.md", "docs/workflow/tasks/C284/PLAN.md"], "no phase exceeded its estimate materially"),
    ("REQ-033", 2): (M, [S + "REPORT.md"], ""),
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
        out = ["# C284 requirements audit", "",
               "TASK-029; DEC-020. Each acceptance line of TRD-20261205-8DCFA7C1 revision 2, as the requirements map "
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
