---
schema_version: 2
trd_id: "TRD-20261205-8DCFA7C1"
title: "Runnable comparison with direct Blender/Python on unfamiliar assemblies: preparation and freeze"
slug: "runnable-comparison-with-direct-blender-python-on-unfamiliar"
created_at: "2026-12-05T16:44:11-07:00"
updated_at: "2026-12-05T17:30:14-07:00"
status: "trd_done"
revision: 2
last_action_id: "TO-TRD-006"
status_reason: "Approved by the owner on 2026-12-05 ('I approve') for revision 1 as presented."
---

# Task Requirement Document: Runnable comparison with direct Blender/Python on unfamiliar assemblies: preparation and freeze

## Destination

Make a comparison of OntoKin's authoring workflow with direct Blender/Python runnable on unfamiliar assemblies, and freeze it before any measured result exists. Both routes receive equivalent parts and information, the scorer is proven on practice examples before a model is used, the preparation effort of both routes is counted, and the decision rule is justified and adopted in advance. The scope closes when a separate reviewer has run both routes on practice cases, reproduced the scores and verified which versions and held-out tasks are approved for measurement. The measured pilot is the following task.

## Captured user intent

U01: On 2026-12-05 at 22:16Z (15:16, America/Denver) the project owner invoked the to-trd skill with one document as its only argument and no further instruction. The document has no title of its own. It opens: "**I recommend making OntoKin’s next task a runnable comparison against direct Blender/Python on unfamiliar assemblies.**" It says of its basis: "I reviewed public `main` at `3e690bd6` and cross-checked the published session, rebuild, and comparison records."

This document calls that handoff RH7. Six handoffs of the same kind came before it, each reproduced by the requirements document that it led to: RH (TRD-20261130-430113A4), RH2 (TRD-20261130-6B197D3A and TRD-20261130-E9091DAD), RH3 (TRD-20261201-B433CF40), RH4 (TRD-20261202-13C76E9A), RH5 (TRD-20261203-9A2988F6) and RH6 (TRD-20261204-09AA7216).

RH7 is not a file of the repository. It reached this document as the text of the invocation, and the capture read it back word for word from the record of its own session. The parts of RH7 that carry requirements are reproduced below, or quoted in the requirements, in RH7's words. RH7 ends its paragraphs and table cells with links to repository files at the reviewed revision. The quotations leave these links out.

U02: RH7's text leaves one point open that changes what this document requires, so the capture asked the owner one question: "Should the pinned model attempt the practice cases inside this preparation task, or does the task stay model-free until the measured pilot?" Two answers were offered. The owner chose the first, "Model practice runs (Recommended)", at about 23:24Z on 2026-12-05 (16:24, America/Denver). The question described it so: "The pinned model attempts practice cases on both routes through the comparison's own runner, within a small session allowance that the plan proposes and you authorize before the first session. The reviewer's closing check launches both routes on practice cases and re-scores the recorded attempts. The pilot's budgets then rest on measured sessions. No held-out task reaches a model." The answer that was not chosen, "No model in this task", read: "Both routes are exercised on practice cases only by scripted reference clients and a fake provider, as C274 did. The reviewer runs those and reproduces the scores. The measured pilot is the model's first contact with either route, and its budgets rest on token counts and estimates." REQ-019 to REQ-021 and REQ-026 carry the owner's answer.

### What preceded RH7

C283 closed on 2026-12-05 with stage 3's gate passed. Stage 3 is the static car exterior among the stages of the adopted direction (DR). C283's decision record (D283) says: "**Stage 3's gate passes, and comparison readiness is reached.**" It also states what the pass covers: one car exterior and one small non-car object, one model in five sessions on one host, and a model that assembled and edited the host's prepared components and designed no surface. "It is not a claim of general authoring support, of any untested destination, or of an advantage over another workflow."

"Comparison readiness" refers to a condition of the direction. DR paused formal comparisons with direct Blender/Python while the authoring capabilities were developed, and it set the condition for planning one again: "Resume planning a formal comparison when Stage 3 passes: the model can construct the static car, make at least two meaningful edits that preserve unrelated parts, and complete a non-car task through a stable tool interface. Do this before funding another broad capability family; do not wait for every cosmetic detail or complete vehicle physics." D283 finds that all four parts of this condition hold and recommends, as a proposal: "Resume the planning of a formal comparison, as DR's resume condition provides." It leaves the decision to the owner: "The choice and its requirements are the owner's."

The current checkpoint (CUR) names no active task, and its next action awaits the owner's direction. RH7 takes up D283's proposal and makes it concrete. It names what the next task delivers, what must be tested before a model is used, and when the task closes.

### RH7's recommended task

After its opening sentence RH7 continues: "Stage 3 passed on December 5. The project has shown that an AI agent can assemble and revise prepared 3D objects through OntoKin. The question that should drive the next investment is whether the same agent can make correct edits, preserve unrelated parts, and recover from mistakes more reliably or at lower cost with OntoKin."

Its last paragraph but one gives the condition for closing the task and says what follows: "**I would close this next task when a separate reviewer can run both workflows on practice cases, reproduce the scores, and verify exactly which versions and held-out tasks are approved for measurement.**" "Then run the measured pilot as the following task. I would defer additional car detailing and vehicle physics until that result can guide the investment. The car has already answered the Stage 3 question."

### RH7 on where the project stands

Under the heading "Where the project stands" RH7 gives one table. It is reproduced here without its links.

| Question | What the evidence shows |
|---|---|
| Can an agent build and revise the car? | One Claude Opus 5.5 model assembled the exterior from 14 prepared components. All five edit exercises passed. Three exercised structure or dependencies, including increasing the wheelbase from 2.6 to 2.7 m while the correct parts moved and unrelated parts stayed fixed. The host supplied the surface designs. |
| Did the workflow transfer beyond the car? | The model assembled an instrument enclosure, widened it, and replaced a knob. Across both objects it completed five sessions and 157 public tool calls with no manual intervention. A fresh reviewer session using the same model rebuilt all 22 car revisions and all six enclosure revisions with matching file hashes. That gives the result a clear scope: two prepared objects, one model, one host. |
| Has OntoKin shown an advantage over Blender/Python? | The earlier comparison achieved **12/12 valid edits on each route** on one familiar assembly family. I recalculated the median from the 12 paired attempts: OntoKin used **1.98× the counted tokens**. The concise interface came later, so its current relative cost is still unknown. |

The table carries no requirement of its own. Its third row gives the reason for the task. The earlier comparison (C275) could not tell the two routes apart by success, and the cost that it measured belongs to the OntoKin route as it stood before the concise authoring interface was added.

### RH7 on what the next task should deliver

Under the heading "What the next task should deliver" RH7 lists four items. Each is quoted in full, without its link.

1. "**Choose unfamiliar assemblies and reserve their scored variants.** Keep the car as a regression example. Give both routes equivalent reusable parts, dimensions, and reference information. Include a small construction task, an ordinary local edit, a dependent dimension change, a component replacement, and recovery from an invalid edit. A revealing case would ask the agent to replace one of several identical-looking parts, then verify that its siblings retained their geometry and identities."
2. "**Test the scorer before spending the model-run budget.** C283’s original scorer failed all five exercises because the model chose a valid name for the side glazing that the scorer did not expect. On separate practice examples, require the new scorer to accept two equally valid names, detect a silently shifted sibling, and distinguish a replacement from an accidental duplicate. For invalid-edit recovery, verify that the accepted design survives the rejected edit and that the corrected edit succeeds."
3. "**Count the work that happens before the agent starts.** Across C282 and C283, the car and enclosure needed seven object-specific preparation repairs. Record reusable tooling, per-object preparation and maintenance, and per-attempt effort separately for both routes. Include failed attempts. Also check the existing resource limits during preparation: one C283 wheel replacement used **98,868 of 100,000 operations**. Those figures matter when deciding whether the workflow is economical on the *next* object."
4. "**Freeze the comparison and its decision rule.** Pin the software, model and controllable settings, task materials, budgets, repetitions, and scoring code. Judge correctness, geometry, identity preservation, and recovery before interpreting token savings. The project already has a starting proposal of **30% fewer counted tokens with success no more than five percentage points lower**. Justify the threshold and specify how uncertainty will be handled before collecting results. A small pilot can justify a larger study or expose a design flaw."

### RH7's own limits

RH7 reports no execution of its own: "The model sessions and destination imports reported here are the project’s recorded executions." One figure is its own calculation: "I recalculated the median from the 12 paired attempts: OntoKin used **1.98× the counted tokens**." The capture repeated that calculation, with the result in the table "RH7's statements checked at capture".

## Context and sources

### Source labels

Repository files were read at `3e690bd6b59c76cda1830df363fb0baa598ca420`. That is the remote main at capture, the main of the owner's clone, and the revision that RH7 reviewed.

