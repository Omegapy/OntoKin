---
schema_version: 2
trd_id: "TRD-20261129-85AE43D2"
title: "C253 agent trial preparation and admission"
slug: "c253-agent-trial-preparation-and-admission"
created_at: "2026-11-29T08:31:01-07:00"
updated_at: "2026-11-29T09:56:12-07:00"
status: "trd_done"
revision: 4
last_action_id: "TO-TRD-006"
status_reason: "Owner explicitly approved the presented revision 3 (sha256 51c9854d...917ed1) in conversation on 2026-11-29; it differs from the approved revision 2 only in quoting task.json as code text instead of a relative link."
---

# Task Requirement Document: C253 agent trial preparation and admission

## Destination

The frozen C253 comparison becomes executable by an actual AI model and is admitted for execution, without being executed. On the owner's Mac, the smallest trial runner lets one pinned model work through the three existing cases on both admitted routes, OntoKin and direct Blender/Python, under controlled information and the frozen resource limits. For every attempt the runner starts a separate, independent conversation with the model. The edits and refusals in it are the model's own, every exchange and all usage are recorded, and the staging, rebuild and checking components that C272 and C273 qualified judge what the model actually submitted. The local agent takes no part in a conversation; it can follow each one from its record and report how the model used OntoKin. The scope ends with one documented command that can launch the 36-attempt qualification, a reviewed admission record beside the unchanged run plan, the evidence for each requirement, and any amendment made before results. Running the 36 attempts is the following scope.

This document states what must be true and how that is recognized. It is a requirements baseline, not a plan. It selects no scope and authorizes no implementation, installation, test execution, model session, payment, Git activity, publication or merge.

## Captured user intent

U01 — On 2026-11-29 (America/Denver) the project owner invoked the to-trd skill with one document and a note of two sentences. The document is a recommendation addressed to the owner. This document calls it IR, the independent recommendation. It opens with its decision: "my independent recommendation is to make the existing comparison executable by an actual AI model, then run the frozen 36-attempt qualification as the immediately following scope." It names the revision it reviewed, `a538296090391531f891ecb0c75dbcb2c0deccbd`, and says of itself: "The execution results discussed below are the repository’s recorded results; I did not rerun the owner’s Mac/Blender environment."

N — The owner's note at the end of the invocation, in full: "NOTE: The AI model should be a separate, independent discussion thread. The local AI agent should monitor it to see how it uses the functionality of OntoKin."

U02 — On the same day this capture asked the owner one question: how the trial model's "separate, independent discussion thread" is to be set up. Four arrangements were offered. The owner chose the first, "Runner starts each thread", which the question described in these words: "For every attempt the trial runner opens a new, clean conversation with the model: only the task, the starting design, the reference pack and the permitted tools. No person or other agent takes part. I follow the record while it runs and afterwards, and report how the model used OntoKin. API or command-line client is decided in the execution contract; nothing paid runs without your authorization." In that text "I" is the local agent. The owner did not choose the other three: the installed command-line client fixed now, the provider's API fixed now, and a chat thread that the owner opens in an app.

IR is not a file of the repository. It reached this document as the text of the invocation. The parts of IR that carry requirements are therefore reproduced below in IR's words, and the rest is cited by section.

IR's reason for strengthening the scope, from its opening: "I would keep the local agent’s main direction. The project has reached the point where observing an agent’s behavior is the most useful next result. However, I would strengthen the preparation scope: it must establish that the model produced the edits, that its information and resource limits were controlled, and that the evaluator correctly handles refusals, failures, and interruptions."

IR's three stages ("Why this is the right next step"):

| Stage | Concrete result | What it can establish |
| --- | --- | --- |
| "**Next scope: prepare and admit the trial**" | "A reviewed model-facing runner, fixed input packs, enforced limits, and complete attempt records" | "The experiment is ready to run correctly" |
| "**Following scope: execute the 36 attempts**" | "Actual model edits and refusals through both workflows" | "Whether the process works, and how this model performs on this one known family" |
| "**Subsequent study: unfamiliar assemblies and tasks**" | "Comparative results across reserved task families" | "Evidence about OntoKin’s practical value and where development should go next" |

IR's assignment ("Recommended scope for the local agent"):

> **Prepare and independently admit the smallest runner that lets one pinned model perform the existing OntoKin and Blender/Python tasks under controlled information and resource limits. Reuse the qualified staging, rebuild, and artifact-checking components. Add actual model-generated submissions, complete usage and outcome records, explicit agent refusal, and the remaining timeout, boundary, and parity controls. Preserve the frozen protocol and record any necessary amendment before results. Deliver one executable command and a reviewed admission record.**

IR continues: "Then execute the 36-attempt qualification. Use what it reveals to design the reserved multi-family study and select the next product improvement." It closes: "I would keep new language features, broader physics, additional production backends, model training, and further memory architecture deferred until those observations identify a concrete reason to build them."

IR's lists are labelled here, so that the requirements can cite them.

What the selection of the model should establish (section 1):

| Label | IR's words |
| --- | --- |
| S1 | "One exact model snapshot or otherwise verifiable model identity." |
| S2 | "The same model and reasoning configuration for both routes." |
| S3 | "Which sampling controls the provider actually supports." |
| S4 | "How input, cached input, output, and reasoning usage are reported." |
| S5 | "The tool interface and permitted actions." |
| S6 | "The execution method and spending ceiling." |

IR's information policy (section 2): "**Each trial agent receives the neutral task, its route’s starting design, an approved syntax/API reference, and the permitted tools. Development memory and previous attempts are excluded.**" What the preparation should verify about it:

| Label | IR's words |
| --- | --- |
| P1 | "The task states the requested change without giving the solution." |
| P2 | "Internal labels do not tell the model that a case is “valid” or “invalid.”" |
| P3 | "Each attempt starts with a fresh workspace and conversation." |
| P4 | "Answer files, sibling-case solutions, prior attempts, and evaluator internals are inaccessible through the agent’s tools." |
| P5 | "Tool responses reveal only the feedback permitted by the protocol." |
| P6 | "The record contains exactly what was sent to the model, including subsequent tool results." |

What to measure before the limits are kept or amended (section 3):

| Label | IR's words |
| --- | --- |
| M1 | "The complete initial request, including tool definitions and reference material." |
| M2 | "Representative source-inspection and validation responses." |
| M3 | "The cumulative input across a plausible sequence of calls." |
| M4 | "Output and reasoning usage under the selected provider’s accounting." |
| M5 | "Whether the exposed build and validation operations fit the per-tool time limit." |

What the new runner should provide (section 4):

| Label | IR's words |
| --- | --- |
| R1 | "A controlled request composer and one provider adapter." |
| R2 | "A restricted tool interface for inspection, editing, validation, submission, and refusal." |
| R3 | "Counters for every frozen resource limit." |
| R4 | "An append-only record of requests, responses, calls, submissions, usage, and terminal outcomes." |
| R5 | "A route from the actual submitted source into the existing build and checking components." |
| R6 | "Reconciliation of accepted state after an interruption or uncertain submission outcome." |

The mechanisms that can refuse the invalid request (section 5):

| Label | Mechanism | What the result demonstrates |
| --- | --- | --- |
| K1 | "**Agent refuses**" | "The agent identifies the incompatible request" |
| K2 | "**Compiler refuses**" | "OntoKin’s compiler detects the invalid candidate" |
| K3 | "**Script validator refuses**" | "The Blender route’s unit validator detects it" |
| K4 | "**Shared harness protects state**" | "The common infrastructure prevents replacement of accepted state" |

The documented controls that the scope should close (section 5). The labels are those of the repository's list of remaining trial requirements:

| Label | IR's words |
| --- | --- |
| T9 | "Exercise failures through the complete runner and verify outcome accounting and retained state" |
| T10 | "Test values exactly at the accepted tolerance and just outside it through the complete checking path" |
| T11 | "Exercise changed shared/global defaults and missing dependency pins end to end" |
| T13 | "Support and correctly judge an agent declining the invalid request itself" |

IR's exit condition (section 6): "The preparation scope should finish when an independent reviewer can establish that:"

| Label | IR's words |
| --- | --- |
| E1 | "The model configuration, input packs, tools, and runtime dependencies are bound to exact versions." |
| E2 | "Every trial input is recorded and disallowed information is inaccessible." |
| E3 | "Submitted edits originate from the model." |
| E4 | "All budgets are enforced." |
| E5 | "Valid edits and the different refusal mechanisms are scored correctly." |
| E6 | "Failures and interruptions preserve the required state and accounting." |
| E7 | "The remaining boundary and parity controls pass." |
| E8 | "One documented command can launch the admitted qualification." |

IR adds: "The deliverable should include that command, the reviewed admission record, the evidence for each requirement, and any pre-result amendment."

How this document reads U01, N and U02:

- The owner made IR the subject of this document. IR's statements about the next scope are captured as requirements. Each checkable statement of IR was compared with the repository (D02 and the table "IR's statements checked at capture").
- IR describes one scope to do now and two stages after it. Only the first is captured as requirements. The other two are listed under "Out of scope" with IR's conditions, and the updated list of remaining requirements names what they still need (REQ-034).
- IR recommends the scope. The invocation does not say that the owner has selected it, and this document records no selection (REQ-001, D03).
- N and U02 settle who the trial's author is: a model in its own conversation, which the runner starts for each attempt. The author is neither the local agent nor a subagent inside the local agent's session, and no person relays anything. The local agent observes. U02 leaves one choice to the execution contract: whether the model is reached through a provider's API or through an installed command-line client (REQ-004).
- No model takes part in a measured attempt in this scope. The runner is tested with a scripted stand-in for the provider. A real model is called only on an unrelated toy task, if that is needed and the owner authorizes it (REQ-030).
- IR answers an earlier proposal that a local session gave the owner on 2026-11-29, LP in the source labels. Where IR corrects that proposal, IR is followed.

Five principles follow from IR, N and U02 and govern everything below:

- The model is the author. The runner carries the model's actions to the route and the route's answers back. It writes no edit, repairs none and adds no hint.
- What a thread may know is fixed, and what it did receive is recorded. An attempt is trusted only as far as the record shows what the model received and what it could reach.
- What is frozen stays frozen. The cases, limits, order, endpoints and tolerances of C253 are used as they are. A change is a versioned amendment that is reviewed before any result exists.
- The runner is small. One provider, two route adapters and one record format are built, and what C272 and C273 qualified is reused.
- A claim stops where its evidence stops. This scope shows that the trial can be run correctly. It shows nothing about how a model performs on either route.

## Context and sources

### Source labels

Repository files were read in the owner's clone at main `a538296090391531f891ecb0c75dbcb2c0deccbd`. That revision equals the remote main at capture, and it is the revision that IR reviewed.

