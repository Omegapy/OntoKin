---
schema_version: 2
trd_id: "TRD-20261125-09FE8692"
title: "C271 route C: macOS contract adoption to closure"
slug: "c271-route-c-macos-contract-adoption-to-closure"
created_at: "2026-11-25T22:37:15-07:00"
updated_at: "2026-11-26T07:22:37-07:00"
status: "trd_done"
revision: 3
last_action_id: "TO-TRD-006"
status_reason: "Owner explicitly approved the presented revision 2 (sha256 37208172...547a383) in conversation on 2026-11-26."
---

# Task Requirement Document: C271 route C: macOS contract adoption to closure

## Destination

After the independent review of the macOS arm64 contract design has reported and the owner has adopted the reviewed design, C271 is carried to closure in local mode through separately selected phases. The macOS executor setup and its host observation are implemented. The H0-equivalent check runs on the owner's Mac. The R03 regression runs with all seven methods and no skips. C271 is integrated into main (R04), with the six files changed on both sides reconciled, and is then closed (R05). Every result from the Mac is labelled as a macOS result, and the original Linux gates stay recorded as unmet. The approved requirements document of the P29 publication reaches main either through its own small reviewed pull request or with C271's integration.

This document states what must be true at the gate and at the end of each of those steps, and how that is recognized. It is a requirements baseline, not a plan. It authorizes no implementation, download, installation, test execution, Git activity, publication or merge, and it selects no phase.

## Captured user intent

U01 — On 2026-11-25 (America/Denver) the project owner invoked the to-trd skill with the following text as its only argument and no further instruction: capture, as task requirements, what needs to be done next, in order. The text is reproduced in its words; only the layout is adapted.

> What needs to be done next, in order:
>
> 1. The P31 review is running now. The review session is having an independent reviewer check the macOS arm64 contract design. Nothing is needed from you until it reports.
> 2. Then your decision: adopt the reviewed contract design. That's the gate route C set: nothing gets implemented until you adopt the design. Adopting it authorizes the next phase.
> 3. After adoption, each step is a separate phase:
>    * implement the macOS executor setup and its host observation;
>    * run the H0-equivalent check on this Mac;
>    * run the R03 regression, with all seven methods and no skips;
>    * integrate into main (R04), reconciling the six files that conflict with main;
>    * close C271 (R05).
>
>    Results from the Mac will be labelled as macOS results; the original Linux gates stay recorded as unmet.
> 4. Optional, any time: merge the TRD branch into main. It's tiny and unrelated to C271's code. The project merges into main only through a reviewed pull request, after the agent doing it has claimed the project's short main-integration lock. It could also simply wait for C271's integration, because the C271 branch already carries the same TRD file.
>
> Should I open a pull request for the TRD branch now, or not yet?

How this document reads that text:

- It is a status statement written for the owner by a session that works on C271. "You" is the owner and "I" is that session. The owner supplied it as the subject of this document, so its statements are captured as requirements, each checked against the repository (D02).
- Item 1 describes work that is under way and asks nothing of the owner.
- Item 2 names the one decision that stands between the design and any implementation, and makes it the owner's.
- Item 3 gives five outcomes in a fixed order, each a separate phase, and two rules that hold for all of them: Mac results are labelled as macOS results, and the Linux gates stay recorded as unmet.
- Item 4 is optional and independent of the rest.
- The closing question is put to the owner by that session. The invocation does not answer it, and this document records no direction on it (REQ-018, D10).

Three principles follow from U01 and govern everything below:

- The owner decides at the gates. The adoption of the design, the selection of each later phase and the optional pull request are the owner's decisions. An agent's record, the approval of a document or a finished phase replaces none of them.
- One step, one phase. Each step is declared, carried out, checked and closed on its own, and stops at its own boundary.
- Results say where they come from. A result from the Mac is a macOS result. It never stands in for a Linux gate, and no Linux gate is marked as met because of it.

## Context and sources

### Source labels