| Label | Source | What it supports |
| --- | --- | --- |
| U01 | The owner's to-trd invocation of 2026-12-05 (America/Denver) | That RH7 is the subject of this document |
| U02 | The owner's answer of 2026-12-05 to the one question of this capture | That the model attempts practice cases in this scope within an allowance that the owner authorizes, that the reviewer launches both routes, and that no held-out task reaches a model |
| RH7 | The handoff, cited by its opening, the three rows of its table, the items 1 to 4 of its list and its closing | The task, its four deliverables, its closing condition and the deferred work |
| G | Live observation at capture, from 22:16Z to 23:44Z on 2026-12-05: `git status`, `git rev-parse`, `git log`, `git worktree list`, `git stash list`, `git branch -vv`, `git ls-remote --heads origin`, `gh pr list`, `gh issue list`, `gh repo view`, the catalog's `validate`, listings of `examples/authoring` and of the tools beside the clone, `claude --version`, a reading of the files that RH7 cites, and a recalculation from SL275 | The heads, the clone's state, the catalog, and what RH7 states about the records |
| D283 | `docs/engineering/stage3-geometry-repair-c283/DECISION.md` | Stage 3's pass and its limits, the five edits, the judge corrections, the repairs of C282 and C283, the two narrow margins, the review findings left for a later scope, and the recommendation |
| R283, ACC283, EFF283 | `REPORT.md`, `ACCOUNT.md` and `EFFORT.md` in the same directory | What the host supplied and what the model constructed, the sessions with their counts, the frozen judge's failure, and the effort record |
| MS283, OD283 | `MODEL-SESSIONS.md` and `OWNER-DECISIONS.md` in the same directory | How the sessions were authorized, limited, frozen and recorded, and how the owner's decisions inside a scope are recorded |
| RV283, CR283 | `evidence/review/REVIEW-RESULTS.json` and `CRITERIA.md` in the same directory | The reviewer, the rebuilt revisions and the identities of the judged delivery; row RS with the limits of a request and of a delivery |
| T283 | TRD-20261204-09AA7216 at revision 2, SHA-256 `5d9422e55cd85260882e94ef3d2a2672bdddb69dc90e72050fb8bf1eb87b493f` | RH6's section 5 on the comparison that follows a pass, and precedent for the process requirements |
| DR | `docs/engineering/direction-20261130/DECISION.md` | The pause of formal comparison, what is preserved, the resume condition, the conditions on the next study, the time boxes and the ordinary limits |
| GL | `GOAL.md` | The rules for comparative evidence, the provisional thresholds, the invariants and the ordinary limits |
| R275, SL275, RR275, ED275 | `REPORT.md`, `evidence/run/SLOTS.json`, `REMAINING-REQUIREMENTS.md` and `EFFICIENCY-DECISION.md` in `docs/engineering/localized-repair-c275/` | The earlier comparison's result and limits, its per-attempt records, what a later study still requires, and the owner's decision on efficiency |
| RP253 | `docs/engineering/localized-repair-c253/RUN-PLAN.json` | The earlier comparison's frozen plan: its population, accounting, scoring and analysis rules, and its sketch for uncertainty |
| C274 | `README.md` and `TRIAL-ADMISSION.json` in `docs/engineering/localized-repair-c274/` | The earlier runner, its admission record and the tools that it names |
| R276 | `docs/engineering/authoring-loop-c276/REPORT.md` | The concise interface and its measured response size on one fixture |
| T273, T274, T275 | TRD-20261128-8B357632, TRD-20261129-85AE43D2 and TRD-20261129-22EAACD0 | Precedent for the equivalence of a second route, for a trial's preparation and admission, and for a measured run |
| ST, CUR | `STATUS.md` and `docs/workflow/CURRENT.json` | That C283 is complete, and that the next action awaits the owner |
| AG | `AGENTS.md` | The execution modes, the check table, the rule on main's known failures, the preservation rules and the rule on dependencies |
| WF | `LOCAL-START-HERE.md`, `docs/workflow/PROTOCOL.md` and `ROLE.md` | Startup, task records, verification, independent review, integration and the lease |

### RH7's statements checked at capture

Each checkable statement of RH7 was compared with the repository at `3e690bd6` or with live GitHub. None was contradicted. Two need a precision, which their rows give: the count of 12 valid edits leaves out the invalid case, and the figure of 1.98 is a rounded median.

| RH7 says | Found at capture |
| --- | --- |
| Stage 3 passed on December 5 | D283, ST and CUR: confirmed. D283 is dated 2026-12-05, and the Director and the independent reviewer each pass all eight areas |
| It reviewed public main at `3e690bd6` | G: the remote head from `git ls-remote` is `3e690bd6b59c76cda1830df363fb0baa598ca420`. The clone's main equals it, with a clean working tree. `gh repo view` reports the repository as public |
| One Claude Opus 5.5 model assembled the exterior from 14 prepared components | D283 and R283: confirmed. The model was `claude-opus-5-5`. The components are five panels, three glazing parts, two lamps and four wheels, each placed by one accepted `instantiate` |
| All five edit exercises passed, and three exercised structure or dependencies | D283: confirmed. Exercises 1, 2 and 4 count as structural successes |
| The wheelbase went from 2.6 to 2.7 m while the correct parts moved and unrelated parts stayed fixed | D283, exercise 1: confirmed. The declared dependents follow, and the declared must-stay parts are unchanged |
| The host supplied the surface designs | R283: confirmed. "The model designed no surface and no component." |
| The model assembled an instrument enclosure, widened it and replaced a knob | D283 and ACC283: confirmed, in session 5 |
| Five sessions and 157 public tool calls with no manual intervention | ACC283: confirmed. Every action of the model was a tool call of the production adapter. Four calls ended in an error answer to a malformed or over-large request, and two were the refusals of exercises 4 and 5 |
| A fresh reviewer session using the same model rebuilt all 22 car revisions and all six enclosure revisions with matching file hashes | RV283: confirmed. The reviewer was a fresh-context subagent with the model `claude-opus-5-5`. It compared 22 car revisions and six enclosure revisions, and all were equal |
| Two prepared objects, one model, one host | D283 and R283, "Limits": confirmed |
| The earlier comparison achieved 12/12 valid edits on each route on one familiar assembly family | R275: confirmed for the valid cases V1 and V2. The invalid case N1 also passed, six of six on each route, each time by the model's own refusal. RP253 records the family as public and previously exposed |
| The median over the 12 paired attempts is 1.98 times the counted tokens | SL275 and G: confirmed. Recalculated at capture from the 12 pairs of V1 and V2, the median ratio of OntoKin's counted tokens to the Blender route's is 1.978. The ratios run from 1.720 to 1.991. R275 gives 1.98 |
| The concise interface came later, so its current relative cost is unknown | R275, R276 and CUR: confirmed. C275's run ended at 14:08Z on 2026-11-30. C276 then added the concise interface `ontokin.author/0.1`, and C277 its version 0.2. No record compares either version with Blender/Python |
| C283's original scorer failed all five exercises because the model chose a valid name that the scorer did not expect | ACC283 and D283: confirmed. "The frozen judge failed all five exercises because session 2 named the `SideGlazing` part `glazing` where the declarations say `side_glazing`; the instructions name no part." |
| Across C282 and C283 the car and the enclosure needed seven object-specific preparation repairs | D283: confirmed. Five were for the car and two for the enclosure |
| One C283 wheel replacement used 98,868 of 100,000 operations | D283 and R283: confirmed. It was the replacement of the rear right wheel, and the margin is about 1.1 % |
| The project has a starting proposal of 30% fewer counted tokens with success no more than five percentage points lower | ED275: confirmed. ED275 calls the two numbers a starting proposal and project choices |
| The model sessions and destination imports that RH7 reports are the project's recorded executions | A statement about what RH7's author ran, which the repository cannot confirm. The capture also started no session and no import |

### Facts that RH7 does not state

- RH7 gives no number for the working days, the assemblies, the tasks, the repetitions or the practice attempts, and it names no model for the comparison. D05, D10 and D19 say where each of these is settled.
- The earlier comparison is closed history. DR says: "C253 to C275, the raw-record inventory, the historical inputs, the model settings and the trial runner stay as they are." Its admission bound the whole `ontokin/` directory, which has changed since. DR concludes that "a resumed comparison needs a new, separately identified admission".
- C275 measured the OntoKin route as it stood before the concise interface. C276 measured one routine edit of the keyed rack through the concise interface at 1,493 to 1,495 bytes, where the same edit on the earlier route returns 30,400 bytes (R276). That is an engineering measure on one fixture. It is no comparison with Blender/Python.
- R275 names limits of the earlier comparison that a new one inherits unless it removes them. The order of attempts was a deterministic balanced order. The two routes delivered through different exporters: "A difference belongs to the complete workflows on these cases, not to OntoKin's syntax apart from the rest of the workflow." The scorer judged one frozen literal form, so that a correct change in another form would have failed. The sampling settings could not be set, no serving fingerprint was returned, and the client added lines to every thread, the account's email address among them.
- RR275 keeps one entry open that RH7's item 2 now addresses. It is the entry "Acceptance rules that admit different correct implementations": "Still open. No attempt used another form in this run, so the run gives no evidence either way."
- C275 shows no recovery after a rejection. On its invalid case every success is credited to the model's own refusal. No submitted candidate was rejected by a route, although in three Blender attempts the route's unit check refused a build before the model refused, and no attempt went on to a corrected edit (R275). C283's exercise 4 does show a recovery: the instructions gave the model the invalid value, the interface refused it, the accepted revision stayed unchanged, and the corrected edit was accepted (ACC283, D283).
- Three statements about thresholds stand beside each other, and they differ. ED275 takes the 30% reduction and the five-point margin as the starting proposal for a later study. RP253 makes a gain of 20 percentage points in success its primary investment rule and says of its efficiency rule: "It is secondary and cannot substitute for the unmet primary investment criterion." GL offers "**20 percentage-point success gain or 30% effort reduction at non-inferior success**" as provisional thresholds. ED275 keeps both of the first two and says how a later study is to be designed. DR adds: "GOAL's earlier percentage thresholds are proposals that need a prospective justification for a new study."
- RP253 sketches a method for uncertainty in a later study, a paired bootstrap that resamples assembly families and then repetitions. It also names what an advantage study needs: "For any advantage study: clean unseen multi-assembly corpus and prospective precision justification". RR275 lists the complete decision rule of the later study as still to be justified and frozen.
- GL's rules for comparative evidence name a third way of authoring: "same supported task; compare direct Blender/Python; assess OpenUSD-native authoring." RR275 records that assessment as unmet and carries a proposal: "The bounded OpenUSD assessment before the roster is frozen." RR275 says of its proposals: "None of these proposals is decided." RH7 names two routes and no OpenUSD assessment.
- RR275 also carries five proposed task kinds, K1 to K5. K1 is "changing one occurrence of a reusable component while preserving its siblings", which is RH7's revealing case. K3 and K5 include a recorded animation. RH7's five kinds include none.
- RH6's section 5, as T283 reproduces it, already listed seven conditions for this comparison. RH7 repeats them. It adds the ordinary local edit, the car as a regression example, the scorer tests of its item 2, the resource check of its item 3 and the closing condition.
- D283 names two signs that would change the reading of stage 3's result later: "the next objects needing new surface repairs of their own before they pass;" and "the decisive checks needing further correction after their use." Preparing new assemblies in this scope is the first occasion on which either can show.
- D283 sends three advisory review findings and two narrow margins to this scope: "The two narrow margins above and the review's later-scope findings belong in that scope's preparation." The findings are P5 (one matrix entry reads a control at a readiness configuration and not at the judged revision), P8 (the freeze check takes each permitted change from a table inside the script that it checks) and P9 (a wildcard entry of the matrix takes the worst state of its matches). The margins are the wheel replacement's 98,868 operations and the cabin's 193,140 triangles against 200,000.
- Three checks of C283 were corrected after their first use, each by the owner's recorded decision and with its first result kept. D283 says of the two corrections after the sessions: "Both judge corrections failed safe: each frozen judge reported a failure or an inconclusive result, never a pass, where its own measure passed." It concludes: "These corrections show that the checks need review before they are relied on."
- C283's effort record totals 553 minutes in five categories: 13 for reusable capability, 27 for the preparation of one object, none for dimension corrections, 24 for the model's sessions with their launches, and 490 for validation, review and records (EFF283). R283 notes that reusable work was built inside entries recorded as validation, and it draws no ratio between the categories.
- C283's sessions ran `claude-opus-5-5` at effort `medium` through headless Claude Code 2.1.332 on the owner's subscription, with the scope's adapter as the only tool source. Each ceiling was at least 1.6 times what the matching session of C282 had measured (MS283). The launcher can stop a session at a time or tool-call limit, but not at a token count: "The client cannot be stopped at a token count, so the token ceilings are checked afterwards from the usage that the client reports". At capture, `claude --version` reports 2.1.332 (G).
- The earlier comparison's preparation (C274) called no real model on a frozen case. Its README says: "No model has worked on any case". U02 chooses differently for this scope's practice cases, which are no scored variants.
- Two Blender builds lie beside the clone: 4.3.2, which the earlier comparison's Blender route used (C274), and 5.2.5, the pin for rendered previews. DR keeps them apart. RH7 does not say which build the new Blender/Python route uses.
- The repository is public (G), so every committed file of the new comparison is public as well. A model session of the earlier comparison could reach neither the repository nor the network (T274 REQ-011).
- The project's examples at capture hold 22 projects under `examples/authoring/`, among them the car's shells and exteriors, two instrument enclosures, an instrument housing, a wheel with its tire and `rack-100`. The keyed rack of C253 and the wall cabinet of C276 were used in model sessions as well (R275, R276).