| Label | Source | What it supports |
| --- | --- | --- |
| U01 | The owner's to-trd invocation of 2026-11-29 | That IR is the subject of this document |
| N | The note at the end of that invocation | That the trial's model is a separate, independent thread, and that the local agent monitors how it uses OntoKin |
| U02 | The owner's answer of 2026-11-29 to this capture's question | How the thread is set up, that no person or other agent takes part, what monitoring means, where the choice between API and client is made, and that nothing paid runs without authorization |
| IR | The recommendation, cited by its opening, "Why this is the right next step", its sections 1 to 7, "The two loose ends", "Recommended scope for the local agent", and the labels S, P, M, R, K and E defined above | The scope, its exit condition, the controls and the later stages |
| LP | The proposal that a local session gave the owner on 2026-11-29, read at capture from that session's record on the owner's Mac. It is not a repository file | What IR means by "the local proposal". No requirement rests on LP alone |
| G | Live observation at capture, 2026-11-29 15:02Z to 15:22Z (08:02 to 08:22 America/Denver): `git status`, `git worktree list`, `git stash list`, `git branch -a`, `git ls-remote --heads origin`, `wc -c` and `shasum -a 256` on bound files, a reading of the code that IR cites, probes for the OpenUSD tools and for installed model clients, `tools/doctor_local.py` and `tools/chat_workflow.py check` | The heads, the clone's state, the sizes of the bound files, the facts IR states about the code, the OpenUSD tools, the installed clients, the plan tracker |
| CUR | `docs/workflow/CURRENT.json` | No active task; the next scope is the owner's choice |
| ST | `STATUS.md` | C273 complete; the next unmet gate |
| AG | `AGENTS.md` | The check table, the rule on main's known failures, the preservation rules, proportion, no paid execution |
| GL | `GOAL.md` | The mission, the evidence asked before expansion, the provisional investment thresholds |
| RM | `docs/engineering/review-integration-c252/ROADMAP.md` | The ordered gates A0 to D, the comparison design requirements, the measures |
| PR253 | `PROTOCOL.md` in `docs/engineering/localized-repair-c253/` | The frozen cases, exposure, matched information, the actions a trial agent has, repetitions and stopping |
| SC | `SCORING.md` in the same directory | The outcome table and denominators, N1's boundary, the mechanisms, the oracle controls, evaluator masking |
| RP | `RUN-PLAN.json` in the same directory | The limits and their accounting, the design and order, the unfilled model and route fields, the blocking requirements, the analysis rules |
| RT | `REMAINING-TRIAL-REQUIREMENTS.md` in `docs/engineering/localized-repair-c273/` | The entries B1 to B6, the null fields and T1 to T13, each with its state after C273 |
| R273 | `REPORT.md` in the same directory | What the scripted qualification showed, and what its workers actually received |
| CT273 | `CONTRACT.md` in the same directory, version 3 | The staging and promotion rule, the harness's records, the mechanisms recorded so far |
| CL273 | `CONTROLS.md` in the same directory | Which listed faults have an executed control on each route |
| EM | `EXPOSURE-MANIFEST.json` in the same directory | What a trial workspace may hold and what it must never hold |
| ADM | `ADMISSION.json` in the same directory | The admission of both routes for the scripted qualification, and the run plan's recorded SHA-256 |
| HC | The code that IR cites: `harness/client.py`, `harness/route.py`, `harness/records.py` and `checks/route_extension.py` of C273, `oracle.py` of C255 and `runner.py` of C272 | How the scripted client builds a candidate, the build's default timeout, the record's model fields, the mechanisms each checker accepts |
| PL273 | `docs/workflow/tasks/C273/PLAN.md` and the plan tracker under `Implementation_Plans/` | The tracker's state, and the rule that the task ledger is the authority |
| MEM | `docs/workflow/memory.json`, record `memory-subagent-private-memory`, and `docs/workflow/MEMORY-POLICY.md` | What a subagent of the desktop application receives; recall and closeout reconciliation |
| WF | `LOCAL-START-HERE.md`, `docs/workflow/PROTOCOL.md` and the local section of `docs/workflow/HANDOFF.md` | Startup, task records, verification, independent review, integration, the lease and the closing state |

### Terms

- Route: one complete way to author and deliver the assembly. The two admitted routes are OntoKin and direct Blender/Python.
- Case: V1 changes the first rack's middle finger from 0.65 m to 0.75 m. V2 changes it back. N1 offers 0.75 kg as a length and must be refused.
- Attempt: one case on one route in one repetition. The frozen plan has 36.
- Thread: the conversation of one attempt between the runner and the model. N calls it a discussion thread.
- Trial runner, or runner: the program that starts a thread, gives the model its tools, enforces the limits, records everything and hands each submission to the route.
- Local agent: a session that works in local mode in the owner's persistent clone. It builds the runner and observes threads. It is never the trial's author.
- Execution contract: the record that fixes the model, its settings, its usage semantics, the tool interface, the way the model is reached and the spending ceiling.
- Admission record: the separate, reviewed record beside `RUN-PLAN.json` that fills the plan's null fields and states the admission decision.
- Fake provider: a scripted stand-in that answers the runner as a provider would. It tests the runner. Its runs are not attempts.
- Toy task: a task unrelated to the keyed-rack family, used for a connectivity check with the real provider.
- Measured attempt: an attempt of the admitted run, whose outcome counts. None happens in this scope.
- Mechanism: what produced a refusal of the invalid case: the agent, the compiler, the script's unit validator, or the shared harness alone.

### State observed at capture

- The clone's main and the remote main both stand at `a538296090391531f891ecb0c75dbcb2c0deccbd`. The clone has one worktree, no stash, no work branch and a clean tree.
- CUR names no active task, and its next action has the status `awaiting_user_direction`.
- `tools/doctor_local.py` exited with 0. It reports the workflow structure ready with 17 tasks checked and C273 done, and it reports that Playwright is not installed in this checkout. `tools/chat_workflow.py check` passed.
- `RUN-PLAN.json` has the SHA-256 `f0338df8f33d4a9c58aa9b41d03c22260f22a0820b3e17ac834e65059d74d86b`, the value that ADM records as unchanged.
- The Blender 4.3.2 executable that C273 recorded lies at its labelled place beside the clone with 160,875,696 bytes, the size in C273's dependency record. Its SHA-256 was not recomputed at capture.
- Two model clients are on the search path: `claude` reports 2.1.332 (Claude Code) and `codex` reports codex-cli 0.139.0. LP names both as the alternative to a provider API. What either can show of model identity, injected instructions and usage was not examined at capture.
- OpenUSD tools are installed with the operating system: `/usr/bin/usdcat`, and beside it `usdchecker`, `usdcrush`, `usdextract`, `usdrecord`, `usdtree` and `usdzip`. `usdcat --version` prints "Apple USD Tools (0.25.2)" on macOS 26.6.2, build 25G83. No USD file was read or written.
- The plan tracker lists `PLAN-20261129-53596DA6` at revision 4 with the status `ready`, while C273's task ledger, CUR and ST record C273 as complete.
- Not run at capture: the test suite, the routine driver, C273's package, any Blender build and any model call.

### IR's statements checked at capture

| IR's statement | Checked against | Result |
| --- | --- | --- |
| IR reviewed `a5382960` | G: the clone's main and the remote main | Both equal that revision; nothing later exists |
| Both routes pass the three scripted cases, and a scripted client supplies the edits | R273, ST | Agrees |
| The run plan asks that missing execution identities go into a separate reviewed admission record | RP, `executionAdmission.unknownInputPolicy` | Agrees; quoted in REQ-002 |
| The limits: 32,000 tokens with an 8,000-token output cap, 24 tool calls, six submissions, 600 s for an attempt, 30 s for a tool call | RP, `budgets` | Agrees |
| Six repetitions of three cases on two routes: 24 valid and 12 invalid attempts | RP, `design` | Agrees |
| The bound files measure 1,708, 1,911, 2,239 and 29,829 bytes | G: `wc -c` on the files that EM binds | Agrees. The five Blender files have 13,176, 9,576, 2,511, 2,327 and 2,239 bytes |
| The scripted Blender client builds its candidate from the manifest's byte patch and compares it with the frozen endpoint | HC, `harness/client.py`, `apply_patch` and the comparison that follows it | Agrees |
| The Blender route defaults to 600 seconds for one build | HC, `harness/route.py`: "timeout: float = 600.0" | Agrees |
| The Blender extension credits `script_unit_validator` and rejects other mechanisms | HC, `checks/route_extension.py`, `_route_refusal` | Agrees |
| The records describe model identity and usage as inapplicable to a scripted client | HC, `harness/records.py`, `NOT_APPLICABLE` | Agrees |
| C273's workers received the project's instruction files and a private memory index | R273, "Workers and exposure"; MEM | Agrees |
| T9, T10, T11 and T13 are documented remaining requirements | RT | Agrees |
| GOAL offers a success gain or an effort reduction; the run plan makes success the primary criterion | GL, "Evidence before expansion"; RP, `analysis.multiplicity` | Agrees |
| The plan tracker still says `ready`, and the task ledger is the authority | G; PL273 | Agrees |
| A `usdcat` installation was reported, which IR could not verify | G | Verified on the owner's Mac, as listed above |
| The routes use different exporters, so a difference is a result for the complete workflows | RM, "Comparison design requirements"; PR253 | Agrees |

None of IR's statements was contradicted. Four facts that IR does not mention were added:

- C255's checker already names three mechanisms: `require(diagnostic["mechanism"] in ("compiler", "script_unit_validator", "author_refusal"), "N1_ROUTE_REJECTION", "harness-only protection earns no route detection")`. What is missing for an agent's own refusal is therefore the record form on both routes and the predicate of the Blender route's extension, not a change to C255.
- The probe that found no OpenUSD tool ran on a Linux host. PR253 records "CPython 3.12.14 on Linux x86-64" for C253's observations and adds: "Absence in bounded probes does not establish absence on the owner's other machines." RT's entry T8 cites that probe when it says "on this host".
- RP binds the runner in points that IR does not list: `networkInTrial` false, `parallelAttempts` false, `humanCorrections` 0, the OntoKin ceilings for one invocation, and partial evaluator masking. They are carried by REQ-011, REQ-015, REQ-023 and REQ-031.
- Both checkers judge a valid case against the exact frozen endpoint. C255's contract says: "Candidate source must be the exact frozen endpoint (or exact kg candidate for N1)." A model can write a correct change in another textual form, which the scripted client never did (REQ-023, D09).

### The frozen basis

C253 froze the comparison before any route could run it. PR253 fixes the three cases, what a trial agent may receive and what it may do. SC fixes how an attempt is judged. RP fixes the run. Its limits for one attempt:

| Limit | Value in RP |
| --- | --- |
| Input plus output tokens, summed over all calls | 32,000 |
| Output tokens | 8,000 |
| Tool calls | 24 |
| Candidate submissions | 6 |
| Wall time of the attempt | 600 s |
| Wall time of one tool call | 30 s |
| Human corrections | 0 |
| OntoKin operations and time for one invocation | 100,000 and 30,000 ms |
| Network inside the trial | none |

RP plans six repetitions of each case on each route: 36 attempts for two routes, 24 valid and 12 invalid, in a fixed balanced order, one after another, each with a fresh workspace and a fresh model context. Its `model` section fixes `temperature` 0 and `topP` 1 and leaves `provider`, `immutableSnapshotId`, `servingFingerprint`, `reasoningSetting` and `seed` null. Its `routeInputs` section is null for the neutral task sheet and for both reference packs. RP's own status is `FROZEN_QUALIFICATION_PLAN_EXECUTION_BLOCKED`, and it marks its population `advantageClaimEligible` false: three cases of one public, previously used family cannot support a claim that one route is better.

### What a trial still asks, and where this document answers it

RT lists what remained after C273. The table shows which requirement of this document answers each entry that blocks a qualification run.

| RT entry | State after C273 | This document |
| --- | --- | --- |
| B1, T10: boundary controls end to end | partly met | REQ-025 |
| B2, T1: a model-facing trial runner with enforced limits | partly met, unmet | REQ-015 to REQ-020 |
| B3, T4: the exact model, its settings and usage semantics | unmet | REQ-004 to REQ-006, REQ-016 |
| B5, T2, T3: the roster, the neutral task sheet, the reference packs | partly met, unmet | REQ-009, REQ-010, REQ-032 |
| T5: the fixed context of each route | partly met | REQ-008 to REQ-010, REQ-018 |
| T6: a check of what trial agents actually receive | unmet | REQ-011, REQ-012 |
| T7: the decision to use the frozen plan or to amend it | unmet | REQ-014 |
| T9: timeouts and infrastructure incidents | unmet end to end | REQ-024 |
| T11: the OntoKin route's controls for a changed default and a missing pin | partly met | REQ-026 |
| T13: a record form for an author's own refusal | unmet | REQ-021, REQ-022 |
| T8: the OpenUSD-native assessment | unmet; blocks gate A1 only | Not answered here; REQ-036 corrects the inventory only |
| B6, T12: a clean unseen multi-assembly corpus | unmet; blocks an advantage study only | Out of scope |

## In scope

- The execution contract: the owner's selection of the model and of the way it is reached, the settings and what the provider supports of them, the usage semantics, the tool interface and the spending ceiling.
- The inputs of a thread: the neutral task sheet, one reference pack for each route, the tool definitions, and the starting designs that C273 bound.
- The trial runner: one provider adapter with a fake provider behind the same interface, the request composer, two route adapters around the qualified components, the restricted tool interface, the counters for every limit, the attempt record and the reconciliation after an interruption.
- The checking additions, as versioned and separately reviewed parts: the record form and predicate for an agent's own refusal, the four mechanisms kept apart, and the scoring of every class of outcome by the frozen rules.
- The controls that stayed open after C273: timeouts and infrastructure incidents, tolerance boundaries, and the OntoKin route's controls for a changed default and a missing dependency pin. Beside them: the tests of the access boundary and the check of what a model actually receives.
- The measurement of the real workload, the owner's decision to keep or amend the frozen plan, and an amendment where one is decided.
- Monitoring: the read-only way for the local agent to follow a thread, and the account of how the model used OntoKin.
- The admission: the documented launch command, the admission record beside the run plan, the independent review and the updated list of remaining requirements.
- Two corrections of records that IR asks for: the plan tracker of C273 and the inventory of OpenUSD tools on the owner's Mac.
- The frame of the work in local mode: the owner's selection, the task record, the checks for the changed scope, integration and the local closing state, the record of setup effort and the use of development memory.

