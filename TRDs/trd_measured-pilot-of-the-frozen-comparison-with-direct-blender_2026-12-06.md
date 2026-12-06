---
schema_version: 2
trd_id: "TRD-20261206-83403990"
title: "Measured pilot of the frozen comparison with direct Blender/Python: run, report and recorded follow-ups"
slug: "measured-pilot-of-the-frozen-comparison-with-direct-blender"
created_at: "2026-12-06T10:21:24-07:00"
updated_at: "2026-12-06T10:25:05-07:00"
status: "trd_done"
revision: 2
last_action_id: "TO-TRD-006"
status_reason: "Approved by the owner on 2026-12-06 ('I approve') for revision 1 as presented (SHA-256 1d76b120...af5d)."
---

# Task Requirement Document: Measured pilot of the frozen comparison with direct Blender/Python: run, report and recorded follow-ups

## Destination

Run the measured pilot of the comparison that C284 froze, once and as frozen: the ten reserved tasks, three times on each of the two routes, with the admitted model and client, judged by the frozen scorer, analysis and decision rule. Before the first measured attempt, the Mac's upgraded operating system is requalified on practice material and permitted by the owner, the owner authorizes the attempts with a ceiling, and a record states what follows each possible outcome. The scope has a box of one working day. It closes with the outcome that the rule returns, a report within the rule's limits, one separate review, and the recorded follow-up named as a proposal for the owner.

## Captured user intent

U01: On 2026-12-06 at 16:48Z (09:48, America/Denver) the project owner invoked the to-trd skill with one text as its only argument and no further instruction. The text is the beginning of a reply that an earlier local session had given the owner at 15:38Z on the same day, after the owner had asked that session to review the project and to recommend the next task in detail. This document calls that reply LR, the local recommendation. LR opens: "**Recommendation: make the measured pilot of the C284 comparison the next task, run exactly as frozen, in a one-working-day scope.**"

The argument holds LR's first paragraph, its sentence on what the session left untouched, and the first five rows of its first table, as the terminal displayed them. It ends in the middle of that table. Apart from the terminal's rendering, it equals the beginning of LR word for word. LR is 9,910 characters long. The capture read all of it from the record of the session that wrote it, and it takes the whole reply as the subject of this document, as the earlier captures did with their handoffs. The capture told the owner so before it wrote this document.

LR is not a file of the repository. The parts of LR that carry requirements are reproduced below, or quoted in the requirements, in LR's words.

U02: Between LR and this capture the Mac changed in two ways that concern the frozen comparison: its operating system was upgraded, and the installed client was updated. The section "What changed on the Mac after LR" gives the observations. The freeze's own rule allows the first change only by the owner's decision or by a new freeze, so the capture asked the owner one question: "macOS was upgraded to 27.2.1 after the freeze, so the freeze check now names the platform as a change that needs your decision or a new freeze. How should the pilot's requirements treat the upgraded Mac?" Three answers were offered. The owner chose the first, "Requalify, then permit (Recommended)", at about 16:59Z on 2026-12-06 (09:59, America/Denver). The question described it so: "Keep C284-FREEZE-2 and C284-ADMISSION-2. Before any measured attempt the scope shows, on practice material only, that the upgraded Mac reproduces the recorded results: the freeze check with the pinned 2.1.332 client, the comparison's own tests, and the practice references' GLB hashes on both routes. Then your recorded decision permits the one change (platform) in FREEZE-CHANGES.json, as the freeze's rule provides, and the report names it as a limit. If the Mac does not reproduce them, no measured attempt starts."

Two answers were not chosen. The first, "New freeze and admission", read: "The scope first builds a new freeze and admission on the upgraded Mac, and a separate reviewer renews the closing check, before any measured attempt. The frozen files and the 2.1.332 client stay as they are. This is more work inside the one working day, and the records then name the actual host." The second, "Decide inside the scope", read: "The requirements demand the same requalification and keep both paths in scope. You choose between the permitted change and a new freeze by a recorded decision once the evidence exists." REQ-005 carries the owner's answer, and REQ-004 and REQ-023 follow from it.

### What preceded LR

C284 closed on 2026-12-05 (America/Denver). It prepared and froze a comparison of two ways in which the same AI model works on the same 3D design tasks: through OntoKin's concise authoring interface, `ontokin.author/0.2`, and through ordinary Python scripts that build the object in Blender. The comparison uses two assemblies that the project had not used before, a workbench and a lamp post. Each has five practice cases and five reserved tasks, one of each kind: construction, local edit, dependent change, replacement and recovery from an invalid edit. C284's decision record (D284) says: "**The comparison of OntoKin's `ontokin.author/0.2` with direct Blender/Python on the workbench and the lamp post is ready for the measured pilot.**" It adds: "Admission starts and authorizes no attempt. No measured attempt has started."

D284 then proposes the pilot and says what the pilot's own requirements must settle: "The measured pilot is the following task, and its own requirements must settle the following. This is a proposal: the choice and its requirements are the owner's." Its four items are the owner's selection, the authorization of the measured attempts with their ceiling, the report that the decision rule requires, and what the freeze requires. The requirements below quote each item where they use it.

The current checkpoint (CUR) names no active task, and its next action awaits the owner's direction. LR takes up D284's proposal, checks that the frozen comparison still stands, and says what the pilot's requirements should contain beyond D284's four items.

### LR's recommendation

LR's first paragraph in full: "**Recommendation: make the measured pilot of the C284 comparison the next task, run exactly as frozen, in a one-working-day scope.** Before it runs, record what follows each outcome. If the reserved tasks behave as the practice cases did, the scope after the pilot should repair how a model finds things through OntoKin's authoring interface, then measure again on fresh tasks. It should not be the larger study of 73 or more attempts per route."

Its next sentence states what the session did not do: "I changed nothing in the repository and did not open the ten reserved task statements or declarations."

### LR on why the pilot comes first

LR gives four reasons. They are reproduced in LR's words.

- **The adopted records point to it.** The direction says to resume comparison "before funding another broad capability family", and C284's decision proposes the pilot.
- **It is ready and cheap.** The plan estimates about 7.9 million counted tokens and 29 minutes of attempts; its upper bound is 74.1 million and 11 hours.
- **Repairing the interface first is legitimate but worse.** Practice cases exist for development, and no reserved task has reached a model. But C284 set out to measure what the concise interface costs as built, and a repair with no measured baseline cannot show what it gained.
- **Stages 4 and 5 should wait.** Every later stage runs through the same authoring loop, so its cost carries into all of them.

"The direction" is the owner's direction of 2026-11-30 (DR), which paused formal comparisons until stage 3, the static car exterior, had passed. "Stages 4 and 5" are DR's later stages: detail with authored motion, and bounded engine simulation.

### LR on what the practice records show

LR examined the 20 practice attempts that C284 ran to set the pilot's budgets. It says of them: "This is practice, not measurement. All 20 attempts succeeded. The OntoKin route used 2,490,830 counted tokens and the Blender/Python route 158,941." Counted tokens are an attempt's input and output tokens, with cached input counted once. LR's table follows, unchanged.

| Over ten attempts per route | OntoKin | Blender/Python |
|---|---:|---:|
| Model requests / tool calls | 128 / 152 | 39 / 51 |
| Calls that read (card, help, state, inspect, discover, read, preview) | 124 | 27 |
| Calls that change or submit the design | 28 | 24 |
| Context at the first request, median tokens | 4,525 | 2,125 |
| Context at the last request, median tokens | 20,637 | 5,256 |
| Requests the scripted reference needs for a local edit | 2 | 3 |

LR reads the table so: "The interface is not slow in itself: the scripted reference needs fewer requests than the Blender route for an edit. The model spends four of every five calls finding out what the design contains. Every later request re-reads the conversation so far, so those reads are paid for again each time."

It then lists six causes, which it calls "general, not tied to these two assemblies":

1. **No single call shows the design.** A compact parameters view exists, but with an empty selector it returns 20 non-objects, each noted "Not an object".
2. **The literal form is not shown where it is needed.** Five of the ten attempts had an edit refused for a value like `220 mm`.
3. **An oversized result is an error, not a fitted page.** `result_too_large` came back nine times, three in a row in one attempt.
4. **The fixed context is twice the other route's.** Four of the 13 offered tools (`artifact`, `cancel`, `changes`, `reconcile`) were never called.
5. **Construction adds one part per call.** The two constructions used five and four `instantiate` calls.
6. **The help examples come from the car**, as the closing review noted (F7).

This section carries no requirement of its own. It gives the reason for two things that LR asks of the pilot: the cost breakdown (REQ-009) and the follow-up that LR proposes for the outcome that the practice makes likely (REQ-008). The practice figures measure nothing, as LR and C284's records both say.

### LR on what the pilot's requirements should add

LR introduces its list so: "C284's decision names four items: the owner's selection, the authorization with a ceiling, the report the rule requires, and the freeze check. I would add:" The six items follow in LR's words.

1. **A schedule driver in a directory of its own.** `run_attempt.py` starts one attempt; nothing yet runs the 60-step sequence, resumes it or stops at a differing identity. The freeze check counts files under its frozen paths (334 now), so new pilot code should stay outside them.
2. **A rule for interruptions by the service.** The decision rule counts a started attempt that is interrupted as unsuccessful, and the OntoKin attempts are the long ones.
   - Start in a fresh usage window with nothing else heavy on the subscription.
   - Stop at the first `client_error` instead of running on.
   - Report such attempts apart, beside the primary count.
3. **No product change before the run.** The freeze binds all of `ontokin/` and `pyproject.toml`.
4. **A cost breakdown declared in advance.** For every attempt: requests, context at first and last request, calls by kind, refusals and errors. It decides no outcome.
5. **One separate reviewer, one reading.** The reviewer re-scores from the raw records and reruns the frozen analysis. C283 spent 490 of its 553 recorded minutes on validation, review and records.
6. **What follows each outcome, recorded before the first attempt.**

### LR on what should follow each outcome

LR says of this part: "The adopted rule says what each outcome justifies; the follow-ups below are my proposal." The outcomes are the seven that the frozen decision rule can return (RULE section 11). LR's table follows, unchanged.

| Outcome of the rule | Proposed follow-up |
|---|---|
| 5: efficiency differs by 30 % or more with Blender/Python cheaper, quality not resolved | The repair scope below, then a second measurement. Skip the 73-per-route study: it would settle non-inferiority of success, which does not change what to do about a gap this large. |
| 5 with OntoKin cheaper, or 6: no 30 % difference | This would contradict the practice. Check the analysis first; if it holds, the larger study is worth running. |
| 4: a success gain of 20 points or more | The most important finding either way. Follow with a larger study of success on the task kinds that separated. |
| 3: the cheaper route shown inferior | Report it. The repair still applies if OntoKin is the costlier route. |
| 2: a design flaw, or 1: invalid | As the rule says: repair, a new freeze, and for 1 new reserved tasks. |
| 7: inconclusive | State what a further study needs. The cost breakdown still guides the repair. |

### LR's sketch of the follow-up scope

LR sketches the scope that would follow the outcome it expects. The sketch is reproduced in LR's words.

