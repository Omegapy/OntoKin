---
schema_version: 2
trd_id: "TRD-20261202-13C76E9A"
title: "Stage 3: first body-shell correction after C279"
slug: "stage-3-first-body-shell-correction-after-c279"
created_at: "2026-12-02T00:32:59-07:00"
updated_at: "2026-12-02T00:38:20-07:00"
status: "trd_done"
revision: 2
last_action_id: "TO-TRD-006"
status_reason: "Owner explicitly approved the presented revision 1 (sha256 7fd12655...9053a) in conversation on 2026-12-02, answering the approval question with the words \"I approve\"."
---

# Task Requirement Document: Stage 3: first body-shell correction after C279

## Destination

The first body shell of stage 3 of the direction of 2026-11-30 is corrected in OntoKin and judged again. C279 ended that checkpoint with a failed gate. A model built and edited the shell through OntoKin's public authoring tools and every numerical check passed, but the views showed level steps at five sections, an undeclared ridge of about 14.5° on the centre line of the nose and the tail, and side proportions that read as a coupé utility. All three came from the shape construction that the host supplied. This scope corrects that construction as a scope of its own, with C279's failed result kept intact. It adds an explicitly named across-section option that lets a sloping outline keep its tangent beside an unrelated level region while adjoining surface patches keep compatible first derivatives. It adds independent checks for the actual defects, declared with their tolerances before the corrected shell is judged. It closes the nose and the tail on the centre plane smoothly, and it lengthens the cabin without pushing the rear joint into the wheel arch. The host proves the replacement on small geometry and then on the whole shell, without a model. A model then constructs and edits the corrected shell in fresh sessions, under the authorized configuration and within what is left of the ceiling of eight sessions. The fresh delivery is inspected in Blender, in the web viewer and by one Unreal import, an independent reviewer inspects the exact candidate, and the scope ends with a new first-shell decision under the same six-part rubric. The scope is boxed at two working days as its target and three as its hard cap. It ends with exactly one outcome: the first-shell gate passes, it fails with the failed kind and the remaining defect named, or the time or session box is exhausted. A pass completes the first-shell checkpoint; it is not the pass of stage 3.

This document states what must be true and how that is recognized. It is a requirements baseline, not a plan. It selects no scope and starts no implementation, installation, test execution, model session, payment, Git activity, publication or merge. What it settles about model sessions is the configuration and the cumulative ceiling under which this scope may run them (REQ-023, D05); it starts none.

## Captured user intent

U01 — On 2026-12-02 at 07:02Z (00:02 America/Denver) the project owner invoked the to-trd skill with one document as its only argument and no further instruction. The document is titled "OntoKin: C279 shell correction and resolved development decisions". It gives its date as December 1, 2026 (America/Denver), its audience as "The local OntoKin development agent", the revision it reviewed as `423be7ac514e93895dd998da3a613ba107432b7e`, and its purpose in these words: "Decide the four development questions and provide a bounded, source-backed recommendation for the work after C279."

This document calls that handoff RH4. Three handoffs of the same kind came before it. RH is "OntoKin next development recommendations", which the requirements document of C276 (TRD-20261130-430113A4) reproduces. RH2 is "OntoKin: Unreal approval and the next development scope", which the documents of stage 2 (TRD-20261130-6B197D3A) and of stage 1U (TRD-20261130-E9091DAD) reproduce. RH3 is "OntoKin: Stage 3 recommendations and resolved decisions", which the document of the first body-shell checkpoint (TRD-20261201-B433CF40) reproduces. RH4 is not a file of the repository; it reached this document as the text of the invocation. Its parts that carry requirements are therefore reproduced below, or quoted in the requirements, in RH4's words. RH4's reference markers, such as "[S2]", and its closing list of sources are left out of the quotations; every repository link of that list points to the reviewed revision.

### What preceded RH4

C279 carried out the first body-shell checkpoint under TRD-20261201-B433CF40 and closed on 2026-12-01 (America/Denver). Its decision record (FSD) says: "**The shell gate fails. The failed kind is shape control.**" It lists three things in the views that no source declares:

- "level steps across five sections of the nose, the windshield and the tail;"
- "a ridge of about 14.5° on the centre line of the nose and the tail;"
- "side proportions that read as a coupé utility rather than a compact passenger car."

The record says of them: "All three come from the shape construction that the host supplied:" It names the across-section rule of the bounded joint, the closing ends of the components and the cabin's proportions, and it adds: "None comes from the model's construction, preservation, performance or delivery." It then recommends a bounded correction, which it says "is captured as a recommendation, because the next scope is the owner's choice". The three parts of that recommendation, in the record's words:

- "**The across-section rule.** The rule of section 4.6 should give level tangents only where the section's own top line is at an extreme. For example, the vertical factor could be computed per iso-curve group, or from the knots that define the outline, while C1 continuity along the iso-curves is kept."
- "**The closing ends.** Close the nose and the tail square to the centre plane, for example with a section close to the end whose half-profile leaves the plane at right angles. A normal-continuity check across the centre plane would make the ridge visible as a check."
- "**The proportions.** Lengthen the cabin and shorten the deck in the prepared components: the rear joint about 300 to 400 mm further back, and a longer level roof. The model's sessions are then run again within the owner's ceiling of eight (three used)."

LR3 — At 06:36Z on 2026-12-02 the owner asked a local session which task the project should tackle next, and the session answered with a recommendation. This document calls it LR3; LR and LR2 are the earlier local recommendations that the documents of stage 2 and of the first body-shell checkpoint reproduce. RH4 calls LR3 "the local recommendation", says that it "selects the right problem", and amends it in four places. The sentences of LR3 that RH4 keeps or amends are these:

- "I recommend the correction that C279's own decision suggests: fix the body shell's shape, then run the model's sessions again."
- "**The fault is in OntoKin's tooling, not in the model.** Model control, preservation, delivery and the three destinations all passed. All three shape faults came from the shape construction OntoKin supplied:"
- "**Add the missing checks first.** Write an evenness measure for the outline or highlight lines that fails on C279's current shell at the five sections. Add a normal-continuity check across the centre plane that catches the ridge."
- "**Change the across-section rule, specification first.** Tangents should be level only where the section's own top line is at a high or low point. Under REQ-012's compatibility rule, I'd add this as a new option value rather than change `bounded` itself. That way C279's sources and evidence still reproduce byte for byte."
- "**Close the nose and tail square to the centre plane**, and lengthen the cabin in the prepared components: the rear joint about 300–400 mm further back, with a longer level roof."
- "**Check the fix on C279's accepted source without the model first.** Then run fresh model sessions within the eight-session limit, judge the views again, and have the work independently reviewed."
- "The box should be two to three working days, like C279's, and it should end in a pass, a named failure or an exhausted box."

LR3 ended with a question to the owner: "**Do you want to select the shell correction as the next scope, or hold off for now?**" The owner's next instruction, at 06:39Z, was "git add commit and push". It put the records that were still uncommitted on main as `423be7ac`, which is the revision that RH4 reviewed. U01 followed at 07:02Z.

### RH4's recommended next step

RH4 opens its section 1, "Recommended next step":

> Proceed with a **bounded correction of the first body shell**, then repeat the model's construction and editing sessions on the corrected prepared project. End with a new first-shell decision under the same six-part rubric.

RH4 continues: "The local recommendation selects the right problem. C279 demonstrated public-tool construction, preservation and delivery, but its shape gate failed. Its recorded defects are unwanted flattening at five sections, an approximately 14.5-degree ridge at the nose and tail centre lines, and proportions that resemble a coupé utility rather than the intended compact passenger car. The correction belongs before exterior detailing."

Four changes to the proposed approach matter:

1. Replace the whole-section interpolation restriction without repeating C279's earlier failure from limiting each control point independently.
2. Add independent checks for the actual defects. The current visual-measurement script is diagnostic and does not provide a sufficient acceptance gate.
3. Correct the cabin proportions without blindly moving the rear component joint 300–400 mm into the existing wheel-arch span.
4. Reuse the infrastructure, but produce fresh evidence for the corrected geometry and preserve the original failed result.

And: "C279 is complete as an integrated development scope with a failed shell gate. Keep that result intact. The correction should receive its own scope and evidence. Passing it would complete the **first-shell checkpoint**, not all of stage 3. Full stage 3 still requires the static exterior and its editing evidence before comparison readiness is reassessed."

### RH4's decisions on the four questions

RH4, section 2, "The four questions are resolved": "Alex accepts Unreal Engine 5.8.x and delegates questions 2–4. Use the following answers. They agree with the adopted direction and the decisions already carried into C279; none needs to be returned as an unanswered permission question."

| Question | Decision | Implementation boundary |
| --- | --- | --- |
| **1. Accept Unreal 5.8.x, ordinary rigid bodies and constraints first, with an early go/no-go trial?** | **Yes. Retain the installed and tested Unreal Engine 5.8.4 build.** | The early trial is complete. Use its import route for the corrected shell. No reinstallation, patch upgrade or repeat of the full physics trial is needed for this correction. |
| **2. Build an original car to class dimensions?** | **Yes: an original compact passenger car, exterior only.** | Correct the shell with the existing dimensioned wheel references. Panels, glazing, lamps and wheel detail follow a successful shell gate. Interior, engine bay, opening panels and a complete vehicle simulator remain deferred. |
| **3. Use one evolving authoring profile, versioned per stage?** | **Use one coherent authoring experience, with contract versions determined by compatibility.** | Stages organize delivery. Preserve existing meanings and defaults. Change only the identifiers whose consumers need a new contract; do not create a complete language, Agent, store and export family for every feature. |
| **4. Native curves, Manifold when needed, no OpenCASCADE?** | **Continue restricted native curves and surfaces. Keep Manifold optional for a demonstrated closed-solid Boolean need. Defer OpenCASCADE for this milestone.** | The present failure identifies interpolation and component-construction problems. It does not demonstrate a need for a Boolean package or general CAD kernel. If the bounded correction cannot satisfy the shape, report the exact missing capability before expanding the geometry implementation. |

Under the heading "Keep the design targets and their dependencies", RH4 says: "These are targets for an original design, not measurements of a production vehicle."

| Parameter | Starting target |
| --- | ---: |
| Overall length | 4,300 mm |
| Body width, excluding mirrors | 1,800 mm |
| Overall height | 1,450 mm |
| Wheelbase | 2,600 mm |
| Front and rear track, wheel centre to wheel centre | 1,550 mm |
| Front and rear overhang | 850 mm each |
| Nominal ground clearance | 140 mm |
| Tire | 205/55 R16 |
| Calculated nominal tire diameter | 631.9 mm |

"Keep `overall_length = wheelbase + front_overhang + rear_overhang`. Keep the nominal tire diameter derived from `16 × 25.4 + 2 × 205 × 0.55`. This diameter is not a measured loaded rolling diameter."

"Retain the declared edits: wheelbase **2,600 → 2,700 mm**, which makes overall length **4,400 mm** with the overhangs fixed, and overall height **1,450 → 1,500 mm**. The cabin correction must preserve the source relationships that move the relevant body regions, wheels and arches while leaving unrelated properties unchanged."

Under the heading "Carry the Unreal result accurately", RH4 says: "C278 established a usable import route for the static exterior. Its physics result remains a no-go at the declared 1/60-second step without substeps. Eight substeps passed one diagnostic run, but that setting was not adopted as a qualified result. Keep engine physics outside this shell correction. The corrected shell needs a fresh import through the existing route; the earlier import does not validate new artifact bytes."

### RH4 on what the current evidence establishes

RH4, section 3: "The final C279 decision separates six checks. Independent review accepted the accuracy of the failed checkpoint and its integration; it did not convert the shell into a passing result."

| Check | C279 result | Consequence for the correction |
| --- | --- | --- |
| Proportions and recognition | Fail | Lengthen the apparent cabin/roof and resolve the utility-like proportions. Overall dimensions alone are insufficient. |
| Surface quality | Fail | Remove unintended flattening and uneven highlight flow without reintroducing overshoot or internal discontinuities. |
| Boundaries and openings | Fail | Correct the nose/tail centre closure and verify it explicitly. Preserve the functioning wheel arches and shared component boundaries. |
| Model control | Pass | Reuse the public-tool workflow, then demonstrate it again on the corrected prepared project. |
| Geometry and delivery | Pass | Preserve the checks and rerun them on the new source and outputs. |
| Destination evidence | Pass within the recorded trial | Reuse the route and pins; inspect the new artifact in the three destinations. |

"The local agent's statement that the defects come from the tooling is supported **within this supplied-component exercise**. The host supplied the profiles, stations, closing ends, cabin proportions and wheel references. The model instantiated the three body components, increased arch crown clearance from 45 to 60 mm, performed the wheelbase and height edits, and handled the refusals. This does not establish that the model independently designed the surface construction or could repair its missing abstraction."

"The essential separation is between **shape intent** and **mesh approximation**. A mesh can approximate the specified surface within 1 mm while faithfully reproducing a poorly shaped surface. Likewise, continuous first derivatives do not guarantee visually even reflections."

### RH4's four amendments of the local recommendation

RH4's section 4 is headed "Amend the local recommendation in these places". It has four parts. Their sentences are quoted in the requirements that carry them; their headings, lists and formulas are reproduced here.

- A, "Specify a coupled surface rule, not independent point limiting" (REQ-007). It says: "The new option must solve both problems together:"

  - Allow a sloping outline to retain its appropriate tangent when an unrelated lower region becomes level.
  - Preserve compatible first derivatives where adjoining surface patches meet.
  - Keep the declared envelope, level runs, symmetry, station order and nondegenerate geometry.

- B, "Build a new acceptance check rather than relabel the current diagnostic" (REQ-009).
- C, "Do not implement the 300–400 mm rear-joint move as a direct offset" (REQ-017). It gives the last section of the rear arch as "`rear_axle_station + arch_radius × sin(72°)`" and the rear component joint as "`rear_axle_station + arch_radius + 120 mm`".
- D, "Define the actual nose/tail closure" (REQ-010, REQ-011).

### RH4's execution sequence

RH4's section 5, "Recommended execution sequence", has six steps. Their sentences are quoted in the requirements that carry them; their lists and tables are reproduced here.

Step 1, "Reconcile the starting point and freeze the failure controls": "Retain a reproducible baseline for:"

- The accepted C279 shell and its judged revision.
- The five flattening defects and nose/tail closure.
- The earlier overshoot case.
- The six older parametric specimens and 103-part assembly.
- C279 sources that actually select `bounded`.

Step 2, "Declare the new checks and compatibility decision": "Before committing the implementation they judge, record:"

1. The new section option's meaning and supported limits.
2. Its treatment of section spacing, extrema, level runs, profile-patch joins, end sections and degeneracy.
3. The outline/evenness and centre-closure checks, their controls and numerical tolerances.
4. Which public identifiers change and which remain.
5. How an independent evaluator reconstructs the new surface and bounds mesh error.

Step 3, "Prove the replacement on small geometry": "Before attempting the whole shell, establish the coupled continuity and bounding behavior on a few focused cases:"

- A sloping upper outline beside a lower flat-run transition.
- A genuine top-outline extremum and a deliberately level roof.
- Adjoining profile patches whose common knot derivatives must agree.
- Unequal section spacing and an endpoint case representative of the shell.
- A simple non-car loft using the new option.

Step 4, "Correct the complete shell without a model": "Use the four wheelbase/height combinations, in millimetres:"

| Wheelbase | Height |
| ---: | ---: |
| 2,600 | 1,450 |
| 2,700 | 1,450 |
| 2,600 | 1,500 |
| 2,700 | 1,500 |

Step 5, "Run fresh model sessions through the existing public tools": "The sessions must show:"

- Discovery and inspection of the prepared components.
- Construction of the shell through public `instantiate` calls.
- An image delivered to the model, followed by a supported correction justified by what it sees.
- The declared wheelbase and height edits, with fresh previews and preservation evidence.
- An invalid edit and a stale-revision refusal, preserving the accepted design and followed by the appropriate recovery.

Step 6, "Regenerate, inspect, review and close": "Inspect in the established order:"

1. Blender, with fixed views and the actual highlight-line diagnostic.
2. The running web glTF viewer, including load behavior and visible geometry.
3. One corrected-shell import through C278's Unreal 5.8.4 route, checking dimensions, orientation, identities and supported material factors.

### RH4's acceptance conditions

RH4, section 6, "Acceptance conditions to carry into the correction": "These conditions supplement the existing rubric. They do not replace its visual judgments or relax the current tolerances."

| Subject | Required evidence |
| --- | --- |
| Historical compatibility | Unchanged older sources and original C279 `bounded` sources reproduce their GLB/sidecar bytes; the new option affects only sources that select it. |
| Known flattening defects | The new independent check rejects all five affected C279 sections. Corrected geometry passes the prospectively declared outline/evenness criterion. |
| Legitimate shape features | Clean controls accept deliberate plateaus, real extrema and declared creases. No blanket “every tangent must be nonzero” rule. |
| Internal surface continuity | Compatible derivatives and normals across adjoining profile and section patches; the earlier independent-limiter discontinuity cannot return. |
| Nose/tail closure | Complete source-named closure coverage; position/gap and geometric normal behavior checked separately; no hidden skip where a derivative is undefined. |
| Envelope | Existing E1/E2 targets remain at 0.5 mm. Shape intent is checked independently of tessellation. |
| Shared boundaries and symmetry | Existing 0.01 mm target retained; shared samples remain identical where the representation shares them. |
| Smooth transitions | Existing 0.01-degree criterion for intended smooth regions/joins retained. Declared sharp features remain explicit. |
| Mesh approximation | Independent bound at or below 1.0 mm; valid structure, winding and normals. |
| Wheels and openings | Real arch openings follow their axle/tire dependencies; clearance and wheel-placement criteria pass at all declared edited cases. |
| Public model control | Fresh construction, preview correction, two preserving edits and both refusal/recovery cases on the corrected project. |
| Non-car behavior | Older non-car behavior remains; a small non-car example actually exercises the new option. |
| Delivery and destinations | Fresh revision-bound artifacts and current observations in Blender, web and the pinned Unreal route. |
| Final acceptance | All six rubric checks pass and independent review accepts the exact candidate. |