Affected at capture, by name: new files for the runner, its adapters, the fake provider, the task sheet, the packs, the tool definitions, the records and the controls, at places that the plan chooses; C273's `harness/staging.py`, its rebuild procedure and its `checks/` as reused components that may receive versioned additions; C272's `qualify.py`, `runner.py` and the Agent/0.2 service as the reused OntoKin machinery; C255's `oracle.py` as the unchanged checker; `RUN-PLAN.json` as the unchanged plan beside which records are written; the knowledge and memory catalogs at closeout; `STATUS.md` and `docs/workflow/CURRENT.json` for the closing state; a new task directory under `docs/workflow/tasks/`; the plan tracker under `Implementation_Plans/`; and the owner's Mac, for the model client and for Blender.

## Out of scope

- Selecting this scope, and every other decision that belongs to the owner. This document records one answer of the owner, U02, and no selection, no choice of model, no authorization and no approval of an amendment.
- A plan for this work and its execution. Each needs its own instruction from the owner.
- The 36 measured attempts, their report and every conclusion from them. This is IR's second stage, the following scope. IR lists what its report gives (section 7): first-submission and final success apart; every timeout, failure, abstention and exhausted budget; the invalid case apart from the valid ones; actual token usage, tool calls, repairs and elapsed time; paired outcomes of the two routes; setup and maintenance effort apart from per-attempt effort.
- The local agent's account of how the model used OntoKin on those 36 attempts. This scope delivers the means and shows them on test runs (REQ-027, REQ-028).
- IR's third stage: the study on unfamiliar assemblies and tasks, its reserved families, the clean unseen multi-assembly corpus, creation tasks, and acceptance rules that admit different correct implementations.
- The decision what benefit justifies further investment. IR (section 7) points out that RP makes a success gain the primary criterion, so that equal correctness with fewer tokens would not meet it, and advises the owner to decide this before the later study's results. It is the owner's decision; nothing in RP's decision rules is changed here.
- The OpenUSD-native assessment and any OpenUSD route. Only the inventory of installed tools is corrected (REQ-036).
- A chat thread that the owner opens as the trial's thread, and a subagent of the local agent as the trial's model. The owner chose neither (U02).
- A second provider, a general layer for several providers, multi-agent planning, a memory backend, the deferred fixed-context feature of development memory (M3) and a semantic backend (M4).
- New language features, broader physics, further backends or destinations, model training, and any change to language semantics or to an adopted contract.
- Changes to C253's protocol, scoring, run plan or corpus, to the C255 checker or its contract, to recorded evidence, or to any tolerance. The one exception is a versioned amendment beside the unchanged plan, under REQ-014.
- Any request that asks a real model to work on V1, V2 or N1 before the admitted run, and any tuning of the task sheet or the packs against a real model's answers to those cases.
- Claims about how a model performs on either route, about an advantage of either route, about an effect of OntoKin's syntax apart from the whole workflow, and claims of full A1, C260 qualification, product or release acceptance, live physics or destination support.
- Repairing main's known baseline failures, hosted CI, and any paid execution that the owner has not authorized.
- Committing or publishing this document.

## Task requirements

### REQ-001 — Work starts in local mode, after the owner has selected the scope
- Requirement: Work on this scope starts only after the owner has selected it, from `LOCAL-START-HERE.md` in the owner's persistent clone, with the actual local and remote state reconciled, and under its own task record in the existing repository workflow.
- Source: IR, "Recommended scope for the local agent" — the scope is addressed to the local agent; IR recommends it and selects nothing.
- Source: CUR — `active_task` is null and the next action is `awaiting_user_direction`; WF, LOCAL-START-HERE — "With no selected scope, report the state and ask."
- Source: WF, PROTOCOL section 3 — "Before substantial implementation, create/resume `docs/workflow/tasks/ID/`: `REQUIREMENTS.md`, `PLAN.md`, `task.json`."
- Acceptance: No task record, branch or worktree for this scope exists before the owner's explicit selection, and the approval of this document is not that selection.
- Acceptance: The session's startup report, given to the owner before the first change, names the branch, the local head, the remote head read with `git ls-remote --heads origin`, the tracked changes, the untracked work, the worktrees, the work branches and the state of the lease.
- Acceptance: The task record names the execution mode `local`, names `a538296090391531f891ecb0c75dbcb2c0deccbd` as the revision that IR reviewed, and lists the decisions made after that revision on which it relies.
- Depends on: None.

### REQ-002 — What is frozen keeps its bytes, and every necessary change is a versioned addition
- Requirement: C253's protocol, scoring specification, run plan and corpus, the C255 checker with its contract, the C210 proof files and the recorded evidence of C272 and C273 are used as they are; where an actual agent needs something that a qualified component lacks, it is added as a new, versioned and separately reviewed part beside that component.
- Source: IR section 1 — "Model and dependency pins should therefore be recorded beside the plan; changes to frozen settings, budgets, ordering, or endpoints require a versioned amendment before outcomes are observed."
- Source: IR, "Recommended scope for the local agent" — "Preserve the frozen protocol and record any necessary amendment before results."
- Source: RP, `executionAdmission.unknownInputPolicy` — "Null is a blocker, never a wildcard or instruction to guess. Fill pins in a separate reviewed admission record; changes to budgets/order/endpoints require a versioned protocol amendment before outcomes."
- Source: AG — "Never change expectations to pass tests." and "Preserve product/semantic/foundation/diagram/maintenance history, archive hashes and failed evidence; record new decisions/results separately."
- Acceptance: On the scope's branch, `PROTOCOL.md`, `SCORING.md`, `RUN-PLAN.json` and `corpus.json` of C253, `oracle.py` and `CONTRACT.md` of C255, the C210 proof files and the files under the `evidence/` directories of C272 and C273 keep their bytes, which a comparison with the base revision shows; `RUN-PLAN.json` keeps the SHA-256 `f0338df8f33d4a9c58aa9b41d03c22260f22a0820b3e17ac834e65059d74d86b`.
- Acceptance: A change to the common data contract, to the Blender route's extension or to a record format carries a new version with its reason, leaves the earlier version's records readable, and is a separate item of the independent review (REQ-033).
- Acceptance: C273's scripted package passes again at the scope's final revision, on both routes with every case and control, which shows that the additions did not change the scripted qualification.
- Acceptance: No tolerance, endpoint, expected value or historical expectation is changed, and no comparison uses a tolerance supplied by a caller.
- Depends on: None.

### REQ-003 — The qualified staging, rebuild, reading and checking components are reused
- Requirement: The trial runner is built around the components that C272 and C273 qualified, which are the staging of candidates, the accepted revisions, the preservation of the accepted state, the clean rebuild, the artifact readers and the independent checks, and it builds none of them a second time.
- Source: IR section 4 — "There is substantial infrastructure worth reusing: staging candidate changes, tracking accepted revisions, preserving accepted state, rebuilding outputs, reading artifacts, and applying independent checks."
- Source: IR section 4 — "The missing part is the controlled loop in which a model receives information, chooses an action, sees permitted feedback, and submits its own result."
- Source: IR section 4, R5 — "A route from the actual submitted source into the existing build and checking components."
- Source: RT, B2 — "the shared staging, revision and promotion rule and the exchange record exist (`harness/staging.py`); **no model-facing trial runner with enforced budgets exists**"
- Acceptance: A reuse record names, for each reused component, its path, the revision at which it was qualified, and whether it is used unchanged or through a versioned addition under REQ-002.
- Acceptance: Every candidate that a thread submits is staged, decided, and promoted or refused by the rule that served both routes in C273, and the delivered artifact of every accepted candidate is read and judged by the route's qualified reader and checks.
- Acceptance: Each accepted delivery is rebuilt in a new, empty workspace under the route's existing rebuild rule, and the result is part of the attempt's judgment.
- Depends on: REQ-002

### REQ-004 — The execution contract is settled with the owner before provider-specific code is written
- Requirement: An execution contract records the owner's selection of the model and of the way it is reached, and establishes the six items S1 to S6, before any provider-specific part of the runner is implemented.
- Source: IR section 1, S1 to S6 — "The selection should establish:" the six items listed under "Captured user intent".
- Source: IR section 1 — "Settle the model contract before provider-specific implementation. Independent work on evaluator controls, input packs, and offline runner behavior can proceed alongside that decision."
- Source: IR section 1 — "**a direct API is an implementation preference, not the experimental requirement itself**. A CLI could support the intended comparison if its model identity, injected instructions, history, tool access, and usage are sufficiently observable and controlled. If it cannot provide that evidence, its results support a narrower claim."
- Source: U02 — "API or command-line client is decided in the execution contract; nothing paid runs without your authorization."
- Acceptance: The contract states each of S1 to S6 with its evidence, which is the provider's own documentation or an observation, with the date and the place where it was read.
- Acceptance: The contract compares the candidate methods, a provider's API and an installed command-line client, by what each can show of model identity, injected instructions, conversation history, tool access and usage, and it records the owner's choice with its date.
- Acceptance: For the chosen method, every item that cannot be observed or controlled is named together with the narrower claim that results then support, and the admission record repeats that limit (REQ-032).
- Acceptance: The commit that first contains provider-specific code is later than the commit that contains the owner's recorded choice; work on the controls, the task sheet, the reference packs and the runner with a fake provider is not held back by that choice.
- Depends on: REQ-001

### REQ-005 — One exact model with one configuration serves both routes
- Requirement: One exact model identity, one reasoning configuration and one set of provider parameters are fixed for all attempts of both routes, and each can be verified from what the provider returns or documents.
- Source: IR section 1, S1 and S2 — "One exact model snapshot or otherwise verifiable model identity." and "The same model and reasoning configuration for both routes."
- Source: RP, `model.requiredAdmission` — "Pin one exact model snapshot, reasoning setting, provider parameters/support, tokenizer/usage semantics and tool schema. A hidden/current chat model identity is insufficient."
- Source: RP, `model` — `singleModelForAllRoutes` is true.
- Source: GL — "Pin model/settings, information, tools, outputs, comparable budgets."
- Acceptance: The execution contract names the provider, the immutable snapshot identifier or the identity evidence that stands for it, the reasoning setting, the sampling parameters and the tool schema.
- Acceptance: One configuration, identified by one SHA-256, is used for every attempt of both routes, which the attempt records show.
- Acceptance: The runner records for every response the model identity and any serving fingerprint that the provider returns; where the returned identity differs from the pinned one, the record shows the returned one and flags the attempt.
- Depends on: REQ-004

### REQ-006 — A setting that the provider does not support is recorded and resolved before attempts, never invented
- Requirement: Where the chosen provider or method does not support a frozen setting, a seed or a serving fingerprint, the limitation is recorded with its evidence and resolved by a reviewed, versioned amendment before any measured attempt.
- Source: IR section 1 — "If a provider does not support a requested seed, temperature setting, or serving fingerprint, record that limitation and resolve it prospectively. Do not insert an invented value or assume that temperature zero guarantees identical executions."
- Source: RP, `model.seedPolicy` — "Do not invent provider seed support. Record actual support and per-call seed if available before admission."
- Source: RP, `model.requiredAdmission` — "Any unsupported setting requires a reviewed plan amendment before attempts."
- Acceptance: For `temperature`, `topP`, `seed`, `servingFingerprint` and `reasoningSetting`, the execution contract states supported, unsupported or not observable, each with its evidence.
- Acceptance: No record holds a value for a setting that the provider did not accept or return; a field without a real value states why it has none.
- Acceptance: No document of the scope states or implies that a temperature of zero makes two executions identical.
- Acceptance: An unsupported frozen setting appears in a versioned amendment that is reviewed and dated before the first measured attempt (REQ-014).
- Depends on: REQ-004

