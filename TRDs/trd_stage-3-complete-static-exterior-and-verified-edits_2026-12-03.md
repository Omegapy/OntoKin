---
schema_version: 2
trd_id: "TRD-20261203-9A2988F6"
title: "Stage 3: complete static exterior and verified edits"
slug: "stage-3-complete-static-exterior-and-verified-edits"
created_at: "2026-12-03T15:54:42-07:00"
updated_at: "2026-12-03T16:33:37-07:00"
status: "trd_done"
revision: 2
last_action_id: "TO-TRD-006"
status_reason: "Approved by the owner on 2026-12-03 ('I approve') for revision 1 as presented."
---

# Task Requirement Document: Stage 3: complete static exterior and verified edits

## Destination

Complete the static exterior of the original compact car on the construction of C281's passed first shell. A model then constructs that exterior and carries out a declared sequence of edits through the public authoring tools, with the rest of the design preserved, and completes one small non-car task through the same interface. The scope ends with one independently checkable acceptance decision, which includes the reassessment of comparison readiness. It is boxed at three working days and at most six new model sessions.

## Captured user intent

U01: On 2026-12-03 at 22:26Z (15:26 America/Denver) the project owner invoked the to-trd skill with one document as its only argument and no further instruction. The document has no title of its own. It addresses the owner by name and opens: "Alex, **I recommend completing Stage 3 as a bounded demonstration of reliable construction and editing.**" It says that its author checked main at `69b5bbfdfb08833cde43d327f97a83ffd26fcff1`, "dated December 3, 2026".

This document calls that handoff RH5. Four handoffs of the same kind came before it:

- RH, "OntoKin next development recommendations", which TRD-20261130-430113A4 reproduces;
- RH2, "OntoKin: Unreal approval and the next development scope", which TRD-20261130-6B197D3A and TRD-20261130-E9091DAD reproduce;
- RH3, "OntoKin: Stage 3 recommendations and resolved decisions", which TRD-20261201-B433CF40 reproduces;
- RH4, "OntoKin: C279 shell correction and resolved development decisions", which TRD-20261202-13C76E9A reproduces.

RH5 is not a file of the repository. It reached this document as the text of the invocation, and the capture read it back word for word from the record of its own session. The parts of RH5 that carry requirements are reproduced below, or quoted in the requirements, in RH5's words. RH5 attaches links to many of its sentences: links to repository files at the reviewed revision and to three external pages. The quotations leave these links out.

### What preceded RH5

C281 corrected the wheel arches of the first body shell and closed on 2026-12-03 with the first-shell gate passed. Its decision record (D281) says what that result does not reach: "It does not pass stage 3, and it does not complete the full static exterior or the reassessment of comparison readiness." The current checkpoint (CUR) names no active task. Its suggested task reads: "The owner's choice of the next scope, with its own requirements: for example the full static exterior of stage 3 from the passed first shell, a closing construction whose slot does not show at any admitted dimension, and a new model-session ceiling."

RH5 says of C281's result: "This changes the recommendation from the earlier assessment." That earlier assessment is not a repository file, and it did not reach this capture. No requirement rests on it.

### RH5's recommended scope

After its opening sentence RH5 continues: "The next task should produce a complete static car exterior, show that an agent can make consequential changes while preserving the rest of the design, and finish with a decision on whether OntoKin is ready for a new comparison with direct Blender/Python."

It proposes this title for the task: "**Complete the static exterior and verify meaningful edits through OntoKin’s public interface.**"

And: "This is worth pursuing as the next investment. The evidence supports testing whether OntoKin makes structured 3D work more dependable. It does not yet support expanding indefinitely into a general 3D platform."

### RH5 on the current result (section 1)

"**C281 has passed the first-body-shell checkpoint.**" RH5 adds that "the judged shell measures approximately **41.6 mm against a 20 mm minimum**", and: "The project records 18 preparation configurations, five additional configurations checked by the reviewer, and reproducible deliveries of the accepted revisions. However, the full static exterior, Stage 3 acceptance, and comparison readiness remain incomplete."

It then states a limit of that result: "The development session supplied the surface construction and reusable components. The evaluated model assembled those components, changed dimensions, inspected previews, and recovered from rejected edits. That demonstrates useful constrained authoring; it does not establish that the model independently designed the underlying surfaces. The report makes this distinction explicitly."

"The logical next step is therefore to test whether that working shell can support a complete, coherently editable object."

### RH5 on why the task remains the right one (section 2)

Section 2 gives three external sources as reasons. In RH5's words: "Recent research strengthens the case for testing **reliable edits and preservation**, while raising the standard for what counts as differentiation." The sources are BlenderWorld, a benchmark of tasks on native, editable Blender projects; Workflow-CAD, an agentic CAD system with typed tools, semantic references, checks of the effects of operations and rollback; and PySWBench, a CAD benchmark which finds that corrections can introduce new defects. RH5 adds: "These are the authors’ reported results, with different tasks and evaluation methods. Their scores cannot be compared directly with OntoKin’s results."

From them RH5 draws what it calls OntoKin's strongest near-term proposition: "**An agent can change a structured object, preserve the requirements that should remain true, and deliver an artifact whose geometry and identity can be checked independently.**" And: "That proposition is useful even as models improve. Its value still needs to be measured against a competent alternative."

Section 2 carries no requirement. The section "Context and sources" says what a check of the three pages found at capture.

### RH5 on what the task contains (section 3)

Part A, "Finish the minimum complete exterior". "Build on C281’s accepted shell to produce the exterior already selected in the project’s direction:"

- "Recognizable body panels and coherent shared boundaries."
- "Windows and glazing with explicitly defined geometry and appearance."
- "Front and rear lamps."
- "Wheels and tires that retain their intended relationships to the body."
- "Named components that an agent can inspect and edit separately."
- "A limited, documented material subset sufficient for this object."

"This matches Stage 3’s existing purpose: a convincing static exterior that a model can construct and revise through the public tools."

"The scope should end when the exterior is useful for testing authoring. It should not depend on completing an interior, vehicle physics, opening doors, or an extensive texture library."

"**Choose details for the editing behavior they exercise.** For example, a window should follow the cabin when its dimensions change. A lamp should remain attached to the correct panel. A replacement wheel should preserve its axle relationship and required clearance. Those relationships provide more useful evidence than adding decorative features that never participate in an edit."

"For glazing, report the implemented behavior precisely and check it in the selected destinations. The current basic opaque materials do not establish transparent-glass behavior."

Part B, "Resolve the specific issues that would undermine those edits". "Three findings from C281 deserve attention within this task."

- "**First, address the closing-slot limitation.** A faint nose slot appears at the 2,600 mm wheelbase under the controlled views. It disappears in the judged 2,700 mm view because of the camera relationship. The current construction rejects a gap below 0.2 mm, so simply reducing the gap is not an available fix." Then: "I recommend a bounded correction of that construction before accepting the complete exterior. Check it at the dimensions used in the editing tasks, including the previously exposed configuration. A favorable camera should not determine whether an ordinary dimension change appears acceptable." And of the wheel arches: "The squarer wheel arches are different. The record treats their shape as styling, and they satisfy the declared checks. I would retain them unless they interfere with an explicit exterior requirement. Another broad arch redesign would add work without answering the main authoring question."
- "**Second, provide comparable previews during the agent’s work.** In C281, automatic reframing prevented the model from confidently judging a 50 mm height change. Comparable images were produced later for review. Give the agent a way to retain the camera and scale across an edit, or request a matched before-and-after pair."
- "**Third, keep inspection usable as the object grows.** C281 had two `result_too_large` errors; one successful response was already close to the response-size ceiling. Use focused inspection, pagination, or explicit field selection where needed. Measure the completed exterior under the existing limits before spending the judged model sessions."

"These should be targeted improvements tied to the selected tasks. They do not require a general interface rewrite."

Part C, "Require edits that exercise relationships and component structure". "The most important deliverable should be a fresh sequence of edits to the completed exterior." Then: "I recommend the following acceptance exercises. They are proposed requirements for the next scope."

| Exercise | Requested behavior | Evidence required |
|---|---|---|
| **Dependent dimension change** | Change the wheelbase or cabin height, with the relevant panels, openings, and attached components following their declared relationships. | Requested dimensions are correct; dependent components move correctly; named unrelated parts retain their geometry and properties. |
| **Component replacement** | Replace a wheel or another reusable exterior component with a compatible variant. | Attachment relationships, dimensions, and clearances remain valid; unrelated components retain their identities and state. |
| **Localized appearance change** | Change the paint or a selected component’s material. | Only the intended appearance changes; geometry, identity, and unrelated materials remain intact. |
| **Invalid edit and recovery** | Submit an invalid unit or out-of-range value, then a valid correction. | The invalid candidate leaves the accepted design unchanged; the valid recovery succeeds. |
| **Stale revision and recovery** | Attempt an edit against an outdated revision, then reconcile and retry. | The system identifies the current accepted state and preserves it during refusal. |

"At least two successful edits should exercise dependencies or component structure. That makes the result more informative than repeating two easy parameter substitutions."

"Before each exercise, declare which objects and properties are expected to change and which must remain unchanged. This prevents a legitimate dependent change from being mislabeled as damage, while making unintended changes detectable."

"Use reusable components where they help. Record the work needed to prepare them separately from the model’s work. That distinction will matter when evaluating the total cost of using OntoKin."

Part D, "Complete one fresh non-car task through the same interface". "Include a small non-car task before declaring comparison readiness. An instrument enclosure or cabinet variant would be appropriate, provided its requirements differ from the existing worked examples."

"The question is whether the same tools and reusable abstractions can support another object without adding a special path for it."

"Keep this small. It should demonstrate construction or a meaningful edit, preservation, preview, and checked delivery. It is a transfer check, not a second flagship project."

"This also fulfills an existing condition in the adopted direction: comparison planning resumes after the static car, at least two meaningful preserving edits, and a non-car task work through a stable interface."

### RH5 on acceptance (section 4)

Section 4 is headed "Make the acceptance result independently checkable". "The next scope should produce one result table derived from executed checks and session records. The authoring agent’s explanation can accompany it, but the recorded measurements should determine numerical outcomes."

"I recommend the following acceptance conditions:"

| Area | Condition for acceptance |
|---|---|
| **Exterior completeness** | The selected panels, glazing, lamps, and wheels exist and meet a visual rubric fixed before the judged sessions. |
| **Geometry** | Dimensions, boundaries, openings, and clearances meet their declared tolerances, including the configurations used in the edits. |
| **Preservation** | Each edit changes its declared dependent objects while preserving named unrelated identities, geometry, and properties. |
| **Agent control** | The model completes the selected construction and edits through the public interface. Any manual repair or intervention is recorded and affects the outcome as declared beforehand. |
| **Delivery** | Fresh exports reproduce the accepted source and pass the selected artifact checks. Destination-specific losses and defects are reported. |
| **Resources** | The actual exterior remains within the applicable operation, time, tessellation, and output limits. |
| **Evidence** | Every judged attempt, failed tool call, retry, rejected candidate, and intervention appears in the result record. |
| **Review** | A separate reviewer rebuilds the delivered result and reruns the decisive checks from the recorded inputs. |

"Freeze the criteria before the judged sessions and keep the authoring process from changing them. Numerical checks should inspect the resulting geometry where possible, rather than trusting values copied into metadata."

"Retain controlled visual review as a separate check. Geometry measurements and images answer different questions."

