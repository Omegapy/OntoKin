---
schema_version: 2
trd_id: "TRD-20261129-22EAACD0"
title: "C253 measured agent trial: run, report, audit and next action"
slug: "c253-measured-agent-trial-run-report-audit-and-next-action"
created_at: "2026-11-29T19:52:30-07:00"
updated_at: "2026-11-29T19:53:50-07:00"
status: "trd_done"
revision: 2
last_action_id: "TO-TRD-006"
status_reason: "Owner explicitly approved the presented revision 1 (sha256 062ac6f2...f1c566) in conversation on 2026-11-29 with the words \"I approve\"."
---

# Task Requirement Document: C253 measured agent trial: run, report, audit and next action

## Destination

The frozen C253 comparison is run for the first time with an actual AI model. On the owner's Mac, the admitted launch command runs the 36 attempts of the plan in force once, with `claude-opus-5-5` on both admitted routes, OntoKin and direct Blender/Python, and nothing that was frozen or admitted changes. The scope answers the question that the recommendation sets: can the selected model use each prepared workflow successfully, what does each attempt consume, and what causes failures. It ends with a measured qualification result, the raw records preserved, a report that accounts for every attempt with its failures and costs, an independent audit of that report against the records, and one justified recommendation for the next scope. Before the first attempt it records the owner's decision that an efficiency improvement at comparable verified success can justify a larger study.

The result is a qualification on one public, previously used assembly family. It can show consistency, failure modes and interaction costs on three cases. It cannot support a claim that either route is better.

This document states what must be true and how that is recognized. It is a requirements baseline, not a plan. It selects no scope and authorizes no implementation, model session, use of the owner's plan allowance, Git activity, publication or merge.

## Captured user intent

U01: On 2026-11-29 (America/Denver; 02:28Z on 2026-11-30) the project owner invoked the to-trd skill with one document and no note of their own. The document is a recommendation addressed to the owner. This document calls it IR, the independent recommendation. It opens: "I recommend making the next scope the first measured, 36-attempt agent trial, followed by an independent review and a decision about the next experiment. I would incorporate most of the local agent’s recommendations, with stronger requirements for interpreting the results, accounting for token use, and deciding whether efficiency can justify further investment." It names the revision it reviewed: "I reviewed current main at e4236225, including the project goal, roadmap, current checkpoint, trial plan, admission, workload measurements, and relevant runner and scoring code."

U02: On the same day (02:36Z on 2026-11-30) this capture asked the owner one question, because section 3 of IR asks for a decision that only the owner can make. The question was: "Point 3 of the recommendation asks you to decide now, before this run shows any token ratio: can substantially lower interaction cost at comparable verified success justify continuing with OntoKin?" Three answers were offered. The owner chose the first, "Yes, as the recommendation words it". The question described that answer in these words: "The scope records your decision, dated before the first measured attempt: "A meaningful efficiency improvement at comparable verified success may justify a larger study and, if confirmed there, further investment." The 30% reduction and five-point success margin become the starting proposal for the later study, whose complete rule is justified and frozen before it runs. This run's frozen scoring stays intact and its results stay descriptive. GOAL.md already lists both thresholds as provisional." The owner did not choose the other two answers, "Keep it open for now" and "No: a success gain stays the only criterion".

IR is not a file of the repository. It reached this document as the text of the invocation, and its citations arrived as link labels without their addresses. The parts of IR that carry requirements are therefore reproduced below in IR's words, and "Context and sources" resolves each citation label to a repository file.

IR's reason for the scope, from its opening: "The project has reached the point where actual model behavior is the most valuable missing evidence. Another general preparation phase would have limited value unless the existing launch checks identify a concrete problem."

IR's question for the scope (section 1): "Can the selected model use each prepared workflow successfully, what does each attempt consume, and what causes failures?"

IR's description of the experiment (section 1):

| Element | Current design |
| --- | --- |
| "Assembly families" | "One public, previously used family" |
| "Valid cases" | "Two localized edits" |
| "Invalid case" | "One incompatible-unit request" |
| "Repetitions" | "Six per case, per route" |
| "Routes" | "OntoKin and direct Blender/Python" |
| "Total" | "36 attempts: 24 valid-case attempts and 12 invalid-case attempts" |

IR on what the result can mean (section 1): "These repetitions can reveal consistency, failure modes, and interaction costs on the selected cases. They do not establish performance across different assemblies. The frozen plan explicitly makes this population ineligible for an advantage claim, regardless of how favorable the results appear." It adds: "That distinction also protects the project from an overreaction to a tie. Similar results on these simple edits would leave the broader value of OntoKin unresolved."

IR's completion condition (section 7): "The completion condition for the next scope should be a measured qualification result, preserved raw records, a report that accounts for failures and costs, an independent audit against those records, and one justified next action. That would move OntoKin from prepared demonstrations to evidence about how an actual agent uses it."

IR's lists are labelled here, so that the requirements can cite them.

The budget figures and what each means (section 2). IR introduces the table with: "The local agent’s budget recommendation is supported by the implementation, but its figures need these qualifications:"

| Label | Figure | IR's words for what it means |
| --- | --- | --- |
| B1 | "128,000 counted tokens per attempt" | "The amended stopping threshold, checked after model responses." |
| B2 | "19,958,400 counted tokens for the run" | "The conservative authorization bound calculated by the current launcher, including possible overshoot from the last call." |
| B3 | "Approximately 0.7–2.9 million tokens overall" | "Planning arithmetic based on illustrative call sequences, not observed consumption on real attempts." |
| B4 | "600 seconds per attempt; six hours across 36 attempts" | "The sum of attempt-time limits. Setup, collection, reporting, and review add time." |

What the report identifies beside the official score (section 4). IR introduces the list with: "Keep the official score unchanged, and separately identify:"

| Label | IR's words |
| --- | --- |
| A1 | "Correct behavior rejected by the frozen representation or wording rule." |
| A2 | "Incorrect explanations accepted by the wording rule." |
| A3 | "Refusals produced by OntoKin’s compiler, Blender’s unit-checking script, the model, or only the surrounding runner." |
| A4 | "The disclosed limitation in the OntoKin timing check." |

The next action that each result selects (section 7). IR introduces the table with: "After the report, select one concrete action:"

| Label | "What the run shows" | "Recommended next scope" |
| --- | --- | --- |
| X1 | "Both workflows produce interpretable, reliable results" | "Design the unseen multi-assembly study." |
| X2 | "Output limits, allowance failures, or scoring defects dominate" | "Correct the specific experimental problem and conduct a separately versioned run." |
| X3 | "OntoKin’s feedback and repeated context dominate token use" | "Improve the relevant interface responses, then measure again." |
| X4 | "A genuine semantic or preservation defect appears" | "Fix that behavior and retain the failed attempt as a regression example." |
| X5 | "Results are nearly equal on these simple cases" | "Report the narrow result and decide whether more representative tasks justify further testing." |

The candidate tasks for the later study (section 6). IR introduces them with: "Select tasks because they represent what you want agents to accomplish. Suitable candidates include:"

| Label | IR's words |
| --- | --- |
| K1 | "Changing one occurrence of a reusable component while preserving its siblings." |
| K2 | "Changing a dimension while maintaining the relevant relationships and dependent geometry." |
| K3 | "Modifying a supported animation parameter while preserving unrelated motion and identities." |
| K4 | "Rejecting an invalid edit while retaining the accepted source and artifacts." |
| K5 | "Constructing a small new assembly and recorded animation from supported components." |

IR says of them: "These are proposed evaluation tasks. The current trial does not establish performance on them."

IR's other statements are quoted in the requirements that rest on them.

## Context and sources

### Source labels

Repository files were read in the owner's clone at main `e4236225d383408f14af79cee5e2f9b7a0f95b9e`. That revision equals the remote main at capture, and it is the revision that IR reviewed.