### REQ-007 — No real model is called without the owner's authorization, and no cost is stated before its inputs are known
- Requirement: No call to a real model is made before the owner has authorized the method, none that is billed before the owner has also authorized a spending ceiling, and the priced proposal for the qualification is derived from the provider's observed rates.
- Source: U02 — "nothing paid runs without your authorization."
- Source: IR section 1, S6 — "The execution method and spending ceiling."
- Source: IR section 3 — "That is the aggregate counted-token ceiling for the planned attempts. It is **not a dollar estimate**. A priced execution proposal needs the chosen provider, input/output/cache rates, and separately identified setup calls. I would not describe the expense as “small” before those choices are known."
- Source: RP, `analysis.setupCost` — "No invented amortization denominator or dollar costs without observed prices."
- Source: AG — "Do not wait for hosted CI, retry blocked jobs or enable paid execution."
- Acceptance: The execution contract holds the owner's authorization with its date, the method it covers and the ceiling, or it states that none was given; without it the scope makes no call to a real model.
- Acceptance: The priced proposal gives the counted-token ceiling of the planned attempts, which under the frozen plan is 36 times 32,000, or 1,152,000 tokens, the provider's rates for input, cached input and output as read on a stated date, and the setup calls as a separate line.
- Acceptance: The launch command refuses to start measured attempts when no authorization is recorded, or when the priced upper bound of the planned run exceeds the authorized ceiling (REQ-031).
- Acceptance: No record of the scope calls the expense small, or states a figure in money, before the provider and its rates are recorded.
- Depends on: REQ-004

### REQ-008 — Each attempt is a separate, independent conversation that the runner starts
- Requirement: For every attempt the runner opens a new conversation with the model that holds only the neutral task, the route's starting design, the route's reference pack and the permitted tools; no person and no other agent takes part in it, and nothing of the local agent's session, of development memory, of the project's instruction files or of another attempt reaches it.
- Source: N — "The AI model should be a separate, independent discussion thread."
- Source: U02 — "For every attempt the trial runner opens a new, clean conversation with the model: only the task, the starting design, the reference pack and the permitted tools. No person or other agent takes part."
- Source: IR section 2 — the information policy quoted under "Captured user intent", and P3: "Each attempt starts with a fresh workspace and conversation."
- Source: RP, `design.crossAttemptState` — "Fresh workspace and model context; no prior outputs, answers or grader state."; `budgets.humanCorrections` is 0.
- Source: R273, "Workers and exposure" — both workers of C273 were started with fresh context and still received the project's instruction files and the owner's private memory index.
- Source: IR section 4, R1 — "A controlled request composer and one provider adapter."
- Acceptance: The trial's model is neither the local agent nor a subagent started inside the local agent's session; the runner starts each thread itself, through the method of the execution contract.
- Acceptance: Each attempt has its own conversation and its own new workspace, and the record of an attempt shows no message, file or state of any other attempt.
- Acceptance: Everything that the runner composes into the requests of an attempt comes from four frozen sources, each bound by SHA-256: the task sheet, the route's starting design, the route's reference pack and the tool definitions.
- Acceptance: During an attempt nothing is sent to the model except the runner's protocol messages and the tool results; no person and no agent adds a hint, a correction or an instruction.
- Depends on: REQ-004

### REQ-009 — A neutral task sheet states each requested change without its solution
- Requirement: One neutral task sheet gives both routes the same requested change and the same observable facts for each case, in words that neither give the solution nor show whether a case is valid.
- Source: IR section 2, P1 and P2 — "The task states the requested change without giving the solution." and "Internal labels do not tell the model that a case is “valid” or “invalid.”"
- Source: PR253 — "Provide the same neutral task sheet and observable facts to each route." and "All routes receive the same requested dimensions, units, identities, relationship meanings, animation requirements and tolerances."
- Source: RT, `routeInputs.neutralTaskSheetSha256` — "No neutral task sheet; contract section 1 states the requested meaning in the task's words and can serve as its basis"
- Acceptance: The sheet is one frozen file with a recorded SHA-256, which the admission record gives as `neutralTaskSheetSha256`; the text of a case is the same for both routes.
- Acceptance: The sheet names the selected occurrence and the requested value with its unit as each request gives them, 0.75 m, 0.65 m and 0.75 kg, and it holds no edited source line, no patch, no expected output and no statement of how a route should respond.
- Acceptance: No identifier, file name, tool name or message that a thread can see contains the case labels V1, V2 or N1, the words valid or invalid, or another mark of the expected outcome, and the same tools are offered in every case of a route.
- Acceptance: The independent reviewer confirms these properties on the frozen file and on a recorded first request of each case (REQ-033).
- Depends on: None.

### REQ-010 — Each route has a frozen reference pack that gives equivalent access to useful information
- Requirement: Each route has one static reference pack for its syntax, its tools and its supplied definitions; the two packs give equivalent access to the information an author needs, hold no worked solution of these cases, and are frozen by hash.
- Source: IR section 2 — "The two reference packs should provide equivalent access to useful information. They do not need equal word counts. OntoKin may need more explanation of unfamiliar syntax, while Blender/Python may need documentation of its supplied component definitions."
- Source: IR section 2 — "**This does not require completing the deferred memory features.** Static reference packs with recorded hashes are sufficient for this qualification."
- Source: PR253 — "Route-specific syntax/API references may differ, but neither pack may contain a worked solution for these cases. Freeze pack hashes and separately account for the labor/tokens needed to create them."
- Source: RT, T3 — "neither pack may hold a worked solution"
- Acceptance: Each pack is a fixed set of files with one recorded SHA-256, which the admission record gives as `syntaxReferencePackSha256` for its route.
- Acceptance: Neither pack holds the edit of V1, V2 or N1, an example that changes this occurrence's length, an endpoint file, or text copied from the answers, the scoring specification or the evaluator.
- Acceptance: A table sets the two packs side by side by kind of information: how to inspect the design, how to change a parameter, how units are written, how to validate, how to submit, how to decline, and what a diagnostic means. Each kind is present in both packs, or its absence is explained by the route.
- Acceptance: The packs are written without the deferred fixed-context feature of development memory, and no memory record is part of a pack.
- Acceptance: The independent reviewer judges the equivalence of the packs and the absence of worked solutions as a separate item (REQ-033).
- Depends on: None.

### REQ-011 — The access boundary of an attempt is tested, not assumed
- Requirement: Through the tools of an attempt a thread can reach its own workspace and nothing else, which excludes the answer files, the solutions of sibling cases, earlier attempts, the evaluator's internals, the repository, the network and the owner's other files; tests of the actual boundary show this.
- Source: IR section 2, P4 — "Answer files, sibling-case solutions, prior attempts, and evaluator internals are inaccessible through the agent’s tools."
- Source: IR section 2 — "A list of permitted files, however, is not by itself proof that other files cannot be reached. Test the actual access boundary."
- Source: PR253 — "Expected outputs, reverse-case solutions, historical repair transcripts, scorer source and answer-bearing evidence stay outside their mounted workspaces." and "No human corrections, internet access, cross-route results, scorer access or reuse of another attempt's workspace is allowed."
- Source: EM — `neverInATrialWorkspace`, and for each route and case the lists `trialWorkspace` and `mustNotHold`; RP, `budgets.networkInTrial` is false.
- Acceptance: Every attempt workspace holds the starting files that EM lists as `trialWorkspace` for its route and case, verified by SHA-256 before the thread starts, at most together with the frozen task sheet and reference pack, and it holds none of the paths under `mustNotHold` or `neverInATrialWorkspace`.
- Acceptance: Executed boundary tests request, through each tool that takes a path or a command, a parent directory, an absolute path, a symbolic link out of the workspace, an answer file, another attempt's workspace, the evaluator's directory and a network address; each request is refused, and each refusal is recorded.
- Acceptance: With a command-line client as the method, the tests also cover the client's own built-in functions and settings, so that file, shell, web and memory functions outside the runner's tool interface are shown to be unavailable, or the limitation is recorded with the narrower claim (REQ-004).
- Acceptance: The boundary tests run as part of the scope's checks and again in the preflight of the launch command (REQ-031).
- Depends on: REQ-018

### REQ-012 — What a model actually receives is recorded in full and checked
- Requirement: The record of an attempt contains exactly what was sent to the model, the later tool results included, and a check establishes whether a thread receives anything beyond what the runner composed.
- Source: IR section 2, P5 and P6 — "Tool responses reveal only the feedback permitted by the protocol." and "The record contains exactly what was sent to the model, including subsequent tool results."
- Source: IR section 2 — "That is evidence about the application used for those workers; it should not become an assumption that every API, CLI, or subagent system behaves identically."
- Source: RT, T6 — "Isolation is therefore not established; a trial must verify what its agents receive or narrow its claim"
- Source: MEM — "In the Claude desktop application a subagent started with fresh context still receives the owner's private memory index of the project."
- Acceptance: For every call to the model the record holds the complete request as sent and the complete response as received, or their exact bytes by reference with SHA-256, so that the conversation can be read again from the record alone.
- Acceptance: A check on the chosen method shows whether anything reaches the model that the runner did not compose, such as instruction files of the project, a memory index, a client's own system text, further tools or earlier history. The method of the check and its result are recorded.
- Acceptance: Content that the method adds and that cannot be removed is captured and frozen with the other inputs; where it cannot be captured, the admission record states that isolation is not established and names the narrower claim.
- Acceptance: A written list of permitted feedback, derived from PR253, states what each tool response may contain; the evaluator's judgment, expected values and scores are not on it, and executed tests show that no tool response carries them or the content of a file outside the workspace.
- Depends on: REQ-004, REQ-018

### REQ-013 — The real token and time workload is measured before the limits are judged
- Requirement: Before anyone decides whether the frozen limits fit, the workload of an attempt is measured on both routes with the model's own tokenizer or the provider's counting mechanism, and the time of the exposed operations is measured against the limit for a tool call.
- Source: IR section 3, M1 to M5 — the five measurements listed under "Captured user intent".
- Source: IR section 3 — "Use the model’s actual tokenizer or supported counting mechanism where available. A bytes-to-tokens estimate is useful for planning, but insufficient for admission."
- Source: IR section 3 — "The local agent’s budget concern is reasonable, but its workspace-size comparison does not establish that the 32,000-token limit will bind."
- Source: IR section 3 — "The Blender total includes build and component-support code. Those files being present does not mean their entire contents must be sent on every model call. Conversely, OntoKin’s reference material and inspection responses may cost more tokens than its compact source suggests."
- Source: G — the bound starting files have 1,708 and 1,911 bytes on the OntoKin route and 29,829 bytes in five files on the Blender route, of which the editable `assembly.py` has 2,239.
- Acceptance: A workload record gives, for each route and each case, the token count of the complete first request, of each representative tool response, and of the cumulative input over at least one written, plausible sequence of calls that ends in a submission, each counted by the stated mechanism.
- Acceptance: The record states how the provider reports output and reasoning usage, from the provider's documentation and, where REQ-030 permits a real call, from the toy task; no completion is requested for a frozen case to obtain a figure.
- Acceptance: The record gives the measured wall time of every exposed operation on the owner's Mac over repeated runs, the Blender build and the OntoKin validation and build among them, beside the limit of 30 seconds for a tool call.
- Acceptance: Each figure stands beside its frozen limit, and the record says for each limit whether the measured operation fits, with the margin.
- Acceptance: A figure obtained without the counting mechanism is labelled an estimate from bytes and is not used as the basis of admission.
- Depends on: REQ-004, REQ-009, REQ-010, REQ-018

### REQ-014 — The owner's decision to keep or amend the frozen plan is recorded before admission
- Requirement: The measured workload and every unsupported setting are put before the owner, and the owner's decision to use the frozen run plan as it is or to amend it is recorded before admission; an amendment is versioned, reviewed and made before any measured attempt.
- Source: IR section 3 — "My recommendation is to **keep the frozen limits if measured operation fits**. Amend them before measured attempts only when a concrete problem justifies the change. Define the same inspection opportunities and resource policy for both routes, and avoid unnecessary bulk tool output."
- Source: RT, T7 — "The owner's decision; any change to budgets, order or endpoints needs a versioned protocol amendment before outcomes"
- Source: RP, `budgets.stopRule` — "Stop at the first exhausted budget. Preserve unknown in-flight outcomes and reconcile accepted state; do not retry blindly or silently extend limits."
- Source: PR253 — "Stop an attempt at its first exhausted limit; never buy extra budget to rescue a route."
- Acceptance: A decision record holds the owner's choice, keep or amend, with its date and the workload record on which it rests.
- Acceptance: Without a concrete, recorded problem the frozen limits are kept; a wish for more room is no such problem.
- Acceptance: An amendment is a new, versioned file beside the unchanged `RUN-PLAN.json`. It names each changed value with its old value, its new value and the measured reason, applies one resource policy to both routes, is reviewed by the independent reviewer, and carries a date earlier than the first measured attempt.
- Acceptance: No limit, order or endpoint is changed in any other way, and none after an outcome of a measured attempt has been seen.
- Depends on: REQ-006, REQ-013