"Choose any new evenness threshold before the corrected candidate is judged, document its physical meaning and test it against good and bad controls. Do not choose it merely to sit between the old and new measured values."

"The visual review must inspect the whole object. Removing the three named problems does not excuse a new defect elsewhere or an unexplained highlight discontinuity at the hood/cowl."

### RH4 on sessions, limits and the time box

RH4, section 7, under the heading "Preserve the cumulative model allowance": "The recorded authorization is `claude-opus-5-5` at effort `medium` through headless Claude Code `2.1.332` on the owner's subscription, with the MCP adapter as the only tool source. Retain that authorized setup and verify the actual local executable and configuration before launching. This review does not start a session or enlarge an allowance."

| Item | Limit |
| --- | ---: |
| Total first-shell allowance | 8 model sessions |
| Already used by C279 | 3 |
| Maximum additional sessions under that ceiling | 5 |
| Construction session | 1,800 seconds; 80 tool calls |
| Other sessions | 900 seconds; 40 tool calls |

"Recommend three fresh sessions following the established construction/edit/refusal roles, leaving at most two sessions for contingency. Count failed, repeated and interrupted sessions in the cumulative record. Do not reset the ledger to eight because a new scope was created."

Under the heading "Preserve the execution budgets": "Keep the ordinary ceilings at **100,000 operations and 30,000 ms**, together with the existing tessellation, memory and response limits. The 103-part identity-comparison repair should receive focused regression coverage; it does not need to be rebuilt as a new feature."

Under the heading "Use a new, explicit correction box": "Recommend **two working days as the target and three as the hard cap for this follow-up scope**. This is a scope limit, not a measured duration forecast."

### RH4's deliverables

RH4, section 8, "Deliverables expected from the local implementation": "Keep the records compact and specific. Reuse the existing reporting structure."

- A dated correction/compatibility decision, with the new rule's specification and identifier dispositions.
- The implementation and independent readers/checkers, with focused controls for both previously observed interpolation failures.
- A separate corrected prepared project and deterministic whole-shell readiness evidence.
- Before/after source, artifact, fixed-view and highlight-view identities.
- A cumulative session ledger, session records and a clear account of host preparation versus model actions.
- Fresh delivery and destination observations for the model-accepted revisions.
- An independent review and a new six-check shell decision.
- Accurate current status, requirement coverage, integration evidence and the exact next unmet gate.

### RH4's stop conditions

RH4, section 9, "Stop conditions and what follows": "Finish with exactly one of these outcomes:"

| Outcome | Required disposition |
| --- | --- |
| **First-shell gate passes** | Preserve the complete corrected evidence and identify the next bounded static-exterior increment. Do not mark all of stage 3 complete. |
| **First-shell gate fails** | Name the failed kind and the remaining observable defect. Choose a specific bounded correction or a smaller demonstration before detailing. |
| **Time/session box is exhausted** | Keep the inspectable artifact and exact remaining gate. Stop further sessions or implementation under that exhausted allowance. |

### RH4's governance and review limits

RH4, section 10: "This document is a recommendations handoff. It does not run the correction, change the repository, amend a managed requirements document or retire a managed implementation plan."

"Use ordinary scope records when the work is selected. The owner's named `to-trd` and `to-implementation-plan` skills remain explicit-invocation workflows. C279's plan-tracker retirement is separate bookkeeping; it is not a prerequisite for this review or a reason to ask the four settled questions again."

"This review inspected the pinned repository, selected implementation code, contracts, committed evidence, published visual assessments and three independent review contributions. Small read-only calculations verified the rear-joint/arch conflict and interpolation coupling. No model sessions, product regression suite, renders or native destination imports were rerun. C279's GLBs, images and raw session records are recorded as external outputs, so their visual results here remain attributed to the published assessments rather than a fresh viewing."

"The recommended correction is therefore concrete enough to implement and test, but it is not evidence that the replacement interpolation or revised cabin already passes."

## Context and sources

### Source labels

Repository files were read in the owner's clone at main `423be7ac514e93895dd998da3a613ba107432b7e`. That revision equals the remote main at capture, and it is the revision that RH4 reviewed. The records of C279 lie under `docs/engineering/stage3-first-shell-c279/`; the table gives their paths from there.

| Label | Source | What it supports |
| --- | --- | --- |
| U01 | The owner's to-trd invocation of 2026-12-02 | That RH4 is the subject of this document |
| RH4 | The handoff, cited by its sections 1 to 10, the parts A to D of section 4 and the steps 1 to 6 of section 5 | The scope, the four decisions with their boundaries, the design targets, the four amendments, the ordered work, the acceptance conditions, the session and time limits, the deliverables and the stop conditions |
| LR3 | The recommendation that a local session gave the owner at 06:36Z on 2026-12-02, read at capture from the record of that session on the owner's Mac. It is not a repository file | What RH4 means by "the local recommendation". No requirement rests on LR3 alone |
| G | Live observation at capture, from 07:02Z to 07:32Z on 2026-12-02 (00:02 to 00:32 America/Denver): `git status`, `git rev-parse`, `git worktree list`, `git stash list`, `git branch -vv`, `git ls-remote --heads origin`, `gh pr list`, `gh issue list`, `gh issue view 305`, `claude --version`, a reading of the files that RH4 cites, text searches, arithmetic on the source's expressions, one read-only call of two functions of `ontokin/parametric/curves.py`, `sw_vers` and the interpreter version | The heads, the clone's state, the open pull requests and issues, and the facts that RH4 states about the code and the records |
| FSD | `FIRST-SHELL-DECISION.md` | C279's result, its six verdicts, the recommended correction and the box |
| R279 | `REPORT.md` | C279's report: what the host supplied and what the model constructed, the four steps, the measures, the public identifiers, the pins, the failures and the limits |
| RUB | `RUBRIC.md` | The six checks, their passing evidence and the criteria for reading the views |
| VA | `evidence/VISUAL-ASSESSMENT.md` | What the judged views show and the verdicts by criterion |
| VM | `checks/view_measures.py` and `evidence/VIEW-MEASURES.json` | The diagnostic measures of the judged views and what the script says of itself |
| BI | `evidence/BYTE-IDENTITY.json` | The six existing parametric examples whose bytes C279 compared |
| BS | `BODY-SECTION.md` | The body section, the bounded joint's evaluation with its failed forms, the wheel arch and the shared boundaries |
| BSRC | `checks/body_source.py` | The generator of C279's components: knots, stations, closing ends, arch angles and the cabin's sections |
| ED | `EDITS.md` | The two declared edits and the dependencies of the car's dimensions |
| PP | `PREPARED-PROJECT.md` | C279's starting project, the host's supply, the readiness check and the setup effort |
| COMP | `COMPATIBILITY.md` | The compatibility decision for the `bounded` joint and sidecar 0.3 |
| OD279 | `OWNER-DECISIONS.md` | The owner's authorization of the model sessions and the place of the second copy |
| MS | `MODEL-SESSIONS.md` | How a session starts, what it can see, and the three planned sessions |
| ACC | `ACCOUNT.md` | The account of C279's three sessions |
| AUD | `REQUIREMENTS-AUDIT.md` | C279's audit of its requirements, among them the one not met in substance |
| TOL | `docs/workflow/tasks/C279/REQUIREMENTS.md`, sections "The four decisions (REQ-002)" and "Tolerances (REQ-010, DEC-008)"; `docs/workflow/tasks/C277/REQUIREMENTS.md`, section "Tolerances" | The rows E1, E2, B1, B2 and S1 of C279 and the rows T1 to T10 of C277 |
| T279 | `TRDs/trd_stage-3-first-body-shell-checkpoint_2026-12-01.md`, TRD-20261201-B433CF40, revision 2 | The requirements under which C279 ran, and RH3 as reproduced there |
| PG | `docs/engineering/parametric-geometry/SPECIFICATION.md` | The profile `parametric-0.1`: lofts, mirror, the bounded joint (section 4.6), tessellation and its budget, validity, identity, the sidecar and the known failures |
| DB | `docs/engineering/parametric-geometry/DEVIATION-BOUND.md` | The method of the independent mesh bound and what it assumes |
| CRV | `ontokin/parametric/curves.py` | The product's implementation of the knot and section rules |
| SP | `docs/engineering/authoring-interface/SPECIFICATION.md` | The interface `ontokin.author/0.2`, its result bound, its preview and the highlight-line host command |
| DR | `docs/engineering/direction-20261130/DECISION.md` | The adopted direction: the four decisions, the stages, the reassessments, the time boxes and the resume condition |
| UA | `docs/engineering/direction-20261130/UNREAL-APPROVAL-AND-ANSWERS.md` | The repository's dated record of the four answers and of the design targets |
| GL | `GOAL.md` | The current priority, the invariants and the ordinary ceilings |
| ST | `STATUS.md` | C279's and C278's recorded results, the stale sentence and the lease |
| CUR | `docs/workflow/CURRENT.json` | No active task; the next action awaits the owner; the boundary texts |
| AG | `AGENTS.md` | The check table, the rule on main's known failures, the preservation rules and the rule on dependencies |
| WF | `LOCAL-START-HERE.md`, `docs/workflow/PROTOCOL.md` and `ROLE.md` | Startup, task records, verification, independent review, integration, the lease and recovery |

No external source was consulted at capture: RH4 cites files of the repository only.

### Terms

- Stage: one of the seven stages 0, 1, 1U, 2, 3, 4 and 5 of DR. This document covers the correction of the first part of stage 3.
- Shell, or first body shell: the outer body surface of the car with its wheel arches, without detailed panels, glazing, lamps or wheel detail. First-shell gate, or first-shell decision: the recorded judgment of the shell under the six-part rubric.
- C279's shell: the shell that the model built in C279. Its judged revision is `sha256:c48a2aaa138a2dff326b578b6c5ba80191f39181493f8b12c3ea144e2f173934`, with a wheelbase of 2,700 mm, an overall height of 1,500 mm and an arch crown clearance of 60 mm.
- The correction, or this scope: the bounded work that this document describes. The corrected shell is the shell that results from it.
- Profile, knot, section, station, loft: a loft interpolates half cross-sections (profiles) that stand at stations along the car. Each profile has the same named knots. The curve along the car through one knot of every section is that knot's iso-curve, which RH4 calls a profile-knot curve.
- Across-section rule: the rule that gives the surface's tangent along the car at each section. A section's joint names the rule: `smooth` (PG section 4.3) or `bounded` (PG section 4.6). The new option is the further joint value that this scope adds; its name is left to planning.
- Factor: under `bounded`, the number between 0 and 1 by which a section's across-section tangents are multiplied in one coordinate. It is common to all control points of the section.
- Flattening, level step or terrace: a place where the surface is forced level along the car although the outline slopes through it. The five affected sections of C279's shell are `windshield-low`, `bumper`, `nose`, `tail` and `rear-bumper`.
- Patch: one bicubic piece of a loft's surface, between two neighbouring sections and two neighbouring knots. A patch join is a curve where two patches meet.
- C1 continuity: continuity of the first derivatives. It says nothing about curvature.
- Outline: the car's silhouette in the side view, in particular the top centre line. Evenness measure: the measure that this scope defines to judge whether an outline or a region changes evenly where the source declares no feature.
- Closing end: the last section of the front body at the nose and the first section of the rear body at the tail, a thin profile close to the centre plane. Closure: the meeting of the two mirrored halves there. Slot: a gap of less than a millimetre that is left open between the halves. Ridge: an edge along the centre line where the halves meet at an angle.
- Cowl and rear joint: the two sections where the cabin meets the front body and the rear body. Both are boundaries between components.
- Arch crown clearance: the distance between the tire's nominal radius and the wheel arch at its highest point. The prepared project of C279 gave 45 mm, and the model changed it to 60 mm.
- Shape intent: the curve or surface that the source denotes. Mesh approximation: how closely the delivered triangles follow it.
- Rows E1, E2, B1, B2 and S1: the envelope, boundary and symmetry tolerances that C279 declared (TOL). Rows T1 to T10: the tolerances of C277, among them T2 (the mesh bound of 1.0 mm), T3 (delivered positions) and T8 and T9 (normals).
- Sidecar: the JSON document that is delivered with a GLB and records each geometry's evaluated recipe. Its contract identifier is `ontokin.semantic-export/0.2`, or `ontokin.semantic-export/0.3` for a recipe that names `bounded`. Recipe: the evaluated definition of one parametric geometry.
- Readers and independent checkers: the programs that read a sidecar and compute the surface with their own code: `tools/parametric_deviation_bound.py`, `tools/verify_parametric_glb.py` and `tools/parametric_shape_check.py`.
- Engineering copy: the changed copy of C279's shell that the host makes and checks before any model session. Prepared project: the starting project with its component definitions that the host supplies to the sessions. Readiness gate: the host's check of the whole corrected shell that must pass before a session starts.
- Concise interface: `ontokin.author/0.2`. Production adapter: its MCP adapter. MCP is the Model Context Protocol, by which a model's client lists and calls tools. Public tools: the operations of the concise interface as the adapter lists them.
- Model session: one conversation of an AI model whose client is connected to the adapter. Ledger: the cumulative list of the model sessions of C279 and of this scope. Intervention: anything that a person or another agent adds to a session after its instructions.
- Fixed views: the front, side, rear and three-quarter views of the preview. Highlight-line view: a diagnostic view in which a regular pattern of lines is reflected by the surface, so that waves and kinks show as disturbed lines. It is a command of the host; a model does not receive it.
- Rubric: the six checks of RUB with their passing evidence and their criteria for reading the views.
- C278's route: the import of a GLB into the Unreal Engine 5.8.4 editor through Interchange, with the declared conversion and the identity lookup.
- Ordinary ceilings: 100,000 operations and 30,000 ms for a request's source evaluation. Tessellation budget: the separate limits of PG section 5. Result bound: 16,384 bytes for the text of one tool result (SP).
- Director, reviewer and integrator: the roles of ROLE.md.
- The owner's Mac: the macOS 26.6.2 arm64 machine on which C272 to C279 ran and on which this capture made the observations G.

### State observed at capture

- The clone's main, its remote-tracking ref and the remote main read with `git ls-remote` all stand at `423be7ac514e93895dd998da3a613ba107432b7e`. The tree is clean, there is no stash, and the remote has one branch, main.
- Beside the clone, two worktrees of C279 remain: `c279-integrate`, detached at `ed91e028`, and `c279-review` on the local branch `work/c279-review-repair` at `74e28c0a`. C279's integration record says that the first serves the lease commits and that the second keeps the reviewer's local branch, whose record is copied unchanged into main. No other work branch exists.
- CUR names C279 as the latest task, no active task and no execution mode, and its next action has the status `awaiting_user_direction`. Its `observed_main` is `a9dc6da4`; main has since received two commits that hold records only. ST's lease is released, and its line ends: "No write is unknown."
- GitHub shows no open pull request and no open issue. C279's scope issue #305 was closed at 02:20Z on 2026-12-02, and its checkpoint, pull request #308, was merged at `a9dc6da4`.
- The latest task directory is `docs/workflow/tasks/C279`. No text with the label C280 exists in STATUS, README, CURRENT or the registry, and no branch carries it.
- C279's plan tracker PLAN-20261201-C5F03166 is committed in `423be7ac` and is `ready` at revision 3. It has not been retired.
- The product's rules are in CRV: `limited` (line 27) is the bounded rule for a knot, `across` (line 103) the across-section rule, and `section_factors` (line 121) computes one factor for each coordinate of each interior bounded section.
- BSRC writes the closing ends with offsets of 0.2, 0.25, 0.3, 0.4 and 0.5 mm from the centre plane, the arch sections at −72°, −45°, 0°, 45° and 72°, and the cabin's inner sections at the fractions 0.10, 0.25, 0.40, 0.62, 0.78 and 0.90 of the cabin's length, with the level roof between 0.40 and 0.62. Each component is mirrored with the boundary `top-centre` and the join `smooth`.
- Two example sources name `bounded`: `examples/authoring/body-section/main.ok` and `examples/authoring/compact-car-shell/main.ok`. The instrument housing's source does not.
- `claude --version` on the owner's Mac reports 2.1.332, the version that OD279 records.
- The host is macOS 26.6.2, build 25G83, on arm64, and `.venv/bin/python` reports Python 3.12.13.
- Not run at capture: the test suite, the routine driver, the environment doctor, any Agent request, any export, any Blender or Unreal process and any model call. No file of the repository was changed before this document was saved.

### RH4's statements checked at capture