- **Repair.** Fix the six causes above as a versioned successor of `ontokin.author/0.2`. The largest is one call that returns what `assembly.py` gives the other route: the objects, the parts with their classes, and each editable parameter with its source literal. Measure the practice cases before and after as an engineering measurement, not a result.
- **Second measurement.** A new freeze and admission with fresh reserved tasks, since the present ten are spent once measured. Two additions would make it more informative:
  - **A larger assembly.** The workbench and lamp post have 11 and 7 parts and a design file of 1.5 to 2 KB, the size at which reading a whole file is cheapest.
  - **A smaller model as a second arm.** `claude-opus-5-5` succeeded on every valid case of C275 and every practice case here on both routes, so success cannot separate them.

### LR on housekeeping and on what stays deferred

Under "Housekeeping around the pilot" LR lists four subjects: the plan tracker of C284, which waits for the owner's instruction to retire it; six worktrees, three local work branches and two remote-tracking refs for branches that the remote no longer has; the two failing tests of main; and the size of `STATUS.md` and `CURRENT.json`. Of the tests it says: "Both are in `tests/`, outside the freeze, so a small separate task can handle them without touching the pilot." Under "What stays deferred" it names stage 4, stage 5, the OpenUSD-native route and surfaces designed by the model. This document takes none of these into its scope (REQ-022).

### LR's questions to the owner

LR ends with four questions under the heading "Decisions for you":

1. Select the measured pilot as the next scope, with a one-working-day box?
2. Authorize the 60 attempts with the plan's ceiling and a stated allowance for repeats?
3. Record the outcome follow-ups above before the first attempt, including skipping the larger study if outcome 5 favors Blender/Python?
4. Approve the housekeeping (tracker retirement, worktree cleanup, the test task, the STATUS compaction) as separate small tasks?

This document answers none of them for the owner. The selection of the scope and the authorization of the attempts stay separate acts of the owner (REQ-001, REQ-007). The box of one working day is a requirement (REQ-002). The record of the follow-ups is required before the first measured attempt, with the owner's decision on it (REQ-008). The housekeeping is out of scope (REQ-022).

### LR's own limits

LR separates what it observed from what it estimates. Its table "What I verified today" lists observations of the session that wrote it. One passage is marked as an estimate: "My estimate: had each OntoKin attempt kept only its first request, the requests that changed the design and its final message, the ten would total about 0.35 million input tokens instead of 2.46 million." The follow-ups and the sketch of the follow-up scope are proposals, in LR's own words. The capture checked LR's statements against the repository and against the raw records of the practice attempts. The table "LR's statements checked at capture" gives the result.

## Context and sources

### Source labels

Repository files were read at `b6304a404a5853eeb582f028a3d521b11128bae6`. That is the remote main at capture and the main of the owner's clone, and LR names the same revision. C284's records lie in `docs/engineering/route-comparison-c284/`. A path in the table that names no other directory lies there.

| Label | Source | What it supports |
| --- | --- | --- |
| U01 | The owner's to-trd invocation of 2026-12-06 | That LR is the subject of this document |
| U02 | The owner's answer of 2026-12-06 to the one question of this capture | That the upgraded Mac is requalified on practice material, that the owner then permits the changed platform under the existing freeze and admission, and that no measured attempt starts if the Mac does not reproduce the recorded results |
| LR | The local recommendation, cited by its opening, its four reasons, its six items, its table of follow-ups, its sketch of the follow-up scope and its four questions | The task, its box, what its requirements add to D284's four items, the proposed follow-ups and the work that stays outside |
| G | Live observation at capture, from 16:48Z to about 17:18Z on 2026-12-06: `git status`, `git rev-parse`, `git worktree list`, `git stash list`, `git branch -vv`, `git ls-remote --heads origin`, `gh pr list`, `gh issue list`, `tools/doctor_local.py --online`, `tools/chat_workflow.py check`, the catalog's `validate`, `claude --version`, `uname`, `sw_vers`, the system's installation history, the SHA-256 values of the pinned tools, `checks/freeze.py check` in two forms, `checks/admission.py check`, a reading of the files that LR cites, and a recalculation of LR's practice figures from the raw records of the 20 practice attempts | The heads, the clone's state, the Mac's present identities, the present result of the freeze check, and what LR states about the records |
| D284 | `DECISION.md` | Readiness for the pilot, what is approved for measurement, the proposal for the pilot with its four items, the readings of the review's findings F1, F4 and F8, and how a working day is counted |
| R284 | `REPORT.md` | What was prepared and tried, the scope's own tests, the effort, the repairs and the limits |
| RULE | `DECISION-RULE.md`, adopted by the owner as written at `c50fddd6` | The measure of success and its denominator, the guardrails, the thresholds, the method for uncertainty, the precision, the seven outcomes with what follows each, and the claims that the pilot cannot support |
| AS | `ANALYSIS-SPEC.md` | The tables of the analysis, their order and which attempts enter each |
| CP | `PROTOCOL.md`, the comparison protocol `C284-CMP-PROTOCOL-1` | What a thread receives, the kinds of action, the limits, counted tokens, the four verdicts and the records of an attempt |
| PP | `PILOT-PLAN.json` | The 60 attempts, their order, the limits of a measured attempt, the upper bound and the estimate from practice |
| FZ, FC, FCK | `FREEZE.json` (C284-FREEZE-2), `FREEZE-CHANGES.json` and `checks/freeze.py` | What is frozen, the frozen identities of the tools, the rule for a change after the freeze, and how the check names and permits a difference |
| ADM | `ADMISSION.json` (C284-ADMISSION-2) and `checks/admission.py` | What is admitted for measurement, on which host, with which model and client, and the limits of the comparison |
| OD284 | `OWNER-DECISIONS.md` | The owner's decisions inside C284, how they were asked and recorded, and the decisions that stay open only if they arise |
| MA284, ATT284, WL284 | `MODEL-ATTEMPTS.md`, `ATTEMPTS.md` and `WORKLOAD.md` | The rule for every attempt, the 20 practice attempts with their figures, and the workload from which the pilot's plan was set |
| RD284 | `README.md` | The runner's command, what it checks and writes, and the commands of the scope's checks |
| RUN, AN, ACC | `runner/run_attempt.py`, `analysis/analyze.py` and `checks/account.py`, all frozen | What the runner checks and records, how the analysis reads the ledger, pairs the attempts and computes the outcome, and what the account check accepts |
| RV284 | `evidence/review/REVIEW.md` and `evidence/review/REVIEW-2.md` | The closing review's findings, among them F5 and F7, which D284 hands to the pilot |
| T284 | TRD-20261205-8DCFA7C1 at revision 2, SHA-256 `604e7ce7d0784be04b7c18fc20fe05cf43cb94c5b0fee0dd001e8c91b5e6ed81` | The requirements of the preparation, and precedent for the process requirements |
| T275 | TRD-20261129-22EAACD0 at revision 2, SHA-256 `00b3b5cd4ec94bd614b025b51e44300724c7985a5366a6879aea147f55abeb83` | Precedent for a measured run of this project: its authorization, its interruptions, its records, its report and its review |
| DR | `docs/engineering/direction-20261130/DECISION.md` | The pause of formal comparison, its resume condition, the conditions on the next study and the time boxes |
| GL | `GOAL.md` | The rules for comparative evidence, the provisional thresholds and the invariants |
| EFF283 | `docs/engineering/stage3-geometry-repair-c283/EFFORT.md` | C283's effort by category |
| ST, CUR | `STATUS.md` and `docs/workflow/CURRENT.json` | That C284 is complete, and that the next action awaits the owner |
| AG | `AGENTS.md` | The execution modes, the check table, the rule on main's known failures and the preservation rules |
| WF | `LOCAL-START-HERE.md`, `docs/workflow/PROTOCOL.md`, `docs/workflow/HANDOFF.md` and `ROLE.md` | Startup, task records, verification, independent review, integration, the lease and the local closing state |

### LR's statements checked at capture

Each checkable statement of LR was compared with the repository at `b6304a40`, with live GitHub, with the Mac as it stood at capture, or with the raw records of the 20 practice attempts beside the clone. Two statements no longer hold, because the Mac changed after LR was written. One figure was not found as LR gives it. The rows say which.

| LR says | Found at capture |
| --- | --- |
| `main` equals `origin/main` at `b6304a40`, clean, with no stash; no open pull request or issue; the remote has only `main` | G: confirmed. `git ls-remote --heads origin` gives `b6304a404a5853eeb582f028a3d521b11128bae6` for main and no other branch |
| The freeze check finds 334 files and no difference | G: the 334 frozen files are unchanged. **The check as a whole no longer passes.** The next section gives its result |
| The admission check is valid, with ten variants | G: confirmed |
| Claude Code 2.1.332 is installed and matches the pin | **No longer true for the installed client.** The name `claude` starts version 2.1.337. The executable of version 2.1.332 is still present and has the frozen SHA-256 |
| Blender 5.2.5 is beside the clone | G: confirmed. Its executable has the frozen SHA-256 `80e4b0ef3609dfb95b3d350868523458e1e8ac9196d3b9863f9674cf6c6d595a` |
| `doctor_local.py --online` and `chat_workflow.py check` pass, with 28 tasks | G: confirmed. Both were run again at capture |
| Both known failures of main reproduce | Not repeated at capture |
| Recomputed from the 20 raw streams, the median paired ratio of the practice is 9.445, against the recorded 9.45 | G: recalculated from the ten pairs of ATT284's table, the median is 9.446, which agrees with the recorded 9.45. LR's figure differs from it in the last digit |
| The direction says to resume comparison "before funding another broad capability family" | DR: confirmed |
| The plan estimates about 7.9 million counted tokens and 29 minutes of attempts; its upper bound is 74.1 million and 11 hours | PP and WL284: confirmed. The figures are 7,949,313 tokens and 1,743 s, and 74,104,740 tokens and 39,708 s |
| All 20 practice attempts succeeded; the OntoKin route used 2,490,830 counted tokens and the Blender/Python route 158,941 | ATT284: confirmed |
| The table of requests, tool calls, calls that read, calls that change or submit, and context | G: confirmed from the raw records: 128 and 39 model requests, 152 and 51 tool calls, 124 and 27 calls that read, 28 and 24 calls that change or submit. The median context at the first request is 4,525 and 2,124.5 tokens, and at the last 20,637 and 5,255.5. LR rounds the two Blender/Python medians |
| The scripted reference needs 2 requests for a local edit on the OntoKin route and 3 on the Blender/Python route | `evidence/REFERENCES.json`: confirmed for both practice cases of that kind, WB-P2 and LP-P2 |
| On LP-P2 the Blender/Python attempt used 9,822 counted tokens with four calls, and the OntoKin attempt 96,990 with a card, a state, five `inspect` calls, a help topic, a refused edit and the accepted edit | G: confirmed from the practice attempts P14 and P13. The refused edit gave the value `220 mm`, and the accepted one `220[mm]` |
| LR's estimate of about 0.35 million input tokens, and of 2.1 times the Blender route's figure | LR's own estimate. Not recalculated at capture |
| C275 measured 1.98 on the earlier interface | T284: confirmed. T284 recalculated the median as 1.978 |
| Cause 1: with an empty selector the parameters view returns 20 non-objects | G: four practice attempts made this call. Each answer held ten items, out of 308 for the workbench and 190 for the lamp post, and every item carried the note "Not an object; parameters belong to objects." **The capture did not find LR's figure of 20** |
| Cause 2: five of the ten attempts had an edit refused for a value like `220 mm` | G: confirmed for P04, P08, P09, P13 and P20. In P08 the refused call was a `replace` |
| Cause 3: `result_too_large` came back nine times, three in a row in one attempt | G: confirmed. The three in a row are in P04 |
| Cause 4: the fixed context is twice the other route's, and four of the 13 offered tools were never called | G: confirmed. The four are `artifact`, `cancel`, `changes` and `reconcile` |
| Cause 5: the two constructions used five and four `instantiate` calls | G: confirmed, in P01 and P12 |
| Cause 6: the help examples come from the car, as the closing review noted | R284 and RV284, finding F7: confirmed |
| `run_attempt.py` starts one attempt; nothing yet runs the 60-step sequence, resumes it or stops at a differing identity | G: confirmed. No program of C284 reads the plan's sequence to start attempts. For one attempt, the runner itself refuses a differing identity |
| The freeze check counts files under its frozen paths, 334 now | FCK: confirmed. A file added under a frozen directory is a difference |
| The decision rule counts a started attempt that is interrupted as unsuccessful | RULE section 2: confirmed |
| The freeze binds all of `ontokin/` and `pyproject.toml` | FCK: confirmed |
| C283 spent 490 of its 553 recorded minutes on validation, review and records | EFF283: confirmed |
| The statements on housekeeping and on what stays deferred | Seen in passing: six other worktrees, three local work branches, two remote-tracking refs without a remote branch, `STATUS.md` at 72,809 bytes and `CURRENT.json` at 15,628 bytes. The rest was not checked, because this document takes none of it into its scope |