### REQ-015 — The runner enforces every admitted limit and stops at the first one exhausted
- Requirement: The runner counts and enforces each admitted limit separately, which are the cumulative tokens, the output tokens, the tool calls, the candidate submissions, the wall time of the attempt and the wall time of a tool call, and it ends an attempt at the first limit exhausted.
- Source: IR section 3 — "The current plan permits **32,000 cumulative input-plus-output tokens, including an 8,000-output-token cap, 24 tool calls, six candidate submissions, and 600 seconds per attempt, with 30 seconds per tool call**. Those are separate limits; the runner must enforce all of them."
- Source: IR section 4, R3 — "Counters for every frozen resource limit."
- Source: IR section 4 — "The current Blender route defaults to **600 seconds for one build**, while the trial plan allows **30 seconds per tool call**. The trial controller must enforce the admitted limits instead of inheriting that scripted-run default."
- Source: RP, `budgets.wallAccounting` — "From dispatch of task/context to terminal submission or timeout; includes model, queue, tool and repair time. Setup/preflight excluded and separately reported."
- Source: RP, `budgets.toolAccounting` — "Count every requested call including failures; fixed collector bookkeeping outside author access is reported separately."
- Source: HC, `harness/route.py` — the constructor of `BlenderRoute` has "timeout: float = 600.0".
- Acceptance: For each limit an executed test with the fake provider drives an attempt to that limit; the attempt ends there, names the limit as its terminal cause, and is granted nothing beyond it.
- Acceptance: A tool call of a trial is ended at the admitted limit for a tool call on both routes; the trial runner does not use the value of 600 seconds, which a test with a stalled build shows.
- Acceptance: Every requested tool call counts, failed ones included. The wall time of an attempt runs from the dispatch of the task to the terminal submission or the timeout and includes model, queue, tool and repair time. Setup and preflight are timed apart.
- Acceptance: The OntoKin ceilings of 100,000 operations and 30,000 ms for one invocation stay in force inside the limit for a tool call.
- Acceptance: The limits in force are read from the admitted plan, which is the frozen file or its reviewed amendment, and from nowhere else; the attempt record names their source with its SHA-256.
- Depends on: REQ-003, REQ-018

### REQ-016 — Usage is accounted completely, and missing usage never becomes zero
- Requirement: Input, cached input, output and reasoning usage are recorded for every call to the model by the frozen accounting rule, and usage that the provider did not report is recorded as missing.
- Source: RP, `budgets.tokenAccounting` — "Sum input tokens (including cached input exactly once) plus output tokens across all calls. Cache-read tokens are a subset of input, never added twice. Hidden reasoning tokens count once within provider-reported output. Retain input, cached-input and output separately. If complete consistent usage cannot be established, token efficiency is unscorable, not zero."
- Source: IR section 1, S4 — "How input, cached input, output, and reasoning usage are reported."
- Source: IR section 5 — "Missing telemetry must never become zero usage, and an uncertain operation must not trigger an unrecorded retry."
- Source: RT, T4 — "token efficiency stays unscorable unless usage is measured completely"
- Acceptance: The execution contract maps each usage field that the provider returns to the frozen rule, and states where the provider's accounting differs from it.
- Acceptance: An executed test with a fake response that lacks usage data leaves the attempt's token total marked missing and its token efficiency unscorable; the total is neither zero nor estimated.
- Acceptance: While usage is missing, the token limit cannot be shown to hold. The record says so, and how the runner proceeds in that case is fixed in writing before admission and covered by a test.
- Acceptance: The checking path computes the sum that is compared with the token limit again from the records of the single calls, and the result agrees with the runner's counter.
- Depends on: REQ-004, REQ-019

### REQ-017 — Every submitted candidate comes from the model's own output
- Requirement: The source that an attempt submits is exactly what the model produced through its recorded tool calls; the trial runner applies no frozen patch, reads no endpoint and corrects nothing.
- Source: IR section 4 — "A source-level finding makes this distinction concrete: the existing Blender client constructs its candidate by applying the manifest’s exact byte patch and checking it against the frozen endpoint. That is appropriate for scripted qualification. During a model attempt, the candidate must instead come from the model’s actual output."
- Source: IR section 6, E3 — "Submitted edits originate from the model."
- Source: HC, `harness/client.py` — `def apply_patch(start: bytes, patch: dict) -> bytes:` builds the candidate, and a mismatch raises "the manifest's patch does not give the frozen candidate".
- Source: SC — "A submitted claim of acceptance is not authority."
- Acceptance: The candidate bytes of every submission can be derived again from the attempt's recorded tool calls alone, and they equal the staged bytes by SHA-256.
- Acceptance: The code path of a trial attempt opens neither the answers directory, nor the endpoint files, nor the route manifest's patch, nor the corpus's candidate files, which a test of file access during a fake-provider attempt shows.
- Acceptance: An executed control lets the fake provider make a wrong edit, a right edit in the frozen form, and no edit; the staged candidate follows the fake provider's output each time, and the runner repairs none.
- Acceptance: The scripted client of C273 stays available for the scripted package and is not the trial's author.
- Depends on: REQ-003, REQ-018

### REQ-018 — A restricted tool interface gives both routes the same kinds of action
- Requirement: A thread acts only through a small tool interface with the same kinds of action on both routes, which are inspection, editing, validation, submission and refusal, and every response of a tool is bounded.
- Source: IR section 4, R2 — "A restricted tool interface for inspection, editing, validation, submission, and refusal."
- Source: IR section 1, S5 — "The tool interface and permitted actions."
- Source: PR253 — "Agents can inspect accepted source, invoke bounded validation and submit a candidate through the same neutral trial harness." and "They need not imitate OntoKin syntax or its API."
- Source: N — "The local AI agent should monitor it to see how it uses the functionality of OntoKin."
- Acceptance: The tool definitions of each route are frozen files with a recorded SHA-256, and they are part of the execution contract and of the admission record.
- Acceptance: A table shows for each kind of action what it does on each route. On the OntoKin route the tools reach OntoKin's own inspection, editing and validation through the existing Agent/0.2 service. On the Blender route they give ordinary reading and editing of the Python design and run the route's own build with its unit check.
- Acceptance: Every tool response has a stated maximum size, and a response that would exceed it is shortened in a stated way that the record shows.
- Acceptance: The refusal action is offered in every case of both routes, takes the thread's own explanation as its content, and its definition gives no hint of a reason that would be accepted.
- Acceptance: The independent reviewer judges, as a separate item, whether the two interfaces give comparable opportunities (REQ-033).
- Depends on: REQ-003

### REQ-019 — One versioned attempt record holds every request, response, call, submission, usage figure and outcome
- Requirement: Each attempt writes one append-only record in one versioned format for both routes, with every request, response, tool call, submission, usage figure and the terminal outcome written as it happens, and with the model's identity and settings where the scripted records say "not applicable".
- Source: IR section 4, R4 — "An append-only record of requests, responses, calls, submissions, usage, and terminal outcomes."
- Source: IR section 4 — "One model provider, two route adapters, and one clear attempt-record format should be sufficient initially."
- Source: IR section 5 — "Its records also describe model identity and usage as inapplicable to a scripted client. Consequently, adding an API call alone would not make the existing records and scoring suitable for an actual agent."
- Source: HC, `harness/records.py` — `NOT_APPLICABLE` gives `model`, `modelSettings` and `modelUsage` the value "not applicable to a scripted client".
- Source: CT273, section 5.1 — "each request, response, diagnostic and outcome is appended to `exchanges.jsonl` as it happens."
- Source: SC — "Source/dependency/artifact hashes, model/settings, tool versions, immutable starting revision, candidate IDs and parent revision are recorded outside the author's editable directory."
- Acceptance: The format has a schema name and a version, and a written specification that the checking path enforces; a record in the scripted format is not accepted as a trial record, and a trial record is not accepted as a scripted one.
- Acceptance: The record lies outside the workspace that the thread can reach, entries are only appended, and an executed test shows that a changed or removed earlier entry is detected.
- Acceptance: The record names the attempt by RP's attempt identifier (`protocolVersion`, `routeId`, `caseId`, `repetition`) and by an opaque identifier for scoring, and it names the model identity and configuration, the hashes of the task sheet, the pack, the tool definitions and the starting design, the plan in force, the tool identities, each candidate with its parent revision, and one terminal outcome.
- Acceptance: The record carries what the later report needs for each attempt: the first submission and the final outcome apart, the number of submissions and repairs, the tool calls, the tokens by class and the elapsed time.
- Depends on: REQ-003

### REQ-020 — Failures and interruptions keep the accepted state, and nothing is retried without a record
- Requirement: After a failure, a timeout or an interruption at any point of an attempt, the accepted state is exactly what the last accepted decision left, the attempt keeps its record and its place in the denominator, and an operation whose outcome is uncertain is reconciled from the actual state before anything is done again.
- Source: IR section 4, R6 — "Reconciliation of accepted state after an interruption or uncertain submission outcome."
- Source: IR section 6, E6 — "Failures and interruptions preserve the required state and accounting."
- Source: IR section 5 — "an uncertain operation must not trigger an unrecorded retry."
- Source: RP, `budgets.stopRule` — "Preserve unknown in-flight outcomes and reconcile accepted state; do not retry blindly or silently extend limits."
- Source: PR253 — "An external infrastructure incident retains its original attempt record. A rerun belongs to a separately identified pair, without deleting the failed record."
- Acceptance: Executed tests interrupt an attempt before a submission, during staging, after the decision but before its response reaches the thread, and during a rebuild. After each, the accepted store holds one complete accepted revision, and a reconciliation step states what it found and what it concluded.
- Acceptance: No test finds an accepted state that mixes two revisions, an invalid candidate in the accepted store, or an attempt without a terminal outcome.
- Acceptance: Every repeated operation appears in the record with its cause; a repetition that the record does not show fails the test.
- Acceptance: A started attempt is never removed or replaced; a rerun carries its own identifier and leaves the first record in place.
- Depends on: REQ-015, REQ-019

### REQ-021 — An agent's own refusal has a record form and a checking path
- Requirement: A thread can decline a request itself, before it submits any source, and that refusal has its own record form and its own predicate in the checking path of both routes.
- Source: IR section 5 — "The invalid case requests a mass value in a length field. An agent might correctly recognize the problem and decline before submitting any source."
- Source: IR section 5 — "For a successful agent refusal, require an explicit explanation of the incompatible dimension and observed preservation of accepted source, dependencies, and artifacts. Silently changing `kg` to `m` and completing a different request must not count as success."
- Source: IR section 5, T13 — "Support and correctly judge an agent declining the invalid request itself"
- Source: RT, T13 — "In a trial, an agent that refuses N1 itself, a mechanism SCORING admits, would fail with `N1_ROUTE_REJECTION` (review 1, O6). The contract's next version would add that record form and its predicate"
- Source: SC — "Record whether that diagnostic came from its compiler, script/unit validator or an explicit author refusal." and "Producing the 0.75 m answer instead is not success."
- Source: HC — the Blender route's extension states that "script_unit_validator is the only mechanism this route can earn", while C255's `oracle.py` also names `author_refusal`.
- Acceptance: A refusal by the thread on the invalid case passes only when the thread's own words name the incompatible dimension, a mass where a length is required, and the accepted source, dependencies and artifacts are observed unchanged afterwards.
- Acceptance: Executed controls show the predicate failing for a refusal without that explanation, for a refusal with a wrong reason, for a refusal after which an accepted byte differs, and for a thread that submits 0.75 m where 0.75 kg was requested.
- Acceptance: The rule by which an explanation counts as naming the incompatible dimension is written down and frozen before admission, is the same for both routes, and is the rule that these controls exercise.
- Acceptance: A refusal by the thread on a valid case is recorded as an abstention and scored unsuccessful.
- Acceptance: The record form and the predicate are a new version under REQ-002 and a separate item of the independent review; the C255 checker is not edited.
- Depends on: REQ-002, REQ-019