| Label | Source | What it supports |
| --- | --- | --- |
| U01 | The owner's to-trd invocation of 2026-11-29 | That IR is the subject of this document |
| U02 | The owner's answer of 2026-11-29 to this capture's question | The owner's decision on efficiency, in IR's words, and its timing before the first measured attempt |
| IR | The recommendation, cited by its opening, its sections 1 to 7 and the labels B, A, X and K defined above | The scope, its completion condition, the report's content, the decision rule for the next action and the conditions for the later study |
| LP | The proposal that a local session gave the owner at 02:13Z on 2026-11-30, read at capture from that session's record on the owner's Mac. It is not a repository file | What IR means by "the local agent’s recommendations". No requirement rests on LP alone |
| N | The owner's note in the invocation of 2026-11-29 that TRD-20261129-85AE43D2 records: "NOTE: The AI model should be a separate, independent discussion thread. The local AI agent should monitor it to see how it uses the functionality of OntoKin." | That the local agent follows the threads and reports how the model used OntoKin |
| PT | `TRDs/trd_c253-agent-trial-preparation-and-admission_2026-11-29.md`, TRD-20261129-85AE43D2, revision 4 | N, and that following the 36 attempts and reporting on them was left to this scope |
| G | Live observation at capture, 02:28Z to 02:42Z on 2026-11-30: `git status`, `git worktree list`, `git branch -a`, `git stash list`, `git ls-remote --heads origin`, `shasum -a 256` on bound files, the code digest computed as the launch command computes it, `git diff` of the bound paths against the admitted revision, `claude --version`, the SHA-256 of the client's executable, `claude auth status`, `tools/doctor_local.py`, `tools/chat_workflow.py check`, the sizes of an earlier test run, and a reading of the launch command, the adapter and the refusal predicate | The heads, the clone's state, the identities that the admission binds, and the facts IR states about the code |
| CUR | `docs/workflow/CURRENT.json` | No active task; the suggested next task |
| ST | `STATUS.md` | C274 complete; the next unmet gate; the deferred work |
| AG | `AGENTS.md` | The check table, the rule on main's known failures, the preservation rules, proportion, no paid execution |
| GL | `GOAL.md` | The mission, the evidence asked before expansion, the provisional investment thresholds |
| RM | `docs/engineering/review-integration-c252/ROADMAP.md` | Gate A2, the comparison design requirements, the candidate thresholds |
| SC | `SCORING.md` in `docs/engineering/localized-repair-c253/` | The outcome table, the denominators, N1's boundary, the mechanisms, the rule for an evaluator fault |
| RP | `RUN-PLAN.json` in the same directory | The design and order, the limits and their accounting, the scoring and analysis rules, the decision states |
| AM | `RUN-PLAN-AMENDMENT-1.json` in `docs/engineering/localized-repair-c274/` | The token limit of 128,000 and the settings that cannot be set |
| TC | `TRIAL-CONTRACT.md` in the same directory, version 6 | What counts against each limit, usage and missing usage, the judgment of an attempt, interruptions, the attempt record |
| EC | `EXECUTION-CONTRACT.md` in the same directory | The method, the model, the authorization rule, what a thread receives |
| TA | `TRIAL-ADMISSION.json` in the same directory | The admission, its bindings, its named limits, the empty authorization |
| WL | `WORKLOAD.md` in the same directory | The measured and estimated token figures and the assumed output for each call |
| PP | `PRICED-PROPOSAL.md` in the same directory | The bound of 554,400 counted tokens for one attempt and the expected 20,000 to 80,000 |
| MON | `MONITORING.md` in the same directory | Read-only following, the rules during a run, the account of use |
| RD | `README.md` in the same directory | The launch command, what it verifies and what a run writes |
| R274 | `REPORT.md` in the same directory | What C274 built, its limits and what stays open |
| RR | `REMAINING-REQUIREMENTS.md` in the same directory | What the run's report gives and what a later study still needs |
| RV3 | `evidence/review-3/REVIEW.md` in the same directory | No mandatory finding; E1 to E8 established |
| OU | `OPENUSD-INVENTORY.json` in the same directory | Seven OpenUSD tools on the owner's Mac; only metadata and versions read |
| QT | `runner/qualify_trial.py` and `runner/adapter.py` in the same directory | The preflight, the upper bound, the ceiling check, `reconcile` and `continue`, how the client is identified |
| RF | `checks/refusal.py` in the same directory | The lexical refusal rule and its stated limit; the four mechanisms |
| T274 | `docs/workflow/tasks/C274/task.json` | The owner's decisions and accepted limits at the closing of C274 |
| WF | `LOCAL-START-HERE.md`, `docs/workflow/PROTOCOL.md` and the local section of `docs/workflow/HANDOFF.md` | Startup, task records, evidence, independent review, integration and the closing state |

### IR's citations

IR's citations arrived as labels. Each names a repository file, as follows.

| IR's label | File |
| --- | --- |
| "Preparation report"; "final preparation review" | R274; RV3 |
| "Run plan"; "Run plan, analysis rules" | RP, with AM |
| "Launch implementation"; "Launch and recovery implementation" | QT |
| "Trial contract, budget rules"; "workload record"; "Workload measurements" | TC section 4; WL |
| "Project goal" | GL |
| "Reference-pack comparison" | `inputs/PACK-COMPARISON.md` in `docs/engineering/localized-repair-c274/`, with TC section 3.1 |
| "Refusal-scoring implementation" | RF |
| "Comparison requirements" | RM, "Comparison design requirements" |
| "OpenUSD inventory and limits" | OU |

### Terms

- Route: one complete way to author and deliver the assembly. The two admitted routes are OntoKin and direct Blender/Python.
- Case: V1 changes the first rack's middle finger from 0.65 m to 0.75 m. V2 changes it back. N1 offers 0.75 kg as a length and must be refused.
- Attempt: one case on one route in one repetition. The plan has 36.
- Thread: the conversation of one attempt between the runner and the model.
- Runner: the trial runner that C274 built. It starts a thread, gives the model its tools, enforces the limits and records everything.
- Launch command: `runner/qualify_trial.py` with its commands `run`, `reconcile` and `continue`.
- Admission record: `TRIAL-ADMISSION.json`, the reviewed record beside the unchanged run plan that binds the identities a run must have.
- Bound paths: the tracked files whose digest the launch command compares with the admission record. They include the runner, the checking path, the inputs, the run plan and its amendment, the directories of C255 and C272, parts of C273, the `ontokin` package and `pyproject.toml`.
- Plan in force: `RUN-PLAN.json` with `RUN-PLAN-AMENDMENT-1.json`.
- Counted tokens: for every model call, its input tokens with cached input counted once, plus its output tokens with thinking inside them, summed over the attempt.
- Measured run: the one execution of the 36 attempts with the real model, whose outcomes count.
- Official outcome: the judgment of an attempt by the admitted checking path under the frozen rules.
- Diagnostic annotation: a marked reading of an attempt that explains its official outcome and never replaces it.
- Raw records: everything that the measured run writes to its output directory.
- Local agent: a session that works in local mode in the owner's persistent clone. It launches and follows the run. It is never the trial's author.
- Later study: the comparison on new, unseen assembly families that an advantage claim would need. It is not part of this scope.

### State observed at capture

- The clone's main and the remote main both stand at `e4236225d383408f14af79cee5e2f9b7a0f95b9e`. The clone has one worktree, no stash, no work branch and a clean tree. A remote-tracking ref of the deleted C274 branch remains.
- CUR names no active task and no execution mode. Its next action has the status `awaiting_user_direction` and suggests the run of the 36 attempts.
- `tools/doctor_local.py` exited with 0. It reports the workflow structure ready with 18 tasks checked and C274 done, and that Playwright is not installed in this checkout. `tools/chat_workflow.py check` passed.
- `RUN-PLAN.json` has the SHA-256 `f0338df8f33d4a9c58aa9b41d03c22260f22a0820b3e17ac834e65059d74d86b` and `RUN-PLAN-AMENDMENT-1.json` has `9bca9b258b5f0270d3b3f84b9f31c5ce7a3bd54234e8b135946f270345ac1714`. Both are the values that TA binds.
- The admitted revision `74d541e2f4872675b2087a5abaecef23ad902c71` is an ancestor of the head. No bound path differs between the two. The code digest, computed as the launch command computes it, is `6a6d362d41e05f2e67b3302d2b88e86aaafb717fd0804764ae42f9c409fbe9eb`, the admitted value.
- The `claude` client reports 2.1.332 (Claude Code). Its executable has the SHA-256 `5b8214f8f082f3187420b27b4063b9b4f4d9412cd66ea436d6d1966ad582700f`, the admitted value. `claude auth status` reports `loggedIn` true on the subscription.
- The checkout's environment runs CPython 3.12.13 on Darwin 25.6.0, arm64, as TA binds. The digests of the interpreter and of the Blender executable were not recomputed at capture.
- TA holds `authorization.measuredRun` null.
- One earlier test of the launch command with the scripted stand-in occupies about 1.2 GB outside the checkout. Its 36 attempt directories together take about 71 MB, and one attempt record about 38 KB. Nearly all of the rest is one rebuild environment.
- Not run at capture: the launch command, its preflight, the access-boundary test, the test suite, the routine driver, any Blender build and any model call through the trial's adapter.

### IR's statements checked at capture

| IR's statement | Checked against | Result |
| --- | --- | --- |
| IR reviewed `e4236225` | G: the clone's main and the remote main | Both equal that revision; nothing later exists |
| C274's preparation is complete, and the final review found no mandatory finding | R274, RV3, ST | Agrees. RV3 left three notes for the owner, which T274 records as decided |
| The runner, the reference material, the checking and the whole schedule ran with a scripted stand-in; no model has performed the cases | R274, TA | Agrees. The real-model calls of C274 were a toy task and eight neutral counting calls, none on a case |
| One family, two valid cases, one invalid case, six repetitions, two routes, 36 attempts with 24 valid and 12 invalid | RP, `population` and `design` | Agrees |
| The plan makes this population ineligible for an advantage claim | RP, `population.advantageClaimEligible` false and `analysis.thresholdRule` | Agrees |
| The launch checks bind the runner, the scoring code, the inputs, the Python executable and library, Blender and environment identities, beyond `ontokin/` and the client version | QT, `preflight` and `bindings` | Agrees; the checks are listed in REQ-003 |
| B1: 128,000, checked after model responses | AM; TC section 4 | Agrees |
| B2: 19,958,400, the launcher's bound with the overshoot of the last call | QT, `upper_bound`; TC section 4; PP | Agrees: 554,400 for one attempt, times 36 |
| B3: about 0.7 to 2.9 million overall, as planning arithmetic | PP: "about 20,000 to 80,000 counted tokens per attempt"; LP, point 1 | Agrees as arithmetic: 36 times 20,000 and 36 times 80,000. The repository states the range for one attempt; the product is LP's |
| B4: 600 s for an attempt, six hours for 36, as the sum of the limits | RP, `budgets.wallSecondsPerAttempt` | Agrees: 36 times 600 s is 21,600 s |
| The lower estimates assume 300 output tokens for each call; reasoning and output on the task are unmeasured | WL, "Output and reasoning usage" | Agrees |
| The later primary criterion asks that the lower bound of the success gain reach 20 points | RP, `analysis.thresholdRule` | Agrees |
| The plan holds an efficiency target of 30% fewer counted tokens with success at most five points worse, and makes it secondary | RP, `analysis.secondaryEffortRule` and `analysis.multiplicity` | Agrees |
| OntoKin aims to help agents construct, inspect, validate and repair meaningful objects while preserving their structure and accepted state | GL, "Mission" and "Evidence before expansion" | Agrees. That reducing the work serves this purpose is IR's reasoning. GL offers "20 percentage-point success gain or 30% effort reduction at non-inferior success" as provisional thresholds |
| First-submission success means different things on the two routes | TC section 3.1; TA, `limits`; the pack comparison | Agrees |
| The refusal rule looks for words of both mass and length, and its source says that a wrong explanation can pass | RF, `RULE` and the module text; TC section 10 | Agrees. The same rule fails a correct explanation in other words |
| The OntoKin timing check has a disclosed limitation | TA, `limits` (B-O3); T274, `owner_waivers` | Agrees |
| The owner accepted the named limits of the frozen rules | T274, `owner_decisions` and `owner_waivers` | Agrees. The owner also kept the frozen terms of the refusal rule, with the limit to go into this scope's report |
| Provider failures after a start stay in the primary denominator; a separate sensitivity summary is permitted; missing usage stays missing | RP, `scoring` and `budgets.tokenAccounting`; SC; TC section 6 | Agrees |
| The existing commands keep started attempts and continue unstarted slots without replacing failed attempts | QT, `reconcile_run` and `continue_run`; TC section 11 | Agrees. An attempt cut off during setup, before its start entry, never started, and its slot runs again under a new identifier |
| The first request is about 7,320 tokens on OntoKin and 6,090 on Blender/Python; an accepted OntoKin edit response measured 7,307 tokens after shortening about 30 KB to 12,000 bytes, and repeats in later inputs | WL | Agrees. The first-request figures are estimates built on measured parts |
| The inventory records seven USD tools, of which only metadata and versions were examined | OU | Agrees |
| Memory M3 and M4, the remaining C260 groups, receiver work and one known failing test are open and unrelated | ST, CUR, GL; the record of checks of C274 | Agrees. The test is `test_force_contract.ForceContractReviewTests.test_original_corpus_and_author_remain_byte_identical` |
| The routes use different exporters, so a difference concerns complete workflows | RM, "Comparison design requirements"; TA, `limits` | Agrees |