RH5 supports this with one of its external sources: "This matters beyond OntoKin. PySWBench’s evaluator still missed 31.21% of violations in its difficult stress set, despite much higher overall per-condition accuracy. That supports checking the evaluator itself and keeping exact, executable measurements wherever the requirement permits them."

"For integration, follow the project’s existing rule: **no new or worsened failures**. Preserve the recorded baseline failures and skips without turning this task into unrelated cleanup."

### RH5's boundary (section 5)

Section 5 is headed "Put a firm boundary around the work". "My proposed scope-control budget is:"

- "**Three working days** to reach an inspectable result and an acceptance decision."
- "**At most six new model sessions:** two for construction and integration, two for edits and recovery, one for the non-car task, and one contingency session."
- "Token, elapsed-time, and tool-call ceilings declared before execution, informed by the recent measured sessions."
- "The existing ordinary limits of **100,000 operations and 30,000 ms**, together with the applicable tessellation limits."

"These are proposed planning limits, not a claim that the work will necessarily fit."

"The previous eight-session allocation is fully consumed. The next scope therefore needs its own declared session budget; there is no remaining allocation to carry forward."

"If the task misses its acceptance conditions, close it with the achieved result and the specific technical blocker. Then decide whether to change the representation, change a narrowly scoped backend capability, or reduce the demonstration through an explicit new decision. Avoid automatically extending the same work or weakening the checks."

### RH5 on what follows (section 6)

Section 6 is headed "After this passes, make comparison the next investment" and concerns the scope after this one. "Once Stage 3 and the non-car condition pass, **resume the formal comparison before adding another broad capability family**." It gives C275 as the reason: "There is already a concrete reason to do this. C275 found equal success on its narrow, previously used cases: both routes passed all 12 valid attempts and all six invalid-input attempts. OntoKin used approximately **1.98 times as many counted tokens** on paired successful valid attempts. That study establishes no general advantage or disadvantage, and subsequent interface improvements mean it is not a measurement of the current workflow. It remains a reason to demand new evidence."

"The next comparison should:"

1. "Use fresh task families or held-out requirements."
2. "Give both routes equivalent starting information, useful reusable components, previews, and preparation."
3. "Use the same model and comparable budgets where controllable."
4. "Measure complete-task success, unintended regressions, preservation, intervention, and end-to-end cost."
5. "Report preparation effort separately from per-task effort."
6. "Use a new admission tied to the current implementation and freeze the decision rule before execution."

"The Blender/Python baseline should be a competent workflow. Comparing OntoKin’s prepared components and checked tools with an unnecessarily awkward baseline would not establish a useful advantage."

"The later-study efficiency decision also matters. Your project permits meaningful cost reduction at comparable verified success to justify further study. Its proposed 30% token reduction and five-percentage-point success margin still require justification and prospective adoption; they are not established standards. The earlier 20-point success criterion is not the only permissible basis for a future investment decision."

Under the heading "The decision I would make": "I would continue OntoKin through **one bounded completion of the static exterior and its editing workflow**, followed by the agreed comparison."

"If the completed object supports reliable dependent edits and the same interface transfers to another object, the project has earned that comparison. If success repeatedly requires special-purpose repairs for each object, the representation needs reassessment. If a fair comparison then finds no practical benefit, narrow further investment toward whichever components demonstrate value, such as validation, revision safety, or checked transport."

"**The next task should end with a complete exterior, a verified editing sequence, one non-car result, and a comparison-readiness decision.** That would turn the progress since C275 into evidence about whether OntoKin is becoming a useful tool for AI agents."

### RH5's own limits

RH5 ends: "*This recommendation is based on the repository’s current source and recorded evidence, plus the primary research cited above. I did not rerun OntoKin’s local model sessions, rendering pipeline, or destination tests during this review.*"

## Context and sources

### Source labels

Repository files were read in the owner's clone at main `69b5bbfdfb08833cde43d327f97a83ffd26fcff1`. That revision equals the remote main at capture, and it is the revision that RH5 reviewed.

| Label | Source | What it supports |
| --- | --- | --- |
| U01 | The owner's to-trd invocation of 2026-12-03 | That RH5 is the subject of this document |
| RH5 | The handoff, cited by its opening part, its sections 1 to 6, the parts A to D of section 3 and its closing sentence | The scope, its content, the exercises, the acceptance conditions, the budget and what follows the scope |
| G | Live observation at capture, from 22:26Z to 22:54Z on 2026-12-03: `git status`, `git rev-parse`, `git log`, `git worktree list`, `git stash list`, `git branch -vv`, `git ls-remote --heads origin`, `gh pr list`, `gh issue list`, a reading of the files that RH5 cites, and text searches | The heads, the clone's state, the open pull requests and issues, and the facts that RH5 states about the records |
| DR | `docs/engineering/direction-20261130/DECISION.md` | The adopted direction: stage 3, the two reassessments, the time boxes, the order of the destinations, the disposition of materials, the pause of formal comparison, its resume condition and the conditions on the next study |
| D281 | `docs/engineering/stage3-arch-correction-c281/DECISION.md` | The pass of the first-shell gate, the judged revision, the known limits, the box and the ledger, and the independent review |
| R281 | `REPORT.md` in the same directory | What the host supplied and what the model constructed, the delivery checks, the controls, the measures, the destinations and the limits |
| A281 | `ACCOUNT.md` in the same directory | The two sessions with their tool calls, the two `result_too_large` errors, the changed framing and the cumulative ledger of eight sessions |
| MS281, PP281 | `MODEL-SESSIONS.md` and `PREPARED-PROJECT.md` in the same directory | The authorization as C281 applied it, the launch configuration, what a session can see, and what C281's starting project holds |
| S281 | `evidence/SLOT-VISIBILITY.json` in the same directory | The controlled renders of the closing slot at 2,600 mm and their measure |
| OD279 | `docs/engineering/stage3-first-shell-c279/OWNER-DECISIONS.md` | The owner's authorization of 2026-12-01: the model, the client, the settings and the ceiling of eight sessions |
| RUB | C280's `RUBRIC.md` in `docs/engineering/stage3-shell-correction-c280/`, with its tolerance table in `docs/workflow/tasks/C280/REQUIREMENTS.md`. C281 judged by both, unchanged | The six-part rubric of the first shell, the criteria for reading the views and the existing tolerance rows, among them T3, B1, B2, S1, G1, G2, O1, O2, E1 and E2 |
| SP | `docs/engineering/authoring-interface/SPECIFICATION.md` | The interface `ontokin.author/0.2`: its operations, bounds and refusals, the render request and its framing |
| PG | `docs/engineering/parametric-geometry/SPECIFICATION.md` | The profile `parametric-0.1`: materials, openings, the tessellation budget and what is not supported |
| GL | `GOAL.md` | The current priority, the invariants and the ordinary limits |
| ST | `STATUS.md` | That C281 is complete, its known limits, and that the next action awaits the owner |
| CUR | `docs/workflow/CURRENT.json` | No active task, the suggested task and the boundary texts |
| AG | `AGENTS.md` | The execution modes, the check table, the rule on main's known failures, the preservation rules and the rule on dependencies |
| WF | `LOCAL-START-HERE.md`, `docs/workflow/PROTOCOL.md` and `ROLE.md` | Startup, task records, verification, independent review, integration and the lease |
| R275, ED275 | `REPORT.md` and `EFFICIENCY-DECISION.md` in `docs/engineering/localized-repair-c275/` | C275's measured result, and the owner's decision on efficiency for a later study |
| UB | `docs/engineering/unreal-editor-boundary/BOUNDARY.md` | The pinned Unreal Engine 5.8.4 build and the import route of C278 |
| MEM | `docs/workflow/memory.json`, by the record IDs that the requirements name | Lessons of C279 to C281 that the requirements use |
| T279, T280, T281 | TRD-20261201-B433CF40, TRD-20261202-13C76E9A and TRD-20261203-3B4BDCFD, each at revision 2 | Precedent for the requirements on sessions, readiness, delivery, review, outputs, checks and limits. For this scope, this document governs where it differs from them |
| EX | `examples/authoring/` | The existing starting projects, components and worked examples |
| XR | The three external pages that RH5's section 2 cites, fetched at capture: the BlenderWorld project page and the arXiv pages 2611.38444v1 and 2611.40526v1 | Context only. No requirement rests on them |

### RH5's statements checked at capture

Each checkable statement of RH5 was compared with the repository, with live GitHub or with the cited page. No statement about the repository was contradicted. One needs a precision, and two statements about external pages could not be confirmed in full.

| RH5 says | Found at capture |
| --- | --- |
| It reviewed main `69b5bbfd`, dated December 3, 2026 | G: the local main, its remote-tracking ref and the remote head are all `69b5bbfdfb08833cde43d327f97a83ffd26fcff1`, committed on 2026-12-03 (America/Denver). The working tree is clean |
| C281 passed the first-body-shell checkpoint, with about 41.6 mm against 20 mm, 18 preparation configurations, five more by the reviewer and reproducible deliveries | D281: confirmed. B2 measures 41.5997 mm at both arches. Readiness checked 18 configurations and the reviewer five more. The reviewer rebuilt all eight accepted revisions byte for byte |
| The full static exterior, stage 3's acceptance and comparison readiness are incomplete | D281, "What the result does not say": confirmed |
| The development session supplied the surface construction and the components, and the model assembled, edited, inspected previews and recovered | R281: confirmed. R281 says: "The model designed neither the surface nor the arch." |
| A faint nose slot shows at 2,600 mm and not in the judged 2,700 mm view, because of the camera | D281 and S281: confirmed. D281 says: "On the judged shell it does not show, so the rubric's criterion holds there, but only because of where the nose stands under the camera." |
| "The current construction rejects a gap below 0.2 mm" | D281: confirmed, with one precision. The refusal comes from the product, not from the prepared construction: "The gap cannot be narrowed: below 0.2 mm the product refuses the profile (`OKL-E-PARAMETRIC-PROFILE`, minimum knot spacing)." |
| The record treats the squarer arch as styling, and the arch satisfies the declared checks | D281, limit A5: confirmed |
| Automatic reframing kept the model from judging a 50 mm height change, and comparable images were made later for review | A281 and SP: confirmed. Both previews of session 2 reported a changed framing, and the judged pairs were rendered afterwards under one framing |
| Two `result_too_large` errors, and one successful response close to the ceiling | A281 and R281: confirmed. The two refused results had 35,087 and 21,684 bytes against 16,384, and the largest delivered result had 16,224 bytes |
| The current basic opaque materials do not establish transparent glass | PG and ST: confirmed. The profile has three opaque factor materials with alpha 1, and PG lists transparency as not supported |
| Stage 3's purpose and the direction's resume condition | DR: confirmed. REQ-035 quotes DR's own words for the condition |
| The previous allocation of eight sessions is consumed | A281 and D281: confirmed. Eight of eight are used |
| The ordinary limits are 100,000 operations and 30,000 ms | DR and GL: confirmed |
| C275: both routes passed all 12 valid and all six invalid-input attempts, and OntoKin used about 1.98 times as many counted tokens | R275: confirmed. The 1.98 is the median ratio of counted tokens over the 12 valid pairs |
| The 30% and five-point figures are proposals that need justification, and the 20-point criterion is not the only basis | ED275: confirmed |
| The project's integration rule is no new or worsened failures | AG: confirmed |
| BlenderWorld has 223 tasks, and its leading model fully satisfies the rubrics on 42.2% | XR: both figures are on the page. It gives 42.2% as the share of fully satisfied rubrics and says that the leading model passes every criterion on fewer than half of the tasks |
| Workflow-CAD reports 97% first-attempt success with its strongest tested model on 200 tasks, and its scope excludes editing existing human-created CAD models | XR: the page gives 200 tasks and an overall pass@1 of 0.97, where pass@1 is the share of tasks solved in a single autonomous run. The exclusion was not found in the part of the page that was read. The page was cut off before its appendix on limitations |
| PySWBench: 27.8% of revisions both fixed and introduced errors for one configuration, and its evaluator missed 31.21% of violations in a stress set | XR: the 27.8 is in the page's table for one pairing of model and agent. The 31.21% was seen only in a tool's summary of the part of the page that was not read directly |