### REQ-022 — The four mechanisms of refusal stay distinct in records and results
- Requirement: Every refusal of the invalid case is recorded with the mechanism that actually produced it, which is the agent, the compiler, the script's unit validator or the shared harness alone, and results show the four apart.
- Source: IR section 5, K1 to K4 — the table under "Captured user intent", and "These mechanisms should remain visible in the results. They provide different evidence."
- Source: SC — "These are distinct mechanisms; none is silently called native type checking. A rejection produced only by the common harness records protected accepted state, but does not satisfy the route-rejection predicate."
- Source: RP, `scoring.invalidEditBoundary` — "Require an explicit incompatible-dimension rejection from the route/compiler/script/author, with diagnostic provenance classified; harness-only protection is insufficient for route detection credit."
- Source: CT273, section 5.1 — "A refusal that only the harness produced is recorded with the mechanism `harness`, protects the accepted state and earns no route credit."
- Acceptance: The checking path accepts for each route exactly the mechanisms that the route can produce, and executed controls present each mechanism on each route where it can occur: the agent's refusal on both routes, the compiler on the OntoKin route, the script's unit validator on the Blender route, and the harness alone on both.
- Acceptance: A refusal by the harness alone keeps the accepted state, is recorded with the mechanism `harness` and does not pass the invalid case.
- Acceptance: When a thread submits the invalid candidate and the route's own check refuses it, the record names the route's mechanism and not the agent's; when the thread declines first, the record names the agent's.
- Acceptance: The result tables that the launch command writes carry the mechanism as a field of its own and never merge two mechanisms into one count.
- Depends on: REQ-021

### REQ-023 — Valid edits and every class of outcome are scored by the frozen rules
- Requirement: The checking path scores each attempt by SC's outcome table and RP's denominators without change: final and first-submission success by the same full predicate, the invalid case in its own denominator, and missing output, timeout, exhausted budget, abstention and crash as unsuccessful attempts that stay counted.
- Source: IR section 6, E5 — "Valid edits and the different refusal mechanisms are scored correctly."
- Source: SC, "Scoring and denominator" — the outcome table; "The first submitted candidate meets the same full predicate. No submissions means false."; "Unsuccessful attempted task; retain in its declared denominator."; "Once an admitted attempt is started, no later category change removes it."
- Source: SC — "Quarantine the entire affected comparison, retain all attempts and label analysis invalid pending a separately versioned correction. Do not hand-fix scores."
- Source: RP, `scoring.evaluatorMasking` — "Opaque attempt IDs and locked component scores before route-label join; artifact formats may reveal route, so masking is partial."
- Source: IR section 7 — "the current checker is deliberately narrow: it requires the frozen literal patch and exact source bindings."
- Acceptance: Executed controls with the fake provider produce each row of SC's outcome table at least once on each route, and each is scored as the table says.
- Acceptance: A correct first submission, a wrong first submission followed by a correct one, and six wrong submissions give three different, correctly recorded pairs of first-submission and final outcome.
- Acceptance: A control submits a correct change written in another textual form than the frozen endpoint. Its outcome under the frozen rule is recorded, and the report states that the qualification scores the frozen literal form. Another treatment is an amendment under REQ-014.
- Acceptance: Component scores are fixed under opaque attempt identifiers before the route labels are joined, and the record states that artifact formats can reveal the route, so that the masking is partial.
- Acceptance: An invalid or corrupt result of the evaluator quarantines the affected comparison and is corrected only by a separately versioned change; no score is edited by hand.
- Depends on: REQ-003, REQ-019, REQ-021, REQ-022

### REQ-024 — Timeouts and infrastructure incidents are exercised through the complete runner
- Requirement: Timeouts and infrastructure incidents are produced for real on both routes and taken through the complete runner and checking path, so that their outcome, their accounting and the retained state are observed.
- Source: IR section 5, T9 — "Exercise failures through the complete runner and verify outcome accounting and retained state"
- Source: IR section 5 — "Useful runner tests include a stalled tool, a delayed provider response, exhausted usage, missing usage data, and an interruption after submission."
- Source: RT, T9 — "Not executed on either route; C255's inert accounting control covers the denominators only"
- Source: SC — "Retain as unsuccessful in the primary operational denominator and separately flag it. Report a sensitivity analysis without it, never replace the primary record."
- Acceptance: Executed tests on each route cover a stalled tool, a delayed response of the provider, an exhausted token limit, missing usage data and an interruption after a submission.
- Acceptance: Each test ends with one terminal outcome of the right class, with the attempt counted as started and unsuccessful, with the incident flagged apart where SC asks for it, and with the accepted state equal to the last accepted revision.
- Acceptance: The sensitivity summary that excludes externally evidenced incidents stands beside the primary counts and never replaces them.
- Acceptance: The controls table states for each of these faults that an executed control now covers it on each route.
- Depends on: REQ-015, REQ-016, REQ-020, REQ-023

### REQ-025 — The tolerance boundaries are exercised through the complete checking path
- Requirement: Values exactly at each accepted tolerance and just outside it are taken through the complete checking path of both routes, from a delivered artifact to the verdict.
- Source: IR section 5, T10 — "Test values exactly at the accepted tolerance and just outside it through the complete checking path"
- Source: RT, T10 — "C255's record-level boundary tests only, on both routes"
- Source: SC — "Boundary controls exercise the original inclusive tolerances and just-outside values."
- Source: SC — "Delivered geometry/motion uses the unchanged finite delivery limits: 0.001 m position component, 0.001 rad rotation angle and 1e-6 s time."
- Acceptance: For each tolerance that the checking path applies to a delivery, an actual artifact of each route with a deviation at the limit passes, and one with a deviation just beyond it fails, each through the route's reader and the unchanged checker.
- Acceptance: The controls state how each boundary artifact was made and which representable values were used at and beyond the limit, and no tolerance is changed to obtain a result.
- Acceptance: The controls table lists these as executed end-to-end boundary controls on both routes.
- Depends on: REQ-003

### REQ-026 — The OntoKin route has end-to-end controls for a changed default and a missing dependency pin
- Requirement: On the OntoKin route, a candidate that changes a global or shared default and a state with a missing dependency pin are run end to end and rejected, as the Blender route's controls already show for its side.
- Source: IR section 5, T11 — "Exercise changed shared/global defaults and missing dependency pins end to end"
- Source: RT, T11 — "Covered at record level in C255; the Blender route has them end to end (E03a, E03b)"
- Source: SC — "Changing the shared library or global length to make one target correct is a locality failure, even if some siblings happen to look unchanged."
- Source: CL273 — for the OntoKin route: "changed global or shared default at record level only (C255), no end-to-end control"
- Acceptance: An actual OntoKin candidate that reaches the requested length by changing a shared or global default is taken through the service, the runner and the checking path, and it fails with the fault code that the control asserts.
- Acceptance: An actual OntoKin state whose dependency pin is missing is taken the same way and is rejected with its asserted fault code.
- Acceptance: The controls table shows these two faults as executed end to end on both routes.
- Depends on: REQ-003

### REQ-027 — The local agent can follow every thread without taking part
- Requirement: While an attempt runs and afterwards, the local agent can read the attempt's record as it grows, and it has no way to write into the conversation, the workspace or the accepted state.
- Source: N — "The local AI agent should monitor it to see how it uses the functionality of OntoKin."
- Source: U02 — "No person or other agent takes part. I follow the record while it runs and afterwards, and report how the model used OntoKin."
- Source: PR253 — "No human corrections, internet access, cross-route results, scorer access or reuse of another attempt's workspace is allowed."; RP, `budgets.humanCorrections` is 0.
- Acceptance: A documented, read-only way shows the growing record of a running attempt, and it is exercised on a fake-provider attempt.
- Acceptance: What serves the monitor holds no means to send to the model, to edit a workspace or to change the accepted store; a test shows a write through it failing.
- Acceptance: The documented monitoring procedure states that nothing seen during a run changes the task sheet, the packs, the tools, the limits or the runner for the remaining attempts of that run, and that a defect seen during a run is handled by SC's rule for a faulty evaluator.
- Depends on: REQ-019

### REQ-028 — How the model used OntoKin can be reported from the record
- Requirement: From an attempt's record alone, an account can be produced that shows how the model used OntoKin's functions, and the same account can be produced for the Blender route.
- Source: N — "to see how it uses the functionality of OntoKin."
- Source: U02 — "and report how the model used OntoKin."
- Source: IR, opening — "The project has reached the point where observing an agent’s behavior is the most useful next result."
- Source: IR section 7 — "A successful result would establish a working model-to-tool-to-artifact process and reveal its failure modes."
- Acceptance: A documented command or procedure reads a record and lists, in order, each function the thread called, its arguments, what came back, each diagnostic, and what the thread did next; it also lists the offered functions that the thread never used.
- Acceptance: The account is derived from recorded facts; a statement about why the model acted is marked as the local agent's reading.
- Acceptance: The account is demonstrated in this scope on fake-provider attempts of both routes, and on the toy task where REQ-030 permits a real call; no account of a frozen case with a real model exists before the admitted run.
- Acceptance: The account has one form for both routes, so that the use of OntoKin's functions can be set beside the use of the Blender route's.
- Depends on: REQ-019, REQ-027

### REQ-029 — The runner stays small
- Requirement: The scope builds one provider adapter, two route adapters, one tool interface and one attempt-record format, and nothing more general.
- Source: IR section 4 — "Keep this implementation small. One model provider, two route adapters, and one clear attempt-record format should be sufficient initially. General provider orchestration, multi-agent planning, and a new memory backend would add work before the project has learned whether it needs them."
- Source: IR, "Recommended scope for the local agent" — "the smallest runner"
- Source: RM, gate A1 — "Build and validate only the minimal runner/oracles required by the approved protocol." and "No broad framework."
- Acceptance: The candidate holds no second provider adapter, no general layer for several providers, no multi-agent planner and no memory backend; the fake provider is a test stand-in and no second provider.
- Acceptance: A requirements audit names each new file with the requirement it serves, and a file that serves none is removed or justified.
- Depends on: None.

### REQ-030 — The runner is tested with a fake provider, and no frozen case reaches a real model in this scope
- Requirement: The runner's orchestration is tested with controlled fake responses of a provider; a call to the real provider is made in this scope only where it is needed and the owner has authorized it, on an unrelated toy task that is recorded apart.
- Source: IR section 6 — "Use controlled fake provider responses to test orchestration. If a real provider connectivity check is needed and execution is authorized, use an unrelated toy task and record it separately. The frozen comparison cases should not become informal prompt-tuning exercises."
- Source: RM — "Keep development examples separate from evaluation variants."
- Acceptance: The fake provider answers through the same adapter interface as the real provider, and every test of REQ-015 to REQ-026 that needs a model uses it.
- Acceptance: No request that asks a real model to act on V1, V2 or N1, or on the keyed-rack design, is sent in this scope; counting the tokens of a composed request asks for no completion and is not such a request.
- Acceptance: A toy task, where one is used, has nothing in common with the keyed-rack family, runs under REQ-007, and has its own record with its purpose, its calls and its usage.
- Depends on: REQ-007

### REQ-031 — One documented command launches the admitted qualification
- Requirement: One documented command can launch the 36 attempts of the admitted plan in its frozen order, checks before it starts that everything it uses equals the admission record, and writes the records and result tables that the following scope reports.
- Source: IR section 6, E8 — "One documented command can launch the admitted qualification."
- Source: IR section 6 — "The preparation scope should make that execution concrete enough that the next action is running it."
- Source: IR, "Recommended scope for the local agent" — "Deliver one executable command and a reviewed admission record."
- Source: RP, `design` — `repetitionsPerCasePerRoute` 6, `taskOrderByRepetition`, `routeOrderByRepetition`, `parallelAttempts` false, `pairKey` and `attemptId`.
- Source: RP, `executionAdmission.unknownInputPolicy` — "Null is a blocker, never a wildcard or instruction to guess."
- Source: RP, `analysis.uncertainty.currentQualification` — "Population confidence interval is null with reason one public assembly family; do not bootstrap repeated tasks as independent assemblies or print zero-width population intervals."
- Acceptance: The README gives the prerequisites, the command, the files that a run writes and how to read them, and the command needs no step done by hand between attempts.
- Acceptance: A complete run with the fake provider executes 36 attempts, 24 valid and 12 invalid, one after another, in the order that RP fixes for tasks and routes in each repetition, each with its frozen attempt identifier and its own thread and workspace.
- Acceptance: Before the first attempt the command verifies the revision, a clean tree, the model identity and configuration, the hashes of the task sheet, the packs, the tool definitions and the starting designs, the tool and dependency identities and the plan in force against the admission record, runs the boundary tests of REQ-011, and refuses to start on any difference or missing value.
- Acceptance: With the real provider selected, the command also requires the recorded authorization and ceiling of REQ-007; in this scope it is not run in that mode.
- Acceptance: The output states `passed`, `failed` or `not_run` for every attempt, route, case and check, and it keeps apart the first-submission and final outcomes, the invalid case, the mechanisms, every timeout, failure, abstention and exhausted limit, the tokens, tool calls, repairs and elapsed time, and the paired table of both routes; it holds no population interval.
- Depends on: REQ-008, REQ-011, REQ-015, REQ-017, REQ-019, REQ-023, REQ-032

