# C280 independent review: the second reading

The second reading of REQ-034 ("the changed parts are reviewed again"), by the same reviewer as
[REVIEW.md](REVIEW.md): a fresh-context Claude Code subagent, model Opus 5.5 (`claude-opus-5-5`), which
wrote no file of the candidate. Written on 2026-12-02 (America/Denver) on `f5d492aa`, on the branch
`work/c280-review-2` started there. This file is the only change.

## Result

**Accepted.** M1 is closed as asked, FIRST-SHELL-DECISION.md meets REQ-035's lines for a failed gate and
a second failure of shape control, and the dispositions of A1 to A11 are acceptable. Six new findings,
all **advisory** (N1 to N6). None changes a verdict or the gate's result. Two of the reviewer's own
requirement verdicts in REVIEW.md are corrected below (REQ-008, REQ-029).

## What was read and checked

- `git diff --stat d0493d51 f5d492aa -- ontokin tools tests examples`: empty. No product file changed
  after the reviewed candidate.
- Unchanged from `d0493d51` to `f5d492aa` (empty `git diff`): `evidence/SHELL-CHECKS.json`,
  `evidence/judged-bundle.json`, `checks/shell_declaration.py`, `checks/judged_checks.py`, `RUBRIC.md`.
  `docs/workflow/tasks/C280/REQUIREMENTS.md` gains one dated entry and changes no row or tolerance.
  `REVIEW.md`, `REVIEW-RESULTS.json` and `VIEW-NOTES.md` are byte-identical to the reviewer's commits.
- Read in full: `FIRST-SHELL-DECISION.md`, `evidence/review-checkpoint/RESPONSE.md`, the addendum of
  `evidence/VISUAL-ASSESSMENT.md`, the dated addition under "### Gate" in `READINESS.md`, the new last
  entry of `REQUIREMENTS.md`, `REPORT.md`, `REQUIREMENTS-AUDIT.md`, `evidence/CHECKS.json`,
  `checks/write_checks.py`, `evidence/REGENERATE.json` and `regenerate.py`.

## 1. FIRST-SHELL-DECISION.md

**M1 is closed.** The record states one outcome, "The shell gate fails. The failed kind is shape
control", with the defect that can be observed (B2, 13.07 mm against 20 mm at both arches, at the three
revisions after the correction). No row, tolerance, declaration, script or judged revision changed (above).

**REQ-035's acceptance lines for a fail and a second shape-control failure:**

| Line | Met? | Where |
| --- | --- | --- |
| A dated record with exactly one of the three outcomes, and each of the six checks with its verdict and evidence | yes | "Result"; "The six checks" (the Director's and the reviewer's verdicts, equal) |
| The failed kind and the defect that can still be observed | yes | "Result"; "The defect that can be observed, and its cause" |
| A specific bounded correction or a smaller demonstration as the recommendation; no detailing | yes | the options table recommends placing the arch's first and last sections by an expression of the tire radius and `arch_minimum_clearance`, with B2 checked over crown clearances from 20 mm up; "No detailing starts" |
| Shape control again: the concrete constraint with its evidence, and the choice between a smaller shape, a limited representation change and an optional backend | yes | the formula `0.951 (R + c) − R`, which reproduces the measured 27.33 and 13.07 mm; the statement that the constraint is in the prepared components' construction, not in the representation, with its reason; all three alternatives set out with whether the evidence indicates them |
| No further session to repeat the same attempts | yes | "No further session runs to repeat the same attempts" |
| What follows is the owner's selection; STATUS, CURRENT and the report say what is not reached | in part | the decision and REPORT.md's limits say it; STATUS and CURRENT fall due at closing (open) |

The reviewer checked the formula's arithmetic (0.951 × 315.95 − 315.95 = −15.5 mm; 41.6 mm at C279's
60 mm) and that the arch's angles are C279's (`ARCH_ANGLES = (-72, -45, 0, 45, 72)` in both generators).
The decision's account of the review is accurate except one detail (N3), and its status lines wait for this
reading (N6).

## 2. RESPONSE.md, the dispositions of A1 to A11

| Finding | Judgment |
| --- | --- |
| A1 | Accepted. `judged_views.py`, `unreal/run_import.py` and `unreal/import_shell.py` first appear in `ea56e8f0`; `git diff e1a5dcc7 ea56e8f0 -- ontokin tools tests examples` is empty; `judged_checks.py` imports only `configurations` and `shell_declaration`. Stated in REPORT.md |
| A2 | Accepted: the new dated entry says the region assignment moved with the source |
| A3, A5, A6, A7, A11 | Accepted: the addendum corrects or completes each and changes no verdict; its text agrees with VIEW-NOTES.md |
| A4 | Accepted: deferred to a later scope; no row added after judgment |
| A8 | Accepted: the dated addition under "### Gate" states the 45 and 60 mm limit and the 37.3 mm threshold |
| A9 | Accepted: REPORT.md states the limit; the script keeps its bytes |
| A10 | **Not as stated** (N2): RESPONSE.md says that `docs/workflow/tasks/C280/task.json` notes the path; it does not mention `review-checkpoint` and is unchanged since `d0493d51` |

## 3. The dated additions

