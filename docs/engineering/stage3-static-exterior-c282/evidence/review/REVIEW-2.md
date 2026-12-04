# C282 independent review, second reading: the answers to the findings

The second record of REQ-034 (TASK-042, last step), written on 2026-12-04 (America/Denver), after the Director's
answers in [RESPONSE.md](RESPONSE.md). The first reading is [REVIEW.md](REVIEW.md). Results in machine form:
[REVIEW-2-RESULTS.json](REVIEW-2-RESULTS.json).

## Reviewer, commit and what was read

- **Reviewer.** The same fresh-context Claude Code subagent as the first reading (model Claude Opus 5.5,
  `claude-opus-5-5`), in the same worktree (`OntoKin-worktrees/c282-review`, branch `work/c282-review`, its own
  `.venv`). It wrote only this file and REVIEW-2-RESULTS.json.
- **Inspected commit.** `561c918a86cbb13976d652188a6da70d73ed2e93` (branch `work/c282-static-exterior`), reached
  by a fast-forward from the review's commit `332ba2fd`. Between them: `645a5c79` (PLAN.md), `172b98bc` (the merge
  of the review's records), `d6611679` (the exercise judge and the checks writer) and `561c918a` (the answers).
- **Read again, against the files.** `checks/exercises.py`, `evidence/EXERCISES.json`, `evidence/EXERCISES-RUN-1.json`,
  EXERCISES.md (its opening and finding 3); VISUAL-ASSESSMENT.md, "After the review"; REPORT.md's summary, "What
  fails", the body's "The exercises" and "The views", and findings 13 and 14; REQUIREMENTS-AUDIT.md's lines
  REQ-004, REQ-029, REQ-030, REQ-033, REQ-034, its summary and "After the review"; `checks/result_table.py` with
  RESULTS.md and RESULTS.json; RESPONSE.md.
- **Run again.**
  - `checks/exercises.py --sessions <the reviewer's mirror of the sessions> --output OntoKin-local/c282/review/EXERCISES-2.json`
    at `561c918a`: equal to the committed EXERCISES.json apart from `code_revision` and `wall_seconds` (0 other
    differences).
  - `checks/result_table.py` at `561c918a`, without this review's record: RESULTS.md and RESULTS.json byte-identical to
    the commit. With REVIEW-2-RESULTS.json present it was run once more and both files restored (below).
  - `cmp` of `evidence/EXERCISES-RUN-1.json` with the EXERCISES.json of `332ba2fd`: identical, so the first
    record is kept byte for byte.
  - A check of the five sessions' streams: each `tool_use` id occurs once (37, 40, 36, 16 and 30 calls).

## The mandatory findings

### R1. The closing ends' line: closed, with one sentence left (R3)

- **VISUAL-ASSESSMENT.md** keeps its text and adds "After the review". It states the line, where it stands, under
  which framings, and what it is (the floor-centre knot at 0.3 mm, the gap narrowing from 0.6 to 0.25 mm below the
  strip), cites the controlled test, and says why SL does not see it. Openings is corrected to **fail**, and with it
  check 3 and the area. Shared boundaries keeps its pass, and its wrong last sentence is marked. This agrees with
  the reviewer's reading. Calling the slit an opening of the floor rather than a component boundary is right: the
  halves of each panel are not joined there.
- **REQUIREMENTS-AUDIT.md**, REQ-004: **not met**, on the views, with the reason and both verdicts cited. The
  summary moves REQ-004 to "not met, because a check fails".
- **REPORT.md**: the summary's "The views" and "What fails" state the line, its cause, that SL does not see it and
  that exterior completeness fails on the views.
- **The result table** reads `visual.exterior_completeness` = `fail` from REVIEW-RESULTS.json: Exterior
  completeness **fail**.
- **Not changed, as stated:** the judged exterior. Narrowing or covering the slit after the sessions would change
  the judged revision; leaving that to a later scope follows the rule RESPONSE.md states. The choice is said to be
  set out in DECISION.md, which does not exist yet (TASK-043).

One sentence was missed: REPORT.md's body, "### The views", still says "The author's assessment passes every
criterion of the rubric" and "The reviewer forms its own verdicts". It now contradicts the summary three sections
above it. That is carried into R3, so R1 is closed here.

### R2. The exercise check and exercise 5's path: closed

- `checks/exercises.py` adds `every_call(session_dir)`, which numbers every `tool_use` of the stream in order, and
  `calls_between` now takes every call strictly between the refusal and the recovery. The refusal's and the
  recovery's numbers still come from `session_calls`, which numbers calls through a dictionary keyed by `tool_use` id;
  the two numberings agree when no id repeats, which holds on all five streams (advisory A10).
- `evidence/EXERCISES.json` (at `d6611679`, `tree_clean` true): `exercises[4].refusal.calls_between` (exercise 5)
  is `[{"call": 14, "tool": "inspect"}]`. Against the first record only `code_revision`, `wall_seconds` and that
  field differ; every outcome and both structural-success fields are the same. The reviewer's rerun reproduces it.