| Label | Source | What it supports |
| --- | --- | --- |
| U01 | The owner's to-trd invocation of 2026-11-25, with the ordered list above as its argument | The outcome, the order, the gate, the two standing rules and the optional item |
| G | Live observation at capture, 2026-11-26 05:38Z (2026-11-25 22:38 America/Denver): `git ls-remote --heads origin`, the local refs and worktrees, and reads of pull requests and issues through the GitHub CLI. A first observation at 05:22Z found the C271 branch one commit earlier, at design revision 2 | The heads and states in the table below |
| T | C271's `docs/workflow/tasks/C271/task.json` on the C271 branch at the observed head | Status, R01 to R05 with their acceptance text, the plan steps, the execution mode record and the delivery rule |
| P30 | The records of C271-P30 on the C271 branch: `docs/engineering/localized-repair-c271/operational-plan-review-p30/REVIEW-OUTCOME.md` (sections 6 to 8), `OUTCOME.json` beside it, and `docs/workflow/tasks/C271/P30-SESSION.md` | The blocker P30-EXECUTOR-001, routes A to E, what route C substitutes and keeps, the claims that no substitution can support, the consequences for R03 to R05, and the owner's choice of route C |
| P31 | The records of C271-P31: `docs/engineering/localized-repair-c271/macos-contract-design-p31/PHASE.json` (acceptance A1 to A9, the owner's direction and its scope, the exclusions), `REVIEW-DISPOSITION.json` beside it, and `docs/workflow/tasks/C271/P31-SESSION.md` | The design-only phase, its review and its stopping condition |
| DSN | The design candidate under review, revision 3: `CONTRACT.md` and `CONTRACT.json` in the P31 directory | The candidate's substitutions, labels, selection rule and gates. It is a candidate, not an adopted design |
| MCF | `docs/engineering/localized-repair-c271/p29-local-publication-r07/MAIN-CONFLICTS.md` | The six files changed on both sides, and what must survive |
| DRC | `docs/engineering/localized-repair-c271/p29-local-publication-r07/DELIVERY-RECONCILIATION.md` | How R05 applies to phases carried out in local mode |
| P | Current main's instructions: `AGENTS.md`, `docs/workflow/PROTOCOL.md` (sections 7 and 8), `docs/workflow/HANDOFF.md` (local sessions), `GOAL.md`, OK-ENG-006 and OK-ENG-009 | Integration, the lease, verification and the closing state |
| TB | The TRD branch `work/c271-p29-trd-record` | Its one commit and its two files |

### State observed at capture

| Item | Observed |
| --- | --- |
| main | `51223c9b94a222f29d38eb6c33808f8e55e2bff9`, the same on the remote and in the clone; its integration lease is released |
| C271 branch | `work/c271-missing-import-digest-control` at `dd98e9830fffc0da96bf1cfc408c7f246867a20a`, tree `8638ea3419ce325c04426fe819e56dbb6f1b7100`, the same on the remote and in the worktree `../OntoKin-worktrees/c271` beside the clone; the worktree is clean |
| Pull request #274 | Open, draft, unmerged, head `dd98e983`; GitHub reports it as conflicting with main |
| Issue #273 | Open |
| TRD branch | `work/c271-p29-trd-record` at `880933a40aac70f583c97373133e43a4e8244491`, the same on the remote and in the clone; no pull request exists for it |
| C271 task | `in_progress`, no blocked reason; R01 and R02 `done`; R03, R04 and R05 `not_done`; plan step P01 `done`, P02 `in_progress`; execution mode `local` since C271-P29-R07; current phase C271-P31-macos-contract-design, status `declared_design_pending` |
| Design candidate | Contract `ontokin.current-host-readback/0.2.0`, profile `darwin-arm64-v1`, revision 3, in commit `dd98e983`. `CONTRACT.md`: 40,740 bytes, SHA-256 `62f48248ab18b0ebd17efece12aefad64898daac0e8b2dda500aeda904fec513`. `CONTRACT.json`: 41,371 bytes, SHA-256 `e03cdc1beb1ff03a2610ca0fe36b5309ba91b4a2cd7edb1b9e47e52f99278623` |
| Review of the design | The same independent reviewer has reviewed the design twice and rejected it twice. The first review rejected revision 1 (commit `4ee691aedc30dac1e3ec9a63917d7e6ac7493912`) on six mandatory findings, G-01 to G-06. The second rejected revision 2 (commit `90e8a5fbff6a43a1ed08284662e16f9aa5e96a83`) on three, G-13 to G-15. `REVIEW-DISPOSITION.json` records every finding of both reviews, G-01 to G-19, as resolved by revision 3 and names the next step: "re-review of revision 3 by the same reviewer". No record of that re-review is on the branch at capture |
| Main checkout | On main; `TRDs/INDEX.md` modified, the P29 TRD file and `Implementation_Plans/` untracked; none of it is committed on main |

These are observations of one moment. They are context for the requirements, not instructions: every phase reads the live state again before it acts.

### How C271 came to this point

- C271 checks one narrow failure: an imported module that is missing its required content digest. R01 and R02, the frozen control and the observed refusal, are done. R03 to R05 are open (T).
- C271-P29-R07 published the accepted P29 candidate on the C271 branch and recorded local mode for C271 (T, `execution_mode_record`).
- C271-P30 reviewed the `/0.1.5` operational plan. It ended in the independently reviewed blocker P30-EXECUTOR-001: no existing executor available to a local session meets the adopted contract, which was written for a Linux x86-64 host. H0 and H1 of that contract are therefore blocked in local mode (P30).
- P30 left five routes, A to E, to the owner. Asked "Which route should C271 take next?", the owner answered "Design macOS contract (C)" (P30, P31).
- C271-P31 is route C's first phase, and it is design only: a new versioned contract for the owner's macOS arm64 executor, to be independently reviewed and adopted before any implementation. Its declaration says of the owner's selection: "This design phase only. Implementation, preparation, the substituted executor's qualification, R03, R04 and R05 each need their own selection." (P31).

### What route C substitutes and what it keeps (P30, REVIEW-OUTCOME section 6)

- Substituted, each explicitly: the Node build (version `v24.22.1` kept, a darwin-arm64 build pinned by its own bytes), the qualification Python, the host inspection, the process supervisor, the host bindings of the provider and the probe, and the preparer.
- Kept unchanged: the seven method bodies with `check_case` and the seam bodies; the synthetic GLBs and the independent geometry oracle; the 24 reader files, byte for byte; the probe's scientific body, the thresholds and the limits; exactly three real checker starts; the no-skip rule and the independent numerical audit.
- Never supported by a substitution: a Linux x86-64 qualification; the historical C199/C225 replay; a P05 Gate H for the Codex Node build; any statement that the ELF policies of `/0.1.1` to `/0.1.5` were exercised on a real host; N34 for the Linux x86-64 loader; and, for route C, the original supervisor's Linux descendant-reaping guarantees.
- "Results of a substituted executor are labelled with that executor. They never replace or relabel the unmet Linux-contract gates, which stay recorded as unmet."

### C271's open requirements, in their words (T)

| ID | Acceptance |
| --- | --- |
| R03 | "Independently review the exact candidate and evidence; resolve mandatory findings. Before integration execute the complete affected regression inventory, required local driver and applicable documentation/workflow checks, retaining all failures, interruptions and environment limits." |
| R04 | "In a later phase acquire verified expected-head ownership, conditionally integrate the reviewed candidate, verify actual main and observe branch disposition with retained history." |
| R05 | "Confirm early recovery before substantial work. Verify and save each phase handoff and matching prompts; publish its separate receipt. Keep parent and scope issue open until every requirement, integration and final delivery gate passes." |

R05 was written for browser sessions. DRC records how it applies since C271-P29-R07. A phase carried out in local mode closes on the local closing state, and "In local mode the final delivery gate of the parent is the local scope completion of current main's HANDOFF: all task acceptance, verified integration and resulting main, observed branch and worktree disposition, and a closing report." The wording of R01 to R05 stays unchanged.

The seven methods are those of `tests/test_static_tray_readback_v01.py`: four coordinator seam cases (class `ReadbackCoordinatorSeams`) and three CPU cases (class `ReadbackCPUControls`), each CPU case with one real checker start.

### U01's steps beside the candidate design's gates

This table is this document's reading, for orientation only. The candidate may change before it is adopted, and the adopted design decides the gates (REQ-004, D03, D06).

| U01 | Candidate design, revision 3, section 11 |
| --- | --- |
| The review, then the owner's adoption | MD: the design, independently reviewed and adopted (C271-P31) |
| Implement the macOS executor setup and its host observation | MB: main's local-mode files brought to the C271 branch by a reviewed merge that resolves the six overlaps and writes nothing to main. MI: implementation of the adaptations. MP: preparation, after the owner's download approval |
| Run the H0-equivalent check on this Mac | MH: the independent review N34-M, then the observations M0 and M1, then the qualifying cohort of the seven methods and the direct negatives, with an independent audit |
| Run the R03 regression, with all seven methods and no skips | MR: a complete default routine as a qualifying run, with zero missing or skipped obligations; R03 acceptance follows |
| Integrate into main (R04) | R04: integration with actual-main verification |
| Close C271 (R05) | R05: parent completion |

The candidate says of its gates: "Each gate is a separately selected phase with its own declaration, and each stops at its own boundary."

### The six files (MCF)

MCF measured the overlap on 2026-11-26 at about 01:15Z, between main `51223c9b` and the C271 branch. Six files were changed on both sides since the merge base. A dry merge reported a content conflict in five of them; `docs/README.md` merged cleanly.

| File | What must survive |
| --- | --- |
| `tools/check_local.py` and `tests/test_local_checks.py` | C271's readback-configuration bindings and its process and environment controls in the driver, with their tests; and the migration's larger set of instruction files and inputs copied into validation workspaces, with its inventory tests |
| `docs/workflow/CURRENT.json` | Two versions that differ in schema (1 on the branch, 2 on main) and in purpose, reconciled by meaning |
| `docs/workflow/memory.json` | Two independent lessons, one from each side |
| `STATUS.md` and `docs/README.md` | Independent additions from each side |

MCF also records two further points. Main's entries for C271 in `STATUS.md` and `CURRENT.json` are dated observations (browser mode, head `bef67902`) that stay until the integration gate replaces them. The older instruction files on the C271 branch are not part of the overlap, because only main changed them; a merge takes main's versions.

### The TRD branch (G, TB)

- `work/c271-p29-trd-record` is main plus one commit, `880933a4`. That commit changes two files: it adds `TRDs/trd_c271-p29-exact-publication-in-local-mode_2026-11-25.md` and regenerates `TRDs/INDEX.md` to list it (527 lines added, 2 removed).
- The TRD file is the approved revision 2 of TRD-20261125-CE424ADD, SHA-256 `063e8e1a88ef7224420c34dbdb92d2a25b4365a96962ad0e834951b652ff516b`, Git blob `5a1b14f7f0d71d1b13879de6e917b15f5b9a0ff4`. The C271 branch carries the same blob at the same path, without an index.
- The branch touches none of C271's code or records.
- This document is not on that branch. Saving it regenerates the index in the main checkout, uncommitted, with one more entry than the index on the TRD branch.

### U01's statements checked at capture

| U01 says | Observed |
| --- | --- |
| The review of the macOS arm64 contract design is under way | Consistent with the records. While this document was written, the second review rejected revision 2 (recorded at 05:33Z) and revision 3 was pushed at about 05:34Z; its re-review is the recorded next step. A running process was not observed |
| Route C set the gate: nothing is implemented until the design is adopted | P30 and P31 say so. P31 itself ends with a Director's adoption record that is design only and carries no executable authority (D05) |
| Each step after adoption is a separate phase | P31 and the candidate say so. The candidate has more gates than U01 has steps (table above, D06) |
| Seven methods, no skips | T (R03), P30 section 7 and the test file |
| Six files conflict with main | Six files were changed on both sides; five conflict in a dry merge and one merges cleanly (D08) |
| The reconciliation belongs to R04 | MCF says so. The candidate moves the branch-side merge earlier and keeps the merge into main in R04 (D07) |
| The TRD branch is tiny and unrelated to C271's code, and the C271 branch carries the same TRD file | Confirmed (TB) |
| A branch is merged into main only through a reviewed pull request, by an agent that holds the main-integration lease | P, PROTOCOL section 7: writes to main by the verified lease holder only, after review against current main, by a conditional non-forced update or a protected expected-head pull request merge. The latest integration, pull request #278, was merged in that way |

## In scope

- The gate: the review's report and the owner's adoption of the reviewed design, as the preconditions of everything else.
- The five outcomes after adoption, in U01's order, each with its acceptance: the implementation of the macOS executor setup and its host observation; the H0-equivalent check on the owner's Mac; the R03 regression; the integration into main (R04) with the reconciliation of the six files; and the closure of C271 (R05).
- The rules that hold across them: separate selection and declaration of each phase, the macOS label on every Mac result, the Linux gates recorded as unmet, the lease and the reviewed pull request for main, and an honest stop when a phase cannot pass.
- The optional route of the approved P29 requirements document to main.

Affected at capture, by name: the C271 branch `work/c271-missing-import-digest-control`, its worktree and C271's records; the readback provider and probe, the process supervisor, the preparer, the host inspector, the driver `tools/check_local.py` and their tests, as far as the adopted design changes them; main, at R04 and R05; pull request #274 and issue #273; the TRD branch.

## Out of scope

- Carrying out or steering the C271-P31 review, and writing its records. That phase runs under its own declaration.
- Making for the owner any decision that REQ-019 lists.
- The content of the design. This document does not restate, amend or approve it in advance.
- Meeting, waiving or re-planning the gates of the Linux contract (H0 and H1 under `/0.1.5`, N34, N57); routes A, B, D and E; a Linux machine, guest or container.
- Changes to contract `ontokin.current-host-readback/0.1.0`, to its inspection plans, to the seven method bodies, to the reader files, to thresholds or limits, or to GOAL's ceilings.
- New product features, release acceptance, and any statement that H22, C260, C221 or the product is complete.
- Hosted CI and any paid execution.
- A plan for this work and its execution. Both need their own instruction from the owner.
- Committing or publishing this document, and any change to the approved P29 requirements document or to the plan trackers.

## Task requirements

### REQ-001 — Nothing starts before the P31 review reports
- Requirement: No phase described in this document starts, and the owner is not asked to adopt the design, until the independent review of the macOS arm64 contract design has reported and its result is in C271's records on the C271 branch.
- Source: U01 item 1 — "The P31 review is running now. The review session is having an independent reviewer check the macOS arm64 contract design. Nothing is needed from you until it reports."
- Source: P31 PHASE.json A9 — "A fresh-context independent review accepts the design or its mandatory findings are resolved and re-reviewed; a Director adoption record (design only, no executable authority) or a concrete design blocker is recorded".
- Acceptance: C271's records hold the review of the exact design revision that is proposed for adoption, with its verdict, its findings and their dispositions, pushed without force and read back from the remote, before the owner is asked to adopt.
- Acceptance: If the review ends in mandatory findings that are not resolved and re-reviewed, or in a concrete design blocker, the owner is told that outcome instead of being asked to adopt, and none of the phases of REQ-010 to REQ-016 is started.
- Depends on: None.

### REQ-002 — The owner's adoption of the reviewed design is the gate
- Requirement: Nothing of route C is implemented, prepared, downloaded, installed or executed until the owner has decided to adopt the reviewed contract design; the Director's design-only adoption record that closes C271-P31 does not replace that decision.
- Source: U01 item 2 — "Then your decision: adopt the reviewed contract design. That's the gate route C set: nothing gets implemented until you adopt the design."
- Source: P30 session checkpoint, continuation — the contract is "declared in C271's records before its substantive work, independently reviewed and adopted before any implementation. It installs no host tooling and implements nothing."
- Source: P31 PHASE.json — the stopping condition "The adopted design (accepted_design_only, executable_authority false) or a concrete design blocker", and the excluded list.
- Acceptance: C271's records hold the owner's decision word for word, with its date, how it was received, and the one design revision it adopts, identified by contract identifier, revision, commit and the SHA-256 of the contract files.
- Acceptance: The adopted revision is the reviewed one: the contract files are unchanged between the accepted review and the adoption, or a changed revision is reviewed again first.
- Acceptance: If the owner does not adopt, asks for changes or chooses another route, C271's records state that reply, none of the phases of REQ-010 to REQ-016 is started, and C271 stays unfinished with its branch retained.
- Depends on: REQ-001

### REQ-003 — Adoption authorizes the next phase only; every later phase is selected separately
- Requirement: The owner's adoption authorizes the one phase that follows it; every later phase starts only when an explicit direction of the owner selects that phase, and a direction whose scope is unclear is read as selecting only the single next phase.
- Source: U01 item 2 — "Adopting it authorizes the next phase." U01 item 3 — "After adoption, each step is a separate phase".
- Source: P31 PHASE.json, scope of the owner's selection — "This design phase only. Implementation, preparation, the substituted executor's qualification, R03, R04 and R05 each need their own selection."
- Source: DSN section 11 (candidate) — "Each gate is a separately selected phase with its own declaration, and each stops at its own boundary."
- Source: P AGENTS, local mode — "Go"/"Continue" "resumes the selected authorized scope's next unmet step and selects no new milestone."
- Acceptance: Each phase's declaration quotes the owner's direction that selected it and states the scope of that selection.
- Acceptance: No declaration rests on an earlier phase's selection, on the completion of a phase, on the state of a document or a plan, or on silence.
- Acceptance: The approval of this document, a plan made from it, and that plan's readiness select no phase.
- Depends on: REQ-002

### REQ-004 — The adopted design governs what each phase does
- Requirement: Each phase does what the adopted design revision specifies for it, keeps what route C keeps unchanged, and acts on a needed departure or addition only after it is recorded as a reviewed amendment of the design.
- Source: U01 items 2 and 3 — the reviewed design is adopted before anything is implemented, and the phases follow the adoption.
- Source: P30 REVIEW-OUTCOME section 6, route C — "a new, separately reviewed, versioned contract", and its list of what stays unchanged.
- Source: P30 session checkpoint — "It keeps the original test meaning: the seven method bodies, the reader bytes, the thresholds and limits, three real checker starts, the no-skip rule and the numerical audit."
- Source: P AGENTS — "Semantic changes: explicit versioned decision"; "Never change expectations to pass tests."
- Acceptance: Each phase's records cite the adopted design by identifier, revision, commit and file SHA-256, and name the gate or section that the phase carries out.
- Acceptance: The seven method bodies, the bytes of the 24 reader files, the thresholds and limits, the three real checker starts, the no-skip rule and the independent numerical audit are shown unchanged wherever a phase touches them; a difference stops the phase.
- Acceptance: Every departure from the adopted design appears in C271's records as an amendment with its independent review, recorded before the act that relies on it.
- Depends on: REQ-002

### REQ-005 — Each step is a separate, declared phase that stops at its own boundary
- Requirement: Each phase is declared in C271's records before its substantive work, is carried out in local mode in the C271 worktree under current main's instructions, closes on the local closing state, and stops at its own boundary without starting the next phase.
- Source: U01 item 3 — "each step is a separate phase".
- Source: P30 session checkpoint — route C's first phase "is declared in C271's records before its substantive work"; P31 PHASE.json, governing instructions — "current main at 51223c9b94a222f29d38eb6c33808f8e55e2bff9; this branch's older instruction files are data".
- Source: DRC — a C271 phase carried out in local mode closes on the local closing state of current main's HANDOFF; P HANDOFF (local sessions) and PROTOCOL section 8.
- Source: P PROTOCOL section 7 — "Reconcile ownership before resume".
- Acceptance: Before its declaration each phase verifies that no other writer holds the C271 branch and that the branch head read from the remote equals, or descends from, the closing record of the phase before it.
- Acceptance: For each phase a declaration commit with its scope, acceptance, exclusions, the owner's direction and the starting state is pushed without force and read back before substantive work.
- Acceptance: Each phase closes with a session checkpoint that follows current main's template, a `task.json` that agrees with the acceptance actually reached, the push state read from the remote, and durable evidence with identities, failures and not-run checks.
- Acceptance: Each phase ends with a report to the owner that states what was done, the identities, each check with its result, what is still unmet, and the one next decision or action.
- Acceptance: No new ChatGPT Library ZIP, prompt set or separate receipt is a closing condition of a phase carried out in local mode.
- Depends on: REQ-003

### REQ-006 — The outcomes are reached in U01's order
- Requirement: The outcomes are reached in this order: the macOS executor setup and its host observation are implemented; the H0-equivalent check has run on the owner's Mac; the R03 regression has run; C271 is integrated into main (R04); C271 is closed (R05); and no phase starts before the acceptance of the phase before it is recorded as reached.
- Source: U01 — "What needs to be done next, in order", and the list of item 3.
- Source: T, R03 — "Before integration execute the complete affected regression inventory"; P30 REVIEW-OUTCOME section 7 — "R05: follows R03 and R04, unchanged."
- Source: DSN section 11 (candidate) — the gates MB, MI, MP, MH and MR, then R04 and R05.
- Acceptance: Each declaration's starting state cites the closing record of the phase before it.
- Acceptance: The regression does not run before the H0-equivalent check is recorded as passed; integration does not start before R03 is recorded as done; closure does not start before R04 is recorded as done.
- Acceptance: Where the adopted design divides one of U01's steps into several gates, each gate is its own phase under REQ-003 and REQ-005, in the adopted design's order.
- Depends on: REQ-003, REQ-005

### REQ-007 — Every result from the Mac is labelled as a macOS result
- Requirement: Every result obtained on the owner's Mac is labelled as a result of the macOS arm64 executor under the adopted macOS contract, wherever it is recorded, summarized or cited.
- Source: U01 — "Results from the Mac will be labelled as macOS results".
- Source: P30 REVIEW-OUTCOME section 6 — "Results of a substituted executor are labelled with that executor."
- Source: DSN section 10 (candidate) — the executor label `macos-arm64-local` and the identities that a result carries.
- Acceptance: Each result record, phase outcome, `task.json` entry, status line, pull request or issue comment and report that cites a Mac result carries the executor label and the contract identifier that the adopted design defines.
- Acceptance: No record states or implies a claim that P30 lists as unsupportable by a substitution: a Linux x86-64 qualification, the historical C199/C225 replay, a P05 Gate H for the Codex Node build, that the ELF policies of `/0.1.1` to `/0.1.5` were exercised on a real host, N34 for the Linux x86-64 loader, or the original supervisor's Linux descendant-reaping guarantees.
- Depends on: REQ-004

### REQ-008 — The original Linux gates stay recorded as unmet
- Requirement: The unmet gates of the Linux contract stay recorded as unmet through every phase, through integration and after closure, and the Linux contract with its inspection plans stays adopted and unchanged.
- Source: U01 — "the original Linux gates stay recorded as unmet."
- Source: P30 REVIEW-OUTCOME sections 6 and 7 — H0 and H1 under `/0.1.5` are "blocked in local mode by P30-EXECUTOR-001"; N34 and N57 are "open in every route"; substituted results "never replace or relabel the unmet Linux-contract gates, which stay recorded as unmet."
- Source: DSN preamble and section 10 (candidate) — contract `ontokin.current-host-readback/0.1.0` "stays adopted and unchanged, with its inspection plans"; "Unmet Linux-contract gates stay recorded as unmet. They are never relabelled."
- Acceptance: After each phase C271's records still list H0 and H1 under `/0.1.5` as unmet with the blocker P30-EXECUTOR-001, and N34 and N57 as open for the Linux contract; none of them is marked passed, waived or replaced.
- Acceptance: What main says about C271 after integration and after closure states the same.
- Acceptance: No file of the Linux contract or of its inspection plans is edited to mark a gate as met.
- Depends on: None.

### REQ-009 — Main is written only from R04 on, and only under the lease
- Requirement: No phase before R04 writes to main; every write to main under this document is made by the verified holder of the main-integration lease, and a branch reaches main only through a reviewed pull request.
- Source: U01 item 4 — "The project merges into main only through a reviewed pull request, after the agent doing it has claimed the project's short main-integration lock."
- Source: P PROTOCOL section 7 — "Main/shared integration writes: verified lease holder only"; "acquire by verified expected-head compare-and-swap"; "conditional nonforce update or protected expected-head PR merge; read back actual merge commit/tree; applicable resulting-main checks".
- Source: P31 PHASE.json — main is "not written; its integration lease is not used"; DSN section 11 (candidate), gate MB — "It does not integrate into main."
- Acceptance: Until R04 is selected, main's head changes through no act of a C271 phase; a phase that needs main's files brings them to the C271 branch and writes nothing to main.
- Acceptance: Each write to main is preceded by a lease record with a distinct owner token and an expiry, is not forced, and is followed by a readback of the resulting commit and tree and by the release of the lease.
- Acceptance: The optional merge of the TRD branch (REQ-018) is the only write to main that this document allows before R04, and it follows the same rule.
- Depends on: None.

### REQ-010 — The macOS executor setup and its host observation are implemented
- Requirement: The macOS executor's setup and the host observation that takes the place of H0 and H1 are implemented on the C271 branch as the adopted design specifies, and the implementation is independently reviewed.
- Source: U01 item 3 — "implement the macOS executor setup and its host observation".
- Source: P30 REVIEW-OUTCOME section 6, route C — the substituted Node build, qualification Python, host inspection, process supervisor, host bindings and preparer, and the list of what stays unchanged.
- Source: P31 PHASE.json A3 to A8 — what the design must define; DSN sections 3 to 9 and 11 (candidate; gates MB, MI and MP).
- Acceptance: Every substitution that the adopted design defines is implemented, and no other behaviour is changed; the items that REQ-004 names are shown unchanged.
- Acceptance: The controls that the adopted design assigns to this work have their exact inputs and expected outcomes frozen by an independent author before they are executed, and each is recorded as passed, failed or not run.
- Acceptance: A fresh-context independent review accepts the exact implementation candidate, or its mandatory findings are resolved and re-reviewed (REQ-020).
- Acceptance: The documentation and workflow checks that apply to the changed records, and the focused tests of every changed tool, are executed and recorded with their results and the executor's identity.
- Acceptance: Nothing that this work produces is cited as a qualification of the executor or as evidence for R03.
- Depends on: REQ-004, REQ-005, REQ-006

### REQ-011 — Downloads and installations only as the adopted design allows
- Requirement: Nothing is downloaded or installed for the macOS executor except what the adopted design names, after the owner's approval where that design requires one, verified against the adopted pins before use, and without payment.
- Source: DSN section 3 and section 11, gate MP (candidate) — retrieval is "a separately selected preparation phase, after the owner's approval of the download (file name, source, about 53 MB)".
- Source: P31 PHASE.json — in the design phase "Nothing is implemented, prepared, downloaded or installed"; the excluded list.
- Source: P AGENTS — the owner's no-payment direction; "Decide runtime dependencies, architecture and limits deliberately"; "Never commit installed dependency directories."
- Acceptance: Where the adopted design requires the owner's approval of a download, that approval is recorded, naming the file, its source and its size, before the download starts.
- Acceptance: Retrieved bytes match the adopted pin before any member is read or any executable is started; a mismatch stops the phase.
- Acceptance: Runtime and dependency trees stay outside Git, no installed dependency directory is committed, and no paid service, hosted runner or paid execution is used.
- Depends on: REQ-004, REQ-005

### REQ-012 — The H0-equivalent check runs on the owner's Mac
- Requirement: The check that the adopted design puts in place of the Linux contract's host gates is run on the owner's Mac, in the adopted design's order and under an independently reviewed execution plan, and its outcome is recorded as observed.
- Source: U01 item 3 — "run the H0-equivalent check on this Mac".
- Source: P31 PHASE.json A6 — "The host observation that replaces H0 and H1 is defined with its process denominators and an explicit closure claim for macOS."
- Source: DSN sections 7 and 11 (candidate) — gate MH: the independent review N34-M, the observations M0 and M1, then the qualifying cohort of the seven methods and the direct negatives, with an independent audit.
- Acceptance: The run happens on the owner's Mac, identified in its records by operating system version and build, architecture and native execution, and not on another machine, in a container or under emulation.
- Acceptance: The execution plan is frozen and independently reviewed before the first start.
- Acceptance: The counted process starts equal the adopted design's denominators; an attempt whose outcome is unknown is recorded as unknown and is not retried beyond what the adopted design allows.
- Acceptance: The outcome is recorded as passed, failed, refused or unknown, with complete evidence; any outcome other than passed stops the phase, and the regression does not start.
- Acceptance: The result carries the label of REQ-007 and changes nothing that is recorded for H0 and H1 of the Linux contract (REQ-008).
- Depends on: REQ-006, REQ-007, REQ-008, REQ-010, REQ-011

### REQ-013 — The R03 regression runs with all seven methods and no skips
- Requirement: The complete affected regression inventory and the required local driver are executed on the owner's Mac as a qualifying run in which all seven readback methods execute and none is skipped, and R03 is recorded as done only after that run, the applicable documentation and workflow checks, and an independent review of the exact candidate and evidence.
- Source: U01 item 3 — "run the R03 regression, with all seven methods and no skips".
- Source: T, R03 — "Independently review the exact candidate and evidence; resolve mandatory findings. Before integration execute the complete affected regression inventory, required local driver and applicable documentation/workflow checks, retaining all failures, interruptions and environment limits."
- Source: P30 REVIEW-OUTCOME section 7 — "R03: needs the seven methods, with no skip, on the executor that runs the routine."
- Source: DSN sections 8, 9 and 11 (candidate) — the qualifying run, the inventory control MC28 and gate MR; P AGENTS — "New/worsened legacy failures block integration."
- Acceptance: The seven methods of `tests/test_static_tray_readback_v01.py` all execute in the qualifying run; a skip, an error, an expected failure or a missing method among them means that the run is not qualified and R03 stays `not_done`.
- Acceptance: The discovered test inventory equals the recorded baseline plus the approved additions, so that no test is silently missing.
- Acceptance: All failures, interruptions and environment limits of the run are retained; main's recorded macOS baseline outcomes stay visible and are compared with exact inputs; a new or worsened failure blocks R03 and integration.
- Acceptance: No expectation, threshold, limit or method body is changed to obtain the result, and GOAL's ceilings of 100,000 operations and 30,000 ms are unchanged.
- Acceptance: A fresh-context independent review accepts the exact candidate and its evidence, or its mandatory findings are resolved and re-reviewed, before R03 is recorded as done (REQ-020).
- Acceptance: The record of R03 carries the label of REQ-007.
- Depends on: REQ-006, REQ-007, REQ-012

### REQ-014 — C271 is integrated into main through a reviewed pull request under the lease (R04)
- Requirement: C271 is integrated into main only after R03 is done, through a reviewed pull request that is merged without force by an agent holding the main-integration lease, and R04 is recorded as done only after the actual resulting main is verified.
- Source: U01 item 3 — "integrate into main (R04)"; U01 item 4 — the reviewed pull request and the main-integration lock.
- Source: T, R04 — "In a later phase acquire verified expected-head ownership, conditionally integrate the reviewed candidate, verify actual main and observe branch disposition with retained history."
- Source: P PROTOCOL section 7 — the integration order, the lease, the readback and the resulting-main checks; OK-ENG-009.
- Source: P30 REVIEW-OUTCOME section 7 — "R04 therefore needs a reviewed decision on the selection rule"; P31 PHASE.json A7.
- Source: DSN section 8 (candidate) — "R04 classifies this change under OK-ENG-009 section 3, items 2 and 4, with exact inputs."
- Acceptance: The pull request that is merged is reviewed against the main head observed at that time, and records its exact head, its changed files, the executed checks with their observed results, the known failures and the unmet gates; pull request #274 leaves draft only for this review.
- Acceptance: The lease is acquired by verified expected-head compare-and-swap before the first write to main and is released after the last; the merge is conditional on the expected head and is not forced.
- Acceptance: The actual merge commit and tree are read back from the remote, and the checks that apply to the resulting main are executed on it and recorded with the executor's identity, with failures retained and Mac results labelled.
- Acceptance: Main's ordinary local routine after integration behaves as the adopted design's selection rule states, and the record of the resulting main says so with exact inputs; if the adopted design leaves that rule open, R04 does not start until a reviewed decision on it is recorded.
- Acceptance: A change that the integration makes to the outcomes of main's ordinary local routine is classified in R04 under OK-ENG-009 with exact inputs, as the adopted design requires, and is not decided in advance.
- Acceptance: Main's dated entries for C271 in `STATUS.md` and `docs/workflow/CURRENT.json` are replaced by the state that C271's records then hold; the disposition of the C271 branch is observed and its history is retained.
- Depends on: REQ-009, REQ-013, REQ-015

### REQ-015 — The six files changed on both sides are reconciled by meaning
- Requirement: The six files that C271 and main both changed (`STATUS.md`, `docs/README.md`, `docs/workflow/CURRENT.json`, `docs/workflow/memory.json`, `tools/check_local.py` and `tests/test_local_checks.py`) are reconciled by meaning so that the purposes of both sides survive, at the point where the adopted design places that reconciliation and in R04 at the latest.
- Source: U01 item 3 — "reconciling the six files that conflict with main".
- Source: MCF — the six files, the dry merge (a content conflict in five; `docs/README.md` merges cleanly), and "Both purposes, not one side chosen over the other".
- Source: DSN section 11 (candidate), gate MB — "This contract moves the branch-side merge earlier, because MI and MP need main's files. Integration into main, and its checks, stay in R04."
- Acceptance: After the reconciliation the driver and its tests keep C271's readback-configuration bindings and its process and environment controls, and keep the migration's larger set of instruction files and inputs copied into validation workspaces with its inventory tests; the tests of both pass.
- Acceptance: The two `CURRENT.json` versions, the two `memory.json` additions and the additions to `STATUS.md` and `docs/README.md` are each reconciled by meaning; neither side is taken wholesale over the other.
- Acceptance: The overlap is measured again against the main head observed at that time; a file that has come to overlap since is reconciled in the same way, and the new measurement is a dated addition that leaves MCF unchanged.
- Acceptance: The reconciliation is independently reviewed (REQ-020), and where it is done on the C271 branch before R04 it writes nothing to main.
- Depends on: REQ-004, REQ-009

### REQ-016 — C271 is closed truthfully (R05)
- Requirement: C271 is closed only when R01 to R05 are each recorded as done on actual evidence, the integration and the resulting main are verified and the local scope completion is reached, and its closing records state what the closure rests on.
- Source: U01 item 3 — "close C271 (R05)".
- Source: T, R05 — "Keep parent and scope issue open until every requirement, integration and final delivery gate passes."
- Source: DRC — "In local mode the final delivery gate of the parent is the local scope completion of current main's HANDOFF: all task acceptance, verified integration and resulting main, observed branch and worktree disposition, and a closing report."
- Source: P PROTOCOL section 7 — the closing paragraph and the rule for deleting a completed branch; P HANDOFF (local scope completion).
- Acceptance: `task.json` records each of R01 to R05 as done with its evidence and cites the verified implementation and merge commits; the wording of R01 to R05 is unchanged.
- Acceptance: The closing report and main's concise `STATUS.md` and `CURRENT.json` entries state that R03 was met on macOS results under the adopted macOS contract, and name the Linux gates that remain unmet (REQ-007, REQ-008).
- Acceptance: Issue #273 is closed, and the final state of pull request #274 is recorded, only after all of the above.
- Acceptance: The disposition of the C271 branch and of its worktree is observed; a branch is deleted only after the checks that PROTOCOL section 7 requires, and a deletion that is unavailable is recorded as pending with the exact action for the owner.
- Acceptance: No new ChatGPT Library ZIP is required for the closure unless the owner requires one; earlier handoffs, receipts and gates keep their bytes and their interpretation.
- Depends on: REQ-014

### REQ-017 — The approved P29 requirements document reaches main by one of two routes
- Requirement: The approved requirements document of the P29 publication reaches main either through its own reviewed pull request from the TRD branch, at any time the owner directs, or together with C271's integration; neither route is a precondition of any C271 phase.
- Source: U01 item 4 — "Optional, any time: merge the TRD branch into main. It's tiny and unrelated to C271's code." and "It could also simply wait for C271's integration, because the C271 branch already carries the same TRD file."
- Source: G and TB — the TRD branch is main plus one commit that adds the TRD file and regenerates `TRDs/INDEX.md`; the file is the same Git blob on the TRD branch and on the C271 branch.
- Acceptance: By either route main ends with `TRDs/trd_c271-p29-exact-publication-in-local-mode_2026-11-25.md` byte-identical to the approved revision 2 of TRD-20261125-CE424ADD, SHA-256 `063e8e1a88ef7224420c34dbdb92d2a25b4365a96962ad0e834951b652ff516b`.
- Acceptance: Main's `TRDs/INDEX.md` is then the TRD tool's regenerated index of the documents that are on main, and is not edited by hand.
- Acceptance: Whichever route comes second finds the file on main unchanged and adds neither a second copy nor a conflicting index.
- Depends on: None.

### REQ-018 — A pull request for the TRD branch is opened only on the owner's direction
- Requirement: No pull request for the TRD branch is opened or merged without the owner's explicit direction, and a directed one follows the same rules as every merge into main.
- Source: U01 item 4 and its closing question — "Should I open a pull request for the TRD branch now, or not yet?" The invocation leaves the question unanswered.
- Source: P PROTOCOL section 7 — the lease, the conditional merge, the readback and the resulting-main checks.
- Acceptance: Until the owner directs it, the TRD branch stays on the remote as it is and no pull request exists for it.
- Acceptance: A directed pull request is reviewed and is merged without force, on the expected head, by the holder of the main-integration lease; the resulting main is read back, its documentation check is recorded, the lease is released, and the disposition of the TRD branch is observed.
- Acceptance: A merge of the TRD branch changes none of C271's code or records; the C271 phases that follow read main's new head before they act, and cite it.
- Depends on: REQ-009, REQ-017

### REQ-019 — The owner's decision points are explicit and recorded
- Requirement: At each point where the owner's decision is needed, the owner is told what is asked, what the decision authorizes and what it does not, and the reply is recorded word for word; between those points nothing is required of the owner.
- Source: U01 items 1, 2 and 4 — "Nothing is needed from you until it reports."; "Then your decision"; "Optional, any time".
- Source: P30 and P31 records — the owner's replies are recorded word for word, with how they were received and the scope they select.
- Acceptance: The decision points are: the adoption of the reviewed design; the selection of each later phase; each approval that the adopted design requires of the owner, such as a download; and the direction to open a pull request for the TRD branch.
- Acceptance: Each recorded decision has the question, the reply, the date, how it was received and its scope.
- Acceptance: No decision is inferred from silence, from elapsed time, from an earlier reply, or from the approval of a document or a plan.
- Depends on: None.

### REQ-020 — Independent reviews are made by a reviewer with fresh context
- Requirement: Each independent review that this document or the adopted design requires is made by a reviewer with fresh context that writes nothing to the repository, and a phase whose required review is missing does not pass.
- Source: T, R03 — "Independently review the exact candidate and evidence; resolve mandatory findings."
- Source: P31 PHASE.json — "Reviewers are read-only workers with fresh context; they write only inside the working evidence directory."
- Source: P AGENTS — "Use actual subagent tools/verified model inheritance where supported"; "Invent no workers/settings."
- Acceptance: Each review record names the exact candidate commit, the reviewer's provenance, the verdict and every finding with its severity.
- Acceptance: A mandatory finding is resolved and the changed candidate is reviewed again before the phase passes; both versions are retained.
- Acceptance: If no independent reviewer can be obtained, the phase is recorded as not passed, and its author's own reading is not recorded as a review.
- Depends on: None.

### REQ-021 — No requirement is waived and no unrun check is claimed
- Requirement: No scientific, test, review, integration or evidence requirement is waived or weakened by this sequence, and no check that was not run is reported as run or passed.
- Source: P AGENTS — "Select checks for actual scope"; "Claim no untested destination, universal numerical accuracy, unrun benchmark/job or whole-product coverage from a small corpus."; "Do not wait for hosted CI, retry blocked jobs or enable paid execution."
- Source: P30 session checkpoint — the test and environment facts that "stay visible and unchanged".
- Source: U01 — the Linux gates "stay recorded as unmet".
- Acceptance: Every phase record lists the checks executed, with their observed results and the executor, and the checks not run, with the reason.
- Acceptance: The facts recorded as open stay visible until a recorded run changes them: the routine run on the resulting main recorded as failed, 16 pending external cases, the visual profile not prepared, and `--full`, `--force-agent`, Linux validation and hosted CI not run.
- Acceptance: No hosted run is started or awaited, and nothing is paid for.
- Acceptance: A macOS result is not reported as release acceptance, as whole-product coverage, as a qualification of another destination, or as the completion of H22, C260, C221 or the product.
- Depends on: None.

### REQ-022 — A phase that cannot pass stops as an honest partial phase
- Requirement: A phase that cannot reach its acceptance stops with its candidate and evidence retained, the precise blocker recorded and one exact next action, and neither it nor a later phase is reported as complete.
- Source: P AGENTS — "Never substitute an easier demonstration for an unmet goal."; "Timeout proves neither termination nor failure. Never replay blindly or force-move an old tree."
- Source: T, R03 — "retaining all failures, interruptions and environment limits"; P PROTOCOL section 8.
- Acceptance: The task stays `in_progress` or `blocked`, with its branch retained and pull request #274 unmerged.
- Acceptance: No skip is added, no method is dropped and no expectation is changed to get past the blocker.
- Acceptance: An interrupted or uncertain write is reconciled against the actual state before any retry, and no ref is forced.
- Acceptance: A later phase starts only after the blocked phase's acceptance is reached, or after the owner directs a different route.
- Depends on: REQ-005

### REQ-023 — The C271 branch, pull request and issue keep their state until their gates
- Requirement: Until R04 the C271 branch is retained and updated only without force, and pull request #274 stays open, draft and unmerged; issue #273 stays open until the closure of REQ-016.
- Source: T, R05 — "Keep parent and scope issue open until every requirement, integration and final delivery gate passes."
- Source: P PROTOCOL section 7 — "Retain unfinished branches; unfinished work is not cleanup."; "never force refs, disable checks or widen authority".
- Source: P31 session checkpoint — "Branch retention: retained for unfinished C271."
- Acceptance: After each phase before R04 the remote shows the C271 branch at that phase's closing commit, reached without a forced update, pull request #274 open as a draft, and issue #273 open.
- Acceptance: No branch is deleted and no history is rewritten before the checks of REQ-016.
- Depends on: None.

## Decisions

- D01 — One document for the whole ordered list. U01 gives the list as one answer to what needs to be done next, so one document carries it. The document covers several phases and selects none: REQ-003 keeps each phase's selection with the owner, and the approval of this document is the approval of the requirements only.
- D02 — U01 is an agent-written status statement that the owner supplied. Its statements are captured as requirements because the owner made it the subject of this document. They are settled by the owner's approval of this document, not by this capture. Each checkable statement was compared with the repository; the table "U01's statements checked at capture" gives the result. None was contradicted. Two are simplified, and this document states the precise form (D06, D08).
- D03 — The adopted design governs the phases; the candidate is context. The design is still under review at capture and may change, so this document does not restate it: while this document was being written, the second review rejected revision 2 and revision 3 replaced it. Where a requirement names the candidate's gates, sections or labels, it does so for orientation and says "candidate". The adopted revision applies to the content of the phases without a revision of this document. This document is revised and approved again, before the affected phase, only if the adopted design contradicts one of its requirements: for example the order of U01's five outcomes, the macOS label, the unmet Linux gates, the seven methods without a skip, or the lease and the reviewed pull request for main.
- D04 — "Adopting it authorizes the next phase" is read narrowly. U01 says "the next phase", in the singular, and "each step is a separate phase". P31 records that each later step needs its own selection, and the candidate says that each gate is separately selected. REQ-003 therefore gives the adoption one phase, requires an explicit selection for every later one, and reads an unclear direction as selecting only the single next phase. A direction of the owner that names several phases explicitly is the owner's to give and is recorded as given.
- D05 — Two acts are called adoption. C271-P31 closes with a Director's adoption record that is "design only, no executable authority" (P31, A9). U01 makes the owner's decision to adopt the gate for any implementation. REQ-001 and REQ-002 require both, in that order: the recorded result of the review, then the owner's decision. The Director's record alone starts nothing.
- D06 — U01 has five steps, and the candidate has seven gates after its design gate. The table "U01's steps beside the candidate design's gates" pairs them as this document reads them; it is not normative. REQ-006 fixes the order of U01's five outcomes, and REQ-003 and REQ-005 make every gate of the adopted design its own phase, so the requirements hold for either count.
- D07 — When the six files are reconciled. U01 lists the reconciliation under R04, and MCF placed it "after R03". The candidate moves the branch-side merge of main earlier, before the implementation, "because MI and MP need main's files", and keeps the merge into main and its checks in R04. REQ-015 requires the reconciliation by meaning and its independent review, sets R04 as its latest point and leaves the timing to the adopted design. REQ-009 holds in both cases: no C271 phase writes to main before R04.
- D08 — U01 speaks of "the six files that conflict with main". Precisely, six files were changed on both sides; a dry merge found a content conflict in five of them and merged `docs/README.md` cleanly (MCF). REQ-015 covers all six and requires the overlap to be measured again, because main or the branch may have moved by then.
- D09 — R03 on the Mac, and closure with the Linux gates unmet. R03 asks for the complete affected regression inventory and the required local driver before integration. In local mode the executor of that driver is the owner's prepared environment (P, AGENTS and OK-ENG-006), and P30 gives this as route C's reason. Reaching R03 on macOS results, and closing C271 while H0 and H1 of the Linux contract, N34 and N57 stay unmet, is therefore the consequence of the route the owner chose, and U01 states it. REQ-016 requires the closing records to say so plainly. The wording of R03 to R05 is unchanged, and DRC governs how R05 applies in local mode.
- D10 — The pull request for the TRD branch. U01 calls the merge optional and gives two routes. Its closing question asks the owner which, and the invocation leaves it unanswered. This document sets the conditions for both routes (REQ-017) and requires the owner's direction before any pull request (REQ-018). It records no direction. One fact bears on the choice: this document is not on the TRD branch, so a pull request opened from that branch as it stands brings main the P29 document and an index without this one.
- D11 — Left to implementation planning, within the requirements: the names of the phases in C271's sequence; the names and places of their records and of the working evidence beside the clone; which session carries out each phase, and with which workers and reviewers, provided each reviewer has fresh context; whether one plan or several are made from this document; whether and where this document is committed; the comments on pull request #274 and issue #273 that accompany each checkpoint, which PROTOCOL section 7 governs; and the checks that apply to each changed file beyond those named here, which the AGENTS check table governs. None of these changes what the owner receives or how success is recognized.
- D12 — This document is a requirements source, not a second ledger. C271's `task.json`, its requirements and plan files and its session checkpoints remain the record of progress. A phase cites this document by its identifier, revision and SHA-256, and copies none of its requirements into C271's records as new task requirements.

## Open questions

None.

## Not yet specified

None.

## Assumptions

- Accepted: In U01 item 3, "this Mac" is the owner's machine that holds the persistent clone and the C271 worktree. C271's records identify it as macOS 26.6.2 on arm64 with Homebrew's CPython 3.12.13 (P30 and P31 session checkpoints). Each phase observes the host again; the recorded versions are not requirements.
- Accepted: In U01 item 1, "The P31 review" is the independent review of the design by the same fresh-context reviewer, at whichever revision it has reached. At capture its recorded next step is the re-review of revision 3 (P31, `REVIEW-DISPOSITION.json`).
- Accepted: In U01 item 4, "the TRD branch" is `work/c271-p29-trd-record`, and "the same TRD file" is the approved revision 2 of TRD-20261125-CE424ADD (G, TB).
