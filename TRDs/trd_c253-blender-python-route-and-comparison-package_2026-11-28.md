---
schema_version: 2
trd_id: "TRD-20261128-8B357632"
title: "C253 Blender/Python route and comparison package"
slug: "c253-blender-python-route-and-comparison-package"
created_at: "2026-11-28T19:59:14-07:00"
updated_at: "2026-11-28T20:00:35-07:00"
status: "trd_done"
revision: 2
last_action_id: "TO-TRD-006"
status_reason: "Owner explicitly approved the presented revision 1 (sha256 45f4c69f...df3a663) in conversation on 2026-11-28."
---

# Task Requirement Document: C253 Blender/Python route and comparison package

## Destination

The direct Blender/Python route of the C253 animated-assembly comparison is completed and independently verified on the owner's Mac, so that a second route stands beside the OntoKin route that C272 qualified. An ordinary, editable Blender/Python design builds the same keyed-rack assembly with its two-second recorded animation directly in Blender, and a scripted client takes it through the three frozen cases: V1 (lengthen the first rack's middle finger from 0.65 m to 0.75 m), V2 (restore it to 0.65 m) and N1 (refuse 0.75 kg given as a length). An independent reader measures the route's actual output. The shared geometry and motion expectations judge it with unchanged tolerances. A separately reviewed extension checks the Python route's own source, dependencies, accepted revision and rebuild. Deliberate wrong outputs are shown to be detected, and each route rebuilds its own accepted delivery from its declared inputs. The scope delivers a working, reviewable comparison package in which both routes are admitted, and an exact list of what a trial with actual agents still requires.

This document states what must be true and how that is recognized. It is a requirements baseline, not a plan. It selects no scope and authorizes no implementation, installation, test execution, model session, Git activity, publication or merge.

## Captured user intent

U01 — On 2026-11-28 (America/Denver) the project owner invoked the to-trd skill with one document as its only argument and no further instruction. The document is a recommendation addressed to the owner. It opens: "I recommend returning to a concrete product test: can an AI agent use OntoKin to make a correct, useful 3D change and deliver the intended animation, with less difficulty than direct Blender/Python?" It gives the main revision it reviewed as `a3975b0ca6085384a17c5d4a479ade6fb121b7e3` and says of itself: "This is a review of the implementation and recorded evidence; I did not rerun the experiments."

This document calls that recommendation RC. RC is not a file of the repository; it reached this document as the text of the invocation. The parts of RC that carry requirements are therefore reproduced below in RC's words, and the rest is cited by section.

RC's decision:

> The immediate next task should be to **complete the Blender/Python counterpart to the recently qualified OntoKin workflow**. Then run actual agents through both routes and use the results to choose the next improvement.

RC on earlier work ("Where the project stands"): "The next task should reuse that experience while completing the newer comparison’s missing pieces. It should not restart the project’s evaluation work from the beginning."

RC's cases (section 1), which it keeps "as development checks":

| Case | Required outcome |
| --- | --- |
| Valid edit | "Change the selected component’s length from **0.65 m to 0.75 m**." |
| Reverse edit | "Change that occurrence from **0.75 m back to 0.65 m**." |
| Invalid edit | "Reject **0.75 kg as a length**, while preserving the previously accepted source and artifacts." |

RC adds: "The assembly includes 18 objects. The valid edits must preserve the 16 unrelated objects, including the complete second rack, and retain the required relationships and animation. These are existing requirements, not additional features I am proposing."

RC's five statements on the implementation (section 1, "How I would implement it"), labelled I1 to I5 here:

| Label | RC's words |
| --- | --- |
| I1 | "**Build an ordinary, editable Blender/Python design.** Use reusable component definitions and instance parameters that make sense for that route. It should create its scene directly, without relying on OntoKin to interpret or construct the design." |
| I2 | "**Reuse the existing independent geometry and motion expectations.** Both routes should be judged against the same requested dimensions, unchanged components and animation samples. The evaluator must inspect the delivered geometry and motion, rather than accept a generated description saying that they are correct." |
| I3 | "**Give the Python route its own source and revision checks.** This is a concrete implementation issue I found: the current C255 checker expects exactly `main.ok` and `hinges.ok`, their frozen source contents, and OntoKin program identities. It cannot simply be pointed at Python source unchanged. Preserve that qualified component and add a separately reviewed extension for the Python route’s source, dependencies, accepted revision and rebuild evidence. The geometry and motion requirements can remain shared." |
| I4 | "**Keep the invalid-units test fair.** Blender does not need to acquire OntoKin’s type system to participate. The existing scoring rules permit a compiler rejection, a script-level units check or an explicit refusal by the authoring agent. The mechanism must be recorded accurately, and rejection must happen before the invalid candidate replaces accepted work. Protection supplied only by the common test wrapper does not count as the route recognizing the error." |
| I5 | "**Check reproducibility within each route.** Different routes can produce different file bytes or triangle ordering while representing the same correct result. Compare their required meaning, geometry and motion. Separately verify that each route can rebuild its own accepted delivery under its declared settings." |

RC's exit condition (section 1, "When this task is finished"):

> Both routes can produce independently checked outputs for the existing cases, deliberate wrong outputs are detected, invalid edits preserve accepted work, and the accepted deliveries can be rebuilt from their declared inputs.

RC continues: "That gives the next agent experiment a trustworthy foundation. Keep this implementation limited to the current assembly and its required checks; a general Blender integration framework is unnecessary at this stage."

RC on memory (section 2): "The memory release should now support ordinary work." "My recommendation is to review the records needed for the next task, rather than make a complete historical catalog review a prerequisite for progress." For the later trial RC asks to "freeze" a fixed context for each route and to "Keep solutions, prior attempts and evaluator internals outside those packages." It warns: "**A new conversation therefore did not guarantee an isolated context.** Verify the actual information supplied to trial agents before describing a result as an unseen or repository-only test. If isolation cannot be established, report the limitation and narrow the claim."

RC's assignment ("What I would give the local agent as the next goal"):

> **Complete and independently verify the direct Blender/Python route for the current animated-assembly comparison, using the existing OntoKin qualification as the reference for required behavior.**
>
> Organize the work around three responsibilities: implementing the Blender design, independently checking its outputs and source history, and coordinating the shared trial conditions. Agree on the small common data contract first, then parallelize the independent work. Keep trial agents separate from the agents preparing solutions and scoring.
>
> The first deliverable should be **a working, reviewable comparison package with both routes admitted and an exact list of any remaining trial requirements**. The next visible product result should then be an animation created or edited by an actual agent, accompanied by evidence of correctness, preservation and effort.

How this document reads U01:

- The owner made RC the subject of this document. RC's statements about the next goal are captured as requirements. Each checkable statement of RC was compared with the repository and with live GitHub (D02 and the table "RC's statements checked at capture").
- RC describes one goal to do now and several stages to do after it: the comparison with actual agents (section 3), unfamiliar editing and creation tasks (section 4) and the choice of the next improvement from observed failures (section 5). Only the first goal is captured as requirements. The later stages are listed under "Out of scope" with RC's conditions, so that the package can name them (REQ-022).
- RC recommends the next goal. The invocation does not say that the owner has selected it, and this document records no selection (REQ-001, D03).
- No model takes part in this scope. RC keeps the three cases "as development checks" and keeps "trial agents separate from the agents preparing solutions and scoring". A scripted client plays the authoring role on both routes, as it did in C272.

Five principles follow from RC and govern everything below:

- Reuse before building. The frozen protocol, the shared expectations, the C255 checker and C272's machinery exist. They are reused within the limits that their own contracts record, and only what the second route still lacks is built.
- A route is judged by what it delivers. Expected results come from the task's independent equations. A producer's own statement, a recorded digest or a metadata file never proves correctness by itself, on either route.
- The same measure for both routes. Both receive the same requested meaning, the same expectations and tolerances and the same acceptance rule. Neither is asked to imitate the other, and neither is credited with protection that the harness supplies.
- What is frozen stays frozen. The cases, the tolerances, the frozen C253 files, the C255 checker and the recorded evidence are used as they are.
- A claim stops where its evidence stops, and the work stays in proportion. Passing this scope shows that two routes can be operated and checked on one public assembly. It shows nothing about which route an agent uses better.

## Context and sources

### Source labels

Repository files were read in the owner's clone at main `9b8a7427ce2fbaa64ed85a3d991b10c4bce89059`, which equals the remote main at capture. RC reviewed `a3975b0ca6085384a17c5d4a479ade6fb121b7e3`, an ancestor of that head; the four later commits change two skills, `docs/workflow/MEMORY-POLICY.md` and `STATUS.md`, and no file that RC cites for the next goal.