| RH4's statement | Checked against | Result |
| --- | --- | --- |
| RH4 reviewed main `423be7ac` | G: the clone's main, its remote-tracking ref and the remote main | All equal that revision; nothing later exists |
| The four answers agree with the adopted direction and with the decisions carried into C279 | DR, "The four decisions"; UA; TOL, "The four decisions (REQ-002)" | Agrees. UA: "None of the four is an open question." |
| The design targets; the nominal tire diameter of 631.9 mm; the overall length as the wheelbase plus both overhangs; the two declared edits | UA; ED | Agrees. 16 × 25.4 + 2 × 205 × 0.55 = 406.4 + 225.5 = 631.9, and 2,600 + 850 + 850 = 4,300. With a wheelbase of 2,700 the sum is 4,400. ED declares both edits |
| C279 is complete as integrated development with a failed shell gate; its defects are flattening at five sections, a ridge of about 14.5 degrees at the nose and the tail, and coupé-utility proportions | FSD; R279; ST | Agrees |
| One working day of C279's box was used; three of eight sessions were used; the editing session used all 40 calls; the limits are 1,800 seconds and 80 calls for construction and 900 seconds and 40 calls otherwise | FSD, "The box"; ACC; OD279 | Agrees. ACC: "Session 2 used exactly its ceiling of 40 tool calls; the launcher would have stopped it at the 41st." |
| The recorded authorization is `claude-opus-5-5` at effort `medium` through headless Claude Code 2.1.332 on the owner's subscription, with the MCP adapter as the only tool source | OD279; MS | Agrees. At capture the client on the owner's Mac reports the same version (G) |
| The host supplied the profiles, stations, closing ends, cabin proportions and wheel references; the model instantiated three components, raised the crown clearance from 45 to 60 mm, made both edits and met the refusals | R279, "What the host supplied and what the model constructed"; PP; ACC | Agrees |
| The `bounded` section rule uses one factor for each coordinate, common to all control points of a section; a control point at an extremum or at a transition into a flat run can force it to zero; a coordinate that is constant at all three sections does not | PG section 4.6; CRV, `section_factors` | Agrees. PG: "`f[c] = 0` when the coordinate of any control point is at a local extreme there, that is, when `d0[c] · d1[c] ≤ 0` while `T[c] ≠ 0`." |
| The numerical example: an upper outline with heights [0, 1, 2] loses its vertical tangent because another feature has heights [0, 0, 0.1] | G: `section_factors` and `across` of CRV, called read-only on two control-point columns with these heights | Agrees. The middle section's factors are (1, 0, 1), and the upper outline's vertical tangent there is 0. With the lower feature constant at 0, the factors are (1, 1, 1) and the tangent is 1 |
| C279 tried to limit the control points separately; a normal discontinuity of 4.3 degrees along internal profile-knot curves resulted, and validity refused it | BS, "The second form: the bounded joint" | Agrees. BS: "Validity refused that form: corner normals were 4.3° apart inside a smooth region." |
| `checks/view_measures.py` says that its diagnostics pass or fail nothing; its terrace heuristic finds one terrace; the section-factor diagnosis names five sections; it imports the production interpolation function | VM | Agrees. The record lists one terrace, at 2.877 m on the cabin, and the five sections `windshield-low`, `bumper`, `nose`, `tail` and `rear-bumper`. The script imports `section_factors` and `segments` from `ontokin.parametric.curves` |
| The rear arch belongs to `RearBody`; at a crown clearance of 60 mm its last section stands at about 1,207.55 mm and the rear joint at about 1,345.95 mm, 138.40 mm apart; a move of 300 to 400 mm puts the joint at 1,045.95 to 945.95 mm, inside the arch span | BSRC, `rear_stations` and `ARCH_ANGLES`; ED; G: arithmetic | Agrees. The arch radius is 315.95 + 60 = 375.95 mm; 850 + 375.95 × sin 72° = 1,207.55; 850 + 375.95 + 120 = 1,345.95. The arch's sections span 492.45 to 1,207.55 mm |
| The level roof occupies 22% of the cabin span: about 360 mm at the initial dimensions and 376 mm in the judged shell | BSRC, `CABIN`; ED; G: arithmetic | Agrees. The roof runs from 0.40 to 0.62 of the cabin's length; 0.22 × 1,638.1 = 360.4 mm, and 0.22 × 1,708.1 = 375.8 mm |
| The closing profiles stand 0.2 to 0.5 mm from the centre plane and are no welded seam; the explicitly smooth mirror boundary is the top-centre curve | BSRC, `end` and `component`; BS | Agrees |
| The ridge diagnostic samples points 20 to 100 mm from the centre plane in a limited height band | VM, `ridge` | Agrees: it takes vertices with x from 0.02 to 0.10 m and y from 0.35 to 0.65 m, within 0.06 m of the end |
| C279 kept `parametric-0.1` and `ontokin.author/0.2` and introduced sidecar 0.3 for `bounded`, because a 0.2 reader could otherwise reconstruct the wrong surface | COMP; PG sections 4.6, 9 and 10 | Agrees |
| C279's small section passed its checks while the complete shell exposed the defect | R279, "What step 2 did not show" | Agrees. R279: "The body section's checks and highlight record did not reveal the effect on sloping surfaces. The whole shell shows it (below)." |
| C279's instrument housing did not use `bounded` | R279, "The non-car check"; G: a text search of its source | Agrees. R279: "The bounded joint does not apply, since the housing does not name it." |
| A baseline of the six older parametric specimens and the 103-part assembly | BI; BS | Agrees in substance. The record counts six examples with the 103-part assembly among them: `curved-panel`, `design-targets`, `instrument-housing`, `material-set`, `static-assembly` and `wheel-tire` |
| The existing targets are 0.5 mm for E1 and E2, 0.01 mm for shared boundaries and symmetry, 0.01 degrees for smooth regions and joins, and 1.0 mm for the mesh bound | TOL | Agrees |
| The judged shell had about 610,660 triangles and a GLB of 15.4 MB; its mesh bound was as high as 0.963 mm | R279, "Measures" and "The delivery and the numerical checks" | Agrees: 610,660 triangles, 15,400,040 bytes, and at most 0.963 mm, on the front body |
| The ordinary ceilings are 100,000 operations and 30,000 ms, beside tessellation, memory and response limits | GL; PG section 5; SP | Agrees. PG gives 4,000,000 units of work, 2,000,000 triangles and 256 MiB; SP gives 16,384 bytes for the text of one tool result |
| C278 established a usable import route; its physics result is a no-go at a 1/60-second step without substeps; eight substeps passed one diagnostic run and were not adopted | ST, the entry for C278; CUR, the boundary for C278 | Agrees |
| STATUS still says that C279's step 2 is unintegrated and that the first shell is not reached | ST, "Current workflow and next action" | Agrees. The line reads: "**Next:** step 2 (shape control, the wheel arch and shared boundaries on a body section) is evaluated on the branch and is not yet integrated. Then come the prepared project, the model's sessions and the judgment. The first body shell is not reached." |
| The decision separates six checks; the independent review accepted the failed checkpoint and did not change its result | FSD, "The six checks" and "The independent review"; RUB | Agrees. Three review records exist: `REVIEW.md`, `REVIEW-2.md` and `REVIEW-3.md` under `evidence/review-checkpoint/` |
| The existing deviation bound holds for a piecewise bicubic Bézier surface whose control net the checker reconstructs | DB section 3; PG section 4.6 | Agrees. PG: "The bound of DEVIATION-BOUND.md is computed from the control net whatever the tangents, so it applies unchanged." |
| Full stage 3 needs the static exterior and its editing evidence; comparison planning waits for the full condition of stage 3 | DR, "Stages" and "Resume condition"; GL | Agrees |
| The named skills need explicit invocation; C279's plan tracker awaits its retirement | WF, PROTOCOL section 3; CUR; G | Agrees. The tracker is `ready` at revision 3 |

None of RH4's statements was contradicted. Fourteen facts that RH4 does not mention were added:

- OD279 words what the owner's authorization permits as "The model sessions of PHASE-008, within the ceiling of eight". PHASE-008 is a phase of C279's plan. RH4 reads the eight as the allowance of the first shell and carries what is left of it into this scope (REQ-023, D05).
- The place of the second copy of the raw session records was the owner's answer for C279: "A new directory of its own on the Mac's internal disk, apart from C275 to C278's copies; label 'Mac internal disk'." RH4 calls it "the authorized second copy" (REQ-038, D06).
- The three independent checkers already read two sidecar contracts. COMP: "Each accepts both sidecar contracts and computes the limited tangents with its own code." They are the readers that a new contract identifier reaches (REQ-008).
- The closing ends are constrained by the validity check. PG section 4.6: "A bounded knot that is at an extreme in both coordinates at once has a zero tangent, which makes the surface degenerate there; the validity check refuses such a surface" BSRC gives the end's knots different offsets for that reason. BS records that a floor edge on the centre plane was welded into an undeclared seam and refused. A mirror names one shared boundary, and PG section 4.4 requires that its "every control point lies in the plane" (REQ-010, REQ-011).
- C279's own audit names the gap that RH4's part D addresses. AUD, on its requirement for smooth transitions: "No check of the scope covers that place: the two halves do not share samples there, and the mirror boundary declared smooth lies elsewhere" (REQ-011).
- The image that a model receives is the preview's sheet of four fixed views. MS: "The highlight-line view is a host diagnostic: the model does not receive it." (REQ-024, REQ-032).
- In C279 the judged shell was the revision at which session 2 ended. Session 3 worked on a copy of that store, in which a scripted second client first made one accepted edit so that the given revision was replaced (MS). RH4 asks for the same separation in general terms (REQ-025).
- ED's expected values assumed a crown clearance of 45 mm. The model's correction made it 60 mm, so the arch stations, the cowl and the rear joint stood 15 mm from those tables, and the checks computed the expected values from the judged revision's own expressions (ACC). RH4's step 4 asks for both clearances for this reason (REQ-020).
- The cowl and the rear joint are declared panel joints with a crease. BS: "Each loft ends there with its own one-sided across tangent, so the two components meet with a crease across the top (about 29°, the windshield's base meeting the hood)." A change of the cabin's sections changes what meets at these joints (REQ-014, REQ-017).
- VA records one further feature whose cause is not established: a thin curved line that crosses the hood near the cowl in both three-quarter highlight views. RH4's section 6 names "an unexplained highlight discontinuity at the hood/cowl" (REQ-032).
- C279 added no operation to the public interface, and its help texts stay within 1,024 bytes (PP). Four `inspect` requests were refused in its sessions because their results would have passed the result bound (R279) (REQ-026).
- C279's second readiness run took 1,487 seconds, most of it the independent checkers judging three revisions of about 610,000 triangles (PP). Each further configuration of the whole shell costs time of that order (REQ-020, D12).
- Two worktrees and one local branch of C279 remain beside the clone, and CUR's observed main is two records-only commits behind main (REQ-001).
- The label C280 is unused at capture (REQ-001).

## In scope

- The frame of the work: the owner's selection, a scope and a task record of its own in local mode, the reconciliation with the reviewed revision, the four decisions used as resolved, the six ordered steps and the box of two working days with a hard cap of three.
- Step 1: C279's records, sources and failed evidence kept unchanged, and a reproducible baseline with recorded hashes.
- Step 2: the declaration, before the implementation that it judges, of the new section option, of the outline, evenness and closure checks with their tolerances, of the identifier dispositions and of the independent evaluation.
- The option itself and its compatibility: a coupled across-section rule; an additive option that leaves `smooth`, `bounded` and every default as they are; a new sidecar contract identifier; the producer, the readers, the independent checkers, the diagnostics, the help and the examples updated together.
- Step 3: the proof of the replacement on focused small cases, the argument for the mesh bound, and a small non-car example that uses the option.
- Step 4: the host's engineering copy of the whole shell; the closing ends; the cabin's proportions; the retained design targets, relationships and declared edits; the wheel arches; the checks at four dimension sets and two crown clearances; the views; the readiness gate; and a new minimal starting project.
- Step 5: fresh model sessions under the authorized configuration and within the cumulative ceiling, with what they must show and how their source changes are bounded.
- Step 6: the fresh delivery, the three destinations, the views, the rubric, the independent review and the new first-shell decision.
- Throughout and at closing: the execution budgets, the engineering measures, native geometry, results described within their limits, durable outputs, the required checks, the integration, the deliverables, the corrected sentence of STATUS and the list of what is not started.

Affected at capture, by name: `ontokin/parametric/` for the rule, the recipe, the delivery and the sidecar; `tools/parametric_shape_check.py`, `tools/parametric_deviation_bound.py` and `tools/verify_parametric_glb.py` for the independent readers; `docs/engineering/parametric-geometry/` for the specification and the method of the bound; `ontokin/authoring/` and `docs/engineering/authoring-interface/` only where a help text names the option; `examples/authoring/` for the corrected prepared project and the small non-car example, in directories of their own; new tests, checks, records and manifests at places that the plan chooses; a new directory under `docs/engineering/` for the scope's records; `STATUS.md` and `docs/workflow/CURRENT.json`; a new task directory under `docs/workflow/tasks/`; the plan tracker under `Implementation_Plans/` if the plan skill is invoked; a directory beside the clone for generated outputs and the second copy on the Mac's internal disk; and the owner's Mac, for the pinned Blender 5.2.5, the installed Unreal Engine 5.8.4 editor and the model's client.

## Out of scope

- Selecting this scope, and every other decision that belongs to the owner. This document records no selection.
- A plan for this work and its execution. Each needs its own instruction from the owner.
- The rest of stage 3: detailed panels, glazing, lamps and wheel detail, the complete static exterior, the reassessment after it, and stage 3's pass.
- The car's interior, its engine bay, opening panels and a complete vehicle simulator, which DR and RH4 defer.
- Stage 4 and stage 5: texture and normal-map detail, authored motion, engine simulation of the wheel and of the car.
- The isolated wheel-and-axle qualification and every other physics work; the adoption of a physics step or of substeps; physical values in OntoKin's source or delivery contract.
- A change of the Unreal Engine pin, a repeated installation, a repetition of C278's trial, and any claim of Unreal support.
- Any change of C279's records, evidence, sources, generator or examples, and any rewriting of its assessments.
- A change of what `smooth` or `bounded` denotes or of any default; free tangent vectors, a general spline kernel, a general Boolean or trimming kernel, OpenCASCADE, and Manifold without a demonstrated closed-solid Boolean need.
- A redesign of the public interface, a larger session ceiling, larger limits for one session, and a raised ordinary ceiling or budget limit.
- A formal comparative trial, its planning, a remeasurement of C275 and any change of the historical trial inputs and results.
- General test cleanup, the repair of main's known baseline failures and the repair of the animated `rack-100` export.
- The retirement of C279's plan tracker, which waits for the owner's own invocation.
- Hosted CI, and any paid execution that the owner has not authorized.
- Claims of an advantage over another workflow, of destination support, of a release, of product acceptance, of curvature continuity or of automotive Class-A quality.
- Committing or publishing this document.

## Task requirements

### REQ-001 — Work starts in local mode, after the owner has selected the scope, under scope records of its own
- Requirement: Work on the correction starts only after the owner has selected it, from `LOCAL-START-HERE.md` in the owner's persistent clone, as a scope of its own with its own task record, directory and evidence, and with live main reconciled with the revision that RH4 reviewed before a task identifier is assigned.
- Source: RH4 section 1 — "C279 is complete as an integrated development scope with a failed shell gate. Keep that result intact. The correction should receive its own scope and evidence."
- Source: RH4 section 5, step 1 — "Begin from the current local workflow and inspect live main. If it has advanced from this review's SHA, identify changes affecting geometry, readers, prepared components or session limits before applying these recommendations."
- Source: RH4 section 10 — "Use ordinary scope records when the work is selected."
- Source: ST — "is the owner's selection, with its own requirements"; CUR — `active_task` and `execution_mode` are null and the next action is `awaiting_user_direction`; WF, LOCAL-START-HERE — "With no selected scope, report the state and ask."
- Acceptance: No task record, branch or worktree for this scope exists before the owner's explicit selection, and the approval of this document is not that selection.
- Acceptance: The session's startup report, given to the owner before the first change, names the branch, the local head, the remote head read with `git ls-remote --heads origin`, the tracked changes, the untracked work, the worktrees and work branches (among them those that remain from C279), and the state of the lease.
- Acceptance: The task identifier is chosen after that reconciliation and is unused at that time in `docs/workflow/tasks/`, in the registry, among the branches and on the remote.
- Acceptance: The task record names the execution mode `local`, names `423be7ac514e93895dd998da3a613ba107432b7e` as the revision that RH4 reviewed, and lists every later change of main that affects the geometry, the readers and checkers, the prepared components or the session limits, with the result of the reconciliation.
- Acceptance: The scope's records, evidence and prepared example lie in directories of their own, apart from `docs/engineering/stage3-first-shell-c279/` and from C279's examples.
- Depends on: None.

### REQ-002 — The four decisions are used as resolved, and none returns as a question
- Requirement: The scope uses RH4's decisions on the four questions with their implementation boundaries as resolved, and no record or message of the scope returns one of them to the owner as an unanswered permission question.
- Source: RH4 section 2 — "Alex accepts Unreal Engine 5.8.x and delegates questions 2–4. Use the following answers. They agree with the adopted direction and the decisions already carried into C279; none needs to be returned as an unanswered permission question."
- Source: RH4 section 2 — its table of the four questions, their decisions and their implementation boundaries, reproduced under "Captured user intent".
- Source: RH4 section 10 — "C279's plan-tracker retirement is separate bookkeeping; it is not a prerequisite for this review or a reason to ask the four settled questions again."
- Source: UA — "None of the four is an open question."; DR, "The four decisions".
- Acceptance: The task's requirements record carries the four decisions with the decision and the implementation boundary of RH4's table, cites this document for them, and says who decided what: the owner on question 1, the reviewer on questions 2 to 4 at the owner's delegation, as RH4 reports.
- Acceptance: No sentence of the scope's records, of STATUS or of CURRENT presents one of the four decisions as awaiting the owner, and the owner is asked for none of them again.
- Acceptance: The direction record and the approval record keep their text; an added link to this scope's records is the only change permitted in them.
- Acceptance: A finding of the scope that speaks against one of the four decisions, such as a missing capability under decision 4, is recorded with its evidence and handled under REQ-036; it neither reopens nor overrides the decision silently.
- Depends on: REQ-001

### REQ-003 — One bounded scope in six ordered steps, boxed at two working days with a hard cap of three
- Requirement: The work is one bounded scope whose steps keep RH4's order: reconcile and freeze the failure controls; declare the checks and the compatibility decision; prove the replacement on small geometry; correct the whole shell without a model; run fresh model sessions; regenerate, inspect, review and close. It is planned against a box of two working days as the target and three as the hard cap, and the box is not extended automatically.
- Source: RH4 section 1 — "Proceed with a **bounded correction of the first body shell**, then repeat the model's construction and editing sessions on the corrected prepared project. End with a new first-shell decision under the same six-part rubric."
- Source: RH4 section 5 — the six steps of "Recommended execution sequence", whose headings are reproduced under "Captured user intent".
- Source: RH4 section 7 — "Recommend **two working days as the target and three as the hard cap for this follow-up scope**. This is a scope limit, not a measured duration forecast."
- Source: RH4 section 7 — "Keep C279's one working day in the cumulative effort record. With this recommendation, the first attempt plus correction could use up to four working days in total; do not describe the new box as if the earlier day never happened. The model-session ceiling remains cumulative despite the separate time box."
- Source: RH4 section 7 — "Do not extend the box automatically. If the coupled interpolation or component-layout correction cannot meet the gate, preserve the inspectable result and state the exact unresolved constraint."
- Source: DR, "Time boxes" — "A missed time box should produce a smaller result or an explicit revised technical decision, not an automatic extension of the same infrastructure task."; FSD — "One working day of three was used (2026-12-01). The box is not exhausted."
- Acceptance: The plan states the six steps in this order with the inspectable result of each, and states the box in working days, two as the target and three as the hard cap, as a scope limit and not as a forecast or a promise.
- Acceptance: Four precedences hold whatever else the plan arranges: the declaration is committed before the implementation that it judges (REQ-006); the small cases are settled before the corrected whole shell is built (REQ-012); the readiness gate passes before any model session (REQ-021); and the shell is judged before any detail is added (REQ-035, REQ-042).
- Acceptance: The task record notes the working days that this scope used and, beside them, the cumulative figure that includes C279's one working day. No record describes the new box as if that day had not been used.
- Acceptance: When the hard cap is reached, REQ-035 applies. The box is extended only by the owner's recorded decision.
- Depends on: REQ-001