### Terms

- Route: one of the two ways in which the agent works on a task. RH7 also calls a route a workflow.
- OntoKin route: the agent works through OntoKin's concise authoring interface, `ontokin.author/0.2` or its compatible successor, as its MCP adapter lists its operations. MCP is the Model Context Protocol, by which a model's client lists and calls tools.
- Blender/Python route, or direct Blender/Python: the agent edits and runs ordinary Python scripts that build the object in Blender through Blender's Python interface, with supplied part definitions.
- Assembly: one object made of named parts with dimensions. Unfamiliar: used by no example, test, fixture, trial or model session of the project before this scope.
- Task: one starting state of an assembly, one request and its expected result. Practice case: a task that this scope uses for development, for scripted runs and for practice attempts. Scored variant, or held-out task: a task that is reserved for the measured pilot.
- Practice example: a constructed result, correct or deliberately wrong, on which the scorer is tested.
- The five kinds: a small construction task, an ordinary local edit, a dependent dimension change, a component replacement, and recovery from an invalid edit.
- Sibling: another occurrence of the same component in the same assembly.
- Scorer: the scripts that judge the result of an attempt. Control: a deliberately wrong result that a check must fail. Inconclusive: the state of a judgment whose evidence does not decide it.
- Attempt: one new conversation of the model on one task on one route. Practice attempt: an attempt on a practice case, in this scope. Measured attempt: an attempt on a scored variant, in the pilot.
- Scripted reference: a solution of a task that a scripted client carries out through a route's tools. A scripted client is no model.
- Runner: the program that starts an attempt, gives the model its task and tools, enforces the limits and writes the record.
- Counted tokens: input tokens plus output tokens of an attempt, with cached input counted once, as R275 counts them.
- Freeze record: the record that fixes by hash everything that a measured attempt depends on. Admission record: the reviewed record that states what is approved for measurement.
- Decision rule: the rule, fixed in advance, that says what each possible result of the pilot justifies.
- Pilot, or measured pilot: the first measured run of the comparison on the scored variants. It is the task after this one.
- Reusable tooling: work that serves any object. Preparation of one object: work that serves one assembly only. Maintenance of one object: work that a later change makes necessary on an assembly that was already prepared, for example a correction after a dimension or a tool changed.
- Ordinary limits: 100,000 operations and 30,000 ms for one request. The other limits of row RS: 4,000,000 tessellation units, 2,000,000 triangles for a scene and 200,000 for one geometry, 268,435,456 bytes each for mesh memory and for a GLB, and 16,384 bytes for one tool result (CR283).
- Host: the scope's local development session with its workers. Director, reviewer and integrator: the roles of ROLE.md.
- Candidate: the state of the repository that the scope proposes for integration. Frozen candidate: the candidate at the freeze record.

### State observed at capture

- The remote main is `3e690bd6b59c76cda1830df363fb0baa598ca420`, by `git ls-remote`. The clone's main and its remote-tracking ref equal it. The working tree is clean, and there is no stash.
- Four other worktrees exist under `../OntoKin-worktrees/`: `c279-integrate`, `c279-review` on the branch `work/c279-review-repair`, `c280-integrate` and `c281-integrate`. The remote has no branch besides main.
- GitHub shows no open pull request and no open issue. C283's scope issue 316 is closed.
- CUR names C283 as the latest task, no active task and no execution mode. Its next action has the status `awaiting_user_direction`. Its recorded main, `42f890d2`, is two record commits behind the head.
- The catalog of requirements documents holds 16 documents, all approved, and it validates.
- Beside the clone lie Blender 4.3.2, Blender 5.2.5 and Unreal Engine 5.8.4 under `../OntoKin-local/tools/`.
- Nothing of this scope exists yet: no task record, no selected assembly, no part of either route for a new assembly, no scorer and no admission.

## In scope

- The frame of the work: the owner's selection, the task record in local mode, a box that is fixed before the work starts, the preservation of the earlier comparison and of stage 3, and the car as a regression example.
- The selection of at least two unfamiliar assemblies, and for each the division of its tasks into practice cases and reserved scored variants that cover the five kinds and the sibling case.
- Equivalent material for both routes: reusable parts and dimensions, one neutral task statement, reference information, one model with one configuration, and tested limits and boundaries.
- One scorer for both routes with four separate verdicts, tested on separate practice examples before any model attempt, and a rule for changing it after it has been used.
- Scripted reference runs of every task on both routes, with the existing resource limits checked and unchanged.
- A record of the effort by route and category, failed work included, and a list of every repair that one object or check needed.
- Practice attempts of the model on both routes within an allowance that the owner authorizes, and the pilot's budgets and repetitions set from what they measured.
- The decision rule, justified, adopted by the owner and frozen, with an analysis that judges quality before effort.
- One freeze record, one new admission record, and the closing review by a separate reviewer.
- One readiness statement with a proposal for the pilot, the handling of a miss, the checks, the integration and the closing records.

Affected at capture, by name: a new records directory under `docs/engineering/` for the comparison; `examples/authoring/` for the prepared projects of the new assemblies on the OntoKin route; a place that the plan chooses for the Blender/Python route's parts and for the runner, the scorer and the task materials; `ontokin/` and its specifications only for a general repair that the preparation needs; `STATUS.md` and `docs/workflow/CURRENT.json`; a new task directory under `docs/workflow/tasks/`; a directory beside the clone for generated outputs and raw records; and the owner's Mac, for the Blender build of the Blender/Python route and for the model's client.

## Out of scope

- Selecting this scope, and every other decision that belongs to the owner. This document records no selection, no choice of model, no authorization of a model session and no adopted threshold.
- A plan for this work and its execution. Each needs its own instruction from the owner.
- The measured pilot: any attempt of a model on a scored variant, its authorization, its analysis and its report. A larger study after it.
- Any statement that one route is better, cheaper or more reliable than the other, drawn from practice attempts or from scripted runs.
- An OpenUSD-native route and its assessment. GL's line on it and RR275's proposal stay open, and the admission record states this as a limit (D06).
- A third route, a second model, a second client, a second host, and a comparison between models.
- Tasks with animation or recorded motion.
- Scoring the car, the instrument enclosure, the keyed rack, the wall cabinet or another familiar object as an unseen task, and building the car on the Blender/Python route.
- Additional car detailing, textures, transparent glazing and emissive lamps. Vehicle physics, authored motion and engine simulation, which are DR's stages 4 and 5.
- Any change of the records, inputs, runner, admission or results of C253 to C275, a repetition of C275's run, and any maintenance of its admission against the present main.
- Any change of the records, prepared projects or judged evidence of C276 to C283.
- Improvements of the public interface that the preparation of the selected assemblies does not need, among them changes made to lower the OntoKin route's token cost for this comparison.
- Raising an ordinary limit, a tessellation limit or the result bound, and loosening a tolerance.
- A new geometry kernel, a general Boolean or trimming kernel, Manifold and OpenCASCADE. Destination checks in Unreal Engine, and any claim of destination support.
- A general benchmarking framework beyond what this comparison needs.
- The repair of main's known baseline failures and of other historical regressions.
- Hosted CI, and any paid execution that the owner has not authorized.
- Committing or publishing this document.

## Task requirements

### REQ-001 — Work starts in local mode under scope records of its own, after the owner's selection
- Requirement: The scope runs in local mode on the owner's persistent clone, with its own task record, branch and records directory. These are created only after the owner selects the scope for execution.
- Source: AG, "Execution modes"; CUR: the next action has the status `awaiting_user_direction`; D283: "The owner selects what comes next, with its own requirements, and nothing here starts that work."
- Source: OD283: the owner's instruction to execute the ready plan was the selection of C283, and the approvals of the requirements document and of the plan were not. T283 REQ-001 as precedent.
- Acceptance: The task record names execution mode `local`, the base revision with its `git ls-remote` observation, and this document's ID, revision and SHA-256.
- Acceptance: The opening record lists every difference between the base revision and `3e690bd6b59c76cda1830df363fb0baa598ca420` in a file that this document cites, or says that there is none.
- Acceptance: No task record, branch or worktree for the scope exists before the owner's selection. The approval of this document is not that selection.
- Depends on: None.

### REQ-002 — One bounded scope with a box fixed before the work starts, and no measured attempt in it
- Requirement: The preparation, the practice attempts, the freeze and the closing review together are one bounded scope. Its box in working days is fixed before the work starts: the plan proposes it, and the owner's approval of the plan settles it. The box is a scope-control limit and no promise that the work fits it. The measured pilot is the task after this one and no part of this scope.
- Source: RH7, opening: "**I recommend making OntoKin’s next task a runnable comparison against direct Blender/Python on unfamiliar assemblies.**"; RH7, closing: "Then run the measured pilot as the following task."
- Source: DR, "Time boxes": "Implementation scopes are time-boxed in working days and end with an inspectable result" and "A missed time box should produce a smaller result or an explicit revised technical decision, not an automatic extension of the same infrastructure task."
- Acceptance: The plan states the box in working days as a scope-control limit, with an estimate for each phase. The task record says how a working day is counted, and counts the days used.
- Acceptance: When the box is exhausted before the closing review accepts, the scope closes under REQ-028, and no further work starts without the owner's recorded decision.
- Depends on: REQ-001

