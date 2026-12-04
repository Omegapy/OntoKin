# C282 independent review, third reading: R3's answers and the decision record

The third record of REQ-034 (TASK-042), written on 2026-12-04 (America/Denver), after the Director's answers in
[RESPONSE-2.md](RESPONSE-2.md) and the draft decision record [../../DECISION.md](../../DECISION.md). Earlier
readings: [REVIEW.md](REVIEW.md), [REVIEW-2.md](REVIEW-2.md). Results in machine form:
[REVIEW-3-RESULTS.json](REVIEW-3-RESULTS.json).

## Reviewer, commit and what was read

- **Reviewer.** The same fresh-context Claude Code subagent (model Claude Opus 5.5, `claude-opus-5-5`), in
  `OntoKin-worktrees/c282-review` on `work/c282-review`, fast-forwarded from `1ae9f358` to the inspected commit.
  It wrote only this file and REVIEW-3-RESULTS.json.
- **Inspected commit.** `adb0e62ce9454259638ddd68edf038f2750576fe` (branch `work/c282-static-exterior`): `6a888049`
  merged REVIEW-2, and `adb0e62c` adds DECISION.md, RESPONSE-2.md and the corrections.
- **Read against the files.** RESPONSE-2.md; REPORT.md ("The views", "The exercises", finding 13);
  REQUIREMENTS-AUDIT.md (REQ-030, REQ-034, REQ-035, "After the review"); RESPONSE.md's A9; `checks/result_table.py`;
  DECISION.md, every verdict, number, hash and claim, against EXERCISES.json, SESSIONS.json, MODEL-SESSIONS.md,
  CONTROLS.json, NONCAR.md, NONCAR-TASK.md, EXTERIOR-DESIGN.md, READINESS.md, COMPILE-HANDOVER.md,
  OWNER-DECISIONS.md, the audit, the TRD (REQ-035 and its RH5 and DR quotations), STATUS.md and
  `docs/workflow/CURRENT.json`.
- **Run.** `checks/result_table.py` at `adb0e62c` without this record: RESULTS.md and RESULTS.json byte-identical to
  the commit. With REVIEW-3-RESULTS.json present it was run once more and both files restored (below). SHA-256 of
  the four criteria files, computed at the commit.

## R3: closed

| Part | Where | Now | Reviewer |
| --- | --- | --- | --- |
| (a) | REPORT.md, "The views" | the assessment first passed every criterion, fails Openings after R1; the reviewer's verdicts agree (eight pass, Openings fails) | closed: agrees with VISUAL-ASSESSMENT.md "After the review" and REVIEW.md |
| (b) | REQUIREMENTS-AUDIT.md, REQ-030, line 3 | the author called no line a defect at first; the review found the line, showed its cause by controlled renders, and Openings now fails on it in both verdicts | closed |
| (c) | REQ-034; "After the review" | REQ-034 gives the reviewer, the commit order (`d15f42b1` before `332ba2fd`), 28 of 28, the reruns, the readings, and stays open until the last reading closes every mandatory finding; "After the review" names REQ-030 and REQ-034 | closed |
| (d) | REPORT.md finding 13; RESPONSE.md A9 | "The largest replayed answer is 2,228 bytes against 16,384 (MEASURES.json)"; RESPONSE.md corrected in place, with a note giving the first figure | closed: 2,228 is MEASURES.json's largest `replays.*.result_bytes` |

**A10** recorded, not changed: accepted as an answer. **A11** closed: REPORT.md, "The exercises", names the
`inspect` (call 14) and that no `reconcile` or `state` call was made.

## DECISION.md, read against the files

### Supported