### REQ-004 — C279's records and failed evidence stay unchanged, and the old shell stays reproducible as the old shell
- Requirement: C279's decision, source witnesses, accepted revisions and failed evidence stay unchanged, its historical generator is not rewritten, and a baseline with recorded hashes keeps the old shell reproducible as the old shell, including its failure.
- Source: RH4 section 5, step 1 — "Keep C279's decision, source witnesses, accepted revisions and failed evidence unchanged. Use a separate directory for the correction's evidence and prepared example. Do not rewrite the historical generator under `stage3-first-shell-c279` to make its old result look corrected."
- Source: RH4 section 5, step 1 — "Retain a reproducible baseline for:" and its list of five items, reproduced under "Captured user intent".
- Source: RH4 section 5, step 1 — "Record hashes for the sources and relevant outputs. The old shell must remain reproducible as the old shell, including its failure."
- Source: RH4 section 8 — "Do not rewrite C279's historical assessments or reuse their passing values as the corrected result. Tooling, protocols and formats can be reused; artifact-dependent evidence must be regenerated."
- Source: AG — "Preserve product/semantic/foundation/diagram/maintenance history, archive hashes and failed evidence; record new decisions/results separately."
- Acceptance: A comparison with the base revision shows C279's decision, its report, its assessments, its evidence files and its check scripts under `docs/engineering/stage3-first-shell-c279/` with unchanged bytes, the generator `checks/body_source.py` among them, and the sources `examples/authoring/body-section` and `examples/authoring/compact-car-shell` with unchanged bytes. An added link or note that points to this scope's records is the only change permitted in C279's records.
- Acceptance: A baseline record, committed before the first change of geometry code, lists with their SHA-256: the source and the judged revision of C279's shell with its GLB and sidecar; the five flattening defects and the nose and tail closure as they are measured on it; the earlier overshoot case; the six existing parametric examples, the 103-part assembly among them; and the C279 sources that name `bounded`.
- Acceptance: At the scope's candidate, C279's judged shell is delivered again from its accepted source with the bytes that C279 recorded, and the new checks of REQ-009 and REQ-011, applied to it, report its failures.
- Acceptance: No record of this scope presents a value that C279 measured on its artifacts as a result of the corrected shell; every piece of evidence that depends on an artifact is produced again for the new artifact.
- Depends on: REQ-001

### REQ-005 — Existing sources keep their meaning and their bytes, and the new option is additive and takes effect only where a source names it
- Requirement: The new option is the smallest additive one that meets the shell's need: `smooth`, `bounded` and every default keep their meaning, every unchanged source delivers the GLB and sidecar bytes that it delivers today, and the option affects only a source that selects it.
- Source: RH4 section 6 — "Unchanged older sources and original C279 `bounded` sources reproduce their GLB/sidecar bytes; the new option affects only sources that select it."
- Source: RH4 section 5, step 2 — "Use the smallest additive option that meets the shell's need. Preserve the meanings of `smooth` and `bounded` and all existing defaults."
- Source: RH4 section 5, step 2 — "Keep old `0.2` and `0.3` outputs byte-identical for unchanged sources. Do not assume that adding an option value alone establishes consumer compatibility."
- Source: AG — "Semantic changes: explicit versioned decision, synchronized grammar/examples/diagnostics, conformance evidence. Never change expectations to pass tests."; PG section 4.6 — "A source that does not name it denotes exactly the curve and surface of sections 4.1 and 4.3."
- Acceptance: The six existing parametric examples (`curved-panel`, `design-targets`, `instrument-housing`, `material-set`, `static-assembly` and `wheel-tire`), with their sources unchanged, deliver byte-identical GLB and sidecar files at the candidate and at the base revision, under `ontokin.semantic-export/0.2`.
- Acceptance: C279's sources that name `bounded`, that is its body section and its shell with the judged revision among them, deliver byte-identical GLB and sidecar files at the candidate and at the base revision, under `ontokin.semantic-export/0.3`.
- Acceptance: A difference in any of these bytes is listed with its cause and is a failure of this requirement; no expectation file is changed to pass.
- Acceptance: The specification states that a source which does not name the new option denotes exactly the surface of its sections 4.1, 4.3 and 4.6 as they stand, and the default joint of a section stays `smooth`.
- Acceptance: The option adds one named choice for a section's joint and no more than the shell's correction needs; what it adds beyond that is listed with its reason in the record of REQ-006.
- Depends on: REQ-007

### REQ-006 — The option's meaning, the new checks and the compatibility decision are recorded before the implementation that they judge
- Requirement: Before the implementation that they judge is committed, a dated record states the new section option's meaning and limits, the outline, evenness and closure checks with their controls and tolerances, the disposition of every public identifier, and how an independent evaluator reconstructs the surface and bounds the mesh error.
- Source: RH4 section 5, step 2 — "Before committing the implementation they judge, record:" and its five items, reproduced under "Captured user intent".
- Source: RH4 section 6 — "Choose any new evenness threshold before the corrected candidate is judged, document its physical meaning and test it against good and bad controls. Do not choose it merely to sit between the old and new measured values."
- Source: TOL — "A later change of a value is a dated entry below the table with its reason, made before the implementation that it judges is committed. No value is loosened after a failure in order to pass."
- Source: PG section 4.6, on how the bounded joint was added — "Added on 2026-12-01 (America/Denver) by C279, before its implementation"
- Acceptance: A dated record, committed before the first commit of product code for the option, states the five items of RH4's list: the option's meaning and supported limits; its treatment of section spacing, extrema, level runs, profile-patch joins, end sections and degeneracy; the outline, evenness and centre-closure checks with their controls and numerical tolerances; which public identifiers change and which remain; and how an independent evaluator reconstructs the new surface and bounds the mesh error.
- Acceptance: The specification's text of the option, with its diagnostics and its effect on the deviation bound, is committed before the implementation that it describes.
- Acceptance: The tolerance rows of the new checks are committed in the task's requirements before the first commit of the corrected whole-shell geometry that they judge, and the Git history shows that order.
- Acceptance: A later change of a declared value is a dated entry with its reason, made before the result that it judges; no value is loosened after a failure in order to pass.
- Depends on: REQ-001

### REQ-007 — A coupled across-section rule keeps a sloping outline's tangent beside an unrelated level region, with compatible first derivatives where patches meet
- Requirement: The new section option constructs the across-section derivatives so that a sloping outline keeps its appropriate tangent when an unrelated lower region becomes level, adjoining surface patches keep compatible first derivatives where they meet, and the declared envelope, level runs, symmetry, station order and nondegenerate geometry are kept. It does not limit each control point on its own.
- Source: RH4 section 4, A — "The existing `bounded` section rule uses one factor per coordinate for all control points in a section. A control point at an extremum or a transition into a flat run can force that factor to zero, flattening an unrelated sloping outline."
- Source: RH4 section 4, A — "A small numerical check of the current rule confirms the coupling: an upper outline with heights `[0, 1, 2]` can have its vertical tangent reduced to zero because another profile feature has heights `[0, 0, 0.1]`."
- Source: RH4 section 4, A — "However, C279 already tried limiting the control points separately. It produced a **4.3-degree normal discontinuity** along internal profile-knot curves, and validity rejected it. The whole-section factor was introduced to preserve that continuity. Replacing it with independent point limiting would repeat a known failure."
- Source: RH4 section 4, A — "The new option must solve both problems together:" and its three items, reproduced under "Captured user intent".
- Source: RH4 section 3 — "Remove unintended flattening and uneven highlight flow without reintroducing overshoot or internal discontinuities."
- Source: RH4 section 4, A — "A constrained local construction of the across-section derivative field, with shared values and derivatives at adjoining profile knots, is a reasonable direction. Local groups may be useful, but their continuity and bounds must be demonstrated. This review does not establish that a particular grouping or formula already solves the problem."
- Source: BS — "**Limiting each section's control points on its own** broke the continuity of the first derivative along the knots' iso-curves."; PG section 4.6 — "The factor is common so that the section's profile keeps its shape between sections: limiting each control point on its own would break the continuity of the first derivative along the knots' iso-curves."
- Acceptance: An evaluation that does not use the product's interpolation code shows, on the focused cases of REQ-012 and on the corrected shell, that the across-section tangent of a sloping top outline is not reduced to zero by a level transition of another feature of the profile. RH4's example is a control: with heights [0, 1, 2] beside [0, 0, 0.1], `bounded` gives the upper outline a vertical tangent of zero at the middle section, and the new option does not.
- Acceptance: Across every interior section and along every internal profile-knot curve of a surface that uses the option, corner normals at one position inside a smooth region agree within 0.01° (row T8), on the focused cases and on the whole shell at every configuration of REQ-020. A form that limits each control point on its own is kept as a control and fails this line.
- Acceptance: Rows E1 and E2 hold for a surface that uses the option, so that the overshoot of the smooth rule does not return: a run that the source declares level stays level, no point leaves the declared envelope by more than 0.5 mm, the stations stay in increasing order, the mirrored halves stay reflections of each other (row S1), and the validity check finds no degenerate triangle.
- Acceptance: The record of REQ-006 names the construction that was chosen and demonstrates its continuity and its bounds, by an argument and by executed cases. Where a guarantee that section 4.6 of the specification gives for `bounded` does not hold for the new option, the specification says so.
- Depends on: REQ-006

### REQ-008 — The new recipe meaning travels under a new sidecar contract identifier that older readers refuse, and other identifiers change only by compatibility
- Requirement: A recipe that names the new option is delivered under a new sidecar contract identifier, which a reader of the existing contracts refuses instead of misreading. The Agent envelope, the store and the authoring interface keep their identifiers where their own meanings are unchanged, and the producer, the recipe readers, the independent shape and deviation checks, the diagnostics, the help and the examples are updated together.
- Source: RH4 section 5, step 2 — "C279 retained `parametric-0.1` and `ontokin.author/0.2`, but introduced semantic sidecar `0.3` for `bounded` because a `0.2` reader could otherwise reconstruct the wrong surface. Apply that same reasoning here: **give the new recipe meaning a new sidecar contract identifier that old readers reject safely**."
- Source: RH4 section 5, step 2 — "Keep the Agent envelope, store and authoring-interface identifiers if their own meanings remain unchanged. Update producer, recipe readers, independent shape/deviation checks, diagnostics, help and examples together."
- Source: RH4 section 2, decision 3 — "**Use one coherent authoring experience, with contract versions determined by compatibility.**" and "Stages organize delivery. Preserve existing meanings and defaults. Change only the identifiers whose consumers need a new contract; do not create a complete language, Agent, store and export family for every feature."
- Source: COMP — "The new value therefore travels only under a new contract identifier, which such a reader refuses." and "Each accepts both sidecar contracts and computes the limited tangents with its own code."
- Acceptance: A dated compatibility decision names each public identifier that is added or changed with its compatibility reason, and each that is deliberately kept: the source profile `parametric-0.1`, the delivery `ontokin.parametric-glb/0.1`, the sidecars `ontokin.semantic-export/0.2` and `ontokin.semantic-export/0.3`, the interface `ontokin.author/0.2`, the Agent envelope `ontokin.agent/0.2`, the store and the diagnostic codes.
- Acceptance: A document whose recipes name the new option carries the new sidecar contract identifier, and a document that does not name it keeps the identifier and the bytes that it has today.
- Acceptance: An executed case shows the readers of the base revision, which know the contracts 0.2 and 0.3, each refusing a document of the new contract; none computes a surface from it.
- Acceptance: The producer, the three independent checkers (`tools/parametric_deviation_bound.py`, `tools/verify_parametric_glb.py` and `tools/parametric_shape_check.py`), the diagnostics, the help texts and the examples that concern the option change in one candidate, and each checker computes the option with its own code.
- Acceptance: No parallel family of source language, Agent protocol, store and export is created for the option.
- Depends on: REQ-006

### REQ-009 — An independent outline and evenness check judges the flattening defect, with its tolerance fixed beforehand
- Requirement: A new acceptance check, separate from C279's diagnostic script, evaluates the declared source geometry without the product's interpolation code. It defines the allowed outline behavior and an evenness measure over named physical regions, with a tolerance fixed before the corrected candidate is judged. It rejects all five affected sections of C279's shell, accepts deliberate roof plateaus, true extrema and declared creases, and the corrected shell passes it.
- Source: RH4 section 4, B — "`checks/view_measures.py` explicitly says its diagnostics pass or fail nothing. Its current terrace heuristic finds **one** terrace in the committed result, while the section-factor diagnosis identifies **five** affected sections: `windshield-low`, `bumper`, `nose`, `tail` and `rear-bumper`. It also imports the production interpolation function to explain the cause."
- Source: RH4 section 4, B — "Keep that script as explanatory evidence if useful. The acceptance check must independently evaluate the declared source geometry and identify all five baseline defects. It must also accept deliberate roof plateaus, true extrema and declared creases."
- Source: RH4 section 4, B — "A nonzero tangent is not sufficient acceptance: a tiny nonzero tangent could retain the visible defect. Define the allowed outline behavior and an evenness measure over named physical regions, then freeze its tolerance before judging the corrected candidate. Use controlled views to judge the remaining visual criterion."
- Source: RH4 section 6 — "The new independent check rejects all five affected C279 sections. Corrected geometry passes the prospectively declared outline/evenness criterion." and "Clean controls accept deliberate plateaus, real extrema and declared creases. No blanket “every tangent must be nonzero” rule."
- Source: RH4 section 5, step 3 — "Use an independent calculation of the defined curve/surface. Do not have the acceptance oracle call the production tangent function."
- Source: VM — "These are diagnostics of the views, not rows of the tolerance table, and they pass or fail nothing."
- Acceptance: The check reads the evaluated recipe of the sidecar and computes the curves and the surface with its own code. It imports no module of `ontokin/`, and a focused test checks its imports.
- Acceptance: Applied to C279's judged shell, the check fails and names each of the five sections `windshield-low`, `bumper`, `nose`, `tail` and `rear-bumper`.
- Acceptance: Clean controls pass: a deliberately level roof, a genuine extremum of the top outline, and a declared crease. A control whose tangent is small but not zero, and which keeps the visible step, fails; the check contains no rule that every tangent must be nonzero.
- Acceptance: The measure, the named physical regions that it covers, its tolerance and the physical meaning of that tolerance are committed before the corrected shell is first judged. The record shows the tolerance tested against good and bad controls and gives the reason for its value, which is not that it lies between the old and the new measured values.
- Acceptance: The corrected shell passes the check at every configuration of REQ-020 and at the revisions that the model accepted.
- Acceptance: C279's `checks/view_measures.py` stays unchanged and stays a diagnostic. Where this scope uses it, the record calls it explanatory, and no record presents it as an acceptance gate. What the measure does not cover is judged in controlled views under the rubric (REQ-033).
- Depends on: REQ-006

### REQ-010 — The nose and the tail meet the centre plane smoothly, by a change of the end construction
- Requirement: The closing ends of the corrected shell meet the intended centre plane smoothly, so that the undeclared ridge of C279's shell is absent from the geometry. The change creates no zero tangent, no degenerate patch and no self-intersection, it does not alter every endpoint tangent indiscriminately, and it does not average shading normals over a geometric ridge.
- Source: RH4 section 4, D — "Make the end construction meet the intended centre plane smoothly without creating zero tangents, degenerate patches or self-intersections. Changing every endpoint tangent indiscriminately is not justified. Averaging shading normals over a geometric ridge is not a correction."
- Source: RH4 section 3 — "Correct the nose/tail centre closure and verify it explicitly. Preserve the functioning wheel arches and shared component boundaries."
- Source: VA — "The closing end section is a thin profile within 0.5 mm of the centre plane. The span from it to the next full section leaves the plane at an angle instead of square to it."
- Source: PG section 4.5 — "Vertex normals are the analytic surface normals `Su × Sv`, normalized, not averages of triangle normals."; PG section 6 — "Every triangle has an area of at least 1e-12 m² (nondegenerate)."
- Acceptance: On the corrected shell the closure check of REQ-011 passes at the nose and at the tail in every configuration of REQ-020. On C279's judged shell the same check reports the ridge of about 14.5°.
- Acceptance: The product's validity check passes for the closing regions: no surface point has a zero tangent that makes its normal undefined, and no triangle is degenerate. A recorded check, whose method is stated before it is run, finds no self-intersection of the closing regions.
- Acceptance: The record lists which end tangents or end sections were changed and why. An end whose construction is not part of the closure, such as a component boundary at the cowl or at the rear joint, keeps its rule unless the record gives the reason for a change.
- Acceptance: The delivered normals remain the analytic normals of the source-defined surface. No smoothing or averaging of normals across the centre line is used, and no record presents a change of shading as the correction.
- Acceptance: The wheel arches and the shared component boundaries still pass their rows (B1 and B2) after the change.
- Depends on: REQ-006