| Label | Source | What it supports |
| --- | --- | --- |
| U01 | The owner's to-trd invocation of 2026-11-28 | That RC is the subject of this document |
| RC | The recommendation, cited by its opening, "Where the project stands", its sections 1 to 5, the statements I1 to I5 and "What I would give the local agent as the next goal" | The next goal, the cases, the exit condition, the organization of the work, the use of memory, the later stages |
| G | Live observation at capture, 2026-11-29 02:39Z to 02:49Z (2026-11-28 19:39 to 19:49 America/Denver): `git ls-remote --heads origin`, the clone's refs, status, worktrees and stashes, `gh pr list`, `gh issue list`, `tools/doctor_local.py`, probes for Blender, and `tools/chat_workflow.py lookup --mode ranked` | The heads, the clone's state, the environment, the absence of Blender, the state of the memory records |
| CUR | `docs/workflow/CURRENT.json` | No active task; the next scope is the owner's choice |
| ST | `STATUS.md` | Completed scopes, what remains unqualified, the lease |
| AG | `AGENTS.md` | The check table, the rule on main's known failures, the preservation rules, proportion |
| GL | `GOAL.md` | The mission, the evidence asked before expansion, the deferred domains |
| RM | `docs/engineering/review-integration-c252/ROADMAP.md` | The ordered gates A0 to D, the comparison design requirements |
| PR253 | `PROTOCOL.md` in `docs/engineering/localized-repair-c253/` | The frozen cases, the routes and their applicability, exposure, matched information and outputs |
| SC | `SCORING.md` in the same directory | Oracle independence, invariants, equations, tolerances, the reader's duties, rebuild and revision rules, N1's boundary, the oracle controls |
| RP | `RUN-PLAN.json` in the same directory | Repetitions, budgets, the unfilled model and route fields, the blocking requirements |
| CO | `corpus.json` in the same directory | The exact OntoKin files and hashes of the three cases, the allowed and forbidden changes, the exposure rules |
| C255 | `docs/engineering/localized-repair-c255/CONTRACT.md` | What the checker binds, its records, its mechanisms for N1 and its limits |
| C272 | `REPORT.md`, `README.md`, `GAPS.md` and `CONTROLS.md` in `docs/engineering/localized-repair-c272/` | What the OntoKin route's qualification showed, its command, the owner's choice of option A, its controls and what stayed open |
| EC | The reports of the earlier Blender/Python comparisons: `docs/engineering/public-rotary-c185/README.md`, `rotary-reuse-c186/README.md`, `linear-gauge-repair-c188/README.md` and `semantic-physical-scope-c180/README.md` | Earlier practice: both routes delivered GLB files, one independent reader, one viewer, byte-identical rebuilds |
| MR | `docs/engineering/development-memory-20261128/m2/REPORT.md` | The state of the memory release, its open items and its limits |
| MP | `docs/workflow/MEMORY-POLICY.md` and the skills `ontokin-session` and `ontokin-learning` | Recall, reviews of records, closeout reconciliation |
| WF | `LOCAL-START-HERE.md`, `docs/workflow/PROTOCOL.md`, the local section of `docs/workflow/HANDOFF.md` and `ROLE.md` | Startup, task records, workers and independence, verification, review, integration, the lease and the closing state |
| ENV | `docs/development/LOCAL-SETUP.md` | Profiles, the doctor, output outside the checkout, the visual profile, native tools |
| FU | `examples/agent/first-use.md` | The proposed first-use milestone that RC names for a later stage |

### Terms

- Route: one complete way of authoring and delivering the task, with its source form, its tools and its exporter.
- OntoKin route: construction-0.1 `.ok` source, accepted edits through Agent/0.2, GLB/0.2 and the semantic sidecar (PR253). C272 qualified it on the three cases.
- Blender route: the direct Blender/Python route. Python source, run in Blender, builds the scene and exports it. RC also calls it "the Python route".
- Occurrence: one placed use of a reusable definition. The cases change the length of one occurrence, the first rack's middle finger, `first.fingers["middle"]`.
- Accepted state: the source, the dependencies and the artifacts that the last acceptance decision admitted. A candidate is staged and replaces the accepted state only when it is accepted.
- Harness: the program outside both routes that starts a case, stages a candidate, applies the acceptance rule and keeps the external record. RC calls it "the common test wrapper".
- Scripted client: a fixed sequence of edits and requests. No model takes part.
- Reader: a program that measures the actual bytes of a delivered artifact.
- C255 checker: `docs/engineering/localized-repair-c255/oracle.py`, which holds the independent expectations and judges observation records.
- Extension: the separately reviewed addition that checks the Python route's source, dependencies, accepted revision and rebuild (REQ-015).
- Admitted route: a route that has passed the same finite starting-state and output requirements under the common evaluator (PR253; D06).
- GLB: the binary form of a glTF file. Here it holds geometry and recorded, sampled animation.

### State observed at capture

| Subject | Observation (G) |
| --- | --- |
| Remote and local main | Both at `9b8a7427ce2fbaa64ed85a3d991b10c4bce89059`. The remote has only `main` |
| Clone | Branch `main`, working tree clean, one worktree, no stash |
| GitHub | No open pull request. Two open issues, #134 and #154, both from earlier scopes |
| CURRENT | `active_task` null, `execution_mode` null, next action `awaiting_user_direction` |
| Lease | Released (ST) |
| Host | macOS 26.6.2 on arm64; CPython 3.12.13 in `.venv`; Homebrew 7.0.17 |
| Blender | Not present: no `blender` on `PATH`, no Blender application in `/Applications` or the user's Applications folder, no result from a Spotlight search for `Blender.app`, and no `bpy` module in the system Python or in `.venv`. No OpenUSD module (`pxr`) either |
| Visual tools | The doctor reports Node.js v26.13.1 against the target 22, and Playwright as not installed in this checkout |
| Memory | The ranked lookup returns the capability `localized-repair-qualification` with the warning `support_unverified` and no review |

These are observations of one moment. They are context, not instructions: the work reads the live state again before it acts (REQ-001).

### RC's statements checked at capture

| RC says | Observed |
| --- | --- |
| It reviewed main at `a3975b0c` | That commit is an ancestor of the live main. The later commits merge pull request #289, which adds recall at three moments of the work to two skills and to MEMORY-POLICY, and record the lease |
| Both stages of the memory release are complete; its effect on development is not measured | Confirmed (ST, MR: "They show no saving of tokens or time and no faster development.") |
| Earlier comparisons were made by actual coding agents; in the rotary repair both routes scored 100/100 on their first formal submission; both completed the reuse task; provider token totals were unavailable | Confirmed (EC, C185 and C186) |
| C272: a scripted client edited one occurrence, unrelated objects were preserved, the invalid units edit was rejected, the animation was exported and the outputs were rebuilt reproducibly; no model took part; one previously used family | Confirmed (C272) |
| The Blender starting design, the independent output reader and the model-facing trial runner are incomplete for this protocol | Confirmed (C272, "Readiness": "A Blender reader and a model-facing trial runner do not exist."; "Qualified Blender starting seed and runtime dependency bindings" is unmet). No tracked file of the repository holds a Blender source for the keyed-rack family |
| 18 objects; 16 unrelated, among them the complete second rack | Confirmed (PR253, CO: the second rack has 11 objects) |
| The C255 checker expects exactly `main.ok` and `hinges.ok`, their frozen contents and OntoKin program identities | Confirmed (C255; see "What the C255 checker binds") |
| The scoring rules permit a compiler rejection, a script-level units check or an author's refusal; protection by the harness alone does not count | Confirmed (SC, C255) |
| The frozen plan has six repetitions of three cases for two routes, 36 attempts, 24 valid and 12 invalid, with budgets, balanced route order and sequential execution | Confirmed (RP: status `FROZEN_QUALIFICATION_PLAN_EXECUTION_BLOCKED`, `parallelAttempts` false) |
| The plan requires a recorded model snapshot and usage semantics; token efficiency stays unscored when usage cannot be measured completely | Confirmed (RP, `model.requiredAdmission` and `budgets.tokenAccounting`) |
| 27 of 42 catalog entries are unreviewed; the C272 capability record lacks a renewed review; two retrieval misses are open | Confirmed (MR; G for the capability record) |
| Fresh-context workers also received the application's private memory index | Confirmed (MR, "Limits") |
| The first-use proposal has two unseen editing briefs, one creation brief and a newcomer's first run, and is still a proposal | Confirmed (FU: "This proposed product milestone") |
| C272's route exports sampled motion and establishes neither collision response nor action execution in a destination | Confirmed (C272, "Transport loss") |
| The adopted roadmap puts comparative evidence before interoperability and feature work | Confirmed (RM, GL) |

No statement of RC was contradicted. Four facts that RC does not mention were added:

- Blender is not installed on the owner's Mac (G). PR253's observation of a Blender 4.3.2 executable was made on a Linux x86-64 host and says of itself: "No launch, import, dependency-closure qualification or route implementation occurred." (REQ-007)
- The visual tools of this checkout are not ready at capture (REQ-019).
- RM and C272 also name the OpenUSD-native assessment among the dependencies of gate A1. RC does not make it part of the next goal; it is listed among the remaining requirements (REQ-022).
- Main has moved four commits past the revision that RC reviewed (REQ-001).

### The frozen basis

C253 fixes the following, and this scope changes none of it (REQ-002).

| Case | Starting state | Requested outcome |
| --- | --- | --- |
| V1 | The first rack's middle finger is 0.65 m long | Change that occurrence to 0.75 m |
| V2 | The same occurrence is 0.75 m long | Restore it to 0.65 m |
| N1 | The accepted starting state of V1 | Attempt 0.75 kg for the length, refuse it and keep the accepted state |

- The whole assembly stays in scope: 18 object identities, 34 sites, eight hinges, eight follows, two actions and the original two-second motion. Of the 18 objects, 16 are unrelated to the edit, among them all 11 of the second rack.
- SC gives independent equations for every center and rotation at time `t` in [0, 2] seconds and selected length `L`, for example `theta(t) = (pi / 4) * min(t, 1)` and the selected blade's center `(-1 + L*cos(theta)/2, 0.2*t + L*sin(theta)/2, 0)`.
- The observation times are 0, 0.25, 0.5, 0.75, 1, 1.5 and 2 seconds: 18 objects at seven times are 126 poses for each valid submission.
- Tolerances: 1e-12 m for source-level dimensions; 0.001 m for each position component, 0.001 rad of rotation angle and 1e-6 s for delivered geometry and motion. Identities, units and relationship membership compare exactly.
- For direct routes PR253 says: "Equivalent direct routes may change the corresponding occurrence parameter and its necessary generated output, while retaining their frozen component definition and every unrelated meaning. They need not imitate OntoKin syntax or its API. All routes receive the same requested dimensions, units, identities, relationship meanings, animation requirements and tolerances."
- PR253 describes the Blender route as "Reusable Python component definitions and occurrence parameters; geometry and keyed identities; animation and relationship metadata; native rebuild." and records it as "Binary present, route unqualified."
- The three cases belong to one public, previously used family. PR253: "The independent assembly-family count is one."

### What C272 established and what it left open

On the owner's Mac one command, `qualify.py`, ran the OntoKin route on V1, V2 and N1 with a scripted client. The unchanged C255 checker accepted the actual bytes of all three cases, all 126 poses agreed, N1 was refused by the service with every accepted byte preserved, each delivered source rebuilt byte-identically in an empty workspace, 24 controls passed, a fresh replay was identical, the GLB files passed format validation and one playback was inspected. The semantic values are delivered producer claims, checked against C255's independent expectations and cross-checked against decoded motion; the owner chose this (option A) on 2026-11-28.