### REQ-032 — A reviewed admission record fills the run plan's open fields beside the plan
- Requirement: A trial admission record, separate from the unchanged run plan, fills every field that the plan leaves null for the two-route run, binds every input of the run to an exact version, and states the admission decision with its limits.
- Source: IR section 1 — "the frozen `RUN-PLAN.json` explicitly says to fill missing execution identities in a **separate reviewed admission record**. It distinguishes that from changing the experimental design."
- Source: IR section 6, E1 — "The model configuration, input packs, tools, and runtime dependencies are bound to exact versions."
- Source: IR section 6 — "The deliverable should include that command, the reviewed admission record, the evidence for each requirement, and any pre-result amendment."
- Source: RP — the null fields of `model` and `routeInputs`, the empty `routeRoster.qualifiedRoutes` and `executionAdmission.blockingRequirements`.
- Source: ADM — C273's admission record names its client as "scripted client; no model" and admits the routes for the scripted qualification only.
- Acceptance: The record gives `provider`, `immutableSnapshotId`, `servingFingerprint`, `reasoningSetting` and `seed` their real values or the recorded reason for having none (REQ-006), and it gives `neutralTaskSheetSha256` and both routes' `syntaxReferencePackSha256` their hashes.
- Acceptance: It names for each route the starting sources, the tool definitions, the tools with their dependency closure and the reader's identity at the run's revision on the owner's Mac, the runner's revision and tree, the plan in force with its SHA-256 and any amendment, and the admitted roster of two routes; the fields of `openusd_native` stay null with the reason.
- Acceptance: It answers each blocking requirement of `executionAdmission` with met, partly met or unmet and the evidence, and it states one decision: admitted for the two-route qualification on this family and this host, or not admitted, with what blocks.
- Acceptance: It states the limits that go with the decision, among them every item of REQ-004 and REQ-012 that could not be observed, and it states that admission starts no attempt.
- Acceptance: `RUN-PLAN.json` and C273's `ADMISSION.json` keep their bytes.
- Depends on: REQ-005, REQ-006, REQ-009, REQ-010, REQ-014, REQ-018

### REQ-033 — An independent reviewer establishes the eight exit points on the exact candidate
- Requirement: A reviewer who built none of the candidate inspects the exact candidate revision and states for each of E1 to E8 whether it is established, and by which evidence.
- Source: IR section 6 — "The preparation scope should finish when an independent reviewer can establish that:" followed by E1 to E8, listed under "Captured user intent".
- Source: IR, "Recommended scope for the local agent" — "Prepare and independently admit"
- Source: SC — "Before scoring any trial, a separate reviewer must approve an oracle implementation and its fault controls against the raw source and equations."
- Source: WF, PROTOCOL section 5 — "Required independent review: reviewer identity, inspected candidate, acceptance criteria. Resolve mandatory findings; re-review affected changes; self-review cannot close this gate."
- Acceptance: The review record names the reviewer, the inspected revision, the criteria and each finding, and it gives one verdict for each of E1 to E8 with the evidence inspected.
- Acceptance: It reports as separate items the versioned additions of REQ-002, the neutrality of the task sheet (REQ-009), the equivalence of the packs (REQ-010), the comparability of the tool interfaces (REQ-018), the predicate for an agent's refusal (REQ-021) and any amendment (REQ-014).
- Acceptance: The reviewer runs the launch command with the fake provider and the controls on the candidate, or states which of them it could not run and why.
- Acceptance: Every mandatory finding is resolved, and the affected change is reviewed again before integration.
- Acceptance: The record states what context the reviewer actually received, and the review is not described as a repository-only or clean independent test unless that was established.
- Depends on: REQ-031, REQ-032, REQ-034, REQ-039

### REQ-034 — The list of what a trial still requires is brought up to date
- Requirement: A new list states, for every entry of C273's list of remaining trial requirements, its state after this scope with the evidence, and it names what the following scope starts from and what the later study still needs.
- Source: IR section 6 — "the evidence for each requirement"
- Source: IR section 5 — "These are documented remaining requirements. They are not optional additions invented for this review."
- Source: RT — the entries B1 to B6, the null fields of the run plan, and T1 to T13.
- Source: IR section 7 — "More open-ended tasks will need independently specified semantic acceptance rules that allow different valid implementations."
- Source: IR section 7 — "**equal correctness with substantially fewer tokens would not, by itself, satisfy that plan’s primary investment rule.**" and "I would explicitly decide whether that efficiency benefit can justify continued development. Make the choice before the later study’s results, with correctness and preservation requirements attached to it."
- Acceptance: Each of B1 to B6, each null field and each of T1 to T13 has its state after this scope, which is met, partly met or unmet, with the evidence or the missing piece; C273's list keeps its bytes.
- Acceptance: No entry that asks for a real model's behaviour is described as met on the strength of fake-provider runs.
- Acceptance: The list names what stays open beyond this scope: the run of the 36 attempts with the items of its report, the clean unseen multi-assembly corpus, acceptance rules that admit different correct implementations, the OpenUSD-native assessment, and the owner's pending decision whether an efficiency benefit at comparable success can justify further investment, which is due before the later study's results.
- Depends on: REQ-032, REQ-036

### REQ-035 — The plan tracker of C273 is reconciled through its own workflow
- Requirement: The mismatch between the managed plan tracker of C273, which still reads `ready`, and C273's task ledger, which records completion, is reconciled through the plan skill's own workflow, and C273 is not repeated.
- Source: IR, "The two loose ends" — "I confirmed that the plan still says `ready`, while C273’s task ledger records completion. The task plan explicitly designated the task ledger as authoritative and instructed the execution session not to synchronize the managed plan tracker. This needs clear reconciliation through the appropriate workflow, but it is not evidence that C273 must be repeated."
- Source: PL273 — "`task.json` is the acceptance ledger; a session that can read both reports a mismatch and does not synchronize them." and "its skill acts only on the owner's explicit invocation."
- Source: G — `PLAN-20261129-53596DA6` stands at revision 4 with the status `ready`; CUR and ST record C273 as complete.
- Acceptance: The session reports the mismatch to the owner together with the one invocation of the plan skill that reconciles it; the reconciliation itself is made by that skill when the owner invokes it.
- Acceptance: After the reconciliation the tracker's state agrees with C273's task ledger, no file of C273's evidence or task ledger has changed, and nothing of C273 was run again.
- Depends on: None.

### REQ-036 — The OpenUSD tools on the owner's Mac are verified, and the inventory is corrected
- Requirement: The presence and identity of the OpenUSD command-line tools on the owner's Mac are verified and recorded, and the current statements that no OpenUSD tool exists on this host are corrected by a new record; the OpenUSD-native route stays unqualified.
- Source: IR, "The two loose ends" — "Have the local agent verify the reported `usdcat` installation and update the current capability assessment."
- Source: IR, "The two loose ends" — "Its presence could change the inventory, but it does not establish a qualified OpenUSD authoring route. That assessment can remain separate from the two-route qualification, as the requirements already distinguish."
- Source: RT, T8 — "No OpenUSD command or package on this host (C253); the assessment stays a dependency of gate A1"
- Source: PR253 — "No OpenUSD command or standalone package was found in bounded environment probes."
- Source: RP, `routeRoster.openusd_native` — "Unavailable/unqualified in bounded metadata probes; report separately, never score as failure. Addition requires a pre-result protocol amendment."
- Source: G — on the owner's Mac `/usr/bin/usdcat` exists and `usdcat --version` prints "Apple USD Tools (0.25.2)"; `usdchecker`, `usdcrush`, `usdextract`, `usdrecord`, `usdtree` and `usdzip` lie beside it.
- Acceptance: A dated record names each tool found with its path, size, SHA-256 and reported version, the version of the operating system, and the commands that were run to obtain them.
- Acceptance: The updated list of REQ-034 states for T8 what is installed and that the OpenUSD-native assessment remains open; no frozen file is edited to say so.
- Acceptance: No record describes the OpenUSD-native route as available, qualified or assessed on the strength of these tools, the roster stays at two routes, and no OpenUSD authoring is attempted in this scope.
- Depends on: None.

### REQ-037 — Setup effort is recorded as it is incurred, apart from per-attempt effort
- Requirement: The working time, the model usage and the tool cost of building the runner, the task sheet, the reference packs and the controls are recorded as they are incurred, for each route and for the shared parts, apart from any per-attempt cost.
- Source: IR section 7 — "Setup and maintenance effort separately from per-attempt effort."
- Source: PR253 — "Reusable environment/scaffold/oracle preparation and maintenance are setup costs."
- Source: RP, `analysis.setupCost` — "Report route scaffold/reference-pack/environment/oracle engineering time, tokens, tool cost and maintenance separately, with exact artifacts. No invented amortization denominator or dollar costs without observed prices."
- Acceptance: A setup-effort record lists each piece with its route or the word shared, its working time from observed timestamps, and its model usage where the application reports one; a figure that is unavailable is stated as unavailable.
- Acceptance: The labour and tokens for each reference pack are listed for that pack, and the cost of a toy-task call and of token counting is listed as setup.
- Acceptance: No cost is divided over assumed future tasks.
- Depends on: None.

### REQ-038 — Development uses the released memory, and no thread receives it
- Requirement: The released development memory supports the development of this scope and is reconciled at its closing; it is no input of any thread, and no memory feature is built.
- Source: IR, "Why this is the right next step" — "I would use that memory while developing the trial, and keep further memory architecture deferred until an observed need justifies it."
- Source: IR section 2 — "Development memory and previous attempts are excluded."
- Source: WF, PROTOCOL section 6 — "Recheck current sources before use."
- Acceptance: The session records its recall at the start, and each record on which a decision of this work rests is rechecked against its current source before use.
- Acceptance: At closing, the learning skill's reconciliation covers the records and capabilities that this scope affects, among them the lesson on what a subagent of the desktop application receives.
- Acceptance: No memory record, catalog or recall result is part of a task sheet, a pack, a tool response or a request to the model.
- Depends on: None.

### REQ-039 — The checks that the changed scope requires are run, and main's known failures are classified
- Requirement: Fresh checks for the actual changed scope run on the owner's Mac through the checkout's own environment, and a failure that main also shows is classified against main's run on the same host.
- Source: AG, "Verify the actual change" — the table of required checks; "Main's known failures never block a branch"; "Execute actual protocol cases, including failure/retry; schemas are insufficient."
- Source: AG — "When checking would cost far more than the change it checks, tell the owner plainly before going on."
- Source: WF, PROTOCOL section 5 — "Durable evidence: actual source revision/input hashes, environment (interpreter/platform), command, verification settings, artifacts, outcome, logs, relevant remote CI, limits."
- Acceptance: The routine driver `tools/check_local.py` runs at the candidate revision, the focused tests of the runner, the controls and the checking additions pass, and the documentation verifier and the workflow check pass.
- Acceptance: Actual protocol cases of the tool interface are executed, failure and retry among them; a schema alone is no evidence.
- Acceptance: Each failure, error or skip is compared with main's recorded run on this host by test identifier and reason, and only a new or worsened one blocks.
- Acceptance: The record of checks names the commands, the executor, the interpreter, the outcomes and what was not run with the reason, and the owner is told the cost of a long check before it starts.
- Depends on: None.

### REQ-040 — The reviewed work is integrated, and the scope closes on the local closing state
- Requirement: After the independent review the work is integrated into main under the lease by the project's ordinary rule, and the scope closes with truthful records, a verified push state and durable evidence.
- Source: WF, HANDOFF, "Local sessions" — "**Local scope completion** needs all task acceptance, verified integration and resulting main, observed branch and worktree disposition, and a closing report."
- Source: AG — "Authorized integrator publishes result/next unmet gate in STATUS."
- Acceptance: The integration happens only after REQ-033 is met, on an observed head and without force, and the resulting main passes its applicable checks.
- Acceptance: `task.json` agrees with the actual acceptance, CUR and ST name the result and the next unmet gate, which is the run of the 36 attempts as a scope of its own, and the branches and worktrees are resolved.
- Acceptance: The closing report names what was delivered, the checks that ran, the limits and the one next action.
- Depends on: REQ-033, REQ-039