None of IR's statements was contradicted.

### Facts that IR does not mention

- The launch command reads the authorization from the admission record itself, at `authorization.measuredRun`, with a date, the method `cli` and a ceiling in counted tokens. Recording it changes `TRIAL-ADMISSION.json`. That file is not a bound path, but the command asks for a clean tree, so the change must be committed before the launch.
- The command asks that the admitted revision be an ancestor of the head, not the head itself. Commits of records after the admitted revision therefore do not block a launch; a change under a bound path does.
- The command measures the bindings once, before the first attempt, and again only when a run is continued. The adapter reads the client's version and SHA-256 once, when the run's provider is created, and starts the client by its path for every attempt. A change of the client or of the checkout during a run would therefore not appear in the attempt records. REQ-003 adds a second measurement after the last attempt.
- The supervising session and every reviewer on the owner's subscription draw on the same plan allowance as the run (EC, S6; LP, point 4).
- EC records that every thread on the subscription receives the account's email address and that "the address is written to no committed record". REQ-011 keeps that rule for the raw records.
- The run's output is large and cannot be produced again, because the model's sampling cannot be fixed. WF says that "an ignored directory on one disk is no backup". REQ-011 states what preservation means here.
- The output limit of 8,000 tokens for one attempt, thinking included, was never measured on a case (WL; TA, `limits`). It is one of the limits that X2 names.
- RP names the states that a result can have (`analysis.decisionStates`) and a guardrail rule that blocks a recommendation to expand. SC quarantines a comparison after an evaluator fault. REQ-012 and REQ-024 carry them.
- RR lists what the run's report gives. The entries that IR does not repeat are the paired outcomes of both routes, setup and maintenance effort apart from the effort of an attempt, and the local agent's account of how the model used each route. They are REQ-014, REQ-020 and REQ-019.
- `PLAN-DECISION.md` of C274 and one paragraph of PP still call 36 times 128,000, or 4,608,000 counted tokens, the ceiling of the 36 attempts. PP's later section, written after the first review of C274, gives the bound that holds: 19,958,400. A product of the limit and the number of attempts is no upper bound.
- LP observed two stale records: C274's `README.md` names trial contract version 4 where the contract is at version 6, and the clone keeps a remote-tracking ref of the deleted C274 branch. G confirms both. No requirement rests on them.

### The limits in force

| Limit | Value | Source |
| --- | --- | --- |
| Input plus output tokens for one attempt, summed over all calls | 128,000 | AM |
| Output tokens for one attempt | 8,000 | RP |
| Tool calls | 24 | RP |
| Candidate submissions | 6 | RP |
| Wall time of an attempt | 600 s | RP |
| Wall time of one tool call | 30 s | RP |
| Human corrections | 0 | RP |
| OntoKin operations and time for one invocation | 100,000 and 30,000 ms | RP |
| Network inside the trial | none | RP |

The limits are checked after each call, and the call that exhausts one is consumed whole (TC section 4). That is why the bound for the run is 19,958,400 counted tokens and not 36 times 128,000.

### What stayed open after C274, and where this document answers it

| RR's entry | This document |
| --- | --- |
| The run of the 36 attempts, with the owner's authorization | REQ-004, REQ-008 |
| The report gives first-submission and final success apart | REQ-014 |
| The report gives every timeout, failure, abstention and exhausted limit | REQ-013, REQ-022 |
| The report gives the invalid case apart, with the mechanism of each refusal | REQ-016 |
| The report gives actual token usage, tool calls, repairs and elapsed time | REQ-013, REQ-017 |
| The report gives the paired outcomes of both routes | REQ-014 |
| The report gives setup and maintenance effort apart from per-attempt effort | REQ-020 |
| The report gives the local agent's account of how the model used each route | REQ-019 |
| Comparing first-pass success across the routes | REQ-014 |
| The wording of the refusal rule | The owner kept the frozen terms (T274); REQ-015 reports the limit in both directions |
| Acceptance rules that admit different correct implementations | Not answered here; REQ-015 reports the mismatches, and REQ-025 carries the entry forward |
| A clean unseen multi-assembly corpus and a prospective precision justification | Out of scope; REQ-025 |
| The OpenUSD-native assessment | Out of scope; REQ-025 |
| The owner's pending decision on efficiency | Answered by U02; REQ-007 |

## In scope

- The owner's selection of the scope, the authorization of the measured run with its ceiling, and the record of the owner's decision on efficiency, each made before the launch.
- The launch: the preflight of the admitted launch command, the check of the plan allowance, and the measurement of the bound identities before the first attempt and after the last.
- The measured run: the 36 attempts of the plan in force, once, in the frozen order, with the handling of an interruption or a refused launch by the existing rules.
- The raw records: their preservation, their inventory and the published result data.
- The report: the official outcomes, the complete accounting, final and first-submission success, the paired outcomes, the diagnostic annotations, the mechanism of each refusal, what token use consists of, the efficiency figures as description, the account of how the model used each route, setup effort, the limits, and every failure.
- The independent audit of the report against the raw records.
- One recommended next scope with its justification, and the updated list of what a later study still requires.
- The frame of the work in local mode: the task record, the checks for what the scope changes, integration and the local closing state.

Affected at capture, by name: `TRIAL-ADMISSION.json` in one place, the authorization; new files for the decision record, the report, the published evidence, the inventory, the review and the list of remaining requirements, at places that the plan chooses outside the bound paths; a new output directory outside every checkout; `STATUS.md` and `docs/workflow/CURRENT.json` for the closing state; a new task directory under `docs/workflow/tasks/`; the knowledge and memory catalogs at closeout; and the owner's Mac, for the client, Blender and the plan allowance.

## Out of scope

- Selecting this scope and authorizing the measured run. This document records one decision of the owner, U02, and no selection and no authorization.
- A plan for this work and its execution. Each needs its own instruction from the owner.
- Any change to what is frozen or admitted: C253's protocol, scoring, run plan and corpus, the amendment, the trial contract, the inputs, the runner, the checking path, the C255 checker, the terms of the refusal rule, a tolerance or a limit.
- A second run, an amended plan and a new admission. X2 names them as a possible next scope. The one exception is the bounded correction after a refused launch under REQ-010, which needs the owner's decision.
- The later study on new, unseen assembly families: its corpus, its tasks, its roster, its plan, its decision rule and its precision justification. REQ-025 carries IR's conditions forward as proposals.
- The OpenUSD-native assessment and any OpenUSD route. IR places the assessment before the later study's roster is frozen.
- An improvement of the agent interface, and the repair of any defect that the run reveals. X3 and X4 name them as possible next scopes.
- Acceptance rules that admit different correct implementations. The report shows where the frozen literal form rejected correct behaviour; changing the rule is later work.
- Development memory M3 and M4, the remaining C260 groups, further receiver work, new language features, broader physics, and the repair of main's known failing test.
- Any call to a real model through the trial's adapter other than the 36 attempts, a counting call included, unless the owner authorizes it; any use of an API key; any paid execution.
- Claims about an advantage of either route, about an effect of OntoKin's syntax apart from the whole workflow, about performance on other assemblies, and claims of full A1, C260 qualification, product or release acceptance, live physics or destination support.
- An investment decision. U02 decides what kind of result may justify a larger study; this run's results are descriptive and decide nothing.
- Corrections of the stale C274 records that LP observed.
- Hosted CI, and committing or publishing this document.

## Task requirements

### REQ-001 — Work starts in local mode, after the owner has selected the scope
- Requirement: Work on this scope starts only after the owner has selected it, from `LOCAL-START-HERE.md` in the owner's persistent clone, with the actual local and remote state reconciled, and under its own task record in the existing repository workflow.
- Source: IR, opening — "I recommend making the next scope the first measured, 36-attempt agent trial"; IR recommends and selects nothing.
- Source: CUR — `active_task` and `execution_mode` are null and the next action is `awaiting_user_direction`; WF, LOCAL-START-HERE — "With no selected scope, report the state and ask."
- Source: WF, PROTOCOL section 3 — "Before substantial implementation, create/resume `docs/workflow/tasks/ID/`: `REQUIREMENTS.md`, `PLAN.md`, `task.json`."
- Acceptance: No task record, branch or worktree for this scope exists before the owner's explicit selection, and the approval of this document is not that selection.
- Acceptance: The session's startup report, given to the owner before the first change, names the branch, the local head, the remote head read with `git ls-remote --heads origin`, the tracked changes, the untracked work, the worktrees, the work branches and the state of the lease.
- Acceptance: The task record names the execution mode `local`, names `e4236225d383408f14af79cee5e2f9b7a0f95b9e` as the revision that IR reviewed, and cites this document by its identifier, revision and SHA-256.
- Depends on: None.