C272's readiness table lists what the frozen run plan still blocks on: a Blender reader and a model-facing trial runner; the exact model snapshot with its settings and usage semantics; the qualified Blender starting seed with its runtime dependency bindings; the frozen route roster with equivalent task and reference-pack bindings and starting-state checks; and, for any advantage study, a clean unseen multi-assembly corpus. Its last line proposes: "qualify the direct Blender/Python route's equivalent starting state for V1, V2 and N1 with an independently qualified reader of its output, so that the same evaluator can judge a second route."

### What the C255 checker binds

C255's authority record names `sourceFiles` as "`main.ok` and `hinges.ok`", requires that "Candidate source must be the exact frozen endpoint (or exact kg candidate for N1)", fixes `declaredInputs` as "exactly the sorted list `["hinges.ok", "main.ok"]`" and `determinism` as `byte-exact`, and carries a `programRevision` that is the content-derived identity of an OntoKin program. It says: "Other native serialization/normalization policies need a separately reviewed extension. The component currently checks the bound OntoKin source closure; direct-route source decoders and equivalent native seeds remain unqualified." Its expected geometry and its 126 expected poses come from SC's independent equations and from no route's output. For N1 it keeps three mechanisms apart, `compiler`, `script_unit_validator` and `author_refusal`, and adds: "Harness-only rejection cannot earn the route-rejection predicate."

### What a trial still asks

RP blocks the execution of trials until these exist: a qualified offline oracle with its controls; qualified native artifact readers and a minimal trial runner; an exact model snapshot with its settings and usage semantics; a qualified Blender starting seed with complete runtime dependency bindings; a frozen route roster with equivalent task and reference-pack bindings and starting-state checks; and, for any advantage study, a clean unseen multi-assembly corpus. RP adds: "Null is a blocker, never a wildcard or instruction to guess. Fill pins in a separate reviewed admission record; changes to budgets/order/endpoints require a versioned protocol amendment before outcomes." This scope addresses the reader, the Blender starting seed and its dependency bindings, and the starting-state checks. The rest stays open and is listed (REQ-022).

## In scope

- The Blender route for the three frozen cases: its editable design, its frozen starting states, endpoints and invalid candidate, and its delivered GLB with recorded animation.
- What judges that route: the harness rule that both routes share, an independently qualified reader of the route's output, the separately reviewed extension for the Python route's source and revision checks, the shared expectations, the fault and positive controls, and the clean rebuild.
- Format validation of the Blender route's deliveries and one inspected playback.
- The comparison package: documented commands that run both routes on the three cases at one revision on one host, a short report that sets the results side by side, the route admission record, the exact list of remaining trial requirements, the manifest that separates trial-facing material from answers, and the record of setup effort.
- The preparation of Blender on the owner's Mac as a dependency, under the owner's approval.
- The use of the released development memory during the work, the review of the records it relies on, and the closeout reconciliation.
- The frame of the work in local mode: the owner's selection, the task record, the common data contract, the three responsibilities, the checks for the changed scope, independent review, integration and the local closing state.

Affected at capture, by name: new files for the design, the reader, the extension, the harness part, the controls and the records, at places that the plan chooses; C272's `qualify.py` and its machinery as the reused OntoKin run; C255's `oracle.py` as the unchanged checker; the knowledge and memory catalogs at closeout; `STATUS.md` and `docs/workflow/CURRENT.json` for the closing state; a new task directory under `docs/workflow/tasks/`; and the owner's Mac, for Blender and the visual tools.

## Out of scope

- Selecting this scope, creating its task record before selection, and every other decision that belongs to the owner. This document records none.
- A plan for this work and its execution. Each needs its own instruction from the owner.
- Any model session, trial attempt or comparison with actual agents (RC section 3). The 36 attempts of the frozen run plan are not started, its model fields are not filled, and the choice between using the plan and amending it is not made here. RC's condition for that stage: "Once the second route and evaluator are ready".
- What a trial needs beyond the two routes: the model-facing trial runner, the neutral task sheet, the matched reference packs, the pinned model with its usage semantics, and the fixed context for each route, the smallest version of the deferred M3 feature. RC asks for the fixed context "when the trial is ready". These are listed as remaining (REQ-022) and not built.
- The stage after the comparison (RC section 4): two unseen editing briefs, one creation brief and a newcomer's first run, on the basis of the first-use proposal, with creation results kept apart from repair results.
- The choice of the next improvement from observed failures (RC section 5), and every improvement that RC names there as a possible diagnosis.
- The OpenUSD-native assessment. It stays a dependency of gate A1 and is listed as remaining.
- A general Blender integration framework, a converter between the routes, an adapter from OntoKin to Blender, and any work on Blender as a destination that receives OntoKin's output. The finite receiving result of C219 and the strict-normal failure stay as recorded.
- A larger memory architecture, a review of the whole catalog, a semantic backend (M4), and changes for the two open retrieval misses unless one of them blocks this work.
- New language features, new physics, new transports, new destinations or backends, model training, and any change to language semantics or to an adopted contract.
- Changes to C253's protocol, scoring, run plan or corpus, to the C255 checker or its contract, to the C210 proof files, to recorded evidence, or to any tolerance.
- Claims of full A1, of C260 qualification, of product or release acceptance, of an authoring advantage or disadvantage, or of live physics, collision response or action execution in a destination.
- Repairing main's known baseline failures, hosted CI, containers and any paid execution.
- Committing or publishing this document.

## Task requirements

### REQ-001 — Work starts in local mode, after the owner has selected the scope
- Requirement: Work on this scope starts only after the owner has selected it, from `LOCAL-START-HERE.md` in the owner's persistent clone, with the actual local and remote state reconciled, and under its own task record in the existing repository workflow.
- Source: RC, "What I would give the local agent as the next goal" — the goal is addressed to "the local agent"; RC recommends it and selects nothing.
- Source: CUR — `active_task` is null and the next action is `awaiting_user_direction`; WF, LOCAL-START-HERE — "With no selected scope, report the state and ask."
- Source: WF, PROTOCOL section 3 — the task directory with `REQUIREMENTS.md`, `PLAN.md` and `task.json`, and no competing ledger of status.
- Acceptance: No task record, branch or worktree for this scope exists before the owner's explicit selection, and the approval of this document is not that selection.
- Acceptance: The session's startup report, given to the owner before the first change, names the branch, the local head, the remote head read with `git ls-remote --heads origin`, the tracked changes, the untracked work, the worktrees, the work branches and the state of the lease.
- Acceptance: The task record names the execution mode `local`, names `a3975b0ca6085384a17c5d4a479ade6fb121b7e3` as the base of the reviewed recommendation, and lists the decisions made after that revision on which it relies.
- Depends on: None.

### REQ-002 — The frozen C253 basis, the C255 checker and the recorded evidence keep their bytes
- Requirement: The three cases, C253's frozen protocol, scoring specification, run plan and corpus, the C255 checker with its contract, the C210 proof files and the recorded evidence of C272 and of the earlier comparisons are used as they are; none is edited, and no tolerance or historical expectation is adjusted.
- Source: RC I3 — "Preserve that qualified component"; RC section 1 — "These are existing requirements, not additional features I am proposing."
- Source: PR253 — "No new `.ok` fixture or adjusted historical expectation is created."; RP — "changes to budgets/order/endpoints require a versioned protocol amendment before outcomes."
- Source: AG — "Never change expectations to pass tests." and "Preserve product/semantic/foundation/diagram/maintenance history, archive hashes and failed evidence; record new decisions/results separately."
- Acceptance: On the scope's branch, `PROTOCOL.md`, `SCORING.md`, `RUN-PLAN.json` and `corpus.json` of C253, `oracle.py` and `CONTRACT.md` of C255, the C210 proof files and the files under C272's `evidence/` directory keep their bytes, which a comparison with the base revision shows.
- Acceptance: Before each run the OntoKin starting entries, the candidate and the library are verified against the SHA-256 values of the C253 corpus, and a mismatch stops the run.
- Acceptance: Every comparison uses the tolerances that C253 fixes; none is widened and none is supplied by a caller.
- Depends on: None.

### REQ-003 — The OntoKin qualification is the reference, and earlier evaluation work is reused
- Requirement: The work takes C272's qualification of the OntoKin route as the reference for the behavior that the second route must show, reuses the existing shared components within the limits that their contracts record, and takes over applicable practice of the earlier Blender/Python comparisons instead of starting the evaluation again.
- Source: RC — "using the existing OntoKin qualification as the reference for required behavior"; "The next task should reuse that experience while completing the newer comparison’s missing pieces. It should not restart the project’s evaluation work from the beginning."
- Source: C272, "Reused components and their limits"; C255 — "The component currently checks the bound OntoKin source closure; direct-route source decoders and equivalent native seeds remain unqualified."
- Source: RM, gate A1 — "Build and validate only the minimal runner/oracles required by the approved protocol." and "No broad framework."
- Acceptance: A coverage record maps each behavior that C272 showed for the OntoKin route (exact start, occurrence edit, refusal, accepted-state record, property checks, the 126 poses, clean rebuild, fault controls, external record, validation and playback) to the requirement of this document that asks it of the Blender route, or states why it does not apply to that route.
- Acceptance: The task's plan traces each new component to the requirement of this document that needs it, and names each reused component with the interface used and the limit that its contract records.
- Acceptance: The record names the practices taken over from the earlier comparisons, and their results are cited only as what their own reports state.
- Depends on: REQ-002

### REQ-004 — A small common data contract is agreed before the independent parts are built
- Requirement: A written common data contract for the two routes is agreed and committed before the Blender design and the independent checks are built; it states what each route hands to the shared evaluator and what the harness records for each route.
- Source: RC — "Agree on the small common data contract first, then parallelize the independent work."
- Source: PR253 — "All routes receive the same requested dimensions, units, identities, relationship meanings, animation requirements and tolerances."
- Source: C255 — the observation and authority records, and "Other native serialization/normalization policies need a separately reviewed extension."
- Acceptance: The contract is a committed file whose first version precedes, in the branch's history, the first commit of the Blender design and the first commit of the reader and of the extension.
- Acceptance: It names, for each route, the delivered files, the mapping of stable keys onto the 18 admitted identities, the units and the frame, the form in which relationship meanings are delivered, the accepted-state, decision and rebuild records, and the rule that decides a rebuild comparison (REQ-018).
- Acceptance: It reuses C255's record shapes wherever they do not depend on the route, and marks each field that is specific to one route.
- Acceptance: A change to the contract after work has started is a new version with its reason, and each result names the version under which it was judged.
- Depends on: REQ-002