- **The decision and the areas.** Three areas do not pass (Exterior completeness, Geometry, Review), as RESULTS.md
  shows; the gate's rule is REQ-035's. Each area's Director and reviewer verdicts match RESULTS.md and REVIEW.md /
  REVIEW-2.md. The evidence cited per area agrees with the files: 31 nodes with identities equal to the sidecar;
  the closing ends' line and its cause; the largest bound 0.8933 mm; SL's control 0.257 / 0.091 and 0.10 / 0.136;
  the partial revisions' and the configurations' missing records (the audit's REQ-005, 008, 009, 026); 159 calls,
  no intervention; 28 of 28 rebuilt; 95,176 operations and 4,681.1 ms within 100,000 and 30,000.
- **The resume condition.** The four parts' verdicts are supported: the model added every component with
  `instantiate` (ACCOUNT.md); structural successes 1, 2 and 4; T2's 3.2822 and 4.3239 mm against 1.0 mm; one
  interface in all five sessions, `interface_served_sha256` `sha256:f3172cca…1f86` and `interface_code_sha256`
  `sha256:4ff2b7fd…` in each (SESSIONS.json). "Not reached" follows from REQ-035's rule.
- **The edits.** Revisions, outcomes and counts agree with EXERCISES.json: exercise 1 changes the eight declared
  dependents (largest move 0.1 m, side glazing 0.06 m) and the six declared to stay move 0.0 m; exercise 2 ends each
  old wheel set (`old_ended`) with a new identity for each successor; exercise 3 moves no vertex (0.0 m everywhere,
  every identity kept, the panels' material changed); exercise 4's refusal and recovery; exercise 5 with the
  `inspect` between. Three structural successes.
- **The criteria and the interface.** The four files' SHA-256 at `adb0e62c` equal MODEL-SESSIONS.md's
  (`3b8d9294…17e8`, `09bbe8ec…22cd`, `1210bf31…e649`, `79689761…e3f9`). The owner's two SL decisions were committed
  at 22:45:23 and 22:56:39 (and recorded at 22:59:05) on 2026-12-03, before session 1 started at 05:59:44Z
  (22:59:44 local). The three judges corrected after their first runs keep those runs (VIEWS-RUN-1.json,
  NONCAR-RUN-1.json, EXERCISES-RUN-1.json).
- **The repairs.** Each row agrees with its source: the cabin's section divisions 29 → 37 (EXTERIOR-DESIGN.md);
  the rounding sections, and the first attempt's 0.18° against the interface's 0.1° import check; eleven
  side-glazing points; the tail lamps moved to 30 mm inside the tail after run 2 (READINESS.md); the enclosure's
  `knotwise` joints and its profile starting at its back to avoid `OKA-E-INTERNAL` (NONCAR-TASK.md); the owner's two
  SL decisions; DEC-016's 113,186 operations (COMPILE-HANDOVER.md). "No object-specific code in the product" agrees
  with the review's search.
- **The blockers.** Their facts agree with the files: the floor-centre slit (R1); SL's control; the enclosure's
  `section_loft(…, 6, 6, …)` and the preparation that ran the GLB verifier but not the deviation bound (NONCAR.md);
  the missing records, each a "No record found" line of the audit.
- **RH5's three choices.** The quotation is RH5 section 5's, as the TRD quotes it; section 6 places the formal
  comparison after a pass (TRD, "RH5 on what follows"). The table is marked as the author's proposal.

### Not supported (finding R4)

- **(a)** "It rests on … the required checks ([evidence/CHECKS.json](evidence/CHECKS.json))". The file does not exist
  at `adb0e62c`, and RESULTS.md's checks row is "pending".
- **(b)** "STATUS, CURRENT and REPORT.md state this result and the next unmet gate: **stage 3's gate**." At
  `adb0e62c` STATUS.md says "C282 is in progress"; `CURRENT.json`'s next action is still PHASE-002's ("the
  preservation baseline, then the design notes…"); REPORT.md defers the decision to DECISION.md and names no next
  gate. REQ-035's last acceptance asks for exactly this, so it is a line not yet met, not a fact.
- **(c)** "Unmet requirements": REQ-035, "the gate and comparison readiness are not reached; this record is its
  decision". REQ-035 asks for one decision record with the area verdicts, the resume condition, the repairs and the
  follow-up statements; a miss satisfies it as well as a pass. What is not yet met is its last line (part b). The
  reason misreports the requirement.
- **(d)** "Two of this scope's three blockers come from it", while "The blockers" lists four. Say which three are
  meant (the three technical ones, apart from the missing records), or count four.

To close: (a) link CHECKS.json only once it exists, or say that the checks are pending; (b) and (c) state that
STATUS, CURRENT and REPORT.md are updated by the closing records, and give REQ-035's unmet line as that one;
(d) correct the count.

### Advisory

**A12. Blocker 2's framing.** "At 2,700 mm wheelbase the open slot barely shows under the fresh framing, so the
control does not fail there". True at the judged revision. At the `wheelbase` revision, also 2,700 mm, the control
shows the slot in the fresh framing only (VISUAL-ASSESSMENT.md, "The closing ends"). Say "at the judged revision".

**A13. REQ-035's audit line.** REQUIREMENTS-AUDIT.md, REQ-035: "TASK-043 (DECISION.md) is not yet written." The
audit's header dates it before the decision, so this is faithful to its time; REQ-034's line was brought up to date,
and REQ-035's could be too, now that the decision exists.

## The result table with this record

`checks/result_table.py` reads the latest of REVIEW-3-RESULTS.json and REVIEW-2-RESULTS.json. With this record
present (run, then restored), the Review row reads REVIEW-3-RESULTS.json's `accepts` (false) and
`open_mandatory_findings` (`["R4"]`) and fails; Exterior completeness and Geometry fail; the other five areas pass.

## The eight areas now

| Area | Verdict | Change since the second reading |
| --- | --- | --- |
| Exterior completeness | **fail** | none |
| Geometry | **fail** | none |
| Preservation | pass | none |
| Agent control | pass | none |
| Delivery | pass | none |
| Resources | pass | none |
| Evidence | pass | none; R4 concerns the decision record's statements, not missing events |
| Review | pass | the rebuild and reruns stand; three readings of the answers |

**Accepts: false.** R1, R2 and R3 are closed. R4 is open: four statements of DECISION.md that the files at
`adb0e62c` do not support. The decision's verdicts themselves (the gate not passed, comparison readiness not
reached, the three failing areas, the resume condition's parts) are supported, and R4 changes none of them.