### REQ-002 — Nothing frozen or admitted changes
- Requirement: The run uses the frozen comparison and the admitted setup exactly as they are: C253's protocol, scoring specification, run plan and corpus, the amendment, the trial contract at version 6, the inputs, the runner, the checking path, the C255 checker and the `ontokin` package keep their bytes for the whole scope. The one exception is a recorded correction after a refused launch under REQ-010.
- Source: IR section 2 — "I support using the existing admission and launch process on the admitted local environment."
- Source: IR section 4 — "I agree with retaining the frozen rules for this run. The owner has accepted their named limits, and changing them now would reopen admission."
- Source: IR section 3 — "Keep the present qualification’s frozen scoring intact."
- Source: RP, `executionAdmission.unknownInputPolicy` — "changes to budgets/order/endpoints require a versioned protocol amendment before outcomes."
- Source: T274, `owner_decisions` — on 2026-11-30 the owner accepted the admission's named limits and kept the frozen terms of the refusal rule.
- Source: AG — "Never change expectations to pass tests."
- Acceptance: On the scope's branch no bound path differs from the admitted revision `74d541e2f4872675b2087a5abaecef23ad902c71`: the code digest stays `6a6d362d41e05f2e67b3302d2b88e86aaafb717fd0804764ae42f9c409fbe9eb`, `RUN-PLAN.json` keeps the SHA-256 `f0338df8f33d4a9c58aa9b41d03c22260f22a0820b3e17ac834e65059d74d86b`, and `RUN-PLAN-AMENDMENT-1.json` keeps `9bca9b258b5f0270d3b3f84b9f31c5ce7a3bd54234e8b135946f270345ac1714`.
- Acceptance: `PROTOCOL.md`, `SCORING.md` and `corpus.json` of C253, `TRIAL-CONTRACT.md` of C274 and the files under the `evidence/` directories of C272, C273 and C274 keep their bytes, which a comparison with the base revision shows.
- Acceptance: No tolerance, endpoint, expected value, limit, order, scoring term or historical expectation is changed, before or after results.
- Acceptance: The admission record changes in one place only, the authorization of REQ-004, and every file that the scope adds lies outside the bound paths.
- Acceptance: Where REQ-010 leads to a recorded correction before the run, the values of the new admission take the place of the values named here, and the report says so.
- Depends on: None.

### REQ-003 — The executing checkout and environment match the admission before the first attempt and after the last
- Requirement: The checkout, the inputs, the client, the interpreter, Blender and the other bound identities equal the admission record when the run starts, and they are shown to be the same when it has ended.
- Source: IR section 2 — "Preserve the executing checkout, inputs, client, and dependencies throughout the run."
- Source: IR section 2 — "The launch checks bind more than ontokin/ and the client version. They also check the runner, scoring code, inputs, Python executable and library, Blender, and relevant environment identities. The practical requirement is that the executing checkout and environment match the admission. A clean Git tree alone does not establish readiness."
- Source: QT, `preflight` — the checks of a run with `--provider cli`: a clean tree; the admitted revision as an ancestor of the head; the bindings `runner`, `plan`, `inputs`, `tools`, `checks`, `interpreter` and `model`; the Blender executable; the decision; the authorization and ceiling; the access boundary; and a recorded reason for every null model field.
- Source: G — the launch command measures the bindings once, before the first attempt, and again only when a run is continued; the adapter reads the client's version and SHA-256 once and then starts the client by its path for every attempt.
- Acceptance: The run's `preflight.json` shows that every check of the launch command passed with `--provider cli`, the access-boundary test among them.
- Acceptance: After the last attempt the bindings are measured again without a model call and equal the admitted ones: the code digest, the plan and its amendment, the inputs, the Blender executable and its confinement, the checking path, the interpreter's binary and library, and the client's version and SHA-256. The head and the clean tree of the executing checkout are the same as at the preflight.
- Acceptance: No other work changes the executing checkout, its environment or the client between the preflight and that second measurement; an update of the client in that time is a difference.
- Acceptance: A difference that the second measurement finds is reported with the attempts it can have affected; those attempts are flagged in the report and stay in their denominators.
- Depends on: REQ-002

### REQ-004 — No measured attempt starts without the owner's recorded authorization and ceiling
- Requirement: The run starts only after the owner has authorized the measured run with a ceiling in counted tokens, and that authorization is recorded in the admission record as the launch command requires.
- Source: IR section 2 — "My recommendation is to use the documented ceiling for this unchanged run and treat it as maximum authorized exposure. It is not a prediction of consumption, a dollar price, or a guarantee that the subscription allowance will accommodate the run."
- Source: EC, "Authorization and refusal rules for the runner" — "The launch command refuses to start measured attempts with the real method until an authorization for the measured run, given with the following scope's selection, is recorded in the admission record's `authorization.measuredRun` with its `date`, its `method` (`cli`) and its `ceiling` in counted tokens."
- Source: QT, `ceiling_problems` and `upper_bound` — the ceiling's `countedTokens` is an integer that the run's upper bound, 19,958,400 under the plan in force, does not exceed.
- Source: ST — the next unmet gate "needs the owner's authorization of the measured run and its ceiling: at least 19,958,400 counted tokens, the run's upper bound".
- Source: AG — "Do not wait for hosted CI, retry blocked jobs or enable paid execution."
- Acceptance: `TRIAL-ADMISSION.json` holds `authorization.measuredRun` with the date, the method `cli` and a ceiling of at least 19,958,400 counted tokens, as the owner gave it with the scope's selection. IR recommends that figure, B2, and so does LP.
- Acceptance: The authorization is recorded before the launch, by a commit that changes nothing else in the admission record and no bound path.
- Acceptance: The record of the authorization and the report call the ceiling the maximum authorized exposure, and say that it is no prediction of consumption, no price and no guarantee that the plan allowance covers the run.
- Acceptance: No API key is read or used, nothing is billed per token, and the trial's adapter makes no call to a real model other than the attempts of the admitted run.
- Acceptance: The approval of this document is not the authorization.
- Depends on: REQ-001

### REQ-005 — Budget figures are stated as what they are
- Requirement: Every record of the scope that cites a budget figure gives the meaning that IR attaches to it.
- Source: IR section 2, B1 to B4 — the table reproduced under "Captured user intent".
- Source: IR section 2 — "The large authorization bound exists because the runner checks token consumption after a call has completed. The final call can carry the attempt past its nominal threshold before the runner stops it. The lower workload estimates assume 300 output tokens per call; actual reasoning and output on these tasks remain unmeasured."
- Source: TC section 4, PP and WL — the derivations of 554,400 counted tokens for one attempt, of 19,958,400 for the run, and of the expected 20,000 to 80,000 for one attempt.
- Acceptance: 128,000 is called the amended stopping threshold for one attempt, checked after each model response (B1). 19,958,400 is called the bound that the launch command compares with the ceiling, which includes the call that takes an attempt past its threshold (B2). A figure of about 0.7 to 2.9 million is called planning arithmetic from illustrative call sequences (B3). 600 s for an attempt and six hours for 36 are called the sum of the attempt limits, to which setup, collection, reporting and review add time (B4).
- Acceptance: No record states a figure in money for the run, and none presents a planning figure as observed consumption.
- Acceptance: After the run the report sets the measured consumption beside B1 to B3.
- Depends on: None.

### REQ-006 — The allowance and the host are prepared for a run that is mostly unattended
- Requirement: Before the launch the available plan allowance is checked, no heavy agent session competes with the run while it executes, and "half a day, mostly unattended" is treated as a working estimate.
- Source: IR section 2 — "I would also treat “half a day, mostly unattended” as a working estimate. Check the available allowance and avoid competing heavy agent sessions during execution."
- Source: EC, S6 — the run draws on the owner's plan allowance and is not billed per token.
- Source: RP, `scoring.postStartFailure` — "Count unsuccessful in primary operational denominator; retain cause", which is what an exhausted allowance would cost every attempt that starts after it.
- Acceptance: A record made before the launch states what was observed of the available allowance, by what means and at what time. Where no figure can be read, the record says so and invents none.
- Acceptance: The owner is told before the launch that other heavy sessions on the same subscription compete with the run.
- Acceptance: While the run executes, the local agent's session does read-only monitoring and record keeping only; it starts no subagent and no other model work.
- Acceptance: The report gives the time that the run and each later step actually took, apart from the sum of the attempt limits.
- Depends on: None.

### REQ-007 — The owner's prospective decision on efficiency is recorded before the first measured attempt
- Requirement: A dated decision record in the repository holds the owner's decision of U02, and its commit precedes the start of the first measured attempt.
- Source: U02 — the owner chose "Yes, as the recommendation words it".
- Source: IR section 3 — "I recommend recording this prospective decision before seeing the first token ratios:" and then "A meaningful efficiency improvement at comparable verified success may justify a larger study and, if confirmed there, further investment."
- Source: IR section 3 — "For the later study, use the existing 30% reduction and five-point success margin as the starting proposal. Justify and freeze the complete decision rule before execution, including uncertainty and how alternative success criteria will be handled. Those numbers are project choices, not established standards."
- Source: IR section 3 — "Keep the present qualification’s frozen scoring intact. Its results remain descriptive; the prospective decision changes how a later, eligible study should be designed."
- Source: RR — "**The owner's pending decision** whether an efficiency benefit at comparable success can justify further investment. It is due before the later study's results, and nothing in the run plan's decision rules is changed here."
- Source: GL, "Evidence before expansion" — "Suggested provisional investment thresholds: **20 percentage-point success gain or 30% effort reduction at non-inferior success**; not adopted standards/release criteria/results."
- Acceptance: The record quotes the decision in the words above, names the owner, the date and U02 as its source, and its commit is earlier than the time of the run's preflight.
- Acceptance: The record states that the 30% reduction and the five-point success margin are the starting proposal for the later study, that the complete decision rule of that study, with its uncertainty and its handling of other success criteria, is justified and frozen before that study runs, and that the numbers are project choices.
- Acceptance: The record states what does not change: `RUN-PLAN.json` and its amendment keep their bytes, the analysis rules of this qualification stay as frozen, and this run's results are descriptive.
- Acceptance: No record of the scope draws an investment conclusion from this run's token ratios.
- Depends on: REQ-001