### Facts that RH5 does not state

- The interface at capture is `ontokin.author/0.2` with twelve operations (SP). `edit` sets authored literal values, and `instantiate` adds one occurrence of a placeable component. No operation replaces a part's component or removes a part. The service refuses an edit under which an existing occurrence would become a different class (`OKL-E-ID`).
- `preview` accepts only `revision` and `fresh_framing` (SP). It keeps the project's framing while the edited object still fits it, and frames the whole object afresh when it does not. The model cannot ask for the camera and scale of an earlier preview.
- The profile's openings are regions of whole parameter cells of a loft. PG lists Boolean operations of solids and trimming by arbitrary curves as not supported, together with textures, normal maps, clearcoat and transparency.
- C281's judged shell has 16 parts. It used 977,930 of 4,000,000 tessellation units and 563,564 of 2,000,000 triangles, and its GLB has 14.2 MB. Its wheelbase edit counted 70,329 of 100,000 operations, each `instantiate` between 56,927 and 67,399, and an export 34,586. A preview call took between 24.0 and 24.7 s (R281). A complete exterior adds parts to each of these counts.
- The authorization of 2026-12-01 covered `claude-opus-5-5` at effort `medium` through headless Claude Code 2.1.332 on the owner's subscription, with "a cumulative ceiling of 8 sessions for the first shell" (MS281, OD279). C281's `evidence/SESSIONS.json` holds the token use that the client reported for each session.
- The existing non-car worked examples are the keyed rack family of C253 to C276, the wall cabinet `second-object` (C276), `instrument-housing` (C277) and `section-option-cover` (C280), with the fixtures `material-set`, `static-assembly`, `rack-100` and `curved-panel` (EX).
- C281's Unreal renders show streaks and specks that Blender and the web viewer do not show. R281 says: "Their cause is still not established, and this scope did not investigate it."
- In C281 the routine driver with `--full` took 2,130 s. Its unit suite failed only by main's known baseline: one failing test and three skips (R281).
- CUR records C281's plan tracker PLAN-20261203-A98B2B14 as `in_progress` and says that it changes only on the owner's invocation.
- The requirements use these memory records (MEM): `memory-c280-declared-minimum-not-constructed`, `memory-c279-session-account-lists-tool-errors`, `memory-c281-closing-slot-shows-at-2600mm-and-cannot-narrow`, `memory-c280-highlight-line-can-be-an-inter-reflection`, `memory-c280-copied-tests-with-skip-guards-must-be-seen-to-run` and `memory-c281-notice-before-a-long-run-is-its-own-message`.

### Terms

- Stage 3: the static exterior among DR's stages. First shell, or first body shell: the body surface with its wheel arches that C281's gate judged.
- Completed exterior, or complete static exterior: the exterior in RH5's minimum sense, with body panels and their shared boundaries, glazing, lamps, wheels and tires.
- Panel: a named body component of the exterior. Glazing: a part with geometry of its own that fills a window. Lamp: a front or rear lamp as a part with geometry of its own. Detail: a glazing, lamp, panel or wheel component beyond the first shell.
- Relationship: an expression in accepted source that ties a component's place or size to dimensions or to other components. A dependent component follows such a relationship.
- Exercise: one of the five rows of RH5's table in section 3, C. The sequence: the five exercises together.
- Component replacement: the exchange of the component at one place for another prepared component, the variant, that fits the same attachment.
- Model session: one conversation of an AI model whose client is connected to the adapter. Judged session: a model session of this scope. It counts against the ceiling of six, and its results enter the decision. A scripted client is no model session.
- Intervention: anything that a person or another agent adds to a model session after its instructions. Manual repair: a change of the source or of an artifact that no tool call of the model made.
- Frozen criteria, or criteria record: the record of REQ-028.
- The eight areas: the rows of RH5's table in section 4, which are exterior completeness, geometry, preservation, agent control, delivery, resources, evidence and review.
- Readiness: the gate of REQ-026 before the first judged session. Configuration: one set of dimension values at which the exterior is checked.
- Closing construction: the way in which the two mirrored halves of the nose and of the tail meet at the centre plane. Closing slot: the declared gap of 0.25 mm that C280's closing construction leaves there.
- Comparable previews: preview images of two revisions that share camera and scale.
- Public interface, public tools: the concise authoring interface `ontokin.author/0.2`, or its compatible successor, with its operations as the MCP adapter lists them. MCP is the Model Context Protocol, by which a model's client lists and calls tools.
- Prepared project, or starting project: the project with its component definitions that the host supplies before the sessions. Host: the scope's local development session.
- Ordinary limits: the ordinary source ceilings of 100,000 operations and 30,000 ms. Tessellation limits: the separate budget of PG, section 5, with 4,000,000 units, 2,000,000 triangles, 256 MiB of meshes and a 256 MiB GLB.
- Resume condition: DR's condition for planning a formal comparison again. Comparison readiness: whether that condition is met.
- Director, reviewer and integrator: the roles of ROLE.md.

### State observed at capture

- The clone's main, its remote-tracking ref and the remote head from `git ls-remote` are `69b5bbfdfb08833cde43d327f97a83ffd26fcff1`. The working tree is clean, and there is no stash.
- Four other worktrees exist under `../OntoKin-worktrees/`: `c279-integrate`, `c279-review` on the branch `work/c279-review-repair`, `c280-integrate` and `c281-integrate`.
- GitHub shows no open pull request and no open issue.
- CUR names C281 as the latest task, no active task and no execution mode. Its next action awaits the owner's direction.
- The catalog of requirements documents holds 14 documents, all approved.
- The profile `parametric-0.1`, the section joints `knotwise` and `square`, the sidecar `ontokin.semantic-export/0.4` and the interface `ontokin.author/0.2` are integrated as development. Nothing of the complete exterior exists yet: no body panel, glazing or lamp component is prepared for the car, and there is no starting project for the complete exterior. C277's fixture `static-assembly` holds boxes that stand for lamps and door panels with window openings. It served an export measurement and is no car (EX).

## In scope

- The frame of the work: the owner's selection, the task record in local mode, the box of three working days, and the preservation of earlier records and deliveries.
- The complete static exterior: body panels with their shared boundaries, glazing, lamps, wheels and tires as named components with declared relationships, and a limited, documented material subset.
- The three corrections that follow from C281: the closing slot, comparable previews for the model, and inspection that stays usable as the object grows. C281's arch construction is kept.
- Targeted additions to the public interface for these tasks, and one interface for all judged sessions.
- A readiness gate, the frozen criteria and the declarations of the exercises, all before the first judged session.
- At most six model sessions under the owner's authorization: the construction, the five exercises and one small non-car task.
- The acceptance procedure: geometry measured on the result, a separate visual review, fresh deliveries checked in three destinations, resource measures, a complete evidence record, one result table and an independent review.
- One decision on stage 3's gate with the reassessment of comparison readiness, and the handling of a miss.
- The checks, the integration and the closing records.

Affected at capture, by name: `ontokin/parametric/` and `ontokin/authoring/` for geometry, materials, delivery, interface, registry, card, help and preview; the two specifications PG and SP; `examples/authoring/` for a new starting project, its components and the non-car object; new tests, checks, records and manifests at places that the plan chooses; `STATUS.md` and `docs/workflow/CURRENT.json`; a new task directory under `docs/workflow/tasks/`; a directory beside the clone for generated outputs; and the owner's Mac, for the pinned Blender 5.2.5, the installed Unreal Engine 5.8.4 editor and the model's client.

## Out of scope

- Selecting this scope, and every other decision that belongs to the owner. This document records no selection, no choice of model and no authorization of a model session.
- A plan for this work and its execution. Each needs its own instruction from the owner.
- The formal comparison with direct Blender/Python: its planning, its admission, its decision rule and its runs. RH5's section 6 describes it as the scope after this one. C253 to C275 keep their inputs and results.
- The car's interior, its engine bay, opening doors and other opening panels, vehicle physics and a vehicle simulator.
- An extensive texture library, texture and normal-map detail, authored motion and camera views (DR's stage 4), and engine simulation (DR's stage 5). The isolated wheel-and-axle qualification stays separate work.
- A broad redesign of the wheel arches (REQ-010).
- A general rewrite of the interface, a general code editor, and a parallel family of language, protocol, store and export.
- A second flagship object. The non-car task stays small.
- Decorative features that take part in no relationship and no exercise.
- A general Boolean or trimming kernel, OpenCASCADE, and Manifold without a demonstrated closed-solid Boolean need.
- Raising an ordinary limit, a tessellation limit, the result bound or the session ceiling.
- The repair of main's known baseline failures and other general cleanup, and the repair of the animated `rack-100` export, which belongs to the scope that selects authored motion.
- A change of the Unreal Engine pin, and any claim of Unreal support.
- Changes to an adopted contract, an expectation, a tolerance or a frozen evidence file, outside the explicitly versioned additions that the requirements name.
- Hosted CI, and any paid execution that the owner has not authorized.
- Claims of an advantage over another workflow, of destination support, of exact geometry, of a release or of product acceptance.
- Committing or publishing this document.

## Task requirements

### REQ-001 — Work starts in local mode under scope records of its own, after the owner's selection
- Requirement: The scope runs in local mode on the owner's persistent clone, with its own task record, branch and records directory. These are created only after the owner selects the scope for execution, and live main is then reconciled with the revision that RH5 reviewed.
- Source: AG, "Execution modes"; DR: "Stage 1U and stages 2 to 5 each need their own requirements and the owner's selection; none is started by this record."; CUR: the next action awaits the owner's direction.
- Source: WF, LOCAL-START-HERE: "With no selected scope, report the state and ask."; T279 REQ-001 and T281 REQ-001 as precedent.
- Acceptance: The task record names execution mode `local`, the base revision with its `git ls-remote` observation, and this document's ID, revision and SHA-256.
- Acceptance: The opening record lists every difference between the base revision and `69b5bbfdfb08833cde43d327f97a83ffd26fcff1` in a file that this document cites, or says that there is none.
- Acceptance: No task record, branch or worktree for the scope exists before the owner's selection. The approval of this document is not that selection.
- Depends on: None.

### REQ-002 — One bounded scope, boxed at three working days
- Requirement: The work is one bounded scope with a box of three working days, within which it reaches an inspectable result and an acceptance decision. The box is a scope-control limit, not a promise that the work fits it.
- Source: RH5 section 5: "**Three working days** to reach an inspectable result and an acceptance decision." and "These are proposed planning limits, not a claim that the work will necessarily fit."
- Source: DR, "Time boxes": "A missed time box should produce a smaller result or an explicit revised technical decision, not an automatic extension of the same infrastructure task."
- Acceptance: The plan states the box in working days as a scope-control limit. The task record says how a working day is counted, and counts the days used.
- Acceptance: When the box is exhausted before the decision, the scope closes under REQ-036, and no further work starts without the owner's recorded decision.
- Depends on: REQ-001