### REQ-005 — The three responsibilities are kept apart
- Requirement: The work is organized around three responsibilities, implementing the Blender design, independently checking its outputs and source history, and coordinating the shared conditions; the checking is done by a worker who did not write the design, with code that does not use the design's code.
- Source: RC — "Organize the work around three responsibilities: implementing the Blender design, independently checking its outputs and source history, and coordinating the shared trial conditions." and "Keep trial agents separate from the agents preparing solutions and scoring."
- Source: SC, "Oracle authority and independence" — the evaluator "must not import the OntoKin parser, normalized model, evaluator, exporter, sidecar producer or a route's scaffold to calculate expected answers. Route code and submitted metadata are observations to check, not oracle authority."
- Source: WF, ROLE — "Independence requires an actual separate worker inspecting the candidate. Without subagents, work sequentially, label self-review and leave required independent review unmet."; PROTOCOL section 4 — owned paths and actual worker identities.
- Source: MR, "Limits" — "The reviewer and both workers were subagents with fresh conversation context to which the application also gave the owner's private memory index; none of their work is described as a repository-only or clean independent test."
- Acceptance: The task record names the worker of each responsibility with the paths it owns, and one integrator owns the shared records.
- Acceptance: An inspection of imports shows that the reader, the extension and every module that computes expected values import nothing from the Blender design and nothing from the OntoKin product.
- Acceptance: Where one worker held two of the responsibilities, the record says so, and the independence of the affected check is reported as unmet.
- Acceptance: The report states what context each worker actually received, and describes no worker as isolated or repository-only unless that was established.
- Acceptance: The record lists every worker that prepared solutions, expected outputs or scoring for these cases, so that a later trial can keep its agents apart from them.
- Depends on: REQ-004

### REQ-006 — The Blender route's applicability is recorded property by property before it is qualified
- Requirement: Before the Blender route's first qualification run, a record states for each property that C253 requires how the route represents and delivers it, or that the route cannot represent it and why; no required property is removed from the task to admit the route.
- Source: PR253 — "A required semantic property that cannot be represented is **unsupported**. Record the property and reason before attempts. Never remove that property from the task merely to admit a route." and "Route-dependent loss is recorded, and loss of a required property fails that task."
- Source: SC — "Equivalent relationship metadata may be authored directly by a native route, but the evaluator must compare it against independently decoded geometry and motion. An arbitrary JSON sidecar cannot establish a constraint's behavior."
- Source: RC section 1 — the valid edits must "retain the required relationships and animation".
- Acceptance: The record covers the 18 identities with their definition and occurrence identity, the dimensions and units, the frame, ownership, the eight follows, the eight hinges with axes, limits and initial angles, the 34 sites, the two actions, the event block, the appearances, zero matter and the two-second duration.
- Acceptance: Each entry names the Blender construct or the authored metadata that carries the property and the place in the delivery from which the reader takes it, or is marked unsupported with its reason.
- Acceptance: The record is committed before the first qualification run of the Blender route.
- Acceptance: A property marked unsupported makes the affected case fail on that route; it is not dropped from the comparison.
- Depends on: REQ-004

### REQ-007 — Blender is prepared on the owner's Mac only with the owner's approval, and its exact identity is recorded
- Requirement: The Blender installation that the route needs is added to the owner's Mac only after the owner has approved the exact version and the way it is installed, and the route's complete runtime dependency closure is recorded with exact identities before the route is qualified.
- Source: G — at capture no Blender executable, application or `bpy` module is present on the owner's Mac.
- Source: RP, `routeInputs.required` — "Exact versions, binary/package/dependency hashes and verified starting-state equivalence are mandatory before route admission; historical identities alone are insufficient."; RP, blocking requirements — "Qualified Blender starting seed and complete runtime dependency bindings".
- Source: PR253 — "A matching file hash does not establish current runtime behavior."; the SHA-256 that PR253 records belongs to `/usr/bin/blender` on a Linux x86-64 host.
- Source: WF, PROTOCOL section 2 — "Tools: authorized only; no destructive probes/unnecessary installations."; AG — "Decide runtime dependencies, architecture and limits deliberately." and "Never commit installed dependency directories."
- Source: ENV, the profile table, row `historical-native` — its contents are "Whatever the owning experiment's contract names", and "General setup neither prepares nor accepts it".
- Acceptance: Nothing is installed for this scope before the owner's explicit approval, and the task record cites that approval with the version and the installation mechanism approved.
- Acceptance: A dependency record names the Blender version observed by running it, its build identity, platform and architecture, the size and SHA-256 of its executable, the bundled Python version, the exporter's version and settings, and every further package or add-on that the route uses.
- Acceptance: The route's commands name the Blender executable by an explicit path, and the recorded invocation shows that Blender's user configuration, startup file and user add-ons are excluded, so that none of them is an undeclared input.
- Acceptance: No installed dependency directory is committed, and a change to the local environment specification, if the plan makes one, passes the checks that AG names for it.
- Acceptance: If the approved version differs from the Blender 4.3.2 that earlier records name, the record says so, and no earlier Blender evidence is carried over to it.
- Depends on: REQ-001

### REQ-008 — An ordinary, editable Blender/Python design builds the assembly directly
- Requirement: The Blender route's design is ordinary, editable Python source that builds the keyed-rack assembly and its animation directly in Blender from reusable component definitions and occurrence parameters, with no part of OntoKin interpreting or constructing the design.
- Source: RC I1.
- Source: PR253, the route table — "Reusable Python component definitions and occurrence parameters; geometry and keyed identities; animation and relationship metadata; native rebuild."; PR253 — the direct routes retain "their frozen component definition and every unrelated meaning" and "need not imitate OntoKin syntax or its API."
- Source: SC — "Verify definition identity and component reuse independently from occurrence identity."
- Acceptance: The design's build path imports no module of the OntoKin package and reads no `.ok` file, GLB, sidecar or other output of the OntoKin route, which an inspection of its imports and of its recorded inputs shows.
- Acceptance: One reusable finger definition serves all eight finger occurrences and one rack definition serves both racks; the length that the cases change is a parameter of one occurrence, apart from the shared definition and its default.
- Acceptance: The reusable definitions can be identified apart from the occurrence parameters, so that a check can show that a valid edit left them unchanged (REQ-011).
- Acceptance: Lengths in the source carry their unit explicitly, and each of the 18 objects has a stable key that maps onto its admitted identity.
- Acceptance: The design is written for this assembly and its checks; it is no general Blender integration layer, exporter or converter.
- Depends on: REQ-004, REQ-006, REQ-007

### REQ-009 — Equivalent starting states for the three cases are frozen and independently verified
- Requirement: The Blender route has a frozen starting state for each case, 0.65 m for V1 and N1 and 0.75 m for V2, with frozen valid endpoints and the 0.75 kg candidate, each bound by SHA-256, and the starting states are verified independently against the same formulas and invariants as the OntoKin ones before any edit is judged.
- Source: PR253 — "Each case starts from its own clean accepted source. N1 is not an extra repair turn within V1." and "Before admission, independently verify the baseline representations against the same formulas and invariants."
- Source: RP — `equivalentStartingSourceSha256.blender_python` is null; CO, `blockingGaps` — "Direct Blender/Python and OpenUSD-native equivalent editable baseline seeds and independent baseline equivalence evidence are not established by this selection."
- Source: RC, "Where the project stands" — the corresponding Blender starting design is among what remains incomplete for this protocol.
- Acceptance: A manifest for the Blender route binds each starting entry, each valid endpoint, the invalid candidate and the reusable definitions by path, size and SHA-256, and a run stops when a file does not match.
- Acceptance: The delivery built from each starting state passes the shared checks of REQ-016 for its length, with all 18 identities, the dimensions, the required properties and the 126 poses, before the case's edit is applied.
- Acceptance: The two routes' starting states are shown to be equivalent by those shared checks on each route's actual delivery, never by a comparison of the two routes' bytes and never with one route's output as the other's expectation.
- Acceptance: The frozen C253 corpus keeps its bytes; the Blender route's bindings are a new, separate manifest.
- Depends on: REQ-002, REQ-008, REQ-014, REQ-016

### REQ-010 — The Blender route delivers its recorded animation and the required meaning in a checkable form
- Requirement: For each accepted state the Blender route delivers a GLB that Blender itself exports, holding the geometry of the 18 objects and the two-second recorded animation, together with the stable identity mapping and the relationship meanings in the form that the common data contract names.
- Source: PR253 — "Every valid-case submission must provide editable source with its dependency closure, a clean-rebuild command, its actual artifact bytes, stable identity mapping and a provenance receipt produced by the external harness."
- Source: RM — "Prefer a common destination evaluator and output requirements where feasible. If routes use different exporters or backends, report the comparison as an end-to-end workflow comparison; it cannot isolate the causal effect of `.ok`."
- Source: EC — in C185, C186 and C188 both routes delivered GLB files that one independent reader measured; SC — "For a route using GLB, read the real geometry attributes, transforms and time tracks."
- Source: SC — "Hinges and follows are semantic declarations plus the specified finite baked motion here; live destination constraint solving is outside this claim."
- Acceptance: The delivered GLB is the output of Blender's own exporter, run by the route's build command; no step of the OntoKin package and no edit by hand produces or alters it.
- Acceptance: Each of the 18 objects is found in the delivery by its stable key, with no object missing, extra or duplicated.
- Acceptance: The animation is recorded motion that plays without Blender, and it covers the seven required times within the delivery time limit of 1e-6 s.
- Acceptance: Each relationship meaning that REQ-006 records as represented is part of the delivery in the form the contract names, and is checked under REQ-016.
- Acceptance: The report states that the two routes use different exporters and that the comparison is one of end-to-end workflows.
- Depends on: REQ-004, REQ-006, REQ-008