- `EXERCISES-RUN-1.json` is the first record byte for byte.
- EXERCISES.md: its opening names the new run, the kept first record and why; finding 3 now says the model made
  one call between, an `inspect` of `car.ground_clearance` (call 14), no `reconcile` or `state`, and used the
  revision the refusal named. That is what session 4's stream shows.
- REPORT.md finding 14 records it.

## The advisory findings

| ID | Answer | Reviewer |
| --- | --- | --- |
| A1 | REQ-029's line: PR's control runs on the assembled copy of the starting project | closed. `checks/controls.py` says so (the host's engineering copy at the starting dimensions) |
| A2 | REPORT.md states SL's window and dark-only reading as a limit; the frozen row is not changed | closed as a recorded limit |
| A3 | REQ-004's line qualifies SL's pass with its control's result | closed |
| A4 | REQ-033's line names `evidence/review/REVIEW-RESULTS.json` | closed |
| A5 | REPORT.md's summary says what the fresh checkout regenerated, and names the reviewer's rebuild for the rest | closed. Agrees with REGENERATE.json and REVIEW.md |
| A6 | recorded, not changed: the criteria judge the pairs on the bound views | accepted as an answer |
| A7 | the table labels exercise fields by list index (`exercises[0]` … `exercises[4]`) | closed (code read; the table regenerates) |
| A8 | the table reads each control's `unviolated_passes`; `controls.py` unchanged | closed. All seven are true in CONTROLS.json; no outcome changes |
| A9 | recorded in REPORT.md finding 13 | the finding is recorded, but its figure is wrong (R3, d) |

## New findings

### R3 (mandatory). Statements the answers left inconsistent with the files

Each is a sentence of a record that the evidence does not support; none changes an outcome.

- **(a)** REPORT.md, "### The views": "The author's assessment passes every criterion of the rubric." Since
  "After the review" the author's Openings verdict is fail; the summary and "What fails" say so. The paragraph
  should state the corrected verdicts (or say that it was written before the review and point to the
  correction).
- **(b)** REQUIREMENTS-AUDIT.md, REQ-030, line 3: "no line was called a defect; the closing ends were measured by
  SL's renders." The line at the closing ends is now called a defect (Openings fail), after the reviewer's
  controlled renders (REVIEW.md, "The controlled test"), which is what REQ-030's third acceptance asks before a line
  is called a defect. Line 2's "the reviewer's verdicts are TASK-042's" can now cite REVIEW.md.
- **(c)** REQUIREMENTS-AUDIT.md, REQ-034: "TASK-042 has not started." The review's records are merged
  (`172b98bc`) and answered; the line should say what stands (the rebuild and reruns done, the first reading's
  findings, this second reading). The audit's "After the review" names the changed lines (004, 029, 033) but not
  030 and 034.
- **(d)** REPORT.md finding 13, and RESPONSE.md A9: "The largest answer is 5,628 bytes against 16,384." 5,628
  bytes is the largest readiness inspection answer (INTERFACE-CASES-RUN-3.json; REQ-012's line). The answers the
  finding is about, the replays' `result_bytes` in MEASURES.json, are at most 2,228 bytes (2,223 in the
  reviewer's run). The conclusion, that no outcome depends on the 5 bytes, holds either way.

To close: correct the four sentences (RESPONSE.md may keep its text if REPORT.md's finding 13 carries the right
figure).

### A10 (advisory). Two numberings of the same calls

`every_call` numbers calls by position in the stream; `session_calls` numbers them through a dictionary keyed by
`tool_use` id. They agree when no id repeats, which holds in all five streams. A stream that repeated an id would
shift `calls_between`. Numbering both the same way (for instance `every_call` from `session_calls`' dictionary)
would remove the dependence.

### A11 (advisory). REPORT.md's exercises paragraph

REPORT.md, "### The exercises": "The stale recovery used the revision the refusal named, with no `reconcile` call
between." True, but since finding R2 the record says the model made one call between, an `inspect`; naming it would
match EXERCISES.md.

## The result table with this record

With REVIEW-2-RESULTS.json present, `checks/result_table.py` (run, then restored) reads the first review's
`accepts` as superseded and this record's `accepts` and `open_mandatory_findings`. The Review row stays **fail**
because R3 is open; Exterior completeness and Geometry **fail**; the other five areas **pass**.

## The eight areas now

| Area | Verdict | Change since the first reading |
| --- | --- | --- |
| Exterior completeness | **fail** | none; the author's corrected verdict now agrees |
| Geometry | **fail** | none (SL's control; the configurations; the partial revisions) |
| Preservation | pass | none |
| Agent control | pass | exercise 5's path is now recorded correctly |
| Delivery | pass | none |
| Resources | pass | none |
| Evidence | pass | the exercise record lists every call between; R3's sentences are wording, not missing events |
| Review | pass | the rebuild and the reruns stand; the answers were read and the exercise judge rerun |

**Accepts: false.** R1 and R2 are closed. R3 is open: four sentences in REPORT.md and REQUIREMENTS-AUDIT.md (and
RESPONSE.md's A9 figure) state what the files do not support. They change no outcome of the stage, which fails on
Exterior completeness, Geometry and the non-car task as the records say.