### REQ-008 — The 36 attempts run once, through the admitted launch command, in the frozen order
- Requirement: The measured run is one execution of `qualify_trial.py run` with the admission record and `--provider cli`, which runs the 36 attempts of the plan in force one after another, each in a new thread and a new workspace.
- Source: IR section 1 — the table of the experiment reproduced under "Captured user intent".
- Source: IR section 2 — "I support using the existing admission and launch process on the admitted local environment."
- Source: RP, `design` — `taskOrderByRepetition`, `routeOrderByRepetition`, `parallelAttempts` false and `crossAttemptState`: "Fresh workspace and model context; no prior outputs, answers or grader state."
- Source: RP, `budgets`, with AM — the limits in force, `humanCorrections` 0 and `networkInTrial` false.
- Source: RD — the command, and its output directory "outside every checkout".
- Acceptance: The run's records show 36 slots in RP's order, 24 on V1 and V2 and 12 on N1, 18 on each route, under the plan in force and one model configuration: `claude-opus-5-5` at effort `medium` through Claude Code on the owner's subscription.
- Acceptance: The output directory is new and lies outside every checkout.
- Acceptance: No person and no agent takes part in a thread, nothing is done by hand between attempts, and no human correction is made.
- Acceptance: No frozen case is given to a real model before the run, and no input is tuned against a real model's answers.
- Depends on: REQ-003, REQ-004, REQ-006, REQ-007

### REQ-009 — An interruption is handled by the existing commands, and no attempt is replaced
- Requirement: An interrupted run is closed or continued only by the launch command's `reconcile` and `continue`, every started attempt keeps its record and its place in its denominator, and no attempt is run again without the owner's decision.
- Source: IR section 4 — "If execution is interrupted, use the existing reconciliation and continuation commands. They preserve started attempts and continue unstarted slots without quietly replacing failed attempts."
- Source: TC section 11 — "An interrupted attempt is never run again by either command; a rerun is the owner's decision under the run plan"; an attempt interrupted before its `attempt-start` entry "never started", and "its slot runs again under a new identifier".
- Source: MON, "Rules during a run" — "An attempt that the monitor shows as stalled is left to the runner's limits. The local agent does not stop, resume or retry it."
- Source: RP, `budgets.stopRule` — "do not retry blindly or silently extend limits."; RP, `scoring.unavailableBeforeStart` — "Coverage limitation, no outcome in attempted denominator".
- Acceptance: After an interruption the run's records show `reconcile` or `continue` with the run's own admission record and provider, the interrupted attempt with the terminal cause `interrupted` in its denominator, and only slots that never started run afterwards.
- Acceptance: An attempt interrupted during setup, before its `attempt-start` entry, is named in the results as abandoned before its start, with its directory kept.
- Acceptance: A rerun exists only with the owner's recorded decision, carries the identifier of the attempt it repeats, and replaces nothing: both attempts stay in the records and in the report.
- Acceptance: Where the local agent itself halts the run, the cause lies outside the attempts' outcomes on the cases, such as an outage of the provider, an exhausted allowance or a failure of the host, and the record gives the cause with its evidence.
- Depends on: REQ-008

### REQ-010 — A refused launch is reported as a concrete problem and corrected only by a recorded change
- Requirement: When the launch command refuses to start, the scope reports the difference it found and corrects only that difference; it does not become another preparation phase.
- Source: IR, opening — "Another general preparation phase would have limited value unless the existing launch checks identify a concrete problem."
- Source: IR section 2 — its heading, "Keep the existing experiment fixed, and describe its budget accurately".
- Source: RP, `executionAdmission.unknownInputPolicy` — "Null is a blocker, never a wildcard or instruction to guess."
- Source: TC, opening — "A change after work has started is a new version with its reason, and every result names the version under which it was judged."
- Acceptance: A refusal is recorded with the problems that the command printed, and the owner is told what differs.
- Acceptance: Where the admitted input still exists unchanged, for instance the admitted version of the client, it is put back and no record changes.
- Acceptance: Any other correction, of a binding, the plan in force, the inputs, the runner or the checks, is a new version with its reason, the owner's decision and an independent review of the change before any measured attempt. No bound value is edited so that a check passes.
- Acceptance: No attempt starts while a check of the preflight fails.
- Depends on: REQ-003

### REQ-011 — The raw records of every started attempt are preserved unchanged and durably
- Requirement: Everything that the run wrote is kept as it was written, and the bytes that cannot be produced again exist in a durable form beyond the one output directory.
- Source: IR section 7 — the completion condition names "preserved raw records".
- Source: RM, gate A2 — "Raw attempts, failed/limited runs, paired outcomes, uncertainty and setup/maintenance costs."
- Source: WF, PROTOCOL section 8 — "Byte recovery requires committed checkpoint, patch, Git bundle or saved recovery file; temporary path/description is insufficient." and "an ignored directory on one disk is no backup."
- Source: WF, PROTOCOL section 5 — "Distinguish passed/failed/not-run; preserve failures/interruptions."
- Source: EC — every thread on the subscription receives the account's email address, and "the address is written to no committed record".
- Acceptance: The run's output directory is kept as written and nothing in it is edited afterwards: every attempt's hash chain verifies, and an inventory in the repository gives the path, the size and the SHA-256 of every file of each attempt's record, its `bytes/` and its judgment, and of the run's preflight, run state, labels and results.
- Acceptance: Those files exist in a second durable form, verified against the inventory, before the scope closes. The records of failed, interrupted and abandoned attempts and of any stopped run are included.
- Acceptance: The official result tables and the per-attempt data that the report cites are published in the repository in machine-readable form.
- Acceptance: Nothing committed or published holds the account's email address or a credential, which a scan before the evidence commit shows.
- Depends on: REQ-008

### REQ-012 — The frozen scoring gives the official outcomes
- Requirement: Every attempt is judged by the admitted checking path under the frozen rules, and that judgment is the official outcome, which nothing replaces.
- Source: IR section 4 — "Keep the official score unchanged" and "These diagnostic annotations should explain the evidence without silently replacing the frozen outcomes."
- Source: SC, "Scoring and denominator" — "Once an admitted attempt is started, no later category change removes it." For an invalid or corrupt evaluator result: "Quarantine the entire affected comparison, retain all attempts and label analysis invalid pending a separately versioned correction. Do not hand-fix scores."
- Source: RP, `scoring.evaluatorMasking` — "Opaque attempt IDs and locked component scores before route-label join; artifact formats may reveal route, so masking is partial."
- Source: RP, `analysis.decisionStates` — the states a result can have.
- Acceptance: The official results are the `results.json` that the launch command writes, with the digest of the component scores fixed before the route labels were joined.
- Acceptance: No score is edited by hand, no attempt is judged again under a changed rule, and no attempt leaves its denominator.
- Acceptance: A fault of the evaluator found during or after the run quarantines the affected comparison: all attempts are kept, the analysis is labelled invalid, and the report says so in its first lines.
- Acceptance: The report names the state of the result in the terms of RP's `analysis.decisionStates`.
- Depends on: REQ-008

### REQ-013 — Every attempt is accounted for
- Requirement: The report includes every started attempt with its final result, its usage, its time, its repairs and the reason for a failure, and it shows every slot of the schedule.
- Source: IR section 4 — "The report should include every started attempt, its final result, token usage, elapsed time, repair count, and reason for failure. Invalid cases need their own denominator. Provider failures after an attempt starts remain in the primary denominator; the plan permits a separate sensitivity summary for externally evidenced infrastructure incidents. Missing token usage must remain missing, rather than becoming zero."
- Source: SC, "Scoring and denominator" — "Publish counts of eligible, started, completed, missing, failed and successful attempts." and "Do not mix easy rejections into the valid-task success rate."
- Source: RP, `budgets.tokenAccounting` — "Retain input, cached-input and output separately. If complete consistent usage cannot be established, token efficiency is unscorable, not zero."
- Source: TC section 6 — an attempt with missing usage "stays started and unsuccessful in the primary denominator and is flagged as an incident; its token total is `missing`, never zero or an estimate".
- Source: RR — the run's report gives "every timeout, failure, abstention and exhausted limit" and "actual token usage, tool calls, repairs and elapsed time".
- Acceptance: A table has one row for each of the 36 slots: the route, the case, the repetition, whether it started, its terminal cause, the official outcome, the input, cached-input and output tokens with their counted total, the elapsed time, the tool calls, the submissions, the repairs and, for an unsuccessful attempt, the reason.
- Acceptance: The counts of eligible, started, completed, missing, failed and successful attempts are given for each route, with N1 in its own denominator.
- Acceptance: A provider failure after an attempt's start counts as unsuccessful in the primary counts. A sensitivity summary that leaves out only incidents with external evidence stands beside the primary counts and never replaces them.
- Acceptance: A missing usage figure is shown as missing in every table and enters no sum, mean, median or ratio as a number.
- Acceptance: A slot that did not run and an attempt abandoned before its start are listed with the reason, apart from the started attempts.
- Depends on: REQ-012

### REQ-014 — Final task success leads, and first-submission success carries its qualification
- Requirement: The report's comparison leads with final end-to-end success on the valid cases and gives first-submission success beside it, with the statement of what a first submission means on each route.
- Source: IR section 4 — "First-submission success has different meanings on the two routes. Blender can build and receive validation feedback before its first submission. OntoKin’s edit is itself the checked submission. Therefore, final end-to-end success should lead the comparison, with first-submission results reported alongside that qualification."
- Source: RP, `scoring.primaryEndpoint` — "Final end-to-end success proportion over all started valid V1/V2 attempts per admitted route"; RP, `scoring.comparisonTable` — `both_pass`, `ontokin_only`, `baseline_only`, `neither`.
- Source: RP, `analysis.uncertainty.currentQualification` — "Publish exact paired counts, all six per-case outcomes, ranges and median token ratios. Population confidence interval is null with reason one public assembly family; do not bootstrap repeated tasks as independent assemblies or print zero-width population intervals."
- Source: TA, `limits` — "A comparison of first-pass success must state it (review 1, N4)."
- Acceptance: The first result that the report states is final success on V1 and V2 for each route, as counts over all started valid attempts.
- Acceptance: Wherever first-submission success appears, the same passage says that the Blender thread can build and see its unit check before it submits, while OntoKin's first edit is its first checked candidate.
- Acceptance: The paired table gives, for each valid case and repetition, both pass, OntoKin only, baseline only or neither, and all six outcomes of each case on each route are shown.
- Acceptance: No population interval is computed or printed, and the reason is given.
- Depends on: REQ-012