### REQ-003 — The earlier comparison and stage 3 keep their bytes, and the new comparison has an identity of its own
- Requirement: The records, inputs, runner, admission and results of C253 to C275 keep their bytes, as do the records, prepared projects and judged evidence of C276 to C283. The new comparison has a protocol, materials, a scorer and an admission of its own, each separately identified. It amends no frozen plan and continues no earlier admission. A component of an earlier scope that it reuses is used unchanged or as a copy under a new name.
- Source: DR, "What is preserved": "C253 to C275, the raw-record inventory, the historical inputs, the model settings and the trial runner stay as they are." and "The old admission is not maintained against a new main, and the completed result is not changed."
- Source: DR: "a resumed comparison needs a new, separately identified admission"; D283: "These are fresh task families or held-out requirements, comparable budgets, a predeclared acceptance rule and a new, separately identified admission."
- Source: AG, "Preserve meaning and evidence"; T283 REQ-003 as precedent.
- Acceptance: A preservation record shows that every directory `docs/engineering/localized-repair-c*/`, the directories of C276 to C283 under `docs/engineering/` and every existing project under `examples/authoring/` are byte-identical between the base revision and the frozen candidate.
- Acceptance: A reuse record lists each earlier component that the comparison uses, with its source path and SHA-256, and says whether it is used unchanged or copied.
- Acceptance: The identifiers of the new protocol and of the new admission differ from every identifier of C253 to C275, and no file of the new comparison presents itself as an amendment of C253's `RUN-PLAN.json`.
- Depends on: REQ-001

### REQ-004 — The car stays a regression example and is no scored task
- Requirement: The static car exterior of C283 stays a regression example of the OntoKin route: its judged delivery is reproduced at the frozen candidate. Neither the car nor any other object that an example, a trial or a model session of the project has used is a scored variant.
- Source: RH7, item 1: "Keep the car as a regression example."; RH7, closing: "The car has already answered the Stage 3 question."
- Source: DR, conditions on the next study: "Fresh task families or held-out requirements, not the polished car scored alone as an unseen task"
- Acceptance: C283's unchanged regeneration script, run at the frozen candidate, reproduces the judged exterior with the GLB `3a2d575b…a6a5` and the sidecar `4a2d08fc…73ff` that RV283 records. A difference is reported with its cause and is decided under REQ-029 before the freeze.
- Acceptance: The manifest of REQ-006 holds no scored variant of the car, the instrument enclosure, the keyed rack, the wall cabinet or another object that the familiarity record of REQ-005 lists.
- Depends on: REQ-003

### REQ-005 — At least two unfamiliar assemblies are selected against recorded criteria
- Requirement: The scope selects at least two assemblies that are unfamiliar: no example, test, fixture, trial or model session of the project has used them. Together they allow the five kinds of task of REQ-007 and the sibling case of REQ-008 on both routes. The selection and its reasons are recorded before either route is prepared for them.
- Source: RH7, opening and item 1: "**Choose unfamiliar assemblies and reserve their scored variants.**"; RH7, table: "on one familiar assembly family"
- Source: DR, conditions on the next study; GL: "Trials: fresh task families or held-out requirements, unseen variants, repetitions, failures in denominator;"; RP253, `population`: the keyed-rack family is public and previously exposed, and not eligible for an advantage claim.
- Source: GL: "disclose backend/exporter differences before attributing language benefits."
- Acceptance: A selection record names each selected assembly with its parts and dimensions and gives the reason for the choice. It names the assemblies that were considered and not selected, with the reason.
- Acceptance: A familiarity record lists the objects that the project has already used, among them the keyed rack of C253, the wall cabinet of C276, the car, the instrument enclosure and every project under `examples/authoring/` at the base revision. It shows by a search of the repository at the base revision and of the session accounts of C275 to C283 that no selected assembly is among them.
- Acceptance: For each selected assembly the selection record says what in it could favour either route, for example a kind of part that one route supplies more directly.
- Acceptance: The selection record is committed before the first commit that prepares a part of a selected assembly on either route.
- Depends on: REQ-001

### REQ-006 — Each assembly's scored variants are reserved, apart from its practice cases
- Requirement: The tasks of each selected assembly are divided into practice cases and scored variants. The scored variants are fixed and reserved for the measured pilot. Before the pilot no model session receives one, and no development or test of the scorer, of the runner, of a route's parts or of its reference information uses one. The one execution that is permitted on a scored variant is the scripted reference run of REQ-015.
- Source: RH7, item 1: "**Choose unfamiliar assemblies and reserve their scored variants.**"; RH7, item 2: "On separate practice examples"; RH7, closing: "verify exactly which versions and held-out tasks are approved for measurement"
- Source: U02: "No held-out task reaches a model."; DR, conditions on the next study; T274 REQ-030 as precedent for keeping the measured cases away from a real model during preparation.
- Acceptance: A manifest lists every practice case and every scored variant with its assembly, its kind, its SHA-256 and the time at which it was fixed. No task is in both lists, and no scored variant is derived from a practice case by a change of names alone.
- Acceptance: The manifest, with the SHA-256 of every scored variant, is committed before the first practice attempt of a model starts.
- Acceptance: A record made from the session records and the test logs shows that no practice attempt, scorer test or development run used a scored variant. A scored variant that was exposed is replaced before the freeze, and the record names it.
- Acceptance: Each change of a route's parts, reference information or tools, of the task statement, of the runner or of the scorer that is made after the scored variants were fixed names the practice finding or the requirement that caused it. A change that a reference run of REQ-015 on a scored variant caused says so.
- Depends on: REQ-005

### REQ-007 — The tasks cover five kinds, among the practice cases and among the scored variants
- Requirement: The scored variants hold at least one task of each of five kinds: a small construction task, an ordinary local edit, a dependent dimension change, a component replacement, and recovery from an invalid edit. The practice cases hold at least one task of each kind as well, so that the scorer and the runner meet every kind before the freeze.
- Source: RH7, item 1: "Include a small construction task, an ordinary local edit, a dependent dimension change, a component replacement, and recovery from an invalid edit."
- Source: DR, conditions on the next study: "ordinary edits, dependent dimension changes, component replacement, invalid edits and a small construction task"; RH7, closing, on practice cases for both workflows.
- Acceptance: The manifest of REQ-006 gives each task its kind. A table shows for each assembly how many practice cases and how many scored variants of each kind it has, and every kind appears in both columns across the assemblies.
- Acceptance: The declaration of each dependent dimension change names, before any attempt, the parts that must follow the change and the parts that must stay.
- Acceptance: A construction task starts from a state that holds no placed part of what is to be built, and its declaration names the parts that the result must hold.
- Acceptance: The declaration of each recovery task says how the invalid edit arises, by what the route or the agent is expected to reject it, and which corrected edit must then succeed. It is the same for both routes.
- Acceptance: After the scored variants are fixed, no kind is changed, merged or dropped except by the owner's recorded decision.
- Depends on: REQ-006

### REQ-008 — One task replaces one of several identical-looking parts, and its siblings are judged
- Requirement: At least one scored variant and at least one practice case ask the agent to replace one of several identical-looking occurrences of a component. The scorer judges that the named occurrence was replaced and that each sibling kept its geometry and its identity.
- Source: RH7, item 1: "A revealing case would ask the agent to replace one of several identical-looking parts, then verify that its siblings retained their geometry and identities."
- Source: RR275, the proposed task K1: "changing one occurrence of a reusable component while preserving its siblings"; GL: "Localized repair: atomic failure preserves accepted revision; success preserves unrelated parts."
- Acceptance: In each such task the occurrence to replace has at least two siblings of the same component, and nothing but placement tells the occurrences apart by sight.
- Acceptance: The task statement names the occurrence by a property that both routes expose, and the declaration says which property that is.
- Acceptance: The scorer's result lists for each sibling whether its geometry and its identity are unchanged. The control of REQ-013 in which one sibling is shifted fails on this task's practice counterpart.
- Depends on: REQ-007

### REQ-009 — Both routes receive equivalent reusable parts and dimensions
- Requirement: For each selected assembly both routes receive reusable parts and named dimensions that are equivalent: the same parts by function, the same dimensions with the same units and values, and the same starting state for each task. Neither route receives a part or a helper that solves a task.
- Source: RH7, item 1: "Give both routes equivalent reusable parts, dimensions, and reference information."
- Source: DR, conditions on the next study: "useful reusable components and equivalent information for direct Blender/Python"; T273 REQ-009 as precedent for equivalent starting states that are verified independently.
- Acceptance: For each assembly a table sets the parts of the two routes side by side: each part's function, its parameters with their units, and what each route supplies for it. A part that one route lacks is listed with the reason and with what that route's agent has to do instead.
- Acceptance: For each task a check that depends on neither route's builder measures both starting states and finds the same parts, placements and dimensions within the tolerance that the frozen plan declares.
- Acceptance: A search of the files that either route supplies finds no worked solution of a practice case or of a scored variant, and no function whose only use is one task.
- Acceptance: The reviewer of REQ-026 judges the equivalence of the parts as a separate item.
- Depends on: REQ-005

### REQ-010 — Both routes receive the same task statement and equivalent reference information
- Requirement: One neutral task statement gives both routes the same request and the same observable facts for each task, without its solution and without a mark of the expected outcome. Each route has reference information for its syntax, its tools and its supplied parts. The two give equivalent access to what an author needs, and neither holds a worked solution.
- Source: RH7, item 1: "Give both routes equivalent reusable parts, dimensions, and reference information."; GL: "Pin model/settings, information, tools, outputs, comparable budgets."
- Source: T274 REQ-009 and REQ-010 as precedent for a neutral task sheet and for reference packs that are compared kind by kind.
- Acceptance: The task statements are frozen files with recorded SHA-256, and the text of a task is the same for both routes.
- Acceptance: No identifier, file name, tool name or message that a model can see says whether an edit is expected to be rejected, and a route offers the same tools in every task.
- Acceptance: A table sets the reference information of the two routes side by side by kind: how to inspect the design, how to change a dimension, how to place and to replace a part, how units are written, how a result is checked and submitted, and what a rejection means. Each kind is present for both routes, or its absence is explained by the route.
- Acceptance: The reviewer of REQ-026 judges this equivalence and the absence of worked solutions as a separate item.
- Depends on: REQ-009

### REQ-011 — One model with one configuration serves both routes, in fresh attempts with tested limits
- Requirement: Every attempt on either route uses the same model, the same client and the same settings where they can be controlled. Each attempt is a new conversation in a new workspace that the runner starts, with the route's tools as its only means of action and with limits that are comparable on both routes. What a thread receives besides the task statement, the reference information and the tool results is recorded.
- Source: RH7, opening: "The question that should drive the next investment is whether the same agent can make correct edits, preserve unrelated parts, and recover from mistakes more reliably or at lower cost with OntoKin."; RH7, item 4: "Pin the software, model and controllable settings, task materials, budgets, repetitions, and scoring code."
- Source: DR, conditions on the next study: "the same model and settings where controllable; comparable budgets; a predeclared acceptance rule"; GL: "Test **same agent** versus matched direct tools for better localized-edit correctness, preservation of unrelated meaning, invalid-edit recovery, provenance retention."
- Source: MS283, "What a session can see besides the interface"; T274 REQ-006, REQ-008, REQ-011 and REQ-012 as precedent.
- Acceptance: The runner starts each attempt from the task's frozen starting state, verified by SHA-256. Executed tests of the actual boundary show for each route's tools, the code that a Blender build runs included, that an attempt can reach neither another attempt, the expected results, the scripted references, the scorer, the repository nor the network.
- Acceptance: The runner stops an attempt at each limit that it can enforce. A limit that it can only check afterwards is checked from the reported usage, and an attempt over it is reported as over its limit. A limit is the same for both routes, or the frozen plan gives the reason for the difference.
- Acceptance: A setting that the client or the provider does not let the scope control is recorded as not controllable, and no record holds an invented value for it.
- Acceptance: The record of what a thread receives names the client's own additions, the account's identity among them, and the admission record states the limit on isolation that follows.
- Depends on: REQ-010