### REQ-003 — Earlier records, examples and deliveries keep their bytes
- Requirement: The records, scripts, examples and judged evidence of C279, C280 and C281, and every other historical record, keep their bytes. A source that uses none of this scope's additions keeps its delivered bytes and its meaning.
- Source: AG, "Preserve meaning and evidence": "Preserve product/semantic/foundation/diagram/maintenance history, archive hashes and failed evidence; record new decisions/results separately."
- Source: DR, decision 3: "Existing contracts are preserved; explicit migrations only where needed."; T281 REQ-003 as precedent.
- Acceptance: A preservation record shows that the directories of C279, C280 and C281 under `docs/engineering/` and every existing project under `examples/authoring/` are byte-identical between the base revision and the candidate.
- Acceptance: C281's judged revision, delivered again at the candidate, has the GLB and sidecar SHA-256 that C281's OUTPUTS.json records. A difference is reported with its cause and is decided under REQ-037 before integration.
- Depends on: REQ-001

### REQ-004 — The exterior is complete in RH5's minimum sense, as named components
- Requirement: The exterior of the original compact car, built on the construction of C281's accepted shell, holds recognizable body panels with coherent shared boundaries, windows with glazing, front and rear lamps, and wheels with tires. Each is a named component that an agent can inspect and edit separately.
- Source: RH5 section 3, A: "Build on C281’s accepted shell to produce the exterior already selected in the project’s direction:" with the items "Recognizable body panels and coherent shared boundaries.", "Windows and glazing with explicitly defined geometry and appearance.", "Front and rear lamps.", "Wheels and tires that retain their intended relationships to the body." and "Named components that an agent can inspect and edit separately."
- Source: RH5 section 4, the row "**Exterior completeness**": "The selected panels, glazing, lamps, and wheels exist and meet a visual rubric fixed before the judged sessions."
- Source: DR, stage 3: "Original car with convincing proportions, shared boundaries, panels, glass, lights and wheels."
- Acceptance: The criteria record of REQ-028 names every component of the exterior by kind: panel, glazing, lamp, wheel and tire. The judged revision holds each of them under a stable identity of its own, in the store and in the sidecar.
- Acceptance: At readiness a scripted client shows, for each named component, that an inspection through the public tools returns the component's own identity and parameters, and that an edit of one of its authored parameters is accepted.
- Acceptance: Each shared boundary between two components is named in the criteria record and passes the boundary rows declared for it. The views show no unintended gap, overlap or shading step there.
- Depends on: REQ-001

### REQ-005 — Details carry declared relationships that the edits exercise
- Requirement: Each detail of the exterior is tied to the body by a relationship that the source declares, so that it follows the dimensions it depends on: a window follows the cabin, a lamp stays attached to its panel, and a wheel keeps its axle relationship and its required clearance. Details are chosen for the editing behavior that they exercise.
- Source: RH5 section 3, A: "**Choose details for the editing behavior they exercise.** For example, a window should follow the cabin when its dimensions change. A lamp should remain attached to the correct panel. A replacement wheel should preserve its axle relationship and required clearance. Those relationships provide more useful evidence than adding decorative features that never participate in an edit."
- Acceptance: A record committed before the first judged session lists, for each glazing, lamp, panel and wheel component, the dimensions and components that it depends on, in the source's own expressions.
- Acceptance: The record names, for each detail, the exercise or the declared relationship that it serves. A detail that serves none is listed with the reason for adding it.
- Acceptance: At every configuration of REQ-026 and at every accepted revision of the judged sessions, measurements on the delivered geometry show each window's glazing at its opening, each lamp on its panel and each wheel at its axle station, within tolerances that the criteria record declares.
- Depends on: REQ-004

### REQ-006 — Glazing has explicit geometry and appearance, reported precisely
- Requirement: Each window has glazing with explicitly defined geometry and a declared appearance. The records say precisely what glazing behavior is implemented, and each selected destination is checked for what it shows. Transparent glass is not claimed for a destination where no check shows it.
- Source: RH5 section 3, A: "Windows and glazing with explicitly defined geometry and appearance." and "For glazing, report the implemented behavior precisely and check it in the selected destinations. The current basic opaque materials do not establish transparent-glass behavior."
- Source: PG, section 3: for a material, "alpha is 1 (opaque)". PG, section 11, lists "textures, normal maps, clearcoat, transparency" among what the profile does not support.
- Acceptance: Glazing is a part with geometry and an identity of its own. A region of a panel that is only colored differently is no glazing.
- Acceptance: A record states, for the glazing's material, what the source declares and which factors and modes the GLB carries. For each destination of REQ-031 it states what that destination shows. A difference between destinations is reported as a destination-specific loss or defect.
- Acceptance: If the glazing is delivered opaque, the records and the report say so in those words.
- Depends on: REQ-004, REQ-007

### REQ-007 — A limited, documented material subset
- Requirement: The exterior uses a limited material subset that is sufficient for this object and is documented: for each material, what the source declares, what the delivery carries and what is not supported. No extensive texture library is built.
- Source: RH5 section 3, A: "A limited, documented material subset sufficient for this object." and "It should not depend on completing an interior, vehicle physics, opening doors, or an extensive texture library."
- Source: DR, "GOAL's deferred domains", appearance and textures: "metallic/roughness materials for rubber, basic paint and chrome, then clearcoat and tinted glass, each qualified with a small material test set in the pinned destinations"
- Source: AG, "Preserve meaning and evidence": "Distinguish represented, constructed, evaluated, exported, destination-validated. Expose unsupported behavior, loss, failure, stale results."
- Acceptance: The specification and the help topic `materials` list every material of the subset with its factors and its limits, and the exterior uses no material outside the list.
- Acceptance: A material kind that this scope adds to the three existing opaque ones is checked on a small material test set in each pinned destination before a judged session uses it. The record gives what each destination shows.
- Acceptance: The record says precisely how the lamps appear, and claims no emission of light that no destination check shows.
- Depends on: REQ-001

### REQ-008 — Wheels and tires keep their relationships to the body
- Requirement: The wheels and tires keep their intended relationships to the body at every accepted revision: each wheel stands at its axle station and track, and each wheel arch keeps its declared minimum clearance from the tire.
- Source: RH5 section 3, A: "Wheels and tires that retain their intended relationships to the body."
- Source: RUB, rows T3 and B2; D281: the arch keeps the declared minimum by construction for every admitted crown clearance.
- Acceptance: The existing rows for wheel placement (T3) and arch clearance (B2) pass at every configuration of REQ-026 and at every accepted revision of the judged sessions, with their existing tolerances.
- Depends on: REQ-004

### REQ-009 — The closing slot does not show at the dimensions the edits use
- Requirement: A bounded correction of the closing construction of the nose and the tail removes the visible slot before the complete exterior is accepted. The result holds at the dimensions that the editing exercises use, among them the 2,600 mm wheelbase at which C281's views show the slot, and it does not depend on where the camera stands.
- Source: RH5 section 3, B: "**First, address the closing-slot limitation.** A faint nose slot appears at the 2,600 mm wheelbase under the controlled views. It disappears in the judged 2,700 mm view because of the camera relationship. The current construction rejects a gap below 0.2 mm, so simply reducing the gap is not an available fix."
- Source: RH5 section 3, B: "I recommend a bounded correction of that construction before accepting the complete exterior. Check it at the dimensions used in the editing tasks, including the previously exposed configuration. A favorable camera should not determine whether an ordinary dimension change appears acceptable."
- Source: D281, "Known limits that the result carries": "The gap cannot be narrowed: below 0.2 mm the product refuses the profile (`OKL-E-PARAMETRIC-PROFILE`, minimum knot spacing)."; S281; MEM, `memory-c281-closing-slot-shows-at-2600mm-and-cannot-narrow`.
- Acceptance: Controlled renders by the method of S281 are made at every configuration that an exercise or the readiness gate reaches, among them wheelbase 2,600 mm with overall height 1,450 mm and crown clearance 60 mm. Each configuration is rendered under at least two framings: its own, and one framing that all configurations share.
- Acceptance: No render shows a line at the closure beyond the noise measured at other columns, by a measure and a threshold that the criteria record states beforehand.
- Acceptance: The closure rows G1 and G2, the check of the closing span's self-intersection and the free-boundary check pass at the same configurations.
- Acceptance: A design note says what changed in the closing construction and why the slot no longer shows. A product change that the correction needs follows REQ-037.
- Depends on: REQ-001

### REQ-010 — C281's arch construction is kept
- Requirement: The wheel arches keep C281's construction and their squarer shape. An arch is changed only where it interferes with an explicit exterior requirement of this document, and only as far as that requirement needs. No broad redesign of the arches enters the scope.
- Source: RH5 section 3, B: "The squarer wheel arches are different. The record treats their shape as styling, and they satisfy the declared checks. I would retain them unless they interfere with an explicit exterior requirement. Another broad arch redesign would add work without answering the main authoring question."
- Source: D281, "The arch's shape (A5)": "It is a styling property of this construction, not a defect."
- Acceptance: The record of the starting project lists every difference of the arches' sections and knots from `examples/authoring/arch-corrected-shell`, each with the requirement of this document that needed it, or says that there is none.
- Acceptance: Row B2 holds over the admitted range of crown clearances at readiness, as REQ-026 requires.
- Depends on: REQ-001

### REQ-011 — The model can get comparable previews across an edit
- Requirement: During its work the model can compare the design before and after an edit in previews that share camera and scale. The public interface lets it keep the camera and scale across an edit, or request a matched before-and-after pair.
- Source: RH5 section 3, B: "**Second, provide comparable previews during the agent’s work.** In C281, automatic reframing prevented the model from confidently judging a 50 mm height change. Comparable images were produced later for review. Give the agent a way to retain the camera and scale across an edit, or request a matched before-and-after pair."
- Source: SP, "The render request": "The request accepts only `revision` and `fresh_framing`"; A281: "Both previews reported a changed framing", and the model said that the 50 mm "can't be compared reliably by eye".
- Acceptance: The addition is specified in SP before it is implemented, with its arguments, bounds and refusals. The request still cannot name a script, a path or an argument of the renderer.
- Acceptance: A scripted client makes a height edit of 50 mm and obtains two images, before and after, whose binding records hold the same camera setup and scale. Each result says whether the whole object lies inside the frame.
- Acceptance: In a judged session the model obtains such a comparable pair for at least one dimension edit, and the account quotes what the model says it can judge from the pair.
- Depends on: REQ-013