### REQ-015 — Scoring mismatches are identified in both directions, beside the official scores
- Requirement: The report identifies, as diagnostic annotations that leave the official outcomes unchanged, correct behaviour that the frozen literal form or the refusal wording rule rejected, and incorrect explanations that the wording rule accepted.
- Source: IR section 4 — "The local recommendation mentions correct answers that fail because of literal form or refusal wording. There is another limitation: the refusal scorer can also accept an incorrect explanation."
- Source: IR section 4 — "Consequently, a passing author-refusal score does not, by itself, demonstrate correct understanding."
- Source: IR section 4, A1 and A2 — "Correct behavior rejected by the frozen representation or wording rule." and "Incorrect explanations accepted by the wording rule."
- Source: RF, `RULE` — its limit: "lexical: an explanation that names both quantities for a wrong reason passes; an explanation that states the dimensions in other words fails".
- Source: TA, `limits` — "The frozen literal form is scored: a correct change written in another form fails (D09)."
- Source: T274, `owner_decisions` — on the terms of the refusal rule: "Keep the frozen terms; the stated limit goes into the following scope's report".
- Source: MON — "A statement about why the model acted is the local agent's reading. It goes into the account's `readings`, marked as such, and never into the facts."
- Acceptance: Every attempt that is officially unsuccessful is examined for A1. An annotation marks a valid-case attempt in which the requested change was made and nothing else changed but the form differs from the frozen literal, and an N1 refusal whose explanation states the incompatibility correctly in words outside the rule's terms.
- Acceptance: Every N1 attempt that passes by the agent's own refusal has its explanation quoted and is examined for A2. An annotation marks an explanation that names both quantities for a wrong reason.
- Acceptance: Each annotation names the entries of the record on which it rests and is marked as a reading. The official outcome of the attempt stays as judged, and the report shows the official counts and the annotated counts side by side, never as one figure.
- Acceptance: The annotation classes are those of this document; a class that is added after results are seen is named as added afterwards.
- Depends on: REQ-012

### REQ-016 — Every refusal names what produced it
- Requirement: For the invalid case the report gives, attempt by attempt, whether the refusal came from OntoKin's compiler, from the Blender route's unit-checking script, from the model itself or only from the surrounding runner.
- Source: IR section 4, A3 — "Refusals produced by OntoKin’s compiler, Blender’s unit-checking script, the model, or only the surrounding runner."
- Source: SC, "Scoring and denominator" — "Record whether that diagnostic came from its compiler, script/unit validator or an explicit author refusal. These are distinct mechanisms; none is silently called native type checking. A rejection produced only by the common harness records protected accepted state, but does not satisfy the route-rejection predicate."
- Source: TC section 10 and RF — the mechanisms `compiler`, `script_unit_validator`, `author_refusal` and `harness`: "The four stay distinct and are never merged." and "A refusal on V1 or V2 is an abstention, scored unsuccessful."
- Source: RR — the run's report gives "the invalid case apart, with the mechanism of each refusal".
- Acceptance: The N1 table has its own denominator. For each of its 12 attempts it gives the mechanism as the checks derived it from the route's own bytes, or none, and whether the accepted source, dependencies and artifacts stayed unchanged in every byte.
- Acceptance: The four mechanisms are counted apart for each route, and a refusal by the runner alone is shown as protection of the accepted state that earns no credit.
- Acceptance: A refusal on V1 or V2 is listed as an abstention among the unsuccessful valid attempts.
- Depends on: REQ-012

### REQ-017 — The report shows what token use consists of
- Requirement: From the recorded calls the report determines, for each route, which part of the conversation contributes most to the counted tokens: instructions, reference material, tool responses, repeated history, model output or repairs.
- Source: IR section 5 — "Token efficiency depends on the entire conversation: instructions, reference material, tool responses, repeated history, model output, and repairs." and "The first report should use the recorded calls to determine which of these contributes most. Label any estimated breakdown clearly."
- Source: IR section 5 — "My inference is that inspection and edit feedback could consume a substantial portion of OntoKin’s interaction budget."
- Source: WL — the first request is estimated at about 7,320 tokens on the OntoKin route and about 6,090 on the Blender route; an accepted OntoKin `edit` response measured 7,307 tokens after shortening from about 30 KB to the 12,000-byte bound; "Every call resends the whole conversation."; the sequences assume 300 output tokens for each call.
- Source: TC, appendix A — each `model-response` entry keeps the call's usage, and each `tool-result` entry the text that was sent back with its size.
- Acceptance: For each route the report gives the counted tokens by part, as totals over the route's attempts and as the share of each part, and names the part that contributes most.
- Acceptance: The report says how each part is delimited, so that no token is counted in two parts without saying so.
- Acceptance: A figure taken from the provider's usage report is called measured. A figure derived from bytes or from differences between calls is called an estimate, with its method. The two are never added without that label.
- Acceptance: The report states whether OntoKin's tool responses and their repetition in later calls dominate that route's token use, which is the fact on which X3 depends.
- Acceptance: The report sets the measured first request, the measured size of tool responses and the measured output and thinking of a call beside WL's figures and beside the output limit of 8,000 tokens.
- Acceptance: No further call to a real model is made to count tokens unless the owner authorizes it.
- Depends on: REQ-011

### REQ-018 — Efficiency results of this run are reported as description
- Requirement: The report gives the token and time results that the frozen plan asks for and draws no cost or advantage conclusion from them.
- Source: RP, `analysis.efficiencySummary` — "Report every attempt. For pairs where both routes succeed, report the median OntoKin/baseline token ratio and paired elapsed/token differences, plus the number and identity of excluded non-joint-success pairs. Never use this selected subset alone as a cost-benefit claim."
- Source: IR section 3 — "Its results remain descriptive; the prospective decision changes how a later, eligible study should be designed."
- Source: RP, `analysis.secondaryEffortRule` — "Current one-family public corpus cannot pass it as an advantage claim."
- Acceptance: For the pairs in which both routes succeed, the report gives the median ratio of OntoKin's counted tokens to the Blender route's and the paired differences in tokens and elapsed time, with the number and the identity of the pairs left out.
- Acceptance: The same passage says that the figures describe three cases of one family and decide nothing about investment.
- Depends on: REQ-013

### REQ-019 — The local agent follows the threads without taking part and reports how the model used each route
- Requirement: The local agent reads each thread's record, during the run or after it, takes no part in any thread, and the report gives an account of how the model used the functions of each route.
- Source: N — "The local AI agent should monitor it to see how it uses the functionality of OntoKin."
- Source: PT, D13 — "Following the 36 attempts and reporting on them belongs to the following scope."
- Source: MON — the monitor "has no means to act"; "Nothing seen during a run changes the task sheet, the packs, the tool definitions, the limits or the runner for the remaining attempts of that run."; the account lists "each function that the thread called" and "the offered functions that the thread never used".
- Source: RR — the run's report gives "the local agent's account of how the model used each route".
- Acceptance: An account in the form `ontokin.c274.usage-account/1` exists for every started attempt, made from its record alone.
- Acceptance: The report summarizes, for each route, which functions the threads called and in what order, which offered functions they never used, which diagnostics they met and what they did next, under the same headings for both routes.
- Acceptance: Recorded facts and the local agent's readings are kept apart, and each reading is marked.
- Acceptance: The run's inputs, limits and runner are the same for the last attempt as for the first, whatever was seen in between.
- Depends on: REQ-011

### REQ-020 — Setup and maintenance effort is reported apart from the effort of an attempt
- Requirement: The report keeps the effort of preparing and maintaining each route apart from what an attempt consumes, and adds this scope's own effort.
- Source: RP, `analysis.setupCost` — "Report route scaffold/reference-pack/environment/oracle engineering time, tokens, tool cost and maintenance separately, with exact artifacts. No invented amortization denominator or dollar costs without observed prices."
- Source: RM, "Comparison design requirements" — "Route-specific adapters, reusable setup and maintenance costs must be recorded separately from per-task cost and included in the investment decision."
- Source: RR — the run's report gives "setup and maintenance effort apart from per-attempt effort".
- Source: IR section 7 — the completion condition asks for "a report that accounts for failures and costs".
- Acceptance: The report cites the setup-effort records of C273 and C274 for each route and for the shared parts, and adds the time and the model usage of this scope's launch, monitoring, report and review where the application reports them.
- Acceptance: No figure in money is given, and no setup cost is divided over assumed future tasks.
- Depends on: None.

### REQ-021 — The limits are visible, and results stay within them
- Requirement: The report states the limits under which the result holds, in the place where a reader meets the result, and no record of the scope claims more than a qualification on one family.
- Source: IR section 4 — "The report must nevertheless make those limits visible."
- Source: IR section 4, A4 — "The disclosed limitation in the OntoKin timing check."
- Source: IR section 1 — "The frozen plan explicitly makes this population ineligible for an advantage claim, regardless of how favorable the results appear." and "Similar results on these simple edits would leave the broader value of OntoKin unresolved."
- Source: IR section 6 — "Because the current routes use different exporters and supporting machinery, their comparison concerns complete workflows; attributing a difference specifically to the language would require a stronger experimental design."
- Source: TA, `limits` — the named limits of the admission, among them the time tolerance of 1e-6 s that is not observable apart on the OntoKin route (B-O3), the sampling settings that cannot be set, the missing serving fingerprint and the client's additions to every thread.
- Source: AG — "Claim no untested destination, universal numerical accuracy, unrun benchmark/job or whole-product coverage from a small corpus."
- Acceptance: The report's summary names, beside the result: one public, previously used family with three cases; a deterministic balanced order; different exporters on the two routes; the frozen literal form; the lexical refusal rule in both directions; the time tolerance on the OntoKin route; and what the method cannot set or show.
- Acceptance: No record states or implies an advantage of either route, an effect of OntoKin's syntax apart from the whole workflow, performance on other assemblies, or readiness beyond this family, this host and the pinned model.
- Acceptance: Where the two routes' results are close, the report says that the broader value of OntoKin stays unresolved. Where they differ, it says that the difference belongs to the complete workflows on these cases.
- Depends on: None.

