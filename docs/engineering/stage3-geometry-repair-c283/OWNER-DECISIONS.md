# C283 owner decisions

The owner's decisions inside the scope, each with its date and the words of the answer, in the
order they were asked. The plan's TASK-002 puts them in one message after the startup report, and
each answer is recorded here before the action that it permits.

## Selection for execution (REQ-001, DEC-003)

On 2026-12-04 (America/Denver), at about 04:29Z on 2026-12-05, the owner instructed: "execute
Implementation_Plans/Plan_stage-3-geometry-repair-and-readiness-evidence-after-c282_2026-12-05_5026EB14/PLAN.md",
the ready plan at revision 3. That instruction is the selection. The approvals of the requirements
document and of the plan ("I approve", both on 2026-12-04) were not.

## The one message of TASK-002 (2026-12-04 America/Denver; answered at about 04:31Z on 2026-12-05)

The session put four questions to the owner in one message, after the startup report and before
any change. The owner chose the offered first answer for each.

| Item | What was asked, as the message stated it | Answer | Permits |
| --- | --- | --- | --- |
| Model, client, settings, cost, split and ceilings (REQ-020, DEC-012) | "C283 model sessions (DEC-012): authorize claude-opus-5-5 at effort medium through headless Claude Code 2.1.332 on your subscription (your cost), with the scope's MCP adapter as the only tool source and at most 6 sessions (5 planned + 1 contingency), nothing of C282's allowance counted? Split and ceilings: S1 body panels and S2 glazing/lamps/wheels at 1,800 s / 80 calls / 40k output / 3M cache-read tokens; S3 wheelbase, wheel replacement, paint at 1,200 s / 60 calls; S4 invalid edit and stale revision at 900 s / 40 calls; S5 non-car enclosure at 900 s / 50 calls; S3–S5 at 25k output / 1.6M cache-read tokens." | "Authorize (Recommended)" | The model sessions of PHASE-006 under exactly that configuration, split and those ceilings, only after readiness passes and its independent review accepts it (REQ-018) |
| The contingency session (REQ-020, DEC-012) | "C283 contingency session (the sixth): use it only when a planned session fails, is interrupted or reaches a ceiling, never to improve a session that ended normally, keeping both attempts in the result record?" | "Only on failure (Recommended)" | One retry of a failed, interrupted or capped planned session, never to improve a successful one; both attempts stay in the result record |
| Second copy of the raw session records | "Where should the second copy of C283's raw session records go?" Offered: "A new directory of its own on the Mac's internal disk, apart from C275–C282's copies; label 'Mac internal disk'." | "Mac internal disk (Recommended)" | The archive's second copy (TASK-030) |
| Long and visible runs (REQ-032) | "C283 long and visible runs: npm ci of the committed visual lock (~54 MB) in the scope's worktrees, one ~35-minute check_local.py --full run, and one Unreal 5.8.4 editor start (its window appears for about 1.5 minutes). May these go ahead, each announced in a message of its own just before it starts?" | "Approve with notices (Recommended)" | The visual-verification profile in the scope's worktrees, the driver's `--full` run (DEC-014) and the Unreal import (TASK-034), each announced in a message of its own just before it starts |

The split is the one the plan proposes (DEC-012), which is C282's: session 1 adds the body panels,
session 2 the glazing, lamps and wheels, session 3 makes the dimension change, the replacement and
the appearance change, session 4 meets the invalid edit and the stale revision, and session 5
performs the non-car task. Session 5's ceiling of 50 tool calls is the one value raised over C282's,
so that each ceiling is at least 1.6 times what C282's matching session measured (30 calls).

## CV's measure after readiness run 2 (REQ-010, DEC-008; answered at about 15:38Z on 2026-12-05)

