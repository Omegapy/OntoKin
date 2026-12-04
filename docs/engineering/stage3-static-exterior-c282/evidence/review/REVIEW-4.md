# C282 independent review, fourth reading: R4's answers and the required checks

The fourth record of REQ-034 (TASK-042), written on 2026-12-04 (America/Denver), after the Director's answers in
[RESPONSE-3.md](RESPONSE-3.md). Earlier readings: [REVIEW.md](REVIEW.md), [REVIEW-2.md](REVIEW-2.md),
[REVIEW-3.md](REVIEW-3.md). Results in machine form: [REVIEW-4-RESULTS.json](REVIEW-4-RESULTS.json).

## Reviewer, commit and what was read

- **Reviewer.** The same fresh-context Claude Code subagent (model Claude Opus 5.5, `claude-opus-5-5`), in
  `OntoKin-worktrees/c282-review` on `work/c282-review`, fast-forwarded from `25810cad` to the inspected commit. It
  wrote only this file and REVIEW-4-RESULTS.json.
- **Inspected commit.** `4c4b0a6423d2867bee6cb967438f398ee767bd9c` (branch `work/c282-static-exterior`). Since the
  third reading: `0b5e0cec` (CHECKS.json and the report's checks section), `a2ea3e9a` (the merge of REVIEW-3),
  `35bcc4a1` (the answers to R4, A12 and A13) and `4c4b0a64` (the result table reads the last numbered reading).
- **Read against the files.** RESPONSE-3.md; [DECISION.md](../../DECISION.md) (the review bullet and row, the
  repairs' last paragraph, blocker 2, the unmet requirements, "What follows"); REPORT.md's opening paragraph and
  "Checks of the candidate"; the audit's REQ-035 line; [CHECKS.json](../CHECKS.json) against the driver records it
  cites (`summary.json` and `logs/` of `OntoKin-local/c282/checks/driver-30c1c378`, `driver-645a5c79`,
  `driver-645a5c79-b` and `OntoKin-local/c281/checks/driver-0f2731c1`, the logs of
  `OntoKin-local/c282/checks/other-ee2e32b3/`) and `checks/write_checks.py`; `checks/result_table.py` with the
  checks and Review rows; SLOT-VISIBILITY.json for blocker 2.

## What the reviewer ran

| # | Command (from the worktree root, `.venv/bin/python`) | Result |
| --- | --- | --- |
| 1 | `-B …/checks/write_checks.py --candidate <OntoKin-local>/c282/checks/driver-30c1c378 --main <OntoKin-local>/c281/checks/driver-0f2731c1 --other <OntoKin-local>/c282/checks/other-ee2e32b3/other.json --rerun <OntoKin-local>/c282/checks/driver-645a5c79-b` (it writes `evidence/CHECKS.json` in place) | `evidence/CHECKS.json` byte-identical to the commit (`git status` clean afterwards; a copy is in `OntoKin-local/c282/review/checks4/`). Known 4, new 2 (the pair cases, first run), regressions 0, added 58, removed 0, first-run new step `documents`; tests 5,403 against 5,345 |
| 2 | `shasum -a 256` of the three unit logs and the eight logs of `other-ee2e32b3/` | each equals the digest CHECKS.json records |
| 3 | `-B …/checks/result_table.py` | RESULTS.md and RESULTS.json byte-identical to the commit; the checks row **pass**; the Review row reads REVIEW-3-RESULTS.json (before this record) |
| 4 | `tools/chat_workflow.py check` | passed (26 tasks) |
| 5 | `docs/maintenance/reorganization-2026-10-17/verify_reorganization.py` | **failed**, on one link, in the reviewer's own REVIEW-3.md (finding A14) |

## R4: closed

| Part | Answer | Reviewer |
| --- | --- | --- |
| (a) CHECKS.json did not exist | committed at `0b5e0cec`; the result table's checks row passes; REPORT.md's "Checks of the candidate" states the result | closed. CHECKS.json is supported by the driver records (below) |
| (b) STATUS, CURRENT and REPORT.md | REPORT.md now opens with the result and the next unmet gate; DECISION.md says STATUS and CURRENT state them in the closing records after the integration (PHASE-009) | closed. The statement is now a schedule, not a fact |
| (c) REQ-035 listed as unmet | removed from DECISION.md's table; the audit's REQ-035 line says a miss meets the requirement, lists what DECISION.md holds, and names its last line as due in the closing records | closed |
| (d) "three blockers" | "Two of the four blockers below come from it: the first (the floor slit) and the third (the enclosure's tessellation)" | closed |

**A12** closed: blocker 2 now matches SLOT-VISIBILITY.json's `control_fails` (paint: judged true, fresh false;
wheelbase: judged false, fresh true; replaced: false in both). **A13** closed: the audit's REQ-035 line names
DECISION.md and its contents.

DECISION.md's review bullet and row now name REVIEW-3.md, R4, RESPONSE-3.md and "the last reading (REVIEW-4.md)";
REVIEW-4.md is mentioned as text, not linked, which keeps the documentation verifier quiet until it exists.

## CHECKS.json against the driver records

- **The candidate's run** (`driver-30c1c378`, `--full`, started 07:29:57Z, 2,184 s): `failed`, exit 1; steps not
  passed `documents` and `unit-tests`; 5,403 tests, 5 skipped. The `documents` failure is the one link of
  `docs/workflow/tasks/C282/PLAN.md` to the plan tracker under `Implementation_Plans/` (its `documents.log`), as
  REPORT.md says.
- **Main's recorded run** (`driver-0f2731c1`, `--full`, 2026-12-03, 2,130 s): `failed` on `unit-tests` only; 5,345
  tests, 3 skipped. `git diff 0f2731c1 69b5bbfd -- ontokin tools tests examples` is empty (the writer computes it;
  `its_code_equals_main_at_69b5bbfd` true).
- **Known baseline**: one failure (`test_force_contract…test_original_corpus_and_author_remain_byte_identical`) and
  three skips (`test_static_tray_readback_v01`, "Retained exact Node/readback dependencies are unavailable"), the
  same IDs and reasons in both logs.
- **New in the first run**: the two `PairCases` tests of `test_authoring_mcp_cases_exterior`, skipped because the
  pinned Blender was not found beside the driver's isolated workspace. In the rerun's log both are `ok`.
- **The rerun** (`driver-645a5c79-b`, default profile, started 08:08:13Z, 2,299 s): `failed` on `unit-tests` (the
  known baseline only: 5,403 tests, 3 skipped, no new failure, error, skip or regression) and `documents`, whose log
  names exactly REPORT.md's two links to DECISION.md and evidence/CHECKS.json. The stopped first attempt
  (`driver-645a5c79`, started 08:07:25Z) has `status: running` and only a unit log, as "stopped after a minute" says.
- **The documents step resolved later**: "the documentation verifier at the decision", at `adb0e62c` with
  CHECKS.json in the working tree, `passed`; its log has `"failures": []`. At `adb0e62c` neither REVIEW-3.md nor
  anything linking to a missing file existed, so that result stands for its revision.
- **The other checks**: `check_authoring.py` 145 + 184 + 5 + 2 + 13 = 349 tests, none skipped; the scope's check
  tests (29, 1 skipped, the swatch test, then run with the visual profile: 1, none skipped); the session tools'
  12 tests; `chat_workflow.py check` passed at `645a5c79` and `adb0e62c`. Every cited log's SHA-256 matches.
- **The writer's rule** (`write_checks.py`): a step that is new in the first run is resolved only when the rerun
  passes it or a later `--other` entry names it in `resolves_step`, ran at a later revision and passed. That is how
  `documents` is resolved here, and `baseline.no_new_or_worsened_failure` is true accordingly. Its one-line change in
  `0b5e0cec` (the result text) changes no field but `baseline.result`'s wording.
- **REPORT.md's "Checks of the candidate"** agrees with all of this, including that the Agent/0.5 check does not
  apply and that the `--full` run had no notice of its own (finding 10).

## The result table

The checks row reads `baseline.no_new_or_worsened_failure` and each other check; the first documentation verifier's
`failed` is read as passing because its entry names `superseded_by` (advisory A15). The Review row reads the
highest-numbered `REVIEW-N-RESULTS.json` (2 to 5). With this record present (run, then restored), the Review row
reads REVIEW-4-RESULTS.json: `accepts` true and `open_mandatory_findings` empty, so it **passes**; Exterior
completeness and Geometry **fail**; the other areas and the checks row **pass**.

## Findings

No mandatory finding is open. R1 to R4 are closed.

**A14 (advisory, the reviewer's own record). REVIEW-3.md breaks the documentation verifier.** At `4c4b0a64` the
verifier fails on one local link: `evidence/review/REVIEW-3.md`, line 75, quotes DECISION.md's link to
`evidence/CHECKS.json`, which resolves inside `evidence/review/` and does not exist there. No author's record is at
fault, and CHECKS.json's results are for their own revisions. The documentation check is required before
integration, so the link must be fixed (for example by writing the quoted target as code, or pointing it at
`../CHECKS.json`) and the verifier run again. Under the rules of this reading the reviewer commits only REVIEW-4.md
and REVIEW-4-RESULTS.json, so the fix is left to the next commit that may touch REVIEW-3.md.

**A15 (advisory). The result table trusts `superseded_by`.** `checks/result_table.py` reads a check that names
`superseded_by` as passing without confirming that the named entry exists and passed. Here it does ("the
documentation verifier at the decision", passed).

**A16 (advisory). Audit lines dated before the checks.** REQUIREMENTS-AUDIT.md's REQ-038 line still says
"`evidence/CHECKS.json` is not yet written", and REQ-033's says the table's rows are pending until CHECKS.json and
REVIEW-RESULTS.json exist. Both are faithful to the audit's date, as REQ-035's was; they could be brought up to date as
REQ-034's and REQ-035's were.

**A17 (advisory). The count of failing areas after this reading.** DECISION.md says "Three of the eight areas do
not pass" and names Review as the third, pending the last reading. With this reading's acceptance the Review row
passes (the result table, above), so two areas fail: Exterior completeness and Geometry. The decision itself is
unchanged (the gate is not passed); the count and the Review bullet and row should be updated when the record is
finalized. REPORT.md's opening already names only those two areas and the non-car task.

## The eight areas now

| Area | Verdict |
| --- | --- |
| Exterior completeness | **fail** |
| Geometry | **fail** |
| Preservation | pass |
| Agent control | pass |
| Delivery | pass |
| Resources | pass |
| Evidence | pass |
| Review | pass |

**Accepts: true.** The records state the result faithfully, and none of the reviewer's mandatory findings is open.
This is not a pass of the stage: Exterior completeness and Geometry fail, the non-car task fails T2, and stage 3's
gate is not passed, as DECISION.md says. DECISION.md's statement that the Review area fails holds only until this
reading; with it, the review's acceptance condition is met.