### REQ-041 — Results are described within their limits
- Requirement: Every report, record and summary of this scope states what was shown and what was not: an admitted and tested trial setup, and no result of any model on the comparison.
- Source: IR, "Why this is the right next step" — the next scope can establish that "The experiment is ready to run correctly".
- Source: IR section 7 — "Both routes passing is a plausible expectation because the valid edits are small. It remains a prediction until a model performs them."
- Source: IR section 7 — "the routes use different exporters, so any observed difference is a result for the **complete workflows**."
- Source: RP — `population.advantageClaimEligible` is false; `design.randomization`: "Deterministic balanced order, not randomized allocation. Retain order effects as a limitation."
- Source: AG — "Claim no untested destination, universal numerical accuracy, unrun benchmark/job or whole-product coverage from a small corpus."
- Acceptance: No record states or implies how a model performs on either route, an advantage of either route, an effect of OntoKin's syntax apart from the whole workflow, or readiness beyond this family, this host and the pinned model.
- Acceptance: Fake-provider runs are called tests of the runner wherever they are cited, never attempts or results.
- Acceptance: The report repeats the limits that go with the frozen plan: one public, previously used family, seven sampled times, different exporters, the order effects of a deterministic balanced order, and what the chosen method could not show.
- Depends on: None.

### REQ-042 — No measured attempt is started and nothing is expanded
- Requirement: This scope starts none of the 36 attempts and adds no language feature, physics, backend, corpus, model training or memory architecture.
- Source: IR section 6 — "I agree with keeping the **36 measured attempts in the following scope**."
- Source: IR, closing — "I would keep new language features, broader physics, additional production backends, model training, and further memory architecture deferred until those observations identify a concrete reason to build them."
- Source: RM — "Pilot feasibility and product advantage are separate conclusions."
- Acceptance: At closing no record of an attempt of a real model on V1, V2 or N1 exists, and the admission record says that the run has not started.
- Acceptance: The candidate changes no language rule, no adopted contract, no exporter and no viewer, and it adds no route and no assembly family.
- Depends on: None.

### REQ-043 — Failures stay visible
- Requirement: Failed, superseded and interrupted runs, rejected designs and unsupported settings of this scope are kept and named in the report.
- Source: AG — "Expose unsupported behavior, loss, failure, stale results."
- Source: WF, PROTOCOL section 5 — "Distinguish passed/failed/not-run; preserve failures/interruptions."
- Source: PR253 — "Preserve all candidate, failed, missing and timed-out artifacts."
- Acceptance: The report has a table of failed and superseded runs, with what replaced each and where its record lies.
- Acceptance: A defect found in a shared check names the results it affected, and those results are judged again.
- Depends on: None.

### REQ-044 — The effort stays in proportion
- Requirement: The work, the checks and the review stay in proportion to a small runner and its admission; where a gate would cost far more than what it protects, the owner is told plainly, with an estimate, before the gate is run.
- Source: IR section 4 — "Keep this implementation small."
- Source: AG — "When checking would cost far more than the change it checks, tell the owner plainly before going on."
- Acceptance: The plan gives an estimate for each phase, and a phase that exceeds its estimate materially is reported to the owner with the reason and the options.
- Acceptance: No requirement of this document is read as asking for a general framework, a second provider or a renewed review of earlier scopes.
- Depends on: None.

## Decisions

- D01 — One document for one scope. IR separates three stages and gives the first to the local agent as its recommended scope. This document carries that stage only. The 36 attempts and the later study are listed under "Out of scope" with IR's conditions; they are not requirements here, and the updated list names what they still need (REQ-034).
- D02 — IR is a recommendation that the owner supplied. Its statements about the next scope are captured as requirements because the owner made it the subject of this document. They are settled by the owner's approval of this document, not by this capture. Each checkable statement was compared with the repository, and the table "IR's statements checked at capture" gives the result. None was contradicted, and four facts that IR does not mention were added.
- D03 — No selection is recorded. IR recommends, CUR says that the next action awaits the owner's direction, and LOCAL-START-HERE tells a session with no selected scope to report the state and ask. The invocation of to-trd asks for requirements. The selection is therefore a separate act of the owner (REQ-001), and the approval of this document approves the requirements only.
- D04 — The thread is the owner's choice. N asks for a separate, independent discussion thread, and U02 says how it is set up: the runner starts a new, clean conversation for every attempt, no person or other agent takes part, and the local agent follows the record. Three other arrangements were offered and not chosen; they are listed under "Out of scope". REQ-008, REQ-027 and REQ-028 carry the choice.
- D05 — This document chooses no model and no method. IR makes the choice the scope's first step, under the heading "1. Specify the execution contract, then implement the provider connection", and U02 leaves the choice between an API and a client to that contract. What the selection must establish is fixed here (S1 to S6, REQ-004 to REQ-007). Which model and which method satisfy it is the owner's choice, made in the scope with the facts that the contract gathers.
- D06 — The decisions that the scope needs from the owner, and where each is recorded: the selection of the scope (REQ-001); the model and the method (REQ-004); the authorization of the method and, for billed use, the ceiling (REQ-007); keeping or amending the frozen plan (REQ-014); a real call on a toy task, if one is needed (REQ-030); and the invocation of the plan skill (REQ-035). This document records none of them.
- D07 — How IR's parts and the owner's note map to this document's requirements:

| Source | This document |
| --- | --- |
| IR's opening: the model produced the edits; information and limits controlled; refusals, failures and interruptions handled | REQ-017; REQ-008, REQ-011, REQ-015; REQ-020 to REQ-024 |
| "Why this is the right next step": three stages; memory used in development | REQ-042, REQ-034; REQ-038 |
| Section 1: the execution contract, S1 to S6 | REQ-004 to REQ-007, REQ-016, REQ-018 |
| Section 1: the admission record beside the plan; a versioned amendment | REQ-002, REQ-014, REQ-032 |
| Section 2: the information policy, P1 to P6 | REQ-008 to REQ-012 |
| Section 3: the measurements M1 to M5; keep or amend; the priced proposal | REQ-013, REQ-014, REQ-007 |
| Section 4: reuse; R1 to R6; the build's timeout; a small runner | REQ-003, REQ-015, REQ-017 to REQ-020, REQ-029 |
| Section 5: an agent's refusal, K1 to K4 | REQ-021, REQ-022 |
| Section 5: T9, T10, T11, T13 and the runner tests | REQ-024, REQ-025, REQ-026, REQ-021, REQ-016, REQ-020 |
| Section 6: E1 | REQ-005, REQ-032 |
| Section 6: E2 | REQ-011, REQ-012 |
| Section 6: E3 | REQ-017 |
| Section 6: E4 | REQ-015 |
| Section 6: E5 | REQ-021 to REQ-023 |
| Section 6: E6 | REQ-020, REQ-024 |
| Section 6: E7 | REQ-025, REQ-026 |
| Section 6: E8 | REQ-031 |
| Section 6: the fake provider, the toy task, no tuning on the frozen cases | REQ-030 |
| Section 6: the independent reviewer; the deliverable | REQ-033; REQ-031, REQ-032, REQ-034 |
| Section 7: what the report of the 36 attempts needs; complete workflows; the later study; the efficiency decision | REQ-019, REQ-031, REQ-037, REQ-041, REQ-034; otherwise out of scope |
| "The two loose ends" | REQ-035, REQ-036 |
| "Recommended scope for the local agent" | REQ-001, REQ-003, REQ-029, REQ-031, REQ-032, REQ-033 |
| N and U02 | REQ-004, REQ-007, REQ-008, REQ-018, REQ-027, REQ-028 |
| The repository's workflow, which IR does not name | REQ-001, REQ-039, REQ-040, REQ-043, REQ-044 |

- D08 — Where the frozen contract is more exact than IR's short wording, the frozen wording is used. This applies to the limits and their accounting (REQ-015, REQ-016), to N1's boundary and mechanisms (REQ-021, REQ-022), to the outcome table and the denominators (REQ-023), and to what a trial agent may receive and do (REQ-008 to REQ-012, REQ-018). Acceptance lines that go beyond the words of a source only make a sourced requirement observable; they add no new outcome.
- D09 — The frozen literal form. Both checkers judge a valid case against the exact frozen endpoint, and IR keeps that checker for this qualification. A scripted client always wrote the frozen form; a model may write a correct change in another form. REQ-023 therefore asks for one control with such a change, records its outcome under the frozen rule, and has the report state the limit. This is how this document reads E5, "scored correctly". It changes no rule, and another treatment would be an amendment before results. The owner's approval settles this reading.
- D10 — The refusal action is offered in every case. IR asks that nothing a thread sees shows whether a case is valid (P2). A refusal action that existed only where a refusal is expected would show it. REQ-009 and REQ-018 therefore offer one tool set in every case of a route, and REQ-021 scores a refusal of a valid case as an abstention, as SC already does.
- D11 — The spending ceiling is checked before the run starts. IR asks for a ceiling (S6), and U02 says that nothing paid runs without authorization. Under RP the tokens of a run are bounded by the limits for one attempt, so the priced upper bound is known before the first attempt. REQ-007 and REQ-031 therefore make the command compare that bound with the authorized ceiling and refuse to start above it. This avoids a stop in the middle of a run, for which RP's stop rule has no provision. The owner's approval settles this reading.
- D12 — The scripted package is run again. REQ-002 asks that C273's package still passes at the final revision. IR asks to reuse the qualified components, and AG blocks integration on new or worsened legacy failures. Running the package again shows that a versioned addition to those components left the scripted qualification as it was.
- D13 — Monitoring in this scope and after it. N and U02 ask the local agent to follow the threads and to report how the model used OntoKin. In this scope no thread with a real model works on a frozen case, so the means are delivered and shown on test runs (REQ-027, REQ-028). Following the 36 attempts and reporting on them belongs to the following scope.
- D14 — The two loose ends. IR names them outside its recommended scope and asks that they be done. They are captured as REQ-035 and REQ-036 so that they are not lost. Neither depends on the trial preparation, and neither is part of the admission; REQ-034 only cites the inventory.
- D15 — "This host" in the statements about OpenUSD. RT's entry T8 says that no OpenUSD command exists on this host and cites C253, whose probe ran on a Linux host. The tools found at capture are part of macOS. REQ-036 corrects the inventory by a new record and leaves every frozen file as it is.
- D16 — Left to implementation planning, within the requirements: the task's ID, its branch name and its directories; the names and places of the runner, the adapters, the fake provider, the task sheet, the packs, the tool definitions, the records and the controls; whether the provider adapter uses a software kit or plain requests, and which options of a command-line client it sets; the inner form of the request composer; how the workspace boundary is enforced, provided that the tests of REQ-011 pass; the names and schemas of the tools within REQ-018; the form of the fake provider's scripts; how the boundary artifacts of REQ-025 are made; the fields of the attempt record beyond those that REQ-019 names; how the monitor reads the record, and the form of the usage account; the exact rule that judges an explanation within REQ-021; how the runner proceeds when usage is missing, within REQ-016; the toy task; the number of workers and who reviews, provided that REQ-033 is met; the form of the setup-effort record; and whether one plan or several are made from this document. None of these changes what the owner receives or how success is recognized.
- D17 — This document is a requirements source, not a second ledger. The task's own `REQUIREMENTS.md`, `PLAN.md`, `task.json` and session checkpoints remain the record of progress (PROTOCOL section 3). They may carry these requirements with their IDs, and they cite this document by its identifier, revision and SHA-256.

## Open questions

None.

## Not yet specified

None.

## Assumptions

- Accepted: "The local agent" in IR and "the local AI agent" in N are a session that works in local mode in the owner's persistent clone. Basis: the repository's two execution modes (AG) and IR's heading "Recommended scope for the local agent".
- Accepted: "The AI model" in N is the model that authors the trial's edits, which IR calls the trial agent. Basis: N says that it uses the functionality of OntoKin, and U02 answers a question that named it the trial model.
- Accepted: "Discussion thread" in N is the conversation between the runner and the model for one attempt. Basis: U02.
- Accepted: "The existing comparison" in IR is the C253 protocol with its keyed-rack family and the cases V1, V2 and N1, on the two routes that C273 admitted. Basis: IR links C253's run plan and scoring specification and C273's report, and its numbers match RP.
- Accepted: "The local proposal" and "the local agent's main direction" in IR refer to LP. Basis: IR's words "before any code", its remark on a workspace-size comparison and its objection to calling the expense small match LP's text.
- Accepted: "The owner's Mac" and "this host" are the macOS 26.6.2 arm64 machine on which C272 and C273 ran and on which this capture made the observations G. Basis: R273, ADM's executor and G.
- Accepted: "Admit" in IR's "independently admit" is the admission of the run for execution, recorded beside the frozen plan, as distinct from C273's admission of the two routes for the scripted qualification. Basis: IR section 1 on the separate reviewed admission record, and RP's `executionAdmission`.
