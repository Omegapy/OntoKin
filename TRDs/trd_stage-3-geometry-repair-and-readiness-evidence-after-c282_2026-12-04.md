---
schema_version: 2
trd_id: "TRD-20261204-09AA7216"
title: "Stage 3: geometry repair and readiness evidence after C282"
slug: "stage-3-geometry-repair-and-readiness-evidence-after-c282"
created_at: "2026-12-04T20:42:12-07:00"
updated_at: "2026-12-04T20:47:27-07:00"
status: "trd_done"
revision: 2
last_action_id: "TO-TRD-006"
status_reason: "Approved by the owner on 2026-12-04 ('I approve') for revision 1 as presented."
---

# Task Requirement Document: Stage 3: geometry repair and readiness evidence after C282

## Destination

Repair the prepared geometry and the readiness checks that kept C282 from passing stage 3's gate, and require complete, independently reviewed readiness evidence before any model session. Then judge the corrected static exterior and the non-car task again in fresh model sessions, with the accuracy targets and the execution limits unchanged, and end with one technical decision among three stated outcomes. The scope is boxed at three working days at most and has a session allowance of its own.

## Captured user intent

U01: On 2026-12-05 at 03:14Z (20:14 on 2026-12-04, America/Denver) the project owner invoked the to-trd skill with one document as its only argument and no further instruction. The document has no title of its own. It addresses the owner by name and opens: "Alex, **the next task should be a bounded Stage 3 correction: repair the geometry and its readiness checks, then run a fresh qualification of the static exterior and the non-car example.**" It says of its basis: "I reviewed GitHub `main` at **`9f3fe480`**, including the latest C282 decision, requirements audit, implementation, and review records."

This document calls that handoff RH6. Five handoffs of the same kind came before it, each reproduced by the requirements document that it led to: RH (TRD-20261130-430113A4), RH2 (TRD-20261130-6B197D3A and TRD-20261130-E9091DAD), RH3 (TRD-20261201-B433CF40), RH4 (TRD-20261202-13C76E9A) and RH5 (TRD-20261203-9A2988F6). The document of C281, TRD-20261203-3B4BDCFD, came from the owner's answers at C280's closing and from no handoff.

RH6 is not a file of the repository. It reached this document as the text of the invocation, and the capture read it back word for word from the record of its own session. The parts of RH6 that carry requirements are reproduced below, or quoted in the requirements, in RH6's words. RH6 ends many of its paragraphs with links to repository files at the reviewed revision and to issue 314. The quotations leave these links out.

### What preceded RH6

C282 built the complete static exterior of the car and closed on 2026-12-04 with stage 3's gate not passed. Stage 3 is the static exterior among the stages of the adopted direction. Its decision record (D282) says: "**Stage 3's gate is not passed, and comparison readiness is not reached.**" D282 names four blockers: a slit at the floor's centre that shows at the closing ends, the control of the slot check SL, the tessellation of the non-car enclosure, and missing records. Among the three choices that RH5 gave for a miss, D282 recommends a narrow follow-up, as a proposal: "(a) close the floor-centre slit at the closing ends in the prepared construction, and show by a controlled render that the line is gone; (b) prepare the enclosure with divisions that meet T2, and run the deviation bound in the preparation's own assembly; (c) the owner decides how SL's control is judged where the open slot does not show in a fresh framing, or which configuration SL is decided at, before any session; (d) produce the missing records at readiness. Then a fresh judged run under a new box and session ceiling. The seam defect (`OKA-E-INTERNAL`) is a candidate for a narrow backend fix in the same scope" It adds: "This is a proposal. The choice is the owner's explicit new decision. No further session or working day is used without it."

The current checkpoint (CUR) names no active task, and its next action awaits the owner's direction. RH6 takes up D282's proposal: "I broadly agree with C282’s proposed narrow follow-up. I would strengthen it by making **complete, independently reviewed readiness evidence the first checkpoint**. That addresses why these failures reached the model sessions."

### RH6's recommended task

After its opening sentence RH6 continues: "OntoKin has made substantial progress in assembling and editing prepared objects through its public tools. The immediate obstacle is the reliability of the prepared geometry and the checks that decide whether it is ready for a model to use. That is where I would put the next development effort."

Section 3 is headed "The next task I recommend" and names the task "Repair and qualify Stage 3 geometry before fresh model sessions". Its objective: "**Objective:** Obtain a trustworthy Stage 3 result for the existing static exterior and non-car task, with the current accuracy and execution limits preserved."

RH6 proposes a title: "**My proposed task title is: “Repair Stage 3 geometry and require complete readiness evidence before fresh model sessions.”**" It closes: "Its value is clear: it addresses the current blockers, improves checks that can be reused, and gives OntoKin a credible path to the comparison that will determine its practical advantage. If this bounded correction still requires repeated special treatment for each object, that is the point to reconsider the representation before expanding the car demonstration."

### RH6 on where the project stands (section 1)

"The latest result is **C282: the complete static exterior and verified edits**. Its development work is integrated, but **Stage 3 has not passed, and the condition for resuming comparative trials has not been met**." RH6 lists what the scopes from C276 to C282 established and adds: "These are experimental development results with specific evidence and limits. They do not constitute a complete product release."

Of C282 it reports that one model assembled the prepared exterior in five sessions with 159 tool calls and completed all five exercises, that the preservation checks passed, and that the independent reviewer rebuilt all 28 accepted revisions with matching bytes. Then it states a limit of that result: "There is an essential qualification: **the model assembled and edited components whose surfaces had already been designed by the preparation agents**. The model sessions did not design those surfaces or components. This is evidence for constrained semantic assembly and editing. General construction of new 3D forms remains a further question."

"My assessment is that the project has advanced meaningfully. The remaining failures are specific enough to justify another bounded engineering task."

Section 1 carries no requirement of its own. Its limit on what C282 shows returns in REQ-034.

### RH6 on what prevents stage 3 from passing (section 2)

"C282 has three substantive blockers, plus missing evidence."

| Blocker | What happened | Practical implication |
|---|---|---|
| Unintended opening at the closing ends | A narrow floor-centre slit remains visible as a bright line at the lower front and rear rounding. | The exterior fails its visual completeness requirement. |
| An insufficiently sensitive slot check | The deliberately defective control is not detected in every required framing and configuration. | A passing image measurement cannot reliably establish that the defect is absent. |
| Non-car accuracy certification | The enclosure’s conservative tessellation bounds exceed the required 1 mm. | The transfer task fails its geometry requirement despite correct assembly and edits. |
| Incomplete evidence coverage | Some required configurations, partial revisions, inspection measurements, and destination observations have no corresponding record. | The readiness process did not cover the full acceptance contract. |

"The final independent review accepted the corrected account of these results. **Its acceptance means the records describe the outcome faithfully; it does not mean Stage 3 passed.**"

Part A, "The closing-end defect needs a construction repair". "The reported gap is approximately **0.6 mm**, narrowing to **0.25 mm** at the closing ends. The closure strips do not cover the remaining opening in the lower rounding. The review’s controlled renders tied the bright line to this construction." "I recommend repairing the intended closing boundary and checking it geometrically as well as visually." "That does **not** require making every car panel a closed solid. The project deliberately uses open surfaces and declared openings. The requirement should be precise: **a boundary intended to close must not contain an unintended opening**. Windows and other intentional openings must retain their meaning."

"The acceptance evidence should include:"

- "A geometric check of the affected boundary."
- "Matched before-and-after views of both closing ends."
- "Coverage of the lower rounding where the defect appears."
- "Checks across the dimensions used by the editing exercises."

"Narrowing the gap until one camera stops resolving it would leave the underlying construction problem unresolved."

Part B, "The visual check needs a stronger measurement rule". "The current slot check, called **SL**, measures a dark line relative to neighboring pixels. Its implementation has two limitations relevant to this failure:"

1. "A bright line produces a negative “darkness” measurement and can pass."
2. "The function reports `measurable=True` even when its defective control produces no detectable signal."

"I confirmed both with small synthetic inputs passed through the repository’s actual measurement function. A dark control line and an equally strong bright candidate line produced a passing candidate result. Two flat images also produced a passing candidate result, while the control was undetected." "This does not invalidate C282’s final verdict: the separate control requirement correctly caused the Geometry area to fail. It does show why the measurement should be repaired before another judged run."

"**My recommendation is to separate two questions:**"

- "**Does the geometry contain an unintended opening?** Answer this with a geometric check."
- "**Does the intended surface show an unacceptable line or shading discontinuity?** Answer this with controlled renders."

"For the visual check, require detection of the relevant bright and dark defects. Cover the front and rear regions, including the lower rounding. If the defective control cannot be detected, classify that measurement as **inconclusive** and block readiness." "The camera and measurement procedures should be declared before the fresh run. Choosing a favorable framing after seeing the result would weaken the test."

Part C, "The enclosure needs a certified tessellation setting". Tessellation is the conversion of a defined curved surface into a triangle mesh. RH6 gives the bounds that the independent check computes for the enclosure, 3.2822 mm at the original width and 4.3239 mm after the width edit against the required 1.0 mm, and says: "These are **conservative bounds, not measured distortions of that magnitude**. The report records only about 0.1005 mm of observed error at its samples. Sampling does not establish the required bound over the entire surface, so the certification failure remains valid." "The preparation script ran the GLB verifier but omitted this independent deviation check. That allowed a predictable failure to survive until after the model sessions."

RH6 then reports calculations of its own, for the enclosure's case alone:

| Divisions in the two directions | Bound at 240 mm width | Bound at 300 mm width | Both meet 1 mm? |
|---|---:|---:|---|
| 6 × 6 | 3.2823 mm | 4.3239 mm | No |
| 12 × 12 | 0.8213 mm | 1.0817 mm | No |
| 13 × 13 | 0.7000 mm | 0.9219 mm | Yes |

"These are fresh calculations using the repository’s bound function and reconstructed case geometry. **13 × 13 is a promising candidate setting, not a completed fix.** The complete source-to-export path, other components, normals, and resource limits still need validation." "The next task should make this quality check part of preparation for both the starting object and its declared edits. Keep the 1 mm requirement unchanged."

Part D, "There is also a small, general backend defect". "The preparation notes describe an internal error when an opening begins at the seam of a closed profile. The workaround was to rotate the profile’s starting point." "I reproduced the underlying failure: the case recipe tessellates when the profile begins at the back; cyclically reordering the same profile so that it begins at the display opening produces **`KeyError: (1, 0)`**. Recipe validation permits this opening, but the backend’s seam construction accesses a patch that the opening removed." "This is separate from the car’s floor slit." "**I would include this narrow backend repair in the follow-up scope.** A valid closed profile should not stop working because its starting knot moves to an allowed opening boundary. A focused regression case should exercise that equivalence and verify the resulting opening boundaries. Merely keeping the example’s workaround would leave the product defect in place."

### RH6 on the task (section 3)

Step 1, "Turn the unmet requirements into one executable coverage matrix". "The matrix should identify each required check, the configuration or revision it applies to, and the evidence it must produce."

"At minimum, cover:"

- "Initial and edited car dimensions."
- "Initial and edited enclosure dimensions."
- "Relevant partial assemblies once glazing, lamps, or wheels exist."
- "Both closing ends and all required visual configurations."
- "The actual earlier shell configuration with **60 mm crown clearance**."
- "Inspection response sizes and execution resources."
- "Required destination observations."