### REQ-011 — The closure regions are named in source and checked completely, for position or gap and for geometric normals
- Requirement: The closure regions of the nose and of the tail are named in the source, and a check covers each of them completely. It measures the agreement of positions where a join is intended, or the declared gap where a slot of less than a millimetre stays open, and it separately compares the corresponding one-sided or limiting geometric normals of the two halves. It skips no place silently, and it does not use the sampling band of C279's diagnostic as its criterion.
- Source: RH4 section 4, D — "The closing profiles use offsets of 0.2–0.5 mm from the centre plane. They are not a welded vertical seam. The explicitly smooth mirror boundary is the top-centre curve, which is why the existing normal checks did not certify the entire nose/tail closure."
- Source: RH4 section 4, D — "The diagnostic ridge measurement samples points 20–100 mm away from the centre plane in a limited height band. That supports the recorded visual diagnosis, but a smooth curved surface can naturally have different normals away from its centre. Do not use that sampling band as the new general continuity contract."
- Source: RH4 section 4, D — "Name the closure regions in source. Measure position agreement where a join is intended, and compare corresponding one-sided or limiting geometric normals at that join. If retaining a submillimetre slot as an open boundary, declare its gap and measure it; do not claim welded or watertight topology."
- Source: RH4 section 6 — "Complete source-named closure coverage; position/gap and geometric normal behavior checked separately; no hidden skip where a derivative is undefined."
- Source: AUD — "No check of the scope covers that place: the two halves do not share samples there, and the mirror boundary declared smooth lies elsewhere"
- Acceptance: Each closure region has a name that comes from the source and appears in the sidecar. The check takes the regions from those names and reports its coverage: every named closure region is checked along its whole extent.
- Acceptance: Position and normals are separate results. Where the source intends a join, the two halves' positions agree within the retained boundary tolerance of 0.01 mm. Where a slot stays open, the source declares it as an open boundary with its gap, the check measures the gap against the declared value, and no record calls the closure welded or watertight.
- Acceptance: The normal comparison uses corresponding one-sided or limiting geometric normals of the two halves at the join, computed from the source-defined surface by the check's own code. Its tolerance is declared under REQ-006; where the two halves meet at shared positions inside a region that the source declares smooth, it is the existing 0.01° of row T8 and not a looser value.
- Acceptance: A place where a derivative is undefined is reported as a failure or as a named exclusion with its reason. The result lists every exclusion, and none is hidden.
- Acceptance: Controls: the check fails at both ends of C279's judged shell, and it passes on a smooth curved control whose normals differ away from its centre. The band of C279's diagnostic, 20 to 100 mm from the centre plane in a limited height band, is not the check's criterion.
- Depends on: REQ-006

### REQ-012 — The replacement is proven on focused small cases before the whole shell
- Requirement: Before the corrected whole shell is attempted, the coupled continuity and the bounding behavior of the new option are established on a few focused cases, each judged by a calculation that is independent of the product's interpolation code.
- Source: RH4 section 5, step 3 — "Before attempting the whole shell, establish the coupled continuity and bounding behavior on a few focused cases:" and its five cases, reproduced under "Captured user intent".
- Source: RH4 section 5, step 3 — "Use an independent calculation of the defined curve/surface. Do not have the acceptance oracle call the production tangent function."
- Source: R279, "What step 2 did not show" — "The across-section rule sets a whole section's vertical tangent to zero when any of its control points is level on one side."
- Acceptance: Committed focused cases cover each of the five: a sloping upper outline beside a lower transition into a flat run; a genuine extremum of the top outline and a deliberately level roof; adjoining profile patches whose derivatives at their common knot must agree; unequal section spacing together with an end case that represents the shell; and a simple non-car loft that uses the new option.
- Acceptance: The expected result of each case is computed by code that imports no module of `ontokin/` and does not call the product's tangent functions.
- Acceptance: The cases are executed and recorded before the first commit of the corrected whole-shell geometry.
- Acceptance: Where a case has a known failing form, that form is kept as a control: `bounded` shows the flattening on the first case, and independent limiting of the control points shows the discontinuity on the third.
- Depends on: REQ-007

### REQ-013 — The independent mesh bound stays at 1.0 mm and is reused only where its assumptions hold
- Requirement: The mesh approximation of every surface that uses the new option is judged by an independent bound of at most 1.0 mm. The existing bound is reused only when its mathematical assumptions hold for the new construction, dense sampling does not replace it, and shape intent stays judged apart from mesh approximation.
- Source: RH4 section 5, step 3 — "The existing deviation bound can be reused only if its mathematical assumptions still hold for the new construction. If it remains a piecewise bicubic Bézier surface, demonstrate that the checker reconstructs the correct control net. If the representation changes, derive the applicable bound; dense sampling alone does not replace the bound required by the existing 1.0 mm target."
- Source: RH4 section 3 — "The essential separation is between **shape intent** and **mesh approximation**. A mesh can approximate the specified surface within 1 mm while faithfully reproducing a poorly shaped surface. Likewise, continuous first derivatives do not guarantee visually even reflections."
- Source: RH4 section 6 — "Existing E1/E2 targets remain at 0.5 mm. Shape intent is checked independently of tessellation." and "Independent bound at or below 1.0 mm; valid structure, winding and normals."
- Source: DB section 3 — "The interpolation across sections is linear in its data and each section point is a fixed Bernstein combination of its control points, so this net reproduces the loft exactly."; DB section 6 — "A sampled maximum is never reported as the bound."
- Acceptance: The record of REQ-006 states whether a surface of the new option remains a piecewise bicubic Bézier surface. When it does, an executed comparison shows that the control net which the independent checker reconstructs is the net that the specification defines for the option. When it does not, the applicable bound is derived in the method document before it is used.
- Acceptance: The independent checker's bound is at most 1.0 mm for every region of the corrected shell, at every configuration of REQ-020 and at the revisions that the model accepted. No sampled maximum is reported as the bound.
- Acceptance: The shape rows are judged on an evaluation of the source-defined surface that uses none of the product's tessellation.
- Acceptance: No record says that a shape is right because its mesh bound holds, or that its reflections are even because its first derivatives are continuous.
- Depends on: REQ-007

### REQ-014 — The existing tolerances and structural checks are retained and pass on the corrected geometry
- Requirement: The existing tolerances stay as they are and the corrected geometry meets them: 0.5 mm for the envelope rows, 0.01 mm for shared boundaries and symmetry, 0.01° for intended smooth regions and joins, with declared sharp features kept explicit and with valid structure, winding and normals. The new conditions are added to them and replace none.
- Source: RH4 section 6 — "These conditions supplement the existing rubric. They do not replace its visual judgments or relax the current tolerances."
- Source: RH4 section 6 — "Compatible derivatives and normals across adjoining profile and section patches; the earlier independent-limiter discontinuity cannot return."
- Source: RH4 section 6 — "Existing 0.01 mm target retained; shared samples remain identical where the representation shares them." and "Existing 0.01-degree criterion for intended smooth regions/joins retained. Declared sharp features remain explicit."
- Source: TOL — the rows E1, E2, B1, B2 and S1 of C279 and the rows T1 to T10 of C277; "No value is loosened after a failure in order to pass."
- Acceptance: The tolerance table of the task's requirements carries the rows E1, E2, B1, B2 and S1 and the rows T1 to T10 with their existing values. The rows of the new checks are added to it, and no existing row is changed, replaced or dropped.
- Acceptance: On the corrected shell, at every configuration of REQ-020 and at the revisions that the model accepted, the rows E1, E2, B1 and S1 pass as C279 judged them, shared samples are identical where the representation shares them, the independent GLB checker passes structure, winding and free edges on declared boundaries and openings only, and the normal rows T8 and T9 pass.
- Acceptance: Each crease that the corrected shell has is declared by its source or named by the record as a component boundary, as the cowl and the rear joint are in C279; none is hidden and none is undeclared.
- Acceptance: Each check keeps a control that fails as it should, such as a boundary displaced by more than its tolerance.
- Depends on: REQ-016

### REQ-015 — Older non-car behavior remains, and a small non-car example exercises the new option
- Requirement: The unchanged instrument housing still works through the shared tools as compatibility coverage, and a small non-car example actually uses the new option, so that the replacement is not validated on the car alone.
- Source: RH4 section 5, step 3 — "Keep the unchanged non-car instrument housing as compatibility coverage, but add the small new-mode example. C279's housing did not use `bounded`, so its success cannot validate the replacement interpolation."
- Source: RH4 section 6 — "Older non-car behavior remains; a small non-car example actually exercises the new option."
- Source: R279, "The non-car check" — "The bounded joint does not apply, since the housing does not name it."
- Source: DR, "Resume condition" — "complete a non-car task through a stable tool interface"
- Acceptance: On `examples/authoring/instrument-housing`, with its source unchanged, the candidate's interface discovers and inspects the housing, accepts an edit of one dimension, delivers a fresh GLB and sidecar that pass the housing's existing checks, and renders its preview. The housing's delivered bytes for its unchanged source equal those of the base revision.
- Acceptance: A small committed non-car loft names the new option on at least one interior section. It is delivered through the public interface and passes the shape, continuity and deviation checks, and its sidecar shows by its contract identifier and its recipe that the option was in effect.
- Acceptance: A search of the product code finds no name of the car's classes, components or parameters in `ontokin/`.
- Acceptance: The record says who drove the check, a model session or a scripted client, and states that it is a regression and generalization check and not the non-car task of the direction's resume condition.
- Depends on: REQ-007

### REQ-016 — The whole shell is first corrected by the host in an explicitly changed engineering copy
- Requirement: The host corrects the shell in an explicitly changed engineering copy of C279's accepted shell: it opts the copy into the new rule and corrects the closing ends and the cabin's construction there. The whole shell is checked, not a representative section alone, and this work is recorded as host preparation and not as evidence of a model.
- Source: RH4 section 5, step 4 — "Create an explicitly changed engineering copy of the accepted shell and opt it into the new rule. Correct the closing ends and cabin construction there. This is host preparation, not evidence of a model performing those changes."
- Source: RH4 section 5, step 4 — "Check the **whole shell**, not just the representative body section. C279's small section passed its checks while the complete shell exposed the defect."
- Source: RH4 section 3 — "The host supplied the profiles, stations, closing ends, cabin proportions and wheel references. The model instantiated the three body components, increased arch crown clearance from 45 to 60 mm, performed the wheelbase and height edits, and handled the refusals. This does not establish that the model independently designed the surface construction or could repair its missing abstraction."
- Acceptance: The engineering copy is new source in a directory of this scope, derived from C279's accepted shell. A record lists every change against that shell: the section option, the closing ends, the cabin's sections and anything else.
- Acceptance: Its checks cover the whole shell, that is the three body components with the four wheel and tire references, and not a body section alone.
- Acceptance: The records label the copy, its changes and its checks as host preparation. No record presents them as a model's work or as evidence of a session.
- Acceptance: C279's sources are not edited to make the copy (REQ-004).
- Depends on: REQ-004, REQ-012

### REQ-017 — The cabin is lengthened without a direct offset of the rear joint into the wheel arch
- Requirement: The cabin's proportions are corrected first by redistributing the roof and rear-window sections within the present component boundaries. If that does not give the compact car's proportions, the ownership of the components and the affected arch and shared boundary are revised together. In neither case is the rear joint simply moved 300 to 400 mm into the arch span, the arch truncated or the opening's contract relaxed.
- Source: RH4 section 4, C — "At the judged shell's 60 mm crown clearance, these are approximately **1,207.55 mm** and **1,345.95 mm** from the rear end. There is only **138.40 mm** between them. Moving that joint rearward by 300–400 mm puts it at **1,045.95–945.95 mm**, inside the existing arch span. A direct change would violate station order or the current opening/component arrangement."
- Source: RH4 section 4, C — "Start by redistributing the roof and rear-window sections within the present component boundaries. The current level roof occupies only 22% of the cabin span: approximately **360 mm at the initial dimensions and 376 mm in the judged shell**. There is room to lengthen it without immediately moving the structural joint."
- Source: RH4 section 4, C — "That is a first design attempt, not a promise that it will satisfy the short-deck criterion. If it does not, revise component ownership and the affected arch/shared boundary together. Preserve a real opening, increasing station order and coherent source dependencies. Do not truncate the arch or relax the opening contract to accommodate the styling change."
- Source: RH4 section 3 — "Lengthen the apparent cabin/roof and resolve the utility-like proportions. Overall dimensions alone are insufficient."
- Source: RUB — "The side view shows a low hood, a raised cabin and a short deck in the compact car's proportions."; PG section 4.3 — "The sections are given in strictly increasing station order."
- Acceptance: The record of the cabin's correction states the first attempt, a redistribution of the roof and rear-window sections within the present component boundaries, with the length of its level roof and its preliminary result against the rubric's proportion criterion, before any component boundary is moved.
- Acceptance: In no form of the corrected source does the rear joint stand between the stations of the rear arch's opening. At every configuration of REQ-020 the stations of each loft increase strictly, and each arch stays a loft opening that touches no outer boundary.
- Acceptance: When the redistribution does not meet the proportion criterion, the ownership of the components and the affected arch and shared boundary are revised together in one recorded design step. Their positions stay expressions of the named dimensions, and rows B1 and B2 pass afterwards.
- Acceptance: The arch is not truncated, and no part of the opening's contract is changed or dropped: its centre at the axle, its crown clearance and its minimum clearance (row B2).
- Acceptance: The cabin's correction leaves the overall dimensions as they are (row E1): the length, the width, the height and the lowest point.
- Acceptance: Whether the proportions now read as a compact passenger car is judged in the views under check 1 of the rubric, not by a number.
- Depends on: REQ-016

### REQ-018 — The design targets, their relationships and the two declared edits are retained
- Requirement: The corrected shell keeps the design targets of the original compact passenger car as named source parameters with their relationships, and it keeps the two declared edits: the wheelbase from 2,600 mm to 2,700 mm with the overhangs fixed, and the overall height from 1,450 mm to 1,500 mm. The cabin's correction preserves the source relationships that move the body regions, the wheels and the arches, and it leaves unrelated properties unchanged.
- Source: RH4 section 2 — "These are targets for an original design, not measurements of a production vehicle." and its table of parameters, reproduced under "Captured user intent".
- Source: RH4 section 2 — "Keep `overall_length = wheelbase + front_overhang + rear_overhang`. Keep the nominal tire diameter derived from `16 × 25.4 + 2 × 205 × 0.55`. This diameter is not a measured loaded rolling diameter."
- Source: RH4 section 2 — "Retain the declared edits: wheelbase **2,600 → 2,700 mm**, which makes overall length **4,400 mm** with the overhangs fixed, and overall height **1,450 → 1,500 mm**. The cabin correction must preserve the source relationships that move the relevant body regions, wheels and arches while leaving unrelated properties unchanged."
- Source: RH4 section 2, decision 2 — "**Yes: an original compact passenger car, exterior only.**" and "Correct the shell with the existing dimensioned wheel references."
- Source: ED — "It is committed before the first session. The expected values come from the source's expressions"
- Acceptance: The corrected project uses the design targets as named parameters with units at RH4's starting values: body width 1,800 mm excluding mirrors, overall height 1,450 mm, wheelbase 2,600 mm, front and rear track 1,550 mm, front and rear overhang 850 mm each, ground clearance 140 mm and the tire 205/55 R16, with the overall length of 4,300 mm and the nominal tire diameter of 631.9 mm as derived values.
- Acceptance: Inspection through the public interface shows the overall length and the nominal tire diameter as derived values, and no dimension of the shell that has a counterpart among the targets is authored as an unrelated number.
- Acceptance: A record of the two edits for the corrected project, committed before the first session of this scope, lists for each edit every value and region that is expected to change and every property that must stay, computed from the corrected source's expressions. For the wheelbase edit it expects an overall length of 4,400 mm.
- Acceptance: After each edit a comparison that reads the stored source and artifacts directly shows each expected change at its expected value and each listed property unchanged. A difference in either direction is reported as a finding and is not corrected by hand.
- Acceptance: No record compares the design with a production vehicle, and the nominal tire diameter is nowhere described as a measured or loaded rolling diameter.
- Depends on: REQ-016

### REQ-019 — Real wheel arches follow the axle and the tire at every declared case
- Requirement: The wheel arches of the corrected shell stay real openings whose place and size follow the axle position and the tire's nominal diameter, and the clearance and wheel-placement criteria pass at all declared edited cases.
- Source: RH4 section 6 — "Real arch openings follow their axle/tire dependencies; clearance and wheel-placement criteria pass at all declared edited cases."
- Source: RH4 section 3 — "Preserve the functioning wheel arches and shared component boundaries."
- Source: BS — "The arch's place and size are expressions of the axle station, the hub height and the tire's nominal radius, so the wheelbase edit moves it with the axle."
- Source: TOL, row B2 — "The arch's centre lies at the axle position in the side plane; the radial clearance between the arch boundary and the tire's nominal radius is nowhere below its declared minimum, and equals its declared value at the arch's crown"
- Acceptance: Row B2 passes for the front and the rear arch at every configuration of REQ-020 and at the revisions that the model accepted: the centre at the axle within 0.5 mm, the crown clearance within 0.5 mm of its declared value, and the clearance nowhere below its declared minimum.
- Acceptance: In the delivered mesh no triangle lies inside an arch's boundary, and the boundary's edges are free edges on named curves of the source.
- Acceptance: The four wheel and tire references use the existing `Wheel` and `Tire` unchanged, with no wheel detail added, and their delivered positions agree with the values of the source within row T3.
- Acceptance: A control with the axle declared away from its place fails row B2.
- Depends on: REQ-016