### REQ-012 — Inspection stays usable on the complete exterior, measured before the judged sessions
- Requirement: Inspection through the public interface stays usable as the object grows. The inspections that the declared tasks need are measured on the completed exterior under the existing limits before any judged session, and each is obtainable by focused inspection, paging or field selection.
- Source: RH5 section 3, B: "**Third, keep inspection usable as the object grows.** C281 had two `result_too_large` errors; one successful response was already close to the response-size ceiling. Use focused inspection, pagination, or explicit field selection where needed. Measure the completed exterior under the existing limits before spending the judged model sessions."
- Source: SP, "Declared bounds": 16,384 bytes for the text of one tool result and 20 items in one page; R281, "Measures": the largest delivered result had 16,224 bytes, and two results were refused as `result_too_large`.
- Acceptance: A readiness record made before the first judged session lists every inspection that the construction and the exercises need on the completed exterior: each named component's identity, each parameter that an exercise edits, and each dependency that a declaration of REQ-014 names. A scripted client runs each one and records the bytes of its result against the bound.
- Acceptance: Each listed inspection returns its facts without `result_too_large`, through a selector, a page size or a field selection that the help describes.
- Acceptance: The result bound, the page size and the time limits of SP keep their values.
- Acceptance: A `result_too_large` in a judged session is listed in the account with what the model did next.
- Depends on: REQ-013

### REQ-013 — The interface changes only by targeted additions, and one interface serves every judged session
- Requirement: The public authoring interface changes only by bounded additions that a selected task of this scope needs, each specified before it is implemented. No general rewrite and no general code editor is made. The interface is fixed before the first judged session and serves every judged session, the non-car one included.
- Source: RH5 section 3, B: "These should be targeted improvements tied to the selected tasks. They do not require a general interface rewrite."; RH5 section 3, D: "The question is whether the same tools and reusable abstractions can support another object without adding a special path for it."
- Source: DR, resume condition: "complete a non-car task through a stable tool interface"; DR, decision 3: "contract versions driven by compatibility"; T279 REQ-019 as precedent.
- Source: AG, "Verify the actual change", Agent interface: "Execute actual protocol cases, including failure/retry; schemas are insufficient."; SP, "Changes": "The rule, the refusal (`OKL-E-ID`, LANG-007) and every argument, result field and outcome keep their meaning"
- Acceptance: Each added or changed operation or argument is recorded with the task that needs it, and is specified in SP with its arguments, bounds, refusals and effect on the source before its implementation is committed. When the existing operations suffice for a task, the record says so.
- Acceptance: An added operation keeps the service's revision check, request identity, reconciliation and at-most-once rule. It is reachable through the adapter with a schema, appears in the card and the help that are generated from the registry, and has executed protocol cases with a refusal and a retry. No operation accepts arbitrary source text for an arbitrary location.
- Acceptance: The identity rule stays: an existing occurrence does not become a different class under its key without the refusal `OKL-E-ID` that the service gives today.
- Acceptance: The record of each judged session holds the interface's identifier and one hash of its tool list, schemas, card and help, and the decision record compares these hashes. If the interface changes between two judged sessions, the change is recorded with its reason, and the criteria record says beforehand how such a change affects the outcome.
- Depends on: REQ-001

### REQ-014 — Each exercise is declared before it runs
- Requirement: Before each exercise, a declaration names the objects and properties that are expected to change and those that must remain unchanged. A legitimate dependent change is then not taken for damage, and an unintended change is detected.
- Source: RH5 section 3, C: "Before each exercise, declare which objects and properties are expected to change and which must remain unchanged. This prevents a legitimate dependent change from being mislabeled as damage, while making unintended changes detectable."
- Source: RH5 section 4, the row "**Preservation**": "Each edit changes its declared dependent objects while preserving named unrelated identities, geometry, and properties."
- Acceptance: A record committed before the first judged session gives, for each exercise of REQ-015 to REQ-019, the request, every object and property that is expected to change with its expected value or relation, and the named objects and properties that must stay as they are.
- Acceptance: After each exercise, a comparison that reads the stored source and the delivered artifacts directly shows each expected change and each preserved property. It does not rest on the model's report.
- Acceptance: A difference in either direction is reported as a finding, and the criteria record says how it is judged.
- Depends on: REQ-005, REQ-028

### REQ-015 — A dependent dimension change
- Requirement: The model changes the wheelbase or the cabin height of the completed exterior, and the relevant panels, openings and attached components follow their declared relationships.
- Source: RH5 section 3, C, the row "**Dependent dimension change**": requested behavior "Change the wheelbase or cabin height, with the relevant panels, openings, and attached components following their declared relationships." and evidence "Requested dimensions are correct; dependent components move correctly; named unrelated parts retain their geometry and properties."
- Acceptance: The requested dimension has its requested value in the delivered geometry, within its declared tolerance.
- Acceptance: Each dependent component that the declaration of REQ-014 names stands where the revision's own expressions place it, and the rows of REQ-005 and REQ-008 pass at the edited revision.
- Acceptance: Each named unrelated part has the same geometry and properties before and after, by the store read and by its delivered mesh.
- Depends on: REQ-014, REQ-022

### REQ-016 — A component replacement
- Requirement: The model replaces a wheel or another reusable exterior component with a compatible variant through the public interface. The part at that place becomes an occurrence of another prepared component, not the same component with other parameter values.
- Source: RH5 section 3, C, the row "**Component replacement**": requested behavior "Replace a wheel or another reusable exterior component with a compatible variant." and evidence "Attachment relationships, dimensions, and clearances remain valid; unrelated components retain their identities and state."
- Source: SP, "Operations": `instantiate` adds a part and `edit` sets authored values; SP, "Limits and known failures": "Edits set authored literal initializers only". No operation replaces a part's component at capture.
- Acceptance: After the replacement the store and the sidecar name the variant at that place. Its attachment relationship, its dimensions and its clearances pass their rows. For a wheel these are T3 and B2 with the variant's own tire radius.
- Acceptance: Every other component keeps its identity and its state, by the store read and by its delivered mesh.
- Acceptance: The declaration of REQ-014 says beforehand what becomes of the replaced part's identity, and the store read shows it as declared.
- Depends on: REQ-013, REQ-014, REQ-022

### REQ-017 — A localized appearance change
- Requirement: The model changes the paint, or the material of one selected component, and only the intended appearance changes.
- Source: RH5 section 3, C, the row "**Localized appearance change**": requested behavior "Change the paint or a selected component’s material." and evidence "Only the intended appearance changes; geometry, identity, and unrelated materials remain intact."
- Acceptance: In the delivered GLB the targeted material has the requested factors.
- Acceptance: The geometry of every mesh, every identity and the factors of every other material are equal before and after.
- Depends on: REQ-014, REQ-022

### REQ-018 — An invalid edit and its recovery
- Requirement: The model submits an edit with an invalid unit or a value out of range. The candidate is refused with the accepted design unchanged, and a valid correction then succeeds.
- Source: RH5 section 3, C, the row "**Invalid edit and recovery**": requested behavior "Submit an invalid unit or out-of-range value, then a valid correction." and evidence "The invalid candidate leaves the accepted design unchanged; the valid recovery succeeds."
- Source: GL: "reject invalid candidates without losing accepted designs"
- Acceptance: The session record shows the refusal with a diagnostic that says what is wrong. A comparison of the stored accepted source and artifacts before and after the refusal shows no change, and the refused candidate is never accepted.
- Acceptance: The valid correction is accepted, and its revision passes the checks of REQ-029.
- Acceptance: The account says how the invalid value arose: by the model's own action or by its instructions.
- Depends on: REQ-014, REQ-022

### REQ-019 — A stale revision and its recovery
- Requirement: The model attempts an edit against an outdated revision. The system refuses it, names the current accepted state and preserves it, and the model reconciles and retries successfully.
- Source: RH5 section 3, C, the row "**Stale revision and recovery**": requested behavior "Attempt an edit against an outdated revision, then reconcile and retry." and evidence "The system identifies the current accepted state and preserves it during refusal."
- Acceptance: The session record shows the refusal naming the current accepted revision. The stored accepted source and artifacts are the same before and after it.
- Acceptance: The model's retry against the current revision is accepted.
- Acceptance: The record made before the sessions says how the stale revision arises, and whether a second client takes part.
- Depends on: REQ-014, REQ-022

### REQ-020 — The sequence is fresh, and at least two successes exercise dependencies or component structure
- Requirement: The five exercises form a fresh sequence of edits that this scope's judged sessions make on the completed exterior. At least two of its successful edits exercise dependencies or component structure.
- Source: RH5 section 3, C: "The most important deliverable should be a fresh sequence of edits to the completed exterior." and "At least two successful edits should exercise dependencies or component structure. That makes the result more informative than repeating two easy parameter substitutions."
- Source: DR, "Reassessments": "After the static exterior, inspect a fresh sequence of dimension, component and appearance edits."; DR, resume condition: "make at least two meaningful edits that preserve unrelated parts"
- Acceptance: The decision record of REQ-035 lists every edit of the sequence with its outcome, and counts the successful ones that exercised a declared dependency or component structure. The count is at least two, and each has its preservation evidence under REQ-014.
- Acceptance: An edit that only replaces one value and has no declared dependent change is not counted among the two.
- Depends on: REQ-015, REQ-016, REQ-017, REQ-018, REQ-019

### REQ-021 — Reusable components are used where they help, and their preparation is recorded apart from the model's work
- Requirement: The scope uses reusable prepared components where they help, and records the work of preparing them separately from the model's work. The records say what the host supplied and what the model constructed.
- Source: RH5 section 3, C: "Use reusable components where they help. Record the work needed to prepare them separately from the model’s work. That distinction will matter when evaluating the total cost of using OntoKin."
- Source: RH5 section 1: "That demonstrates useful constrained authoring; it does not establish that the model independently designed the underlying surfaces."; R281, "What the host supplied and what the model constructed", as precedent.
- Acceptance: A record lists side by side what the host supplied and what the model constructed: the components, the starting project, the instructions and the tools on one side, and the model's actions on the other.
- Acceptance: The preparation effort is recorded for each prepared item with its time, apart from the sessions' times, tool calls and tokens.
- Acceptance: The report states who designed the surfaces and the components, and claims no design by the model that the sessions do not show.
- Depends on: REQ-001

### REQ-022 — The model constructs the exterior and makes the edits through the public interface
- Requirement: The model completes the selected construction and the edits through the public interface. Any manual repair or intervention is recorded, and it affects the outcome as declared beforehand.
- Source: RH5 section 4, the row "**Agent control**": "The model completes the selected construction and edits through the public interface. Any manual repair or intervention is recorded and affects the outcome as declared beforehand."
- Source: DR, stage 3: "The model can create and make meaningful localized edits without routine manual mesh surgery. Comparison readiness is reassessed here."; DR, resume condition: "the model can construct the static car"; T279 REQ-018 as the approved meaning of construction by the model.
- Acceptance: The construction's starting revision holds no assembled exterior: none of the exterior's body, panel, glazing and lamp components is placed, and no prepared component contains the complete exterior. In the judged exterior each of these components was added by a tool call of the model in this scope's sessions.
- Acceptance: From each session's starting revision to its last accepted revision, the source changes only through the model's public tool calls. The store reads and the adapter's log show it.
- Acceptance: Every intervention and every manual repair is listed with its time, its content and its reason. The criteria record states, before the first judged session, how each affects the outcome, and the decision applies that rule.
- Depends on: REQ-013, REQ-023, REQ-026