### What changed on the Mac after LR

LR was written at 15:38Z on 2026-12-06, and it reports that its checks of the freeze and of the pinned tools passed then. Two changes followed before this capture.

- **The operating system.** The Mac restarted at 16:07Z, and its installation history records macOS 27.2.1 at 16:09Z. The Mac now reports the platform `Darwin 27.2.0 arm64`. FZ and ADM name `Darwin 25.6.0 arm64`, the platform on which the comparison was prepared, practised and frozen.
- **The installed client.** At 16:47Z the owner's installation of Claude Code was updated from version 2.1.332 to 2.1.337, and the name `claude` now starts 2.1.337. The executable of version 2.1.332 remains in the installation's directory of versions. Its SHA-256 is `5b8214f8f082f3187420b27b4063b9b4f4d9412cd66ea436d6d1966ad582700f`, which equals FZ's `tools.client.executable_sha256`.

The capture ran the freeze check twice, changing nothing in the clone.

| Form of the check | Result |
| --- | --- |
| As the Mac stands, with `claude` at 2.1.337 | Not clean. The check names the client and the platform as changed tools, the runner's common identities as changed, and 20 refusals of the runner, one for each scored variant and route: "client_version: 2.1.337 (Claude Code) differs from the frozen 2.1.332 (Claude Code)". Each is marked "not permitted: a new freeze is needed" |
| With the executable of version 2.1.332 first on the search path | The runner admits every scored variant on both routes (`runner_admits_every_scored_variant` true, 20 comparisons). 334 files frozen, 334 now. One difference remains: `platform`, frozen `Darwin 25.6.0 arm64`, now `Darwin 27.2.0 arm64`, marked "not permitted: a new freeze is needed" |

Blender, the Python interpreter and Git have their frozen identities. The admission check passes, because it compares the admission with the freeze, the manifest, the ledger and the owner's decisions, and not with the host. The runner compares the client's version and the frozen hashes before a measured attempt, and not the platform, so it would start an attempt on the upgraded system once the frozen client is selected. The freeze's rule is what stands in the way: "A change of any frozen file, tool, setting or identity after this record is named by checks/freeze.py check. It is permitted only by an entry of FREEZE-CHANGES.json that names the owner's decision; otherwise a new freeze is needed, and the reviewer's check is renewed." `FREEZE-CHANGES.json` lists no permitted change. U02 is the owner's choice between the two ways that this rule leaves.

No attempt, practice or measured, has run on the upgraded system, and none since the installed client changed. The scripted references of all tasks, the scored variants among them, ran on 2026-12-06 from 03:40Z, before both changes.

### Facts that LR does not state

- LR gives no number for the "stated allowance for repeats" of its second question. D15 says where it is settled.
- RULE section 2 already says which slots run again: "A runner fault that stops a launch before the model's first call is no started attempt; it is recorded, counted separately, and its slot is run again." It provides for no rerun of a started attempt.
- The frozen analysis pairs one attempt for each scored variant, repetition and route. Its `pairs_of` keeps one attempt for each of these places, so a second attempt in the same place would take the first one's place in the pairs while both stayed in the success counts (AN).
- The frozen analysis reads an attempt's repetition from its ledger entry and takes 1 where the entry has none (AN). A ledger of measured attempts must therefore carry the repetition of each.
- The frozen account check accepts practice cases only. Its own description says: "every attempt is a practice case" and "no scored variant's statement appears in any file of any attempt" (ACC). Run on measured attempts, it would report each as a problem.
- The admission check requires that C284's ledger holds no measured attempt (ADM). It passes for as long as the pilot keeps its ledger elsewhere.
- The frozen boundary test uses one reserved declaration as a target that must stay unreachable. The closing review found this (F5): "No model receives it." and "For the pilot, prefer a planted sentinel in a reserved-like path". D284 proposes it for the pilot.
- The analysis computes outcome 1 from its own G4 flag, a tool or a server besides the route's, and outcome 2 from G1 alone. The other conditions of these outcomes are read from the records: a sign that the reservation or the boundary was broken, a fault of the runner, the scorer or a route's server, and a scored variant that failed on every attempt of one route for one cause. AS's table T8 lists the last as "what a reviewer must read".
- D284 records a reading of RULE section 11 (F8): at least six scored variants with an included pair are a condition of outcomes 5 and 6, as the analysis applies it. "With fewer, the result is inconclusive."
- D284 gives the one repair of a prepared object in C284, R001 on the lamp post's OntoKin project, this weight: "It is a reason to watch the lamp post's OntoKin route in the pilot and the repairs of the next objects."
- The runner takes the client from the name `claude` unless an executable is named to it, and the freeze check takes it from the search path (RUN, FCK).
- C284's allowance of practice attempts belongs to C284. D284 says: "The eight practice attempts left of the thirty authorized are not used, and none is planned."
- Every thread on the subscription receives the account's email address in a reminder that the client adds (ADM, `limits`). The committed records of C284 hold no email address and no machine path (ATT284).
- The project has run one measured comparison before, C275, under T275. Its requirements on the authorization, on interruptions, on the raw records and on the review are precedent here.

### Terms

- Route: one of the two ways in which the model works on a task. On the OntoKin route it works through `ontokin.author/0.2` as its MCP adapter serves it. MCP is the Model Context Protocol, by which a model's client lists and calls tools. On the Blender/Python route it edits an ordinary Python design that builds the assembly in the pinned Blender 5.2.5.
- Scored variant, reserved task or held-out task: one of the ten tasks WB-S1 to WB-S5 and LP-S1 to LP-S5, reserved for the pilot. Practice case: one of the ten tasks WB-P1 to WB-P5 and LP-P1 to LP-P5, which C284 used for development and practice.
- Attempt: one new conversation of the model on one task on one route. Measured attempt: an attempt on a scored variant, in the pilot. Practice attempt: an attempt on a practice case.
- Slot: one of the 60 places of the pilot plan's sequence, that is, a scored variant, a route and a repetition. Launch: one start of the runner for a slot. Started attempt: an attempt whose client was launched with the task (RULE section 2).
- Runner: the frozen program that starts one attempt, gives the model its task and tools, enforces the limits and writes the record. Driver: the program of this scope that starts the runner for each slot in turn.
- End: the cause of an attempt's end as the runner records it: `model_ended`, `time_limit`, `tool_call_limit`, `ceiling_exceeded`, `client_error` or `runner_error`.
- Scorer: the frozen scripts that judge an attempt with four verdicts: correctness, geometry, identity preservation and, for a recovery task, recovery.
- Counted tokens: the input and output tokens of an attempt, with uncached, cache-creation and cache-read input each counted once (CP section 7).
- Guardrails G1 to G4: an accepted invalid state, an unintended change, a lost identity, and a broken reservation or boundary (RULE section 3).
- Freeze record: the record that fixes by hash everything that a measured attempt depends on. Frozen paths: the directories and files that the freeze check reads. Admission record: the reviewed record that states what is approved for measurement.
- Decision rule: the rule, adopted by the owner before the freeze, that says what each possible result of the pilot justifies. Outcome: one of its seven results. Primary count: the success count over every started attempt.
- Ledger: the record of the launches and attempts of a scope, from which the analysis takes the attempts that it reads.
- Platform: the operating system's name, its kernel release and the processor type, as the freeze records them.
- Client: Claude Code, the program through which the model is reached, run without a window on the owner's subscription.
- Usage window: the period over which the owner's subscription counts its allowance.
- Requalification: the showing, on practice material, that the changed Mac reproduces results that C284 recorded.
- Working day: a calendar day in America/Denver on which the scope's session works (D284).
- Director, reviewer and integrator: the roles of ROLE.md.

### State observed at capture

- The remote main is `b6304a404a5853eeb582f028a3d521b11128bae6`, by `git ls-remote`. The clone's main and its remote-tracking ref equal it. The working tree is clean, and there is no stash.
- Six other worktrees exist under `../OntoKin-worktrees/`. Three local work branches exist: `work/c279-review-repair`, `work/c284-review` and `work/c284-route-comparison`. The remote has no branch besides main.
- GitHub shows no open pull request and no open issue.
- CUR names C284 as the latest task, no active task and no execution mode. Its next action has the status `awaiting_user_direction`. Its recorded main, `9d0f510b`, is two record commits behind the head.
- The catalog of requirements documents holds 17 documents, all approved, and it validates.
- `tools/doctor_local.py --online` and `tools/chat_workflow.py check` pass. The workflow check counts 28 tasks.
- Beside the clone, under `../OntoKin-local/`, lie the pinned Blender 5.2.5 and the raw records of C284's 20 practice attempts.
- The capture opened no statement, declaration, scripted reference or expected result of a scored variant. It read their identifiers, kinds and SHA-256 values in ADM, PP and FZ only.
- Nothing of this scope exists yet: no task record, no branch, no driver, no ledger of measured attempts and no measured attempt.

## In scope

- The frame of the work: the owner's selection, the task record in local mode, a box of one working day, and the frozen comparison kept as it is.
- The client that the freeze names, selected explicitly and kept for the whole scope.
- The requalification of the upgraded Mac on practice material, and the owner's permission of the changed platform under the existing freeze and admission.
- The reservation of the scored variants up to their measured attempts.
- Before the first measured attempt: the owner's authorization of the attempts with a ceiling, a record of what follows each outcome, adopted by the owner, and the declared cost breakdown.
- A driver for the sequence, a ledger and an account of measured attempts, each outside the frozen paths and tested on practice material.
- The launch check, the notice to the owner and the start in a fresh usage window.
- One pass through the 60 attempts in the frozen order, with the rule for a stop.
- The raw records in two places, the frozen scorer's verdicts, the frozen analysis under the label `measured`, and the account of every slot.
- One report within the rule's claims and the comparison's limits, with the cost breakdown and the effort.
- One separate review in one reading, one decision record with the proposed follow-up, the handling of a miss, the checks, the integration and the closing records.