### REQ-020 — The whole shell is checked at the four dimension sets and at both crown clearances
- Requirement: The whole corrected shell is checked at the four combinations of wheelbase and height, and the focused geometry checks cover a crown clearance of 45 mm and of 60 mm. At these configurations the existing checks are retained, the new outline behavior and the closing seams are checked, and fixed views and highlight-line views of the whole shell are produced with a common framing for each comparison.
- Source: RH4 section 5, step 4 — "Use the four wheelbase/height combinations, in millimetres:" and its table, reproduced under "Captured user intent".
- Source: RH4 section 5, step 4 — "Cover both the original **45 mm** and the model-selected **60 mm** crown clearance in focused geometry checks. The second value changes arch positions and component joints; testing only the original fixture would miss the actual accepted case."
- Source: RH4 section 5, step 4 — "At these configurations, retain the envelope, boundary, opening, wheel-clearance, symmetry, normal, identity and independent deviation checks. Check the new outline behavior and closing seams. Produce fixed and highlight-line views of the whole shell, with common framing for each comparison."
- Source: ACC — "The judged checks compute every expected value from the expressions at the judged revision."
- Acceptance: Check results exist for the whole corrected shell at each of the four combinations of wheelbase and height: 2,600 and 1,450 mm, 2,700 and 1,450 mm, 2,600 and 1,500 mm, and 2,700 and 1,500 mm.
- Acceptance: The focused geometry checks are executed at a crown clearance of 45 mm and of 60 mm. The record lists every configuration that was executed, and the list includes the case of C279's judged shell: 2,700 mm, 1,500 mm and 60 mm.
- Acceptance: At each executed configuration the record gives the envelope, boundary, opening, wheel-clearance, symmetry, normal, identity and independent deviation checks, and the outline check of REQ-009 and the closure check of REQ-011.
- Acceptance: The expected values of a configuration are computed from that configuration's own source expressions and are not copied from a table made for another clearance.
- Acceptance: Fixed views and highlight-line views of the whole shell are produced from the delivered GLB, and each comparison that the record makes between two of them uses one camera framing.
- Depends on: REQ-009, REQ-011, REQ-013, REQ-016

### REQ-021 — The engineering readiness gate passes before any model session
- Requirement: Before any model session of this scope, the host's readiness gate passes on the whole corrected shell: both its numerical checks and a preliminary visual assessment. When the gate fails, the bounded correction effort goes to the geometry and no model session is used.
- Source: RH4 section 5, step 4 — "The engineering readiness gate requires both the numerical checks and a preliminary visual assessment to pass. If it fails, spend the bounded correction effort on the geometry before using model sessions."
- Source: RH4 section 7 — "Scripted geometry/readiness checks are separate from model sessions. Their runtime and effort should still be recorded."
- Source: MS — "A scripted client that exercises the adapter is no model session and needs no authorization"
- Acceptance: A dated readiness record, made before the first model session of this scope, gives one verdict for the numerical checks of REQ-020 and one for a preliminary visual assessment of the whole shell, which reads the views by the rubric's criteria for proportion, highlight continuity, shared boundaries and sharp edges.
- Acceptance: No model session starts while either verdict is a failure. When the gate fails, the record says what is changed in the geometry next.
- Acceptance: The preliminary assessment is the host's own. The record says so, and it is not a verdict of the first-shell gate (REQ-033, REQ-034).
- Acceptance: The record gives the runtime of the scripted checks and the effort of the preparation. A scripted run is never counted as a model session.
- Depends on: REQ-020

### REQ-022 — A new minimal starting project holds the corrected components and no body, with the host's contribution recorded apart
- Requirement: The sessions start from a new minimal starting project that contains the corrected reusable components, the named dimensions and the wheel references, with no body component instantiated. The host's contribution and its preparation effort are recorded separately, and the prepared components expose enough relevant parameters for a useful supported correction.
- Source: RH4 section 5, step 4 — "Then prepare a new minimal starting project containing corrected reusable components, named dimensions and wheel references, with no body components instantiated. Record the host's contribution and preparation effort separately."
- Source: RH4 section 5, step 5 — "Ensure the prepared components expose enough relevant parameters for a useful supported correction. If a narrow additional parameter is needed, define its dependencies and validate it before sessions."
- Source: PP — "**It holds no body component.**" and "**No component contains the complete shell.**"
- Acceptance: The starting project is committed source in a directory of its own, apart from C279's. Its bundle's SHA-256 and its program revision are recorded before the first session.
- Acceptance: It contains the corrected placeable components, the named dimensions and the four wheel and tire references. Its assembly holds no body component, and no component contains the complete shell.
- Acceptance: A record lists each prepared component with its purpose, its parameters and its source location, says who prepared it and when, and states the preparation effort apart from the sessions.
- Acceptance: The record names the parameters through which a model can make a supported correction from a preview. A parameter that the host adds for this is narrow, has its dependencies defined in the source, is checked at the configurations of REQ-020 before the first session, and is listed as added by the host.
- Depends on: REQ-021

### REQ-023 — The sessions use the authorized configuration within the cumulative ceiling of eight
- Requirement: The model sessions of this scope run under the configuration that the owner authorized for the first shell on 2026-12-01, within what is left of its ceiling of eight sessions: C279 used three, so at most five more, with the construction session limited to 1,800 seconds and 80 tool calls and every other session to 900 seconds and 40 tool calls. The actual local executable and configuration are verified before the first launch, the ledger is cumulative, and nothing in the scope enlarges the allowance.
- Source: RH4 section 7 — "The recorded authorization is `claude-opus-5-5` at effort `medium` through headless Claude Code `2.1.332` on the owner's subscription, with the MCP adapter as the only tool source. Retain that authorized setup and verify the actual local executable and configuration before launching. This review does not start a session or enlarge an allowance."
- Source: RH4 section 7 — its table of the session limits, reproduced under "Captured user intent".
- Source: RH4 section 7 — "Recommend three fresh sessions following the established construction/edit/refusal roles, leaving at most two sessions for contingency. Count failed, repeated and interrupted sessions in the cumulative record. Do not reset the ledger to eight because a new scope was created."
- Source: RH4 section 7 — "The model-session ceiling remains cumulative despite the separate time box."
- Source: OD279 — the owner's answer of 2026-12-01, "Approve as proposed (Recommended)", and what the record says it permits: "The model sessions of PHASE-008, within the ceiling of eight"
- Source: ACC — "Three sessions of the authorized eight were used."; MS — "No API key is read or used."
- Acceptance: A record made before the first session of this scope names the model, its effort setting, the client and its version, how a session is started and what a session can see besides the interface. It cites the owner's authorization of 2026-12-01 and this document as the basis on which that authorization applies to this scope.
- Acceptance: Before the first launch the record shows the output of `claude --version` and the launch configuration as observed. A difference from the authorized setup, such as another client version, is reported to the owner, and no session starts under it without the owner's recorded decision.
- Acceptance: The cumulative ledger lists C279's three sessions and every session of this scope, failed, repeated and interrupted ones included. Its total never passes eight, and it is not reset for the new scope.
- Acceptance: The plan uses three sessions in the roles of construction, edits and refusals, and keeps at most two for contingency.
- Acceptance: The launcher enforces 1,800 seconds and 80 tool calls for the construction session and 900 seconds and 40 tool calls for every other session; no limit is raised.
- Acceptance: The sessions run on the owner's subscription with the scope's MCP adapter as their only tool source; no API key is read or used.
- Acceptance: The committed account contains no account identifier, no email address and no home-directory path, and the raw session records stay outside Git (REQ-038).
- Depends on: REQ-001

### REQ-024 — Fresh sessions construct, correct, edit and meet both refusals through the existing public tools
- Requirement: On the corrected prepared project, fresh model sessions show the discovery and inspection of the prepared components, the construction of the shell through public `instantiate` calls, an image delivered to the model followed by a supported correction that the model justifies by what it sees, the two declared edits with fresh previews and preservation evidence, and an invalid edit and a stale-revision refusal that preserve the accepted design and are followed by the appropriate recovery. The correction is not prescribed, and no defect is manufactured to force it.
- Source: RH4 section 5, step 5 — "Use the existing authorized configuration and cumulative ceiling described in section 7. Keep construction, editing and refusal evidence distinguishable."
- Source: RH4 section 5, step 5 — "The sessions must show:" and its five items, reproduced under "Captured user intent".
- Source: RH4 section 5, step 5 — "Do not prescribe the model's preview correction or manufacture a defect solely to force a scripted answer."
- Source: RH4 section 6 — "Fresh construction, preview correction, two preserving edits and both refusal/recovery cases on the corrected project."
- Source: RH4 section 3 — "Reuse the public-tool workflow, then demonstrate it again on the corrected prepared project."
- Source: MS — "They contain no tool call, and they name no component, parameter path or value that the construction or the correction should use."
- Acceptance: The session records show the discovery and the inspection of the prepared components before their use.
- Acceptance: The shell is constructed by `instantiate` calls of the production adapter. The starting revision holds no body, and the judged shell consists of more than one body component, each added by the model's own call.
- Acceptance: A preview reaches the model as an image, which the record shows by the code that is printed only in the image. A following accepted edit is a supported correction whose reason the model states in its own words and which refers to what the image shows.
- Acceptance: The instructions name no component, parameter or value for that correction, and the prepared project contains no defect that was placed to draw a particular answer.
- Acceptance: The model makes the wheelbase edit and the height edit of REQ-018, each followed by a fresh preview and by the store-read evidence of what changed and what was preserved.
- Acceptance: An invalid edit is refused with a diagnostic, and an edit against a stale revision is refused with the current accepted revision named. After each refusal the accepted design is unchanged, the model makes the appropriate recovery, and the account says how the situation arose.
- Acceptance: The account keeps the evidence of construction, of editing and of the refusals distinguishable.
- Depends on: REQ-022, REQ-023

### REQ-025 — Between a session's starting revision and its judged revision, the project's source changes only through the model's public tool calls
- Requirement: From each session's starting revision to its judged revision, every change of the project's source is made by a public tool call of the model. Interventions, failed tool calls, retries and interrupted runs are recorded, and the judged source is not repaired by hand between calls.
- Source: RH4 section 5, step 5 — "From each session's starting revision to its judged revision, all project-source changes must occur through the model's public tool calls. Record intervention, failed tool calls, retries and interrupted runs. Do not repair the judged source by hand between calls."
- Source: ACC — "No source change of the project was made outside the model's tool calls between the starting revision and the judged one."
- Source: MS — "Neither that edit nor session 3's own changes enter the judged line."
- Acceptance: A reading of the store after each session shows every accepted revision between the session's starting revision and its judged revision as the result of a tool call of that session's client.
- Acceptance: An edit that a scripted second client makes only to turn a given revision stale is declared in the record made before the sessions, is listed in the account, and is not on the judged line.
- Acceptance: The account lists every intervention with its reason, every failed tool call with its code and what the model did next, every retry and every interrupted run.
- Acceptance: No change is made to the judged source by hand between calls. A shell that needed one is reported as such in the decision of REQ-035, and that change is not presented as the model's.
- Depends on: REQ-024

### REQ-026 — The sessions keep their call limits, with bounded inspection and accurate help, and the interface is not redesigned
- Requirement: The sessions work within the unchanged limits by bounded inspection and accurate existing help. That C279's editing session used all of its 40 calls is no reason to enlarge the ceiling or to redesign the public interface.
- Source: RH4 section 5, step 5 — "C279's editing session used all 40 available calls. Use bounded inspection and accurate existing help; do not treat that fact as permission to enlarge the ceiling or redesign the interface."
- Source: RH4 section 5, step 2 — "Keep the Agent envelope, store and authoring-interface identifiers if their own meanings remain unchanged."
- Source: PP — "**No operation is added**, and the interface's identifier stays `ontokin.author/0.2`."; R279 — "Four `inspect` requests whose results would have exceeded it were refused with `result_too_large`"
- Acceptance: The limits of a session are those of REQ-023, and the result bound of 16,384 bytes is unchanged. A session that reaches a limit is recorded as stopped by it and counts in the ledger.
- Acceptance: No operation is added to `ontokin.author/0.2`, and no operation, argument, result or outcome of it changes meaning, unless the compatibility decision of REQ-008 records a concrete need of the corrected shell with its bound.
- Acceptance: The help topics that a session reads describe the corrected components and the new option accurately and stay within their existing size bound.
- Acceptance: The sessions' instructions keep C279's form: they name the task, the dimensions and the card, they may point to inspecting fewer items or field groups at a time, and they contain no tool call.
- Depends on: REQ-023

### REQ-027 — The execution budgets are preserved, and the shape problem is not solved by raising quality or resource ceilings
- Requirement: The ordinary ceilings of 100,000 operations and 30,000 ms and the existing tessellation, memory and response limits stay as they are. The corrected shell's actual mesh bound and budget use are checked against C279's baseline, the 103-part identity-comparison repair keeps focused regression coverage without being rebuilt, and the shape problem is not solved by silently raising quality or resource ceilings.
- Source: RH4 section 7 — "Keep the ordinary ceilings at **100,000 operations and 30,000 ms**, together with the existing tessellation, memory and response limits. The 103-part identity-comparison repair should receive focused regression coverage; it does not need to be rebuilt as a new feature."
- Source: RH4 section 7 — "C279's judged shell had approximately 610,660 triangles and a 15.4 MB GLB. Its recorded mesh bound was already as high as 0.963 mm. Treat these as baseline measurements: a new closing shape may increase approximation cost, and its actual bound and budget use must be checked. Do not solve the shape problem by silently raising quality and resource ceilings."
- Source: GL — "Ordinary source execution ceilings: **100,000 operations and 30,000 ms**."
- Source: R279, "Measures" — "610,660 triangles of 2,000,000; 1,075,426 tessellation units of 4,000,000; a memory estimate of 12.9 MB of 256 MiB."
- Acceptance: No ordinary ceiling, no limit of the tessellation budget, no time limit of a tool call and no result bound is raised, and no host override is used. A need to change one is recorded as a finding and is the owner's decision.
- Acceptance: The report gives, for the corrected shell, its triangles, its tessellation units, its memory estimate, its GLB size and the mesh bound of each region, beside C279's values of 610,660 triangles, 15.4 MB and 0.963 mm.
- Acceptance: A change of a declared tessellation quality is stated in the record with its reason and its effect on the bound and on the budget; none is made silently.
- Acceptance: The existing tests of the identity-comparison repair run and pass at the candidate, and an edit and an `instantiate` of the 103-part assembly still complete under the ordinary ceilings. The repair's code is not rebuilt.
- Depends on: None.

### REQ-028 — The engineering measures are taken on comparable inputs and reported as engineering measurements
- Requirement: The scope measures construction and edit acceptance, edit-to-preview latency, result sizes, operations, tessellation cost and interventions on inputs that are comparable with C279's, and it reports them as engineering measurements and not as a formal comparison result.
- Source: RH4 section 7 — "Measure construction/edit acceptance, edit-to-preview latency, result sizes, operations, tessellation cost and interventions on comparable inputs. These are engineering measurements, not a formal comparison result."
- Source: GL — "measured before and after on the same fixture and never presented as an advantage result"
- Acceptance: The report gives, for the sessions on the corrected shell: whether each construction action and each edit was accepted; the time from an accepted edit to its preview; the bytes of the tool results against the result bound; the counted ordinary operations and tessellation units of a construction action, of an edit and of a delivery; and the interventions.
- Acceptance: Each measure stands beside C279's value for the comparable input, and a measure whose inputs are not comparable is marked as such.
- Acceptance: The measures are labelled as engineering measurements on one host with one model. No record presents them as a comparison, a benchmark or an advantage.
- Depends on: REQ-024

### REQ-029 — Fresh GLB and sidecar outputs are produced for the revisions that the model accepted, with identities and repeatability verified
- Requirement: Fresh GLB and semantic sidecar outputs are produced for the actual revisions that the model accepted, their source and artifact identities and their repeatability are verified, and the existing delivery checks are run again on the new source and outputs.
- Source: RH4 section 5, step 6 — "Produce fresh GLB and semantic sidecar outputs for the actual accepted model revisions. Verify their source/artifact identities and repeatability, then apply the six checks again."
- Source: RH4 section 6 — "Fresh revision-bound artifacts and current observations in Blender, web and the pinned Unreal route."
- Source: RH4 section 3 — "Preserve the checks and rerun them on the new source and outputs."
- Source: R279 — "Two fresh deliveries of each revision are byte-identical, and the session store's GLB is the same."
- Acceptance: A GLB and a sidecar are delivered fresh through the public interface from each judged revision that the model accepted: the constructed and corrected shell, the wheelbase edit and the height edit. Each sidecar names its revision and its GLB's SHA-256 and carries the new contract identifier.
- Acceptance: Two fresh deliveries of each of these revisions are byte-identical, and the session store's GLB has the same bytes.
- Acceptance: On each of these revisions the independent GLB checker, the normal checks, the independent deviation bound, the Khronos validator with the Three.js loader, the shape rows, the checks of units and frames, the identity checks, the outline check and the closure check pass.
- Acceptance: Every node carries its source identity, and a change of tessellation quality changes no identity.
- Depends on: REQ-024

### REQ-030 — The corrected artifact is inspected in Blender, in the running web viewer and by one import through C278's Unreal route, in that order
- Requirement: The corrected shell's actual artifact is inspected in the established order: in Blender with fixed views and the highlight-line diagnostic, in the running web glTF viewer with its load behavior and visible geometry, and by one import through C278's Unreal Engine 5.8.4 route with its dimensions, orientation, identities and supported material factors. A successful loader or validator does not stand for the viewer inspection, and destination evidence of C279 does not stand for the new artifact.
- Source: RH4 section 5, step 6 — "Inspect in the established order:" and its three items, reproduced under "Captured user intent".
- Source: RH4 section 5, step 6 — "A successful loader or validator does not substitute for the viewer inspection. Old destination evidence remains evidence for its old artifact."
- Source: RH4 section 2 — "The corrected shell needs a fresh import through the existing route; the earlier import does not validate new artifact bytes."
- Source: RH4 section 3 — "Reuse the route and pins; inspect the new artifact in the three destinations."
- Source: R279 — "This is one application of C278's route to one new artifact."
- Acceptance: Blender 5.2.5, with the executable's SHA-256 equal to the recorded pin: the import check of positions and normals passes for the corrected shell's GLB, and the fixed views and the highlight-line diagnostic are rendered from it.
- Acceptance: Web: the same GLB is loaded in the running offline viewer `examples/visual/viewer.html`. The record gives its load behavior, with any page error, and the geometry that is visible, and it reports the differences from the Blender views that a reviewer can see. The result of the validator and of the loader is recorded apart and is not counted as the viewer inspection.
- Acceptance: Unreal: the same GLB bytes are imported once through C278's Interchange route into the installed 5.8.4 editor, whose SHA-256 equals C278's pin. The record gives the measured extents against the source's dimensions under the declared conversion, the orientation with a mirrored control that fails, the lookup of every part's identity, and the base color, metallic and roughness factors against the source's.
- Acceptance: The three are taken in this order, and no destination record of C279 is used as evidence for the new artifact.
- Acceptance: A failure in any of the three is recorded under check 6 of the rubric with its exact cause.
- Depends on: REQ-029