- **VISUAL-ASSESSMENT.md, addendum.** Accurate against the reviewer's notes: the ring narrowing to about
  13 mm at the legs; the hood line as a reflection of the cabin, the earlier reading withdrawn; the double
  line behind `front-arch-0` as the declared transition (its tilt rises to about 20° and falls to 0°, half
  within the last 40 mm); the Unreal observations with their cause unestablished; the contour on the rear
  greenhouse side. The original text is kept.
- **READINESS.md, "### Gate".** Marked as added after the review; correct.
- **REQUIREMENTS.md, last entry.** Correct; the rows and tolerances are unchanged.

## 4. REPORT.md, REQUIREMENTS-AUDIT.md and CHECKS.json against the files

**CHECKS.json.** Re-run independently with the reviewer's own parser
(`OntoKin-local/c280/review/compare_tests.py`, result `compare_tests.json`), from the two driver
directories:

- the unit logs' SHA-256 equal the record (`f224e170…` at `a10185f5`, `15e5f7a0…` at `09aefcc7`);
- `git diff 09aefcc7 423be7ac -- ontokin tools tests examples` is empty, and so are `c7ee3aee..a10185f5`
  and `a10185f5..d0493d51` for the same paths;
- the candidate ran 5,345 tests (5,341 ok, 1 FAIL, 3 skipped) and main's run 5,314 (5,310 ok, 1 FAIL,
  3 skipped);
- the same failing test, `test_force_contract.ForceContractReviewTests.test_original_corpus_and_author_remain_byte_identical`,
  shows the same assertion text in both logs;
- the same three skips in `test_static_tray_readback_v01`, with the same reason;
- no regression, no removed test, 31 added tests in the three named modules, all ok;
- the driver's other 29 steps passed.

The record's result, "passed (known baseline only); nothing new or worsened", is confirmed.

**REQUIREMENTS-AUDIT.md.** Read against the files; the reviewer agrees with every verdict, and corrects
two of its own:

- **REQ-008: not met as written** for one line, as the audit says. The acceptance line requires each base
  reader to refuse a 0.4 document, and the base GLB checker does not refuse it (it reads no contract and
  computes no surface). REVIEW.md's "met" read the intent, not the line. The owner closes it.
- **REQ-029: not met**, as the audit says. The line "on each of these revisions … the shape rows … pass" is
  not met at three revisions (B2). REVIEW.md's "met" missed that line.

The reviewer's unmet requirements are therefore REQ-008 (one line, as written), REQ-014, REQ-019 and
REQ-029. The audit's form has one defect (N4) and shares a figure with the report (N5).

**REPORT.md.** It agrees with the evidence files, except N1 and N5. Its account of what the host supplied
and what the model did, its limits, its measures beside C279's, its failures list and its checks agree
with SESSIONS.json, MEASURES.json, SHELL-CHECKS.json and CHECKS.json.

## New findings (all advisory)

- **N1** `evidence/REGENERATE.json` (its `note` and `views_byte_identical.highlight: false`), `regenerate.py`,
  `REPORT.md` ("the highlight-line image is not") and `REQUIREMENTS-AUDIT.md` REQ-038 ("the highlight
  image not byte-identical"). The highlight image **is** byte-identical. The produced hash is
  `sha256:7154bd9a…f2de`, and the manifest's expected hash is `7154bd9a…f2de`, the same digest without the
  prefix. `regenerate.py` compares the two strings as they are, so the prefix alone makes it `false`. The
  reviewer's own re-render of the judged bundle also reproduced `7154bd9a…` byte for byte (REVIEW.md, run
  8). **To close:** correct the statement in REPORT.md and the audit, and add a dated note beside the
  evidence file (or normalise the prefix in a later run); the result is a pass, not a difference.
- **N2** `evidence/review-checkpoint/RESPONSE.md`, A10. The disposition cites a note in `task.json` that
  does not exist. **To close:** add the note to the task record, or correct the disposition.
- **N3** `FIRST-SHELL-DECISION.md`, "The independent review": "rebuilt the judged and the corrected
  revisions twice". The judged revision was built twice and the corrected once (REVIEW.md). **To close:**
  correct the sentence.
- **N4** `REQUIREMENTS-AUDIT.md`, row 014. A stray `|` after "Otherwise:" gives the row four cells in a
  three-column table, so the text after it is lost when the table renders. **To close:** remove the
  separator.
- **N5** `REPORT.md`, "Measures" ("The bound per region: cabin 0.673 mm …"), and `REQUIREMENTS-AUDIT.md`,
  REQ-027 ("bounds 0.673 to 0.923 mm by region"). 0.673 mm is the cabin's bound at the constructed
  revision. At the judged revision it is 0.7349 mm (DEVIATION-BOUNDS.json, `height`; the reviewer's run 4).
  **To close:** name the revision, or give the judged revision's values (cabin 0.735, rear body 0.826,
  front body 0.923 mm).
- **N6** `FIRST-SHELL-DECISION.md`, the status line ("final when the reviewer's second reading … accepts")
  and "The second reading. Pending". **To close:** record this reading's result and commit. REQ-035's
  line for STATUS and CURRENT stays open until the closing records.