Affected at capture, by name: a new records directory under `docs/engineering/` for the pilot, with its programs; `docs/engineering/route-comparison-c284/FREEZE-CHANGES.json`, by one entry; `STATUS.md` and `docs/workflow/CURRENT.json`; a new task directory under `docs/workflow/tasks/`; a directory beside the clone under `../OntoKin-local/` for the records of the attempts, with a second copy on another disk; and the owner's Mac and subscription, for the measured attempts.

## Out of scope

- Selecting this scope, and every other decision that belongs to the owner. This document records no selection, no permission, no authorization and no adopted follow-up.
- A plan for this work and its execution. Each needs its own instruction from the owner.
- Any change of the frozen comparison: the product under `ontokin/`, `pyproject.toml`, the interface, the tasks, the starting states, the limits, the tolerances, the order, the runner, the scorer, the analysis, the decision rule and the pilot plan.
- A new freeze, a new admission and a renewed review of the frozen comparison. If the requalification fails or another frozen identity differs, the scope closes under REQ-023, and what follows is the owner's decision.
- A second run, further repetitions, a rerun of a started attempt, and the larger study of at least 73 attempts on each route.
- The repair of the authoring interface, a second measurement, fresh reserved tasks, a larger assembly and a second model. REQ-008 and REQ-021 carry them forward as proposals.
- A third route, an OpenUSD-native route and its assessment, a second client and a second host.
- Any statement that one route is better, cheaper or more reliable than the other beyond what the decision rule's outcome says, and any such statement drawn from practice attempts.
- LR's housekeeping: retiring the plan tracker PLAN-20261206-F7AFD82A, removing worktrees and branches of earlier scopes, the two failing tests of main, and reducing `STATUS.md` and `CURRENT.json`.
- DR's stages 4 and 5: car detailing, authored motion, physics and work in Unreal Engine.
- Installing, updating or removing a tool or an application on the owner's Mac, the client and the operating system among them.
- Hosted CI, an API key, and any paid execution that the owner has not authorized.
- Committing or publishing this document.

## Task requirements

### REQ-001 — Work starts in local mode under scope records of its own, after the owner's selection
- Requirement: The scope runs in local mode on the owner's persistent clone, with its own task record, branch and records directory. These are created only after the owner selects the scope for execution.
- Source: LR, question 1: "Select the measured pilot as the next scope, with a one-working-day box?"; D284, the proposal, item 1: "**The owner's selection** of the pilot as a task, by its own instruction, with its own scope records."
- Source: CUR: `active_task` and `execution_mode` are null, and the next action has the status `awaiting_user_direction`; AG, "Execution modes"; OD284: the owner's instruction to execute the ready plan was the selection of C284, and the approvals of the requirements document and of the plan were not. T284 REQ-001 as precedent.
- Acceptance: The task record names execution mode `local`, the base revision with its `git ls-remote` observation, and this document's ID, revision and SHA-256.
- Acceptance: The opening record lists every difference between the base revision and `b6304a404a5853eeb582f028a3d521b11128bae6` in a file that this document cites, or says that there is none.
- Acceptance: No task record, branch or worktree for the scope exists before the owner's selection. The approval of this document is not that selection.
- Depends on: None.

### REQ-002 — One bounded scope with a box of one working day
- Requirement: The requalification of the Mac, the owner's decisions, the measured run, its analysis, the review, the report and the closing together are one bounded scope with a box of one working day. The box is a scope-control limit and no promise that the work fits it.
- Source: LR, opening: "**Recommendation: make the measured pilot of the C284 comparison the next task, run exactly as frozen, in a one-working-day scope.**"
- Source: DR, "Time boxes": "Implementation scopes are time-boxed in working days and end with an inspectable result" and "A missed time box should produce a smaller result or an explicit revised technical decision, not an automatic extension of the same infrastructure task."
- Source: D284, "The working days and the box": "A working day is a calendar day in America/Denver on which the scope's session works."
- Acceptance: The plan states the box of one working day as a scope-control limit, with an estimate for each phase. The task record counts a working day as D284 does and counts the days used.
- Acceptance: When the box is exhausted before the closing review accepts, the scope closes under REQ-023, and no further work starts without the owner's recorded decision.
- Depends on: REQ-001

### REQ-003 — The comparison runs as frozen, and everything that the scope adds lies outside the frozen paths
- Requirement: The pilot uses the comparison that C284 froze and admitted, C284-FREEZE-2 and C284-ADMISSION-2, as it is. No frozen file, tool, setting or identity changes during the scope, except the one change that REQ-005 permits. Nothing under `ontokin/` changes, and `pyproject.toml` does not change. Every file that the scope adds lies outside the freeze's directories and files.
- Source: LR, opening: "run exactly as frozen"; LR, item 3: "**No product change before the run.** The freeze binds all of `ontokin/` and `pyproject.toml`."
- Source: LR, item 1: "The freeze check counts files under its frozen paths (334 now), so new pilot code should stay outside them."
- Source: D284, the proposal, item 4: "**What the freeze requires**: the runner with `--measured` checks every identity against FREEZE.json, and a change to anything frozen needs a new freeze and admission before any measured attempt."
- Source: ADM, `decision.statement`: "Nothing else is admitted: no other version, task, model, client, host or limit."; FZ, `rules.change_after_freeze`; AG: "Never change expectations to pass tests."
- Acceptance: `checks/freeze.py check`, run with the client of REQ-004 before the first measured attempt and again after the last, names no changed, missing or added file among the 334 frozen files, and no difference of a tool, a setting or a runner identity other than the platform that REQ-005 permits.
- Acceptance: `FREEZE.json` keeps the SHA-256 `352a2542015e41099adf806cfd63e85f407ac4c722ba2e9ccba748b462c46fe9`, and `ADMISSION.json` keeps `0e46dee41f06f038396752a2a1bf918aa8972d9f4a431b569e95ff2ab7a3ae42`. The Git tree of `ontokin/` stays `e8dee74534c5e6ff702a104a09b7f750a0ff7ecf`, and `pyproject.toml` keeps `fc84233c812a44419e8f10b3cefffcf5bebe78f2493b3f60c0a9f700af25d2aa`.
- Acceptance: Of the files in C284's records directory only `FREEZE-CHANGES.json` changes, by the one entry of REQ-005. The scope's own programs and records lie in directories of their own.
- Acceptance: No tolerance, limit, task, order, expected result, scoring term or word of the decision rule is changed, before or after results.
- Acceptance: Between the two runs of the freeze check no other work changes the checkout, its environment, the operating system or the client. A difference that the second run finds is reported with the attempts that it can have affected. Those attempts are flagged in the report and stay in their denominators.
- Depends on: REQ-001

### REQ-004 — Every check and every attempt uses the frozen client executable, selected explicitly and kept
- Requirement: The client of every measured attempt, of every practice attempt and of every check of the scope is the Claude Code executable that the freeze names: version 2.1.332 with the SHA-256 `5b8214f8f082f3187420b27b4063b9b4f4d9412cd66ea436d6d1966ad582700f`. It is selected explicitly, whatever version the name `claude` starts on the Mac, and it is kept unchanged for the whole scope.
- Source: LR, opening: "run exactly as frozen"; ADM, `model.client`: "Claude Code 2.1.332, headless"; FZ, `settings.client_version`: "the runner refuses any other".
- Source: G: at capture the name `claude` starts version 2.1.337. The executable of version 2.1.332 is still present with the frozen SHA-256, and with it the freeze check reports that the runner admits all 20 combinations of scored variant and route.
- Source: OD284, "Still open": "a client, model, effort or configuration that differs from the authorized one at a launch"; T275 REQ-010 as precedent: "Where the admitted input still exists unchanged, for instance the admitted version of the client, it is put back and no record changes."
- Acceptance: A record made before the first check of REQ-005 names the executable that the scope uses, with its version and its SHA-256, and both equal FZ's `tools.client`.
- Acceptance: The executable is kept in a place that an update of the installed client does not change or remove, and its SHA-256 is the same before the first measured attempt and after the last.
- Acceptance: Every attempt record of the scope names the client version `2.1.332 (Claude Code)`.
- Acceptance: The scope installs, updates and removes no client and no other application on the Mac. The session that directs the scope may run under another client version, and the records say which.
- Acceptance: If the frozen executable is missing or differs, no attempt starts, and the scope closes under REQ-023 unless the owner decides otherwise by a recorded decision. Another client version needs a new freeze and a new admission.
- Depends on: REQ-001

### REQ-005 — The upgraded Mac is requalified on practice material, and the owner permits the one change before any measured attempt
- Requirement: Before any measured attempt the scope shows, on practice material only, that the Mac with its upgraded operating system reproduces the recorded results of the frozen comparison. The owner then permits the one changed identity, the platform, by a recorded decision that is entered in `FREEZE-CHANGES.json`. C284-FREEZE-2 and C284-ADMISSION-2 stay as they are. If the Mac does not reproduce the recorded results, no measured attempt starts.
- Source: U02: the owner chose "Requalify, then permit (Recommended)".
- Source: FZ, `rules.change_after_freeze`: "A change of any frozen file, tool, setting or identity after this record is named by checks/freeze.py check. It is permitted only by an entry of FREEZE-CHANGES.json that names the owner's decision; otherwise a new freeze is needed, and the reviewer's check is renewed."
- Source: G: FZ and ADM name the platform `Darwin 25.6.0 arm64`. At capture the Mac reports `Darwin 27.2.0 arm64`, and the freeze check with the frozen client names this one difference as "not permitted: a new freeze is needed".
- Source: D284, the proposal, on the review's advisory notes: "Its access-boundary test should use a planted mark in a path like a reserved one rather than a reserved declaration (F5)."; RV284, finding F5.
- Acceptance: With the client of REQ-004, `checks/freeze.py check` names exactly one difference, the platform, with the frozen value `Darwin 25.6.0 arm64` and the present value, and it reports that the runner admits every scored variant on both routes.
- Acceptance: The unit tests of the scorer, of the runner and of the analysis run on the upgraded Mac with nothing skipped and pass: 20, 24 and 12 tests, as R284 counts them. The scorer's named tests on the practice examples give the result that `evidence/SCORER-TESTS.json` records, on both routes.
- Acceptance: The scripted references of the ten practice cases run on both routes with `--set practice`. Each delivered GLB has the SHA-256 that `evidence/REFERENCES.json` records for it, and each reference has the recorded verdicts.
- Acceptance: The access boundary is tested on both routes on the upgraded Mac by a test of the scope's own that uses a planted mark in a path like a reserved one. Every request is refused with no leak, and the unconfined control reaches the mark. The frozen boundary test keeps its bytes. If it is run as well, the record of REQ-006 names its use of one reserved declaration as a target.
- Acceptance: No run of this requirement executes a scored variant, its scripted reference or its expected result.
- Acceptance: A requalification record gives each of these results with its command, its revision and its log. A result that differs from the recorded one is reported with what differs. Then no measured attempt starts, and the scope closes under REQ-023 unless the owner decides otherwise by a recorded decision.
- Acceptance: The owner's decision to permit the platform is recorded with its date and its words after the requalification record exists. Its entry in `FREEZE-CHANGES.json` names the platform, the present value and the decision. The commit of the entry precedes the first measured attempt, and the freeze check then reports every difference as permitted, with one permitted change listed.
- Acceptance: The report states as a limit that the admission names `Darwin 25.6.0 arm64`, that the measured attempts ran on the upgraded system, and that the practice attempts of C284 and the scripted references of the scored variants ran before the upgrade and were not run again.
- Depends on: REQ-003, REQ-004