Readiness run 2 (code `7c47125e`, record re-assembled at `08723140`) passed every entry of the matrix
except CV at configuration `ex5` (ground clearance 150 mm), where CB passed (the boundary closed to
5 micrometres). In the three-quarter detail view, the path's last rows ran along the silhouette where
the nose meets the underside, and the measure read that step edge (grey levels 40, 67, 81 across the
path's column) as a bright line: a window mean of 4.89 against a threshold of 4.72. At every other
configuration the candidate measured about −0.4. A change of the measure after the first render is
the owner's (CRITERIA.md, section 6; "Still open" below), so the session asked in one message:

| What was asked, in short | Offered | Answer | Permits |
| --- | --- | --- | --- |
| Change the measure so that a pixel counts as a line only when it is brighter, or darker, than both of its sides (a step edge then counts 0), re-measured on the same images: all 11 configurations then pass with both controls detected; on the qualification images C282's judged exterior and candidate B still fail and the selected form passes, candidate B's rear view now passing narrowly (0.98 against 1.0) | "Change measure (Recommended)"; "Keep measure; gate fails"; "Exclude silhouette rows" | "Change measure (Recommended)" | The two-sided contrast in `checks/line_visibility.py` and CRITERIA.md section 8, with a synthetic step-edge test; every compared set measured again from its own images (no new render); the qualification sets measured again; the controls run; the first result kept as evidence |

No camera, region, threshold, factor, floor, window or limit changed. The cameras and the path are the
ones committed before the first render.

**Correction (2026-12-05, after the independent readiness review's finding A2).** The question above said that
at every other configuration the candidate measured about −0.4. That was not accurate for the first measure: in the
three-quarter detail, `high` read +6.17 against a threshold of 6.18 (a pass by 0.01, on the same silhouette edge) and
`low` read +0.57 against 1.0. The owner was told this in the message of the next section, before answering it.

## The readiness review's mandatory findings (REQ-018; answered at about 16:40Z on 2026-12-05)

The independent readiness review ([evidence/readiness-review/REVIEW.md](evidence/readiness-review/REVIEW.md)) gave
each of the six results a pass and did not accept the record while two mandatory findings were open. Closing a
finding by decision is the owner's, so the session asked in one message, which also gave the correction above:

| Finding | What was asked, in short | Offered | Answer | Permits |
| --- | --- | --- | --- | --- |
| M1 | CV is judged on its three detail views (about 0.23 mm a pixel); DEC-008 also names the six whole-car views, and REQ-010 says an inconclusive measure blocks readiness. The whole-car views are inconclusive in many sets (both three-quarter views at all 11 configurations, a few front views), since at about 5 mm a pixel they cannot resolve the 0.6 mm slit; the criteria record already says they decide nothing, but the readiness record said "no view inconclusive". How should M1 be closed? | "Detail views (Recommended)"; "Inconclusive: stop"; "New cameras" | "Detail views (Recommended)" | REQ-010's "declared framing" means CV's three judged detail framings; the six whole-car views are rendered, measured and kept for the reading of the views and decide nothing. READINESS.md corrected to list every inconclusive whole-car state; the reviewer reads again |
| M2 | REQ-025 asks for each revision's mesh memory beside its limit; the check ran and passed, but the values were not recorded. How should M2 be closed? | "Add the values (Recommended)"; "Flag is enough" | "Add the values (Recommended)" | The mesh memory of all 25 revisions written into the readiness evidence and READINESS.md from the kept outputs; nothing of the product changes; the reviewer reads again |

## The exercise judge's part names (REQ-021, REQ-019; answered at about 17:22Z on 2026-12-05)

The five model sessions ended normally within their ceilings. The frozen exercise judge (`checks/exercises.py` at
the freeze) failed all five exercises for one reason: in session 2 the model named the `SideGlazing` part `glazing`,
the declarations name it `side_glazing`, and the judge mapped the model's names only for the parts that a `replace`
created. The instructions name no part, so the name was the model's to choose. A change of a frozen check script
after the sessions is the owner's (MODEL-SESSIONS.md, "The criteria, fixed"; REQ-019), so the session asked:

| What was asked, in short | Offered | Answer | Permits |
| --- | --- | --- | --- |
| Matched by component class (`side_glazing` to the model's only `SideGlazing` part), all five pass, structural successes 1, 2 and 4; the glazing changed exactly where the declarations say; C282's records give C282's results unchanged. How should the exercises be judged? | "Match by class (Recommended)"; "Keep frozen judge" | "Match by class (Recommended)" | `checks/exercises.py` also maps each declared part to the model's only part of the same component (`placed_names`), with focused tests; the declarations do not change; the frozen judge's record is kept as `evidence/EXERCISES-FROZEN-JUDGE.json` beside the new `evidence/EXERCISES.json`; `freeze_record.py --check` names the change with this decision; the result review reads it |

## The result judge's two defects (REQ-019, REQ-023, REQ-022; answered at about 18:23Z on 2026-12-05)

The first run of `checks/result_checks.py` at the freeze's scripts (`result-1`, 3,311.9 s) judged every accepted
revision. Every row passed at every car revision except row ID at revisions 15 to 21, and all six enclosure revisions
were inconclusive. Both came from the judge, not the product: (1) `follow()` renamed the configuration's list of wheel
parts to the successors' names after each `replace`, so the clause of row ID that requires every unreplaced wheel to be
a plain `WheelSet` tested the dished successors themselves, while every replaced wheel passed (old part absent,
successor present with a new identity and the dished class); (2) `enclosure_revision` passed the exported bundle, a
plain object, to `enclosure_source.resources`, which needs the loaded program, so row RS raised `TypeError` and every
row of the revision was recorded inconclusive. The enclosure's deliveries themselves passed their structure, normals,
deviation (largest bound 0.92 mm against 1.0) and Khronos checks. A change of a frozen check script after the sessions
is the owner's (REQ-019), so the session asked:

| What was asked, in short | Offered | Answer | Permits |
| --- | --- | --- | --- |
| Fix both (keep the placed wheel names in `follow()`; load the bundle before measuring), with focused tests, and run `result_checks.py` again in full, keeping the first run's record; or keep the frozen judge, so that Geometry and the non-car task fail on the judge's own defects | "Fix both, rerun (Recommended)"; "Keep frozen judge" | "Fix both, rerun (Recommended)" | The two changes in `checks/result_checks.py` with focused tests; the first run's record kept as `evidence/RESULT-CHECKS-RUN-1.json`; a second full run writes `evidence/RESULT-CHECKS.json`; `freeze_record.py --check` names the change with this decision; the result review reads it. No criterion, row, threshold, configuration or limit changes |

## Still open

These are asked only if they arise:

- a client version, model or effort that differs from the authorized one at a launch;
- a product change for the closing repair (DEC-005);
- a change of a camera, a region or the measure after the first render;
- a change of the criteria after the first judged session;
- a change of a limit, a ceiling or a budget;
- a review finding closed by decision;
- what follows each outcome, a miss, an exhausted box or an exhausted session allowance.