### REQ-012 — One scorer judges both routes by the same expectations, with four verdicts apart from effort
- Requirement: One scorer judges every attempt of either route against the same declared expectations of its task. It gives separate verdicts for correctness, for geometry, for identity preservation and, where the task holds an invalid edit, for recovery. It reads the delivered result and the records, never the model's own report, and it reports effort apart from these verdicts.
- Source: RH7, item 4: "Judge correctness, geometry, identity preservation, and recovery before interpreting token savings."; DR, conditions on the next study: "Correctness, geometry, identity preservation and edit reliability are judged apart from effort; visual judgments need a stated rubric and controlled views"
- Source: GL: "Predeclare success, unintended-change rate, invalid-edit handling, identity/provenance correctness, transport loss, one primary efficiency measure; judge quality and correctness apart from effort."; MS283, "How the result is judged from the records"; T273 REQ-006 and REQ-016 as precedent.
- Acceptance: Before the scorer is frozen, a record says for each judged property how it is observed on each route. It names each property that one route cannot show, with the consequence for the comparison.
- Acceptance: The declaration of each task states the expected result in terms that depend on neither route: the parts that must exist, the dimensions and placements with their tolerances, the parts that must change and the parts that must stay.
- Acceptance: The scorer's result gives each of the four verdicts its own field with the measurements behind it. A verdict whose evidence is missing or inconclusive is reported in that state and never as passed.
- Acceptance: No visual judgment decides a verdict unless the frozen plan gives its rubric and its controlled views.
- Acceptance: Where a route needs a reader of its own for the artifact that it delivers, that reader is tested with deliberately wrong artifacts before it is relied on.
- Depends on: REQ-007, REQ-009

### REQ-013 — The scorer passes its named tests on separate practice examples before any model attempt
- Requirement: Before the first practice attempt of a model the scorer is tested on practice examples of both routes that are separate from the scored variants. It accepts two equally valid names for the same part. It detects a sibling that was silently shifted. It tells a replacement from an accidental duplicate. For recovery from an invalid edit it verifies that the accepted design survives the rejected edit and that the corrected edit succeeds.
- Source: RH7, item 2: "**Test the scorer before spending the model-run budget.**" and "On separate practice examples, require the new scorer to accept two equally valid names, detect a silently shifted sibling, and distinguish a replacement from an accidental duplicate. For invalid-edit recovery, verify that the accepted design survives the rejected edit and that the corrected edit succeeds."
- Source: RH7, item 2: "C283’s original scorer failed all five exercises because the model chose a valid name for the side glazing that the scorer did not expect."; ACC283 and D283 on the frozen judge; RR275 on acceptance rules that admit different correct implementations, which it leaves open.
- Acceptance: A test record holds at least these practice examples for each route, each with the scorer's verdicts. Names: two correct results that differ only in the name that the author gave a part, both accepted. Shifted sibling: a result in which one sibling is shifted and nothing else differs, failed. Duplicate: a correct replacement, accepted, beside a result that keeps the old part and adds the new one, failed. Recovery: a result in which the accepted design is unchanged after the rejection and the corrected edit is applied, accepted, beside one in which the rejected edit changed the accepted design and one in which the corrected edit is missing, both failed.
- Acceptance: Each example that must fail fails for its declared reason, and the record names the verdict and the measurement that failed.
- Acceptance: The test record is committed before the first practice attempt starts. The commit and the attempt's recorded start show the order.
- Acceptance: No practice example of this requirement is a scored variant or is derived from one.
- Depends on: REQ-012

### REQ-014 — A change of the scorer after its use is recorded, and once measured results exist it is the owner's decision
- Requirement: A change of the scorer after it has scored a practice attempt keeps the earlier verdicts beside the new ones. A change after the freeze of REQ-024 leads to a new freeze and to a renewed check by the reviewer. The frozen comparison carries the rule for the pilot: once a measured attempt exists, the scorer changes only by the owner's recorded decision, and the first result is kept.
- Source: D283, "The criteria, the scripts and the interface after the sessions": three checks were corrected after their first use, each by the owner's recorded decision and with its first result kept. "These corrections show that the checks need review before they are relied on."
- Source: D283, finding P8: "Keeping that table outside the script is for a later scope" and "The two narrow margins above and the review's later-scope findings belong in that scope's preparation."
- Acceptance: A freeze check compares the scorer's files with the freeze record and names every difference. Its list of permitted changes, each with its decision, is a file that the check reads and does not contain.
- Acceptance: For each change after a practice attempt was scored, the earlier verdicts are a kept record under a name of their own. The report says whether the earlier scorer failed safe, that is, reported a failure or an inconclusive result and never a pass where its own measure passed.
- Acceptance: The rule for the pilot is part of the frozen plan, in words that the admission record of REQ-025 cites.
- Acceptance: The opening record gives each of C283's findings P5, P8 and P9 a disposition for this scope: corrected in what this scope reuses, or not applicable with the reason.
- Depends on: REQ-013

### REQ-015 — A scripted reference shows every task to be solvable on both routes
- Requirement: For every practice case and every scored variant a scripted client, which is no model, carries out a reference solution on each route through the tools that an agent has, and the scorer accepts the result. The references of the scored variants and their results are stored with the expected results, where no attempt can reach them.
- Source: RH7, item 1: "Give both routes equivalent reusable parts, dimensions, and reference information."; RH7, closing: "verify exactly which versions and held-out tasks are approved for measurement"
- Source: RH7, item 3: "Also check the existing resource limits during preparation"; MS283: "A scripted client is no model session."; T283 REQ-016 as precedent for a complete scripted sequence before any model session.
- Acceptance: A reference record lists for each task and each route the requests of the reference, the scorer's four verdicts on its result, and the measures of REQ-016.
- Acceptance: A task whose reference fails on a route is repaired, changed or dropped before the freeze. The record says which, with the cause, and a repair is entered in the records of REQ-017 and REQ-018. A scored variant that is changed or replaced after it was fixed is marked in the manifest of REQ-006 with the cause.
- Acceptance: The references of the scored variants, their results and the expected results lie outside every attempt's workspace, and the boundary tests of REQ-011 include them.
- Depends on: REQ-006, REQ-012

### REQ-016 — The existing resource limits are checked during preparation and stay unchanged
- Requirement: During preparation every request of every reference run on the OntoKin route is measured against the existing limits, and the corresponding measures of the Blender/Python route are recorded beside them. No limit is raised. A task that does not fit is changed or dropped. The two narrow margins that C283 recorded for the car are measured again at the frozen candidate.
- Source: RH7, item 3: "Also check the existing resource limits during preparation: one C283 wheel replacement used **98,868 of 100,000 operations**."
- Source: GL: "Ordinary source execution ceilings: **100,000 operations and 30,000 ms**."; D283: "Two margins are narrow, and they are reasons to watch, not defects."; RH6, as T283 reproduces it: "It is not a reason to raise the ceiling automatically."
- Acceptance: A measures record gives for each request of each reference run on the OntoKin route its operations and its time beside 100,000 operations and 30,000 ms, and for each delivered revision the measures of row RS beside their limits. It names the largest value of each measure with its margin.
- Acceptance: For the Blender/Python route the record gives the time of each build and of each tool call beside the limit that the frozen plan sets for a tool call.
- Acceptance: The car's largest request and the cabin's triangle count, measured again at the frozen candidate, stand beside C283's 98,868 operations and 193,140 triangles.
- Acceptance: No ordinary limit, tessellation limit or result bound differs between the base revision and the frozen candidate. A task whose reference exceeds a limit is not admitted.
- Depends on: REQ-015

### REQ-017 — The work before the agent starts is counted, by route and by category
- Requirement: The scope records its effort as the work is done, separately for the OntoKin route, for the Blender/Python route and for the parts that both share. It uses four categories: reusable tooling, the preparation of one object, the maintenance of one object, and the effort of an attempt. Work that failed or was discarded is entered like work that was kept.
- Source: RH7, item 3: "**Count the work that happens before the agent starts.**" and "Record reusable tooling, per-object preparation and maintenance, and per-attempt effort separately for both routes." and "Include failed attempts."
- Source: DR, conditions on the next study: "reusable setup effort is reported separately"; GL: "separate reusable setup/maintenance from per-task cost;"; RP253, `analysis.setupCost`: "No invented amortization denominator or dollar costs without observed prices."
- Source: R283, "Effort": "No category is a measure of productivity, and no ratio between them is drawn"; EFF283; T283 REQ-028 as precedent.
- Acceptance: An effort record lists every piece of work with its route or the word shared, its category, its start, its end and who did it: the Director, a worker, the reviewer or the model. Each entry is written when its work ends. An entry whose time was not recorded as it went says so and gives no reconstructed figure.
- Acceptance: An entry that mixes categories or routes is split, or it names what it mixes. Review, records and administration of the scope are entered under a heading of their own and are added to no route's categories.
- Acceptance: Preparation that was abandoned has an entry of its own with its cause, for example a discarded assembly, a discarded construction form or a part that had to be built again. Every practice attempt has an entry with its usage, whatever its outcome.
- Acceptance: The report gives the totals by route and category and, for each selected assembly and each route, what its preparation took. It divides no cost over assumed future tasks and draws no ratio that the recorded times do not support.
- Depends on: REQ-001