### REQ-023 — At most six new model sessions, authorized by the owner before the first
- Requirement: The scope uses at most six new model sessions: two for construction and integration, two for edits and recovery, one for the non-car task and one contingency session. Which model performs them, through which client, with which settings and at whose cost is the owner's recorded choice, made before the first session.
- Source: RH5 section 5: "**At most six new model sessions:** two for construction and integration, two for edits and recovery, one for the non-car task, and one contingency session."
- Source: RH5 section 5: "The previous eight-session allocation is fully consumed. The next scope therefore needs its own declared session budget; there is no remaining allocation to carry forward."
- Source: D281, "The box and the ledger": "Any further model session needs the owner's decision on a new ceiling."; T279 REQ-023 as precedent; AG: "Do not wait for hosted CI, retry blocked jobs or enable paid execution."
- Acceptance: A record made before the first session names the model, the client and its version, the settings that the client exposes, how a session starts, what a session can see besides the interface, and the owner's authorization with its date and its ceiling.
- Acceptance: The authorization names the split of the sessions. Without another recorded choice of the owner, the split is RH5's.
- Acceptance: The ledger lists every session of the scope. A failed, repeated or interrupted session counts against the ceiling, and the ledger never passes six.
- Acceptance: The record made before the first session says what the contingency session may be used for. Each use is reported with its reason, and the results of every attempt stay in the result record.
- Acceptance: No API key is read or used. A scripted client is no model session. The committed account holds no account identifier, email address or home-directory path.
- Depends on: REQ-001

### REQ-024 — Token, time and tool-call ceilings are declared before execution
- Requirement: Ceilings on tokens, elapsed time and tool calls are declared for each session before execution, informed by the recent measured sessions.
- Source: RH5 section 5: "Token, elapsed-time, and tool-call ceilings declared before execution, informed by the recent measured sessions."
- Source: A281: the ledger of the eight sessions of C279 to C281, with their seconds, tool calls and limits. C281's `evidence/SESSIONS.json` holds the token use that the client reported.
- Acceptance: The record made before the first session gives each session's ceilings on tokens, elapsed seconds and tool calls. It names the measured sessions that each ceiling is derived from, and says for each ceiling whether the launcher enforces it or the account checks it afterwards.
- Acceptance: The account reports each session's actual tokens, seconds and tool calls against its ceilings.
- Acceptance: A session that reaches a ceiling is reported as such and counts against the six. The criteria record says beforehand how its results are judged.
- Depends on: REQ-023

### REQ-025 — Every judged attempt and every failure is in the result record
- Requirement: Every judged attempt, failed tool call, retry, rejected candidate and intervention appears in the result record.
- Source: RH5 section 4, the row "**Evidence**": "Every judged attempt, failed tool call, retry, rejected candidate, and intervention appears in the result record."
- Source: MEM, `memory-c279-session-account-lists-tool-errors`: "An account of model sessions must mark every call with is_error and say what the model did next."
- Acceptance: The account gives, for each session, every tool call with its name, the bytes of its result, its duration and its outcome. It marks every call that returned an error, was refused or was repeated, with what the model did next.
- Acceptance: A script derives the counts of sessions, tool calls, errors, refusals, rejected candidates and interventions from the raw session records, and the counts in the result record equal them.
- Acceptance: A session that failed, was interrupted or was repeated stays in the result record with its results.
- Depends on: REQ-023

### REQ-026 — A readiness gate passes before any judged session
- Requirement: Before any judged session, a scripted client assembles the completed exterior from the prepared project, and the exterior passes its checks at every configuration that an exercise reaches and over the admitted range of every model-editable parameter that a declared minimum depends on.
- Source: RH5 section 3, B: "Measure the completed exterior under the existing limits before spending the judged model sessions." and "Check it at the dimensions used in the editing tasks, including the previously exposed configuration."
- Source: RH5 section 4, the row "**Geometry**": "Dimensions, boundaries, openings, and clearances meet their declared tolerances, including the configurations used in the edits."
- Source: MEM, `memory-c280-declared-minimum-not-constructed`: "A readiness gate must cover the admitted range of every model-editable parameter that a declared minimum depends on, not only the planned values."; T281 REQ-007 and REQ-008 as precedent.
- Acceptance: A configuration record, committed before the run, lists every configuration: each state that an exercise starts from or reaches, the 2,600 mm wheelbase configuration of S281, and values across the admitted range of each such parameter.
- Acceptance: At every configuration the geometry rows of REQ-029, the slot check of REQ-009, the resource measures of REQ-032 and the inspections of REQ-012 pass, with expected values computed from that configuration's own expressions.
- Acceptance: A dated readiness record gives a passing verdict for these checks and for the host's preliminary visual assessment. No judged session starts while either verdict fails.
- Depends on: REQ-009, REQ-012, REQ-029, REQ-032

### REQ-027 — One fresh, small non-car task through the same interface
- Requirement: A model completes one small non-car task through the same tools and reusable abstractions, with no special path added for that object. The task demonstrates construction or a meaningful edit, preservation, a preview and checked delivery, and its requirements differ from those of the existing worked examples.
- Source: RH5 section 3, D: "Include a small non-car task before declaring comparison readiness. An instrument enclosure or cabinet variant would be appropriate, provided its requirements differ from the existing worked examples."
- Source: RH5 section 3, D: "The question is whether the same tools and reusable abstractions can support another object without adding a special path for it." and "Keep this small. It should demonstrate construction or a meaningful edit, preservation, preview, and checked delivery. It is a transfer check, not a second flagship project."
- Source: DR, resume condition: "complete a non-car task through a stable tool interface"; T279 REQ-024: the earlier check on the instrument housing states that "the check is not the non-car task of the direction's resume condition".
- Acceptance: The task sheet is part of the criteria record. It gives the object, the task's requirements, the expected changes and the preserved properties, and says how its requirements differ from those of each existing worked example.
- Acceptance: One judged session performs the task through the interface of REQ-013, the same interface that serves the car sessions.
- Acceptance: The session record shows a preview delivered to the model. A fresh GLB and sidecar of the result pass the applicable artifact checks, and the store read shows the declared changes and the preserved properties.
- Acceptance: A search of the product code under `ontokin/` finds no name of the object's classes, components or parameters, and the review of REQ-034 finds no code path that serves only this object or only the car.
- Acceptance: The records call the result a transfer check on one small object and claim no general support from it.
- Depends on: REQ-013, REQ-023, REQ-028

### REQ-028 — The criteria are frozen before the judged sessions
- Requirement: The acceptance criteria are frozen before the judged sessions, and the authoring process does not change them. They hold RH5's eight acceptance areas with their conditions, the visual rubric, the tolerances and thresholds, and the rules that this document requires to be declared beforehand.
- Source: RH5 section 4: "Freeze the criteria before the judged sessions and keep the authoring process from changing them."
- Source: RH5 section 4, the row "**Exterior completeness**": "The selected panels, glazing, lamps, and wheels exist and meet a visual rubric fixed before the judged sessions."
- Source: D281, "The rubric": "No row, criterion or tolerance was chosen after a result"; RUB: "Nothing is removed or loosened."; T279 REQ-028 as precedent.
- Acceptance: One criteria record is committed before the first judged session, and the record made before the sessions holds its SHA-256. It contains the eight areas of RH5's table in RH5's words, the visual rubric with its criteria for reading the views, every tolerance and threshold, the declarations of REQ-014 and the task sheet of REQ-027.
- Acceptance: The criteria record states the rules on interventions and manual repairs (REQ-022), on a session that reaches a ceiling (REQ-024), on the use of the contingency session (REQ-023) and on a change of the interface between judged sessions (REQ-013).
- Acceptance: The visual rubric starts from RUB. Each criterion that it adds, changes or leaves out is listed with its reason. The existing tolerance rows keep their values, and a row that the scope adds is declared before a judged session delivers the geometry that it judges.
- Acceptance: After the first judged session starts, no criterion, tolerance, threshold or rule is added, removed or loosened. The decision record shows the criteria record's SHA-256 unchanged, or lists each change with the owner's recorded decision for it.
- Acceptance: No model session can read or write the criteria record.
- Depends on: REQ-001

### REQ-029 — Numerical checks inspect the resulting geometry, and each decisive check is itself checked
- Requirement: Dimensions, boundaries, openings and clearances meet their declared tolerances at every judged configuration. Numerical checks read the resulting geometry where that is possible and do not rest on values copied into metadata, and each decisive check is shown to fail on a case that violates it.
- Source: RH5 section 4, the row "**Geometry**": "Dimensions, boundaries, openings, and clearances meet their declared tolerances, including the configurations used in the edits."
- Source: RH5 section 4: "Numerical checks should inspect the resulting geometry where possible, rather than trusting values copied into metadata." and "That supports checking the evaluator itself and keeping exact, executable measurements wherever the requirement permits them."
- Source: R281, "The judged shell", as precedent: its controls at the judged revision, "each failing as declared". R281, "Limits": "The 1.0 mm bound, the box and the declared tolerances are engineering targets."
- Acceptance: The criteria record names, for each numerical criterion, what it reads: the delivered GLB's geometry, or the sidecar or the store with the reason why the geometry cannot answer. A criterion that reads the sidecar has a probe of the delivered mesh beside it where one is possible.
- Acceptance: All rows pass at every accepted revision of the judged sessions and at every readiness configuration, or each failure is reported with its value and enters the decision.
- Acceptance: For each decisive check, a control with a deliberately violated value fails as declared at the judged revision.
- Acceptance: The independent deviation bound of 1.0 mm stays an engineering target, and no result is called exact geometry.
- Depends on: REQ-028

### REQ-030 — Controlled visual review stays a separate check
- Requirement: The visual review of the exterior is a separate check under controlled views and the frozen rubric. A measurement does not pass a visual judgment, and an image does not pass a numerical check.
- Source: RH5 section 4: "Retain controlled visual review as a separate check. Geometry measurements and images answer different questions."
- Source: RH5 section 4, the row "**Exterior completeness**": "The selected panels, glazing, lamps, and wheels exist and meet a visual rubric fixed before the judged sessions."
- Source: DR, conditions on the next study: "visual judgments need a stated rubric and controlled views"; RUB: "no visual judgment is passed by a numerical tolerance, and no numerical check is passed by an image"
- Source: MEM, `memory-c280-highlight-line-can-be-an-inter-reflection`: a visible line is tested with controlled renders before it is called a defect.
- Acceptance: The fixed views and the highlight-line view of the judged revision are bound to its revision, its GLB, the settings and the renderer. Each judged before-and-after pair shares one framing.
- Acceptance: The Director records what each view shows before giving a verdict, by the rubric's criteria. The reviewer of REQ-034 forms its own verdicts from the same images.
- Acceptance: A line or band that the numerical rows pass is tested with controlled renders before it is called a defect.
- Acceptance: The area of exterior completeness passes only when the selected panels, glazing, lamps and wheels exist, as REQ-004 requires, and the views meet the frozen rubric.
- Depends on: REQ-028

### REQ-031 — Fresh deliveries reproduce the accepted source, and destination losses are reported
- Requirement: Fresh exports reproduce the accepted source and pass the selected artifact checks. The judged exterior is checked in Blender, in the web viewer and by one import through C278's Unreal route, in that order, and every destination-specific loss and defect is reported.
- Source: RH5 section 4, the row "**Delivery**": "Fresh exports reproduce the accepted source and pass the selected artifact checks. Destination-specific losses and defects are reported."
- Source: DR, "GOAL's deferred domains", simultaneous backends: "judged in Blender first, a web glTF viewer second and Unreal third"; UB; T281 REQ-013 and REQ-014 as precedent.
- Acceptance: For each revision that a judged session accepted, two fresh deliveries are byte-identical and equal to the session store's, and each sidecar names its revision and its GLB.
- Acceptance: The independent GLB checker, the normal rows, the deviation bound and the Khronos validator with Three.js pass at each such revision, or each failure is reported with its value.
- Acceptance: A destinations record gives, for Blender 5.2.5, the offline web viewer and one import into Unreal Engine 5.8.4 through C278's route, the check that was made and what was observed: extents, identities, material factors, and how the glazing and the lamps show.
- Acceptance: A loss or defect that a destination shows is listed for that destination. The streaks that C280's and C281's Unreal renders show are reported again if they appear.
- Acceptance: The owner is told before the Unreal editor starts. No engine physics enters the scope.
- Depends on: REQ-029