"The audit found that some of these were omitted. It also found that one configuration labeled as the earlier C281 shell used 45 mm crown clearance although the referenced C281 result used 60 mm." "**Missing, skipped, or inconclusive required results should prevent readiness from passing.** A successfully generated summary should not conceal absent evidence." "Use this matrix twice: first for the scripted preparation sequence, then for the actual revisions produced during the fresh model sessions."

Step 2, "Repair construction and checks together". "Make the changes described above:"

- "Close the unintended opening at the car’s intended closing boundaries."
- "Correct supported opening-at-seam handling in the backend."
- "Select and verify sufficient enclosure tessellation."
- "Repair the visual measurement and qualify its controls."

"Keep the implementation general where the defect is general. Avoid car-name or enclosure-name branches in product code. A reusable check for an intended boundary or a supported seam case is more valuable than another special arrangement that works only for the current example." "A replacement geometry kernel is not required by the evidence currently available. These failures have identifiable local causes."

Step 3, "Run the complete scripted sequence before using a model". "Exercise construction and the declared edits through the real public interface. Validate the fresh outputs."

"The readiness result should establish:"

| Requirement | Evidence needed before model launch |
|---|---|
| Correct closing construction | Geometric boundary checks and controlled views pass. |
| Qualified visual check | Acceptable controls pass; deliberately defective controls are detected wherever required. |
| Certified geometry | Independent deviation bounds meet the unchanged target for the car and enclosure configurations. |
| Safe editing | Invalid and stale edits preserve accepted state; valid edits preserve unrelated parts. |
| Complete coverage | Every required readiness entry has evidence or an explicitly justified non-applicable result. |
| Acceptable resource use | The full sequence remains inside the existing operation, time, and artifact limits. |

"This is a useful place for independent review. Have the reviewer examine the readiness evidence and images **before** the model sessions begin." "That should reduce repeated sessions caused by preparation defects."

Step 4, "Freeze the candidate, then run fresh judged sessions". "The fresh run should use the corrected prepared objects and qualified checks, with the interface, criteria, configurations, and budgets fixed beforehand." "Retain the five editing exercises and the non-car task. They test distinct capabilities, and the non-car task is particularly valuable: it checks whether progress extends beyond a carefully prepared car." "Preserve C282’s outcome and evidence. The new result belongs to the new candidate. Historical missing preparation times or missed notices cannot be recreated as if they had been recorded at the time." "C282 is closed. Its unused contingency session should not quietly become an extension of that scope; the follow-up needs its own bounded plan and session allowance."

Step 5, "End with a firm technical decision". "I would propose a **three-working-day maximum for the correction and qualification**, with a readiness checkpoint before any model run. This is a planning recommendation, not an estimate that the work is guaranteed to fit."

"At the end, select one of three outcomes:"

| Outcome | Next action |
|---|---|
| Stage 3 and the non-car condition pass | Resume formal-comparison planning. |
| A specific local defect remains, with a demonstrated bounded repair | Record it and decide whether one further narrow correction is justified. |
| Success continues to require substantial object-specific surface repairs or unreliable checking | Reassess the geometry representation or the relevant backend capability before adding more detail. |

"The third outcome needs to remain a real possibility. Otherwise, repeated corrections can gradually turn the demonstration into a collection of exceptions."

### RH6 on preparation effort (section 4)

Section 4 is headed "The larger issue to watch: preparation effort". "The strongest concern I see is **how much specialist preparation is required before the model can perform the successful editing sequence**." "C282 reports that preparation took most of two working days, while the five model sessions totaled approximately **18 minutes**. Several preparation activities were not timed, so those figures do not support an exact productivity ratio. They do show that the model-session duration alone leaves out a large part of the work." "Using reusable components is consistent with OntoKin’s purpose. The question is whether their preparation becomes economical through reuse."

"For the next scope, record separately:"

- "Work that creates a reusable capability."
- "Work needed only to prepare one object."
- "Corrections required when that object’s dimensions change."
- "Model execution and recovery cost."
- "Validation and review effort."

"This will help answer whether OntoKin is becoming easier to use across objects, or whether each demonstration still depends on substantial specialist construction."

"There is also limited operation-budget margin. The largest recorded request used **95,176 of 100,000 operations**, leaving approximately **4.8% headroom**. That is a pass, but I would treat it as a reason to measure the repaired geometry carefully before adding detail. It is not a reason to raise the ceiling automatically."

### RH6 on what follows a pass (section 5)

Section 5 concerns the scope after this one. "**Resume comparison planning before starting another broad feature family.**" "That sequence is already part of the adopted direction. The condition is a model constructing the static car, making meaningful edits while preserving unrelated parts, and completing a non-car task through a stable interface. It does not require finishing every cosmetic feature or vehicle physics first." It recalls the comparison of C275, in which OntoKin used a median of 1.98 times the counted tokens of direct Blender/Python at equal success, and says: "Since the interface subsequently changed, the current relative cost needs fresh evidence."

"The next comparison should therefore:"

- "Use fresh task families or held-out requirements."
- "Give both routes comparable reusable components and information."
- "Include dependent dimension changes, component replacement, invalid-edit recovery, and a small construction task."
- "Judge geometry, preservation, and correctness separately from effort."
- "Report preparation and maintenance costs separately from per-task costs."
- "Include failures in the results."
- "Freeze the decision rule before execution."

"This comparison is the next major strategic test. Stage 3 can establish that the workflow works on its selected objects; comparative evidence must establish whether that workflow offers enough benefit to warrant broader investment."

### RH6 on deferred work (section 6)

"For this next scope, I would defer:"

- "Additional cosmetic detail, textures, transparent glazing, and emissive lamps."
- "Opening panels, interiors, and vehicle physics."
- "Broad performance expansion."
- "A new geometry kernel without evidence that the narrow repair cannot meet the requirements."
- "Unrelated historical regression repairs."

"The repository already has a policy for distinguishing known baseline failures from new regressions. Apply that policy and run the checks relevant to the actual change. The current task should remain focused on the unmet Stage 3 gate." "One small housekeeping item should accompany the next work: **issue #314 is still open while the repository records C282 as closed**. Reconcile the issue with the completed scope and preserve the failed-gate result. This should be a closing-record correction, not another development milestone."

### RH6's own limits

RH6 says what its author ran: "I also ran focused checks against source from that revision. The model sessions and Blender/Unreal results discussed below come from the repository’s recorded evidence; my fresh execution covered the isolated geometry and validation checks described below."

## Context and sources

### Source labels

Repository files were read at `9f3fe480797246c4612661d74e81fe20513bec0b`, which is the remote main at capture and the revision that RH6 reviewed. The owner's clone stood 84 commits behind it, so the files were read through Git from the remote-tracking ref and not from the working tree.

| Label | Source | What it supports |
| --- | --- | --- |
| U01 | The owner's to-trd invocation of 2026-12-04 (America/Denver) | That RH6 is the subject of this document |
| RH6 | The handoff, cited by its opening part, its sections 1 to 6, the parts A to D of section 2 and the steps 1 to 5 of section 3 | The scope, the four repairs, the coverage matrix, the readiness checkpoint, the fresh run, the decision, the effort record and the deferred work |
| G | Live observation at capture, from 03:14Z to 03:42Z on 2026-12-05: `git status`, `git rev-parse`, `git log`, `git worktree list`, `git stash list`, `git branch -vv`, `git ls-remote --heads origin`, `gh pr list`, `gh issue list`, `gh issue view 314`, a reading of the files that RH6 cites, and three runs on an export of `9f3fe480` with the clone's prepared Python 3.12.13 | The heads, the clone's state, the open issue, and what RH6 states about the records and the code |
| D282 | `docs/engineering/stage3-static-exterior-c282/DECISION.md` | The failed gate, the eight areas, the resume condition part by part, the blockers, the unmet requirements and the proposed follow-up |
| R282, AUD282 | `REPORT.md` and `REQUIREMENTS-AUDIT.md` in the same directory | What the host supplied and what the model constructed, the measures, the findings, and each requirement line that no record covers |
| CR282, CF282 | `CRITERIA.md` and `CONFIGURATIONS.md` in the same directory | The eight areas, the visual rubric, the rows with their thresholds, the five exercises, the rules, the ten configurations and the admitted ranges |
| NT282, NC282 | `NONCAR-TASK.md` and `NONCAR.md` in the same directory | The task sheet of the non-car task with its preparation notes, and its result with the failed bound |
| OD282, MS282, RD282 | `OWNER-DECISIONS.md`, `MODEL-SESSIONS.md` and `READINESS.md` in the same directory | The owner's decisions inside C282, the authorization of the sessions with their ceilings, and the three readiness runs |
| CC282 | `CLOSING-CONSTRUCTION.md` in the same directory | The closure strip and what it spans |
| RV282, VA282 | `evidence/review/REVIEW.md` and `evidence/VISUAL-ASSESSMENT.md` in the same directory | The review's finding R1 with its controlled test, and the author's corrected verdict on the closing ends |
| SV282, ES282 | `checks/slot_visibility.py` and `checks/enclosure_source.py` in the same directory | Row SL's measure as coded, and the enclosure's generator with its tessellation arguments and the start of its profile |
| PB, DB | `ontokin/parametric/backend.py` with `recipe.py`, and `tools/parametric_deviation_bound.py` | The loft's openings and seam lines, and the independent deviation bound |
| T282 | TRD-20261203-9A2988F6 at revision 2, SHA-256 `a4750d4b01e61ad86828a1d263a4f4b9b3ba32d0fd25928c37af70fa26a89026` | The acceptance contract of stage 3 that this scope reuses: the exterior, the exercises, the sessions, the criteria, the delivery, the review, the decision and the process. For this scope, this document governs where it differs |
| T281 | TRD-20261203-3B4BDCFD at revision 2 | Precedent for a correction scope that reuses the requirements of the scope before it |
| DR | `docs/engineering/direction-20261130/DECISION.md` | Stage 3, the reassessments, the time boxes, the ordinary limits, the resume condition and the conditions on the next study |
| ST, CUR | `STATUS.md` and `docs/workflow/CURRENT.json` | That C282 is complete with the gate not passed, and that the next action awaits the owner |
| AG | `AGENTS.md` | The execution modes, the check table, the rule on main's known failures, the preservation rules and the rule on dependencies |
| WF | `LOCAL-START-HERE.md`, `docs/workflow/PROTOCOL.md` and `ROLE.md` | Startup, task records, verification, independent review, integration and the lease |
| R275, ED275 | `REPORT.md` and `EFFICIENCY-DECISION.md` in `docs/engineering/localized-repair-c275/` | C275's measured result and the owner's decision on efficiency. Context only |
| MEM | `docs/workflow/memory.json`, by the record IDs that the requirements name | Lessons of C281 and C282 that the requirements use |
| I314 | GitHub issue 314, titled "C282: Stage 3, complete static exterior and verified edits" | That C282's scope issue is still open |

### RH6's statements checked at capture

Each checkable statement of RH6 was compared with the repository at `9f3fe480` or with live GitHub, and the three statements about code were run. None was contradicted. One needs a precision: D282 counts four blockers where RH6 counts three and the missing evidence.