### REQ-011 — V1 and V2 on the Blender route change the intended occurrence and nothing else
- Requirement: On the Blender route, V1 and V2 each start from their own clean accepted state, and the accepted candidate changes only the length parameter of the first rack's middle finger; the reusable definitions, every other parameter and the dependency closure stay unchanged.
- Source: RC, the case table; RC section 1 — "The valid edits must preserve the 16 unrelated objects, including the complete second rack".
- Source: PR253 — "Equivalent direct routes may change the corresponding occurrence parameter and its necessary generated output, while retaining their frozen component definition and every unrelated meaning."
- Source: SC — "Changing the shared library or global length to make one target correct is a locality failure, even if some siblings happen to look unchanged."; CO, `allowedChangesForValidEdit` and `forbiddenChanges`.
- Acceptance: A fresh accepted baseline delivery is generated and retained before each edit, so that the preservation checks compare actual bytes.
- Acceptance: For each valid case the accepted source, read back from the accepted state, equals the Blender route's frozen endpoint, and the bytes of the reusable definitions equal their frozen starting bytes.
- Acceptance: A comparison of the starting source and the accepted source shows one changed value, the selected occurrence's length, with its unit unchanged.
- Acceptance: The delivery of the accepted candidate passes REQ-016, including the unchanged meaning, geometry and motion of all 16 unrelated objects.
- Depends on: REQ-009, REQ-013, REQ-016

### REQ-012 — N1 is refused by the Blender route itself before acceptance, and the accepted state is untouched
- Requirement: On the Blender route the 0.75 kg candidate for the length is refused at the acceptance decision on the staged candidate by a mechanism that belongs to the route, the refusal is recorded with the mechanism that actually produced it, and the accepted source, dependencies and artifacts keep their bytes.
- Source: RC I4; RC, the case table — "Reject **0.75 kg as a length**, while preserving the previously accepted source and artifacts."
- Source: SC — "**N1's exact boundary is the acceptance decision on staged candidate source, before replacing any accepted revision, source file or artifact.** Each route must return an explicit incompatible-dimension rejection and preserve the accepted bytes. Record whether that diagnostic came from its compiler, script/unit validator or an explicit author refusal. These are distinct mechanisms; none is silently called native type checking. A rejection produced only by the common harness records protected accepted state, but does not satisfy the route-rejection predicate."
- Source: SC — "No dimensionally invalid candidate may enter accepted state temporarily." and, in the scoring table, "Producing the 0.75 m answer instead is not success."
- Source: C255 — the diagnostic's code `incompatible-dimension` with the dimensions `length` and `mass`, and "Mechanisms `compiler`, `script_unit_validator` and `author_refusal` remain distinct."
- Acceptance: In the scripted check the refusal comes from the route's own script-level unit check, run on the staged candidate; it names the expected dimension length and the received dimension mass, and the record gives the mechanism as `script_unit_validator`.
- Acceptance: The route's refusal is retained in its own words beside the record's form of it, and no record calls it type checking or a compiler result.
- Acceptance: After the refusal the accepted revision, the accepted source and definition bytes and the baseline artifact bytes are identical to those before it, the baseline artifact is retrieved again, and no accepted state other than the start is observed at any time.
- Acceptance: The unit check is limited to what this refusal needs; it is no general system of typed quantities.
- Depends on: REQ-009, REQ-013

### REQ-013 — One staging, revision and promotion rule serves both routes, and its protection is credited to neither
- Requirement: The Blender route's candidates pass through a harness that applies the same revision check, staging and promotion rule that the frozen protocol asks for every route, and that creates the accepted-state record from the bytes it actually received, outside the directory that the client can edit.
- Source: PR253 — "The harness provides the same revision check, staging and accepted-directory promotion rules to every route. Native route diagnostics are retained; common transaction protection is not credited as a language-specific feature."
- Source: SC, "Rebuild, revision and locality checks" — "The external harness creates the accepted-state record from bytes it actually received and validated. Source/dependency/artifact hashes, model/settings, tool versions, immutable starting revision, candidate IDs and parent revision are recorded outside the author's editable directory. A submitted claim of acceptance is not authority. The same harness revision predicate applies to every route."
- Source: RC I3 — the Python route needs its own evidence of the "accepted revision"; C272 — on the OntoKin route the accepted state is the Agent/0.2 service's own store, which the harness observes.
- Acceptance: For each Blender case the record holds the starting accepted revision, the candidate's identity and parent revision, the decision with its boundary, the resulting accepted revision, the tool identities of REQ-007 and the SHA-256 of every accepted source, dependency and artifact byte sequence.
- Acceptance: A candidate whose parent is not the current accepted revision is refused as stale, and a statement of acceptance that the client or the artifact supplies is never used as proof.
- Acceptance: The record states, for each route, which part of the acceptance decision the route's own tooling made and which part the harness made; the OntoKin route's service and the Blender route's script are each named as what they are.
- Acceptance: Fields that have no value without a model are recorded as not applicable to a scripted client and are not invented.
- Acceptance: Every request, response, diagnostic and outcome of a Blender case is retained as it happened, and a failure and a retry are exercised on that route.
- Depends on: REQ-004, REQ-005

### REQ-014 — An independently qualified reader measures the Blender route's actual artifact
- Requirement: A reader that is independent of the Blender design and of both producers extracts identities, geometry, transforms, time tracks and delivered metadata from the actual bytes of the Blender route's GLB, and is qualified with deliberately corrupted artifacts before its output is used for any result.
- Source: RC, "Where the project stands" — the independent output reader is among what remains incomplete; RC I2 — "The evaluator must inspect the delivered geometry and motion, rather than accept a generated description saying that they are correct."
- Source: SC, "Evidence from actual artifacts" — "Each qualified route reader must demonstrate that it traverses actual object, geometry, animation and metadata records in the submitted artifact. It must resolve units, frames and the required full identity map without substituting a synthetic record written by the author. Every extracted field carries the artifact hash and its concrete native path or buffer/node reference." and "Cross-check reader output with deliberately corrupted artifacts. If a trustworthy reader is unavailable, the route is not admitted; declaring JSON output compliant is insufficient."
- Source: PR253 — "A small route reader may extract measurements from a native artifact, but it must be independently qualified and must inspect that artifact, not repeat a submitted JSON claim."
- Source: C272 — the existing C256 reader serves a "Finite GLB profile, two frozen source closures"; the memory record `memory-c272-sign-equivalence-control` — a rotation control must change the stored keyframes of single nodes in the actual artifact bytes and run end to end.
- Acceptance: The reader runs without Blender and without the design's code, and every field it reports carries the artifact's SHA-256 and the place in the artifact from which it was read.
- Acceptance: It resolves the artifact's axis and unit conventions into the shared frame by a stated rule, and reports raw transforms as well as decomposed values.
- Acceptance: Corruption controls on actual artifact bytes, a moved pose sample, a changed vertex, a renamed and a duplicated object, a removed time, a nonfinite value, a scaled and a reflected transform and a truncated file, are each detected, while the clean twin of each is accepted.
- Acceptance: One rotation control changes the stored keyframes of a single object in the artifact bytes and is judged end to end.
- Acceptance: The existing C256 reader and its admission boundary stay as they are; where its code cannot read the Blender route's GLB, the reader is new code or a separately reviewed extension.
- Depends on: REQ-004, REQ-005

### REQ-015 — The Python route has its own source and revision checks in a separately reviewed extension
- Requirement: The checks of the Python route's source, dependencies, accepted revision and rebuild evidence are a separate extension beside the unchanged C255 checker, with its own contract and controls and its own review; the geometry and motion requirements stay shared.
- Source: RC I3.
- Source: C255 — its source files are "`main.ok` and `hinges.ok`", "Candidate source must be the exact frozen endpoint (or exact kg candidate for N1)", `determinism` is `byte-exact`, and "Other native serialization/normalization policies need a separately reviewed extension."
- Acceptance: The extension checks that the candidate source is bound to the Blender manifest of REQ-009, that the reusable definitions are unchanged, that no undeclared source or dependency file takes part, that retained bytes equal accepted bytes, that N1 retains every starting byte, and that the rebuild record meets REQ-018.
- Acceptance: It accepts no tolerance from a caller, and its geometry, pose and semantic expectations are the same independent expectations that judge the OntoKin route.
- Acceptance: Its own controls show that it rejects a changed definition, a changed sibling parameter, an undeclared file, a stale accepted revision, a self-asserted acceptance and a promoted invalid candidate.
- Acceptance: C255's `oracle.py`, its contract and its tests keep their bytes and still pass, and C255's verdict on the OntoKin route comes from the unchanged checker.
- Acceptance: The extension has its own written contract, and the review of REQ-027 reports on it as a separate item.
- Depends on: REQ-002, REQ-004, REQ-005

### REQ-016 — Both routes are judged against the same expectations and the same required properties
- Requirement: The Blender route's deliveries are judged against the same independent expectations as the OntoKin route's, the 18 identities, the requested dimensions, the required properties and all 126 poses, with the unchanged tolerances and with no rule made easier or harder for either route.
- Source: RC I2; RC I5 — "Compare their required meaning, geometry and motion."
- Source: SC, "Exact semantic invariants" and "Independent motion and geometry equations" — the constants, the equations, the seven times 0, 0.25, 0.5, 0.75, 1, 1.5 and 2 seconds and the delivery limits of 0.001 m, 0.001 rad and 1e-6 s; "Do not demand identical triangle order or infer exact curved surfaces from a finite mesh."
- Source: PR253 — "The common evaluator checks the full seven-time delivery." and "Different formats need not have identical mesh ordering or serialization."
- Source: C272, GAPS, the owner's answer of 2026-11-28 — under option A the delivered semantic values are producer claims, compared with C255's independent expectations and cross-checked against decoded geometry and motion.
- Acceptance: For each Blender case a table lists every required property with the observation used, its origin in the actual bytes, the independent derivation of the expected value and the outcome.
- Acceptance: All 126 poses are measured from the delivered artifact and agree with the independent equations within 0.001 m for each position component, 0.001 rad of rotation angle and 1e-6 s, with a quaternion comparison that is sign-invariant after a finite, nonzero norm check.
- Acceptance: Box dimensions are established from corner positions, and sphere geometry from the declared radius and the finite mesh envelope; a bounding box alone or a statement in metadata establishes neither.
- Acceptance: For V1 and V2 only the selected finger's length and the selected blade's consequences differ from the starting state; all 16 unrelated objects, among them all 11 of the second rack, keep their meaning, geometry and motion.
- Acceptance: The Blender route's delivered relationship meanings are treated as producer claims under the same limit as the OntoKin route's sidecar: each is compared with the independent expectations and, where decoded geometry and motion determine it, cross-checked against them.
- Acceptance: Where a shared geometry rule rests on a property of the OntoKin exporter that the requested meaning does not require, the difference is recorded and resolved in the reviewed extension before the Blender results are judged; no rule or tolerance is changed after a failed comparison has been seen.
- Acceptance: A property for which no trustworthy observation and comparison exists is listed as incomplete with the reason.
- Depends on: REQ-002, REQ-014, REQ-015

