# C280: the author's response to the independent review

Written on 2026-12-02 (America/Denver) by the scope's Director, after the review
[REVIEW.md](REVIEW.md) (`77b5126d`), merged into `work/c280-shell-correction` at `793546fe`. Each finding
with its disposition. No row, tolerance, expectation, source or judged revision changes for any of them.

| Finding | Disposition |
| --- | --- |
| **M1** (mandatory): B2 fails at the judged revision; record the gate as failed, kind shape control, with the constraint as REQ-035's report | **Closed by the record.** [FIRST-SHELL-DECISION.md](../../FIRST-SHELL-DECISION.md) states the shell gate's failure, kind shape control, the defect (13.07 mm against 20 mm at both arches), the constraint (the arch's legs at ±0.951 of the arch radius, `0.951 (R + c) − R`, no source relationship to `arch_minimum_clearance`, the readiness gate tried 45 and 60 mm only), the choice that REQ-035 sets out, and a bounded correction as the recommendation. No row, tolerance or revision changes; a new candidate is the owner's decision |
| A1: SHELL-CHECKS.json says `tree_clean: false` at `e1a5dcc7` | Three of the scope's scripts were untracked while the checks ran: `checks/judged_views.py`, `unreal/run_import.py` and `unreal/import_shell.py`, all committed in `ea56e8f0` with the checks' records. None is used by `checks/judged_checks.py`, and no product file (`ontokin`, `tools`, `tests`, `examples`) differs between `e1a5dcc7` and `ea56e8f0`. The review's clean rebuild at `d0493d51` reproduces every hash. Stated in [REPORT.md](../../REPORT.md); the evidence file keeps its bytes |
| A2: the regions changed with the source | A dated entry of `docs/workflow/tasks/C280/REQUIREMENTS.md` now says it plainly: `rear-arch-1` moved from the rear window to the deck when the first exploratory fractions failed O2; the rows did not change |
| A3: the ring is not "thin and even" at 30 mm | Corrected in the addendum of [VISUAL-ASSESSMENT.md](../VISUAL-ASSESSMENT.md); the text above it stays as committed |
| A4: no E2 rows for the hood's and the deck's level runs | Accepted for a later scope; the review's supplementary probes of both pass (REVIEW.md, run 2). No row is added after judgment |
| A5: the double line behind `front-arch-0` | Recorded in the addendum as the declared transition into the level hood, a visible feature, not a crease |
| A6: the hood line is a reflection of the cabin | Adopted in the addendum; the author's reading is withdrawn. REQ-032's line is met by the cause that the review established |
| A7: Unreal's streaks, banding and dark wheels | Described in the addendum, cause not established; the destination checks are unaffected |
| A8: the gate covered 45 and 60 mm only | Stated in [READINESS.md](../../READINESS.md) at the gate's result, as a dated addition |
| A9: `judged_checks.py` uses the front closure gap for both | Correct here, since both components declare 0.25 mm; recorded in REPORT.md as a limit of the script. The script keeps its bytes, because the judged results were made with it |
| A10: the plan names `evidence/review/` | The review is in `evidence/review-checkpoint/`, C279's name; the task record (`docs/workflow/tasks/C280/task.json`) notes the path. The approved plan's text is not edited |
| A11: a small contour on the rear greenhouse side | Recorded in the addendum, cause not established |

**Requirement verdicts.** The audit ([REQUIREMENTS-AUDIT.md](../../REQUIREMENTS-AUDIT.md)) takes the
review's REQ-014 (not met: B2 is an existing tolerance row) and REQ-032 (met: the hood line's cause is
established). On REQ-008 the review finds "met"; the audit keeps "not met as written" for the base GLB
checker's line, which the owner closes.

The changed parts are shown to the same reviewer for a second reading (REQ-034).

**Added after the second reading (2026-12-02).** [REVIEW-2.md](REVIEW-2.md) (`41d384c9`) accepts the changed records. Its six advisory findings, N1 to N6, are corrected in the records they name; no verdict, row, tolerance or judged revision changes.