### REQ-031 — The Unreal result is carried accurately, and no engine physics enters the scope
- Requirement: The scope retains the installed and tested Unreal Engine 5.8.4 build without a reinstallation, a patch upgrade or a repeat of the full trial, carries C278's result as it stands, and keeps engine physics outside the shell correction.
- Source: RH4 section 2, decision 1 — "**Yes. Retain the installed and tested Unreal Engine 5.8.4 build.**" and "The early trial is complete. Use its import route for the corrected shell. No reinstallation, patch upgrade or repeat of the full physics trial is needed for this correction."
- Source: RH4 section 2 — "C278 established a usable import route for the static exterior. Its physics result remains a no-go at the declared 1/60-second step without substeps. Eight substeps passed one diagnostic run, but that setting was not adopted as a qualified result. Keep engine physics outside this shell correction."
- Source: RH4 section 9 — "An isolated wheel-and-axle physics qualification does not technically require a finished car. It remains separate work because the immediate priority is a usable, correctly shaped shell. Avoid describing every future task as structurally blocked by stage 3."
- Source: ST — "**Stage 5 (physics, capture and replay): no-go at the declared settings.**"
- Acceptance: Nothing is installed, updated or reinstalled for Unreal in this scope, and the trial of C278 is not repeated.
- Acceptance: No simulation, capture, wheel, axle or vehicle case is run, and no mass, inertia, collision proxy, physics step or other physical value is added to OntoKin's source, sidecar or delivery contract.
- Acceptance: No record alters C278's finding or adopts the eight-substep diagnostic as a qualified setting.
- Acceptance: No record says that Unreal supports the car or is a supported destination. The import is reported as one application of C278's route to one new artifact.
- Acceptance: Where the scope's records speak of the isolated wheel-and-axle qualification, they say that it is separate work because a usable, correctly shaped shell has priority. No record says that it needs a finished car, and none describes every future task as structurally blocked by stage 3.
- Depends on: None.

### REQ-032 — The views are bound to their revisions and artifacts, pairs share their framing, and the whole object is inspected
- Requirement: The before and after states are recorded with the identities of their source, artifact, fixed views and highlight views, each judged pair shares one framing, and the visual review inspects the whole object: removing the three named problems excuses neither a new defect elsewhere nor an unexplained highlight discontinuity at the hood and the cowl.
- Source: RH4 section 8 — "Before/after source, artifact, fixed-view and highlight-view identities."
- Source: RH4 section 6 — "The visual review must inspect the whole object. Removing the three named problems does not excuse a new defect elsewhere or an unexplained highlight discontinuity at the hood/cowl."
- Source: RH4 section 5, step 6 — "Blender, with fixed views and the actual highlight-line diagnostic."
- Source: VA — "Its cause is not established (noted after the independent review, advisory A7)."; SP, "Framing" — "the result says `framing: changed` with a `framing_reason`, and the new framing is stored."
- Acceptance: A record gives, for C279's judged shell and for the corrected judged shell, the source revision, the GLB's SHA-256 and the identities of the fixed-view sheet and of the highlight-line image, with the camera framing and the renderer's pin.
- Acceptance: Each before-and-after pair that is judged shares one framing: C279's shell beside the corrected shell, the model's correction from the preview, and each of the two edits. Where the preview reports a changed framing, the record says so and a comparable pair is rendered.
- Acceptance: The visual assessment records what each view shows over the whole shell before it gives a verdict: the nose, the hood, the cowl, the windshield, the roof, the rear window, the deck, the tail, the sides, the arches and the centre line. Every crease and every break of the highlight lines is named as declared or as not declared.
- Acceptance: The line that crosses the hood near the cowl in C279's highlight views, whose cause C279 left unestablished, is examined on the corrected shell. The record says that it is gone, or gives its cause, or records it as a defect under check 2.
- Acceptance: A defect that appears anywhere else is recorded and judged, even when the three named problems are gone.
- Depends on: REQ-029

### REQ-033 — The same six-part rubric judges the corrected shell, with its visual judgments and tolerances unchanged
- Requirement: The corrected shell is judged under the same six-part rubric as C279's. The acceptance conditions of this document supplement that rubric; they replace none of its visual judgments and relax none of the current tolerances. The gate passes only when all six checks pass and the independent review accepts the exact candidate.
- Source: RH4 section 1 — "End with a new first-shell decision under the same six-part rubric."
- Source: RH4 section 6 — "These conditions supplement the existing rubric. They do not replace its visual judgments or relax the current tolerances." and "All six rubric checks pass and independent review accepts the exact candidate."
- Source: RH4 section 3 — its table of the six checks with their consequences for the correction, reproduced under "Captured user intent".
- Source: RUB — "Nothing is added, removed or loosened afterwards." and "no visual judgment is passed by a numerical tolerance, and no numerical check is passed by an image."
- Acceptance: The rubric of this scope is C279's: the six checks with their passing evidence and the criteria for reading the views. It is committed in the scope's records before the first recorded session, and no criterion of it is removed or loosened.
- Acceptance: The outline check and the closure check are added as evidence under checks 2 and 3. They supplement the view criteria and replace none.
- Acceptance: The decision record gives a verdict of pass or fail for each of the six checks, with the evidence that it rests on.
- Acceptance: No visual judgment is passed by a numerical tolerance, and no numerical check is passed by an image.
- Acceptance: The gate passes only when all six checks pass and the independent review of REQ-034 has accepted the exact candidate.
- Depends on: REQ-029, REQ-030, REQ-032

### REQ-034 — An independent reviewer rebuilds the exact candidate and reads the views before the author's assessment
- Requirement: An actual separate reviewer rebuilds the exact candidate, inspects the views before it reads the author's visual assessment, and records six explicit verdicts. Mandatory findings are resolved and the affected checks are run again.
- Source: RH4 section 5, step 6 — "Have an independent reviewer rebuild the exact candidate and inspect the views before reading the author's visual assessment. Resolve mandatory findings, rerun affected checks and record six explicit verdicts."
- Source: WF, PROTOCOL section 5 — "Required independent review: reviewer identity, inspected candidate, acceptance criteria. Resolve mandatory findings; re-review affected changes; self-review cannot close this gate."; WF, ROLE — "Independence requires an actual separate worker inspecting the candidate."
- Source: FSD — "The reviewer recorded its own observations of the views before reading the Director's assessment"
- Acceptance: The review record names the reviewer, an actual separate worker that wrote no file of the candidate, and the inspected commit.
- Acceptance: The reviewer builds the judged GLB from the accepted source itself and compares its bytes with the record, and it runs the checks itself, the outline check and the closure check among them.
- Acceptance: The reviewer's own notes on the views are committed before it opens the author's visual assessment, and the record shows that order.
- Acceptance: The reviewer gives its own verdict for each of the six checks and for each requirement of this document that is due.
- Acceptance: Every mandatory finding is closed by a change or by the owner's recorded decision, the affected checks are run again, the changed parts are reviewed again, and a self-review does not close this requirement.
- Depends on: REQ-033

### REQ-035 — The scope ends with exactly one outcome and its disposition
- Requirement: The scope finishes with exactly one recorded outcome: the first-shell gate passes, the first-shell gate fails, or the time or session box is exhausted, each with the disposition that RH4 states. A pass completes the first-shell checkpoint and not stage 3, and a second failure of shape control leads to a report of the concrete representational constraint, not to the same attempts with more sessions.
- Source: RH4 section 9 — "Finish with exactly one of these outcomes:" and its table, reproduced under "Captured user intent".
- Source: RH4 section 9 — "For a second failure of shape control, the report should identify the concrete representational constraint: for example, preserving smooth patch joins while bounding an independently sloping outline, or extending the upper cabin without breaking arch ownership. That is the evidence needed to decide between a smaller shape, a limited representation change and an optional backend. Repeating the same attempts with more sessions would not resolve that decision."
- Source: RH4 section 1 — "Passing it would complete the **first-shell checkpoint**, not all of stage 3. Full stage 3 still requires the static exterior and its editing evidence before comparison readiness is reassessed."
- Source: RH4 section 7 — "Do not extend the box automatically. If the coupled interpolation or component-layout correction cannot meet the gate, preserve the inspectable result and state the exact unresolved constraint."
- Source: DR, "Reassessments" — "If these fail, fix the authoring abstractions or reduce the demonstration before adding more surface detail."
- Acceptance: A dated decision record states exactly one of the three outcomes and gives the verdict and the evidence of each of the six checks.
- Acceptance: On a pass, the complete corrected evidence is preserved (REQ-038), the record identifies the next bounded increment of the static exterior as a proposal, and no record marks stage 3 as complete.
- Acceptance: On a fail, the record names the failed kind and the defect that can still be observed, and it names a specific bounded correction or a smaller demonstration as its recommendation. No detailing starts.
- Acceptance: When the failed kind is shape control again, the report identifies the concrete representational constraint with its evidence and sets out the choice between a smaller shape, a limited change of the representation and an optional backend. No further session is run to repeat the same attempts.
- Acceptance: When the time box or the session ceiling is exhausted first, the inspectable artifact is kept, the exact remaining gate is named by requirement, the owner is told in plain words, and no further session or implementation runs under the exhausted allowance.
- Acceptance: In each case what follows is the owner's selection with its own requirements, and STATUS, CURRENT and the report say that the full static exterior, stage 3's pass and the reassessment of comparison readiness are not reached.
- Depends on: REQ-033, REQ-034

### REQ-036 — Geometry stays native and restricted, and a shape that the bounded correction cannot meet leads to a report of the exact missing capability
- Requirement: The correction continues with restricted native curves and surfaces. Manifold stays optional for a demonstrated closed-solid Boolean need, and OpenCASCADE stays deferred. If the bounded correction cannot satisfy the shape, the exact missing capability is reported before the geometry implementation is expanded.
- Source: RH4 section 2, decision 4 — "**Continue restricted native curves and surfaces. Keep Manifold optional for a demonstrated closed-solid Boolean need. Defer OpenCASCADE for this milestone.**" and "The present failure identifies interpolation and component-construction problems. It does not demonstrate a need for a Boolean package or general CAD kernel. If the bounded correction cannot satisfy the shape, report the exact missing capability before expanding the geometry implementation."
- Source: AUD — "The steps and the ridge are consequences of a rule and a construction chosen in this scope, not a missing capability of the representation."
- Source: COMP — "Not proposed: free tangent vectors, a general spline kernel, or any change to sections 4.1 and 4.3 for sources that do not name the option."; AG — "Decide runtime dependencies, architecture and limits deliberately."
- Acceptance: `pyproject.toml` keeps `dependencies = []`. No Boolean package, no CAD kernel and no OpenCASCADE binding is added, and Manifold is not proposed without a recorded demonstration of a closed-solid Boolean need.
- Acceptance: The correction stays within restricted native curves and surfaces: one explicit section option and changed constructions of the prepared components. Free tangent vectors and a general spline kernel are no part of it.
- Acceptance: When the bounded correction cannot satisfy the shape, a dated record names the exact missing capability with its evidence and is shown to the owner before any wider geometry implementation is started.
- Acceptance: A change that makes a requirement of this document unmeetable as written is a proposed revision of this document; no requirement is silently dropped or reworded.
- Depends on: None.

### REQ-037 — The deliverables reuse the existing reporting structure and stay compact
- Requirement: The scope delivers the eight items that RH4 lists, in compact and specific records that reuse the existing reporting structure.
- Source: RH4 section 8 — "Keep the records compact and specific. Reuse the existing reporting structure." and its list of eight deliverables, reproduced under "Captured user intent".
- Source: WF, PROTOCOL section 4 — "Keep checkpoints small and meaningful: enough for another agent to continue, never a transcript."
- Acceptance: The scope's records contain each of the eight deliverables as an identifiable file or set of files: the dated correction and compatibility decision with the rule's specification and the identifier dispositions; the implementation with its independent readers and checkers and their focused controls; the corrected prepared project with the whole-shell readiness evidence; the before-and-after identities of source, artifact, fixed views and highlight views; the cumulative session ledger with the session records and the account of host preparation and model actions; the fresh delivery and destination observations; the independent review with the six-check decision; and the current status with the requirement coverage, the integration evidence and the next unmet gate.
- Acceptance: The records follow the structure of C279's: a decision, a report, an account of the sessions, a compatibility record, a record of the prepared project, an evidence directory, a requirements audit and an integration record.
- Acceptance: The requirement coverage gives a verdict with its evidence for each requirement of this document and names every requirement that is not met.
- Acceptance: A record states a fact once and links to it elsewhere, and raw logs and transcripts stay outside the committed records.
- Depends on: REQ-035

### REQ-038 — Large outputs and raw session records are kept durably outside the checkout, and the bytes needed for reproduction are verified to exist
- Requirement: Large generated artifacts and raw session records are kept in the established durable output locations with manifests and the authorized second copy, and the inputs that reproduction needs are verified to be present; a historical path or a manifest entry alone is not taken as proof.
- Source: RH4 section 8 — "Keep large generated artifacts and raw session records in the established durable output locations with manifests and the authorized second copy. A historical path or manifest entry alone does not prove that the bytes are currently available; verify the inputs needed for reproduction."
- Source: RH4 section 10 — "C279's GLBs, images and raw session records are recorded as external outputs, so their visual results here remain attributed to the published assessments rather than a fresh viewing."
- Source: OD279, the owner's answer on the second copy — "Mac internal disk (Recommended)"; R279 — "No GLB, image, engine output or raw session record of the scope is tracked by Git."; WF, PROTOCOL section 8 — "an ignored directory on one disk is no backup."
- Acceptance: No GLB, image, engine output or raw session record that the scope produces is tracked by Git, apart from a small fixture that a committed test reads. A committed manifest lists each output with its size, its SHA-256, its source revision and the command that produced it.
- Acceptance: The outputs lie in a directory beside the clone, as C279's did. The raw session records, which cannot be regenerated, exist in a second copy with the same SHA-256 at the place that the owner authorized on 2026-12-01: the Mac's internal disk, in a directory of its own.
- Acceptance: Before an output of C279 is used as an input of this scope, such as its judged GLB, its views or its session archive, its presence and its SHA-256 are checked against C279's manifest. A missing or differing input is reported and, where it can be, regenerated from accepted source; its availability is never assumed from a path or a manifest entry.
- Acceptance: One documented command, run in a fresh checkout of the final revision with the pinned Blender present, regenerates the GLBs, sidecars and views of the corrected shell's judged revision from accepted source, and the report says which outputs match byte for byte.
- Depends on: None.

### REQ-039 — Current summaries state the result accurately, and the stale sentence of STATUS is corrected
- Requirement: The stale current-action sentence of STATUS is corrected during ordinary summary maintenance, historical reports are preserved, and at closing the current summaries state the status, the requirement coverage, the integration evidence and the exact next unmet gate accurately.
- Source: RH4 section 5, step 1 — "Correct the stale current-action sentence in `STATUS.md` during ordinary summary maintenance: it still says C279's step 2 is unintegrated and the first shell has not been reached, despite the opening paragraph recording C279's completed failed checkpoint. Preserve historical reports."
- Source: RH4 section 8 — "Accurate current status, requirement coverage, integration evidence and the exact next unmet gate."
- Source: ST — "**Next:** step 2 (shape control, the wheel arch and shared boundaries on a body section) is evaluated on the branch and is not yet integrated. Then come the prepared project, the model's sessions and the judgment. The first body shell is not reached."
- Acceptance: STATUS no longer presents that sentence as the current action. The integrator corrects it under the lease as ordinary summary maintenance, and no other step of the scope waits for it.
- Acceptance: No historical report, frozen evidence file or failed result is rewritten for this.
- Acceptance: At closing, STATUS and CURRENT name the outcome, its limits and the exact next unmet gate, and the workflow check and the documentation verifier pass.
- Depends on: REQ-001

### REQ-040 — The required checks are run, main's known failures are classified, and reviewed work is integrated under the lease
- Requirement: The checks that AGENTS names for the code and records actually changed are run fresh on the owner's prepared environment, a required check that also fails on main is classified by the same-host baseline rule, each reviewed candidate is integrated under the lease, and after integration the applicable resulting-main checks are run with the exact revision and branch disposition evidence retained.
- Source: RH4 section 5, step 6 — "After integration, run the applicable resulting-main checks and retain exact revision and branch disposition evidence under the existing workflow."
- Source: AG — "A failure, error or skip that main shows too, with the same test ID and reason, is a known baseline: record it and merge. Only a new or worsened failure blocks." and "When checking would cost far more than the change it checks, tell the owner plainly before going on."
- Source: AG, check table, "Exporter/viewer" — "Fresh source-to-GLB builds, independent Khronos/Three.js checks, visual inspection"
- Source: WF, PROTOCOL section 7 — "Integration order: review against current main; resolve dependencies/conflicts; conditional nonforce update or protected expected-head PR merge; read back actual merge commit/tree; applicable resulting-main checks."
- Acceptance: `tools/check_local.py` is run through `.venv/bin/python` with its output outside the checkout. For the change of geometry semantics, the unit suite and the conformance command are run. For the delivery, fresh source-to-GLB builds with the independent Khronos and Three.js checks and a visual inspection are made. For the interface, protocol cases with failure and retry are executed. For documentation, the documentation verifier is run, and for workflow records `tools/chat_workflow.py check`.
- Acceptance: Whether the Agent/0.5 check of AGENTS's table applies is decided from the files actually changed and is recorded with its reason.
- Acceptance: No established test is removed, skipped or weakened, and no expectation file changes in order to pass.
- Acceptance: Where a required check also fails on main, the branch's run is compared with main's run on the same host by test ID and reason, both results are kept, and only a new or worsened failure blocks.
- Acceptance: Each reviewed candidate is integrated under the lease and the expected-head procedure. Its integration record names the base, the candidate and the merge commit, the lease's acquisition and release, the checks on the resulting main with their results, and the observed disposition of the branch and the worktree.
- Acceptance: The work is integrated and reported as integrated development, not as a release. A check or gate that would cost far more than the change it checks is reported to the owner in plain words before it is run.
- Depends on: REQ-034