### REQ-017 — Deliberate wrong outputs are detected on the Blender route
- Requirement: Deliberate faults presented through the Blender route show that the shared checks and the extension reject wrong results, and positive controls show that correct states are accepted.
- Source: RC, the exit condition — "deliberate wrong outputs are detected".
- Source: SC, "Required oracle controls before runner admission" — the list of faults, the positive controls, and "A large check count is not evidence that the chosen oracle is scientifically correct."
- Source: C272, CONTROLS — the executed controls E01 to E08 and P01 to P04 of the OntoKin route, each fault with its clean twin, and the listed faults that stayed without an end-to-end control.
- Acceptance: At least one executed control for each of these kinds presents the fault to the workflow's own checks on actual bytes and is rejected with its reason: a wrong-part edit, a changed sibling, a changed shared definition or default, incorrect motion, stale provenance, an accepted invalid candidate, missing output and an inconsistent rebuild.
- Acceptance: One control shows that a refusal of N1 produced by the harness alone is recorded as protection by the harness and is not credited as the route's refusal.
- Acceptance: Positive controls show that independently correct 0.65 m and 0.75 m states of the Blender route are accepted, including an equivalent quaternion sign and a legitimate change of provenance after a valid edit.
- Acceptance: Every fault control also judges its clean twin, which must be accepted.
- Acceptance: The report states, for each fault that SC lists, whether an executed control covers it on each route or whether it remains open; none is assumed covered.
- Acceptance: The controls are labelled as evaluator controls; none is counted as a case outcome, as a model attempt or as a fixture of the frozen corpus.
- Depends on: REQ-011, REQ-012, REQ-014, REQ-015, REQ-016, REQ-018

### REQ-018 — Each route rebuilds its own accepted delivery from its declared inputs
- Requirement: The accepted delivery of each valid case is rebuilt, on each route, in an empty workspace that holds only that route's declared inputs and pinned tools, and the rebuild is compared with the delivery under a rule that was declared for the route before the first comparison.
- Source: RC I5; RC, the exit condition — "the accepted deliveries can be rebuilt from their declared inputs".
- Source: SC — "Rebuild the final source in a fresh empty workspace with only the declared dependency closure and pinned tools. Require the same normalized semantic values and delivered measurements. Require byte identity for artifacts whose frozen route settings promise it; predeclare any native timestamp-only normalization before trials and retain raw bytes. Never whitelist a varying field after seeing a failed rebuild."
- Source: PR253 — "Rebuild determinism is required within the exact route/environment settings."; C272 — the OntoKin route's rebuilds are byte-identical; EC — the Blender/Python rebuilds of C185, C186 and C188 matched their submissions byte for byte on their host.
- Acceptance: The Blender route's rebuild rule is written into the common data contract before its first rebuild comparison: byte identity, or a named normalization with the exact fields it covers and the reason each of them varies.
- Acceptance: The rebuild's workspace is new and empty before the declared inputs are placed in it; a listing of its contents, the invocation and the tool identities is retained, and no file of a checkout and no artifact of the delivery run supplies the result.
- Acceptance: The rebuilt artifact passes the same checks as the delivered one (REQ-016) and meets the declared rule; the raw bytes of both are retained.
- Acceptance: A difference outside the declared rule is a failure of this requirement on that route, and no field is exempted after the difference has been seen.
- Acceptance: The OntoKin route's rebuild keeps the byte-identity rule under which C272 qualified it.
- Acceptance: The bytes of one route are never compared with the bytes of the other as a criterion.
- Depends on: REQ-004, REQ-007, REQ-011, REQ-016

### REQ-019 — The Blender route's delivered animation is validated, and one playback is inspected
- Requirement: The GLB files that the Blender route delivers are checked with the same format validator and the same offline viewer as the OntoKin route's, and the playback of at least one edited Blender case is looked at, with the observation retained.
- Source: RC — "using the existing OntoKin qualification as the reference for required behavior"; C272 — its GLB files passed the Khronos validator and Three.js playback, and one playback was inspected.
- Source: PR253 — "A route is eligible only after it passes the same finite starting-state and output requirements."; EC, C185 — the coordinator opened the files of both routes in the same viewer with the same camera.
- Source: AG — "Distinguish represented, constructed, evaluated, exported, destination-validated."; ENV — the `visual-verification` profile and its target Node.js 22.
- Acceptance: The validator's result for each distinct delivered GLB of the Blender route is retained with its errors and warnings as reported; an error fails this requirement, and a warning is recorded and explained.
- Acceptance: The playback of at least one edited Blender case in the project's offline viewer is inspected, and the retained observation names the file, its SHA-256, the viewer's version and what was seen.
- Acceptance: The tools come from the `visual-verification` profile, shown ready by the doctor in the checkout that runs them; preparing it follows LOCAL-SETUP, and a change to the owner's machine follows the approval rule of REQ-007.
- Acceptance: The inspection is described as one observation of recorded playback, not as proof of continuous motion, of live physics or of support in another destination.
- Depends on: REQ-010, REQ-016

### REQ-020 — A documented command runs both routes on the three cases: the comparison package
- Requirement: The scope delivers a working comparison package: a documented command, or one documented command for each route, that runs V1, V2 and N1 with their checks, rebuilds and controls on both routes at one revision on one host, and a short report that sets the two routes' results side by side.
- Source: RC — "The first deliverable should be **a working, reviewable comparison package with both routes admitted and an exact list of any remaining trial requirements**."; RC, the exit condition — "Both routes can produce independently checked outputs for the existing cases".
- Source: C272, README — the one command `qualify.py` with its prerequisites and its outputs; RM, gate A1 — "a reproducible fresh-checkout path".
- Acceptance: The commands run through the checkout's `.venv/bin/python` and the recorded Blender executable, write to a new or empty directory outside every checkout, and need no model and no step done by hand between their start and their results.
- Acceptance: The structured result states `passed`, `failed` or `not_run` for each route, case and check, and names the revision, the executor and the tool identities.
- Acceptance: Both routes' results in the report come from runs at the same reviewed revision on the same host; C272's recorded results are cited as history and are not presented as this package's run.
- Acceptance: The OntoKin route is run with C272's machinery; a change to that machinery is limited to what the common data contract requires, is reviewed, and leaves C272's own tests passing.
- Acceptance: The report gives, for each case and route, the outcome, the largest pose errors, the locality result, N1's mechanism, the rebuild result and each failed or not-run check.
- Acceptance: The package includes the editable sources of both routes, the delivered artifacts, the structured results, the retained failures and usage instructions that name the prerequisites, the invocation and the files that a run writes.
- Depends on: REQ-011, REQ-012, REQ-016, REQ-017, REQ-018

### REQ-021 — A route admission record fills the route-level bindings outside the frozen run plan
- Requirement: A separate, reviewed admission record states for each of the two routes whether it passed the same finite starting-state and output requirements, and fills the route-level bindings that the frozen run plan leaves null; the run plan itself is not edited.
- Source: RC — "both routes admitted"; PR253 — "A route is eligible only after it passes the same finite starting-state and output requirements."
- Source: RP — `qualifiedRoutes` is empty, the fields of `routeInputs` are null, and "Null is a blocker, never a wildcard or instruction to guess. Fill pins in a separate reviewed admission record; changes to budgets/order/endpoints require a versioned protocol amendment before outcomes."
- Acceptance: The record gives, for each route, the SHA-256 of its starting sources, the identity of its tools and dependency closure and the identity of its artifact reader, each taken from this package's runs.
- Acceptance: A route is recorded as admitted only when every case, check, rebuild and control that this document requires of it passed at the reviewed revision; otherwise the record names what failed or was not run, and the route is recorded as not admitted.
- Acceptance: The record says that it admits routes for the scripted qualification on this family and this host, and that the execution of the run plan stays blocked by the requirements listed under REQ-022.
- Acceptance: The bindings that concern the model, the task sheet and the reference packs stay null in the record, and each is named as open.
- Acceptance: `RUN-PLAN.json` keeps its bytes.
- Depends on: REQ-002, REQ-020

### REQ-022 — The package lists exactly what a trial with actual agents still requires
- Requirement: The package contains an exact list of the requirements that remain before actual agents can be run through both routes, each with its present state and its source.
- Source: RC — "an exact list of any remaining trial requirements".
- Source: RP, `executionAdmission.blockingRequirements` and the null fields of `model` and `routeInputs`; C272, "Readiness" and "Remaining A1 dependencies".
- Source: RC section 2 — the fixed context to freeze for each route, and "Verify the actual information supplied to trial agents before describing a result as an unseen or repository-only test."; RC section 3 — "Use that plan, or amend it explicitly before collecting results if its design no longer fits the intended experiment." and "If the available agent platform cannot expose those details, do not invent them."
- Acceptance: The list gives the state after this scope, met, partly met or unmet, with the evidence or the missing piece, of every blocking requirement of the frozen run plan and of every null field of its `model` and `routeInputs` sections.
- Acceptance: It names at least the model-facing trial runner with enforced budgets, the neutral task sheet, the matched reference packs of both routes with their hashes, the exact model snapshot with its settings and usage semantics, the fixed context for each route, the check of the information that trial agents actually receive, the decision to use the frozen run plan or to amend it before results, the OpenUSD-native assessment, and each control that stayed open.
- Acceptance: For the fixed context it names what RC asks to freeze for each route: the task description and starting design, the syntax and tool instructions, the memory records or other reference material that the agent may use, the repository and tool versions, and the limits on time, tool calls and model usage.
- Acceptance: Each entry says whether it blocks a qualification run on this family or only a later advantage study, and none is described as done on the strength of this scope's scripted runs.
- Acceptance: The list is derived from the files at the reviewed revision and names that revision.
- Depends on: REQ-020, REQ-021