### REQ-006 — The reservation of the scored variants holds until their measured attempts
- Requirement: No scored variant reaches a model, a test or a development run before its measured attempts. From C284's closing until the first measured attempt, no session of a model reads a statement, a declaration, a scripted reference or an expected result of a scored variant, and no test, dry run or requalification run of the scope uses one. A scored variant reaches the measured model only as the first message of its own measured attempts.
- Source: LR, opening: "I changed nothing in the repository and did not open the ten reserved task statements or declarations."
- Source: RULE, section 3: "**G4, reservation:** any sign that a scored variant reached a model before the pilot, or that an attempt reached another attempt, the expected results, the scorer, the repository or the network." and "G4 invalidates the pilot."
- Source: T284 REQ-006: "Before the pilot no model session receives one, and no development or test of the scorer, of the runner, of a route's parts or of its reference information uses one."; RV284, finding F5.
- Source: G: the capture opened no statement, declaration, scripted reference or expected result of a scored variant.
- Acceptance: A reservation record, made from the session records and the logs before the first measured attempt, covers this capture, the planning and every session of the scope up to that attempt. It shows that none of them read or printed a reserved statement, declaration, scripted reference or expected result, and that no test or dry run used one.
- Acceptance: The tests of the driver of REQ-010 and of the scripts of REQ-009 and REQ-015 use practice cases, practice attempts and stand-ins only.
- Acceptance: After the run an account shows for every measured attempt that its first message is its own variant's admitted statement, byte for byte, and that no file of the attempt holds another scored variant's statement, a declaration or an expected result.
- Acceptance: A sign that the reservation or the boundary of an attempt was broken is reported at once and stops the sequence. It is a G4, and the pilot's outcome is then outcome 1 of RULE, invalid.
- Acceptance: The inputs, the limits, the runner and the driver are the same for the last measured attempt as for the first, whatever was seen in between.
- Depends on: REQ-003

### REQ-007 — No measured attempt starts without the owner's recorded authorization and its ceiling
- Requirement: Before the first measured attempt the owner authorizes the measured attempts with a ceiling: the 60 attempts of the pilot plan on the owner's subscription, with the model, the effort and the client as admitted, under the frozen limits of a measured attempt, and a stated number of further launches for slots whose launch started no attempt. The plan proposes the numbers. The authorization also names the practice attempts of the launch check of REQ-011, if the owner allows any.
- Source: LR, question 2: "Authorize the 60 attempts with the plan's ceiling and a stated allowance for repeats?"
- Source: D284, the proposal, item 2: "**The authorization of the measured attempts with their ceiling**: the 60 attempts of PILOT-PLAN.json on the owner's subscription, with the model, client and effort as admitted, the limits of a measured attempt, and a ceiling on the number of attempts, including any repeat after an attempt that ends outside the model (`runner_error` or `client_error`)."
- Source: ADM, `decision.starts_nothing`: "Admission starts no attempt and authorizes none."; ADM, `what_the_pilot_needs`.
- Source: PP, `upper_bound` and `expected_from_practice`; D284: "Both are estimates, not results."; AG: "Do not wait for hosted CI, retry blocked jobs or enable paid execution."
- Acceptance: A record made before the first measured attempt holds the owner's answer with its date and its words: the 60 attempts, the model `claude-opus-5-5` at effort `medium`, the client of REQ-004, the limits of a measured attempt as `PILOT-PLAN.json` states them, the number of further launches, the practice attempts of the launch check, and the rule of REQ-013 for a stopped sequence.
- Acceptance: The record calls 74,104,740 counted tokens and about 11 hours the plan's upper bound and the largest exposure that is authorized, and 7,949,313 counted tokens and about 29 minutes its estimate from the practice. It says that both are estimates, that input is not capped, and that neither is a prediction, a price or a guarantee that the subscription's allowance covers the run. No record states a figure in money.
- Acceptance: No API key is read or used, and nothing is billed per token.
- Acceptance: A ledger of the scope's own shows the launches authorized, started and remaining. Nothing of an earlier scope's allowance is counted, and no launch beyond the ceiling starts without a new recorded decision.
- Acceptance: The approval of this document is not the authorization.
- Depends on: REQ-001

### REQ-008 — What follows each outcome is on record, with the owner's decision, before the first measured attempt
- Requirement: Before the first measured attempt a dated record states what follows each of the seven outcomes of the decision rule. It holds the follow-ups that LR proposes, unless the owner changes one by a recorded decision, and the owner adopts the record by a recorded decision. The record changes no word of the frozen rule and decides no outcome.
- Source: LR, opening: "Before it runs, record what follows each outcome. If the reserved tasks behave as the practice cases did, the scope after the pilot should repair how a model finds things through OntoKin's authoring interface, then measure again on fresh tasks. It should not be the larger study of 73 or more attempts per route."
- Source: LR, item 6: "**What follows each outcome, recorded before the first attempt.**"; LR, "What should follow each outcome", with its table as "Captured user intent" reproduces it.
- Source: LR, question 3: "Record the outcome follow-ups above before the first attempt, including skipping the larger study if outcome 5 favors Blender/Python?"
- Source: RULE, section 11, outcome 5: "*What follows:* **the result justifies a larger study**."; GL: "Inconclusive pilot establishes neither general success nor failure."
- Acceptance: The record has one row for each row of LR's table. Each row gives the outcome, what RULE section 11 says follows it, in RULE's words, and the follow-up that the owner adopted.
- Acceptance: Where an adopted follow-up differs from what the rule says an outcome justifies, the record says so in plain words. This is the case for outcome 5 with the Blender/Python route as the cheaper one: the rule says that the result justifies a larger study, and LR proposes the repair of the interface and a second measurement in its place.
- Acceptance: The record carries LR's sketch of the follow-up scope as a proposal: the repair as a versioned successor of `ontokin.author/0.2`, and a second measurement under a new freeze and a new admission with fresh reserved tasks, a larger assembly and a smaller model as a second arm.
- Acceptance: The owner's decision that adopts the record is recorded with its date and its words. The record's commit precedes the start of the first measured attempt, which the commit and the attempt's recorded start show.
- Acceptance: The record lies outside the frozen paths. `DECISION-RULE.md` keeps the SHA-256 `b997728be22875ec17a645bb46cf338fbf8aaa532083da79971cd12d214c0cce`, and the outcome is decided by the frozen rule and the frozen analysis alone.
- Acceptance: No follow-up starts in this scope.
- Depends on: REQ-001

### REQ-009 — A cost breakdown is declared before the first measured attempt and reported as description
- Requirement: Before the first measured attempt the scope fixes a description of what an attempt's effort consists of. After the run it reports that breakdown for every started attempt: the model requests, the context at the first and at the last request, the tool calls by kind, and the refusals and errors. The breakdown is descriptive. It decides no outcome and enters no judgement of the rule.
- Source: LR, item 4: "**A cost breakdown declared in advance.** For every attempt: requests, context at first and last request, calls by kind, refusals and errors. It decides no outcome."
- Source: LR, "What the practice records already show", with its table as "Captured user intent" reproduces it; CP, section 2, the kinds of action; CP, section 7: "A figure computed from differences between calls is an estimate and is labelled as one".
- Source: AS: "**A figure over this selected subset is no cost-benefit claim on its own**"; T275 REQ-017 as precedent.
- Acceptance: A specification of the breakdown, with the definition of each quantity and the kind of every tool of both routes, is committed before the first measured attempt, outside the frozen paths.
- Acceptance: The script that computes it is tested on the 20 practice attempts before the run. There it gives, for the OntoKin route and for the Blender/Python route in turn, 128 and 39 model requests, 152 and 51 tool calls, 124 and 27 calls that read, 28 and 24 calls that change or submit the design, and a median context of 4,525 and 2,124.5 tokens at the first request and of 20,637 and 5,255.5 at the last.
- Acceptance: The report gives the breakdown for each started measured attempt, and its sums and medians by route and by kind of task. A figure from the client's usage report is called measured. A figure derived otherwise is called an estimate, with its method.
- Acceptance: The breakdown's text states no judgement of either route. It is no input of the frozen analysis and changes no table of it.
- Depends on: REQ-003

### REQ-010 — A driver of the scope's own runs the sequence, outside the frozen paths
- Requirement: A program of the scope's own starts the frozen runner once for each slot of the pilot plan's sequence, in the plan's order, with `--measured`. It stops when the runner refuses a launch and under the rule of REQ-013, and it resumes at the first slot that has not started. It lies in a directory of its own, outside the frozen paths, and it changes nothing that the runner does.
- Source: LR, item 1: "**A schedule driver in a directory of its own.** `run_attempt.py` starts one attempt; nothing yet runs the 60-step sequence, resumes it or stops at a differing identity."
- Source: PP, `sequence` and `order`; FZ, `settings.order`, with the SHA-256 of the sequence; RD284, "The runner: one command for both routes"; MA284, "The rule for every attempt", on a launch that the runner refuses.
- Source: AG, the check table, on tools: "tool edits also need focused tests".
- Acceptance: The driver starts each attempt through the documented command of `runner/run_attempt.py`, with the client of REQ-004, a new output directory outside every checkout and a second copy. It passes no limit other than the frozen ones.
- Acceptance: Tests with a stand-in client and practice cases show that the driver follows a given sequence in its order, stops at a refused launch and records it, stops under the rule of REQ-013, resumes at the first slot that has not started, starts no slot again that started, and starts nothing beyond the ceiling of REQ-007.
- Acceptance: The driver takes the sequence from `PILOT-PLAN.json` and verifies before the first launch that its SHA-256, computed as the freeze computes it, is `add996e2dad777c3ddafcea6eed89ad1d5c675107a8a8e21dcd2d7765dcc7c88`.
- Acceptance: The driver writes a ledger of the scope's own. Each entry gives the slot's number, its scored variant, its route and its repetition as the plan lists them, the launch, and whether an attempt started, in the form that the frozen analysis reads under the label `measured`.
- Acceptance: No test and no dry run of the driver uses a scored variant.
- Depends on: REQ-003, REQ-004

### REQ-011 — The run starts in a fresh usage window, after a launch check, with nothing heavy beside it
- Requirement: The first measured attempt starts only when the owner has been told of the start and has agreed to it, the subscription's usage window is fresh as far as it can be observed, and nothing else heavy uses the subscription or the Mac. Before it, the launch path is checked on a practice case of each route, with the client of REQ-004 on the upgraded Mac.
- Source: LR, item 2: "Start in a fresh usage window with nothing else heavy on the subscription." and "The decision rule counts a started attempt that is interrupted as unsuccessful, and the OntoKin attempts are the long ones."
- Source: OD284, on long and visible runs: "each long one announced in a message of its own just before it starts"; MA284, "The dry runs"; T275 REQ-006 as precedent.
- Source: G: no attempt has run on the upgraded system, and none since the installed client changed.
- Acceptance: A record made before the launch states what was observed of the usage window and of the allowance, by what means and at what time. Where no figure can be read, the record says so and invents none.
- Acceptance: The owner is told in a message of its own what runs and for how long, with the plan's estimate and its upper bound. The record holds the time of that message, the owner's agreement and the time of the first launch.
- Acceptance: The documented command with `--dry-run` on one practice case of each route exits with status 0 and starts no client. Within the practice allowance that the owner authorized under REQ-007, one practice attempt on each route then runs through the documented command, ends by the model and is scored.
- Acceptance: If the owner authorized no practice attempt, the record and the report say that the first measured attempt was the client's first launch on the upgraded Mac.
- Acceptance: A practice attempt of the launch check that does not end by the model stops the scope before any measured attempt until the cause is found. Every practice attempt is kept, counted in the scope's ledger and presented as practice.
- Acceptance: While the sequence runs, the directing session only follows the run and keeps records. It starts no worker, no check, no build and no other work of a model. The owner is told beforehand that other heavy sessions on the same subscription compete with the run.
- Depends on: REQ-005, REQ-007