| RH6 says | Found at capture |
| --- | --- |
| It reviewed main at `9f3fe480` | G: the remote head from `git ls-remote` is `9f3fe480797246c4612661d74e81fe20513bec0b`, committed on 2026-12-04 (America/Denver), and the clone's remote-tracking ref equals it. The clone's own main is at `0aa39fe8`, 84 commits behind, with a clean working tree |
| C282's work is integrated, stage 3 has not passed, and the condition for resuming the comparison is not met | D282, ST and CUR: confirmed. CUR names C282 as the latest task and no active task, and its next action has the status `awaiting_user_direction` |
| One model, five sessions, 159 tool calls and five completed exercises | R282 and D282: confirmed. Exercises 1, 2 and 4 count as structural successes |
| The reviewer rebuilt all 28 accepted car and enclosure revisions with matching bytes | D282: confirmed. They are 22 revisions of the car and six of the enclosure |
| The model assembled and edited components whose surfaces the preparation had designed | R282: confirmed. R282 says: "The model designed no surface and no component." |
| Three blockers and missing evidence | D282 lists four blockers, of which the fourth is the missing records. The content is the same |
| The gap is about 0.6 mm and narrows to 0.25 mm at the closing ends, the closure strips do not cover the opening in the lower rounding, and the review's controlled renders tie the bright line to it | D282, RV282 and CC282: confirmed. Each strip runs from the floor of its closing section, at 220 mm on the nose and 240 mm on the tail, up to the crown. RV282 says of the part below it: "Below the strip the slit narrows from 0.6 to 0.25 mm and faces the front and rear cameras, and the light ground shows through it." |
| SL measures a dark line against neighbouring pixels. A bright line gives a negative measurement and can pass. The function reports `measurable=True` even when its control gives no signal | SV282: confirmed by reading and by a run at capture. `measure` takes a column's dip as the mean of its two neighbours less its own grey level, passes a candidate whose mean dip is at most the noise, and sets `measurable` to true in every case. Given a dark line in the control and an equally strong bright line in the candidate, it returned a mean dip of −20.0 and `passed` true. Given two flat images, it returned `passed` true with `control_shows_slot` false |
| The separate control requirement made the Geometry area fail | D282 and AUD282 (T282 REQ-029): confirmed |
| The enclosure uses six divisions in each direction. Its bounds are 3.2822 mm and 4.3239 mm against 1.0 mm, with about 0.1005 mm observed at the samples | NC282 and ES282: confirmed |
| The preparation script ran the GLB verifier and left out the independent deviation check | NC282 and ES282: confirmed |
| The table of bounds for 6 × 6, 12 × 12 and 13 × 13 | G: confirmed by a run at capture. The case was placed and widened through the public interface with each setting, and `tools/parametric_deviation_bound.py` gave 3.2822 and 4.3239 mm, 0.8213 and 1.0817 mm, and 0.7000 and 0.9219 mm. Like RH6's calculation, the run covered the case alone |
| The case's profile, reordered to begin at the display opening, gives `KeyError: (1, 0)`. Validation admits the opening, and the seam construction reads a patch that the opening removed | G and PB: confirmed by reading and by a run at capture. `recipe.py` asks of an opening in a closed profile only that its two knots stand in order, so it admits an opening that begins at the first knot. With the profile starting at `front-low`, the request to place the case failed with `OKA-E-INTERNAL` and left the accepted revision unchanged. The exception was `KeyError((1, 0))` in `_loft`, at line 253 of `ontokin/parametric/backend.py`, where the seam's vertices are collected. With the profile starting at `back-high`, as prepared, or at `bottom-back`, the case was accepted |
| The audit found omissions, and one configuration labelled as C281's shell used a crown clearance of 45 mm where C281's result used 60 mm | AUD282 (T282 REQ-009 and REQ-026): confirmed. CF282 calls `start`, with 45 mm, the configuration of C281's slot record, and that record has 60 mm |
| Preparation took most of two working days and the five sessions about 18 minutes, and several preparation activities were not timed | R282: confirmed. The sessions took 1,075.21 s. Three prepared items have no time of their own, and the commit times only bound them |
| The largest request used 95,176 of 100,000 operations, about 4.8% headroom | R282 and RD282: confirmed. The margin is 4.82% |
| The adopted condition for resuming the comparison | DR: confirmed. REQ-029 quotes it |
| C275 found equal success on its narrow cases and a median counted-token ratio of 1.98 | R275: confirmed |
| The owner's efficiency decision, and the percentage thresholds as starting proposals | ED275: confirmed |
| Issue 314 is open while the repository records C282 as closed | G: confirmed. It is the only open issue, and no pull request is open |
| C282 left its contingency session unused | R282 and MS282: confirmed. Five of the six authorized sessions were used |

### Facts that RH6 does not state