### REQ-022 — Failures stay visible
- Requirement: Refused launches, stopped or interrupted runs, abandoned and failed attempts and every defect found in the scope are kept and named in the report.
- Source: IR section 1 — the question for the scope includes "what causes failures".
- Source: AG — "Expose unsupported behavior, loss, failure, stale results."
- Source: WF, PROTOCOL section 5 — "Distinguish passed/failed/not-run; preserve failures/interruptions."
- Acceptance: The report has a table of refused launches and of stopped, interrupted or superseded runs, with what followed each and where its record lies.
- Acceptance: A defect found in the runner, the checks or the inputs is reported with the attempts it affects. It is not repaired under the bound paths in this scope, and the affected results are labelled.
- Depends on: None.

### REQ-023 — An independent reviewer audits the report against the raw records
- Requirement: A reviewer who took no part in the launch, the monitoring or the writing of the report checks the report against the preserved records, and the scope does not close before the mandatory findings are resolved.
- Source: IR, opening — the trial is "followed by an independent review"; IR section 7 — the completion condition names "an independent audit against those records".
- Source: WF, PROTOCOL section 5 — "Required independent review: reviewer identity, inspected candidate, acceptance criteria. Resolve mandatory findings; re-review affected changes; self-review cannot close this gate."
- Source: `ROLE.md` — "Independence requires an actual separate worker inspecting the candidate."
- Acceptance: The review record names the reviewer, the inspected revision, the records it read and what it ran.
- Acceptance: From the raw records the reviewer checks that all 36 slots are accounted for; that every attempt's hash chain verifies and its files match the inventory; that each count and figure of the report follows from the official results and the attempt records; that each diagnostic annotation rests on the entries it names; that measured and estimated token figures are labelled correctly; that no attempt was rerun, replaced, removed or judged again; that the claims stay within the limits of REQ-021; and that the facts given for the recommended next action match the records.
- Acceptance: Each mandatory finding is resolved and the changed part is reviewed again; the report that is integrated is the reviewed one.
- Acceptance: The review starts after the run has ended.
- Depends on: REQ-011, REQ-013, REQ-015, REQ-017, REQ-021, REQ-024

### REQ-024 — The measured result selects one next action
- Requirement: The scope ends with exactly one recommended next scope, chosen from IR's five cases by what the run showed, with its justification; the selection itself remains the owner's.
- Source: IR section 7 — "After the report, select one concrete action:" with the rows X1 to X5 reproduced under "Captured user intent".
- Source: IR section 5 — "If repeated feedback dominates, the next implementation scope should be a focused improvement to the agent interface: concise results with the information needed for the next action, detailed inspection on request, and complete evidence retained outside the model’s working context. Measure the revised workflow in a separately admitted comparison."
- Source: RP, `analysis.guardrailRule` — "Any accepted invalid state, collateral semantic damage or false provenance blocks an expansion recommendation regardless of aggregate score."
- Source: RM, "Proceed, revise or reduce scope" — "Fix that bounded defect, preserve the failed attempt and separately authorize a new protocol/run. Do not retrofit thresholds to the result."
- Source: WF, LOCAL-START-HERE — "It selects no new product milestone, even when another task is blocked."
- Acceptance: The closing report names one of X1 to X5 as the recommended next scope. For each of the five rows it gives the measured facts that bear on the row's condition and the reason why the row was or was not chosen.
- Acceptance: Where X3 is recommended, the recommendation carries IR's description of the improvement and of its separately admitted measurement. Where X4 is recommended, the failed attempt is named as the regression example. Where X2 is recommended, the specific experimental problem is named, and the new run is described as separately versioned and separately authorized.
- Acceptance: An accepted invalid state, collateral semantic damage or false provenance, which RP's guardrail rule names, is treated as the defect of X4 and blocks a recommendation to expand. While the analysis is labelled invalid by an evaluator fault, the recommendation is the correction of that fault under X2.
- Acceptance: IR gives no numeric threshold for "dominate", "reliable" or "nearly equal", and the report invents none: it states the measured quantities and its judgment.
- Acceptance: CUR names the recommended scope as a suggested task that awaits the owner's direction, and no work on it starts in this scope.
- Depends on: REQ-013, REQ-017

### REQ-025 — The conditions for the later study are carried forward as proposals
- Requirement: The scope's closing records carry IR's conditions for a later advantage study and the owner's decision of U02 forward, each marked as a proposal or as a decision, and carry out none of them.
- Source: IR section 6 — "I agree that any advantage claim needs new, unseen assembly families. I would broaden the task selection beyond “tasks OntoKin is expected to win.”" and "Select tasks because they represent what you want agents to accomplish."
- Source: IR section 6, K1 to K5 — the five candidates, and "These are proposed evaluation tasks. The current trial does not establish performance on them."
- Source: IR section 6 — "Keep ordinary, straightforward edits in the study as controls. Give the direct workflows fair reference material and useful reusable components, and report the engineering effort required to prepare each route."
- Source: IR section 6 — "I also support the bounded OpenUSD assessment before freezing the later roster." and "Determine what the installed environment can actually author and validate, then decide whether it belongs in the comparison."
- Source: OU, `method_limits` — "Only the files' metadata, digests and the --version output were read."
- Source: RR, "What stays open beyond this scope" — the unseen multi-assembly corpus with a prospective precision justification, acceptance rules that admit different correct implementations, and the OpenUSD-native assessment.
- Acceptance: A list of what a later study still requires, written in this scope beside C274's unchanged list, states: new, unseen assembly families; tasks chosen because they represent what agents are to accomplish, with K1 to K5 named as proposed tasks; ordinary edits kept as controls; fair reference material and useful reusable components for the direct workflows; the engineering effort of each route reported; the limit that a comparison of routes with different exporters concerns complete workflows; and the bounded OpenUSD assessment before the roster is frozen.
- Acceptance: The list gives the state of each entry of C274's list after the run, records the efficiency decision of REQ-007 as made, and says that the complete decision rule of the later study is still to be justified and frozen.
- Acceptance: No corpus, task, route or assessment of the later study is built or run in this scope.
- Depends on: REQ-007

### REQ-026 — Nothing is expanded during this experiment
- Requirement: While this scope runs, no work is done on the deferred subjects and no change is made under the bound paths.
- Source: IR section 7 — "I would retain the local agent’s recommendation to defer memory M3/M4, the remaining C260 groups, additional receiver work, broad language or physics expansion, and the unrelated known test failure during this experiment."
- Source: QT — the bound paths include `ontokin` and `pyproject.toml`, so a change there makes the launch command refuse.
- Source: AG — "Fixing main's known failures is separate work, never a precondition of another branch."
- Acceptance: The scope's branch holds no change for development memory M3 or M4, for the partial C260 groups, for a receiver, for the language, for physics, or for the known failing test `test_force_contract.ForceContractReviewTests.test_original_corpus_and_author_remain_byte_identical`.
- Acceptance: A defect that the run reveals in OntoKin, in a route or in the trial setup is reported and left for the next scope.
- Depends on: None.

### REQ-027 — The checks that the changed scope requires are run
- Requirement: Fresh checks for what the scope actually changes run on the owner's Mac through the checkout's own environment, and a failure that main also shows is classified against main's run on the same host.
- Source: AG, "Verify the actual change" — the table of required checks; "Main's known failures never block a branch"; "When checking would cost far more than the change it checks, tell the owner plainly before going on."
- Source: WF, PROTOCOL section 5 — "Durable evidence: actual source revision/input hashes, environment (interpreter/platform), command, verification settings, artifacts, outcome, logs, relevant remote CI, limits."
- Acceptance: The documentation verifier and the workflow check pass at the candidate revision. A tool that the scope adds has focused tests. Where the scope adds code, the routine driver `tools/check_local.py` runs, and each failure, error or skip is compared with main's recorded run by test identifier and reason.
- Acceptance: No check runs in the executing checkout or its environment between the preflight and the second measurement of REQ-003.
- Acceptance: The record of checks names the commands, the executor, the interpreter, the outcomes and what was not run with the reason.
- Depends on: None.

### REQ-028 — The reviewed work is integrated, and the scope closes on the local closing state
- Requirement: After the independent audit the report and its evidence are integrated into main under the lease by the project's ordinary rule, and the scope closes with truthful records, a verified push state and durable evidence.
- Source: WF, HANDOFF, "Local sessions" — "**Local scope completion** needs all task acceptance, verified integration and resulting main, observed branch and worktree disposition, and a closing report."
- Source: AG — "Authorized integrator publishes result/next unmet gate in STATUS."
- Source: WF, PROTOCOL section 6 — "Before closing substantive verified work: apply" the learning skill, "including its closeout reconciliation of affected records, capabilities and summary; record its disposition".
- Acceptance: The integration happens only after REQ-023 is met, on an observed head and without force, and the resulting main passes its applicable checks.
- Acceptance: `task.json` agrees with the actual acceptance, CUR and ST name the measured result within its limits and the recommended next scope as awaiting the owner's direction, and the branches and worktrees are resolved.
- Acceptance: The learning closeout is applied and its disposition recorded.
- Acceptance: The closing report names what was delivered, the checks that ran, the limits and the one recommended next action.
- Depends on: REQ-023, REQ-027