### REQ-018 — Every repair for one object or check is listed for both routes
- Requirement: Every repair that the preparation of a selected assembly needs is listed for its route, as a repair of the product or of the route's reusable parts, of a check, or of one prepared object, each with its cause. A repair is general where the defect is general. The report states how many repairs each new assembly needed on each route.
- Source: RH7, item 3: "Across C282 and C283, the car and enclosure needed seven object-specific preparation repairs." and "Those figures matter when deciding whether the workflow is economical on the *next* object."
- Source: D283, "Repairs for one object or check, C282's and this scope's"; D283 on the two signs that would change the reading of stage 3's result: "the next objects needing new surface repairs of their own before they pass;" and "the decisive checks needing further correction after their use."
- Source: T283 REQ-015 as precedent for repairs that are general where the defect is general.
- Acceptance: A repairs record has one row for each repair: the route, the kind, the object or check, the cause, and where the repair is described.
- Acceptance: The report sets the number of object-specific repairs of each new assembly on each route beside the seven of C282 and C283. It says whether the preparation showed either of D283's two signs.
- Acceptance: The reviewer of REQ-026 searches the product for a code path that serves one object only and reports what it finds. A product change follows REQ-029.
- Depends on: REQ-017

### REQ-019 — No model session starts without the owner's authorization of the model, the client and a practice allowance
- Requirement: Before the first practice attempt the owner authorizes the model, its settings, the client and an allowance of practice attempts with the ceilings of one attempt. The plan proposes them. The allowance is this scope's own, covers the reviewer's attempts as well, and is used on practice cases only.
- Source: U02: "within a small session allowance that the plan proposes and you authorize before the first session"
- Source: AG: "Do not wait for hosted CI, retry blocked jobs or enable paid execution."; MS283 and OD283 as precedent for the authorization, the ceilings and the ledger; T283 REQ-020; T274 REQ-007.
- Acceptance: A record made before the first practice attempt holds the owner's answer with its date: the model, its effort or reasoning setting, the client with its version, the number of practice attempts for the preparation and for the reviewer, the ceilings of one attempt, and the rule for an attempt that fails, is interrupted or reaches a ceiling.
- Acceptance: No API key is read or used unless the owner's answer names that method. A client version, a model or a setting that differs at a launch stops the attempts until the owner decides.
- Acceptance: A ledger shows the attempts authorized, started and remaining. Nothing of an earlier scope's allowance is counted, and no attempt beyond the allowance starts without a new recorded decision.
- Acceptance: A scripted client and a fake provider are no model sessions and are never counted in the ledger.
- Depends on: REQ-013

### REQ-020 — The model attempts practice cases on both routes through the comparison's own runner
- Requirement: Within the allowance the authorized model attempts practice cases on both routes, through the runner and the documented command that the pilot will use. Every started attempt is recorded and scored, and none is discarded or replaced.
- Source: U02: "The pinned model attempts practice cases on both routes through the comparison's own runner"; RH7, closing: "run both workflows on practice cases"
- Source: RH7, item 3: "Include failed attempts."; GL: "Trials: fresh task families or held-out requirements, unseen variants, repetitions, failures in denominator;"; RP253, `scoring.postStartFailure`: "Count unsuccessful in primary operational denominator; retain cause"
- Acceptance: The model attempts a practice case only after the scripted reference of that case has passed on both routes under REQ-015.
- Acceptance: For each route and each of the five kinds there is at least one practice attempt, so that every limit of the frozen plan stands beside a measured attempt of its kind.
- Acceptance: The record of an attempt holds what was sent to the model and what it returned, every tool call with its result, the usage as the client reports it, the times, the cause of its end and the scorer's verdicts.
- Acceptance: An attempt that fails, is interrupted or reaches a ceiling stays in the record with its cause and in every count. A repeated attempt is a new attempt, and both are kept.
- Acceptance: The report presents every practice attempt as practice. No record uses a practice attempt to say how well a route performs.
- Depends on: REQ-011, REQ-019

### REQ-021 — The pilot's budgets and repetitions are set from the measured practice attempts and are comparable on both routes
- Requirement: The limits of one measured attempt, the number of repetitions and the upper bound of what the pilot may consume are set from the workload that the practice attempts measured. They are comparable on both routes. A value that rests on no measurement says so.
- Source: U02: "The pilot's budgets then rest on measured sessions."; RH7, item 4: "Pin the software, model and controllable settings, task materials, budgets, repetitions, and scoring code."
- Source: DR, conditions on the next study: "the same model and settings where controllable; comparable budgets; a predeclared acceptance rule"; MS283, where each ceiling is derived from the matching measured session of C282; T274 REQ-013 as precedent.
- Acceptance: A workload record gives for each route and kind the counted tokens, the output tokens, the tool calls and the time of the practice attempts. Beside each limit of the frozen plan it gives the measured values and the margin.
- Acceptance: The frozen plan states the repetitions for each scored variant and route, the order of the attempts, and the upper bound of the pilot in attempts, counted tokens and time. It states no figure in money that no observed price supports.
- Acceptance: The plan gives the reason for the number of scored variants and of repetitions, and names the precision that these numbers can and cannot reach, as REQ-022 requires.
- Depends on: REQ-020

### REQ-022 — The decision rule is justified, adopted by the owner and frozen before any measured result exists
- Requirement: The comparison has one complete decision rule, written and justified before any measured attempt. It states the quality that must be sufficient before effort counts, the primary measure of efficiency, the thresholds with their justification, how uncertainty is handled, and what each possible result of the pilot justifies. The owner adopts it by a recorded decision, and it is frozen with the comparison.
- Source: RH7, item 4: "**Freeze the comparison and its decision rule.**" and "The project already has a starting proposal of **30% fewer counted tokens with success no more than five percentage points lower**. Justify the threshold and specify how uncertainty will be handled before collecting results. A small pilot can justify a larger study or expose a design flaw."
- Source: ED275: "For the later study, use the existing 30% reduction and five-point success margin as the starting proposal. Justify and freeze the complete decision rule before execution, including uncertainty and how alternative success criteria will be handled. Those numbers are project choices, not established standards." and "A meaningful efficiency improvement at comparable verified success may justify a larger study and, if confirmed there, further investment."
- Source: GL: "Before trials choose endpoint, noninferiority margin, sample/repetition policy, uncertainty rule." and "Inconclusive pilot establishes neither general success nor failure."; DR: "GOAL's earlier percentage thresholds are proposals that need a prospective justification for a new study."
- Source: RP253, `analysis.guardrailRule`: "Any accepted invalid state, collateral semantic damage or false provenance blocks an expansion recommendation regardless of aggregate score."
- Acceptance: The rule's record names the measure of success with its denominator, in which a failed, interrupted or limit-exhausted attempt counts as unsuccessful. It names the guardrails whose breach blocks a favourable reading whatever the totals, the primary measure of efficiency with its accounting, the thresholds, the method for uncertainty, the treatment of a correct result in a form that the scorer did not expect, and every outcome that the rule can return.
- Acceptance: The outcomes include at least a result that justifies a larger study, a result that exposes a design flaw, and an inconclusive result. For each outcome the record says what follows. It also says which claims the pilot cannot support whatever its result.
- Acceptance: The record starts from the 30% and the five percentage points and keeps, changes or replaces each with a stated reason. It says how the rule stands beside RP253's rules and GL's provisional thresholds, which differ from the starting proposal.
- Acceptance: The record says what precision the pilot's numbers of assemblies, scored variants and repetitions can reach, and which outcome the rule returns when that precision does not suffice.
- Acceptance: The thresholds, the quality that must be sufficient and the measure of efficiency are committed with their justification before the first practice attempt. A later change of one of them is listed with its reason, and the record says whether a practice result prompted it.
- Acceptance: The owner's decision that adopts the rule is recorded with its date and its words before the freeze. No measured attempt exists at that time.
- Depends on: REQ-012, REQ-021

### REQ-023 — Quality is judged before token savings are interpreted
- Requirement: The frozen analysis judges correctness, geometry, identity preservation and recovery first. It interprets token savings only where that quality is sufficient under the rule, and it reports every attempt, whether or not the attempt enters a figure of efficiency.
- Source: RH7, item 4: "Judge correctness, geometry, identity preservation, and recovery before interpreting token savings."; DR, conditions on the next study: "quality and success must be sufficient before token reduction counts as a useful result" and "Neither a beautiful render nor a smaller reply establishes a general advantage."
- Source: GL: "One repair/valid GLB/large test count/beautiful render/smaller reply cannot establish advantage."; RP253, `analysis.efficiencySummary`: "Never use this selected subset alone as a cost-benefit claim."
- Acceptance: An analysis specification is fixed before the freeze. It orders its outputs: first the four verdicts and the counts of success by route and kind, then the guardrails, then effort.
- Acceptance: The specification says which attempts enter each figure of efficiency, reports the number and the identity of those left out, and states that a figure over a selected subset is no cost-benefit claim on its own.
- Acceptance: The analysis script runs on the practice attempts before the freeze and produces every table of the specification, each labelled as practice.
- Depends on: REQ-022

### REQ-024 — The comparison is frozen by hash in one record
- Requirement: Before the closing review one freeze record fixes by hash everything that a measured attempt depends on: the software, the model and its controllable settings, the task materials, the budgets and repetitions, and the scoring and analysis code. After the freeze a change needs a recorded decision and a new freeze.
- Source: RH7, item 4: "**Freeze the comparison and its decision rule.**" and "Pin the software, model and controllable settings, task materials, budgets, repetitions, and scoring code."
- Source: GL: "Pin model/settings, information, tools, outputs, comparable budgets."; MS283, "The freeze"; T283 REQ-019 as precedent; T273 REQ-007 as precedent for preparing Blender on the owner's Mac only with the owner's approval.
- Acceptance: The freeze record holds the repository revision with the hash of `ontokin/` and of `pyproject.toml`; the identifier and the served hash of the OntoKin interface; the identity of the Blender build and of the other tools and interpreters; the client with its version; the model and each setting with its state, set or not controllable; every task statement, reference file, part, starting state and expected result of both routes; the manifest of REQ-006; the limits, the repetitions and the order; the runner; the scorer; the analysis script; and the decision rule.
- Acceptance: A freeze check compares the files as they stand with the record and names every difference with its decision, in the form that REQ-014 requires.
- Acceptance: The runner refuses to start a measured attempt when a frozen identity differs or is missing, and a test shows the refusal.
- Acceptance: The Blender build of the Blender/Python route is one that lies beside the clone at capture, or one that the owner approved before it was prepared. No tool or application is installed on the owner's Mac without the owner's approval.
- Depends on: REQ-014, REQ-023