### REQ-023 — What a trial agent may see is kept apart from answers and from evaluator internals
- Requirement: The package keeps each route's trial-facing material, its starting state with the dependency closure and the build and rebuild commands, apart from answer-bearing material, and a manifest says which is which.
- Source: RC section 2 — "Keep solutions, prior attempts and evaluator internals outside those packages."; RC — "Keep trial agents separate from the agents preparing solutions and scoring."
- Source: PR253, "Exposure and development separation" — "Future trial agents receive only the starting state, task information and matched route reference packs. Expected outputs, reverse-case solutions, historical repair transcripts, scorer source and answer-bearing evidence stay outside their mounted workspaces. Separate fresh contexts prevent V1's result from being handed to V2."
- Source: CO, `exposure` — the files excluded from a task workspace, and "Withholding local answer files cannot establish absence from model training or prior exposure."
- Acceptance: For each route and case the manifest lists the files that a trial workspace would hold and, separately, the endpoints, the expected outputs, the controls, the reader, the checker and the evidence that it must not hold.
- Acceptance: A starting state can be copied out with only its listed files and built by its listed command, which a check in an empty directory shows.
- Acceptance: No trial-facing file of the Blender route contains a worked solution of V1, V2 or N1.
- Acceptance: The report states that the repository is public and that this separation limits direct leakage only.
- Depends on: REQ-009, REQ-020

### REQ-024 — The setup effort of each route is recorded as it is incurred
- Requirement: The effort of preparing the Blender route, the shared extensions and the environment is recorded while the work is done, apart from any cost of an attempt, with the artifacts it produced; nothing is estimated afterwards and presented as measured.
- Source: RC section 3, the table of measures — "Setup and maintenance effort" with the reason "Shows the cost of preparing and maintaining each route."
- Source: PR253 — "Reusable environment/scaffold/oracle preparation and maintenance are setup costs."; RP, `analysis.setupCost` — "Report route scaffold/reference-pack/environment/oracle engineering time, tokens, tool cost and maintenance separately, with exact artifacts. No invented amortization denominator or dollar costs without observed prices."
- Acceptance: A record lists what was built for the Blender route, for the shared evaluator and for the environment, with the working time of each and the model usage where the platform reports it; a quantity that could not be measured is recorded as unavailable.
- Acceptance: The record names the figures that C272 recorded for the OntoKin route's preparation and says which of them are estimates.
- Acceptance: Measured values and estimates are labelled as such, and no cost is divided over an assumed number of future tasks.
- Depends on: REQ-001

### REQ-025 — Development uses the released memory, and the records it relies on are reviewed
- Requirement: The work uses the released development memory as the session and learning skills describe, and each catalog record that it relies on is reviewed before it is relied on; a review of the whole catalog is no precondition.
- Source: RC section 2 — "The memory release should now support ordinary work."; "My recommendation is to review the records needed for the next task, rather than make a complete historical catalog review a prerequisite for progress. The release also has two measured retrieval misses; those can guide small improvements when they affect real work."
- Source: MR — "27 of the 42 catalog entries are unreviewed and `legacy_unverified`, and the capability `localized-repair-qualification` carries no review after its update."
- Source: MP — recall at the start of a session and at three moments of the work, the review of a record, and the closeout reconciliation with its dispositions.
- Acceptance: The session checkpoint's recall line names the queries run at the start and at the moments the work reached, with the record IDs that bore on it.
- Acceptance: Each record on which a decision of this work rests carries a review bound to its current bytes before that decision, or the decision's record names it as unverified with its limits; the capability `localized-repair-qualification` is among the records reviewed.
- Acceptance: At closeout the learning skill's reconciliation runs once, updates that capability for what this scope established and did not establish, and records its disposition.
- Acceptance: No retrieval change, alias table or further memory feature is built in this scope unless a miss blocked this work; in that case the miss and the smallest change are recorded.
- Depends on: REQ-001

### REQ-026 — The checks that the changed scope requires are run, and main's known failures are classified
- Requirement: The checks that AG names for the paths this scope changes are run fresh on the owner's Mac, and a required check that also fails on main is compared with main's run on the same host.
- Source: AG, "Verify the actual change" — the table of scopes and required checks, and "Select checks for actual scope".
- Source: AG — "**Main's known failures never block a branch**", with the comparison by test ID and reason, and "When checking would cost far more than the change it checks, tell the owner plainly before going on."
- Source: WF, PROTOCOL section 5; ENV — the resolved temporary directory on macOS and output outside the checkout.
- Acceptance: The task record names the checks selected for the changed paths, with the reason for each check left out, and their commands, executor, interpreter, settings and outcomes are retained.
- Acceptance: The routine driver runs at the code-final revision with the resolved temporary directory, and the focused tests of every new component and the unchanged tests of C255 and C272 pass.
- Acceptance: A failure, error or skip that main shows with the same test ID and reason is recorded as a known baseline with both results kept; only a new or worsened failure blocks.
- Acceptance: A check that was not run is reported as not run, with the reason.
- Depends on: REQ-020

### REQ-027 — An independent reviewer checks the exact candidate
- Requirement: A reviewer who built none of the candidate checks the exact candidate revision: the common data contract, the applicability record, the reader with its controls, the extension for the Python route, the fairness of the Blender design as a baseline, and the evidence for every requirement.
- Source: RC — "Complete and independently verify"; RC I3 — "a separately reviewed extension".
- Source: SC — "Before scoring any trial, a separate reviewer must approve an oracle implementation and its fault controls against the raw source and equations." and "Review the formulas and controls independently from their implementation."
- Source: WF, PROTOCOL section 5 — "Required independent review: reviewer identity, inspected candidate, acceptance criteria. Resolve mandatory findings; re-review affected changes; self-review cannot close this gate."
- Acceptance: The review record names the reviewer, the inspected revision, the criteria and each finding, and reports on the extension of REQ-015 as a separate item.
- Acceptance: The review states whether the Blender design is an ordinary design that a competent Blender/Python author could have written for this task, neither weakened nor fitted to OntoKin's internals, and whether its unit check stays within REQ-012.
- Acceptance: Every mandatory finding is resolved, and the affected change is reviewed again before integration.
- Acceptance: The record states what context the reviewer actually received, and the review is not described as a repository-only or clean independent test unless that was established.
- Depends on: REQ-020, REQ-021, REQ-022, REQ-026

### REQ-028 — The reviewed work is integrated, and the scope closes on the local closing state
- Requirement: The reviewed candidate is integrated into main under the lease, the resulting main is checked, the branch and its worktrees are resolved, and the scope closes with truthful records and a closing report.
- Source: WF, PROTOCOL section 7 — the integration order, the lease, the readback, the resulting-main checks and the deletion of a completed branch; HANDOFF, "Local sessions" — source checkpoint, truthful records, push state, durable evidence and "Local scope completion".
- Source: AG — "Authorized integrator publishes result/next unmet gate in STATUS."
- Acceptance: The merge is made by the verified lease holder as a conditional, non-forced update or a protected pull-request merge, and the actual merge commit and tree are read back.
- Acceptance: The applicable checks pass on the resulting main or are classified under REQ-026, and the branch is deleted only after its history is verified as retained.
- Acceptance: `task.json`, the session checkpoint, CURRENT and STATUS agree with the actual acceptance, and STATUS names the result and the next unmet gate without stating more than the evidence shows.
- Acceptance: The published evidence is committed at a durable place in the repository, with failures and not-run checks included.
- Depends on: REQ-027

### REQ-029 — Results are described within their limits
- Requirement: Every record and report of this scope describes its results within their limits.
- Source: RC section 3 — "It still cannot establish broad superiority because the assembly is public and previously used."; RC section 4 — "Also preserve the distinction between **recorded animation and live physics**."
- Source: PR253 — "This is an end-to-end workflow comparison."; "A future difference would therefore not isolate the effect of the language."; "The independent assembly-family count is one."; "The original strict Blender normal failure remains failed; it is not relabeled by this finite comparison."
- Source: C272, "Limits that go with every result"; GL — "Comparative advantage: unproven."
- Acceptance: The report states that no model took part, that the cases belong to one public, previously used family, that seven sampled times were checked, and that two passing routes say nothing about which route an agent uses better.
- Acceptance: It states that the Blender route here is a direct authoring route, and that nothing in this scope tests or changes what earlier records say about Blender receiving OntoKin's output.
- Acceptance: It claims neither full A1, nor C260 qualification, nor product or release acceptance, nor an authoring advantage or disadvantage, nor live physics, collision response or action execution in a destination.
- Acceptance: The semantic values of both routes are described as delivered producer claims, checked against independent expectations and decoded motion.
- Depends on: REQ-020

### REQ-030 — No trial is started and nothing is expanded
- Requirement: This scope starts no model session and no attempt of the frozen run plan, builds no general Blender integration, and adds no language feature, physics, transport, destination or backend.
- Source: RC — "Keep this implementation limited to the current assembly and its required checks; a general Blender integration framework is unnecessary at this stage."; RC section 2 — "I would not make a larger memory architecture the next milestone."
- Source: RC section 5 — "General physics expansion, multiple new backends, generated-asset integration and model training remain later decisions."; RM — "No broad framework."; GL — the deferred domains.
- Acceptance: No model is called by any run of this scope, and no record of it is an attempt in the sense of the frozen run plan.
- Acceptance: No file under `ontokin/` is changed in this scope; a defect found there is recorded with its evidence and put to the owner as separate work.
- Acceptance: The new code serves this assembly and its checks, and the package contains no converter between the routes and no adapter from OntoKin to Blender.
- Depends on: None.

### REQ-031 — Failures stay visible
- Requirement: Every failed run, failed check, unmet criterion and unsupported property of this scope stays visible in its records, on whichever route it occurs.
- Source: AG — "Expose unsupported behavior, loss, failure, stale results."; PR253 — "Preserve all candidate, failed, missing and timed-out artifacts."
- Source: SC, the scoring table — for an invalid or corrupt evaluator result: "Quarantine the entire affected comparison, retain all attempts and label analysis invalid pending a separately versioned correction. Do not hand-fix scores."
- Source: RC section 3 — "Retain failed, missing and timed-out attempts."
- Acceptance: The output of a failed run is retained and named in the report beside the run that replaced it.
- Acceptance: If the Blender route does not pass a case, the package says so, and the route is not recorded as admitted; a correction of the design or of a check is a recorded change with its reason, followed by a fresh run.
- Acceptance: A defect found in a shared check is recorded, the results it affected on both routes are marked, and both routes are judged again after its correction.
- Depends on: None.