### REQ-029 — The effort stays in proportion
- Requirement: The scope stays small: the decision record, the authorization, the run, the report and one independent review, with no change under the bound paths. Where a step would cost far more than what it protects, the owner is told plainly before it is taken.
- Source: IR section 2 — "half a day, mostly unattended" is "a working estimate".
- Source: IR, opening — "Another general preparation phase would have limited value unless the existing launch checks identify a concrete problem."
- Source: AG — "When checking would cost far more than the change it checks, tell the owner plainly before going on."
- Acceptance: The plan gives an estimate for each step, and a step that exceeds its estimate materially is reported to the owner with the reason and the options.
- Acceptance: No requirement of this document is read as asking for a second run, a new framework, a renewed review of C272 to C274 or a change of the admitted setup.
- Depends on: None.

## Decisions

- D01: One document for one scope. IR describes the measured run with its report, its audit and its recommendation, and it also looks ahead to a larger study and to a possible improvement of the interface. This document carries the first only. The later study, the OpenUSD assessment and every row of X1 to X5 are next scopes; REQ-024 and REQ-025 record what IR says about them, so that it is not lost.
- D02: IR is a recommendation that the owner supplied. Its statements about this scope are captured as requirements because the owner made it the subject of this document. They are settled by the owner's approval of this document, not by this capture. Each checkable statement was compared with the repository, and "IR's statements checked at capture" gives the result. None was contradicted. "Facts that IR does not mention" lists what was added.
- D03: No selection and no authorization is recorded. IR recommends, CUR says that the next action awaits the owner's direction, and EC ties the authorization of the measured run to the selection of the scope. The invocation of to-trd asks for requirements. The decisions that the scope needs from the owner, and where each is recorded, are: the selection (REQ-001); the authorization with its ceiling (REQ-004); a rerun of an attempt, if one is ever wanted (REQ-009); a change of an admitted binding after a refused launch (REQ-010); a further model call for counting, if one is wanted (REQ-017); and, after the report, the selection of the next scope, which is outside this one (REQ-024).
- D04: The decision on efficiency is the owner's, and it was given at capture. IR asks that it be recorded "before seeing the first token ratios". This capture therefore asked the owner, and U02 is the answer. REQ-007 has the scope write it into the repository before the first attempt. It is prospective: it says what kind of result may justify a larger study. It changes no rule of this qualification and decides no investment.
- D05: The run plan and the decision on efficiency say different things about a later study, and both are kept. RP's `analysis.secondaryEffortRule` calls the efficiency target secondary and says that it "cannot substitute for the unmet primary investment criterion". U02 says that an efficiency improvement at comparable verified success may justify a larger study and, if confirmed there, further investment. RP keeps its bytes, and its rules govern the analysis of this qualification, which can pass no investment decision because its population is ineligible. The later study gets its own plan, which states and freezes its complete rule before it runs. GL and RM already present both thresholds as provisional candidates.
- D06: Where a frozen record is more exact than IR's short wording, the frozen wording is used. This applies to the limits and their accounting (REQ-005, REQ-013), to the outcome table and the denominators (REQ-012 to REQ-014), to N1's mechanisms (REQ-016) and to interruptions (REQ-009). Acceptance lines that go beyond the words of a source only make a sourced requirement observable; they add no new outcome.
- D07: IR's "throughout the run" is made observable by a second measurement. IR asks to preserve the checkout, the inputs, the client and the dependencies throughout the run. The launch command checks them once before the first attempt. REQ-003 therefore asks that the bindings be measured again after the last attempt, which needs no model call and no change of the runner. How the client is kept from updating during the run is left to planning.
- D08: What "preserved raw records" means. The run's output is large and lies outside every checkout, and a measured run cannot be produced again. WF does not accept one ignored directory on one disk as a backup. REQ-011 therefore asks for an inventory with digests in the repository and for a second durable form of the bytes that cannot be produced again. Whether that form is a commit, Git LFS or a verified copy on other storage is left to planning, within the rule that no committed or published file holds the account's email address or a credential.
- D09: The diagnostic annotations are fixed before any result exists. Their classes are A1 and A2 as REQ-015 makes them observable, with A3 and A4 carried by REQ-016 and REQ-021. An annotation is the local agent's reading of the record. It is checked by the independent audit and never changes an official outcome. This is how this document reads IR's words "without silently replacing the frozen outcomes".
- D10: The next action is a justified judgment, not the output of a formula. IR's table uses the words "dominate", "reliable" and "nearly equal" without numbers, and more than one row can apply to one result. REQ-024 asks for exactly one recommendation, for the measured facts behind every row, and for the reasons. Two bounds come from frozen rules: RP's guardrail rule and SC's rule for an evaluator fault. The owner makes the selection.
- D11: A halt of the run by the local agent is bounded, not prescribed. IR asks to check the allowance beforehand and to use the existing commands after an interruption. Neither IR nor a frozen record says whether the local agent may stop a run in progress when the provider or the allowance fails. RP counts an attempt that started as unsuccessful and treats one that could not start as a limit of coverage. REQ-009 therefore bounds a halt: its cause lies outside the attempts' outcomes and is recorded with its evidence, and only the existing commands are used. Whether the session watches for such an outage is left to planning.
- D12: Monitoring comes from the owner's earlier note. N asked that the local agent follow the threads and report how the model uses OntoKin, and PT left that to the scope that runs the 36 attempts. REQ-019 carries it. A run that is "mostly unattended" can still be followed, because MON lets the local agent read a thread's record while it runs or afterwards.
- D13: LP is context. IR says that it incorporates most of LP's recommendations, and where the two differ this document follows IR. LP proposes to build the later study's tasks around what OntoKin claims to prevent; IR broadens the selection beyond "tasks OntoKin is expected to win" (REQ-025). LP's remarks on stale C274 records are no requirement.
- D14: How IR's parts and the other sources map to this document's requirements:

| Source | This document |
| --- | --- |
| IR's opening: the scope, the review, the decision about the next experiment; no further preparation phase | REQ-001, REQ-008, REQ-023, REQ-024; REQ-010, REQ-029 |
| Section 1: the qualification experiment, its question and what it can mean | REQ-008, REQ-021, REQ-022 |
| Section 2: the fixed experiment; the launch checks | REQ-002, REQ-003, REQ-010 |
| Section 2: the budget figures B1 to B4; the ceiling | REQ-005, REQ-004 |
| Section 2: the working estimate, the allowance, competing sessions | REQ-006, REQ-029 |
| Section 3: the decision on efficiency | REQ-007, REQ-018, REQ-025 |
| Section 4: the frozen rules and their limits | REQ-002, REQ-012, REQ-021 |
| Section 4: final task success first | REQ-014 |
| Section 4: mismatches in both directions, A1 to A4 | REQ-015, REQ-016, REQ-021 |
| Section 4: complete accounting; interruptions | REQ-013, REQ-009 |
| Section 5: interaction overhead | REQ-017, REQ-024 |
| Section 6: the later study and the OpenUSD assessment | REQ-025; otherwise out of scope |
| Section 7: what is deferred; one next action; the completion condition | REQ-026; REQ-024; REQ-008, REQ-011, REQ-012, REQ-013, REQ-020, REQ-022, REQ-023, REQ-024 |
| U02 | REQ-007, REQ-025 |
| N and PT | REQ-019 |
| RR's list for the run's report | REQ-013, REQ-014, REQ-016, REQ-019, REQ-020 |
| The repository's workflow, which IR does not name | REQ-001, REQ-011, REQ-027, REQ-028, REQ-029 |

- D15: Left to implementation planning, within the requirements: the task's ID, its branch name and its directories; the names and places of the decision record, the report, the published evidence, the inventory, the review and the list of remaining requirements; whether the run is launched from the main checkout or from a worktree of its own, provided that REQ-003 is met; the time of the launch; how the allowance is observed; how the client is kept unchanged during the run; whether the session watches the run for an outage; the form of the second durable copy; whether the tables are made by scripts outside the bound paths or by hand, and the form of those scripts; how the parts of token use are delimited and the method of each estimate, within REQ-017; the form of the annotations; the number of workers and who reviews, provided that REQ-023 is met; and whether one plan or several are made from this document. None of these changes what the owner receives or how success is recognized.
- D16: This document is a requirements source, not a second ledger. The task's own `REQUIREMENTS.md`, `PLAN.md`, `task.json` and session checkpoints remain the record of progress (PROTOCOL section 3). They may carry these requirements with their IDs, and they cite this document by its identifier, revision and SHA-256.

## Open questions

None.

## Not yet specified

None.

## Assumptions

- Accepted: IR's "the next scope" is the run of the 36 attempts that CUR and ST name as the next unmet gate. Basis: IR's opening and section 1; CUR's suggested task.
- Accepted: IR's "the local agent" is a session that works in local mode in the owner's persistent clone, and its "the local agent’s recommendations" and "The local recommendation" are LP. Basis: IR answers LP's point 3 on efficiency, qualifies LP's budget figures and quotes LP's phrase "half a day, mostly unattended".
- Accepted: IR's "the selected model" is `claude-opus-5-5` at effort `medium`, reached through Claude Code on the owner's subscription, as TA admits it. Basis: IR section 2 supports "the existing admission and launch process", and TA binds that model.
- Accepted: IR's "the documented ceiling" is 19,958,400 counted tokens. Basis: B2; QT's `upper_bound`; CUR and ST.
- Accepted: IR's "the later study", "a larger study" and "the next larger study" are one later comparison on new, unseen assembly families, which RP calls a later eligible multi-assembly study. Basis: IR sections 3 and 6; RP's `analysis.thresholdRule`.
- Accepted: IR's "The report" and "The first report" are one report of this scope. Basis: IR sections 4, 5 and 7.
- Accepted: IR's "an independent review" in its opening and "an independent audit against those records" in its completion condition are one review of the report against the raw records. Basis: the completion condition names one; LP, point 5, describes "one independent review of the report against the raw records".
- Accepted: IR's "the admitted local environment" is the owner's Mac, the macOS arm64 machine on which C272 to C274 ran and on which this capture made the observations G. Basis: TA's `bindings.interpreter` and G.
- Accepted: IR's "counted tokens" are the tokens that RP's accounting rule counts. Basis: B1 and B2 match AM and QT, which use that rule.