### REQ-025 — A new admission record states exactly which versions and held-out tasks are approved for measurement
- Requirement: One admission record of the new comparison, separately identified, states which frozen versions and which scored variants are approved for measurement, on which host, with which model and under which limits. It states the known limits of the comparison. It starts no attempt and authorizes none.
- Source: RH7, closing: "verify exactly which versions and held-out tasks are approved for measurement"; DR: "a resumed comparison needs a new, separately identified admission"
- Source: C274, the earlier admission record, as precedent for a decision, a statement of what is admitted and a list of limits: "Admission starts no attempt."
- Source: R275, section 1, on the limits of the earlier comparison; GL: "disclose backend/exporter differences before attributing language benefits."
- Acceptance: The record names the freeze record with its SHA-256, lists each approved scored variant by its SHA-256, and gives the decision with a statement of what is admitted. It carries the dates of the owner's decisions under REQ-019 and REQ-022. The acceptance of the reviewer of REQ-026 is entered when that review has accepted, by a commit that changes nothing else.
- Acceptance: Its limits name at least: two routes, one model, one client and one host; the number of assemblies and of scored variants; that the two routes deliver through different exporters, so that a difference belongs to the complete workflows; what the method cannot set or observe, the client's additions to a thread among them; that no OpenUSD-native route was assessed or compared; and that the pilot supports only what the decision rule says.
- Acceptance: The record says that no measured attempt has started, and that the pilot needs the owner's selection and an authorization of its own.
- Depends on: REQ-024

### REQ-026 — A separate reviewer runs both routes on practice cases, reproduces the scores and verifies what is approved
- Requirement: A separate reviewer, working from the committed materials in a checkout and an environment of its own, runs both routes on practice cases, reproduces the scores, and verifies exactly which versions and held-out tasks are approved for measurement. The scope closes as ready for the pilot only when this review accepts.
- Source: RH7, closing: "**I would close this next task when a separate reviewer can run both workflows on practice cases, reproduce the scores, and verify exactly which versions and held-out tasks are approved for measurement.**"
- Source: U02: "The reviewer's closing check launches both routes on practice cases and re-scores the recorded attempts."
- Source: WF, ROLE.md: "Independence requires an actual separate worker inspecting the candidate."; T283 REQ-027 and T274 REQ-033 as precedent.
- Acceptance: The reviewer runs, with the documented commands, the scripted reference of at least one practice case of each kind on each route. It launches at least one practice attempt of the model on each route within the allowance of REQ-019. Each run completes and is scored.
- Acceptance: The reviewer scores every recorded practice attempt of the preparation again with the frozen scorer and obtains the recorded verdicts. It runs the scorer tests of REQ-013 and obtains the recorded results. Every difference is reported.
- Acceptance: Where the reviewer's own attempt ends differently from the preparation's attempt on the same practice case, the review reports the difference as an observation of variability, and neither result is removed.
- Acceptance: The reviewer computes the hashes of the freeze record and of every approved scored variant again and compares them with the admission record. It confirms from the records that no scored variant reached a model or a test, as REQ-006 requires, and it executes no scored variant itself.
- Acceptance: The reviewer judges as separate items the equivalence of the parts (REQ-009), the equivalence of the reference information (REQ-010), the tested boundary (REQ-011), the scorer tests (REQ-013), the completeness of the decision rule (REQ-022) and the records of effort and repairs (REQ-017, REQ-018).
- Acceptance: The reviewer is never the session that prepared the candidate. Its record names the inspected revision, its environment, what it ran, each finding with its severity, and whether it accepts. A mandatory finding is corrected and read again, or it is closed by the owner's recorded decision.
- Depends on: REQ-025

### REQ-027 — The scope ends with one readiness statement and a proposal for the pilot
- Requirement: The scope ends with one recorded statement: the comparison is ready for the measured pilot, or it is not, with the specific blocker. For a ready comparison the record proposes the measured pilot as the following task and names what that task still needs from the owner.
- Source: RH7, closing: "Then run the measured pilot as the following task."; D283, "What follows", as precedent; CUR.
- Acceptance: A dated decision record gives the reviewer's acceptance, the verdict on each requirement of this document, and the readiness statement.
- Acceptance: For a ready comparison the record names, as a proposal, what the pilot's own requirements must settle: the owner's selection, the authorization of the measured attempts with their ceiling, and the report that the decision rule requires.
- Acceptance: STATUS, CURRENT and the report state the result and the next unmet gate. What follows is the owner's selection.
- Depends on: REQ-026

### REQ-028 — A miss closes the scope with the achieved result and the specific blocker
- Requirement: If the box or the practice allowance is exhausted, if an assembly cannot be prepared equivalently on both routes, or if the closing review does not accept, the scope closes with the achieved result and the specific blocker. The same work is not extended, and no check, limit or rule is weakened to reach readiness.
- Source: DR, "Time boxes": "A missed time box should produce a smaller result or an explicit revised technical decision, not an automatic extension of the same infrastructure task."; T283 REQ-030 as precedent.
- Acceptance: The inspectable result reached so far is committed and preserved, and the closing records name each unmet requirement by its ID.
- Acceptance: Where an assembly could not be prepared on a route, the record says what failed, what was tried and what it took, and the report states this as a finding about that route's preparation.
- Acceptance: No further practice attempt or working day is used without the owner's recorded decision.
- Depends on: REQ-002, REQ-019

### REQ-029 — GOAL's invariants hold, product changes are general and versioned, and the core stays dependency-free
- Requirement: Accepted `.ok` source stays authoritative, with stable identities, units, revision safety, explicit loss and bounded execution. A product change that the preparation needs is general, is specified before it is implemented, and is versioned as its compatibility contract requires. The public interface changes only where the preparation of the selected assemblies needs it, and no runtime dependency is added.
- Source: AG, "Preserve meaning and evidence": "Semantic changes: explicit versioned decision, synchronized grammar/examples/diagnostics, conformance evidence. Never change expectations to pass tests."
- Source: GL, "Invariants, budgets and completion"; DR, decision 3: "contract versions driven by compatibility"; T283 REQ-015 and REQ-031 as precedent.
- Acceptance: Each product change is recorded with its cause and its compatibility decision. Its specification, examples, diagnostics and conformance evidence change together, and its work is entered as reusable tooling of the OntoKin route under REQ-017.
- Acceptance: A source that meets no changed case keeps its delivered bytes and its meaning, as REQ-003 and REQ-004 show.
- Acceptance: `dependencies = []` holds at the frozen candidate. No expectation, tolerance or frozen evidence file is changed to make a test pass.
- Acceptance: A change of the interface is listed with the requirement of this document that needed it. Every attempt after the freeze is served the interface with the frozen hash.
- Depends on: REQ-001

### REQ-030 — The required checks run, main's known failures are classified and not repaired, and long runs are announced
- Requirement: The checks that the actual changes require run on the owner's prepared environment. Integration follows the rule of no new or worsened failures: the recorded baseline failures and skips are classified, and their repair is no part of this task. The owner is told before each long or visible run.
- Source: AG, "Verify the actual change": "Only a new or worsened failure blocks." and "Fixing main's known failures is separate work, never a precondition of another branch."
- Source: OD283, on long and visible runs, each announced in a message of its own; T283 REQ-032 as precedent.
- Acceptance: A checks record lists the checks that AG's table requires for the actual changes, each with its command, revision and result: the routine driver; the unit suite and conformance where the runtime changes; the documentation verifier; the workflow check; and focused tests for every tool that the scope adds.
- Acceptance: The candidate's run is compared with main's recorded run on the same host by test ID and reason. Only a new or worsened failure blocks.
- Acceptance: The scope's own tests are seen to run, not skip, in the verbose log.
- Acceptance: Before a long or visible run the owner is told in a message of its own what runs and for how long. The record holds the time of that message and the time at which the run started.
- Depends on: REQ-026

### REQ-031 — Reviewed work is integrated under the lease, with outputs and raw records outside Git
- Requirement: The reviewed work is integrated as development under the main integration lease. Delivered artifacts, renders and raw session records stay outside Git with a manifest, and the raw records of every practice attempt are archived in two places.
- Source: AG, "Coordinate parallel workers and main integration"; WF, PROTOCOL sections 5 and 7; ACC283, "The raw records"; T283 REQ-033 as precedent.
- Acceptance: An integration record gives the lease, the merge against the exact observed head, its readback and the checks of the resulting main.
- Acceptance: A manifest lists every kept output under `../OntoKin-local/` with its size, SHA-256, command and revision. No binary output is tracked.
- Acceptance: The raw records of the practice attempts are archived in two places with one SHA-256. The committed records hold no email address and no machine path.
- Depends on: REQ-027

### REQ-032 — Results are described within their limits, and deferred work does not start
- Requirement: The records describe what was prepared and tried: the assemblies, two routes, one model, the practice attempts and one host. They claim no advantage of either route, no result on efficiency, no destination support, no exact geometry and no release. No measured attempt starts, and none of the work that RH7 defers starts.
- Source: RH7, closing: "I would defer additional car detailing and vehicle physics until that result can guide the investment."; GL: "Comparative advantage: unproven." and "No comparative advantage is claimed."
- Source: AG: "Claim no untested destination, universal numerical accuracy, unrun benchmark/job or whole-product coverage from a small corpus."; D283: "It is not a claim of general authoring support, of any untested destination, or of an advantage over another workflow."
- Acceptance: The report states these limits. A search of the scope's records finds no statement that one route performs better, costs less or is more reliable than the other.
- Acceptance: At closing no record of a model's attempt on a scored variant exists, and the admission record says that the pilot has not started.
- Acceptance: No file of the scope starts work that the section "Out of scope" lists.
- Depends on: None.

### REQ-033 — The effort stays in proportion
- Requirement: The work, the checks and the review stay in proportion to the preparation of a small pilot. Where a gate would cost far more than what it protects, the owner is told plainly, with an estimate, before the gate is run.
- Source: AG: "When checking would cost far more than the change it checks, tell the owner plainly before going on."; RH7, item 4: "A small pilot can justify a larger study or expose a design flaw."
- Source: T274 REQ-044 and T275 REQ-029 as precedent in the earlier comparison.
- Acceptance: The plan gives an estimate for each phase, and a phase that exceeds its estimate materially is reported to the owner with the reason and the options.
- Acceptance: No requirement of this document is read as asking for a general benchmarking framework, a third route, a second model or a renewed review of earlier scopes.
- Depends on: None.

## Decisions