### REQ-041 — Results are described within their limits
- Requirement: Every record of the scope describes its results within their limits: what the host prepared is kept apart from what the model did, continuity is claimed only as continuity of first derivatives, and no advantage over another workflow, no destination support, no release and no completion of stage 3 is claimed.
- Source: RH4 section 3 — "The local agent's statement that the defects come from the tooling is supported **within this supplied-component exercise**." and "This does not establish that the model independently designed the surface construction or could repair its missing abstraction."
- Source: RH4 section 4, A — "Keep the claim precise. **C1 continuity means continuous first derivatives.** Do not call the result curvature-continuous or automotive Class-A quality without separate evidence."
- Source: RH4 section 9 — "The comparison runner remains available, but no advantage over Blender/Python follows from this correction."
- Source: RH4 section 10 — "The recommended correction is therefore concrete enough to implement and test, but it is not evidence that the replacement interpolation or revised cabin already passes."
- Source: AG — "Claim no untested destination, universal numerical accuracy, unrun benchmark/job or whole-product coverage from a small corpus."; GL — "No comparative advantage is claimed."
- Acceptance: The report states in one place what the host supplied and what the model did. No record says that the model designed the surface construction or repaired the interpolation.
- Acceptance: The continuity of a surface is described as continuity of the first derivatives. A claim of curvature continuity or of automotive Class-A quality appears only in a negation or with separate evidence.
- Acceptance: The report states its limits in one place: an experimental capability as integrated development; one host; the named model and the number of sessions; one shell; renders as previews; one application of C278's import route; and the tolerances and the box as engineering targets.
- Acceptance: No text of the scope says that OntoKin is better than another workflow, that a comparison was run, that the geometry is exact, that Unreal or another destination is supported, that the car's exterior is complete or that stage 3 has passed.
- Depends on: None.

### REQ-042 — Deferred work is not started
- Requirement: Nothing beyond the correction of the first shell is started in this scope: no exterior detailing, no interior, engine bay, opening panels or vehicle simulator, no physics qualification, no planning of a formal comparison, and no retirement of C279's plan tracker.
- Source: RH4 section 1 — "The correction belongs before exterior detailing."
- Source: RH4 section 2, decision 2 — "Panels, glazing, lamps and wheel detail follow a successful shell gate. Interior, engine bay, opening panels and a complete vehicle simulator remain deferred."
- Source: RH4 section 9 — "Detailing waits for this first-shell gate. Formal comparison planning waits for the full stage-3 condition: a working static exterior, at least two meaningful edits that preserve unrelated parts, and a non-car task through a stable interface."
- Source: RH4 section 10 — "C279's plan-tracker retirement is separate bookkeeping; it is not a prerequisite for this review or a reason to ask the four settled questions again."
- Source: ST — "the animated `rack-100` export stays failed, owned by the scope that selects authored motion"
- Acceptance: The scope's branches add no glazing, lamp, panel split, wheel detail, interior, authored motion or engine simulation.
- Acceptance: No formal comparison is planned or run, and the historical trial inputs and results keep their bytes.
- Acceptance: No change is made to repair main's known baseline failures or the animated `rack-100` export.
- Acceptance: C279's plan tracker is not retired by this scope, and no step of the scope waits for its retirement.
- Acceptance: Every changed file of the scope's branches serves a requirement of this document, and the report lists the shared code that changed with the tests that cover it.
- Depends on: None.

## Decisions

- D01 — One document for one scope. RH4 recommends one bounded correction in ordered steps and says that it "should receive its own scope and evidence". This capture therefore made one document.
- D02 — RH4 is a recommendation that the owner supplied. Its statements are captured as requirements because the owner made RH4 the subject of this document. They are settled by the owner's approval of this document, not by this capture. RH4 says of itself: "This document is a recommendations handoff." It also says: "No model sessions, product regression suite, renders or native destination imports were rerun." Each checkable statement was compared with the repository and with live GitHub; the table "RH4's statements checked at capture" gives the result. None was contradicted, and fourteen facts that RH4 does not mention were added.
- D03 — No selection is recorded. LR3 asked the owner whether to select the shell correction as the next scope. The owner then had the pending records committed and supplied RH4 to this capture. That is a request for requirements. CUR says that the next action awaits the owner's direction, LOCAL-START-HERE tells a session with no selected scope to report the state and ask, and RH4 says: "Use ordinary scope records when the work is selected." The selection is therefore a separate act of the owner (REQ-001), as it was for C276 to C279.
- D04 — Who decided what. The four answers are adopted in DR and reaffirmed in UA. RH4 reports that the owner accepts Unreal Engine 5.8.x and delegates questions 2 to 4. This capture could not read the conversation that produced RH4, so the statement is recorded as RH4's report. RH4's table restates the boundaries for the correction. RH4 asks for no new repository record of the four decisions, and none is required: the task's requirements carry the table and cite this document (REQ-002).
- D05 — The model authorization is carried into this scope. OD279 records the owner's answer of 2026-12-01 and words what it permits as "The model sessions of PHASE-008, within the ceiling of eight"; PHASE-008 is a phase of C279's plan. RH4 reads the eight as the "Total first-shell allowance". It says "Retain that authorized setup", gives the "Maximum additional sessions under that ceiling" as 5, and says: "Do not reset the ledger to eight because a new scope was created." C279's own decision record reads the ceiling in the same way: the sessions are run again "within the owner's ceiling of eight (three used)". REQ-023 therefore applies the recorded configuration, and what is left of the ceiling, to this scope. The owner made RH4 the subject of this document, so it is the owner's approval of this document that settles this reading; this capture does not. This document starts no session and enlarges no allowance, and a configuration that differs from the recorded one returns to the owner (REQ-023).
- D06 — The output locations and the second copy. RH4 speaks of "the established durable output locations" and of "the authorized second copy". C279 kept its outputs in a directory beside the clone, and on the owner's answer it put the second copy of its raw session records on the Mac's internal disk, in a directory of its own (OD279). REQ-038 applies the same arrangement to this scope, with directories of its own. As in D05, the owner's approval of this document settles that the earlier answer applies here. The names of the directories are left to planning.
- D07 — The box. RH4 puts the box as a recommendation; this document captures it as the scope's box (REQ-003). RH4 calls it a scope limit and no forecast. What counts as a working day is left to planning; C279 counted a calendar day in America/Denver on which the scope's session worked.
- D08 — The tolerances: what RH4 gives and what the scope declares. RH4 retains the existing numbers: 0.5 mm for the envelope rows, 0.01 mm for shared boundaries and symmetry, 0.01 degrees for smooth regions and joins, and 1.0 mm for the mesh bound. It asks that the allowed outline behavior, the evenness measure with its tolerance, the closure checks with their tolerances and, for a slot that stays open, its gap be declared before the corrected candidate is judged, and it gives no value for them. The scope declares them under REQ-006, as C279 declared its rows E1 to S1. None of these is an unsettled requirement: RH4 asks that they be declared and says when.
- D09 — The form of the rule. RH4 says of its own suggestion: "This review does not establish that a particular grouping or formula already solves the problem." REQ-007 therefore states what the rule must achieve and how that is recognized. Its construction, the option's name, its argument form and whether the surface stays a piecewise bicubic Bézier surface are left to planning, within REQ-005 to REQ-008 and REQ-013.
- D10 — The closure: a join or a declared slot. RH4 allows either: "If retaining a submillimetre slot as an open boundary, declare its gap and measure it; do not claim welded or watertight topology." Which of the two the corrected ends use is left to planning. Either meets REQ-010 and REQ-011 when the regions are named, the position or the gap is measured and the normals are compared. RH4 gives no tolerance for the comparison of limiting normals at a slot. The scope declares it (D08), and REQ-011 keeps the existing 0.01° where the halves share positions in a region that the source declares smooth.
- D11 — The cabin: two attempts in order. RH4 calls the redistribution within the present component boundaries "a first design attempt, not a promise that it will satisfy the short-deck criterion", and it names a joint revision of component ownership, arch and shared boundary as what follows if that attempt does not suffice. REQ-017 keeps that order and its limits. How far the roof is lengthened and where the sections stand are left to planning, and the result is judged in the views under check 1. FSD's figure of 300 to 400 mm for the rear joint is no requirement of this document.
- D12 — The configurations. RH4 asks for the four combinations and for both crown clearances "in focused geometry checks". It does not say that every combination is run at both clearances. REQ-020 requires each combination, both clearances, a list of what was executed and C279's accepted case among them; the plan chooses the rest. C279's readiness run suggests several minutes of checking for each configuration of the whole shell.
- D13 — Who judges the gate. RH4 asks for a new first-shell decision under the same rubric and for an independent reviewer; it names no judge. As in C279, the Director applies the rubric with its evidence, an independent reviewer forms verdicts of its own (REQ-034), and the gate passes only when all six checks pass and the review has accepted the candidate (REQ-033). RH4's words "identify the next bounded static-exterior increment" and "Choose a specific bounded correction or a smaller demonstration before detailing." are captured as recommendations in the decision record, because DR gives the selection of every following scope to the owner.
- D14 — Who drives the non-car checks. RH4 does not say whether a model or a scripted client runs the small non-car example and the check on the housing. Either serves the purpose, so the plan chooses and the record names the driver (REQ-015). The readiness check is scripted and is no model session (REQ-021).
- D15 — The decisions that the scope needs from the owner, and where each is recorded. One is always needed: the selection of the scope (REQ-001). The others are needed only if they arise: a client or configuration that differs from the authorized setup (REQ-023); an extension of the box (REQ-003); a change of a ceiling or of a budget limit (REQ-027); a wider geometry implementation after a reported missing capability, and Manifold on a demonstrated closed-solid Boolean need (REQ-036); what follows a failed gate or an exhausted box (REQ-035); a mandatory review finding that is closed by decision and not by a change (REQ-034); and a revision of this document when a requirement becomes unmeetable as written. This document records none of them. Three matters are not among them: the four decisions, the model configuration with its cumulative ceiling, and the place of the second copy. RH4 settles them, and the owner's approval of this document confirms them (D04 to D06). C279 also asked the owner about preparing the visual-verification profile in the scope's worktrees. RH4 does not address it, and whether this scope has to ask is left to planning.
- D16 — Acceptance lines that go beyond the words of a source only make a sourced requirement observable; they add no new outcome. Examples are the baseline record and its timing (REQ-004), the refusal of the new contract by the readers of the base revision (REQ-008), the import test of the new check and its control with a small tangent (REQ-009), the named exclusions and the smooth curved control (REQ-011), the list of executed configurations (REQ-020), the record of the client's version before the first launch (REQ-023), the declared second client (REQ-025), and the verification of C279's outputs against its manifest with the regeneration command (REQ-038). They follow the requirements and the practice of C279 and PROTOCOL sections 5 and 8.
- D17 — How RH4's parts map to this document's requirements:

| Source | This document |
| --- | --- |
| RH4 section 1 | REQ-001, REQ-003, REQ-004, REQ-033, REQ-035, REQ-042 |
| RH4 section 2: the four decisions as resolved | REQ-002 |
| RH4 section 2, decision 1, and "Carry the Unreal result accurately" | REQ-030, REQ-031 |
| RH4 section 2, decision 2, and the design targets | REQ-018, REQ-019, REQ-042 |
| RH4 section 2, decision 3 | REQ-005, REQ-008, REQ-026 |
| RH4 section 2, decision 4 | REQ-036 |
| RH4 section 3: the six checks and their consequences | REQ-010, REQ-017, REQ-024, REQ-029, REQ-030, REQ-033 |
| RH4 section 3: host and model; shape intent and mesh approximation | REQ-016, REQ-041; REQ-013 |
| RH4 section 4, A | REQ-007, REQ-041 |
| RH4 section 4, B | REQ-009 |
| RH4 section 4, C | REQ-017 |
| RH4 section 4, D | REQ-010, REQ-011 |
| RH4 section 5, step 1 | REQ-001, REQ-004, REQ-039 |
| RH4 section 5, step 2 | REQ-005, REQ-006, REQ-008, REQ-026 |
| RH4 section 5, step 3 | REQ-009, REQ-012, REQ-013, REQ-015 |
| RH4 section 5, step 4 | REQ-016, REQ-020, REQ-021, REQ-022 |
| RH4 section 5, step 5 | REQ-022, REQ-024, REQ-025, REQ-026 |
| RH4 section 5, step 6 | REQ-029, REQ-030, REQ-032, REQ-034, REQ-040 |
| RH4 section 6 | REQ-005, REQ-006, REQ-009, REQ-011, REQ-013, REQ-014, REQ-015, REQ-019, REQ-024, REQ-029, REQ-032, REQ-033 |
| RH4 section 7: the model allowance | REQ-021, REQ-023 |
| RH4 section 7: the execution budgets; the measures | REQ-027; REQ-028 |
| RH4 section 7: the correction box | REQ-003, REQ-035 |
| RH4 section 8 | REQ-004, REQ-032, REQ-037, REQ-038, REQ-039 |
| RH4 section 9 | REQ-031, REQ-035, REQ-041, REQ-042 |
| RH4 section 10 | REQ-001, REQ-002, REQ-038, REQ-041, REQ-042 |
| The repository's workflow and policies | REQ-001, REQ-034, REQ-039, REQ-040 |

- D18 — Left to implementation planning, within the requirements: the task's identifier, its branches and its directories; the construction of the new rule, its name and its argument form, and whether the surface stays a piecewise bicubic Bézier surface; the method of the outline and evenness measure, its named regions and every value that the scope declares under REQ-006; the method that shows the absence of self-intersection; whether the closure is a join or a declared slot, and how its regions are named; how the cabin's sections are redistributed and, if needed, how the ownership of the components is revised; which combinations are executed at which clearance beyond what REQ-020 requires; the places and names of the records, the tests, the checks and the manifests; the parameters that the prepared components expose; the sessions' instructions, the number of sessions within the ceiling and how the invalid edit and the stale revision arise; who drives the non-car checks; when the stale sentence of STATUS is corrected; what counts as a working day; the directory beside the clone and the directory of the second copy; the number of workers and who reviews, provided that REQ-034 is met; how many pull requests carry the work; and whether one plan or several are made from this document. None of these changes what the owner receives or how success is recognized.
- D19 — This document is a requirements source, not a second ledger. The task's own `REQUIREMENTS.md`, `PLAN.md`, `task.json` and session checkpoints remain the record of progress (PROTOCOL section 3). They may carry these requirements with their IDs, and they cite this document by its identifier, revision and SHA-256.
- D20 — What follows needs its own approval. A pass leads to the next bounded increment of the static exterior, and a fail leads to a correction or a smaller demonstration. Each is selected by the owner and receives its own requirements. A report of a missing capability that makes a requirement here unmeetable as written leads to a revision of this document, which returns it to draft for the owner's review.
- D21 — The relation to the previous document. TRD-20261201-B433CF40 stays the approved requirements of C279 and is not revised. C279's audit found its requirement on smooth transitions not met in substance, because no check covered the closing ends; REQ-010 and REQ-011 take that up for the corrected shell. This document stands on its own for the correction: where it retains a criterion of C279, it names the criterion and its source.
- D22 — STATUS and the plan tracker. RH4 asks that the stale sentence of STATUS be corrected "during ordinary summary maintenance". REQ-039 leaves the moment to the plan and makes the correction no prerequisite of other work. The retirement of C279's plan tracker is the owner's own invocation and lies outside this scope (REQ-042).

## Open questions

None.

## Not yet specified

None.

## Assumptions

- Accepted: In RH4, "The local OntoKin development agent" is a session that works in local mode in the owner's persistent clone. Basis: the repository's two execution modes (AG) and RH4's words "the current local workflow".
- Accepted: In RH4, "the local recommendation" is LR3, and the statement "that the defects come from the tooling" is LR3's sentence about the fault in OntoKin's tooling. Basis: the sentences of LR3 that are reproduced above, among them the move of the rear joint by 300–400 mm and the box of two to three working days, are the ones that RH4's four amendments address.
- Accepted: In RH4, "the existing public tools" and "public `instantiate` calls" are the operations of `ontokin.author/0.2` through its MCP adapter. Basis: SP; R279 uses the same words for what C279's sessions used.
- Accepted: In RH4, the "running web glTF viewer" is the repository's offline Three.js viewer, loaded in a browser. Basis: R279 — "The shell was also loaded in the offline viewer `examples/visual/viewer.html`"
- Accepted: In RH4, "C278's Unreal 5.8.4 route" is the Interchange import with the declared conversion and the identity lookup that C278 recorded. Basis: ST's entry for C278 and R279's account of the import.
- Accepted: In RH4, "the unchanged non-car instrument housing" is `examples/authoring/instrument-housing`. Basis: R279, "The non-car check".
- Accepted: In RH4, "The earlier overshoot case." is C277's curved panel, whose surface reaches 494.0 mm against a highest knot of 480 mm. Basis: PG section 11. The first form of C279's body section, in BS, shows the same kind of overshoot.
- Accepted: In RH4, "The six older parametric specimens and 103-part assembly." are the six examples of BI. Basis: BS — "All six existing parametric examples, the 103-part assembly among them"
- Accepted: In RH4, the C279 sources that select `bounded` are `examples/authoring/body-section/main.ok` and `examples/authoring/compact-car-shell/main.ok`, with the accepted revisions of C279's shell that derive from the second. Basis: G, a text search of the example sources.
- Accepted: In RH4, "both previously observed interpolation failures" are the flattening by the factor that is common to a whole section and the normal discontinuity from limiting each control point on its own. Basis: RH4's part A names these two as the problems that the new option must solve together. The overshoot is covered separately, by the baseline of step 1 and by the envelope line of REQ-007.
- Accepted: In RH4, "the existing reporting structure" is the set of records of C279. Basis: the eight deliverables of RH4's section 8 correspond to C279's records.
- Accepted: In RH4, "the established order" is Blender first, the web second and Unreal third. Basis: DR — "judged in Blender first, a web glTF viewer second and Unreal third"
- Accepted: In RH4, "the existing authorized configuration" is the one of OD279's first item, which RH4's section 7 restates. Basis: OD279; MS.