### REQ-032 — The exterior stays within the unchanged limits
- Requirement: The actual exterior stays within the applicable operation, time, tessellation and output limits. The ordinary limits of 100,000 operations and 30,000 ms and the applicable tessellation limits keep their values.
- Source: RH5 section 4, the row "**Resources**": "The actual exterior remains within the applicable operation, time, tessellation, and output limits."
- Source: RH5 section 5: "The existing ordinary limits of **100,000 operations and 30,000 ms**, together with the applicable tessellation limits."
- Source: DR, "What changes and what stays": "the ordinary source ceilings of **100,000 operations and 30,000 ms**"; PG, section 5; R281, "Measures".
- Acceptance: At readiness and at every accepted revision of the judged sessions, the record gives the counted operations of each construction action, edit and export, the elapsed times, the tessellation units, the triangles, the mesh memory, the GLB size and the largest tool result, each beside its limit.
- Acceptance: Every value is within its limit. The preservation record shows that no ceiling, budget, limit or quality setting was raised.
- Acceptance: A need to raise a limit stops the work on that point and is reported as a blocker under REQ-036.
- Depends on: REQ-004

### REQ-033 — One result table is derived from executed checks and session records
- Requirement: The scope produces one result table that is derived from executed checks and session records. The authoring agent's explanation may accompany it, and the recorded measurements determine every numerical outcome.
- Source: RH5 section 4: "The next scope should produce one result table derived from executed checks and session records. The authoring agent’s explanation can accompany it, but the recorded measurements should determine numerical outcomes."
- Acceptance: The table has a row for each of the eight acceptance areas, for each exercise and for the non-car task, with its outcome and the evidence file and field that the outcome comes from.
- Acceptance: A committed script builds the table from the evidence files and the session records. Running it again on the same inputs gives the same table.
- Acceptance: An explanation by the model or by the author stands apart from the outcomes, and no numerical outcome is taken from it.
- Depends on: REQ-025, REQ-029, REQ-031, REQ-032

### REQ-034 — A separate reviewer rebuilds the result and reruns the decisive checks
- Requirement: A separate reviewer rebuilds the delivered result and reruns the decisive checks from the recorded inputs, and gives verdicts of its own.
- Source: RH5 section 4, the row "**Review**": "A separate reviewer rebuilds the delivered result and reruns the decisive checks from the recorded inputs."
- Source: WF, ROLE: "Independence requires an actual separate worker inspecting the candidate."; WF, PROTOCOL section 5: "Required independent review: reviewer identity, inspected candidate, acceptance criteria."; T281 REQ-016 as precedent.
- Acceptance: The review record names the reviewer, the inspected commit and the reviewer's own worktree. The reviewer rebuilds the accepted revisions through the public interface from the recorded inputs, and compares the GLBs and sidecars with the recorded SHA-256 values.
- Acceptance: The reviewer runs the decisive checks itself, among them the geometry rows, the preservation comparisons of the exercises, the slot check and the script of the result table. It reports every number that differs from the records.
- Acceptance: The reviewer commits its notes on the views before it reads the author's assessment, and gives its own verdict for each of the eight areas.
- Acceptance: Every mandatory finding is closed by a change or by the owner's recorded decision, and the changed parts are read again. A self-review does not close this requirement.
- Depends on: REQ-033

### REQ-035 — The scope ends with one acceptance decision and the reassessment of comparison readiness
- Requirement: The scope ends with exactly one recorded decision. It says whether the complete exterior, the verified editing sequence and the non-car result are accepted, and it reassesses comparison readiness against the adopted resume condition. A pass is a decision about readiness. It is not a comparison and not a claim of advantage.
- Source: RH5, opening: "The next task should produce a complete static car exterior, show that an agent can make consequential changes while preserving the rest of the design, and finish with a decision on whether OntoKin is ready for a new comparison with direct Blender/Python."
- Source: RH5 section 6: "**The next task should end with a complete exterior, a verified editing sequence, one non-car result, and a comparison-readiness decision.**" and "If the completed object supports reliable dependent edits and the same interface transfers to another object, the project has earned that comparison. If success repeatedly requires special-purpose repairs for each object, the representation needs reassessment."
- Source: DR, resume condition: "Resume planning a formal comparison when Stage 3 passes: the model can construct the static car, make at least two meaningful edits that preserve unrelated parts, and complete a non-car task through a stable tool interface. Do this before funding another broad capability family; do not wait for every cosmetic detail or complete vehicle physics."
- Acceptance: A dated decision record gives a verdict with its evidence for each of the eight areas, by the Director and by the reviewer separately. Stage 3's gate passes only when every area passes and the review of REQ-034 has accepted the candidate.
- Acceptance: The record gives a verdict for each part of the resume condition: the construction of the static car by the model, at least two meaningful edits that preserve unrelated parts, the non-car task, and the stable interface. It states comparison readiness as reached only when the gate passes and all four hold.
- Acceptance: The record lists every repair that was made for one particular object or task during the scope, with its cause, and says what these repairs mean for the representation.
- Acceptance: On a pass the record recommends, as a proposal, that the planning of a formal comparison resumes before another broad capability family is funded. It names RH5's section 6 and DR's conditions on the next study as material for that scope's own requirements.
- Acceptance: What follows is the owner's selection, with its own requirements. STATUS, CURRENT and the report state the result and the next unmet gate.
- Depends on: REQ-020, REQ-027, REQ-034

### REQ-036 — A miss closes the scope with the achieved result and the specific blocker
- Requirement: If the task misses its acceptance conditions, or exhausts its box or its session ceiling, it closes with the achieved result and the specific technical blocker. The same work is not extended automatically, and no check is weakened.
- Source: RH5 section 5: "If the task misses its acceptance conditions, close it with the achieved result and the specific technical blocker. Then decide whether to change the representation, change a narrowly scoped backend capability, or reduce the demonstration through an explicit new decision. Avoid automatically extending the same work or weakening the checks."
- Source: DR, "Reassessments": "If these fail, fix the authoring abstractions or reduce the demonstration before adding more surface detail."
- Acceptance: The inspectable result reached so far is committed and preserved, and the closing records name each unmet requirement by its ID.
- Acceptance: The decision record names the specific technical blocker: the construct, operation, limit or destination that failed, with its evidence.
- Acceptance: The record sets out RH5's three choices with the author's recommendation as a proposal: to change the representation, to change a narrowly scoped backend capability, or to reduce the demonstration.
- Acceptance: The choice is the owner's explicit new decision. No criterion, tolerance, threshold or limit is loosened to reach a pass, and no further session or working day is used without the owner's recorded decision.
- Depends on: REQ-002, REQ-023

### REQ-037 — GOAL's invariants hold, contracts are versioned by compatibility, and the core stays dependency-free
- Requirement: Accepted `.ok` source stays authoritative, with stable identities, units, revision safety, explicit loss and bounded execution. A source, protocol, store or export version changes only where its compatibility contract requires it, and no runtime dependency is added without a recorded decision.
- Source: DR, "What changes and what stays": the list that begins "These stay authoritative"; DR, decision 3: "contract versions driven by compatibility"; DR, decision 4: "A limited native curve and surface implementation first; Manifold optionally, for demonstrated closed-solid Boolean operations; OpenCASCADE deferred for this milestone."
- Source: AG, "Preserve meaning and evidence": "Semantic changes: explicit versioned decision, synchronized grammar/examples/diagnostics, conformance evidence. Never change expectations to pass tests."
- Acceptance: Each public identifier or contract that the scope adds or changes is recorded with its compatibility decision, and its specification, examples, diagnostics and conformance evidence change together. Existing sources keep their bytes and meaning, as REQ-003 requires.
- Acceptance: `dependencies = []` holds at the candidate. Manifold enters only on a demonstrated closed-solid Boolean need with the owner's recorded decision, and OpenCASCADE does not enter.
- Acceptance: No expectation, tolerance or frozen evidence file is changed to make a test pass.
- Depends on: REQ-001

### REQ-038 — The required checks run, and main's known failures are classified and not repaired
- Requirement: The checks that the changed scope requires run on the owner's prepared environment. Integration follows the rule of no new or worsened failures: the recorded baseline failures and skips are preserved and classified, and their repair is not part of this task.
- Source: RH5 section 4: "For integration, follow the project’s existing rule: **no new or worsened failures**. Preserve the recorded baseline failures and skips without turning this task into unrelated cleanup."
- Source: AG, "Verify the actual change": "Only a new or worsened failure blocks." and "When checking would cost far more than the change it checks, tell the owner plainly before going on."
- Source: MEM, `memory-c280-copied-tests-with-skip-guards-must-be-seen-to-run` and `memory-c281-notice-before-a-long-run-is-its-own-message`.
- Acceptance: A checks record lists the checks that AG's table requires for the actual changes, each with its command, revision and result: the routine driver with `--full`, the unit suite and conformance for runtime changes, executed protocol cases for the interface, the exporter and viewer checks, the documentation verifier and the workflow check.
- Acceptance: The candidate's run is compared with main's recorded run on the same host by test ID and reason. Only a new or worsened failure blocks.
- Acceptance: The scope's own tests are seen to run, not skip, in the verbose log.
- Acceptance: Before a long or visible run, the owner is told in a message of its own what runs and for how long.
- Depends on: REQ-034

### REQ-039 — Reviewed work is integrated under the lease, with outputs outside Git and regeneration verified
- Requirement: The reviewed work is integrated as development under the main integration lease. GLBs, renders, engine outputs and raw session records stay outside Git with a manifest, and a regeneration in a fresh checkout reproduces the judged deliveries and views.
- Source: AG, "Coordinate parallel workers and main integration"; WF, PROTOCOL sections 5 and 7; T281 REQ-018 and REQ-019 as precedent.
- Acceptance: The integration record names the base, the candidate, the merge commit, the lease, the checks of the resulting main and the dispositions of branches and worktrees.
- Acceptance: A manifest lists every kept output under `../OntoKin-local/` with its size, SHA-256, command and revision. No binary output is tracked, and the sessions' raw records are archived in two places with one SHA-256.
- Acceptance: A regeneration in a fresh checkout reproduces the judged deliveries and views, and its comparison is recorded.
- Depends on: REQ-035

### REQ-040 — Results are described within their limits, and deferred work does not start
- Requirement: The records describe the result for what was tried: one car exterior, one small non-car object, the model and the number of its sessions, and one host. They claim no advantage, no destination support, no exact geometry, no release and no general 3D platform. No interior, vehicle physics, opening doors, texture library, authored motion, engine simulation or formal comparison starts.
- Source: RH5, opening: "It does not yet support expanding indefinitely into a general 3D platform."; RH5 section 3, A: "The scope should end when the exterior is useful for testing authoring. It should not depend on completing an interior, vehicle physics, opening doors, or an extensive texture library."; RH5 section 3, D: "It is a transfer check, not a second flagship project."
- Source: GL: "No comparative advantage is claimed."; AG: "Claim no untested destination, universal numerical accuracy, unrun benchmark/job or whole-product coverage from a small corpus."
- Acceptance: The report states these limits, and a search of the scope's records finds no claim beyond them.
- Acceptance: No file of the scope starts work that the section "Out of scope" lists.
- Depends on: None.