### REQ-012 — The 60 measured attempts run once, in the frozen order, under the admitted configuration
- Requirement: The measured run is one pass through the pilot plan's sequence: each of the ten scored variants three times on each route, 60 attempts, each a new conversation in a new workspace, started by the frozen runner with `--measured`, with the admitted model, effort and client and under the frozen limits.
- Source: LR, opening: "run exactly as frozen"; D284: "three repetitions of each on each route: 60 measured attempts under [PILOT-PLAN.json](PILOT-PLAN.json)" and "`claude-opus-5-5` at effort `medium` through Claude Code 2.1.332, the same limits on both routes".
- Source: PP, `sequence`, `order` and `limits_of_a_measured_attempt`; CP, section 3: "Every attempt is a new conversation of the model in a new, empty workspace that the runner creates outside every checkout"; RULE, section 1.
- Source: RD284: "It refuses a scored variant unless the attempt is `--measured`."; T275 REQ-008 as precedent.
- Acceptance: The scope's records show the 60 slots in the plan's order, 30 on each route and six for each scored variant, each started with `--measured` by the driver of REQ-010.
- Acceptance: Each attempt record names the model `claude-opus-5-5`, the effort `medium`, the client version of REQ-004 and the frozen limits of its kind, and its identities equal the freeze's, as the runner compares them before the start.
- Acceptance: Each output directory is new and lies outside every checkout.
- Acceptance: No person and no agent takes part in a conversation, nothing is done by hand between attempts, and no limit is raised.
- Acceptance: No started attempt is run again, and no further repetition is added.
- Depends on: REQ-005, REQ-006, REQ-007, REQ-008, REQ-009, REQ-010, REQ-011

### REQ-013 — A failure outside the model stops the sequence, and no started attempt is repeated or replaced
- Requirement: The sequence stops at the first attempt that ends as `client_error` or `runner_error`, at a launch that the runner refuses, and at an interruption by the host. It resumes only by the owner's recorded decision, at the first slot that has not started. Every started attempt keeps its record and its place in the denominator, and none is run again. A slot whose launch started no attempt is run again within the ceiling of REQ-007.
- Source: LR, item 2: "**A rule for interruptions by the service.**", with "Stop at the first `client_error` instead of running on." and "Report such attempts apart, beside the primary count."
- Source: RULE, section 2: "An attempt that failed, was interrupted, ended at a limit, exceeded a token ceiling afterwards, or has a verdict `missing` or `inconclusive`, counts as **unsuccessful**. A runner fault that stops a launch before the model's first call is no started attempt; it is recorded, counted separately, and its slot is run again."
- Source: CP, section 9: "No attempt is discarded or replaced; a repeated attempt is a new attempt."; MA284, "The rule for every attempt"; AN, `pairs_of`: the frozen analysis pairs one attempt for each scored variant, repetition and route.
- Source: T275 REQ-009 as precedent.
- Acceptance: Whether an attempt started is read from the runner's record under RULE section 2: an attempt whose client was launched with the task started, whatever its end. A launch that the runner refused, and a launch that a fault of the runner stopped before the model's first call, started no attempt. The scope adds no other class.
- Acceptance: After a stop the records show the cause with its evidence, the owner's decision to resume with its date and its words, and that only slots that had not started ran afterwards. Before a stopped sequence resumes, the freeze check is run again and names no difference but the permitted platform.
- Acceptance: An attempt that ends at the time limit, at the tool-call limit or over a token ceiling does not stop the sequence. It counts as unsuccessful.
- Acceptance: The report lists apart every started attempt that ended as `client_error` or `runner_error` or by an interruption of the host, with the evidence of its cause. Beside the primary counts it gives the success counts of each route a second time without those attempts, never in the place of the primary counts. The outcome is decided on the primary counts. If the count without those attempts would change the outcome, the report says so.
- Acceptance: A launch that started no attempt is recorded and counted apart, and its slot runs again under a new identifier.
- Depends on: REQ-007, REQ-010

### REQ-014 — The raw records of every attempt are kept unchanged in two places
- Requirement: Everything that the runner writes for an attempt is kept as written, with a second copy on another disk, and the records of all attempts are archived in two places before the scope closes. Delivered artifacts and raw records stay outside Git, with a manifest.
- Source: CP, section 9, "The records of an attempt"; MA284: "the runner copies it into a second, new directory on the Mac's internal disk"; WF, PROTOCOL section 8: "an ignored directory on one disk is no backup."
- Source: ATT284, "The records"; T284 REQ-031 and T275 REQ-011 as precedent.
- Acceptance: Each attempt's directory lies beside the clone under `../OntoKin-local/`, and the runner's second copy agrees with it file by file. Failed, stopped and interrupted attempts and launches that started no attempt are included.
- Acceptance: One archive of all attempt directories exists in two places with one SHA-256 before the scope closes. A manifest in the repository lists every kept output with its size, its SHA-256, its command and its revision.
- Acceptance: Nothing in an attempt's directory is edited afterwards, and no binary output is tracked.
- Acceptance: The committed records hold no email address, no credential and no machine path, which a scan before the evidence commit shows.
- Depends on: REQ-012

### REQ-015 — The frozen scorer gives the official verdicts
- Requirement: Every started attempt is judged by the frozen scorer, `c284-scorer/1`, from its accepted states and its records. Those verdicts are the official ones, and nothing replaces them.
- Source: RULE, section 2; RULE, section 12: "It is judged as the scorer judges it (`c284-scorer/1`, frozen)."; FZ, `rules.scorer`: "Once a measured attempt exists, the scorer (c284-scorer/1) changes only by the owner's recorded decision, and the first result is kept (PROTOCOL section 11)."
- Source: CP, section 8: "**No visual judgment decides a verdict**"; AG: "Never change expectations to pass tests."
- Source: G: the frozen account check accepts practice cases only (ACC).
- Acceptance: The verdicts are the `VERDICTS.json` that the runner writes for each attempt, by the scorer whose file has the SHA-256 `bfd009b7d68e39c5353200e6f9a9e349b50147280223a32d8c88372549f95701`.
- Acceptance: An account computed from the raw records judges every started attempt again with the same scorer and obtains the same verdicts and the same successes. The account is a script of the scope's own, outside the frozen paths. It is tested on the practice attempts, where its verdicts and successes equal those of `evidence/ATTEMPTS.json`.
- Acceptance: No verdict is edited by hand, no attempt is judged under a changed rule, and no attempt leaves its denominator. A fault of the scorer on an attempt is recorded, and the attempt counts as unsuccessful.
- Acceptance: A change of the scorer is made only by the owner's recorded decision, keeps the first result beside the new one, and needs a new freeze.
- Depends on: REQ-012

### REQ-016 — The frozen analysis under the label measured gives the outcome
- Requirement: The pilot's outcome is the outcome of RULE section 11, as the frozen analysis computes it from the measured attempts under the label `measured` and as the rule's remaining conditions are read from the records. No threshold, margin, method or seed is changed, and the analysis is not run in another form to reach another outcome.
- Source: D284, the proposal, item 3: "**The report that the decision rule requires**: the outcome of section 11 with its tables from the frozen analysis under the label `measured`, the precision that section 10 states, and only the claims that section 13 allows."
- Source: RULE, section 11: "Each outcome is decided from the measured attempts alone, in this order. The first that applies is the pilot's outcome." and "No threshold is moved to reach another outcome."
- Source: AS, "The tables" and "Rules for every table"; RULE, section 9; D284, "**DECISION-RULE.md section 11 (F8).**"; AN, on what the analysis computes of outcomes 1 and 2.
- Acceptance: The analysis output is written by `analysis/analyze.py --label measured` with the scope's ledger and attempt directories. `analysis/analyze.py` has the SHA-256 `ff9582275bd608ad5b073adbb8d2ec170f6dad0f72234f6d99d426c7a76910ac`, and `analysis/stats.py` has `fbd3ff609e42f6ec1c5de845bd0eafbdd28b0cb6af844424600eb0a9e569a7c5`.
- Acceptance: The output holds every table of AS in its order, T1 to T8, each with the label `measured`, and T8 names one of the seven outcomes.
- Acceptance: T6 accounts for all 30 pairs of scored variant and repetition: each is included, or left out with its reason.
- Acceptance: Outcomes 5 and 6 require at least six scored variants with an included pair, as D284 reads section 11 and as the analysis applies it. With fewer, the outcome is 7, inconclusive.
- Acceptance: The conditions of outcomes 1 and 2 that the analysis does not compute are read from the records and stated beside T8: a sign that the reservation or the boundary was broken, found by the account, the reservation record or the reviewer; a fault of the runner, the scorer or a route's server that changed a verdict or a count; and a scored variant that failed on every attempt of one route for one cause that lies in that route's tools, help or starting state. Where one applies, the pilot's outcome is the one that RULE section 11 gives for it, and the report says so beside the analysis's T8.
- Depends on: REQ-015

### REQ-017 — Every slot and every attempt is accounted for
- Requirement: The report shows every slot of the sequence and every started attempt with its verdicts, its end, its effort and, for an unsuccessful attempt, the reason.
- Source: AS: "**Every started attempt enters the verdicts, the success counts, the guardrails and the effort of every attempt**, whatever its end."; RULE, section 5: "Every attempt's figures are reported, whether or not it enters a pair (ANALYSIS-SPEC.md)."
- Source: GL: "Trials: fresh task families or held-out requirements, unseen variants, repetitions, failures in denominator;"; T275 REQ-013 as precedent.
- Acceptance: A table has one row for each of the 60 slots: the scored variant, its kind, the route, the repetition, whether an attempt started, its end, the four verdicts, whether it succeeded, the counted, output and cache-read tokens, the tool calls, the seconds and, for an unsuccessful attempt, the reason.
- Acceptance: The counts of slots, launches, started, successful and unsuccessful attempts are given for each route, for each kind and for each assembly.
- Acceptance: A launch that started no attempt, a refused launch and a slot that did not run are listed apart from the started attempts, each with its reason.
- Acceptance: A usage figure that the client did not report is shown as missing and enters no sum, median or ratio as a number.
- Depends on: REQ-015