- D01: One document for one scope. RH7 recommends one task that ends before any measurement, and it names the measured pilot as the task after it. This capture therefore made one document, for the preparation. The pilot and any larger study are out of scope, and REQ-027 carries what the pilot still needs into the closing record. RH7 has no title. This document's title uses the words of its first sentence.
- D02: RH7 is a recommendation that the owner supplied. Its statements are captured as requirements because the owner made RH7 the subject of this document (U01), as the owner did with RH3 to RH6. They are settled by the owner's approval of this document, not by this capture. RH7 words one of its points as a possibility: "A revealing case would ask the agent" to replace one of several identical-looking parts. REQ-008 makes that case required, once among the scored variants and once among the practice cases.
- D03: No selection, no model and no session is recorded here. CUR says that the next action awaits the owner's direction. U01 is a request for requirements, and U02 answers a question about what they contain. The selection of the scope (REQ-001), the box (REQ-002), the authorization of the practice attempts (REQ-019) and the adoption of the decision rule (REQ-022) are separate acts of the owner.
- D04: Practice attempts by the model belong to this scope. RH7's closing condition can be read with or without a model, so the capture asked (U02). The owner chose practice attempts by the model on both routes. From that answer follow REQ-019 to REQ-021, the reviewer's own launches in REQ-026, and the rule that no held-out task reaches a model (REQ-006). The allowance has no number here. The plan proposes it and the owner authorizes it before the first attempt, as U02 says and as C282 and C283 did.
- D05: The box has no number here. RH7 names none, and DR requires that an implementation scope is boxed in working days. REQ-002 therefore asks for a box that the plan proposes and that the owner's approval of the plan settles before the work starts.
- D06: Two routes, and the OpenUSD assessment stays open. RH7 defines the comparison as OntoKin against direct Blender/Python. GL's line on OpenUSD-native authoring and RR275's proposal of a bounded assessment before the roster is frozen are neither met nor withdrawn by this document. REQ-025 has the admission record state that no OpenUSD-native route was assessed or compared. Adding that assessment or a third route is the owner's decision, for a later scope or for a revision of this document.
- D07: The car as a regression example. RH7 sets the car against the unfamiliar assemblies: it is kept, and it is not scored. This document reads "regression example" as a check that the OntoKin route still reproduces its own judged result (REQ-004). It does not ask for the car on the Blender/Python route, which would mean designing the car's surfaces a second time. The owner's approval settles this reading.
- D08: What reserving a scored variant means. The repository is public, and a model session of the comparison reaches neither the repository nor the network. Reservation therefore rests on records and not on secrecy: the scored variants are fixed before the first practice attempt, no model and no development work uses them, and each later change of the routes or of the scorer names its cause (REQ-006). One execution on a scored variant is permitted and required, the scripted reference run of REQ-015. Without it an admitted task could prove unsolvable on one route during the pilot, and the equivalence of the parts would be unchecked for the tasks that count.
- D09: Practice cases come from the same assemblies. RH7 speaks of the "scored variants" of the unfamiliar assemblies, so each assembly also has tasks that are not scored. This document takes the practice cases from the selected assemblies (REQ-006, REQ-007). Whether further practice material on other objects is useful is left to the plan.
- D10: At least two assemblies. RH7 writes "unfamiliar assemblies" in the plural and sets them against "one familiar assembly family". REQ-005 therefore requires at least two. The number beyond two, and the numbers of scored variants and of repetitions, are fixed in the frozen plan with their reasons (REQ-021, REQ-022).
- D11: Reproducing the scores has two parts. A model's attempt cannot be repeated exactly, because the sampling settings cannot be set (R275). REQ-026 therefore asks for two things. Scoring the recorded practice attempts again must give the recorded verdicts exactly. The reviewer's own launches must complete and be scored, and a different outcome on the same case is reported as variability.
- D12: This document sets no threshold and no outcome of the rule. RH7 asks that the threshold is justified and that the handling of uncertainty is specified. ED275 calls the 30% and the five points a starting proposal and project choices, and RP253 and GL state different rules. REQ-022 fixes what the decision rule must contain and when. Its values and its outcomes are worked out in the scope and adopted by the owner there.
- D13: The thresholds are committed before the first practice attempt. RH7 asks for the justification "before collecting results". Practice attempts are no measured results, but they show both routes at work on the selected assemblies. REQ-022 therefore asks that the thresholds, the sufficient quality and the measure of efficiency are committed before the first practice attempt, and that a later change says whether a practice result prompted it. The numbers of scored variants and of repetitions may follow the practice attempts, because they rest on the measured workload (REQ-021).
- D14: The interface is measured as it stands. RH7 says that the concise interface's relative cost is unknown. The comparison measures the interface that the freeze records. Work that lowers the OntoKin route's cost for this comparison is out of scope. A repair that the preparation of a selected assembly needs is allowed. It is general where the defect is general, and it is counted as reusable tooling of the OntoKin route (REQ-017, REQ-018, REQ-029).
- D15: Recovery needs a rejection on both routes. On the invalid case of C275 every success was the model's own refusal, and no attempt went on to a corrected edit. RH7 asks for recovery: the accepted design survives the rejected edit, and the corrected edit succeeds. REQ-007 therefore asks each recovery task to declare how the invalid edit arises and what is expected to reject it, in the same way for both routes. How that is arranged is left to the plan.
- D16: What C283 left for this scope. D283 sends the findings P5, P8 and P9 and the two narrow margins to this scope's preparation. P8 concerns a freeze check and is taken up directly in REQ-014. P5 and P9 concern C283's coverage matrix and apply only where this scope reuses it, so REQ-014 asks for a disposition. The margins are measured again (REQ-016).
- D17: The categories of effort. RH7 names four kinds of effort and asks for them on both routes. RH6 named five for C283, among them validation and review, which took most of C283's recorded time (EFF283). REQ-017 uses RH7's four and keeps review, records and administration under a heading of their own, so that they inflate neither route.
- D18: Acceptance lines that go beyond the words of a source only make a sourced requirement observable. They add no new outcome. Examples are the familiarity record (REQ-005), the manifest with its times (REQ-006), the declarations of the dependent and of the recovery tasks (REQ-007), the two siblings (REQ-008), the side-by-side tables (REQ-009, REQ-010), the failing examples of each scorer test (REQ-013), one practice attempt for each route and kind (REQ-020), the runner's refusal test (REQ-024) and the list of limits in the admission record (REQ-025). The process requirements REQ-029 to REQ-031 follow T283 and PROTOCOL.
- D19: The decisions that the scope needs from the owner, and where each is recorded: the selection of the scope (REQ-001); the box, with the approval of the plan (REQ-002); the model, its settings, the client, the practice allowance and its ceilings (REQ-019); and the adoption of the decision rule (REQ-022). Only if they arise: a change of a kind of task after the scored variants are fixed (REQ-007), a change of a limit (REQ-016), the preparation of a Blender build or another tool that is not yet on the owner's Mac (REQ-024), a mandatory review finding that is closed by decision (REQ-026), and what follows a miss (REQ-028). This document records none of them.
- D20: How RH7's parts and the other sources map to this document's requirements:

| Source | This document |
| --- | --- |
| RH7, opening | REQ-002, REQ-005, REQ-011 |
| RH7, the table under "Where the project stands" | REQ-004, REQ-032; otherwise context |
| RH7, item 1 | REQ-004 to REQ-010, REQ-015 |
| RH7, item 2 | REQ-012, REQ-013, REQ-014 |
| RH7, item 3 | REQ-016, REQ-017, REQ-018, REQ-020 |
| RH7, item 4 | REQ-011, REQ-021 to REQ-025, REQ-033 |
| RH7, closing | REQ-002, REQ-025, REQ-026, REQ-027, REQ-032 |
| U02 | REQ-006, REQ-019, REQ-020, REQ-021, REQ-026 |
| DR and GL on the next study, beyond RH7's words | REQ-003, REQ-010, REQ-011, REQ-012, REQ-022, REQ-023 |
| D283 on what belongs in this scope's preparation | REQ-014, REQ-016, REQ-018 |
| The repository's workflow and policies | REQ-001, REQ-028 to REQ-031, REQ-033 |

- D21: Left to implementation planning, within the requirements: the task's identifier, its branches and its directories; which assemblies are selected, and how many beyond two; the numbers of practice cases and of scored variants, and how the kinds are spread over the assemblies; whether the scored variants are committed or kept beside the clone with only their hashes committed; which pinned Blender build the Blender/Python route uses; the form of the Blender/Python parts and of each route's tools; whether the runner is new or a copy of an earlier one, and the form of its records; how the boundary of an attempt is enforced, provided that the tests of REQ-011 pass; how the scorer reads each route's delivery, and which tolerances it declares; how the invalid edit of a recovery task arises; the form of the scripted references; the proposed box, allowance and ceilings; the method for uncertainty that the rule proposes; the formats of the effort, repairs, freeze and admission records; who reviews, provided that REQ-026 is met; what counts as a working day; and whether one plan or several are made from this document. None of these changes what the owner receives or how success is recognized.
- D22: This document is a requirements source, not a second ledger. The task's own `REQUIREMENTS.md`, `PLAN.md`, `task.json` and session checkpoints remain the record of progress (PROTOCOL section 3). They cite this document by its identifier, revision and SHA-256.
- D23: What follows needs its own approval. The measured pilot needs the owner's selection, requirements of its own and an authorization of its attempts. A change that makes a requirement here unmeetable as written leads to a revision of this document, which returns it to draft for the owner's review.

## Open questions

None.

## Not yet specified

None.

## Assumptions

- Accepted: In RH7, "the same agent" is one model with one configuration, reached through one client, on both routes. Basis: GL, which asks to test the same agent against matched direct tools; DR's conditions on the next study; and RP253, `model.singleModelForAllRoutes`.
- Accepted: In RH7, working "through OntoKin" or "with OntoKin" means working through the concise authoring interface `ontokin.author/0.2`, or its compatible successor, as its MCP adapter serves it. Basis: MS283, by which every session of C283 used that adapter as its only tool source, and RH7's own remark that the concise interface came after the earlier comparison.
- Accepted: In RH7, "direct Blender/Python" is the kind of route that C273 built: an ordinary, editable Python design that builds the assembly in Blender. Basis: T273 REQ-008 and GL.
- Accepted: In RH7, "counted tokens" are counted as R275 counts them: input plus output, with cached input counted once. Basis: R275, section 5, and RP253, `budgets.tokenAccounting`.
- Accepted: In RH7, the "scored variants" and the "held-out tasks" are the same tasks, and the "practice cases" and "practice examples" are separate from them. A practice case is a task that is run. A practice example is a constructed result for a scorer test. Basis: RH7's items 1 and 2 and its closing.
- Accepted: In RH7, "the scorer" is the set of scripts that judge an attempt, and "C283’s original scorer" is the exercise judge as it was frozen before C283's sessions. Basis: ACC283 and D283.
- Accepted: In RH7, "a separate reviewer" is an actual separate worker in the sense of ROLE.md, as in C283, where a fresh-context reviewer worked in a worktree of its own. Basis: WF and RV283.
- Accepted: In RH7, "the existing resource limits" are the ordinary limits of 100,000 operations and 30,000 ms and the other limits of row RS. Basis: GL, CR283 and D283.
- Accepted: In RH7, "the measured pilot" is the first run in which the model attempts the scored variants, and "that result" is the pilot's result. Basis: RH7's item 4 and its closing.
- Accepted: In RH7, "Stage 3" is stage 3 of DR, and its pass is the pass that D283 records. Basis: DR and D283.
- Accepted: In RH7, "The host" is C283's local development session with its workers, which designed every surface and component. Basis: R283, "What the host supplied and what the model constructed".