## Decisions

- D01: One document for one scope. RH5 recommends "one bounded completion of the static exterior and its editing workflow", with the non-car task and the readiness decision inside it. This capture therefore made one document. RH5 also proposes a title for the task, which the section "Captured user intent" quotes. This document's title shortens it and names the stage, as the catalog's earlier titles do.
- D02: RH5 is a recommendation that the owner supplied. Its statements are captured as requirements because the owner made RH5 the subject of this document (U01), as the owner did with RH3 and RH4. RH5 calls its exercises "proposed requirements for the next scope" and its budget "proposed planning limits". They are settled by the owner's approval of this document, not by this capture.
- D03: No selection, no model and no session is recorded here. CUR says that the next action awaits the owner's direction, and DR gives every stage its own requirements and the owner's selection. U01 is a request for requirements. The selection of the scope (REQ-001) and the authorization of the sessions (REQ-023) are separate acts of the owner, as they were for C279 to C281. This document fixes only the upper bounds that RH5 proposes: three working days and six sessions.
- D04: What construction by the model means. RH5's row on agent control says: "The model completes the selected construction and edits through the public interface." T279 settled what that means for the first shell, in its D06 and REQ-018: the starting revision holds no assembled shell, and each body component is added by the model's own tool call. REQ-022 applies the same meaning to the complete exterior. Whether the starting project or the model places the wheel references stays with planning, as before.
- D05: What a component replacement is. RH5 sets the component replacement beside the dependent dimension change, and asks that at least two successful edits "exercise dependencies or component structure", which it calls more informative than "two easy parameter substitutions". REQ-016 therefore reads a replacement as the exchange of the component at one place for another prepared component, and not as new parameter values for the same component. The interface has no such operation at capture, so the scope adds a bounded one under REQ-013. Its name, its arguments and what becomes of the replaced part's identity are left to planning, within the identity rule that REQ-013 keeps.
- D06: Glazing and lamps. RH5 asks for glazing "with explicitly defined geometry and appearance", for a precise report of the implemented behavior and for a check in the destinations. It does not ask for transparent glass, and it notes that the present opaque materials do not establish it. Whether the glazing transmits light, and by which material feature, is therefore left to planning within REQ-006 and REQ-007, and the criteria record fixes it before the judged sessions. A new material kind is a versioned addition under REQ-037 with its small test set (REQ-007). Of the lamps RH5 says only that they exist and stay attached to their panels. REQ-007 asks in addition that their appearance is reported precisely.
- D07: The destinations and the artifact checks. RH5 speaks of "the selected destinations" and "the selected artifact checks" without listing them. DR orders the destinations as Blender, a web glTF viewer and Unreal, and C279 to C281 checked each judged shell in these three with one set of artifact checks. REQ-031 keeps both.
- D08: The stable interface. DR's resume condition asks for "a stable tool interface", and RH5 asks whether the same tools support another object "without adding a special path for it". REQ-013 makes this observable by one interface hash in all judged sessions, the non-car one included. REQ-027 adds a search and a review for code that serves one object only.
- D09: Rules that are declared beforehand. RH5 asks that an intervention "affects the outcome as declared beforehand" and gives no rule. This document treats three further cases in the same way: a session that reaches a ceiling, the use of the contingency session, and a change of the interface between judged sessions. The scope states these rules in the criteria record before the first judged session (REQ-028). None of them is an unsettled requirement. RH5 asks that the effect be declared and says when, as T279's D05 found for the tolerances that RH3 left to be declared.
- D10: Who judges. RH5 asks for a decision and for a separate reviewer, and names no judge. As in C279 to C281, the Director applies the criteria with their evidence, an independent reviewer forms verdicts of its own (REQ-034), and the gate passes only when every area passes and the review has accepted the candidate (REQ-035). The reassessment of comparison readiness is a finding of the decision record. To resume the planning of a comparison stays the owner's selection, because DR gives every following scope to the owner.
- D11: The readiness gate. RH5 asks in three places for checks before the judged sessions or at the configurations of the edits. REQ-026 gathers them into one gate before any judged session, as T281 did. It applies the lesson of C280 that such a gate covers the admitted range of every parameter that a declared minimum depends on.
- D12: Section 6 belongs to the following scope. RH5's section 6 describes the comparison that should follow a pass. This document does not capture its six conditions as requirements. REQ-035 carries them into the decision record as material for that scope's own requirements, beside DR's conditions on the next study. The comparison itself is out of scope.
- D13: The external research. RH5's section 2 and one paragraph of its section 4 rest on three external pages. They explain why RH5 values reliable edits, preservation and a checked evaluator. No requirement cites them, and the check at capture could not confirm two of their details in full, as the table "RH5's statements checked at capture" shows.
- D14: The slot and the arch. RH5 treats C281's two known limits differently: the closing slot is corrected (REQ-009), and the squarer arch is kept (REQ-010). RH5 asks for no general capability for the slot. If a bounded correction cannot remove it, the scope closes under REQ-036 with that blocker.
- D15: Acceptance lines that go beyond the words of a source only make a sourced requirement observable. They add no new outcome. Examples are the two framings of the slot check (REQ-009), the scripted 50 mm case for comparable previews (REQ-011), the interface hash (REQ-013), the preservation record and the second delivery of C281's judged revision (REQ-003), the search for an object's names in the product code (REQ-027), the script of the result table (REQ-033), and the manifest, the two archive places and the regeneration (REQ-039), which follow T281 and PROTOCOL.
- D16: The decisions that the scope needs from the owner, and where each is recorded: the selection of the scope (REQ-001), and the model, its client, its settings, its cost and the split of the sessions (REQ-023). Only if they arise: a change of the criteria after the first judged session (REQ-028), Manifold on a demonstrated need (REQ-037), a change of a limit (REQ-032), a mandatory review finding that is closed by decision (REQ-034), what follows a miss (REQ-036) and what follows a pass (REQ-035). This document records none of them.
- D17: How RH5's parts map to this document's requirements:

| Source | This document |
| --- | --- |
| RH5, opening and proposed title | REQ-002, REQ-035, REQ-040 |
| RH5 section 1 | REQ-021, REQ-040 |
| RH5 section 2 | Context only (D13) |
| RH5 section 3, A: the six items | REQ-004, REQ-006, REQ-007, REQ-008 |
| RH5 section 3, A: details chosen for the edits; glazing; where the scope ends | REQ-005; REQ-006; REQ-040 |
| RH5 section 3, B: the closing slot; the arches | REQ-009; REQ-010 |
| RH5 section 3, B: comparable previews; inspection; targeted improvements | REQ-011; REQ-012, REQ-026; REQ-013 |
| RH5 section 3, C: the five exercises | REQ-015 to REQ-019 |
| RH5 section 3, C: at least two; the declarations; reusable components | REQ-020; REQ-014; REQ-021 |
| RH5 section 3, D | REQ-013, REQ-027 |
| RH5 section 4: the result table | REQ-033 |
| RH5 section 4: the eight areas, in the table's order | REQ-004 and REQ-030; REQ-029; REQ-014; REQ-022; REQ-031; REQ-032; REQ-025; REQ-034 |
| RH5 section 4: frozen criteria; geometry over metadata and the checked evaluator; visual review; integration | REQ-028; REQ-029; REQ-030; REQ-038 |
| RH5 section 5: the box; the sessions; the ceilings; the limits; a miss | REQ-002; REQ-023; REQ-024; REQ-032; REQ-036 |
| RH5 section 6 | REQ-035, as a recommendation on a pass; otherwise out of scope (D12) |
| RH5, its closing sentence on its own limits | REQ-001 |
| The repository's workflow and policies | REQ-001, REQ-003, REQ-026, REQ-037, REQ-038, REQ-039 |

- D18: Left to implementation planning, within the requirements: the task's identifier, its branches and its directories; how the body is divided into panels, and which parameters each component exposes; which windows, lamps and panels the exterior has beyond RH5's minimum; how glazing and lamps are constructed with the profile's openings and joints, and whether the glazing transmits light; the materials of the subset; the form of the slot's correction; the form of the comparable preview, of focused inspection and of the replacement operation; whether the interface's identifier changes; the choice between wheelbase and cabin height, the replaced component and its variant, the appearance change, the invalid value, and how the stale revision arises; the object and the requirements of the non-car task, for which RH5 names an instrument enclosure or a cabinet variant as suitable; the content of each session within the split, and the ceilings; every tolerance, threshold and rule that the criteria record declares; the configurations of readiness; whether the model or the starting project places the wheel references; what counts as a working day; who reviews, provided that REQ-034 is met; and whether one plan or several are made from this document. None of these changes what the owner receives or how success is recognized.
- D19: This document is a requirements source, not a second ledger. The task's own `REQUIREMENTS.md`, `PLAN.md`, `task.json` and session checkpoints remain the record of progress (PROTOCOL section 3). They cite this document by its identifier, revision and SHA-256.
- D20: What follows needs its own approval. A pass leads to the owner's selection of the comparison's planning, with its own requirements. A miss leads to the owner's explicit decision among RH5's three choices. A change that makes a requirement here unmeetable as written leads to a revision of this document, which returns it to draft for the owner's review.

## Open questions

None.

## Not yet specified

None.

## Assumptions

- Accepted: In RH5, "the public interface" and "the public tools" are the operations of the concise authoring interface `ontokin.author/0.2`, or its compatible successor, as its MCP adapter lists them. Basis: SP, and the sessions of C281, which used that adapter as their only tool source (MS281).
- Accepted: In RH5, "the selected destinations" are Blender 5.2.5, the repository's offline web viewer and Unreal Engine 5.8.4 through C278's route. Basis: DR's order of the destinations, and the three destinations of C279 to C281 (R281).
- Accepted: In RH5, "the selected artifact checks" are the delivery checks that C281 applied to each accepted revision. Basis: R281, "Delivery and the numerical checks: pass".
- Accepted: In RH5, "the previously exposed configuration" is the 2,600 mm wheelbase at which C281's views show the slot. S281 records it with an overall height of 1,450 mm and a crown clearance of 60 mm. Basis: RH5's own sentence on the slot at 2,600 mm, D281 and S281.
- Accepted: In RH5, "the recent measured sessions" are the eight sessions of C279 to C281. Basis: A281's cumulative ledger, which RH5 cites for the consumed allocation.
- Accepted: In RH5, "direct Blender/Python" is the direct Blender/Python route of C273 to C275. Basis: CUR's boundary texts and R275.
- Accepted: In RH5, "the existing worked examples" are the projects under `examples/authoring/` and the keyed rack family of the earlier comparison. Basis: EX and R275.
- Accepted: In RH5, "A separate reviewer" is an actual separate worker in the sense of ROLE.md, as in C281, where a fresh-context subagent reviewed the candidate in its own worktree. Basis: WF and D281.
- Accepted: In RH5, "The development session" and "The authoring agent" are the scope's local development session. "The evaluated model", "the model" and "the agent" of the exercises are the model in the judged sessions. Basis: R281's table of what the host supplied and what the model constructed.
- Accepted: In RH5, "Stage 3 acceptance" and the passing of "Stage 3" mean the pass of stage 3 of DR. Basis: DR's stages.