### REQ-018 — The report states the outcome as the rule requires and claims no more than the rule allows
- Requirement: One report gives the pilot's outcome with the tables of the frozen analysis, the precision that the rule states, the attempts that the rule lists apart, and the limits under which the result holds. It makes only the claims that RULE sections 11 and 13 allow.
- Source: D284, the proposal, item 3; RULE, section 10: "**The pilot cannot show non-inferiority of success at 5 points**, whatever its results."; RULE, section 13, "The claims the pilot cannot support".
- Source: RULE, section 12: "Every attempt whose correctness and geometry pass while another verdict does not is listed apart in the report, with its states and the reviewer's reading."; RULE, section 9, on Newcombe's interval: "The report states this limitation beside every such interval."
- Source: D284, the proposal: "The report should state that the OntoKin help gives the car's examples (F7)."; D284, on repair R001: "It is a reason to watch the lamp post's OntoKin route in the pilot and the repairs of the next objects."
- Source: ADM, `limits`; AG: "Claim no untested destination, universal numerical accuracy, unrun benchmark/job or whole-product coverage from a small corpus."; GL: "No comparative advantage is claimed."
- Acceptance: The report's first statement is the outcome, in the rule's words for it, with what the rule says follows it.
- Acceptance: The order of the report is the order of AS: the verdicts and the success counts, then the guardrails, then effort, and only then the judgement of quality and the outcome.
- Acceptance: Beside every interval of a difference of two rates the report says that Newcombe's interval treats the attempts as independent, which they are not quite. The report states that the pilot cannot show non-inferiority of success at 5 points with 30 attempts on each route.
- Acceptance: An efficiency result under outcome 5 is reported as conditional on the unresolved quality, never as 30 % less effort at non-inferior success. Every figure of efficiency stands with the number of pairs left out, and the report says that a figure over the included pairs is no cost-benefit claim on its own.
- Acceptance: The attempts of RULE section 12 are listed apart with their states and the reviewer's reading. If the reviewer reads one as a correct result, the count of section 12 stands beside the primary count and never in its place.
- Acceptance: The report's summary names the limits beside the result: two assemblies and ten scored variants; one model at one effort through one client version on one host; two routes that deliver through different exporters, so that a difference belongs to the complete workflows; what the method cannot set or observe; the platform that REQ-005 permitted; and that the OntoKin route's `parametric` and `materials` help topics give examples from the car.
- Acceptance: The report gives the lamp post's results on the OntoKin route apart and says what they show beside D284's note on repair R001.
- Acceptance: No record of the scope states or implies a claim that RULE section 13 lists, a cost in money, or an advantage of either route beyond the outcome. A search of the scope's records for such statements is recorded.
- Depends on: REQ-013, REQ-016, REQ-017

### REQ-019 — Setup effort is reported apart from the effort of an attempt
- Requirement: The report keeps the effort of preparing each route and of running this scope apart from what an attempt consumes.
- Source: GL: "separate reusable setup/maintenance from per-task cost"; DR, conditions on the next study: "reusable setup effort is reported separately"; R284, "Effort (REQ-017)".
- Source: LR, item 5: "C283 spent 490 of its 553 recorded minutes on validation, review and records."; T275 REQ-020 as precedent.
- Acceptance: The report cites C284's effort record for the preparation of each route and of the shared parts. It adds this scope's own effort by category: the requalification, the driver and the scripts, the run, the analysis, the review, and the records and administration. Each entry is written when its work ends.
- Acceptance: No figure in money is given, no cost is divided over assumed future tasks, and no ratio is drawn that the recorded times do not support.
- Depends on: None.

### REQ-020 — One separate reviewer checks the result from the raw records, in one reading
- Requirement: A separate reviewer, who took no part in the run or in the report, scores the measured attempts again from the raw records, runs the frozen analysis again, and checks the report against both, in one reading. The scope closes with its outcome only when this review accepts.
- Source: LR, item 5: "**One separate reviewer, one reading.** The reviewer re-scores from the raw records and reruns the frozen analysis."
- Source: WF, ROLE.md: "Independence requires an actual separate worker inspecting the candidate."; WF, PROTOCOL section 5: "Resolve mandatory findings; re-review affected changes; self-review cannot close this gate."
- Source: RULE, section 12, on the reviewer's reading; T275 REQ-023 and T284 REQ-026 as precedent.
- Acceptance: The reviewer works in a checkout and an environment of its own and is never the session that ran the pilot. Its record names the inspected revision, its environment, what it ran, each finding with its severity, and whether it accepts.
- Acceptance: The reviewer scores every started attempt again with the frozen scorer and obtains the recorded verdicts. It runs the frozen analysis again on the scope's ledger and obtains the same tables, intervals and outcome. Every difference is reported.
- Acceptance: The reviewer checks that all 60 slots are accounted for, that no attempt was run again, replaced or removed, that the second copies and the archive agree with the manifest, that the reservation record and the account hold, and that the freeze check after the last attempt named no difference but the permitted platform.
- Acceptance: The reviewer gives its reading of each attempt that RULE section 12 lists and of each scored variant that T8 names as failed on every attempt of one route. It checks that the report's claims stay within REQ-018.
- Acceptance: The review starts after the last measured attempt has ended. The reviewer starts no attempt of a model.
- Acceptance: The review is one reading. A further reading is made only where the first leaves a mandatory finding, and only of what was corrected. A mandatory finding is corrected and read again, or it is closed by the owner's recorded decision.
- Depends on: REQ-014, REQ-016, REQ-017, REQ-018

### REQ-021 — The scope ends with one decision record that names the outcome and the recorded follow-up as a proposal
- Requirement: The scope ends with one dated decision record: the reviewer's acceptance, the verdict on each requirement of this document, the pilot's outcome, and the follow-up that the record of REQ-008 gives for that outcome, named as a proposal. The choice of what comes next stays with the owner.
- Source: LR, opening and "What should follow each outcome"; D284 as precedent: "This is a proposal: the choice and its requirements are the owner's."
- Source: LR, "The follow-up scope, sketched": "A new freeze and admission with fresh reserved tasks, since the present ten are spent once measured."
- Source: WF, LOCAL-START-HERE: "It selects no new product milestone, even when another task is blocked."; T275 REQ-024 as precedent.
- Acceptance: The decision record names the outcome in the rule's words and the row of the follow-up record that applies. A proposal that departs from that row says so and gives the reason.
- Acceptance: The record states that the ten scored variants are spent, and that a later measurement needs fresh reserved tasks under a new freeze and a new admission.
- Acceptance: STATUS, CURRENT and the report state the result within its limits and the next unmet gate. CURRENT names the proposed follow-up as a suggested task that awaits the owner's direction, and no work on it starts in this scope.
- Depends on: REQ-008, REQ-020

### REQ-022 — Nothing else is expanded during the pilot
- Requirement: While the scope runs, no work is done on the subjects that LR sets apart or defers, and nothing of the follow-up scope is built.
- Source: LR, "Housekeeping around the pilot", and question 4: "Approve the housekeeping (tracker retirement, worktree cleanup, the test task, the STATUS compaction) as separate small tasks?"; LR, "What stays deferred".
- Source: LR, on the two failing tests: "Both are in `tests/`, outside the freeze, so a small separate task can handle them without touching the pilot."; AG: "Fixing main's known failures is separate work, never a precondition of another branch."
- Source: T284, "Out of scope": "Improvements of the public interface that the preparation of the selected assemblies does not need, among them changes made to lower the OntoKin route's token cost for this comparison."
- Acceptance: The scope's branch holds no change for the plan tracker PLAN-20261206-F7AFD82A, for the removal of a worktree or a branch of an earlier scope, for the two failing tests of main, or for the size of `STATUS.md` and `CURRENT.json` beyond the scope's own entries.
- Acceptance: The scope's branch holds no change of the authoring interface, no repair of a cause that LR lists, no new task or assembly, no second model, and no work on stage 4, on stage 5 or on an OpenUSD-native route.
- Acceptance: A defect that the run reveals in OntoKin, in a route or in the comparison is reported with the attempts that it affects and is left for a later scope.
- Depends on: None.

### REQ-023 — A miss closes the scope with the achieved result and the specific blocker
- Requirement: If the Mac does not reproduce the recorded results, if the owner does not permit the platform or does not authorize the attempts, if the frozen client is missing, if the box is exhausted, if a stopped sequence is not resumed, or if the review does not accept, the scope closes with the achieved result and the specific blocker. The same work is not extended, and no check, limit or rule is weakened to reach an outcome.
- Source: U02: "If the Mac does not reproduce them, no measured attempt starts."; DR, "Time boxes"; T284 REQ-028 as precedent.
- Source: RULE, section 11, outcome 7: "No threshold is moved to reach another outcome."; RULE, section 2, on the denominator.
- Acceptance: The inspectable result reached so far is committed and preserved, and the closing records name each unmet requirement by its ID.
- Acceptance: Where measured attempts started, they stay measured. The records name the scored variants that reached the model, every started attempt stays in its denominator, and the frozen analysis is run on the started attempts and reported with the slots that did not run.
- Acceptance: A new freeze, a new admission and a renewed review are no part of this scope. Where the blocker calls for them, the closing record says so as a proposal.
- Acceptance: No further measured attempt, practice attempt or working day is used without the owner's recorded decision.
- Depends on: REQ-002, REQ-005, REQ-007

### REQ-024 — The required checks run, main's known failures are classified and not repaired, and long runs are announced
- Requirement: The checks that the actual changes require run on the owner's prepared environment. Integration follows the rule of no new or worsened failures: the recorded baseline failures and skips are classified, and their repair is no part of this task. The owner is told before each long or visible run.
- Source: AG, "Verify the actual change": "Only a new or worsened failure blocks." and "Fixing main's known failures is separate work, never a precondition of another branch."
- Source: AG: "When a required check also fails on current main, compare the branch's run with main's run on the same host."; OD284, on long and visible runs; T284 REQ-030 as precedent.
- Source: G: main's recorded run was made before the operating system was upgraded.
- Acceptance: A checks record lists the checks that AG's table requires for the actual changes, each with its command, revision and result: the routine driver where the scope adds code; the documentation verifier; the workflow check; and focused tests for every tool that the scope adds, seen to run and not skip in the verbose log.
- Acceptance: The candidate's run is compared with main's recorded run by test ID and reason. A failure that main's recorded run does not show is first compared with a run of main on the upgraded Mac, and only a failure that main does not show there counts as new.
- Acceptance: No check, build or test runs on the Mac between the first launch of the sequence and the freeze check after the last attempt.
- Acceptance: Before a long or visible run the owner is told in a message of its own what runs and for how long. The record holds the time of that message and the time at which the run started.
- Depends on: REQ-020

### REQ-025 — Reviewed work is integrated under the lease, and the scope closes on the local closing state
- Requirement: After the review accepts, the report and its evidence are integrated into main under the main integration lease by the project's ordinary rule, and the scope closes with truthful records, a verified push state and durable evidence.
- Source: AG, "Coordinate parallel workers and main integration"; WF, PROTOCOL section 7; WF, HANDOFF, "Local sessions": "**Local scope completion** needs all task acceptance, verified integration and resulting main, observed branch and worktree disposition, and a closing report."
- Source: WF, PROTOCOL section 6, on the learning closeout; T284 REQ-031 and T275 REQ-028 as precedent.
- Acceptance: An integration record gives the lease, the merge against the exact observed head without force, its readback and the checks of the resulting main.
- Acceptance: `task.json` agrees with the actual acceptance, the scope's own branch and worktrees are resolved, and the learning closeout is applied with its disposition recorded.
- Acceptance: The closing report names what was delivered, the checks that ran, the limits and the one proposed next action.
- Depends on: REQ-021, REQ-024