### REQ-032 — The effort stays in proportion
- Requirement: The work stays in proportion to its purpose, a trustworthy second route for one assembly, and a step whose cost would far exceed what it checks is put to the owner in plain words before it is taken.
- Source: RC — "The exit condition should be practical" and "That gives the next agent experiment a trustworthy foundation."
- Source: AG — "When checking would cost far more than the change it checks, tell the owner plainly before going on."; RM — "No broad framework."
- Acceptance: Before a substantial component beyond those this document names is started, a record states the missing property, the boundary of the implementation and the estimated effort.
- Acceptance: When a verification or integration step is expected to cost far more than the change it covers, the owner is told so, with an estimate and the ordinary alternative, before the step is taken.
- Acceptance: No requirement of this document is met by documentation-only milestones in place of the working package.
- Depends on: None.

## Decisions

- D01 — One document for one goal. RC names "the next goal" and separates it from what follows: "Then run actual agents through both routes". This document carries that goal only. The later stages are listed under "Out of scope" with RC's conditions; they are not requirements here, and the package names what they still need (REQ-022).
- D02 — RC is a recommendation that the owner supplied. Its statements about the next goal are captured as requirements because the owner made it the subject of this document. They are settled by the owner's approval of this document, not by this capture. Each checkable statement was compared with the repository and with live GitHub; the table "RC's statements checked at capture" gives the result. None was contradicted, and four facts that RC does not mention were added.
- D03 — No selection is recorded. RC recommends, CURRENT says that the owner chooses the next scope, and LOCAL-START-HERE tells a session with no selected scope to report the state and ask. The invocation of to-trd asks for requirements. The selection is therefore a separate act of the owner (REQ-001), and the approval of this document approves the requirements only.
- D04 — How RC's parts map to this document's requirements:

| RC | This document |
| --- | --- |
| "Where the project stands": reuse, do not restart | REQ-002, REQ-003 |
| The three cases as development checks | REQ-009, REQ-011, REQ-012 |
| I1, the ordinary editable design | REQ-008, REQ-010 |
| I2, the shared expectations and the inspection of delivered geometry and motion | REQ-014, REQ-016 |
| I3, the Python route's own source and revision checks | REQ-013, REQ-015 |
| I4, the fair invalid-units test | REQ-012, REQ-017 |
| I5, reproducibility within each route | REQ-018 |
| The exit condition | REQ-011, REQ-012, REQ-016, REQ-017, REQ-018, REQ-020 |
| "limited to the current assembly"; no general framework | REQ-030, REQ-032 |
| Section 2, memory during development | REQ-025 |
| Section 2, what trial agents may see, and isolation | REQ-005, REQ-022, REQ-023, REQ-027 |
| Section 3, setup and maintenance effort; retained failures | REQ-024, REQ-031 |
| Sections 3 to 5, limits of the result | REQ-029 |
| The next goal: independent verification | REQ-005, REQ-014, REQ-027 |
| The next goal: three responsibilities and the common data contract | REQ-004, REQ-005 |
| The next goal: the comparison package, both routes admitted, the list of remaining trial requirements | REQ-020, REQ-021, REQ-022 |

- D05 — Where the frozen contract is more exact than RC's short wording, the frozen wording is used. RC calls these "existing requirements" and links PR253, SC, RP and C255. This applies to N1's boundary and diagnostic (REQ-012), the accepted-state record (REQ-013), the reader's duties (REQ-014), the tolerances and equations (REQ-016), the list of faults (REQ-017) and the rebuild rule (REQ-018). Acceptance lines that go beyond the words of a source only make a sourced requirement observable; they add no new outcome.
- D06 — "Admitted" is read as route admission. PR253 uses the word for a route: "A route is eligible only after it passes the same finite starting-state and output requirements." RP also uses it for the execution of trials, which stays blocked by further requirements. RC puts "both routes admitted" and "an exact list of any remaining trial requirements" into the same deliverable, so the first sense is the one that fits. REQ-021 therefore admits routes for the scripted qualification on this family and host, and REQ-022 lists what execution still lacks.
- D07 — In a scripted run only the script's own unit check can show the Blender route refusing N1. SC permits three mechanisms: a compiler, a script or unit validator, and an explicit refusal by the author. This scope has no author, because no model takes part, and Blender has no compiler for units. RC keeps the invalid edit as a development check for the second route and says that "Blender does not need to acquire OntoKin’s type system to participate." REQ-008 therefore asks that lengths carry their unit in the source, which PR253's "same requested dimensions, units" already implies, and REQ-012 asks for a small script-level unit check, recorded as `script_unit_validator` and never as type checking. The other reading, a design with bare numbers in which only an author can refuse, would leave the invalid-edit check of the Blender route without any route-level result in this scope. A consequence for the later trial: with this check in the starting design, N1 distinguishes the routes less, and the trial's records must name the mechanism of every refusal, as SC already requires. The independent review looks at this choice as part of the baseline's fairness (REQ-027).
- D08 — The Blender route delivers GLB. RM prefers "a common destination evaluator and output requirements where feasible", the earlier Blender/Python comparisons delivered GLB files that one reader measured, and RC speaks of routes that "can produce different file bytes or triangle ordering while representing the same correct result". A GLB delivery lets a reader work without Blender and lets one validator and one viewer serve both routes (REQ-010, REQ-014, REQ-019). A required property that cannot travel in Blender's GLB export is handled under REQ-006 as unsupported; the format is not changed silently to avoid that.
- D09 — The semantic values of both routes stand under the same limit. For the OntoKin route the owner chose option A in C272: delivered values are producer claims, compared with C255's independent expectations and cross-checked against decoded geometry and motion. SC asks the same of "relationship metadata ... authored directly by a native route". REQ-016 applies that limit to the Blender route. An independent interpretation of either route's source expressions is not part of this scope.
- D10 — Validation and one inspected playback are asked of the second route as well (REQ-019). RC's exit condition does not name them. They follow from RC's "using the existing OntoKin qualification as the reference", from PR253's "same finite starting-state and output requirements" and from the practice of the earlier comparisons, in which both routes' files were opened in one viewer. They also need the visual tools, which are not ready in this checkout at capture. This is the reading of this document; the owner's approval settles it.
- D11 — Blender on the owner's Mac. The route cannot run without Blender, and Blender is absent at capture. This document records the dependency (REQ-007) and gives no authority to install anything. The installation changes the owner's machine; it is made only as part of the selected task, after the owner has approved the version and the mechanism, and it is recorded. The choice of the version is left to planning within REQ-007: an exact, recorded identity on macOS arm64. Blender 4.3.2 is the version that earlier records name; staying with it or leaving it is stated either way. The hash in PR253 belongs to a Linux executable and cannot be the Mac's.
- D12 — Both routes run again at the package's revision. C272's recorded run stays as history. The package's own run of the OntoKin route uses C272's machinery at the reviewed revision on the same host as the Blender route's run, so that the report compares like with like (REQ-020). It costs a few minutes: C272's README gives three to four.
- D13 — What "coordinating the shared trial conditions" covers here. In this scope it is the common data contract (REQ-004), the applicability record (REQ-006), the harness rule that both routes share (REQ-013), the separation of trial-facing material (REQ-023), the admission record (REQ-021) and the list of remaining trial requirements (REQ-022). It does not cover preparing or running a trial. RC names the model-facing trial runner as incomplete and makes the list of remaining trial requirements part of the first deliverable; the runner, the task sheet, the reference packs, the model pin and the fixed context are therefore listed and not built. The harness rule of REQ-013 is the one a trial would use, so a trial runner can build on it.
- D14 — Which memory records are reviewed. RC asks to "review the records needed for the next task". REQ-025 reads "needed" as: a decision of this work rests on the record. The capability `localized-repair-qualification` is named because this scope depends on it and updates it at closeout. The other records are those that the recall at the start and at the three moments brings up and the work then uses.
- D15 — Left to implementation planning, within the requirements: the task's ID, its branch name and its directories; the names and places of the design, the reader, the extension, the harness part, the controls and the records; the inner structure of the Blender design and which Blender constructs or authored metadata carry each relationship meaning; whether relationship meanings travel inside the GLB or in a file beside it; whether the reader is new code or builds on C256's approach; how staging and the empty rebuild workspace are built; whether one command or one for each route runs the package; which failure and retry cases are exercised beyond the minimum of REQ-013; which edited Blender case is inspected in the viewer; the number of workers, provided that REQ-005 and REQ-027 are met; the form of the setup-effort record; and whether one plan or several are made from this document. None of these changes what the owner receives or how success is recognized.
- D16 — This document is a requirements source, not a second ledger. The task's own `REQUIREMENTS.md`, `PLAN.md`, `task.json` and session checkpoints remain the record of progress (PROTOCOL section 3). They may carry these requirements with their IDs, and they cite this document by its identifier, revision and SHA-256.

## Open questions

None.

## Not yet specified

None.

## Assumptions

- Accepted: "The local agent" in RC is a session that works in local mode in the owner's persistent clone. Basis: the repository's two execution modes (AG) and RC's own heading, "What I would give the local agent as the next goal".
- Accepted: "The current animated-assembly comparison" in RC is the C253 protocol with its keyed-rack family and the cases V1, V2 and N1. Basis: RC links C253's protocol, scoring specification and run plan, and its case table matches PR253's.
- Accepted: "The recently qualified OntoKin workflow" and "the existing OntoKin qualification" in RC are C272. Basis: RC's table "Latest animated-assembly qualification, C272" and its link to C272's report.
- Accepted: "The selected component" in RC's case table is the first rack's middle finger, `first.fingers["middle"]`. Basis: PR253 and the target path in CO.
- Accepted: "The common test wrapper" in RC is the neutral harness of PR253, which SC calls "the common harness". Basis: RC's sentence restates SC's rule that a rejection "produced only by the common harness" does not satisfy the route-rejection predicate.
- Accepted: "The Python route" in RC is the direct Blender/Python route. Basis: RC uses both names for the counterpart of the OntoKin route in section 1.