- D282 lists the requirements of T282 that C282 did not meet. The numbers in this item are T282's. A check fails for REQ-004 (the line at the closing ends), REQ-027 (the enclosure's bound) and REQ-029 (SL's control). No record covers a line of REQ-005, REQ-008, REQ-009, REQ-012, REQ-021, REQ-024, REQ-026 and REQ-031. The notice line of REQ-038 is not met.
- AUD282 names the missing records: rows GZ, LP, T3 and B2 at the partial revisions on which glazing, lamps or wheels already stand; the slot check at seven of the ten readiness configurations and at the crown clearance of 60 mm; the bytes of the inspections of the parameters that the exercises edit, and the inspections at each configuration; the preparation times of the interface additions, of the operation-count repair, of the checks and of the readiness repairs; the measured sessions behind the seconds and tool-call ceilings; the identities and material factors read in Blender, and the extents, identities and factors read in the web viewer; and the notices before the Unreal editor and before the long run of the routine checks.
- RV282 gives the construction behind the line. In every body panel the knot `floor-centre` stands 0.3 mm from the centre plane, "so the underside is open by 0.6 mm along the centre line". At the nose and the tail the floor rises over the lower rounding to the floor of the closing section, where the closure strip begins. CC282 adds that the construction refuses a closing gap below 0.2 mm.
- VA282 left the handling of the slit open: "Whether the slit is narrowed, covered or carried as a known limit is for a later scope, under the owner's decision."
- Row SL reads one window on the front face of the nose, in one of the views. It does not read the tail or the lower rounding (CR282, SV282). It takes as the slot's column the one where the control is darkest against the candidate. In a run at capture, the same dark line in both images was therefore not located, and the candidate passed.
- The owner decided twice on SL's measure on 2026-12-03, before C282's first session: the window lies inside the face, and the dips are taken over every row of the window (OD282).
- In the capture run with six divisions, the two end caps of the enclosure's case had a bound of 1.4593 mm, also above 1.0 mm. With 13 divisions the caps had 0.3117 mm.
- The car's own bounds are close to the target. The largest is 0.8933 mm at the judged sessions' revisions (R282) and 0.898 mm at the readiness configurations (RD282). C282 raised the cabin's section divisions from 29 to 37 to reach them (D282).
- NT282 says of an opening at a closed profile's seam: "It should be refused with a diagnostic." RH6 asks instead that the case works.
- C282's sessions ran `claude-opus-5-5` at effort `medium` through headless Claude Code 2.1.332 on the owner's subscription, with the scope's adapter as the only tool source. The owner authorized six sessions with ceilings on time, tool calls and tokens for each (OD282, MS282).
- C282's readiness needed three runs. The third took 2,159 s for the ten configurations. The scripted runs are no model sessions (RD282).
- The owner approved C282's long and visible runs on the condition that each is announced in a message of its own beforehand (OD282). Two runs started without that notice (R282, finding 10).
- R282 records two findings on the frozen interface that C282 did not repair: `frame_report` gives both halves of a mirrored pair the same extents, and the help topic `materials` describes the material subset in the car's words.
- The Unreal renders of C280 to C282 show streaks that Blender and the web viewer do not show. Their cause is not established (R282).
- The requirements use these memory records (MEM): `memory-c282-closing-ends-show-the-floor-centre-slit`, `memory-c282-prepare-with-every-judged-check`, `memory-c282-plan-a-record-for-each-requirement-line` and `memory-c281-notice-before-a-long-run-is-its-own-message`.
- CUR says of C282's plan tracker: "The plan tracker PLAN-20261203-80D8687F changes only on the owner's invocation."

### Terms

- Stage 3: the static exterior among DR's stages. Its gate is the acceptance decision of T282 REQ-035.
- The exterior: the complete static exterior of the original compact car as C282 prepared it, with five body panels, glazing, lamps, and wheels with tires on C281's arches. The non-car task: C282's task on a small instrument enclosure (NT282).
- The five exercises: the dependent dimension change, the component replacement, the localized appearance change, the invalid edit with its recovery, and the stale revision with its recovery (CR282, section 5).
- The eight areas: exterior completeness, geometry, preservation, agent control, delivery, resources, evidence and review (CR282, section 1).
- Closing end: the place where the two mirrored halves of the body meet at the centre plane, at the nose and at the tail. Closing slot: the declared gap of 0.25 mm that the halves leave there. Closure strip: the part that C282 added to cover the closing slot, from the floor of the closing section to its crown. Lower rounding: the part of a closing end below that floor, where the body turns under to the underside.
- Floor-centre slit: the gap of 0.6 mm that the halves leave along the centre of the floor. It narrows to 0.25 mm on the lower rounding.
- Boundary intended to close: a boundary at which the surface is meant to have no gap. Intentional opening: an opening that the design declares, such as a window or a wheel arch. Unintended opening: any other gap on a boundary intended to close.
- SL: C282's slot check, an image measurement on controlled renders. Control: a copy of the checked object or image with one deliberate defect, used to show that a check can fail. Inconclusive: the state of a measurement whose control was not detected.
- Deviation bound, row T2: the largest distance between a declared surface and its delivered triangle mesh, as `tools/parametric_deviation_bound.py` bounds it independently of the product. Its target is 1.0 mm. Divisions: the tessellation arguments of a loft, in its two directions.
- Seam: the line at which a closed profile begins and ends, at its first knot.
- Coverage matrix: the list of REQ-005, with one entry for each required check at each configuration or revision. Configuration: one set of dimension values at which an object is checked.
- Scripted sequence: the run of REQ-016, by a scripted client and not by a model. Readiness: the checkpoint of REQ-017 and REQ-018 before the first model session.
- Model session, judged session: one conversation of an AI model whose client is connected to the adapter, counted against the session allowance. A scripted client is no model session.
- Candidate: the corrected prepared projects, the checks, the interface and the criteria that the fresh sessions use. Frozen: recorded by hash before the first judged session and unchanged afterwards (REQ-019).
- Public interface: the concise authoring interface `ontokin.author/0.2`, or its compatible successor, with its operations as the MCP adapter lists them. MCP is the Model Context Protocol, by which a model's client lists and calls tools.
- Host: the scope's local development session with its workers. Prepared project: a project with its component definitions that the host supplies before the sessions.
- Ordinary limits: 100,000 operations and 30,000 ms for one request. The other limits of row RS: 4,000,000 tessellation units, 2,000,000 triangles for a scene and 200,000 for one geometry, 268,435,456 bytes each for mesh memory and for a GLB, and 16,384 bytes for one tool result (CR282).
- Director, reviewer and integrator: the roles of ROLE.md.

### State observed at capture

- The remote main is `9f3fe480797246c4612661d74e81fe20513bec0b`, by `git ls-remote`, and the clone's remote-tracking ref equals it. The clone's main is at `0aa39fe81ae30c0c27919fa0f7d5a3aeacaca968`, the commit of C282's opening records, 84 commits behind. The working tree is clean, and there is no stash.
- Four other worktrees exist under `../OntoKin-worktrees/`: `c279-integrate`, `c279-review` on the branch `work/c279-review-repair`, `c280-integrate` and `c281-integrate`. The remote has no branch besides main.
- GitHub shows no open pull request and one open issue, 314.
- CUR names C282 as the latest task, no active task and no execution mode. Its next action awaits the owner's direction.
- The catalog of requirements documents holds 15 documents, all approved. Its files are the same at the clone's main and at the remote main.
- C282's prepared projects `examples/authoring/static-exterior` and `examples/authoring/instrument-enclosure`, its checks and its three interface additions are integrated as development. Nothing of this scope exists yet: no corrected project, no coverage matrix and no task record.

## In scope

- The frame of the work: the owner's selection, the task record in local mode, the box of at most three working days, the preservation of C282's records and the reconciliation of issue 314.
- One executable coverage matrix of the acceptance contract, with the rule that a missing, skipped or inconclusive result blocks readiness.
- Four repairs: the unintended opening at the car's closing ends, the visual check of the closing ends with its controls, the product's handling of an opening at a closed profile's seam, and the enclosure's tessellation. With them, a reusable geometric check of the boundaries that are intended to close.
- The complete scripted sequence through the public interface, the readiness record and an independent review of it, all before any model session.
- A frozen candidate, and fresh judged sessions under a session allowance of the scope's own: the construction of the exterior, the five exercises and the non-car task.
- The acceptance procedure of T282 for the new candidate: the rows on every accepted revision, a separate visual review, deliveries checked in three destinations, resource measures, a complete evidence record, one result table and an independent review.
- A record of effort in five categories.
- One decision among three outcomes, with the reassessment of comparison readiness, and the handling of a miss.
- The checks, the integration and the closing records.

Affected at capture, by name: `ontokin/parametric/` and the parametric specification for the seam, and for the closing repair if it needs a product change; `examples/authoring/` for corrected prepared projects in new directories; new checks, tests, records and manifests at places that the plan chooses; `STATUS.md` and `docs/workflow/CURRENT.json`; a new task directory under `docs/workflow/tasks/`; GitHub issue 314; a directory beside the clone for generated outputs; and the owner's Mac, for the pinned Blender 5.2.5, the installed Unreal Engine 5.8.4 editor and the model's client.

## Out of scope

- Selecting this scope, and every other decision that belongs to the owner. This document records no selection, no choice of model and no authorization of a model session.
- A plan for this work and its execution. Each needs its own instruction from the owner.
- Any change of C282's records, examples, prepared projects, scripts or judged evidence, and any record written afterwards for a line that C282 left without one.
- Additional cosmetic detail, textures, transparent glazing and emissive lamps.
- Opening panels, interiors and vehicle physics. Authored motion and engine simulation, which are DR's stages 4 and 5.
- Broad performance expansion. Raising an ordinary limit, a tessellation limit, the result bound, or the session allowance once it is authorized. Loosening the target of 1.0 mm.
- A new geometry kernel, a general Boolean or trimming kernel, Manifold and OpenCASCADE.
- A reduction of the demonstration: a smaller exterior, fewer exercises or no non-car task.
- A redesign of the exterior's surfaces or of the wheel arches beyond what the closing repair needs, and a second non-car object.
- Changes of the public interface that no requirement of this document needs. The two interface findings that C282 recorded, on `frame_report` and on the help topic `materials`, are not repaired here.
- The repair of main's known baseline failures, of the animated `rack-100` export and of other historical regressions.
- The formal comparison with direct Blender/Python: its planning, its admission, its decision rule and its runs. RH6's section 5 describes it as what follows a pass.
- A change of the Unreal Engine pin, any claim of Unreal support, and engine physics.
- Hosted CI, and any paid execution that the owner has not authorized.
- Claims of an advantage over another workflow, of destination support, of exact geometry, of a release or of product acceptance.
- Committing or publishing this document.

## Task requirements

### REQ-001 — Work starts in local mode under scope records of its own, after the owner's selection
- Requirement: The scope runs in local mode on the owner's persistent clone, with its own task record, branch and records directory. These are created only after the owner selects the scope for execution. The clone's main is then brought to the remote main and reconciled with the revision that RH6 reviewed.
- Source: AG, "Execution modes"; DR: "Stage 1U and stages 2 to 5 each need their own requirements and the owner's selection; none is started by this record."; CUR: the next action awaits the owner's direction.
- Source: D282: "The choice is the owner's explicit new decision. No further session or working day is used without it."; T282 REQ-001 and T281 REQ-001 as precedent.
- Acceptance: The task record names execution mode `local`, the base revision with its `git ls-remote` observation, and this document's ID, revision and SHA-256.
- Acceptance: The opening record lists every difference between the base revision and `9f3fe480797246c4612661d74e81fe20513bec0b` in a file that this document cites, or says that there is none.
- Acceptance: No task record, branch or worktree for the scope exists before the owner's selection. The approval of this document is not that selection.
- Depends on: None.

### REQ-002 — One bounded scope, boxed at three working days at most, with a readiness checkpoint before any model run
- Requirement: The correction and the qualification together are one bounded scope with a box of at most three working days. The readiness checkpoint of REQ-017 and REQ-018 comes before any model session. The box is a scope-control limit, not a promise that the work fits it.
- Source: RH6 section 3, step 5: "I would propose a **three-working-day maximum for the correction and qualification**, with a readiness checkpoint before any model run. This is a planning recommendation, not an estimate that the work is guaranteed to fit."
- Source: DR, "Time boxes": "A missed time box should produce a smaller result or an explicit revised technical decision, not an automatic extension of the same infrastructure task."; T282 REQ-002 as precedent.
- Acceptance: The plan states the box in working days as a scope-control limit. The task record says how a working day is counted, and counts the days used.
- Acceptance: When the box is exhausted before the decision, the scope closes under REQ-030, and no further work starts without the owner's recorded decision.
- Depends on: REQ-001

### REQ-003 — C282's outcome and evidence are preserved, and the new result belongs to the new candidate
- Requirement: C282's records, scripts, examples, prepared projects and judged evidence keep their bytes, as do the records of the earlier scopes. Each corrected prepared object is a new project in a directory of its own, and every result of this scope is recorded as a result of the new candidate. No record that C282 lacks is written afterwards as if it had been made at the time.
- Source: RH6 section 3, step 4: "Preserve C282’s outcome and evidence. The new result belongs to the new candidate. Historical missing preparation times or missed notices cannot be recreated as if they had been recorded at the time."
- Source: AG, "Preserve meaning and evidence": "Preserve product/semantic/foundation/diagram/maintenance history, archive hashes and failed evidence; record new decisions/results separately."; T282 REQ-003 and T281 REQ-009 as precedent.
- Acceptance: A preservation record shows that `docs/engineering/stage3-static-exterior-c282/`, the directories of C279 to C281 under `docs/engineering/` and every existing project under `examples/authoring/` are byte-identical between the base revision and the candidate.
- Acceptance: C282's judged revision, delivered again at the candidate, has the GLB and the sidecar that R282 records for it, `abb80e81…f0bf` and `ffa460fc…c643`. A difference is reported with its cause and is decided under REQ-031 before integration.
- Acceptance: A record lists every difference between each corrected prepared project and the project of C282 that it derives from, each with the requirement of this document that needed it.
- Acceptance: The report leaves C282's missing preparation times and missed notices as C282's records state them.
- Depends on: REQ-001

### REQ-004 — Issue 314 is reconciled with the closed scope
- Requirement: GitHub issue 314, the scope issue of C282, is brought into agreement with C282's closing records. It is closed with a statement of the recorded result, the failed gate included. This corrects a closing record and is no development milestone.
- Source: RH6 section 6: "One small housekeeping item should accompany the next work: **issue #314 is still open while the repository records C282 as closed**. Reconcile the issue with the completed scope and preserve the failed-gate result. This should be a closing-record correction, not another development milestone."
- Source: G: issue 314 is open and was last changed at 2026-12-04T00:02:38Z, while ST and CUR record C282 as complete. The issues of the earlier scopes are closed.
- Acceptance: Issue 314 is closed with a comment which says that C282 is complete, that stage 3's gate is not passed, and where the decision, the report and the audit are.
- Acceptance: The opening record of this scope names that comment. No file of C282's directory or task record changes for it.
- Depends on: REQ-001

### REQ-005 — One executable coverage matrix states the whole acceptance contract
- Requirement: One coverage matrix, in a form that a script can evaluate, turns the acceptance contract into entries. Each entry names a required check, the configuration or revision that it applies to, and the evidence that it must produce. The matrix covers the full acceptance contract of the candidate: every check that T282 requires at readiness or on an accepted revision, the lines that C282 left unmet among them, and every row and rule of this scope's criteria record.
- Source: RH6 section 3, step 1, under the heading "Turn the unmet requirements into one executable coverage matrix": "The matrix should identify each required check, the configuration or revision it applies to, and the evidence it must produce."
- Source: RH6 section 3, step 1: "At minimum, cover:" with the items "Initial and edited car dimensions.", "Initial and edited enclosure dimensions.", "Relevant partial assemblies once glazing, lamps, or wheels exist.", "Both closing ends and all required visual configurations.", "The actual earlier shell configuration with **60 mm crown clearance**.", "Inspection response sizes and execution resources." and "Required destination observations."
- Source: RH6 section 2, the row "Incomplete evidence coverage" of its table: "The readiness process did not cover the full acceptance contract."; D282, "Unmet requirements"; AUD282, "Summary of verdicts"; MEM, `memory-c282-plan-a-record-for-each-requirement-line`.
- Acceptance: The matrix is committed before the scripted sequence of REQ-016 runs. A record maps each requirement of T282 that has an unmet line (T282 REQ-004, REQ-005, REQ-008, REQ-009, REQ-012, REQ-021, REQ-024, REQ-026, REQ-027, REQ-029, REQ-031 and REQ-038) to its entries, or says why the line needs none in this scope.
- Acceptance: The matrix holds at least these configurations of the car: every state that an exercise starts from or reaches, the ends of each admitted range, and the wheelbase of 2,600 mm with an overall height of 1,450 mm and a crown clearance of 60 mm. It holds the enclosure at its starting width, after its width edit and after its replacement.
- Acceptance: The matrix covers at least these checks: every row of the criteria record at each of these configurations and states; both closing ends, by the geometric check and by the visual check, at every configuration of the car; each partial assembly on which glazing, lamps or wheels already stand, with the rows that judge them; the bytes of every inspection that the construction and the exercises need; the execution resources of REQ-025; and each destination observation of REQ-024.
- Acceptance: Each entry names the evidence file and the field in which its result must appear.
- Depends on: REQ-001

### REQ-006 — A missing, skipped or inconclusive required result blocks readiness
- Requirement: Readiness passes only when every entry of the matrix has its evidence with a passing result, or is marked not applicable with a stated reason. A required result that is missing, skipped or inconclusive prevents readiness from passing, and no generated summary reports a pass over absent evidence.
- Source: RH6 section 3, step 1: "**Missing, skipped, or inconclusive required results should prevent readiness from passing.** A successfully generated summary should not conceal absent evidence."
- Source: RH6 section 3, step 3, the row "Complete coverage": "Every required readiness entry has evidence or an explicitly justified non-applicable result."
- Acceptance: A committed script evaluates the matrix against the evidence files and gives each entry one state: passed, failed, missing, skipped, inconclusive, or not applicable with its reason. Its overall result is a pass only when every entry is passed or not applicable.
- Acceptance: A focused test shows that the script reports no pass when an evidence file or field is absent, when a check was skipped, and when a result is inconclusive.
- Acceptance: Each entry that is not applicable carries its reason in the matrix, and the reviewer of REQ-018 reads these reasons.
- Depends on: REQ-005

### REQ-007 — The matrix is applied twice
- Requirement: The matrix is evaluated first on the scripted sequence of the preparation and then on the revisions that the fresh model sessions actually produce.
- Source: RH6 section 3, step 1: "Use this matrix twice: first for the scripted preparation sequence, then for the actual revisions produced during the fresh model sessions."
- Acceptance: The readiness record holds the first evaluation, made before any session. The result record holds the second, made on every revision that a judged session accepted, the partial revisions included.
- Acceptance: The second evaluation uses the same script and the matrix as frozen under REQ-019. An entry that applies to only one of the two evaluations says so.
- Depends on: REQ-006

### REQ-008 — The car's closing ends hold no unintended opening
- Requirement: A repair of the construction closes the unintended opening at the car's closing ends, at the nose and at the tail, the lower rounding included. A boundary that is intended to close holds no unintended opening. Windows, wheel arches and other intentional openings keep their meaning, and no panel is turned into a closed solid for this.
- Source: RH6 section 2, A: "I recommend repairing the intended closing boundary and checking it geometrically as well as visually." and "That does **not** require making every car panel a closed solid. The project deliberately uses open surfaces and declared openings. The requirement should be precise: **a boundary intended to close must not contain an unintended opening**. Windows and other intentional openings must retain their meaning."
- Source: RH6 section 2, A: "Narrowing the gap until one camera stops resolving it would leave the underlying construction problem unresolved."; RH6 section 3, step 2: "Close the unintended opening at the car’s intended closing boundaries."
- Source: D282, blocker 1; RV282, finding R1; CC282; MEM, `memory-c282-closing-ends-show-the-floor-centre-slit`.
- Acceptance: Before the scripted sequence runs, the criteria record names every boundary of the exterior that is intended to close and every intentional opening. It names both closing ends as intended to close over their whole height, from the crown through the lower rounding to the floor. It names the rest of the floor's centre line as one or the other, with the reason.
- Acceptance: A design note says what changed in the construction and why no opening remains at the closing ends. The repair does not consist of a narrower gap, another camera or another threshold.
- Acceptance: The geometric check of REQ-009 and the views of REQ-011 pass at both closing ends at every configuration of the car in the matrix.
- Acceptance: A product change that the repair needs follows REQ-015 and REQ-031.
- Depends on: REQ-005

### REQ-009 — A geometric check answers whether an intended boundary is closed
- Requirement: A geometric check reads the delivered geometry and reports whether a boundary that is declared as intended to close holds an opening. The check is reusable: it takes the declared boundaries as its input and holds no name of the car or of the enclosure.
- Source: RH6 section 2, B: "**Does the geometry contain an unintended opening?** Answer this with a geometric check."; RH6 section 2, A: "A geometric check of the affected boundary." and "Checks across the dimensions used by the editing exercises."
- Source: RH6 section 3, step 2: "A reusable check for an intended boundary or a supported seam case is more valuable than another special arrangement that works only for the current example."; T282 REQ-029 on checking each decisive check.
- Acceptance: Before the scripted sequence runs, the criteria record states what the check reads, how it measures an opening, and its threshold.
- Acceptance: The check passes at both closing ends at every configuration of the car in the matrix, and at every accepted revision of the judged sessions on which the closing ends exist.
- Acceptance: Its control, the same exterior with the repair removed, fails the check at both closing ends at every configuration of the car in the matrix.
- Acceptance: The check reports the intentional openings that the criteria record names, and counts none of them as a failure.
- Depends on: REQ-008

### REQ-010 — The visual check detects bright and dark lines, and an undetected control makes it inconclusive
- Requirement: The visual check of the closing ends answers whether the intended surface shows an unacceptable line or shading discontinuity. It detects a line that is brighter than its surroundings as well as one that is darker. Where its deliberately defective control cannot be detected, the measurement is inconclusive, and an inconclusive measurement blocks readiness.
- Source: RH6 section 2, B: "**Does the intended surface show an unacceptable line or shading discontinuity?** Answer this with controlled renders." and "For the visual check, require detection of the relevant bright and dark defects. Cover the front and rear regions, including the lower rounding. If the defective control cannot be detected, classify that measurement as **inconclusive** and block readiness."
- Source: RH6 section 2, B, the two limitations: "A bright line produces a negative “darkness” measurement and can pass." and "The function reports `measurable=True` even when its defective control produces no detectable signal." G: both were reproduced at capture with `measure` of SV282.
- Source: RH6 section 3, step 3, the row "Qualified visual check": "Acceptable controls pass; deliberately defective controls are detected wherever required."; D282, blocker 2.
- Acceptance: On synthetic images, the measure fails a candidate with a bright line and a candidate with a dark line, each of the strength that the criteria record declares as detectable. Given a control in which no defect can be detected, it reports the measurement as inconclusive.
- Acceptance: At every declared framing and at every configuration of the car in the matrix, an acceptable control passes, and each deliberately defective control, the bright one and the dark one, is detected. A framing or configuration at which a defective control is not detected has the state inconclusive in the matrix.
- Acceptance: The measure never passes a candidate on the ground that the control shows nothing.
- Depends on: REQ-005

### REQ-011 — The views cover both closing ends, and the camera and the measure are declared before the fresh run
- Requirement: Controlled renders cover the front and the rear closing end, each with its lower rounding, at every configuration of the car in the matrix. The cameras and the measurement procedure are declared before the scripted sequence runs, and no framing is chosen after a result has been seen.
- Source: RH6 section 2, B: "The camera and measurement procedures should be declared before the fresh run. Choosing a favorable framing after seeing the result would weaken the test."; RH6 section 2, A: "Matched before-and-after views of both closing ends." and "Coverage of the lower rounding where the defect appears."
- Source: CR282, the rubric's criterion on openings: "The closing ends show no line or slot under the judged framing or a fresh one."; T282 REQ-009; AUD282 on T282 REQ-009 and REQ-026.
- Acceptance: The criteria record gives each camera, each measured region and the measure with its threshold, and its commit precedes the first render of the scripted sequence.
- Acceptance: Matched views, with one camera and one scale for each pair, show both closing ends before the repair, in C282's construction, and after it. They are made at every configuration of the car in the matrix, among them the wheelbase of 2,600 mm with a crown clearance of 60 mm.
- Acceptance: No view of the repaired exterior shows a line or slot at either closing end, by the measure of REQ-010 and by the reading of the views under REQ-023.
- Acceptance: A change of a camera, a region or the measure after the first render is recorded with the owner's decision, and the earlier results are kept.
- Depends on: REQ-008, REQ-010

### REQ-012 — An opening that begins at a closed profile's first knot tessellates
- Requirement: The product's loft handles an opening that begins at the first knot of a closed profile, which the recipe's validation admits. The same closed profile gives the same surface and the same opening boundaries in every order of its knots that the validation admits.
- Source: RH6 section 2, D: "**I would include this narrow backend repair in the follow-up scope.** A valid closed profile should not stop working because its starting knot moves to an allowed opening boundary. A focused regression case should exercise that equivalence and verify the resulting opening boundaries. Merely keeping the example’s workaround would leave the product defect in place."
- Source: RH6 section 2, D: "Recipe validation permits this opening, but the backend’s seam construction accesses a patch that the opening removed." G: reproduced at capture, with `OKA-E-INTERNAL` from the interface and `KeyError((1, 0))` in the backend; NT282, "Preparation notes"; R282, finding 3.
- Acceptance: A regression case builds one loft from one closed profile in each cyclic order of its knots that the validation admits, the order that starts at the opening's first knot included. Every such order is accepted, and none ends in `OKA-E-INTERNAL`.
- Acceptance: The case compares the orders on the delivered geometry. The surfaces agree within the existing tolerance of row T6, 0.00001 m, and each delivery has the opening's boundary curves at the same places.
- Acceptance: The independent GLB checker passes on each order's delivery, with free edges only on declared boundary curves.
- Acceptance: The parametric specification says that such an opening is valid, and the change is recorded with its compatibility decision under REQ-031. A refusal with a diagnostic does not meet this requirement.
- Depends on: REQ-001

### REQ-013 — The enclosure's tessellation meets the unchanged 1.0 mm bound
- Requirement: The prepared enclosure is tessellated so that the independent deviation bound of every part is at most 1.0 mm at the starting width and after each declared change. The target of 1.0 mm does not change.
- Source: RH6 section 2, C: "**13 × 13 is a promising candidate setting, not a completed fix.** The complete source-to-export path, other components, normals, and resource limits still need validation." and "Keep the 1 mm requirement unchanged."; RH6 section 3, step 2: "Select and verify sufficient enclosure tessellation."
- Source: NC282, "The failed bound (T2)"; D282, blocker 3. G: the capture run gave 0.7000 mm and 0.9219 mm for the case with 13 divisions, and 1.0817 mm after the width edit with 12.
- Acceptance: `tools/parametric_deviation_bound.py` passes for every region of every part of the enclosure in each state that the non-car task reaches: assembled, widened to 300 mm, and with the knob replaced.
- Acceptance: With the selected setting, the complete path from source to export passes for the whole enclosure: the independent GLB checker, the normal rows, the Khronos validator and the limits of row RS.
- Acceptance: The record gives the selected divisions, the bounds that they produce and the reason for the selection.
- Depends on: REQ-001

### REQ-014 — The independent deviation bound is part of the preparation of every prepared object
- Requirement: The preparation of each prepared object runs the independent deviation bound in its own scripted sequence, for the starting object and for each declared change, so that a bound above the target is found before any session.
- Source: RH6 section 2, C: "The next task should make this quality check part of preparation for both the starting object and its declared edits." and "The preparation script ran the GLB verifier but omitted this independent deviation check. That allowed a predictable failure to survive until after the model sessions."
- Source: RH6 section 3, step 3, the row "Certified geometry": "Independent deviation bounds meet the unchanged target for the car and enclosure configurations."; MEM, `memory-c282-prepare-with-every-judged-check`.
- Acceptance: The scripted sequence of REQ-016 runs the bound at every configuration of the car and in every state of the enclosure that the matrix names, and each bound is at most 1.0 mm.
- Acceptance: The matrix holds an entry for the bound at each of these, so that a run that was left out shows as missing under REQ-006.
- Acceptance: Every other row that judges a delivery of the judged sessions also runs in the scripted sequence.
- Depends on: REQ-005, REQ-013

### REQ-015 — Repairs are general where the defect is general
- Requirement: Each repair is made at the level of its defect. A defect of the product is repaired in the product, for every source that meets it. A defect of one prepared object is repaired in that object. Product code holds no branch for the car or for the enclosure, and the geometry kernel is not replaced.
- Source: RH6 section 3, step 2: "Keep the implementation general where the defect is general. Avoid car-name or enclosure-name branches in product code. A reusable check for an intended boundary or a supported seam case is more valuable than another special arrangement that works only for the current example." and "A replacement geometry kernel is not required by the evidence currently available. These failures have identifiable local causes."
- Source: DR, decision 4: "A limited native curve and surface implementation first; Manifold optionally, for demonstrated closed-solid Boolean operations; OpenCASCADE deferred for this milestone."; T282 REQ-027.
- Acceptance: A search of the product code under `ontokin/` finds no name of the classes, components or parameters of the car's or the enclosure's projects, and the review of REQ-027 finds no code path that serves only one of them.
- Acceptance: The decision record lists each repair of this scope as a repair of the product, of a check or of one prepared object, with its cause.
- Acceptance: No Boolean kernel, Manifold or OpenCASCADE enters, and `dependencies = []` holds at the candidate.
- Depends on: REQ-001

### REQ-016 — The complete scripted sequence runs through the real public interface before any model session
- Requirement: Before any model session, a scripted client performs the complete sequence through the public interface: the construction of the exterior from the corrected starting project, each of the five exercises with both refusals, and the construction, the width edit and the replacement of the non-car task. Fresh outputs of every revision that it reaches are validated.
- Source: RH6 section 3, step 3, under the heading "Run the complete scripted sequence before using a model": "Exercise construction and the declared edits through the real public interface. Validate the fresh outputs."
- Source: T282 REQ-026; RD282 as precedent: "Every run here is a scripted client of the concise interface in process (the production code that the adapter serves)."
- Acceptance: The sequence uses only operations of the public interface, on the production code that the adapter serves. It is no model session and counts against no session allowance.
- Acceptance: Every revision that the sequence reaches is delivered fresh as GLB and sidecar and is judged by every row that the matrix names for it, the partial assemblies included.
- Acceptance: The sequence reaches every configuration of the matrix, among them each state that an exercise starts from or reaches, the ends of each admitted range, and the wheelbase of 2,600 mm with a crown clearance of 60 mm.
- Depends on: REQ-005, REQ-008, REQ-012, REQ-013

### REQ-017 — The readiness record establishes six results before any model session
- Requirement: A dated readiness record establishes six results before the first model session: correct closing construction, a qualified visual check, certified geometry, safe editing, complete coverage and acceptable resource use.
- Source: RH6 section 3, step 3: "The readiness result should establish:" with the table that the section "Captured user intent" reproduces.
- Source: RH6 section 3: "I would strengthen it by making **complete, independently reviewed readiness evidence the first checkpoint**."; T282 REQ-026.
- Acceptance: Correct closing construction: the geometric check of REQ-009 and the views of REQ-011 pass at every configuration of the car in the matrix.
- Acceptance: Qualified visual check: REQ-010 holds at every declared framing and at every configuration of the car in the matrix, with no measurement inconclusive.
- Acceptance: Certified geometry: the independent deviation bounds of REQ-014 are at most 1.0 mm for every configuration of the car and every state of the enclosure.
- Acceptance: Safe editing: in the scripted sequence the invalid edit and the stale edit are refused with the accepted revision and its artifacts unchanged, and the preservation row PR passes after each valid edit against its declaration.
- Acceptance: Complete coverage and acceptable resource use: the script of REQ-006 reports a pass, and REQ-025 holds for the whole sequence.
- Acceptance: The record also gives the host's preliminary visual assessment and says that it is the host's assessment, not the gate's judgment. No model session starts while one of the six results lacks a passing verdict.
- Depends on: REQ-006, REQ-009, REQ-011, REQ-014, REQ-016

### REQ-018 — An independent reviewer examines the readiness evidence and the images before any model session
- Requirement: A separate reviewer examines the readiness evidence and the images before the first model session. No model session starts until that review has accepted readiness.
- Source: RH6 section 3, step 3: "This is a useful place for independent review. Have the reviewer examine the readiness evidence and images **before** the model sessions begin." and "That should reduce repeated sessions caused by preparation defects."
- Source: WF, ROLE: "Independence requires an actual separate worker inspecting the candidate."; RV282, whose finding R1 saw the line at the closing ends only after C282's sessions.
- Acceptance: The record of the readiness review names the reviewer, the inspected commit, the evidence files and the images that were read, and gives a verdict for each of the six results of REQ-017.
- Acceptance: The reviewer records what the images of both closing ends show before it reads the host's assessment of them.
- Acceptance: Every mandatory finding is closed by a change, after which the affected checks run again and the reviewer reads the changed parts again, or by the owner's recorded decision. The first model session starts only after the record states acceptance.
- Acceptance: A self-review does not meet this requirement.
- Depends on: REQ-017

### REQ-019 — The candidate is frozen before the first judged session
- Requirement: Before the first judged session the candidate is frozen: the corrected prepared objects, the qualified checks, the interface, the criteria, the configurations with the matrix, and the budgets. The fresh run uses exactly these.
- Source: RH6 section 3, step 4, under the heading "Freeze the candidate, then run fresh judged sessions": "The fresh run should use the corrected prepared objects and qualified checks, with the interface, criteria, configurations, and budgets fixed beforehand."
- Source: T282 REQ-013 and REQ-028; MS282 as precedent, with its sections "The interface, frozen" and "The criteria, fixed".
- Acceptance: A record committed before the first session holds the SHA-256 of each prepared project's bundle, of each file of the criteria record, of the matrix and of each check script. It also holds the interface's identifier with one hash of its tool list, schemas, card and help, and the budgets of REQ-020.
- Acceptance: The criteria record takes over the eight areas, the visual rubric, the rows with their thresholds, the declarations of the exercises and the task sheet of C282's criteria record. It lists every difference from that record with its reason. The existing tolerance rows keep their values.
- Acceptance: After the first judged session starts, no criterion, tolerance, threshold, rule, configuration or budget is added, removed or loosened without the owner's recorded decision. The decision record shows the hashes unchanged, or lists each change with that decision.
- Acceptance: Every judged session is served the one frozen interface, and each session's record holds the hash that it was served. No model session can read or write the criteria record or the matrix.
- Depends on: REQ-018

### REQ-020 — A session allowance of the scope's own, authorized by the owner before the first session
- Requirement: The scope has a session allowance of its own. Nothing of C282's allowance is carried forward, its unused contingency session included. How many sessions the scope may use, which model performs them, through which client, with which settings, at whose cost and under which ceilings is the owner's recorded choice, made before the first session.
- Source: RH6 section 3, step 4: "C282 is closed. Its unused contingency session should not quietly become an extension of that scope; the follow-up needs its own bounded plan and session allowance."
- Source: D282: "No further session or working day is used without it."; T282 REQ-023 and REQ-024; OD282 and MS282 as precedent; AG: "Do not wait for hosted CI, retry blocked jobs or enable paid execution."
- Acceptance: The plan proposes the allowance with its split and its reasons. A record made before the first session names the model, the client and its version, the settings that the client exposes, how a session starts, what a session can see besides the interface, and the owner's authorization with its date and its ceiling.
- Acceptance: That record gives each session's ceilings on tokens, elapsed seconds and tool calls. It names the measured sessions that each ceiling is derived from, and says for each ceiling whether the launcher enforces it or the account checks it afterwards.
- Acceptance: The ledger lists every session of the scope. A failed, repeated or interrupted session counts against the allowance, and the ledger never passes it. If the authorization includes a contingency session, the record says beforehand what it may be used for.
- Acceptance: No API key is read or used. A scripted client is no model session. The committed account holds no account identifier, email address or home-directory path.
- Depends on: REQ-001

### REQ-021 — The model constructs the exterior and carries out the five exercises afresh
- Requirement: In fresh judged sessions a model constructs the corrected exterior from a starting revision that holds no assembled exterior, and carries out the five exercises on it. At least two of its successful edits exercise dependencies or component structure.
- Source: RH6 section 3, step 4: "Retain the five editing exercises and the non-car task. They test distinct capabilities, and the non-car task is particularly valuable: it checks whether progress extends beyond a carefully prepared car."
- Source: T282 REQ-014 to REQ-020 and REQ-022; CR282, section 5; DR, stage 3: "The model can create and make meaningful localized edits without routine manual mesh surgery. Comparison readiness is reassessed here."
- Acceptance: The acceptance of T282 REQ-014 to REQ-020 and of T282 REQ-022 holds for the new candidate and its sessions.
- Acceptance: The declarations of the exercises are computed for the corrected project before the first session and are part of the frozen criteria record.
- Acceptance: No result of C282's sessions is counted as a result of this scope.
- Depends on: REQ-019, REQ-020

### REQ-022 — The non-car task is performed afresh through the same interface
- Requirement: In one fresh judged session a model performs C282's non-car task on the corrected enclosure, through the interface that serves the car's sessions: the construction, the width edit, the replacement, a comparable preview and a checked delivery.
- Source: RH6 section 3, step 4: "Retain the five editing exercises and the non-car task. They test distinct capabilities, and the non-car task is particularly valuable: it checks whether progress extends beyond a carefully prepared car."
- Source: T282 REQ-027; NT282; DR, resume condition: "complete a non-car task through a stable tool interface"
- Acceptance: The acceptance of T282 REQ-027 holds for the new candidate. The fresh GLB and sidecar of every revision that the session accepted pass the applicable artifact checks, the independent bound T2 of 1.0 mm among them.
- Acceptance: The task sheet says what differs from C282's task sheet, or that nothing does.
- Acceptance: The records call the result a transfer check on one small object and claim no general support from it.
- Depends on: REQ-019, REQ-020

### REQ-023 — The unchanged criteria judge every accepted revision
- Requirement: The rows, tolerances and thresholds of the frozen criteria record judge every revision that a judged session accepted and every configuration of the matrix. The independent deviation bound stays at 1.0 mm, each decisive check is shown to fail on a control that violates it, and the visual review stays a separate check under controlled views.
- Source: RH6 section 3, objective: "**Objective:** Obtain a trustworthy Stage 3 result for the existing static exterior and non-car task, with the current accuracy and execution limits preserved."; RH6 section 3, step 1: "Relevant partial assemblies once glazing, lamps, or wheels exist."
- Source: T282 REQ-028, REQ-029 and REQ-030; CR282, section 4: "For each decisive row (B2, G1, SB, GZ, LP, SL, PR), a control with a deliberately violated value must fail at the judged revision as declared"; AUD282 on T282 REQ-005, REQ-008 and REQ-029.
- Acceptance: The acceptance of T282 REQ-029 and REQ-030 holds for the new candidate, with the geometric check of REQ-009 and the visual check of REQ-010 among the decisive checks.
- Acceptance: Every row that applies to a partial revision runs on it: the rows of glazing, lamps and wheels from the first revision on which such a part stands. The result table says for each row at which revisions it ran.
- Acceptance: Each decisive check's control fails as declared at the judged revision, in every framing and configuration that the criteria record requires for it. A control that does not fail there is reported as it is, and its check does not pass.
- Acceptance: The Director records what each view shows before giving a verdict, and no measurement passes a visual judgment.
- Depends on: REQ-019

### REQ-024 — Fresh deliveries reproduce the accepted source, with every required destination observation
- Requirement: Each accepted revision is delivered fresh and repeatably. The judged exterior is checked in Blender, in the web viewer and by one import through C278's Unreal route, in that order. Every observation that the contract requires of a destination has its record, and every destination-specific loss or defect is reported.
- Source: RH6 section 3, step 1: "Required destination observations."; RH6 section 2, the row "Incomplete evidence coverage" of its table.
- Source: T282 REQ-031; AUD282 on T282 REQ-031: no record of the identities or material factors read in Blender, nor of the extents, identities or factors read in the web viewer.
- Acceptance: The acceptance of T282 REQ-031 holds for the new candidate.
- Acceptance: The destinations record holds, for each of the three destinations, the extents, the identities and the material factors as read in that destination, and how the glazing and the lamps show. An observation that a destination cannot give is recorded as not obtainable with its reason, and the matrix marks it not applicable with that reason.
- Acceptance: The streaks that the Unreal renders of C280 to C282 show are reported again if they appear.
- Acceptance: The owner is told before the Unreal editor starts, under REQ-032. No engine physics enters the scope.
- Depends on: REQ-023

### REQ-025 — The repaired geometry stays within the unchanged limits, and its margin is measured
- Requirement: The repaired exterior and the enclosure with its new tessellation stay within the existing limits on operations, time, tessellation and outputs, and no limit is raised. The margin under the operation ceiling is measured for the repaired geometry before the sessions.
- Source: RH6 section 4: "There is also limited operation-budget margin. The largest recorded request used **95,176 of 100,000 operations**, leaving approximately **4.8% headroom**. That is a pass, but I would treat it as a reason to measure the repaired geometry carefully before adding detail. It is not a reason to raise the ceiling automatically."
- Source: RH6 section 3, step 3, the row "Acceptable resource use": "The full sequence remains inside the existing operation, time, and artifact limits."; T282 REQ-032; CR282, row RS; DR: "the ordinary source ceilings of **100,000 operations and 30,000 ms**"
- Acceptance: The readiness record gives the counted operations and the elapsed time of every request of the scripted sequence. For every revision it gives the tessellation units, the triangles, the mesh memory, the GLB size and the largest tool result. Each value stands beside its limit of row RS.
- Acceptance: Every value is within its limit. The record states the margin of the largest request under 100,000 operations, beside C282's 95,176.
- Acceptance: The same measures are recorded for every request and revision of the judged sessions. The preservation record shows that no ceiling, budget or limit was raised and that the target of 1.0 mm did not change.
- Acceptance: A need to raise a limit stops the work on that point and is reported as a blocker under REQ-030.
- Depends on: REQ-016

### REQ-026 — Every judged attempt is in the result record, and one result table is derived from it
- Requirement: Every judged attempt, failed tool call, retry, rejected candidate and intervention appears in the result record. One result table is derived by a script from the executed checks and the session records.
- Source: T282 REQ-025 and REQ-033; CR282, section 1, the area of evidence: "Every judged attempt, failed tool call, retry, rejected candidate, and intervention appears in the result record."
- Source: RH6 section 3, step 1: "A successfully generated summary should not conceal absent evidence."
- Acceptance: The acceptance of T282 REQ-025 and REQ-033 holds for the new candidate.
- Acceptance: The table has a row for the second evaluation of the matrix under REQ-007. A row whose evidence is missing, skipped or inconclusive shows that state and is not shown as passed.
- Depends on: REQ-021, REQ-022

### REQ-027 — A separate reviewer rebuilds the result and reruns the decisive checks
- Requirement: After the sessions a separate reviewer rebuilds the delivered result from the recorded inputs, reruns the decisive checks and gives verdicts of its own for the eight areas.
- Source: T282 REQ-034; CR282, section 1, the area of review: "A separate reviewer rebuilds the delivered result and reruns the decisive checks from the recorded inputs."; WF, ROLE.
- Acceptance: The acceptance of T282 REQ-034 holds for the new candidate. The checks that the reviewer runs itself include the geometric check of REQ-009, the visual check of REQ-010 and the matrix script of REQ-006.
- Acceptance: The reviewer of the result is the reviewer of REQ-018 or another separate worker. It is never the session that prepared the candidate.
- Depends on: REQ-026

### REQ-028 — Effort is recorded in five separate categories as the work is done
- Requirement: The scope records its effort separately for five categories: work that creates a reusable capability, work that only prepares one object, corrections required when that object's dimensions change, the model's execution and recovery, and validation and review. Times are recorded when the work is done and are not derived afterwards from commit times.
- Source: RH6 section 4: "For the next scope, record separately:" with the items "Work that creates a reusable capability.", "Work needed only to prepare one object.", "Corrections required when that object’s dimensions change.", "Model execution and recovery cost." and "Validation and review effort."
- Source: RH6 section 4: "This will help answer whether OntoKin is becoming easier to use across objects, or whether each demonstration still depends on substantial specialist construction." and "Several preparation activities were not timed, so those figures do not support an exact productivity ratio."; AUD282 on T282 REQ-021.
- Acceptance: An effort record lists every piece of work of the scope under one of the five categories, with its start, its end and who did it: the Director, a worker, the reviewer or the model.
- Acceptance: Each entry is written when its work ends. An entry whose time was not recorded as it went says so and gives no reconstructed figure.
- Acceptance: The report gives the total of each category, and says which repairs and checks of this scope can be reused for another object and which serve one object only.
- Acceptance: The report draws no productivity ratio that the recorded times do not support.
- Depends on: REQ-001

### REQ-029 — The scope ends with one technical decision among three outcomes
- Requirement: The scope ends with exactly one recorded decision. It gives the verdict on stage 3's gate with the reassessment of comparison readiness, and it selects one of three outcomes: stage 3 and the non-car condition pass; a specific local defect remains, with a demonstrated bounded repair; or success continues to require substantial object-specific surface repairs or unreliable checking. The third outcome is selected whenever the evidence shows it.
- Source: RH6 section 3, step 5: "At the end, select one of three outcomes:" with the table that the section "Captured user intent" reproduces, and "The third outcome needs to remain a real possibility. Otherwise, repeated corrections can gradually turn the demonstration into a collection of exceptions."
- Source: RH6, closing: "If this bounded correction still requires repeated special treatment for each object, that is the point to reconsider the representation before expanding the car demonstration."; T282 REQ-035.
- Source: DR, resume condition: "Resume planning a formal comparison when Stage 3 passes: the model can construct the static car, make at least two meaningful edits that preserve unrelated parts, and complete a non-car task through a stable tool interface. Do this before funding another broad capability family; do not wait for every cosmetic detail or complete vehicle physics."
- Acceptance: A dated decision record gives a verdict with its evidence for each of the eight areas, by the Director and by the reviewer separately, and for each of the four parts of the resume condition. Stage 3's gate passes only when every area passes and the review of REQ-027 has accepted the candidate. Comparison readiness is stated as reached only when the gate passes and all four parts hold.
- Acceptance: The record lists every repair that C282 and this scope made for one particular object or check, each with its cause. From that list and from the reliability of the checks it says which of the three outcomes applies and why the other two do not.
- Acceptance: For the first outcome the record recommends, as a proposal, that the planning of a formal comparison resumes, and names RH6's section 5 and DR's conditions on the next study as material for that scope's own requirements. For the second it names the defect and the evidence that a bounded repair works. For the third it names what is to be reassessed: the geometry representation or the backend capability concerned.
- Acceptance: What follows is the owner's selection, with its own requirements. STATUS, CURRENT and the report state the result and the next unmet gate.
- Depends on: REQ-027

### REQ-030 — A miss closes the scope with the achieved result and the specific blocker
- Requirement: If readiness does not pass, if the fresh run misses its acceptance conditions, or if the box or the session allowance is exhausted, the scope closes with the achieved result and the specific technical blocker. The same work is not extended, no check is weakened, and no model session is spent on a candidate that has not passed readiness.
- Source: RH6 section 3, step 5, the outcomes; RH6 section 3, step 3: "That should reduce repeated sessions caused by preparation defects."; T282 REQ-036; DR, "Time boxes".
- Acceptance: The inspectable result reached so far is committed and preserved, and the closing records name each unmet requirement by its ID.
- Acceptance: When readiness does not pass within the box, no model session starts, and the decision of REQ-029 is made on the readiness evidence.
- Acceptance: No criterion, tolerance, threshold or limit is loosened to reach a pass, and no further session or working day is used without the owner's recorded decision.
- Depends on: REQ-002, REQ-020

### REQ-031 — GOAL's invariants hold, contracts are versioned by compatibility, and the core stays dependency-free
- Requirement: Accepted `.ok` source stays authoritative, with stable identities, units, revision safety, explicit loss and bounded execution. Each product change of this scope, the seam repair among them, is versioned as its compatibility contract requires, and no runtime dependency is added.
- Source: T282 REQ-037; AG, "Preserve meaning and evidence": "Semantic changes: explicit versioned decision, synchronized grammar/examples/diagnostics, conformance evidence. Never change expectations to pass tests."
- Source: DR, decision 3: "contract versions driven by compatibility"
- Acceptance: Each product change is specified before it is implemented and is recorded with its compatibility decision. Its specification, examples, diagnostics and conformance evidence change together.
- Acceptance: A source that meets none of the repaired cases keeps its delivered bytes and its meaning, as REQ-003 requires.
- Acceptance: `dependencies = []` holds at the candidate. No expectation, tolerance or frozen evidence file is changed to make a test pass.
- Depends on: REQ-001

### REQ-032 — The required checks run, main's known failures are classified and not repaired, and long runs are announced
- Requirement: The checks that the actual changes require run on the owner's prepared environment. Integration follows the rule of no new or worsened failures: the recorded baseline failures and skips are classified, and their repair is not part of this task. The owner is told before each long or visible run.
- Source: RH6 section 6: "The repository already has a policy for distinguishing known baseline failures from new regressions. Apply that policy and run the checks relevant to the actual change. The current task should remain focused on the unmet Stage 3 gate."
- Source: AG, "Verify the actual change": "Only a new or worsened failure blocks." and "Fixing main's known failures is separate work, never a precondition of another branch."; T282 REQ-038; R282, finding 10; MEM, `memory-c281-notice-before-a-long-run-is-its-own-message`.
- Acceptance: A checks record lists the checks that AG's table requires for the actual changes, each with its command, revision and result: the routine driver, the unit suite and conformance for the runtime change, the exporter and viewer checks, the documentation verifier and the workflow check.
- Acceptance: The candidate's run is compared with main's recorded run on the same host by test ID and reason. Only a new or worsened failure blocks.
- Acceptance: The scope's own tests are seen to run, not skip, in the verbose log.
- Acceptance: Before a long or visible run the owner is told in a message of its own what runs and for how long. The record holds the time of that message and the time at which the run started.
- Depends on: REQ-027

### REQ-033 — Reviewed work is integrated under the lease, with outputs outside Git and regeneration verified
- Requirement: The reviewed work is integrated as development under the main integration lease. GLBs, renders, engine outputs and raw session records stay outside Git with a manifest, and a regeneration in a fresh checkout reproduces the judged deliveries and views.
- Source: T282 REQ-039; AG, "Coordinate parallel workers and main integration"; WF, PROTOCOL sections 5 and 7.
- Acceptance: The acceptance of T282 REQ-039 holds for this scope: the integration record, the manifest of every kept output under `../OntoKin-local/`, the raw session records archived in two places with one SHA-256, and the recorded comparison of the regeneration.
- Acceptance: No binary output is tracked.
- Depends on: REQ-029

### REQ-034 — Results are described within their limits, and deferred work does not start
- Requirement: The records describe the result for what was tried: one car exterior, one small non-car object, the model and the number of its sessions, and one host. They say that the model assembled and edited components whose surfaces the host designed. They claim no advantage, no destination support, no exact geometry, no release and no general construction of new forms. None of the work that RH6 defers starts.
- Source: RH6 section 1: "These are experimental development results with specific evidence and limits. They do not constitute a complete product release." and "There is an essential qualification: **the model assembled and edited components whose surfaces had already been designed by the preparation agents**. The model sessions did not design those surfaces or components. This is evidence for constrained semantic assembly and editing. General construction of new 3D forms remains a further question."
- Source: RH6 section 6: "For this next scope, I would defer:" with the items "Additional cosmetic detail, textures, transparent glazing, and emissive lamps.", "Opening panels, interiors, and vehicle physics.", "Broad performance expansion.", "A new geometry kernel without evidence that the narrow repair cannot meet the requirements." and "Unrelated historical regression repairs."
- Source: T282 REQ-040; AG: "Claim no untested destination, universal numerical accuracy, unrun benchmark/job or whole-product coverage from a small corpus."
- Acceptance: The report states these limits, and a search of the scope's records finds no claim beyond them.
- Acceptance: No file of the scope starts work that the section "Out of scope" lists.
- Depends on: None.

## Decisions

- D01: One document for one scope. RH6 recommends one bounded task that holds the repairs, the readiness evidence, the fresh run and the decision. This capture therefore made one document. RH6 proposes a title, which the section "Captured user intent" quotes. This document's title shortens it and names the stage and the scope before it, as the catalog's earlier titles do.
- D02: RH6 is a recommendation that the owner supplied. Its statements are captured as requirements because the owner made RH6 the subject of this document (U01), as the owner did with RH3 to RH5. RH6 calls its three-day maximum "a planning recommendation" and the setting of 13 × 13 divisions "a promising candidate setting, not a completed fix". The box is settled by the owner's approval of this document, not by this capture. The setting stays a candidate (D10).
- D03: No selection, no model and no session is recorded here. CUR says that the next action awaits the owner's direction, and D282 says that no further session or working day is used without the owner's decision. U01 is a request for requirements. The selection of the scope (REQ-001) and the authorization of the sessions (REQ-020) are separate acts of the owner, as they were for C279 to C282.
- D04: The session allowance has no number here. RH6 names none. It asks that the follow-up has "its own bounded plan and session allowance" and that the budgets are "fixed beforehand". In C282 the plan proposed the split and the ceilings, and the owner authorized them in one message before the first session (OD282). REQ-020 keeps that order: the plan proposes the allowance, the owner authorizes it before the first session, and nothing of C282's allowance is carried forward.
- D05: What a pass means. RH6's objective is a trustworthy result "with the current accuracy and execution limits preserved". This document therefore keeps T282's rule. Stage 3's gate passes only when every one of the eight areas passes and the independent review has accepted the candidate. Comparison readiness is reached only when the gate passes and all four parts of DR's resume condition hold (REQ-029). No area, row, tolerance or limit is relaxed.
- D06: The criteria record. C282's criteria record keeps its bytes. This scope has a criteria record of its own, which takes over C282's content and lists each difference with its reason (REQ-019). The differences that this document requires are the visual check of the closing ends in place of row SL's measure (REQ-010, REQ-011), the geometric check (REQ-009), the declaration of the boundaries that are intended to close (REQ-008), the configurations with the 60 mm case (REQ-005), and what the corrected projects need. The rubric's criterion on the closing ends stays as C282 wrote it.
- D07: The ruling on the slot check. D282 left to the owner how SL's control is judged where the open slot does not show. RH6 answers that question: a measurement whose defective control cannot be detected is inconclusive and blocks readiness. The owner's approval of this document makes that the rule of this scope. The owner's two decisions of 2026-12-03 on SL's measure (OD282) belong to C282's criteria and are not carried over.
- D08: Which boundaries are intended to close. RH6 states the rule and names the car's closing ends with their lower rounding. REQ-008 therefore fixes both closing ends, over their whole height, as intended to close. Between them, the centre of the floor is open by 0.6 mm in the present construction (RV282), and RH6 does not say whether that gap must close. REQ-008 asks that the criteria record names it either as an intentional opening or as a boundary to close, with the reason, before the scripted sequence runs. The reviewer of REQ-018 reads that declaration.
- D09: The seam. NT282 says that an opening at a closed profile's seam "should be refused with a diagnostic". RH6 says that such a profile "should not stop working". REQ-012 follows RH6, the owner's subject, and requires that the case works.
- D10: The tessellation setting. RH6's 13 × 13 is a candidate, and the capture run confirmed its bounds for the case alone. REQ-013 fixes the outcome, a bound of at most 1.0 mm in every state of the whole enclosure, and leaves the setting to planning.
- D11: Two reviews. RH6 asks for an independent review of the readiness evidence before the sessions. T282's contract asks for an independent review of the result after them. Both stand (REQ-018, REQ-027). One reviewer may make both.
- D12: What the three outcomes leave to judgment. RH6 gives the three outcomes and asks that the third "remain a real possibility". A pass of the gate and a need for substantial repairs of one object can occur together, and RH6 does not say which outcome then applies. This document does not rank the outcomes beyond RH6's words. REQ-029 asks the decision record to state the gate's verdict, to list the object-specific repairs, to select one outcome and to give its reasons against the other two.
- D13: Section 5 belongs to the following scope. RH6's section 5 describes the comparison that should follow a pass. This document does not capture its seven conditions as requirements. REQ-029 carries them into the decision record as material for that scope's own requirements, beside DR's conditions on the next study. The comparison itself is out of scope.
- D14: The reused contract. Stage 3 is judged by T282's whole acceptance contract, applied to the new candidate. Where a requirement here says that the acceptance of a requirement of T282 holds, T282's acceptance lines apply as written, read for this scope's candidate, sessions and records. T282's requirements on the exterior itself, on previews and on inspection (T282 REQ-004 to REQ-012) are not restated one by one. They apply to the corrected exterior through the criteria record and through the matrix, which holds an entry for each check that they require (REQ-005, REQ-023). T282's rule of one interface for every judged session (T282 REQ-013) is in REQ-019 of this document. This document requires no new interface operation.
- D15: Acceptance lines that go beyond the words of a source only make a sourced requirement observable. They add no new outcome. Examples are the script and its focused test for the matrix (REQ-006), the synthetic images for the measure (REQ-010), the cyclic orders of the regression case (REQ-012), the reviewer's note on the images before the host's assessment (REQ-018), the record of hashes (REQ-019) and the recorded time of each notice (REQ-032). The process requirements REQ-031 to REQ-033 follow T282 and PROTOCOL.
- D16: The decisions that the scope needs from the owner, and where each is recorded: the selection of the scope (REQ-001), and the session allowance with the model, its client, its settings, its cost, the split and the ceilings (REQ-020). Only if they arise: a change of a camera, a region or the measure after the first render (REQ-011), a change of the criteria after the first judged session (REQ-019), a change of a limit (REQ-025), a mandatory review finding that is closed by decision (REQ-018, REQ-027), and what follows each outcome (REQ-029, REQ-030). This document records none of them.
- D17: How RH6's parts map to this document's requirements:

| Source | This document |
| --- | --- |
| RH6, opening, objective, proposed title and closing | REQ-002, REQ-023, REQ-029 |
| RH6 section 1 | REQ-034; otherwise context |
| RH6 section 2, the table of blockers | REQ-005, REQ-008, REQ-010, REQ-013 |
| RH6 section 2, A | REQ-008, REQ-009, REQ-011 |
| RH6 section 2, B | REQ-009, REQ-010, REQ-011 |
| RH6 section 2, C | REQ-013, REQ-014 |
| RH6 section 2, D | REQ-012 |
| RH6 section 3, step 1 | REQ-005, REQ-006, REQ-007, REQ-023, REQ-024 |
| RH6 section 3, step 2 | REQ-008, REQ-010, REQ-012, REQ-013, REQ-015 |
| RH6 section 3, step 3 | REQ-016, REQ-017, REQ-018, REQ-025 |
| RH6 section 3, step 4 | REQ-003, REQ-019, REQ-020, REQ-021, REQ-022 |
| RH6 section 3, step 5 | REQ-002, REQ-029, REQ-030 |
| RH6 section 4 | REQ-025, REQ-028 |
| RH6 section 5 | REQ-029, as a recommendation on a pass; otherwise out of scope (D13) |
| RH6 section 6 | REQ-004, REQ-032, REQ-034, and the section "Out of scope" |
| T282's contract, unchanged | REQ-021 to REQ-027, REQ-030, REQ-031, REQ-033 |
| The repository's workflow and policies | REQ-001, REQ-003, REQ-031, REQ-032, REQ-033 |

- D18: Left to implementation planning, within the requirements: the task's identifier, its branches and its directories, and the names of the corrected projects; the form of the closing repair, for example a longer strip, a further closing part or a changed floor construction, and whether it needs a product change; whether the floor's centre line between the closing ends is closed or declared as an intentional opening; the form of the geometric check and its threshold; the cameras, the regions, the measure and the thresholds of the visual check, and how its defective controls are made detectable at every required configuration; the enclosure's divisions, and whether its profile keeps its start at the back; the implementation of the seam repair and the form of its regression case; the format of the matrix and of its script; the configurations beyond those that this document names; whether the scripted sequence runs in process or through the adapter; the proposed session allowance, its split and its ceilings; the judged revision; who reviews, provided that REQ-018 and REQ-027 are met; what counts as a working day; the format of the effort record; and whether one plan or several are made from this document. None of these changes what the owner receives or how success is recognized.
- D19: This document is a requirements source, not a second ledger. The task's own `REQUIREMENTS.md`, `PLAN.md`, `task.json` and session checkpoints remain the record of progress (PROTOCOL section 3). They cite this document by its identifier, revision and SHA-256.
- D20: What follows needs its own approval. Each of the three outcomes leads to the owner's selection, with its own requirements. A change that makes a requirement here unmeetable as written leads to a revision of this document, which returns it to draft for the owner's review.

## Open questions

None.

## Not yet specified

None.

## Assumptions

- Accepted: In RH6, "the public interface" and "its public tools" are the operations of the concise authoring interface `ontokin.author/0.2`, or its compatible successor, as its MCP adapter lists them. Basis: MS282, by which every session of C282 used that adapter as its only tool source.
- Accepted: In RH6, "the existing static exterior" is the exterior that C282 prepared and judged, and "the non-car task" or "the non-car example" is C282's task on the instrument enclosure. Basis: R282 and NT282.
- Accepted: In RH6, "the five editing exercises" are the five exercises that C282 declared and judged. Basis: CR282, section 5, and RH6's own list of them in its section 1.
- Accepted: In RH6, "the current accuracy and execution limits" and "the existing operation, time, and artifact limits" are the tolerance rows of CR282, the independent deviation bound of 1.0 mm among them, and the limits of its row RS. Basis: CR282, section 4, and DR.
- Accepted: In RH6, "The actual earlier shell configuration" is the wheelbase of 2,600 mm with an overall height of 1,450 mm and a crown clearance of 60 mm, at which C281 recorded the closing slot. Basis: AUD282 on T282 REQ-009, and T282's assumption on the previously exposed configuration.
- Accepted: In RH6, "the reviewer" and "independent review" mean an actual separate worker in the sense of ROLE.md, as in C282, where a fresh-context reviewer worked in its own worktree. Basis: WF and D282.
- Accepted: In RH6, "Required destination observations" are the observations that T282 REQ-031 requires of Blender 5.2.5, the offline web viewer and one import into Unreal Engine 5.8.4 through C278's route. Basis: T282 REQ-031, and AUD282 on it.
- Accepted: In RH6, "Stage 3" is stage 3 of DR, and its pass is the pass of the gate under T282 REQ-035. RH6's "the non-car condition" is the part of DR's resume condition on a non-car task. Basis: DR and D282.
- Accepted: In RH6, "the preparation agents" and "The preparation script" are C282's host, the scope's local development session with its workers, and its generator scripts. "The model" of the sessions is the model in the judged sessions. Basis: R282, "What the host supplied and what the model constructed".