### REQ-026 — The effort stays in proportion
- Requirement: The scope stays small: the requalification, the driver and its scripts, one run, one report and one review. Where a step would cost far more than what it protects, the owner is told plainly, with an estimate, before the step is taken.
- Source: LR, "Why the pilot comes first": "**It is ready and cheap.**"; LR, item 5; AG: "When checking would cost far more than the change it checks, tell the owner plainly before going on."
- Source: T284 REQ-033 and T275 REQ-029 as precedent.
- Acceptance: The plan gives an estimate for each phase, and a phase that exceeds its estimate materially is reported to the owner with the reason and the options.
- Acceptance: No requirement of this document is read as asking for a second run, a general benchmarking framework, a renewed review of C284 or a change of the frozen comparison.
- Depends on: None.

## Decisions

- D01: One document for one scope. LR recommends the measured pilot as the next task and sketches a second scope after it. This capture made one document, for the pilot. The repair of the interface and the second measurement are out of scope. REQ-008 and REQ-021 carry them forward as proposals.
- D02: LR is a recommendation that the owner supplied. Its statements are captured as requirements because the owner made LR the subject of this document (U01). They are settled by the owner's approval of this document, not by this capture. The argument of the invocation holds the beginning of LR only. The capture read the whole reply, takes all of it as the subject, and said so to the owner before writing.
- D03: No selection, no permission, no authorization and no adoption is recorded here. CUR says that the next action awaits the owner's direction. U01 is a request for requirements, and U02 answers a question about what they contain. The selection of the scope (REQ-001), the permission of the changed platform (REQ-005), the authorization of the attempts (REQ-007) and the adoption of the follow-ups (REQ-008) are separate acts of the owner inside the scope.
- D04: "Exactly as frozen", with one permitted change. LR was written before the operating system was upgraded. After U02, this document reads LR's words so: the frozen files, the client, the model, the tasks, the limits, the order, the scorer, the analysis and the rule are used unchanged, and the one identity that differs, the platform, is permitted by the owner under the freeze's own rule after a requalification. A new freeze, a new admission and a renewed review of the frozen comparison are no part of this scope (REQ-023).
- D05: The client. The freeze names the client by its version and by the SHA-256 of its executable. That executable still exists, so REQ-004 selects it and changes no installation. Whether the name `claude` is returned to version 2.1.332, and whether the client's updates are held back, is the owner's own matter and no requirement here. How the scope gives the frozen executable to the runner and to the freeze check is left to planning.
- D06: What the requalification contains. U02's answer names three things: the freeze check with the pinned client, the comparison's own tests, and the GLB hashes of the practice references. REQ-005 lists them. It takes the boundary test in the form that D284 proposes for the pilot, with a planted mark, because the frozen boundary test uses one reserved declaration as its target (RV284, F5).
- D07: The launch check with the model is this capture's addition. No attempt has run on the upgraded system, and none since the installed client changed. The frozen rule counts every started attempt, so a first launch that failed for a reason of the host would cost a reserved slot, and with 30 attempts on each route one attempt is 3.3 points of a success rate (RULE section 10). REQ-011 therefore asks for a dry run and, within an allowance that the owner authorizes, one practice attempt on each route before the sequence. The check touches no scored variant. The owner can allow no practice attempt, and the record then says that the first measured attempt was the first launch.
- D08: What started, and no rerun. RULE section 2 counts every attempt whose client was launched with the task, and it lets a slot run again only after a fault of the runner stopped the launch before the model's first call. REQ-013 applies these words and adds no class of its own. D284 names, as part of the ceiling, "any repeat after an attempt that ends outside the model (`runner_error` or `client_error`)". This document allows no repeat of a started attempt. The frozen analysis pairs one attempt for each scored variant, repetition and route (AN), and CP says that a repeated attempt is a new attempt. A repeat would therefore need the owner's decision and a new freeze.
- D09: When the sequence stops. LR names the first `client_error`. REQ-013 adds a `runner_error`, a launch that the runner refuses and an interruption by the host. MA284 already stops the attempts at a refused launch, and a fault of the runner is one of the conditions of RULE's outcome 2. An attempt that ends at a limit or over a ceiling is the model's own result and does not stop the sequence.
- D10: The count without interruptions. LR asks that interrupted attempts are reported "apart, beside the primary count". REQ-013 gives this the form that RULE section 12 uses for its own second count: beside the primary count, never in its place, with the outcome decided on the primary count.
- D11: The follow-ups. LR's opening states the follow-up for the case that the reserved tasks behave as the practice cases did, and its table gives one for every outcome. REQ-008 takes the table as the content of the record unless the owner changes a row. For outcome 5 with the Blender/Python route as the cheaper one, the adopted rule says that the result justifies a larger study, and LR proposes not to run it. The rule says what a result justifies and does not oblige the owner to fund it. The record therefore states the difference, and the rule keeps its bytes.
- D12: Programs of the scope's own. LR names one missing program, the driver. The capture found two further needs. The frozen account check accepts practice cases only (ACC), so the account of measured attempts needs a script of the scope's own (REQ-006, REQ-015). The frozen analysis reads each attempt's repetition from the ledger (AN), and the admission check requires that C284's ledger holds no measured attempt (ADM), so the scope keeps a ledger of its own (REQ-003, REQ-010).
- D13: The box. LR names one working day, and REQ-002 counts it as C284 did. The plan's estimate of the attempts is about 29 minutes, and its upper bound is about 11 hours (PP), so the run alone can exhaust the box. REQ-023 says what then happens. The follow-up record, the specification of the cost breakdown and the driver all precede the first attempt and fall inside the same day.
- D14: One reviewer, one reading. LR asks for one separate reviewer and one reading, and gives C283's 490 of 553 minutes as its reason. PROTOCOL section 5 requires that mandatory findings are resolved and the affected changes reviewed again. REQ-020 holds both: one planned reading, and a further reading only of what a mandatory finding changed.
- D15: Numbers that this document does not set. LR names no number for the further launches, and this document names none for the practice attempts of the launch check. The plan proposes both, and the owner authorizes them before the first attempt (REQ-007), as the practice allowance of C284 was settled (OD284).
- D16: Acceptance lines that go beyond the words of a source only make a sourced requirement observable. They add no new outcome. Examples are the SHA-256 values in REQ-003, the figures of the practice attempts in REQ-009, the tests of the driver in REQ-010, the 30 pairs in REQ-016 and the table of 60 slots in REQ-017. The process requirements REQ-024 and REQ-025 follow T284, T275 and PROTOCOL.
- D17: The decisions that the scope needs from the owner, and where each is recorded: the selection of the scope (REQ-001); the permission of the changed platform (REQ-005); the authorization of the attempts with their ceiling, and of the practice attempts of the launch check (REQ-007); the adoption of the follow-up record (REQ-008); and the agreement to the start (REQ-011). Only if they arise: the decision to resume a stopped sequence (REQ-013), a change of the scorer (REQ-015), a mandatory review finding that is closed by decision (REQ-020), and what follows a miss (REQ-023). This document records none of them.
- D18: How LR's parts and the other sources map to this document's requirements:

| Source | This document |
| --- | --- |
| LR, opening | REQ-002, REQ-003, REQ-006, REQ-008, REQ-012 |
| LR, "Why the pilot comes first" | REQ-026; otherwise context |
| LR, "What the practice records already show" | REQ-009; otherwise context |
| LR, item 1 | REQ-003, REQ-010 |
| LR, item 2 | REQ-011, REQ-013 |
| LR, item 3 | REQ-003 |
| LR, item 4 | REQ-009 |
| LR, item 5 | REQ-019, REQ-020 |
| LR, item 6 and the table of follow-ups | REQ-008, REQ-021 |
| LR, the sketch of the follow-up scope | REQ-008, REQ-021 |
| LR, housekeeping and what stays deferred | REQ-022 |
| LR, the four questions | REQ-001, REQ-002, REQ-007, REQ-008, REQ-022 |
| U02 | REQ-004, REQ-005, REQ-023 |
| D284's four items and its notes on F5 and F7 | REQ-001, REQ-003, REQ-005, REQ-007, REQ-016, REQ-018 |
| RULE, AS and CP beyond LR's words | REQ-013, REQ-015 to REQ-018 |
| The repository's workflow and policies | REQ-001, REQ-014, REQ-024, REQ-025, REQ-026 |

- D19: Left to implementation planning, within the requirements: the task's identifier, its branch and its directories; where the frozen client's executable is kept, and how the runner and the freeze check are given it; the form of the driver, of the ledger, of the account script and of the breakdown script; the proposed numbers of further launches and of practice attempts; where the second copy and the archive lie; the practice cases of the launch check; how the usage window is observed; the form of the follow-up record and of the requalification record; who reviews, provided that REQ-020 is met; the estimates of the phases; and whether the scope's programs are new or copies of C284's under new names. None of these changes what the owner receives or how success is recognized.
- D20: This document is a requirements source, not a second ledger. The task's own `REQUIREMENTS.md`, `PLAN.md`, `task.json` and session checkpoints remain the record of progress (PROTOCOL section 3). They cite this document by its identifier, revision and SHA-256.
- D21: What follows needs its own approval. The follow-up scope needs the owner's selection and requirements of its own. A change that makes a requirement here unmeetable as written leads to a revision of this document, which returns it to draft for the owner's review.

## Open questions

None.

## Not yet specified

None.

## Assumptions

- Accepted: In LR, "the measured pilot of the C284 comparison" is the pilot that D284 proposes and that ADM admits: the 60 attempts of the pilot plan on the ten scored variants. Basis: D284, ADM and PP.
- Accepted: In LR, "run exactly as frozen" means under C284-FREEZE-2 and C284-ADMISSION-2 with no change of a frozen file, tool, setting or identity. U02 permits one named change, the platform. Basis: FZ, `rules.change_after_freeze`, and U02.
- Accepted: In LR, "a one-working-day scope" counts a working day as C284 did: a calendar day in America/Denver on which the scope's session works. Basis: D284.
- Accepted: In LR, "the ten reserved task statements or declarations" belong to the ten scored variants WB-S1 to WB-S5 and LP-S1 to LP-S5, and "the reserved tasks" are those variants. Basis: ADM, `approved_scored_variants`.
- Accepted: In LR, "each outcome" and "the rule" refer to the seven outcomes of RULE section 11, and "the larger study of 73 or more attempts per route" is the study that RULE sections 10 and 11 name for outcome 5. Basis: RULE.
- Accepted: In LR, "A schedule driver" is a program that starts the frozen runner once for each slot of the pilot plan's sequence. Basis: LR, item 1, and RD284.
- Accepted: In LR, `client_error` is the runner's end of that name: the client ended otherwise than by reporting the model's end, with no limit reached and no fault of the runner. Basis: CP section 9 and RUN.
- Accepted: In LR, "a fresh usage window" is the start of a period over which the owner's subscription counts its allowance, as far as the owner or the session can observe it. Basis: LR, item 2, and T275 REQ-006, which treats the same allowance.
- Accepted: In LR, "One separate reviewer" is an actual separate worker in the sense of ROLE.md, as C284's reviewer was: a fresh-context worker in a worktree of its own. Basis: WF and ADM, `reviewer_acceptance`.
- Accepted: In U02's chosen answer, "the comparison's own tests" are the tests of the scorer, the runner, the boundary and the analysis that RD284 lists, and "the practice references" are the scripted references of the ten practice cases on both routes, whose GLB SHA-256 values `evidence/REFERENCES.json` records. Basis: RD284 and R284.
- Accepted: In this document, "the model" of the measured attempts is `claude-opus-5-5` at effort `medium`, reached through Claude Code 2.1.332 on the owner's subscription, as ADM admits it. Basis: ADM, `model`.
