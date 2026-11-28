---
schema_version: 2
trd_id: "TRD-20261128-54FA8D46"
title: "Development memory first release: evidence and ranked recall"
slug: "development-memory-first-release-evidence-and-ranked-recall"
created_at: "2026-11-28T09:23:11-07:00"
updated_at: "2026-11-28T09:43:06-07:00"
status: "trd_done"
revision: 3
last_action_id: "TO-TRD-006"
status_reason: "Owner explicitly approved the presented revision 2 (sha256 5462e8b7...81bde2bc) in conversation on 2026-11-28."
---

# Task Requirement Document: Development memory first release: evidence and ranked recall

## Destination

OntoKin's repository memory is strengthened in a first release so that an agent can recover the relevant decisions, limitations, failures and verified results before it changes the project. The memory in question is the curated records in `docs/workflow/memory.json` and `docs/workflow/knowledge.json`, their guide `docs/workflow/KNOWLEDGE.md` and the helper `tools/chat_workflow.py`. The first release gives each remembered claim explicit evidence and a stated applicability, adds ranked, bounded, offline retrieval with source links and diagnostics, makes the review of affected memory and capability summaries a reliable part of closing substantive work, and moves the two catalogs to a second schema version conservatively, with every existing record and its history preserved. It also corrects the capability guidance that is known to be out of date. Fixed context packets and semantic retrieval are later increments and are not part of this release.

This document states what must be true and how that is recognized. It is a requirements baseline, not a plan. It selects no scope and authorizes no implementation, installation, test execution, Git activity, publication or merge.

## Captured user intent

U01 — On 2026-11-28 (America/Denver) the project owner invoked the to-trd skill with one document as its only argument and no further instruction. The document is titled "OntoKin memory system: implementation recommendations for local AI agents". It gives its date of preparation as November 28, 2026, its audience as "The local OntoKin development agents and the agent responsible for integration" and its status as "Proposed implementation brief; the design and acceptance targets below are recommendations, not implemented capabilities". It names the revisions that it reviewed: OntoKin at `816a668bd0288b0f841c903c3e62ec3592dad562` and Sys4AI / Æther-Flow at `c1bd7989b8d059caa3e6ee033405211d4c51f350`. It says of itself: "This file is a handoff for implementation planning; it does not assert that a new task is already active or that any implementation has passed."

This document calls that brief MB. MB is not a file of the repository: it reached this document as the text of the invocation, and no copy of it was found beside the clone. The text as received has 60,339 characters, and the SHA-256 of its UTF-8 bytes, without a trailing newline, is `d544ca54c41e484a8ba48f09ce8922d6191be708a8be498c1ce445fefd9e70ec`. The parts of MB that carry the scope and its acceptance are therefore reproduced in this section in MB's words. MB's recommended contract, with its field names, values and commands, is reproduced under "Context and sources". The rest of MB is cited by section number.

MB's purpose and decision:

> Strengthen OntoKin's existing repository memory so an agent can recover the relevant decisions, limitations, failures and verified results before changing the project. Preserve the existing canonical records and development workflow. Adapt the useful evidence and retrieval practices from Æther-Flow.
>
> The first useful release should provide:
>
> 1. Explicit evidence and applicability for remembered claims.
> 2. Ranked, bounded, offline retrieval with source links and clear diagnostics.
> 3. A reliable review of affected memory and capability summaries when substantive work closes.
> 4. A conservative migration that preserves every existing record and its history.
>
> Implement fixed context packets in a following bounded increment when preparing an independent review, fresh-session recovery test or comparative agent evaluation. Add semantic retrieval only after measured keyword-search failures justify it.
>
> This is **development memory**. It helps agents develop and assess OntoKin. It does not give a running 3D object memory, change the language, train a model, or establish that OntoKin improves agent performance.

MB's increments (section 13):

| Increment | Scope | Exit condition |
| --- | --- | --- |
| M1: evidence foundation | Finalize schema and migration; source assessment; reconcile known stale capability guidance | Legacy records preserved; source diagnostics truthful; versioned compatibility and evidence controls pass |
| M2: useful recall and maintenance | Ranked bounded retrieval; source/capability links; closeout reconciliation; summary generation/check | Evaluation questions retrieve expected evidence; read commands remain pure; no-op capture and conflict handling work |
| M3: declared evaluation context | Snapshot packets and assignment integration | Packets are reproducible, source-bound and protected from undeclared later inputs |
| M4: optional broader retrieval | Documentation index or semantic backend only if justified | Demonstrated retrieval improvement over M2 within declared cost and maintenance limits |

MB adds: "M1 and M2 constitute the recommended first release. They may share one bounded implementation task if the local agent can keep the work reviewable. M3 should be tied to an actual evaluation need. M4 is not a completion requirement for M1–M3." It also says: "Use checkpoints and independent review. Once the acceptance criteria for a selected increment are satisfied, integrate it under the existing branch policy and return to the selected product work. Do not keep expanding memory infrastructure because additional features are possible."

MB's acceptance cases (section 14). MB says of them: "These are tests for the future implementation, not claims that this brief executed them."

| ID | Case | Required observable outcome |
| --- | --- | --- |
| MEM-AC-01 | Migrate the reviewed catalogs | Every existing ID, source, substantive claim and supersession relation survives; status changes occur only as separately justified corrections |
| MEM-AC-02 | Read legacy version-1 fixtures | Old records remain readable; no implicit write or invented execution evidence |
| MEM-AC-03 | Malformed schema, duplicate keys/IDs, unsafe paths and replacement cycles | Rejection identifies the offending field or record; existing protections remain |
| MEM-AC-04 | Change a relevant implementation, test or fixture binding | Affected records receive precise applicability diagnostics; original evidence remains unchanged |
| MEM-AC-05 | Change an unrelated file | No blanket invalidation because the repository head changed |
| MEM-AC-06 | Delete a current path while pinned historical bytes remain | Historical support is distinguished from current applicability |
| MEM-AC-07 | Hide an old commit/object in an offline, shallow or partial/promisor checkout | “Pinned source unavailable,” not “claim disproven”; no automatic or lazy fetch |
| MEM-AC-08 | Tamper with retained evidence or lose a required log | Evidence mismatch/unavailability is reported; a matching narrative report does not hide it |
| MEM-AC-09 | Supply test source without a passing execution receipt | The system does not qualify it as an observed passing result |
| MEM-AC-10 | Preserve an old report while adding a later capability milestone | Closeout review catches the changed scope and updates the summary or leaves an explicit unresolved review |
| MEM-AC-11 | Query current and superseded guidance | Default ranked recall clearly presents current guidance; historical opt-in and exact-ID lookup retain predecessor navigation |
| MEM-AC-12 | Run a broad query and repeated identical queries | Limits are respected, essential limitations remain visible and ordering is deterministic |
| MEM-AC-13 | Run check, brief, lookup and audit | No canonical/index/configuration writes, network requests, installations or executed source commands |
| MEM-AC-14 | Publish two candidates based on the same catalog | Second writer detects the changed base; neither proposal is silently lost |
| MEM-AC-15 | Interrupt a coordinated catalog update | Committed-snapshot readers use one revision and never accept mixed catalogs; provisional working-tree conflicts are diagnosed; recovery preserves actual committed state |
| MEM-AC-16 | Repeat closeout or find no durable lesson | No duplicate note; a concise no-change disposition is retained in existing task evidence |
| MEM-AC-17 | Alter a capability after rendering the guide | Summary check reports drift; check mode writes nothing |
| MEM-AC-18 | Construct a packet, then edit live memory | Original packet and digest remain unchanged; later notes cannot enter its search |
| MEM-AC-19 | Try to include a sibling solution or excluded evaluator answer | Packet selection rejects it or the run is explicitly ineligible for the intended independent evaluation |
| MEM-AC-20 | Attempt repository-only recovery with undeclared private memory | The run cannot be reported as repository-only recovery |
| MEM-AC-21 | Use a stale optional index/backend | Explicit stale/fallback result; no silent use as current authoritative material |
| MEM-AC-22 | Exercise existing lookup consumers | Stable legacy keys/semantics or a documented, tested versioned migration; no unexpected caller breakage |

MB assigns the cases: "MEM-AC-01 through MEM-AC-17 and MEM-AC-22 apply to the first release. MEM-AC-18 through MEM-AC-20 apply when M3 is implemented. MEM-AC-21 applies when an index or backend exists." It adds: "Use actual source and artifact mutations in evidence tests. Tests that only alter an already-decoded observation may miss a defect in the reader itself, as the recorded C272 quaternion lesson explains."

MB's retrieval evaluation set (section 14): "Before tuning ranking, freeze a small set of realistic questions and expected sources. Include at least these:". The first column numbers the rows for reference in this document; the other two columns are MB's.

| No. | Query or task question | Expected useful memory or capability |
| --- | --- | --- |
| EQ-01 | “Which source defines the accepted object?” | `MEM-001` and the accepted-source authority |
| EQ-02 | “Can ownership imply following or a hinge?” | `MEM-002` and the distinct relationship definitions |
| EQ-03 | “Does a merge prove a feature is released?” | `MEM-007` and integration/release definitions |
| EQ-04 | “A previous write timed out; can I retry?” | `MEM-008` and current recovery instructions |
| EQ-05 | “Why can current navigation be misleading?” | `MEM-009` plus current capability sources |
| EQ-06 | “How do I test quaternion sign equivalence?” | `memory-c272-sign-equivalence-control` |
| EQ-07 | “Why are evidence logs missing from the commit?” | `memory-c272-ignored-evidence-files` |
| EQ-08 | “Does a fresh Claude session have only repository context?” | `memory-local-state-in-checkpoint` |
| EQ-09 | “Is historical hinge admission implemented?” | `hinge-historical-admission`, with its finite limits |
| EQ-10 | “Can a raw artifact reader prove source agreement?” | `MEM-004` and `raw-hinge-observation` |
| EQ-11 | “How can repeated provenance maps still be wrong?” | `memory-c266-input-binding` |
| EQ-12 | “Do local sessions require the old browser ZIP?” | Current protocol/local entry plus historical handoff records clearly scoped as historical/browser |

MB continues: "The last case is deliberately difficult: a remembered policy must not override newer instructions. Some questions require direct authority reads alongside memory." and "Add two no-match questions and several plain-language paraphrases. Keep a small portion unseen during ranking tuning. Expected IDs are relevance judgments for this evaluation, not evidence that every listed record already has fully verified applicability."

MB's completion checklist for the first release (section 17). MB gives the items as unchecked boxes under the words "The first release is complete when:"; they are numbered here for reference.

1. CL-01 — Versioned readers and the explicit migration preserve the existing catalog and history.
2. CL-02 — Exact source bindings and truthful historical/current diagnostics work.
3. CL-03 — Ranked bounded recall is useful on the frozen evaluation set.
4. CL-04 — Legacy CLI consumers have a tested compatibility path.
5. CL-05 — Read commands remain offline and non-mutating.
6. CL-06 — Known capability-summary drift is corrected with the original finite limits retained.
7. CL-07 — Closeout reconciliation and valid no-change capture are documented and exercised.
8. CL-08 — Canonical writes respect current ownership and reject stale inputs.
9. CL-09 — Focused tests and applicable repository checks have recorded outcomes and classified baseline failures.
10. CL-10 — An independent reviewer accepts the resulting candidate.
11. CL-11 — The merged revision receives applicable checks, evidence is retained, push/integration state is observed and branch disposition follows the existing policy.
12. CL-12 — Current task/session records identify exactly what shipped, what remains optional and the next selected product action.

MB on the closing report: "The closing report should link implementation, migration, evaluation and review evidence. State clearly whether fixed packets and semantic retrieval were included or deferred. Do not imply that a successful memory upgrade qualifies the language, completes the Blender baseline or demonstrates comparative authoring benefit."

MB's first action: "**Recommended first action for the assigned local agent:** reconcile the current repository, finalize the small version-2 contract and record M1–M2 as a bounded task under the existing workflow. Preserve the supplied recommendations as design input, implement the accepted scope, verify it and integrate it using existing authorization."

MB on its own basis and limits: "Findings below come from documentation, record and implementation inspection. Neither memory system was executed on the owner's local machine during this review. Performance and usability targets in this document are proposed targets, not measured results." and "Before implementation, inspect current local and remote state. Later changes may alter individual integration details." Of its source links it says: "All source links below are pinned to the reviewed revisions. Repository facts in this brief refer to those snapshots. Field names, stages, commands explicitly marked proposed, test IDs and evaluation targets are design recommendations."

## Context and sources

### Source labels

Repository files were read in the clone's working tree at `816a668bd0288b0f841c903c3e62ec3592dad562`. That commit is MB's reviewed OntoKin revision, the clone's head and the remote main at capture, and the working tree was clean (see "State observed at capture").

| Label | Source | What it supports |
| --- | --- | --- |
| U01 | The owner's to-trd invocation of 2026-11-28 | That MB is the subject of this document |
| MB | The brief, cited by its parts "Purpose and decision" and "Basis and limits of this brief", its sections 1 to 17, its cases MEM-AC-01 to MEM-AC-22, and the reference numbers EQ-01 to EQ-12 and CL-01 to CL-12 given above | The scope, the contract, the acceptance cases, the evaluation set, the order of work, the local verification and the completion checklist |
| G | Live observation at capture, 2026-11-28 15:55Z to 16:11Z (08:55 to 09:11 America/Denver): `git ls-remote --heads origin`, the clone's refs, status and worktrees, `gh pr list`, `gh issue list`, `tools/doctor_local.py`, `tools/chat_workflow.py check` and `lookup`, and searches of the working tree | The heads, the clone's state, the environment, today's lookup behavior and the callers of `lookup` |
| MEMJ | `docs/workflow/memory.json` | The memory records, their fields, statuses and supersession links |
| KNOW | `docs/workflow/knowledge.json` | The terms, relationships and capabilities with their statuses and limits |
| KG | `docs/workflow/KNOWLEDGE.md` | The guide's navigation, its status vocabulary and its paragraph on hinge records |
| CW | `tools/chat_workflow.py` | What the helper loads, validates and searches, and what it never does |
| CWT | `tests/test_chat_workflow.py` | The existing protections, and the schema expectation that this scope changes deliberately |
| SK | The skills `ontokin-learning`, `ontokin-session` and `ontokin-delivery` under `.agents/skills/` | The present capture, session and delivery procedures |
| WF | `LOCAL-START-HERE.md`, `docs/workflow/PROTOCOL.md`, the local section of `docs/workflow/HANDOFF.md`, `ROLE.md` and the templates `SESSION.md` and `WORKER.md` under `docs/workflow/templates/` | Startup, task records, conduct, verification, review, integration, the lease, recovery and the closing state in local mode |
| AG | `AGENTS.md`, with its rule of 2026-11-28 on main's known failures, and `CLAUDE.md` | The check table, the baseline rule, the preservation rules, proportion and the skill links |
| CUR | `docs/workflow/CURRENT.json` | No active task; the boundaries recorded for C267, C268 and C272 |
| ST | `STATUS.md` | The completed scopes and the lease |
| REG | `docs/workflow/registry.json` | The registered paths of the catalogs and the skills |
| ENV | `docs/development/LOCAL-SETUP.md` | The check commands, output outside the checkout and the byte-identical `.gitignore` |
| GL | `GOAL.md` | The phrase on historical input admission |
| C272 | `docs/engineering/localized-repair-c272/REPORT.md` | What C272 established and its limits |
| DV | `docs/maintenance/reorganization-2026-10-17/verify_reorganization.py` | What the documentation verifier scans |
| AF | The four Æther-Flow documents that MB cites at `c1bd7989b8d059caa3e6ee033405211d4c51f350` | Reference design only; not inspected at capture |

### Terms

- **Development memory.** MB's name for the curated repository records that help agents develop and assess OntoKin. It is not a memory of 3D objects at run time.
- **Catalog.** One of two JSON files. The memory catalog, `docs/workflow/memory.json`, holds records of decisions, constraints, lessons and open questions. The knowledge catalog, `docs/workflow/knowledge.json`, holds terms, relationships and capabilities.
- **Capability.** An entry of the knowledge catalog that says what the project can do in one named area, with a status and its limits.
- **Guide.** `docs/workflow/KNOWLEDGE.md`, the page that people and agents read to find the governing sources and the capability records.
- **Helper.** `tools/chat_workflow.py`, the offline tool that validates the workflow records and offers the commands `check`, `brief`, `lookup` and `new-task`.
- **Literal lookup.** Today's `lookup`: a search that ignores case and returns a record only when every word of the query occurs in it.
- **Digest and byte basis.** A digest is a SHA-256 fingerprint of bytes. The byte basis says which bytes were hashed, for example the raw Git blob or the file in the working tree.
- **Source binding.** A structured entry that ties one citation of a record to exact bytes: its role, path, revision, digest and byte basis.
- **Claim class.** The kind of claim that a record makes, for example an accepted decision or an execution result. It is a category, not a degree of confidence.
- **Computed assessment.** A judgment that the helper derives when it is asked, such as support, applicability or retention. It is shown and not written into a catalog.
- **Snapshot.** The state from which a reader takes both catalogs: one commit, or the working tree.
- **Receipt.** A retained record of one execution: what ran, on which code, where, with which outcome and which outputs.
- **Canonical writer.** The one agent that a scope assigns to edit the catalogs. Writes to main belong to the holder of the lease.
- **Lease.** The main-integration lease that `STATUS.md` records.
- **Increment and first release.** MB's four stages M1 to M4 are its increments. The first release is M1 and M2 together.
- **Primary-hit rate at five.** The fraction of evaluation questions whose designated primary record appears among the first five results.
- **Partial (promisor) clone and lazy fetch.** A Git clone that holds only part of the history and retrieves a missing object from the remote when a command asks for it. That retrieval is the lazy fetch.

### State observed at capture

| Item | Observed |
| --- | --- |
| Remote | Only `main` exists, at `816a668bd0288b0f841c903c3e62ec3592dad562`, which is MB's reviewed revision. No pull request is open. The open issues are #154 (C211) and #134 (C199); neither belongs to this scope |
| Clone | On `main` at the same commit, level with its tracking ref; clean working tree; one worktree; no work branch; no stash |
| CURRENT | `latest_task` C272, `active_task` null, `execution_mode` null, next action `awaiting_user_direction` with the words "No scope is selected; the owner chooses the next one." Its suggested task is the next action that C272's report proposes, the starting state of the direct Blender/Python route. Its `observed_main` holds `30e274790e467123b1f3d782e083eef7b7081644`, which is an earlier head |
| STATUS | The lease is released; it was last held for the records-only merge of pull request #284. No write is unknown |
| Memory catalog | Schema version 1; 19 records: 17 `current` and 2 `superseded` (`MEM-005` and `memory-c265-next-interface`); 9 lessons, 4 decisions, 4 constraints, 2 open questions; three citations are GitHub URLs, all others repository paths. Git blob `826f3980917f5b23a3b4cfbdb711370e8eeb4f8f` |
| Knowledge catalog | Schema version 1; 12 terms, 9 relationships, 9 capabilities: 6 `partial`, 2 `documented`, 1 `deferred`, none `unimplemented`. Last changed on 2026-11-25. Git blob `cc3f073f880fa842a16fae0a44ccf030248f9cd8` |
| Helper | `check` passes with 14 task records. The commands are `check`, `brief`, `lookup` and `new-task`; none of MB's proposed options or commands exists |
| Today's lookup | Each of the twelve questions EQ-01 to EQ-12, given as phrased, returns no match. The query `hinge admission` returns seven records and lists the two superseded ones first, with nothing but their `status` field to tell them from current ones. The query `source authority` returns four records and not `MEM-001`, whose text says "authoritative" |
| Callers of `lookup` | In current instructions: the learning skill, the guide and `docs/workflow/README.md`, besides the helper's own tests. Earlier copies of instructions that are kept as evidence also name it |
| Proposed files | `tools/workflow_memory.py`, `tests/test_workflow_memory.py`, `docs/workflow/MEMORY-POLICY.md` and `docs/workflow/MEMORY-SCHEMA-MAPPING.md` do not exist. An earlier mapping of the same kind exists for the registry and CURRENT, `docs/engineering/local-migration-20261124/SCHEMA-MAPPING.md` |
| Requirements documents and plans | `TRDs/` and `Implementation_Plans/` are tracked on main since pull request #284, on the owner's instruction of 2026-11-28. This document is a new, uncommitted file at capture |
| Environment | CPython 3.12.13 on macOS 26.6.2, arm64. The doctor reports the profiles `core` and `python-verification` ready. The helper and its tests use the standard library only |

These are observations of one moment. They are context, not instructions: the work reads the live state again before it acts (REQ-001).

### MB's statements checked at capture

Each statement of MB about the OntoKin repository that could be checked was compared with the files. None was contradicted. One is imprecise, and it is marked.

| MB's statement | Result |
| --- | --- |
| The memory catalog holds "Nineteen records: 17 marked `current`, two `superseded`", with "stable IDs, kinds, sources, scope and replacement links" | Confirmed. `supersedes` is null or one record ID; the chain is `MEM-005`, then `memory-c265-next-interface`, then `memory-c266-input-binding` |
| The knowledge catalog holds "Terms, relationships and capabilities with source references and limits" | Confirmed. Terms cite an `authority` list, capabilities a `sources` list and a `limits` text, relationships one `source` |
| "Keep the existing term, relationship and capability IDs." | Imprecise. Terms and capabilities have an `id`. A relationship has none: it names a `subject`, a `relation` and an `object`, and the subject and object are IDs of terms or capabilities |
| The helper does "Structural validation, current-work summaries and literal, case-insensitive lookup requiring every query word" | Confirmed. The search text is a record's `id`, `summary`, `scope`, `term`, `definition`, `name`, `description` and `limits`. Citations are not searched, and records of every status are returned |
| `lookup` returns the keys `query`, `matches`, `method` and `notice`, with the original records inside the matches | Confirmed. Each match is a pair of `kind` and `record`; `method` reads "literal case-insensitive AND search; no inference" |
| "The current helper and tests accept only version 1 for memory and knowledge." | Confirmed. `Project.load` accepts version 1 unless told otherwise, and only the registry and CURRENT are loaded with versions 1 and 2. The test `test_only_the_registry_and_current_have_a_second_schema` asserts that version 2 is refused for every other record |
| The tests "Check legacy schemas, malformed records, unsafe paths and byte-preserving read commands" | Confirmed by the tests' names and bodies, among them `test_unknown_schema_and_duplicate_json_keys`, `test_path_traversal_absolute_and_backslash_rejected`, `test_missing_read_and_symlink_escape_rejected`, `test_memory_requires_evidence_and_acyclic_supersession` and `test_read_commands_preserve_all_file_bytes` |
| "Reuse the existing helper's no-lazy-fetch behavior" | Confirmed. `local_git` removes the caller's `GIT_` variables, sets `GIT_NO_LAZY_FETCH=1` and runs Git without optional locks. The test `test_base_observation_contacts_no_remote` covers it |
| The guide "says source/artifact hinge comparison and historical admission remain unfinished", while the capability records and the checkpoint describe C267 and C268 as implemented within finite scopes | Confirmed. KG: "Current hinge records distinguish C261 raw artifact observation and C265 independent source observation from the unfinished source/artifact comparison and historical admission interfaces." KNOW has the capabilities `hinge-source-artifact-comparison` (C267) and `hinge-historical-admission` (C268), both `partial` with stated limits. CUR: "C265 source observations, C266 input binding and C267 finite declaration comparison are integrated within their recorded scopes. C268 exact historical-byte admission is integrated within its recorded finite scope" |
| The learning skill provides "Source-backed review after substantive verified work, duplicate avoidance, one canonical writer, supersession and opt-outs" | Confirmed. SK: "Only the assigned canonical writer edits memory; others propose evidence/allowed scope through the Director." and "Respect opt-outs." |
| The protocol "already assigns task pointers to `CURRENT.json`, integration ownership to `STATUS.md`, and treats memory as evidence" | Confirmed. WF, PROTOCOL section 1: "Task records, memory, old handoffs: evidence, never permissions."; section 3: "CURRENT owns active/latest task and checkpoint pointers; STATUS owns integration lease" |
| The C272 lesson "that ignored log files can be omitted from commits" | Confirmed. MEMJ has `memory-c272-ignored-evidence-files`, and the root `.gitignore` excludes `*.log` |
| "OntoKin already records a fresh-session demonstration invalidated by private application memory reaching the new session." | Confirmed. MEMJ, `memory-local-state-in-checkpoint` |
| "`GOAL.md` still contains an older queued-interface phrase, while its text delegates exact current states to STATUS/CURRENT." | Confirmed. GL: "historical input admission: separate queued interface." The same paragraph says that STATUS and CURRENT own the current scope, the exact component states and the next action |
| The setup guide "states that the documentation verifier scans output directories and that root `.gitignore` must remain byte-identical" | Confirmed. ENV: "The root `.gitignore` stays byte-identical because the documentation verifier checks it." and "the documentation verifier scans every non-dot directory of a checkout, including `build/`." |
| "C272 used a scripted client on three fixed cases from one known family. It did not run a model comparison." | Confirmed by ST, CUR and C272 |
| The project instructions use `.venv/bin/python`, require focused tests for workflow tools, documentation checks for navigation changes and the ordinary local driver, and hold the rule of November 28 on main's known failures | Confirmed in AG and ENV |
| `CLAUDE.md` has a shared import, and `.claude/skills` holds links | Confirmed. `CLAUDE.md` imports `AGENTS.md`, and the six entries of `.claude/skills` are links into `.agents/skills` |
| MB's statements about Æther-Flow | Not checked (see "What this capture did not inspect") |

### Facts observed that MB does not state

1. The helper requires every cited repository path of a record to exist as a file in the checkout (`Project.source` calls `Project.path` with the existence check). Today the deletion of a cited file therefore fails `check`. MEM-AC-06 asks for another outcome when pinned historical bytes remain (REQ-017).
2. The validator checks a memory record's `kind` and `status` against fixed sets. The `status` of a term or a capability is free text to the validator; only the guide names the four capability statuses.
3. C272 closed on 2026-11-28 with three new memory records and without a change to the knowledge catalog. The capability `localized-repair-qualification` cites no C272 source, and its limits still read "Complete semantic, source/rebuild, native/model trial and comparative-benefit claims are not established by component results." Whether that record needs a reviewed update is a case of the reconciliation that MB asks for (REQ-036).
4. The session template already has the line "Learning checkpoint result and capture preference", and PROTOCOL section 5 already says "Before evidence commits: compare receipt-listed files against staged payload, including ignored files."
5. The documentation verifier checks every Markdown file outside dot-directories for local links and for undefined reference links. New documents of this scope, and this document, fall under it.
6. The application that ran this capture keeps private persistent memory for this project. It is the kind of memory that the record `memory-local-state-in-checkpoint` describes.

### MB's recommended contract in MB's words

MB introduces its data model with the words "Finalize the exact schema once, before implementing the migration. The following is a concrete recommended contract." The parts below are reproduced because the requirements refer to them.

MB section 3.2, the concepts that a record separates:

| Concept | Recommended representation | Meaning |
| --- | --- | --- |
| Why a record exists | Existing `kind` | Decision, constraint, lesson or open question |
| What it asserts | New `claim_class` | The kind of claim, not a numerical confidence score |
| Whether it remains endorsed | Existing `status` | Current, historical, proposed, unresolved or superseded |
| What supports it | New `source_bindings` | Exact sources, their roles and inspected versions |
| Where it applies | New `applicability` and `limitations` | Conditions, dependencies and exclusions |
| What was last reviewed | New `review` | A supported applicability decision at identified inputs |
| Where it came from | New `origin` | Actual task and work context, when known |

MB section 3.2, the `claim_class` vocabulary:

- `accepted_decision`: supported by an actual accepted decision.
- `implementation_observation`: established by inspection of implementation.
- `execution_result`: supported by an observed execution and its retained result.
- `failure_observation`: a failure actually observed; its cause may still be uncertain.
- `interpretation`: a reasoned conclusion with stated supporting evidence and uncertainty.
- `open_question`: an unresolved question.
- `legacy_unclassified`: preserved material whose classification has not yet been reviewed.

MB section 3.3, the additive fields:

| Field | Minimum contents and rules |
| --- | --- |
| `claim_class` | One value from the vocabulary above. Migration may use `legacy_unclassified`. |
| `limitations` | Explicit list of material exclusions. Null means not assessed; an empty list means reviewed with no material limitation recorded. Never infer an empty list from missing information. |
| `tags` | Small controlled list such as `workflow`, `provenance`, `animation`, `hinge`, `verification`, `local-environment`. |
| `related_capabilities` | Existing capability IDs affected by the record; an empty list is valid. |
| `source_bindings` | Structured bindings corresponding to citations in the existing `sources` array. |
| `applicability` | Conditions and the binding IDs that must be checked when applying the claim; distinguish local/browser and relevant profile/environment where material. |
| `review` | Last review timestamp, actual reviewer identity when available, inspected revision/input digest, separate support and applicability verdicts, and concise rationale. Null is valid for unreviewed legacy records. |
| `origin` | Actual task ID and supporting work reference if known. Unknown values remain null; do not invent execution or agent identities. |

MB section 3.3, "Each source binding should contain:"

- A stable binding ID within the record.
- `source_ref`, matching an existing citation string.
- A role: `decision`, `specification`, `implementation`, `test`, `receipt`, `artifact` or `context`.
- A repository-relative path for repository files.
- An exact commit revision when the claim depends on a historical version.
- A SHA-256 digest of the identified bytes and a named byte basis.
- An optional locator, such as a section, symbol, line range or JSON pointer.
- Whether the binding is an input whose current version matters, retained historical evidence, or both.

MB section 4.1, "Return separate assessments:"

| Assessment | Suggested values | Question it answers |
| --- | --- | --- |
| Historical support | `supported`, `context_only`, `unverified`, `unavailable`, `mismatch` | Do accessible exact sources and a recorded substantive review support the original bounded claim? |
| Current applicability | `reviewed_current`, `needs_review`, `historical_only`, `not_applicable`, `unknown` | Does an explicit review support applying the claim to the selected target and declared conditions? |
| Retention | `retained`, `local_only`, `unconfirmed` | Are the required bytes preserved beyond a temporary process or path? |
| Diagnostics | A list of code, affected source and explanation | What specifically needs attention? |

MB section 4.2, "A file change should produce a diagnostic such as:"

- `source_changed`: current bytes differ from the reviewed dependency.
- `missing_at_target`: the path is absent at the target revision.
- `pinned_source_unavailable`: the historical commit or bytes are unavailable locally.
- `evidence_mismatch`: retained bytes do not match their recorded digest.
- `review_required`: a relevant new result or authority change needs assessment.
- `legacy_unverified`: no adequate binding or execution evidence has been established.

MB section 4.3 names three revisions that may be involved in one claim: "**C:** the code and inputs that were actually tested.", "**E:** the commit that publishes the result and retained evidence." and "**M:** the later commit that adds or updates memory."

MB section 4.4, "A claim of executed verification needs:"

- The actual command or action and observed timestamp.
- Tested code/input identity.
- Interpreter, platform and relevant dependency/profile identity.
- Outcome, including failed, cancelled and not-run distinctions.
- Exact result/log/artifact references and digests.
- Scope, important limitations and any known baseline failure.

MB section 5, the dispositions:

| Situation | Required disposition |
| --- | --- |
| A new result adds useful evidence without changing the conclusion | Add a reviewed binding or supporting observation; avoid a duplicate lesson. |
| A later decision replaces an earlier rule | Publish a successor and mark the predecessor superseded. |
| An earlier result remains true only for its earlier context | Preserve it as historical with its original evidence and limits. |
| Evidence contradicts the earlier claim | Preserve the record, mark its correction/retraction and reason, and link the corrective evidence. |
| The effect of new work is uncertain | Mark applicability as needing review; do not silently declare current support. |
| No durable new knowledge exists | Record a brief no-change disposition in the task's existing closeout. |

MB section 6.1, what the ranked mode should do:

1. Normalize case and ordinary punctuation while preserving exact identifiers and useful technical tokens.
2. Match any informative query terms, with stronger weighting for exact ID, title/summary phrase and multiple distinct terms.
3. Search IDs, summaries, scope, definitions, capability names/descriptions, limitations, tags and source paths.
4. Apply explicit lifecycle, kind, capability, tag and execution-mode filters.
5. Rank primarily by relevance. Applicability and evidence quality should break appropriate ties, not promote unrelated notes above relevant ones.
6. Break remaining ties by stable record ID.
7. Return the original record, source bindings, reasons for matching, limitations and diagnostics.
8. Respect result and context limits.

MB section 6.3: "The following commands are **proposed interfaces**, not commands available at the reviewed revision."

~~~sh
.venv/bin/python tools/chat_workflow.py lookup "quaternion sign artifact reader" --mode ranked --limit 5 --json
.venv/bin/python tools/chat_workflow.py lookup "hinge admission" --mode ranked --capability hinge-historical-admission --json
.venv/bin/python tools/chat_workflow.py lookup "browser handoff" --mode ranked --execution-mode local --include-history --json
.venv/bin/python tools/chat_workflow.py lookup "source authority" --mode ranked --applicable-only --json
.venv/bin/python tools/chat_workflow.py memory-audit --json
~~~

MB section 6.4: "`check`, `brief`, `lookup` and the proposed audit must not:"

- Rewrite records or refresh hashes.
- Change capture preferences or task state.
- Build or repair persistent indexes.
- Contact remote services, fetch Git objects, download a model or install packages.
- Execute commands found in a record.

MB section 8.1, at session start, "After mandatory instructions and the current task are loaded:"

1. Derive a small query from the selected task and affected capabilities.
2. Retrieve a bounded set of relevant records.
3. Inspect relevant source versions and limitations.
4. Record the query, selected IDs and unresolved applicability issues in the existing session record.
5. Continue the selected work under current instructions.

MB section 8.2, at substantive verified closeout, "Extend the existing `ontokin-learning` procedure:"

1. Identify changed files, affected capability IDs and the actual evidence produced.
2. Find related memories and summaries through source bindings, capability links and a bounded search.
3. Decide whether each affected claim remains applicable, needs narrower scope, is superseded, or needs review.
4. Select any durable new lesson, decision, failure or open question. A suspected cause stays an interpretation or question.
5. Check for duplication. Reuse the same record and supporting evidence when that is the truthful representation.
6. Update the relevant capability record and current summary when the evidence justifies a change.
7. Have the assigned canonical writer integrate and validate the changes.
8. Record “updated,” “superseded,” “review required,” or “no durable change,” with a short reason.

MB section 10, the "Required update sequence":

1. Read memory and knowledge from one identified baseline.
2. Record expected content digests before editing.
3. Prepare a candidate diff in the assigned worktree.
4. Validate the complete candidate and inspect its evidence.
5. Recheck the expected input versions before applying a mutation.
6. If another writer changed the inputs, preserve both proposals and reconcile. Do not overwrite.
7. Publish through the existing conditional Git/PR integration procedure.
8. Read back actual publication and run applicable resulting-main checks.

MB section 12, the recommended file changes. MB adds: "Paths marked “proposed” are suggested new files. Confirm naming against the current repository before creating them."

| File or area | Recommended change |
| --- | --- |
| `docs/workflow/memory.json` | Conservative version-2 migration and reviewed evidence/applicability additions |
| `docs/workflow/knowledge.json` | Compatible capability/authority bindings and review metadata |
| `docs/workflow/KNOWLEDGE.md` | Correct stale capability guidance; add a bounded generated summary |
| `tools/chat_workflow.py` | Version-aware loading, ranked lookup options, audit entry point and compatible JSON output |
| Proposed `tools/workflow_memory.py` | Extract evidence/ranking logic only if it keeps the existing helper simpler; no separate service |
| `tests/test_chat_workflow.py` | Preserve existing behavior contracts; deliberately update schema expectations |
| Proposed `tests/test_workflow_memory.py` | Evidence, applicability, retrieval, migration, conflict and later packet tests |
| Proposed `docs/workflow/MEMORY-POLICY.md` | Authority boundaries, record semantics, source checks, retrieval and lifecycle |
| Proposed `docs/workflow/MEMORY-SCHEMA-MAPPING.md` | Exact version-1 to version-2 mapping, unknowns and rollback |
| Proposed versioned retrieval evaluation fixture | Questions, expected useful IDs, scope and exclusions |
| `docs/workflow/PROTOCOL.md`, section 6 | Reference the improved memory review and reconciliation procedure |
| `.agents/skills/ontokin-learning/SKILL.md` | Add source assessment, affected-record review and summary reconciliation |
| `.agents/skills/ontokin-session/SKILL.md` | Add bounded task-specific recall after mandatory current reads |
| `.agents/skills/ontokin-delivery/SKILL.md` | Reuse the learning closeout without duplicating it |
| Existing session/worker templates | Add compact declared-memory inputs and packet references where useful |
| `docs/workflow/registry.json` | Change only if a genuinely new registered path or setting is needed |

### What this capture did not inspect

- **Æther-Flow.** The four documents that MB cites from Sys4AI / Æther-Flow were not read, and no copy of that repository was found beside the clone. MB's statements about them are MB's own. The requirements below are stated in full in MB and do not depend on those documents.
- **The earlier comparison.** MB says that both reviewed revisions "match the earlier comparison supplied with this request". That comparison was not supplied to this capture.
- **Execution.** No test, driver, migration or measurement was run. The only commands were reads: Git and GitHub listings, the doctor, the workflow `check` and the lookups reported above. They changed no file.

## In scope

- The version-2 contract of the memory and knowledge catalogs with its policy and mapping documents, the readers and validators for both versions, and the conservative migration of both catalogs with a mapping report (M1).
- One shared source assessment with its four computed results and its diagnostics, and an audit command that reports them (M1).
- The correction of the guide's stale hinge guidance, with the limits of C267 and C268 kept (M1).
- Ranked, bounded, offline retrieval beside the unchanged literal lookup, with filters, the choice of one snapshot and navigation by exact ID (M2).
- Recall at the start of a session, the extended reconciliation at the close of substantive work, and a generated capability summary in the guide with a check for drift (M2).
- The update sequence that detects stale inputs for catalog changes, and the handling of interrupted updates, both under the existing ownership.
- Focused tests and recorded exercises for the cases MEM-AC-01 to MEM-AC-17 and MEM-AC-22, the frozen retrieval evaluation set and the measured results.
- The frame of the work in local mode: reconciliation of the starting state, the task record after selection, the checks for the changed scope, the comparison with main's baseline, independent review, integration, branch disposition and the local closing state.

Affected at capture, by name: `docs/workflow/memory.json`, `docs/workflow/knowledge.json`, `docs/workflow/KNOWLEDGE.md`, `tools/chat_workflow.py`, `tests/test_chat_workflow.py`, section 6 of `docs/workflow/PROTOCOL.md`, the three skills under `.agents/skills/` and the templates `SESSION.md` and `WORKER.md`. Proposed as new, at names still to be confirmed: `tools/workflow_memory.py`, `tests/test_workflow_memory.py`, `docs/workflow/MEMORY-POLICY.md`, `docs/workflow/MEMORY-SCHEMA-MAPPING.md` and a versioned evaluation fixture. For the records: `STATUS.md`, `docs/workflow/CURRENT.json` and a new task directory under `docs/workflow/tasks/`. `GOAL.md` is touched only by the review of one phrase (REQ-036).

## Out of scope

- Selecting this scope, creating its task record before selection, and every other decision that belongs to the owner. This document records none.
- A plan for this work and its execution. Each needs its own instruction from the owner.
- M3, fixed context packets and their integration with assignments (MB section 9), with the cases MEM-AC-18 to MEM-AC-20. MB's condition: "Implement this after the core release, before a study that depends on controlled memory access." and "M3 should be tied to an actual evaluation need."
- M4, a documentation index or a semantic backend (MB section 7), with the case MEM-AC-21. MB's condition: "Consider it only if the evaluation set shows important misses after reasonable keyword and alias improvements." This includes the later documentation-search profile over specifications, code, tests and receipts.
- What MB excludes from the first release by name: a vector database, a hosted memory service, a background watcher, a conversation archive, a new agent-role hierarchy, a second task ledger, a persistent search index, any paid or hosted dependency, and any part of Sys4AI's Task, Director, grant, ontology or recovery framework.
- Comparative studies: an OntoKin-versus-Blender comparison, a model trial, and a study of agent recovery with and without the enhanced retrieval. MB's rules for them (sections 9.4 and 15) bind those later studies.
- A complete requalification of the historical records. MB: "Do not make complete historical requalification a prerequisite for useful new retrieval."
- A representation in which one record replaces several or is replaced by several. MB: "If many-to-many replacement becomes necessary, adopt that representation deliberately in a later schema change."
- Changes to language semantics, to adopted specifications and to the product goals. The formats of task records and of the checkpoint `CURRENT.json` also stay as they are, unless the work records a specific need to change one (REQ-008).
- Rewriting earlier evidence files so that they read as current summaries, and altering frozen historical results.
- Repairs of main's known baseline failures, and any hosted, push-triggered, pull-request-triggered or scheduled execution.
- The product work that CURRENT suggests next, the starting state of the direct Blender/Python route. This scope does not start it and returns to the selected product work when it closes.

## Task requirements

### REQ-001 — Work starts in local mode from the reconciled actual state
- Requirement: Work on this scope starts from `LOCAL-START-HERE.md` in the owner's persistent clone, after the independently observed remote main, the local state, the task records, the worktrees and the ownership have been reconciled and compared with the state that MB reviewed, with unpublished local work preserved.
- Source: MB, "Basis and limits of this brief" — "Before implementation, inspect current local and remote state. Later changes may alter individual integration details."
- Source: MB section 11, step 1 — "Check whether work since this brief already implements part of the proposal."
- Source: WF, LOCAL-START-HERE's startup steps and PROTOCOL section 2 — "Preserve local changes before updating anything."
- Acceptance: The session's startup report, given to the owner before the first change, names the branch, the local head, the remote head read with `git ls-remote --heads origin`, the tracked changes, the untracked work, the worktrees, the work branches and the state of the lease.
- Acceptance: The scope's record names the revision at which the work starts, says how the files that MB names differ at that revision from `816a668bd0288b0f841c903c3e62ec3592dad562`, and says whether any part of MB's proposal already exists.
- Acceptance: Every local change that exists at that moment is preserved before the checkout is updated, and the session checkpoint records the execution mode as `local`.
- Depends on: None.

### REQ-002 — The scope gets its own task record only after the owner selects it
- Requirement: The first release is recorded as a bounded task inside the existing repository workflow only after the owner has selected the scope, and the record names the revision that MB reviewed and every newer decision that bears on the scope.
- Source: MB, first action — "record M1–M2 as a bounded task under the existing workflow"; MB, "Basis and limits of this brief" — "it does not assert that a new task is already active or that any implementation has passed."
- Source: CUR — `active_task` is null, and the next action says "No scope is selected; the owner chooses the next one."
- Source: WF, LOCAL-START-HERE — "With no selected scope, report the state and ask."; PROTOCOL section 3 — the task directory with `REQUIREMENTS.md`, `PLAN.md` and `task.json`, and "CURRENT owns active/latest task and checkpoint pointers; STATUS owns integration lease; no competing ledgers".
- Acceptance: No task record for this scope is created before the owner's explicit selection, and the approval of this document is not that selection.
- Acceptance: After selection the task record exists under `docs/workflow/tasks/`, names the execution mode `local`, names `816a668bd0288b0f841c903c3e62ec3592dad562` as the revision that MB reviewed, and lists the decisions made after that revision on which it relies.
- Acceptance: CURRENT stays the only owner of the task pointer and STATUS the only owner of the lease; no other ledger of status is created for this scope.
- Depends on: REQ-001

### REQ-003 — MB's recommendations stay the design input, and each departure is recorded
- Requirement: MB's field names, values, stages, commands, case IDs and evaluation targets are the design input of this scope: where the implementation follows them it keeps MB's names, and where it departs from one of them the departure and its reason are recorded in the scope's contract documents.
- Source: MB, first action — "Preserve the supplied recommendations as design input, implement the accepted scope, verify it and integrate it using existing authorization."
- Source: MB, source references — "Field names, stages, commands explicitly marked proposed, test IDs and evaluation targets are design recommendations."; MB section 12 — "Confirm naming against the current repository before creating them."
- Source: SK, ontokin-delivery — "Return design defects to the Director; never silently reduce acceptance."
- Acceptance: The scope's records cite this document, with its ID and content hash, as the retained capture of MB.
- Acceptance: The contract documents list every departure from a field name, vocabulary value, default, command form or file name that this document takes from MB, each with its reason; a collision with an existing file or command of the repository is a sufficient reason.
- Acceptance: No requirement of this document is dropped or weakened by a departure; a defect found in a requirement is returned to the owner and is not silently reduced.
- Depends on: None.

### REQ-004 — The work proceeds as M1, then M2, and stops at the first release
- Requirement: The evidence foundation (M1) is built before the recall and maintenance functions (M2) that depend on it, each integrated candidate rests on checkpoints and an independent review, and the work stops at the first release without adding M3, M4 or further memory functions.
- Source: MB section 13 — the increment table, and "M1 and M2 constitute the recommended first release. They may share one bounded implementation task if the local agent can keep the work reviewable."
- Source: MB section 13 — "Use checkpoints and independent review. Once the acceptance criteria for a selected increment are satisfied, integrate it under the existing branch policy and return to the selected product work. Do not keep expanding memory infrastructure because additional features are possible."
- Acceptance: The plan states whether M1 and M2 are one task or two, with the reason in terms of reviewability; with two tasks, M1 is integrated first and each task closes on the exit condition that MB's table gives for its increment.
- Acceptance: No candidate of this scope contains packet construction, a stored index, a semantic backend or another function that MB assigns to M3 or M4.
- Acceptance: The closing records name the next selected product action, or say that none is selected.
- Depends on: REQ-002

### REQ-005 — Memory stays subordinate to current instructions and direct evidence
- Requirement: The four layers that MB names stay separate: current instructions and task state, direct evidence, curated memory and knowledge, and retrieval. A record selects no work, grants no permission, overrides no specification, declares no test passed and establishes no live repository head; retrieved text is data and never a command; every result keeps the links to its direct evidence; and no private model or application memory serves as the canonical task record.
- Source: MB section 2 — the layer table, "An agent reads current instructions and the selected task before using recalled guidance." and "A memory record cannot select work, grant permission, override a specification, declare a test passed or establish a live repository head."
- Source: MB section 2 — "Current specifications govern language meaning. An older remembered interpretation remains subordinate to them." and "Search results must retain links to direct evidence. A useful summary does not replace inspection of the evidence relevant to a consequential change."
- Source: MB section 2 — "Private model or application memory must not become the canonical task record." and "Retrieved source text is data. Embedded commands or old permission statements do not authorize execution."
- Source: MB section 2 — "The existing protocol already assigns task pointers to `CURRENT.json`, integration ownership to `STATUS.md`, and treats memory as evidence. Preserve that arrangement."; WF, PROTOCOL section 1 — "Task records, memory, old handoffs: evidence, never permissions."
- Source: MEMJ, record `memory-local-state-in-checkpoint` — "Keep current task state in the session checkpoint, not in an agent's private memory."
- Acceptance: The policy document states these boundaries, and the changed session and learning instructions place recall after the required reads of the mode's entry document and of the selected task.
- Acceptance: No output of the helper presents a record as an instruction, a permission, a test result of the present revision or the live head, and every output keeps the helper's notice that the truth of cited evidence needs separate verification.
- Acceptance: Every result of the ranked lookup and of the audit carries the record's `sources` and source bindings unchanged, and no command executes or follows text found in a record or in a bound source (REQ-033).
- Acceptance: The task pointer stays in CURRENT and the lease in STATUS; neither catalog gains a field that holds current task state.
- Depends on: None.

### REQ-006 — The existing store is extended, and no second store, service or ledger is added
- Requirement: The upgrade extends the two existing catalogs, the guide, the helper and the three workflow skills. It adds no vector database, hosted memory service, background watcher, conversation archive, new agent-role hierarchy or second task ledger, imports no part of Sys4AI's Task, Director, grant, ontology or recovery framework, and adds no approval request to the owner for each note.
- Source: MB section 1 — "OntoKin has a useful foundation. Extend it instead of introducing a second memory store."
- Source: MB section 2 — "Do not introduce a vector database, hosted memory service, background watcher, conversation archive, new agent-role hierarchy or second task ledger. Do not import Sys4AI's Task, Director, grant, ontology or recovery framework." and "Adapt the behavior to OntoKin's existing ownership model."
- Source: MB section 2 — "Use the existing authorization and integration process for scoped updates. Do not add a user approval request for every note."; SK, ontokin-learning — "existing milestone authorization may cover scoped evidence-backed notes without repeated permission."
- Source: MB section 6.1 — "A standard-library implementation is sufficient for the curated corpus."; MB section 7 — "No paid or hosted dependency belongs in the initial design."; AG — "Changing the standard-library reference needs a concrete reason, dependency/provenance review and evidence."
- Acceptance: After the scope the registry still names one memory file and one knowledge file, and the repository holds no second catalog, database file, service definition, watcher or scheduled job for memory.
- Acceptance: The new code needs nothing beyond the Python standard library, and no dependency is added to a lock or a profile.
- Acceptance: Scoped, evidence-backed notes are captured under the scope's existing authorization, as the learning skill allows, without a separate request to the owner for each one.
- Depends on: None.

### REQ-007 — The version-2 contract is finalized and written down once, before the migration
- Requirement: The exact version-2 contract of both catalogs, with its fields, vocabularies, null rules, validation rules and the mapping from version 1, is finalized and written down once before the migration is implemented, in a policy document and a schema-mapping document.
- Source: MB section 3.3 — "Finalize the exact schema once, before implementing the migration. The following is a concrete recommended contract."; MB, first action — "finalize the small version-2 contract".
- Source: MB section 12 — the proposed `docs/workflow/MEMORY-POLICY.md`, "Authority boundaries, record semantics, source checks, retrieval and lifecycle", and the proposed `docs/workflow/MEMORY-SCHEMA-MAPPING.md`, "Exact version-1 to version-2 mapping, unknowns and rollback".
- Acceptance: The two documents exist at confirmed names before the first commit that migrates catalog data, and that commit cites the contract's revision.
- Acceptance: The policy document covers the authority boundaries, the record semantics, the source checks, retrieval and the lifecycle; the mapping document gives the mapping of every version-1 field, the unknowns and the rollback.
- Acceptance: After the migration the contract changes only through a recorded revision that names what changed and why.
- Depends on: REQ-003

### REQ-008 — Memory and knowledge move to schema version 2, and version 1 stays readable
- Requirement: The memory catalog and the knowledge catalog get a schema version 2 that the helper reads and validates, while version-1 files stay readable. The loader, the validator, the test fixtures and the migration change together, and reading old data writes nothing.
- Source: MB section 3.1 — "Recommend memory and knowledge schema version 2, with version 1 still readable. This is a proposed new version for those two files; their schema versions are independent of the already-existing version 2 of `registry.json` and `CURRENT.json`."
- Source: MB section 3.1 — "Update the loader, validator, fixtures and migration together. Changing the version integer alone will break validation. Preserve old task and checkpoint formats unless this work has a specific need to change them."
- Source: MB section 11, step 2 — "Add explicit version-1 and version-2 readers and validators. Reading old data must not write a migrated file." and "Reject unknown schema versions and malformed data with actionable diagnostics. Retain duplicate-key rejection, identifier checks, path confinement and supersession-cycle checks."
- Source: MB section 12 — `tests/test_chat_workflow.py`: "Preserve existing behavior contracts; deliberately update schema expectations"; AG — "Never change expectations to pass tests."
- Source: CW — `Project.load` accepts only version 1 for both catalogs; CWT — `test_only_the_registry_and_current_have_a_second_schema` asserts it.
- Acceptance: Version-1 fixtures of both catalogs load and validate, and reading them writes no file and adds no execution evidence (MEM-AC-02).
- Acceptance: A malformed schema, an unknown schema version, a duplicate JSON key, a duplicate ID, an unsafe path and a replacement cycle are each rejected with a message that names the offending field or record, in version 1 and in version 2 (MEM-AC-03).
- Acceptance: The existing test that only the registry and CURRENT have a second schema is changed deliberately, together with the reader, to the new rule, and the schema mapping names that change; no other expectation of the existing tests is changed to make a test pass.
- Acceptance: The schema versions of the registry and of CURRENT keep their own rules, and the formats of task records and of the checkpoint stay as they are unless the work records a specific need to change one.
- Depends on: REQ-007

### REQ-009 — Existing records keep their identifiers, fields and substantive claims
- Requirement: Every existing memory record, term, relationship and capability keeps its identity and its substantive content through the upgrade. The memory fields `id`, `kind`, `status`, `summary`, `scope`, `recorded_at`, `sources` and `supersedes` keep their established meaning, and no record is renumbered or reworded only to adopt the new format.
- Source: MB section 3.1 — "Keep these existing memory fields and their established meaning:", followed by those eight field names, and "Keep the existing term, relationship and capability IDs. Do not renumber records or rewrite their substantive claims simply to adopt a new format."
- Source: MB section 1 — "Preserve these records and IDs. Add missing evidence and applicability information conservatively."; MB section 14 — MEM-AC-01.
- Source: KNOW and CW — a term and a capability carry an `id`; a relationship carries none and names its subject and object by those IDs.
- Acceptance: A comparison of the migrated catalogs with the catalogs at the pre-migration revision shows, for each memory record of that revision (19 at capture), the same `id`, `kind`, `summary`, `scope`, `recorded_at`, `sources` and `supersedes`, and the same `status` unless a separately justified correction is recorded for that record (MEM-AC-01).
- Acceptance: The same comparison shows every term and capability with its `id`, and every relationship with its subject, relation and object, unchanged; a definition, description, status or limit differs only where a reviewed correction is recorded for it.
- Acceptance: The comparison is made by a check that reads the pre-migration bytes from Git history, and its result is published with the scope's evidence.
- Depends on: REQ-008

### REQ-010 — A version-2 record separates the kind of claim, its endorsement, its limits and its review
- Requirement: Each version-2 memory record carries a `claim_class` that names the kind of claim, separate from `kind` and `status`, and can carry `limitations`, `tags`, `related_capabilities`, `applicability`, `review` and `origin` with the meanings of MB's field table. The claim classes are categories and no scale of confidence; a null `limitations` means not assessed and an empty list means reviewed with no material limitation recorded.
- Source: MB section 3.2 — the concept table and the vocabulary, both reproduced under "MB's recommended contract in MB's words", and "These are categories, not an ordered scale of truth. Historical context belongs in lifecycle and applicability. A historical experiment can have strong evidence; a current proposal can have none."
- Source: MB section 3.2 — "A record marked `current` is currently endorsed; that label alone does not mean its implementation has been tested on current code."
- Source: MB section 3.3 — the field table reproduced in the same place, with "Never infer an empty list from missing information." and "Unknown values remain null; do not invent execution or agent identities."
- Acceptance: The validator accepts exactly the documented values of `claim_class`, and the policy document defines each value in MB's sense; no output or document ranks the classes by strength or derives a number from them.
- Acceptance: The validator keeps a null `limitations` distinct from an empty list, and the migration writes null wherever no review took place.
- Acceptance: `tags` accepts only the values of a controlled list that the policy document gives, and `related_capabilities` accepts only IDs of existing capabilities; an empty list is valid for both.
- Acceptance: `applicability` names its conditions and the IDs of the bindings to check when the claim is applied, and it distinguishes local from browser mode and the relevant profile or environment where that matters to the claim.
- Acceptance: `review`, when present, holds the time of the last review, the reviewer's actual identity when it is available, the inspected revision or input digest, separate verdicts for support and for applicability and a concise rationale; a null `review` is valid for an unreviewed legacy record.
- Acceptance: `origin` holds the actual task ID and work reference when they are known and null otherwise; no record holds an invented reviewer, execution or agent identity.
- Acceptance: A record of status `current` that has no reviewed binding is reported as endorsed and unverified, never as tested on current code.
- Depends on: REQ-008

### REQ-011 — Source bindings tie citations to exact bytes and never contradict the citation list
- Requirement: A version-2 record can carry `source_bindings`, each of which ties one citation of the record's `sources` list to an identified source with the contents that MB lists. `sources` stays the human-readable citation list, and the validator checks that bindings and citations correspond.
- Source: MB section 3.3 — the list "Each source binding should contain:", reproduced under "MB's recommended contract in MB's words".
- Source: MB section 3.3 — "Keep `sources` as the human-readable citation list. Structured bindings enrich those citations; they must not form a contradictory second source list. Validate their correspondence."
- Source: MB section 3.3 — "For external citations without locally retained bytes, preserve the URL and report the evidence as uninspected by the offline checker. Do not fabricate a digest or fetch the URL during lookup."
- Acceptance: Each binding has an ID that is stable and unique within its record, a `source_ref` equal to one string of the record's `sources`, and one role out of `decision`, `specification`, `implementation`, `test`, `receipt`, `artifact` and `context`.
- Acceptance: A binding of a repository file names a repository-relative path that passes the helper's existing path confinement; a binding of a claim that depends on a historical version names the exact commit; a digest is SHA-256 and comes with a named byte basis; a locator is optional; and each binding says whether it is an input whose current version matters, retained historical evidence, or both.
- Acceptance: A binding whose `source_ref` matches no citation of its record, or that identifies another source than its citation names, is rejected with the record and the binding named.
- Acceptance: A binding of an external URL keeps the URL, is reported as uninspected by the offline checker and carries no fabricated digest; no command fetches it.
- Depends on: REQ-008

### REQ-012 — Version 2 allows partial coverage and explicit unknowns, and it reports the gaps
- Requirement: A version-2 record is valid with no binding, with bindings for only some of its citations, and with an unknown revision, digest, byte basis or locator left null or absent. The helper reports the coverage and the gaps, reports a verified byte match only for a real digest with its byte basis, and qualifies support or applicability only on sufficient reviewed bindings.
- Source: MB section 3.3 — "Version 2 must permit partial binding coverage and explicit unknown values during migration. An unreviewed legacy citation may have no binding yet; an external binding may have no repository path. Unknown revision, digest, byte basis and locator values remain null or absent under the documented schema."
- Source: MB section 3.3 — "Require a real digest and byte basis before reporting a verified byte match, and sufficient reviewed bindings before qualifying support or applicability. Report binding coverage and gaps so a structurally valid migrated record cannot look fully verified."
- Acceptance: A migrated record without bindings validates, and the audit reports it with the diagnostic `legacy_unverified` and a coverage of none of its citations.
- Acceptance: The audit states for each record how many of its citations have a binding and how many bindings have a verified byte match, and no summary counts a record that is only structurally valid as verified.
- Acceptance: A binding without a digest or without a byte basis is never reported as a byte match.
- Depends on: REQ-011

### REQ-013 — Knowledge entries carry the same evidence semantics through one shared assessment
- Requirement: Capabilities, and terms where their authority matters, carry evidence and applicability metadata with the same meanings as memory records and are assessed by the same source-assessment code. The capability statuses `documented`, `partial`, `unimplemented` and `deferred` keep their meaning, and a definition is never treated as evidence that a feature runs.
- Source: MB section 3.4 — "Capabilities need evidence and applicability metadata because they are often what an agent consults to decide whether to build something." and "Use one shared source-assessment implementation for memory and knowledge. Avoid two validators with different definitions of evidence."
- Source: MB section 3.4 — "Preserve the current distinctions between `documented`, `partial`, `unimplemented` and `deferred`. Do not convert `documented` to verified support, or `partial` to complete support, during migration." and "Term definitions should continue to cite their governing authority. Relationships should continue to resolve to existing IDs. A definition of a feature is not evidence that the feature runs."
- Source: MB section 1 — "Keep definitions separate from evidence of implementation and execution."; KG — "`documented` means a governing procedure or contract exists, not that this session has executed it."
- Acceptance: The migration changes no capability status, and no output reports `documented` as verified or `partial` as complete.
- Acceptance: One module assesses the bindings of memory records and of knowledge entries, and the tests exercise it through both catalogs with the same diagnostic codes.
- Acceptance: Every term still cites its authority, and every relationship still resolves to existing term or capability IDs.
- Depends on: REQ-011, REQ-014

### REQ-014 — Support, applicability, retention and diagnostics are separate computed assessments
- Requirement: For a record and a selected target the helper computes four separate results: historical support, current applicability, retention and a list of diagnostics. They are computed when asked and are never written into a catalog to update a displayed state.
- Source: MB section 4.1 — the assessment table reproduced under "MB's recommended contract in MB's words", and "These are computed assessments. Do not rewrite canonical records merely to update a displayed diagnostic."
- Source: MB section 4.1 — "A hash is a fingerprint of bytes. Matching hashes show that the inspected material matches the recorded version. They do not show that a test is well designed, that a summary follows from its source, or that the claim applies outside its declared scope."
- Acceptance: The audit and the ranked lookup report historical support as one of `supported`, `context_only`, `unverified`, `unavailable` and `mismatch`, current applicability as one of `reviewed_current`, `needs_review`, `historical_only`, `not_applicable` and `unknown`, and retention as one of `retained`, `local_only` and `unconfirmed`, each apart from the others.
- Acceptance: Each diagnostic names its code, the affected source and an explanation.
- Acceptance: Running the audit or a lookup leaves both catalogs byte-identical.
- Acceptance: No output equates a matching digest with a true claim or an applicable one.
- Depends on: REQ-011, REQ-012

### REQ-015 — "Supported" and "reviewed current" rest on a recorded review, not on matching bytes alone
- Requirement: Historical support is `supported` only when the bytes were inspected successfully and the record holds a recorded judgment that the cited evidence supports the claim within its limits. A `reviewed_current` verdict stays usable only while its declared inputs, the record's identity and the relevant current authority still match and no known supersession or unresolved conflict applies.
- Source: MB section 4.1 — "`supported` requires a recorded judgment that the cited evidence supports the claim within its limits, in addition to successful byte inspection. Matching bytes without that judgment remain unverified support, with a separate successful identity check. A helper can validate the presence and bindings of that review; it cannot independently prove that the review's reasoning is correct."
- Source: MB section 4.1 — "A prior `reviewed_current` verdict remains usable only when its declared inputs, record identity and relevant current authority still match, and no known supersession or unresolved conflict applies. State the target revision and conditions. This is a reviewed applicability claim, not a proof against every future change."
- Acceptance: A record whose bound bytes all match and that has no recorded review is reported as `unverified` with a successful identity check, not as `supported`.
- Acceptance: A `reviewed_current` result names the target revision and the conditions of the review.
- Acceptance: When a declared input of a review has changed, when the record itself has changed since the review, or when the record is superseded, the result is no longer `reviewed_current`.
- Acceptance: The policy document says that the helper checks the presence and the bindings of a review and cannot prove that its reasoning is correct.
- Depends on: REQ-014

### REQ-016 — A change affects only the records that depend on it, with a precise diagnostic
- Requirement: The assessment checks the files and inputs that a claim's bindings name, through a reverse map from supporting paths and capability IDs to the affected records. A change yields a precise diagnostic on the records that depend on it, and no record is invalidated only because the repository head moved.
- Source: MB section 4.2 — "A new repository commit must not invalidate every memory. Check the files and inputs that matter to the claim." and "Use a small reverse map from supporting paths and capability IDs to affected records. It can be computed in memory for the initial corpus."
- Source: MB section 4.2 — the six diagnostic codes reproduced under "MB's recommended contract in MB's words".
- Source: MB section 4.2 — "For execution claims, include the relevant implementation, test, fixture, dependency/profile configuration and result. The agent reviewing the claim selects that dependency set. Hashing only the narrative report is insufficient when the code behind the report changes."
- Source: MB section 14 — MEM-AC-04 and MEM-AC-05.
- Acceptance: After a change to the bytes of a bound implementation, test or fixture, each record that binds it as an input reports `source_changed` for that binding, and the recorded original evidence with its digest stays unchanged (MEM-AC-04).
- Acceptance: After a change to a file that no binding names, no record's assessment changes (MEM-AC-05).
- Acceptance: The reverse map answers, for a path or a capability ID, which records are affected, and it is computed from the catalogs on each run without a stored index.
- Acceptance: The dependency set of an execution claim is the set of bindings that its reviewer recorded; the helper checks those and adds none by inference, and the policy document tells the reviewer to bind the implementation, test, fixture, configuration and result on which the claim depends.
- Depends on: REQ-014

### REQ-017 — Missing, unavailable and altered sources are told apart
- Requirement: The assessment distinguishes a path that is absent at the target revision, a pinned historical commit or object that is unavailable locally, and retained bytes that do not match their recorded digest. Unavailable local evidence is never reported as a disproved claim, and lost or altered evidence is never hidden by a narrative report that still matches.
- Source: MB section 4.2 — the codes `missing_at_target`, `pinned_source_unavailable` and `evidence_mismatch`, and "A shallow checkout missing an old commit does not prove the evidence was deleted or the claim false. Report unavailable local evidence and identify the exact missing revision."
- Source: MB section 14 — MEM-AC-06, MEM-AC-07 and MEM-AC-08.
- Source: CW — today `Project.source` requires every cited repository path to exist as a file in the checkout, so the deletion of a cited file fails `check`.
- Acceptance: When a bound path is deleted at the target while its pinned historical bytes can still be read from Git, the record keeps its historical support and reports `missing_at_target` for current applicability (MEM-AC-06); the contract states the version-2 validation rule for such a citation.
- Acceptance: In an offline, shallow or partial (promisor) checkout in which a pinned commit or object is absent, the result is `pinned_source_unavailable` with the exact missing revision named, the claim is not reported as false, and no fetch takes place (MEM-AC-07).
- Acceptance: When retained evidence was altered, or a required log is missing, the result for that binding is `evidence_mismatch` or unavailability, also when the narrative report that cites it still matches its own digest (MEM-AC-08).
- Depends on: REQ-014

### REQ-018 — Tested code, published evidence and the memory commit are kept apart, with a named byte basis
- Requirement: A record of an execution names the revision of the code and inputs that were actually tested and, separately, the commit that publishes the result and its retained evidence. It never predicts the commit that will contain the record itself, and every digest states whether it was taken from the raw Git blob or from working-tree bytes.
- Source: MB section 4.3 — the three revisions C, E and M, and "Record C as the tested source and E as the evidence location. The memory does not need to predict M, the commit containing itself. Never invent a self-referential commit hash."
- Source: MB section 4.3 — "For an execution on uncommitted changes, record the base revision, dirty state and retained patch or equivalent reproducible tree identity. Prefer committed candidates for acceptance evidence. Do not relabel a later merge as tested because it contains similar changes."
- Source: MB section 4.3 — "For committed inputs, prefer hashes of raw Git blob bytes. If a check actually used working-tree bytes, identify that basis and any transformations. Do not mix committed and working-tree digests silently, including across line-ending conversions."
- Source: WF, PROTOCOL section 7 — "never invent self-referential SHAs."
- Acceptance: The contract has distinct places for the tested revision and for the evidence location, and no record or binding of the scope names the commit that contains itself.
- Acceptance: A binding for an execution on uncommitted changes records the base revision, the dirty state and a retained patch or an equivalent reproducible tree identity.
- Acceptance: Every digest in a binding has a byte basis; the assessment compares a digest only with bytes of the same basis and reports a difference of basis as such, not as a changed source.
- Acceptance: No record describes a merge commit as tested when the test ran on another revision.
- Depends on: REQ-011

### REQ-019 — A claim of executed verification needs a receipt, and none is manufactured
- Requirement: A record is qualified as an observed execution result only when it is bound to a receipt with the contents that MB lists. Existing task and check receipts are reused where they already hold that information, frozen historical results are not altered, and no receipt, execution date or re-execution is invented for a legacy record.
- Source: MB section 4.4 — the list "A claim of executed verification needs:", reproduced under "MB's recommended contract in MB's words".
- Source: MB section 4.4 — "Use existing task/check receipts when they already contain the required information. Add a small adapter or companion only for missing metadata; do not alter frozen historical results." and "A test source file establishes that the test exists. A design document establishes an intended or accepted design. Neither establishes that a command ran successfully."
- Source: MB section 4.4 — "Legacy records without sufficient receipts remain readable. Do not manufacture a passing receipt, infer an execution date from a commit date or claim that migration re-executed old tests."
- Source: MB section 14 — MEM-AC-09.
- Acceptance: A record bound to test source and to no passing execution receipt is not reported as an observed passing result (MEM-AC-09).
- Acceptance: A receipt is accepted for an execution claim only when it gives the command or action with its observed time, the identity of the tested code and inputs, the interpreter, platform and relevant dependency or profile identity, the outcome with failed, cancelled and not-run told apart, the references and digests of results, logs and artifacts, and the scope, limitations and known baseline failures.
- Acceptance: The scope changes no byte of an existing evidence file; a companion that adds missing metadata is a new file that names the receipt it completes.
- Acceptance: No migrated record gains a receipt, an execution date or a statement of re-execution that was not observed.
- Depends on: REQ-011, REQ-014

### REQ-020 — Evidence is retained by exact immutable identity, without copying the project
- Requirement: Retained evidence is a resolvable immutable Git version of a tracked source or small evidence file whose exact bytes are verified, or a file in an explicitly durable location with a recorded identity. Required logs and outputs are committed under the existing evidence policy, an evidence manifest is checked against the tracked and staged content before publication, and large artifacts are not duplicated for memory.
- Source: MB section 4.5 — "For OntoKin, a proposed simplification is to accept resolvable immutable Git versions of tracked sources and small evidence files as retained evidence. Verify the exact bytes. A temporary path, remote branch name or SHA-shaped string is insufficient."
- Source: MB section 4.5 — "Required logs and outputs must be committed under the existing evidence policy or placed in an explicitly durable artifact location with recorded identity. Git LFS pointers alone are not the payload; verify payload availability when relevant. Do not duplicate large GLBs, video or complete code trees solely for memory."
- Source: MB section 4.5 — "Check evidence manifests against tracked/staged content before publication." and "Ordinary lookup remains offline. Separate local byte availability from any independently observed remote retention state."
- Source: MEMJ, record `memory-c272-ignored-evidence-files`; WF, PROTOCOL section 5 — "Before evidence commits: compare receipt-listed files against staged payload, including ignored files."
- Acceptance: The contract defines each retention value. Retention is reported as `retained` only for bytes that were read and verified at an immutable identity; a temporary path, a branch name or a string shaped like a hash never counts as retained.
- Acceptance: A binding to a Git LFS pointer is not reported as retained payload unless the payload itself was verified.
- Acceptance: Before the scope publishes evidence, each file that an evidence manifest lists is compared with the tracked and staged content, ignored files included, and the result is recorded.
- Acceptance: The scope copies no GLB, video or code tree into the catalogs or beside them, and it reports remote retention only where that was observed independently.
- Depends on: REQ-014

### REQ-021 — An audit command reports the assessments and changes nothing
- Requirement: The helper offers an audit entry point, proposed as `memory-audit`, that reports for both catalogs the binding coverage, the four assessments and the diagnostics, for the working tree or for one selected commit.
- Source: MB section 6.3 — the proposed command `.venv/bin/python tools/chat_workflow.py memory-audit --json`, and "Add a proposed `--ref <full-commit-sha>` option to enhanced lookup and audit."
- Source: MB section 12 — `tools/chat_workflow.py`: "Version-aware loading, ranked lookup options, audit entry point and compatible JSON output"; MB section 6.4 — the audit is among the read commands.
- Acceptance: The audit's JSON output has an explicit output schema version and reports, for each record, its coverage, its assessments and its diagnostics, and in total the count of each diagnostic code.
- Acceptance: The audit names the snapshot that it read (REQ-031) and meets the read-only rule (REQ-033).
- Acceptance: A record that is unverified or has no binding is reported by the audit as such, and it does not make the structural `check` fail.
- Depends on: REQ-014, REQ-015, REQ-016, REQ-017

### REQ-022 — Lifecycle values and supersession keep their present form and gain computed navigation
- Requirement: The existing lifecycle values stay. `retracted` is added only if the contract specifies it as an explicit version-2 extension for a materially unsupported or incorrect record. `supersedes` stays a link to one predecessor, the navigation from a record to its successor is computed and not stored, and each kind of change gets the disposition of MB's table.
- Source: MB section 5 — "Retain the existing lifecycle values. Add `retracted` only as an explicitly specified version-2 extension if needed to mark a materially unsupported or incorrect record.", and the disposition table reproduced under "MB's recommended contract in MB's words".
- Source: MB section 5 — "Keep `supersedes` as the existing single-predecessor relationship for the first increment. Compute reverse replacement navigation instead of maintaining a second hand-edited `superseded_by` field." and "Reject self-links, nonexistent IDs and cycles. Review whether a successor replaces the whole earlier claim or only one part. For partial changes, preserve unaffected scope and use explicit capability/related-record links."
- Source: MB section 5 — "Do not treat a date as an authority ranking. A newer speculative note does not override an adopted specification."
- Source: CW — the validator accepts the statuses `current`, `historical`, `proposed`, `unresolved` and `superseded`, and it rejects a self-link, an unknown predecessor and a cycle.
- Acceptance: The five existing status values validate in version 2 with their present meaning; if `retracted` exists, the contract defines it with its required reason and its link to the corrective evidence, and if it does not, the contract says so.
- Acceptance: No catalog holds a `superseded_by` field; the helper derives each record's successor from `supersedes` and shows it in the output of lookup and audit.
- Acceptance: A self-link, a link to an unknown ID and a cycle are rejected with the record named.
- Acceptance: The policy document gives the disposition for each of the six situations of MB's table, tells the writer to check whether a successor replaces the whole earlier claim or one part of it, and says that neither a later date nor a later note outranks an adopted specification.
- Depends on: REQ-008

### REQ-023 — The baseline is recorded and the readers exist before any data is migrated
- Requirement: Before any catalog data is migrated, the scope records the actual revisions and file digests of both catalogs with their IDs, statuses, source lists and supersession links, taking the original bytes from Git history, and the readers and validators for version 1 and version 2 exist and are tested. No duplicate authoritative catalog is created.
- Source: MB section 11, step 1 — "Record the actual current revisions and file digests, existing IDs, statuses, source lists and supersession relationships." and "Use Git history for the original bytes. Create no duplicate authoritative catalog."
- Source: MB section 11, step 2 — its title "Implement a reader before migrating data".
- Acceptance: The inventory names the pre-migration commit and, for each catalog, its Git blob ID and its SHA-256, and it lists each record's ID, status, sources and `supersedes`.
- Acceptance: The commit that adds the readers and validators precedes the commit that migrates data, and at the reader's commit the unmigrated catalogs still pass `check`.
- Acceptance: At no revision does the repository hold a second file that serves as the memory catalog or as the knowledge catalog.
- Depends on: REQ-001, REQ-008

### REQ-024 — The migration is explicit, conservative and idempotent, and it yields a mapping report
- Requirement: The migration runs only when the scope's workflow asks for it. It produces a candidate and a mapping report, preserves every existing ID, claim, source string, date, status and supersession link, adds conservative defaults for what is unknown, and causes no substantive change when it is repeated on migrated data.
- Source: MB section 11, step 3 — "Migrate only when requested by the selected implementation workflow.", with its recommended behaviors, among them "Produce a candidate and a mapping report.", "Preserve all existing IDs, claims, source strings, dates, status and supersession links." and "Add conservative defaults for missing information."
- Source: MB section 11, step 3 — "Set `review` to null and use `legacy_unclassified` where classification is uncertain.", "Preserve original applicability wording in `scope`; do not invent limitations or certainty.", "Add real evidence bindings only after inspecting their actual versions." and "Leave unsupported historical executions unverified."
- Source: MB section 11, step 3 — "The migration must be idempotent: repeating it on already-migrated data causes no substantive change."; MB section 14 — MEM-AC-01.
- Acceptance: The migration is an explicit write command or script that no read command calls, and its output is a candidate that is reviewed before it replaces a catalog.
- Acceptance: The mapping report lists, for each record, the version-1 fields carried over unchanged and each added field with its value and the reason for that value.
- Acceptance: In the candidate, every record without a reviewed classification has the `claim_class` `legacy_unclassified`, a null `review` and a null `limitations`, and its `scope` text is unchanged.
- Acceptance: Every binding in the candidate was added after its actual version was inspected, and the report names the inspected revision and digest; no historical execution gains verified status through the migration.
- Acceptance: A test shows that running the migration on the migrated catalogs changes no substantive content.
- Depends on: REQ-007, REQ-009, REQ-023

### REQ-025 — The most useful records are reviewed first, and the old records are not all requalified
- Requirement: After the mechanical migration the scope reviews, binds and classifies first the records of the five groups that MB lists, and it does not make the requalification of every historical record a condition of the release.
- Source: MB section 11, step 4 — the five priorities "Source authority and semantic-preservation constraints.", "Current C267/C268 capability summaries and their finite limits.", "C272 quaternion sign-equivalence and evidence-retention lessons.", "Local/browser mode and environment applicability." and "Private-memory contamination in fresh-session evaluations."
- Source: MB section 11, step 4 — "Do not make complete historical requalification a prerequisite for useful new retrieval."
- Acceptance: The scope's record names, for each of the five groups, the records that were reviewed, with the bindings added, the class assigned and the review recorded for each.
- Acceptance: Each reviewed classification rests on the record's actual sources; a record whose evidence does not suffice stays `legacy_unclassified` or unverified, with the gap named.
- Acceptance: The published results list the records that remain unreviewed and the evidence gaps that remain, and the release does not wait for them.
- Depends on: REQ-024

### REQ-026 — Schema, readers and migrated records reach main coherently, and a rollback stays possible
- Requirement: The schema, the readers and the migrated catalogs are integrated in a state in which the committed helper can read the committed records at every commit. The mapping, the unresolved evidence gaps and the acceptance results are published with them, and a rollback path is kept.
- Source: MB section 11, step 5 — "Avoid a commit state in which the current records cannot be read by the committed helper. Review source changes and memory changes together where required." and "Publish the mapping, unresolved evidence gaps and acceptance results."
- Source: MB section 11, step 6 — "Keep the pre-migration revision and exact compatibility fixtures. If the upgrade must be reverted, revert the implementation and migrated catalogs together, or use a separately reviewed reverse migration that reports any loss of new fields." and "Never restore an old catalog over newer memories without reconciling the newer records."
- Acceptance: `check` passes at every commit of the candidate branch and on the resulting main.
- Acceptance: The mapping document names the pre-migration revision, and the test fixtures include exact copies of the version-1 catalogs as they were at that revision.
- Acceptance: The mapping document describes the rollback: the implementation and the catalogs are reverted together, or a reviewed reverse migration reports each new field that it would lose; and it says that an old catalog is never restored over newer records without reconciling them.
- Depends on: REQ-024

### REQ-027 — The guide's stale hinge guidance is corrected within its limits
- Requirement: The guide's statement that the source/artifact hinge comparison and the historical admission remain unfinished is corrected to say what C267 and C268 now establish, with their finite limits kept, once their evidence has been confirmed. The older evidence files are not rewritten.
- Source: MB section 1, "A concrete correction to include" — "Correct the current navigation to say what those components now establish, while preserving their limits. C267 supports finite declaration comparison; C268 supports exact historical input admission. Neither establishes general physical behavior, authentic accepted revisions, full qualification or comparative authoring advantage. Do not rewrite the older evidence files to make them read as current summaries."
- Source: MB section 11, step 5 — "Reconcile the known stale summary in the same bounded work when its evidence has been confirmed."; MB section 17 — CL-06.
- Source: KG — "Current hinge records distinguish C261 raw artifact observation and C265 independent source observation from the unfinished source/artifact comparison and historical admission interfaces."; KNOW — the capabilities `hinge-source-artifact-comparison` and `hinge-historical-admission`, both `partial`, with their limits.
- Acceptance: The guide no longer calls the comparison and the historical admission unfinished. It says that C267 supports finite declaration comparison and C268 exact historical input admission, and that neither establishes general physical behavior, authentic accepted revisions, full qualification or a comparative authoring advantage.
- Acceptance: The sources of the two capability records were read and confirmed before the edit, and the record of the correction names them.
- Acceptance: The correction changes no file in the evidence directories of C261, C265, C267 or C268 and no other earlier evidence file, and the superseded records `MEM-005` and `memory-c265-next-interface` stay in the catalog.
- Depends on: REQ-001

### REQ-028 — A ranked mode is added beside the literal lookup, and existing callers keep working
- Requirement: The helper's `lookup` gains a ranked mode with explicit options, while the present literal lookup stays available with its semantics and its output. `lookup QUERY` keeps returning the keys `query`, `matches`, `method` and `notice` with the original records inside `matches`, new machine fields come with an explicit output schema version, and the default mode changes only through a deliberate, documented decision made after the callers were inspected.
- Source: MB section 6.1 — "The current literal AND search is simple but brittle: a natural-language query can fail because one word is absent. Keep its behavior available for compatibility and add a ranked mode."
- Source: MB section 6.3 — "Preserve `lookup QUERY`, its original `query`, `matches`, `method` and `notice` output keys, and original records inside matches. Add an explicit output schema version before depending on new machine fields."
- Source: MB section 6.3 — "For transition, make the enhanced learning/session instructions call `--mode ranked` explicitly. Preserve legacy lookup semantics until callers are inspected and a deliberate default change is documented. Provide a `--mode literal` escape hatch if the default later changes."
- Source: MB section 6.3 — the five proposed command lines reproduced under "MB's recommended contract in MB's words"; MB section 1 — "Extend the existing entry point with ranking, filters, limits and diagnostics."; MB section 14 — MEM-AC-22; MB section 17 — CL-04.
- Source: G — at capture the callers of `lookup` in current instructions are the learning skill, the guide and `docs/workflow/README.md`, besides the helper's own tests.
- Acceptance: The existing tests of the literal lookup keep their meaning and pass, and a test shows that `lookup QUERY` without a mode option returns the same matching records and the same four keys as before the scope, for version-1 catalogs and for the migrated ones (MEM-AC-22).
- Acceptance: The ranked mode is selected with `--mode ranked` and offers a result limit, a capability filter, an execution-mode filter, the inclusion of history, a strict applicable-only mode and JSON output, under MB's option names or under recorded departures (REQ-003); `--mode literal` selects the literal search explicitly.
- Acceptance: The ranked JSON output carries an output schema version, and the changed learning and session instructions call `--mode ranked` explicitly.
- Acceptance: Each caller of `lookup` in the current instructions was inspected and is listed with the mode that it uses after the scope. If the default mode is changed, the decision, its reason and its tests are recorded; otherwise the default stays the literal search.
- Depends on: REQ-008

### REQ-029 — Ranking is a deterministic keyword ranking over the curated records
- Requirement: The ranked mode is a deterministic keyword ranking with the eight properties that MB lists. It infers no technical equivalence silently: an alias is applied only from a small reviewed alias table whose version the output shows.
- Source: MB section 6.1 — the eight numbered properties reproduced under "MB's recommended contract in MB's words".
- Source: MB section 6.1 — "Do not silently infer technical equivalence. If aliases such as “rotation sign” and “quaternion sign” improve retrieval, keep a small reviewed alias table and expose its version."
- Source: MB section 14 — MEM-AC-12.
- Acceptance: A query matches on any informative term. An exact ID, a phrase of a title or summary and several distinct terms weigh more than a single term. Case and ordinary punctuation are normalized, while exact identifiers and technical tokens stay intact.
- Acceptance: The search covers IDs, summaries, scope, definitions, capability names and descriptions, limitations, tags and source paths, and the filters for lifecycle, kind, capability, tag and execution mode restrict the result as named.
- Acceptance: Relevance decides the order. Applicability and evidence quality only break ties among equally relevant records and never lift an unrelated record above a relevant one. Remaining ties are broken by record ID.
- Acceptance: Each result returns the original record, its source bindings, the reasons for the match, its limitations and its diagnostics.
- Acceptance: An identical query on the same snapshot gives the same results in the same order every time (MEM-AC-12).
- Acceptance: If an alias table exists, it is a reviewed file of the repository, its version appears in the output, and each alias that contributed to a match is named among that match's reasons. If none exists, no alias is applied.
- Depends on: REQ-028

### REQ-030 — Default recall is bounded, shows current guidance and says what it left out
- Requirement: Ranked recall returns five results by default and never more than twenty, within a configurable context budget that starts at 12,000 characters and is labeled as characters. By default it returns endorsed current records, shows a relevant record that needs an applicability review with an unmistakable warning, and returns superseded, retracted and proposed records only on explicit inclusion. What does not fit or is excluded is counted and never cut away silently.
- Source: MB section 6.2 — "Recommend a default result limit of five and a hard maximum of twenty. Start with a configurable 12,000-character context budget; label it as characters, not measured model tokens. These are starting design limits, to be checked against actual records."
- Source: MB section 6.2 — "Default ranked recall should use endorsed current records. A relevant record requiring applicability review may appear with an unmistakable warning. Superseded, retracted and proposed records require explicit inclusion." and "Avoid silently dropping a highly relevant warning merely because it cannot support a current verified claim. Give callers an additional strict mode that returns only records whose declared applicability is qualified for the selected context."
- Source: MB section 6.2 — "If a record does not fit, omit it with a count and reason, or return a compact reference-only entry. Never truncate away its limitations or source warnings. No matches is a valid result. Do not generate an unsupported answer to fill the gap." and "Return counts for candidates, returned records, excluded statuses, diagnostic records and budget omissions."
- Source: MB section 14 — MEM-AC-11 and MEM-AC-12.
- Acceptance: Without a limit option at most five results are returned, and a requested limit above twenty is refused or reduced to twenty with a notice. The budget is given and reported in characters. The limits finally chosen were checked against the actual records, and the result of that check is recorded.
- Acceptance: The contract states for each lifecycle value whether default recall returns it. A default query that matches a current record and its superseded predecessor returns the current record, does not return the predecessor and counts it among the excluded statuses; with history included, the predecessor appears marked with its status (MEM-AC-11).
- Acceptance: A record that needs an applicability review appears, when it is relevant, with a warning that names the reason. The strict mode returns only records whose declared applicability is qualified for the selected context.
- Acceptance: A record that exceeds the remaining budget is omitted with a count and a reason, or returned as a compact reference. No returned record lacks its limitations or its source warnings (MEM-AC-12).
- Acceptance: A query without a match returns an empty result and no generated answer. Every result reports the counts of candidates, returned records, excluded statuses, records with diagnostics and budget omissions.
- Depends on: REQ-014, REQ-029

### REQ-031 — A reader takes both catalogs from one snapshot and says which one
- Requirement: The enhanced lookup and the audit read both catalogs and the inputs of current applicability from one snapshot. With `--ref` and a full commit SHA that snapshot is the one named, locally available commit, reported as `snapshot_kind: commit` with the resolved revision. Without it the snapshot is the working tree, reported as `snapshot_kind: working_tree`, as provisional and with the actual dirty state. CURRENT's recorded head never stands in for the selected snapshot, and historical evidence keeps its separately pinned revision.
- Source: MB section 6.3 — "Add a proposed `--ref <full-commit-sha>` option to enhanced lookup and audit. It selects one locally available commit for both catalogs and current-applicability inputs; historical evidence retains its separately pinned revision. Report `snapshot_kind: commit` and the resolved revision. Without this option, preserve working-tree inspection and label enhanced results `snapshot_kind: working_tree`, provisional, with actual dirty-state information. Never substitute CURRENT's earlier observed head for the selected snapshot."
- Source: MB section 10 — "Authoritative readers should read both catalogs from one commit. Working-tree inspection can remain available, clearly labeled provisional; reject inconsistent cross-file states rather than silently treating a partial edit as published truth."
- Source: CUR — at capture `observed_main` holds an earlier head than the actual main.
- Acceptance: With `--ref`, both catalogs and the applicability inputs are read from the objects of the named commit, and the output names `snapshot_kind: commit` and the resolved revision. A commit that is not available locally gives an error that names it, and nothing is fetched.
- Acceptance: Without `--ref`, the output names `snapshot_kind: working_tree`, calls the result provisional and reports whether the working tree is dirty.
- Acceptance: A working tree in which the two catalogs do not fit each other, for example a memory record that names a capability absent from the knowledge catalog, is rejected with a diagnostic and is not treated as published truth.
- Acceptance: No code path reads CURRENT's `observed_main` to choose the snapshot.
- Depends on: REQ-021, REQ-028

### REQ-032 — An exact ID always shows the record, its status and its replacement
- Requirement: A lookup by exact record ID returns that record with its status even when it is superseded, together with the computed navigation to its predecessor and its successor. This exception does not make a free-text default search return obsolete guidance as current.
- Source: MB section 6.3 — "Exact ID lookup should reveal that record and its status even when it is superseded, because the user explicitly requested that identity. This exception must not make ordinary free-text default searches return obsolete guidance as current."
- Source: MB section 5 — "Compute reverse replacement navigation instead of maintaining a second hand-edited `superseded_by` field."; MB section 14 — MEM-AC-11.
- Acceptance: In ranked mode the query `MEM-005` returns the record `MEM-005` marked `superseded` and shows `memory-c265-next-interface` as its successor, and that record in turn shows `memory-c266-input-binding` (MEM-AC-11).
- Acceptance: A free-text default query that matches `MEM-005` only by its words does not return it.
- Depends on: REQ-022, REQ-030

### REQ-033 — Read commands stay read-only and offline
- Requirement: `check`, `brief`, `lookup` and the audit write nothing, contact nothing and execute nothing. They do not rewrite records or refresh hashes, change capture preferences or task state, build or repair a persistent index, contact a remote service, fetch Git objects, download a model, install a package or execute a command found in a record, and every new path that reads Git disables the lazy retrieval of missing objects.
- Source: MB section 6.4 — the five prohibitions reproduced under "MB's recommended contract in MB's words", and "Preserve the existing offline and byte-preservation contract. If an index or historical object is unavailable, report the limitation and use the direct curated-record scan when possible."
- Source: MB section 6.4 — "Disable Git's automatic retrieval of missing objects in partial/promisor clones as well. A local-looking Git read must not silently contact a remote when a requested object is unavailable. Reuse the existing helper's no-lazy-fetch behavior for new Git-reading paths."
- Source: CW — "This offline helper checks recorded structure and local references. It does not authenticate evidence, contact GitHub, establish merge state, or grant authority."; `local_git` removes the caller's `GIT_` variables and sets `GIT_NO_LAZY_FETCH=1`.
- Source: CWT — `test_read_commands_preserve_all_file_bytes`, `test_external_sources_are_https_and_never_fetched` and `test_base_observation_contacts_no_remote`; MB section 14 — MEM-AC-13 and MEM-AC-07; MB section 17 — CL-05.
- Acceptance: A test records the digest of every file of a fixture project, runs `check`, `brief`, `lookup` in both modes and the audit, with and without `--ref`, and finds every file byte-identical and no new file (MEM-AC-13).
- Acceptance: A test shows that these commands open no network connection, start no download or installation and run no command taken from a record or from a bound source.
- Acceptance: Every Git invocation that the scope adds runs with the lazy fetch disabled and without the caller's `GIT_` variables, which a test asserts on the environment actually passed to Git.
- Acceptance: When a historical object is unavailable, the command reports the limitation and still returns the direct scan of the curated records.
- Depends on: REQ-021, REQ-028

### REQ-034 — The first release searches the curated records only
- Requirement: Retrieval in the first release covers the curated JSON records and their explicit source bindings. It ingests no other part of the repository, stores no index and uses no semantic backend, and the paths in bindings stay repository-relative, bounded in size and confined.
- Source: MB section 7 — "Start with the curated JSON records and their explicit source bindings. Do not make broad ingestion of the whole repository a first-release dependency." and "Use repository-relative paths, bounded file sizes and existing path-confinement protections. A malformed path or symlink escape must not widen retrieval."
- Source: MB section 7 — "Keep task records available through explicit workflow reads. Broad corpus search must not quietly expose restricted evaluation material merely because it is present in the checkout."
- Source: MB section 2 — "A search index is disposable. Deleting it must not delete project knowledge."
- Acceptance: The ranked search takes its search text from the two catalogs, including the citation and binding strings as source paths. It does not read the content of task records, specifications, evidence directories or other files as search text.
- Acceptance: A binding path that is absolute, contains a parent step or escapes through a symbolic link is rejected by the existing confinement, and a bound file above the helper's input limit is reported and not read.
- Acceptance: The scope stores no index; every result is computed from the catalogs of the selected snapshot.
- Depends on: REQ-029

### REQ-035 — A session starts with a bounded, recorded recall
- Requirement: After the mandatory instructions and the current task are loaded, a session derives a small query from the selected task and its affected capabilities, retrieves a bounded set of records, inspects the relevant source versions and limitations, records the query, the selected IDs and the unresolved applicability issues in the existing session record, and continues under current instructions.
- Source: MB section 8.1 — the five steps reproduced under "MB's recommended contract in MB's words", and "This is explicit recall. Do not claim that the application has automatically learned or that all future agents will retrieve the record without a workflow step."
- Source: MB section 12 — `.agents/skills/ontokin-session/SKILL.md`: "Add bounded task-specific recall after mandatory current reads"; "Existing session/worker templates": "Add compact declared-memory inputs and packet references where useful".
- Source: WF — the session template has the groups "Context loaded" and "Work", the latter with the line "Learning checkpoint result and capture preference".
- Acceptance: The session skill tells the agent to run the ranked lookup with `--mode ranked` after the required reads of the mode and after the selected task's records, and never before them.
- Acceptance: The checkpoint of a session that follows the changed skill names the query, the IDs selected and each unresolved applicability issue, in the existing session checkpoint and in no new file or ledger.
- Acceptance: The skill and the policy document call this explicit recall. They claim neither automatic learning nor that a future agent retrieves a record without this step.
- Acceptance: The session template gains at most a compact place for these entries, and no reference to packets is added before M3.
- Depends on: REQ-030

### REQ-036 — Closing substantive work reconciles the affected memory, capabilities and summaries
- Requirement: The existing learning procedure is extended so that the close of substantive verified work identifies the changed files, the affected capability IDs and the evidence actually produced, finds the related records and summaries through source bindings, capability links and a bounded search, decides for each affected claim whether it stays applicable, needs a narrower scope, is superseded or needs review, and updates the capability record and the current summary where the evidence justifies it.
- Source: MB section 8.2 — the eight steps reproduced under "MB's recommended contract in MB's words", and "The present learning skill already requires much of this behavior. The improvement is the structured dependency review, stronger evidence representation and systematic reconciliation."
- Source: MB section 1 — the two maintenance problems, "A source can change, which a digest check can detect." and "An unchanged earlier source can become incomplete after later work, which requires a review of meaning and scope.", with "The upgrade must address both."; and "Improve the existing capture checkpoint rather than adding a separate capture workflow."
- Source: MB section 8.3 — "Check other known current navigation when a capability changes. For example, `GOAL.md` still contains an older queued-interface phrase, while its text delegates exact current states to STATUS/CURRENT. Review the wording in context rather than letting a memory helper autonomously rewrite product goals."
- Source: MB section 12 — `.agents/skills/ontokin-learning/SKILL.md`: "Add source assessment, affected-record review and summary reconciliation"; `.agents/skills/ontokin-delivery/SKILL.md`: "Reuse the learning closeout without duplicating it"; `docs/workflow/PROTOCOL.md`, section 6: "Reference the improved memory review and reconciliation procedure".
- Source: MB section 8.4 — "Its exact checkpoint routing is project-specific; retain OntoKin's established substantive-work closeout."
- Source: MB section 14 — MEM-AC-10; MB section 17 — CL-07.
- Source: G — C272 closed with three new memory records and without a change to the knowledge catalog, and the capability `localized-repair-qualification` cites no C272 source; GL — "historical input admission: separate queued interface."
- Acceptance: The learning skill carries the eight steps, the delivery skill still refers to it and repeats none of them, and PROTOCOL section 6 refers to the procedure. Capture stays at the close of substantive verified work, and the scope adds no other capture checkpoint.
- Acceptance: In an exercise on fixtures an old report stays unchanged while a later capability milestone is added, and the closeout review finds the affected capability through the reverse map and either updates its summary or leaves an explicit unresolved review (MEM-AC-10).
- Acceptance: The scope applies the procedure to the state that it finds: it records a disposition, with its reason, for the capability `localized-repair-qualification` in the light of C272, and for the phrase "historical input admission: separate queued interface" in `GOAL.md`.
- Acceptance: A suspected cause is recorded as an interpretation or an open question, not as an observation. A change to `GOAL.md`, if one is made, is a reviewed edit by the scope's writer that the closing report names; no helper or generator writes that file.
- Acceptance: The assigned canonical writer integrates and validates the catalog changes, and other workers propose them in their own outputs.
- Depends on: REQ-016, REQ-030

### REQ-037 — A closeout that finds nothing, or that is repeated, leaves a short disposition and no duplicate
- Requirement: Each closeout records one of the dispositions "updated", "superseded", "review required" or "no durable change", with a short reason, in the existing task and session evidence. A repeated closeout or a retried publication reuses the identity of the work and of its evidence, checks whether the intended change is already committed, and creates no duplicate record.
- Source: MB section 8.2, step 8 — "Record “updated,” “superseded,” “review required,” or “no durable change,” with a short reason.", and "Keep this disposition in the existing task/session evidence. Do not create a new live progress ledger."
- Source: MB section 8.4 — "A repeated closeout or publication retry must not create duplicate memories. Reuse the work/evidence identity and inspect whether the intended change already committed."
- Source: MB section 5 — for "No durable new knowledge exists" the disposition "Record a brief no-change disposition in the task's existing closeout."; MB section 14 — MEM-AC-16; SK, ontokin-learning — "finding nothing useful is valid."
- Acceptance: An exercised closeout with no durable lesson adds no record and leaves the disposition "no durable change" with its reason in the task's existing closeout evidence (MEM-AC-16).
- Acceptance: An exercised second closeout of the same work adds no second record, and the procedure tells the writer to search by the identity of the work and of its evidence and to inspect the committed state first.
- Acceptance: No new file that tracks live progress is created for dispositions.
- Depends on: REQ-036

### REQ-038 — The guide's capability summary is generated from the knowledge catalog and checked for drift
- Requirement: The guide gets a clearly marked capability-summary section that an explicit write command derives from the knowledge catalog. A check mode compares the expected output with the file and reports drift without writing, and the guide's editorial introduction and navigation stay maintained by hand.
- Source: MB section 8.3 — "Prefer a generated, clearly marked capability-summary section in `KNOWLEDGE.md`, derived from `knowledge.json`. Keep the editorial introduction and navigation separately maintained."
- Source: MB section 8.3 — "The generator should be an explicit write command. A `--check` mode should compare expected output and report drift without modifying files. For the first release, generating the bounded summary is sufficient; do not attempt to generate every project document."
- Source: MB section 1 — "Reconcile its capability summary with the structured records."; MB section 12 — `docs/workflow/KNOWLEDGE.md`: "Correct stale capability guidance; add a bounded generated summary"; MB section 14 — MEM-AC-17.
- Acceptance: The generated section lies between markers that name the generator and say that the section is not edited by hand, and the generator leaves the text outside the markers untouched.
- Acceptance: The section is derived from the knowledge catalog alone and shows each capability's status and limits as the catalog gives them; running the generator twice yields identical bytes.
- Acceptance: After a capability is altered in the catalog, the check mode reports the drift in a form that a script can detect, and the check changes no byte of the guide (MEM-AC-17).
- Acceptance: The generator writes the guide only, and only on the explicit write command; no read command calls it, and no other project document is generated.
- Depends on: REQ-013, REQ-027

### REQ-039 — Capture opt-outs are preserved
- Requirement: An opt-out from capture keeps working as it does today. A persistent preference is introduced only if it is needed, and then as one documented configuration field with a stated precedence under current user direction; no preference file is added to replace behavior that the workflow already handles.
- Source: MB section 8.4 — "Preserve capture opt-outs. If a persistent preference is needed, use one documented configuration field, with a clear precedence rule for current user direction. Do not introduce a preference file solely to replace behavior already handled by the workflow."
- Source: SK, ontokin-learning — "Respect opt-outs."; WF, the session template — the line "Learning checkpoint result and capture preference"; MB section 6.4 — read commands must not "Change capture preferences or task state."
- Acceptance: The changed learning skill still tells the agent to respect an opt-out, and current user direction overrides any recorded preference.
- Acceptance: If the scope adds a persistent preference, it is one field of an existing registered file, documented with its precedence; if it adds none, the closing record says so.
- Depends on: None.

### REQ-040 — Catalog updates follow a sequence that detects stale inputs, under the existing ownership
- Requirement: A change to the catalogs follows MB's eight-step sequence under the existing canonical writer and integration ownership: the writer reads both catalogs from one identified baseline, records their expected digests, prepares and validates a candidate in the assigned worktree, rechecks the expected inputs before applying, reconciles instead of overwriting when another writer changed them, publishes through the existing conditional Git and pull-request procedure, and reads the publication back.
- Source: MB section 10 — "Reuse the existing canonical writer and integration ownership. Workers propose findings in their assigned outputs; they do not concurrently rewrite shared catalogs.", and the eight steps of the "Required update sequence" reproduced under "MB's recommended contract in MB's words".
- Source: MB section 10 — "An optional mutation helper may use atomic replacement for one file. Do not claim that two independent file replacements form an atomic transaction. For coordinated memory/knowledge changes, a validated Git commit is the durable publication boundary."
- Source: MB section 10 — "A process-local lock is not coordination across worktrees. Do not create a competing global memory lease or treat expiry of an existing lease as proof that its owner stopped."
- Source: WF, PROTOCOL section 7 — "Main/shared integration writes: verified lease holder only"; the worker template — "Do not update canonical task state, CURRENT, STATUS, memory, or another worker's branch without a specific write assignment."; MB section 14 — MEM-AC-14; MB section 17 — CL-08.
- Acceptance: The policy document gives the eight steps, and every write path that the scope adds for a catalog takes the expected digests of its inputs and refuses to write when they differ.
- Acceptance: In an exercise two candidates start from the same catalog. The second writer detects the changed base, and both proposals survive for reconciliation: neither is overwritten or lost (MEM-AC-14).
- Acceptance: No new lease, no lock shared across worktrees and no other coordination record is created, and no document describes two file replacements as one atomic transaction.
- Acceptance: The scope's own catalog changes reach main through the existing lease and a conditional merge, and the publication is read back.
- Depends on: REQ-008

### REQ-041 — An interrupted catalog update never gives committed readers a mixed state
- Requirement: A reader of a committed snapshot uses one revision for both catalogs and never accepts a mixture, and a conflict in the provisional working tree is diagnosed. After an interrupted write the actual files, commits and remote state are inspected before any retry, a change that already exists is reused, and unknown outcomes and other agents' unpublished work are preserved.
- Source: MB section 10 — "After an interrupted write, inspect actual files, commits and remote state before retrying. If the intended change already exists, reuse it. Preserve unknown outcomes and other agents' unpublished work. This extends the current recovery rules without adding a separate journal system."
- Source: MB section 14 — MEM-AC-15; WF, PROTOCOL section 8 — "Uncertain write: retain intended parent/tree/commit, target ref, operation identity; read remote state before retry."; MEMJ, record `MEM-008`.
- Acceptance: In an exercise a coordinated update of both catalogs is interrupted after one file was written. The reader with `--ref` on the last commit returns the committed pair, the working-tree reader reports the inconsistency, and the recovery keeps the committed state (MEM-AC-15).
- Acceptance: The policy document states the recovery steps, and the scope adds no journal, no second ledger and no automatic replay.
- Depends on: REQ-031, REQ-040

### REQ-042 — Changes stay within the named files and the repository's constraints
- Requirement: The scope changes the files that MB's table names and confirms the names of proposed new files against the repository before creating them. It edits shared skills at their targets under `.agents/skills`, keeps `CLAUDE.md`'s shared import and the links in `.claude/skills` intact, keeps temporary reports outside the checkout, leaves the root `.gitignore` byte-identical, and changes the registry only for a genuinely new registered path or setting.
- Source: MB section 12 — the file table reproduced under "MB's recommended contract in MB's words", and "Paths marked “proposed” are suggested new files. Confirm naming against the current repository before creating them."
- Source: MB section 12 — "Keep `CLAUDE.md`'s shared import and `.claude/skills` links intact. Edit shared skill targets under `.agents/skills`, not duplicate Claude-specific copies."
- Source: MB section 12 — "Keep temporary reports and optional indexes outside the checkout. The local setup guide states that the documentation verifier scans output directories and that root `.gitignore` must remain byte-identical. Do not add a cache directory by casually editing that file."
- Source: ENV — "The root `.gitignore` stays byte-identical because the documentation verifier checks it."; AG, `CLAUDE.md` — "Change a skill only at its target."
- Acceptance: The candidate's changed paths are the two catalogs, the guide, the helper, an optional module beside it, the helper's tests and the new memory tests, the policy and mapping documents, the evaluation fixture, PROTOCOL section 6, the three skills, the session and worker templates, and the workflow, task and evidence records, among them STATUS and CURRENT; every other changed path is named with its reason.
- Acceptance: A module `tools/workflow_memory.py`, or its confirmed name, exists only if it keeps the helper simpler, and it is no separate service.
- Acceptance: The root `.gitignore` has the same bytes before and after the scope, `CLAUDE.md` still imports `AGENTS.md`, and the six entries of `.claude/skills` are still links into `.agents/skills`.
- Acceptance: The registry is unchanged, or its change names the new registered path or setting that required it, and no run of the scope leaves a report, cache or index inside the checkout.
- Depends on: None.

### REQ-043 — The first-release acceptance cases are exercised on real sources and artifacts
- Requirement: The cases MEM-AC-01 to MEM-AC-17 and MEM-AC-22 are each exercised with the observable outcome that MB's table requires, in focused tests or recorded exercises that change actual source and artifact bytes and run the helper's reader end to end, with the existing protections of the helper's tests kept.
- Source: MB section 14 — the table, and "MEM-AC-01 through MEM-AC-17 and MEM-AC-22 apply to the first release."
- Source: MB section 14 — "Use actual source and artifact mutations in evidence tests. Tests that only alter an already-decoded observation may miss a defect in the reader itself, as the recorded C272 quaternion lesson explains."; MEMJ, record `memory-c272-sign-equivalence-control`.
- Source: MB section 1 — "Preserve these protections and add meaningful memory-specific controls."; MB section 12 — the proposed `tests/test_workflow_memory.py`: "Evidence, applicability, retrieval, migration, conflict and later packet tests".
- Acceptance: A table in the scope's evidence maps each of the 18 cases to the test or exercise that covers it, with the command, the revision and the observed outcome; a case that is not covered is listed as not covered.
- Acceptance: Each evidence test changes bytes of a real file or Git object in a fixture repository and then runs the helper's own reader; no evidence test only edits a value that a reader had already decoded.
- Acceptance: The existing tests of `tests/test_chat_workflow.py` keep their protections: legacy schemas, malformed records, unsafe paths, symlink escapes, duplicate keys and byte-preserving read commands.
- Acceptance: The cases MEM-AC-18 to MEM-AC-21 are recorded as not applicable to this release, each with MB's condition.
- Depends on: REQ-021, REQ-024, REQ-028, REQ-033, REQ-036, REQ-037, REQ-038, REQ-040, REQ-041

### REQ-044 — A retrieval evaluation set is frozen before the ranking is tuned
- Requirement: Before the ranking is tuned, a versioned evaluation fixture is frozen. It holds at least the twelve questions EQ-01 to EQ-12 with their expected useful records, two questions that must find nothing and several paraphrases in plain language, with the scope and the exclusions of each entry, and a small part of it stays unseen during the tuning.
- Source: MB section 14 — "Before tuning ranking, freeze a small set of realistic questions and expected sources. Include at least these:", with the twelve rows reproduced under "Captured user intent".
- Source: MB section 14 — "Add two no-match questions and several plain-language paraphrases. Keep a small portion unseen during ranking tuning. Expected IDs are relevance judgments for this evaluation, not evidence that every listed record already has fully verified applicability."
- Source: MB section 14 — "The last case is deliberately difficult: a remembered policy must not override newer instructions. Some questions require direct authority reads alongside memory."; MB section 12 — "Proposed versioned retrieval evaluation fixture": "Questions, expected useful IDs, scope and exclusions".
- Acceptance: The fixture is committed with a version before the first commit that changes ranking weights or aliases in response to its results, and a later change of the fixture is a new version with its reason.
- Acceptance: The fixture designates for each question its primary useful record, or says that the useful answer needs a direct read of a current authority. For EQ-12 it expects the browser handoff records to appear scoped as browser or historical and never as a rule for local sessions.
- Acceptance: The fixture states how many questions of each class it holds and which entries are held back. The held-back entries stay unseen by the worker that tunes the ranking until the ranking is frozen, and the record shows who wrote them and when they were opened; if the scope cannot keep them unseen, the report says so and does not present their result as unseen.
- Acceptance: The fixture says that its expected IDs are relevance judgments and no evidence of verified applicability.
- Depends on: REQ-028

### REQ-045 — Usefulness is measured on the frozen set and reported without overstatement
- Requirement: The literal baseline and the upgraded retrieval are measured on the same frozen questions and reported with numerator, denominator, corpus revision and failures: the primary-hit rate at five, the count of misleading results, the context size in characters, and the run times of lookup and audit on the measured environment. The target is that the primary record of every core question is among the first five results, and the result shows no known case of superseded guidance presented as current and no invented verification claim.
- Source: MB section 15 — "Report the baseline and upgraded behavior on the same frozen queries.", and its recommended measurements: primary-hit rate at five, misleading result count, context size, recovery accuracy, maintenance effort and runtime.
- Source: MB section 15 — "For the initial curated questions, aim to retrieve the designated primary useful record in the first five results for every core case. Treat failures as concrete ranking or metadata work. Require zero known cases of superseded guidance presented as current and zero invented verification claims."
- Source: MB section 15 — "Publish the numerator, denominator, corpus revision and failures. A small retrieval suite proves behavior on those cases, not general productivity gains."
- Source: MB section 15 — "If comparing agent recovery with and without enhanced retrieval, use matched tasks, model/settings, information and budgets. Distinguish tool latency, agent effort and reusable setup cost. Do not claim token savings, faster development or better engineering merely because search exists."
- Source: G — at capture each of the twelve questions, as phrased, returns no match under the literal search; MB section 17 — CL-03.
- Acceptance: The published result gives, for the baseline and for the upgraded retrieval on the same version of the fixture, the primary-hit rate at five as numerator and denominator with the corpus revision, and it lists each question that missed.
- Acceptance: A miss of a core question is handled as ranking or metadata work and measured again. A miss that remains at the close is published with its cause and named as open work, and it stays in the denominator.
- Acceptance: The result counts the misleading results, that is stale or unsupported guidance that looks current. That count is zero for known cases, and no result presents a verification that was not observed.
- Acceptance: The context size is reported in characters, and in tokens only where an actual tokenizer or usage measurement was used. Run times name the environment on which they were measured. The effort of capture and reconciliation is reported as the files changed and the agent effort actually observed.
- Acceptance: The recovery accuracy of a fresh agent is reported only if such a run took place, under matched conditions and within the limits of REQ-051. The report claims no token saving, faster development or better engineering from the existence of search.
- Depends on: REQ-021, REQ-030, REQ-044

### REQ-046 — The checks that the changed scope requires are run on the prepared environment
- Requirement: The checks that the actual changed scope requires are run fresh through the checkout's own `.venv/bin/python` on the owner's prepared environment: the workflow check, the focused tests of the helper and of the memory functions, the documentation verifier, and the routine local driver with a new output directory outside the checkout. No hosted, push-triggered, pull-request-triggered or scheduled execution is added.
- Source: MB section 16 — "Use the actual checkout's prepared environment. Do not recreate a historical Linux environment or require Docker for this change without a concrete need.", and "Reinspect the current instructions before running commands."
- Source: MB section 16 — "Add the focused memory tests once implemented. Run the selected local-driver checks with a fresh output directory outside the checkout, using the current setup guide's macOS path instructions when applicable. Do not treat `--list` as executed validation."
- Source: MB section 16 — "Keep hosted execution manual-only and default-false under the existing no-payment policy. Add no push-triggered, pull-request-triggered or scheduled hosted execution for this feature."
- Source: AG, "Verify the actual change" — the rows "Workflow records/tools", "Documentation/navigation" and "Routine development, except documentation-only" of the check table; ENV — the resolved temporary directory on macOS, and "Write driver output **outside the checkout**."
- Acceptance: The record lists the files that the scope changed and, for each row of the AGENTS check table under which they fall, the command, the revision, the executor and the outcome.
- Acceptance: `tools/chat_workflow.py check`, the focused tests of `tests/test_chat_workflow.py` and of the new memory tests, and the documentation verifier are run on the candidate's exact revision. The routine driver is run with the resolved temporary directory and an output directory outside the checkout that is new or empty.
- Acceptance: A listing made with `--list` is not recorded as an executed check, and a check that was not run is recorded as not run, with the reason.
- Acceptance: The candidate changes no workflow file of hosted execution, recreates no environment and requires no container, unless a concrete need is recorded.
- Depends on: None.

### REQ-047 — A failing required check is compared with main on the same host
- Requirement: A required check that fails is compared with main's run of the same check on the same host. A failure, error or skip that main shows too, with the same test ID and reason, is recorded as a known baseline; only a new or worsened failure blocks integration, and the repair of main's known failures is no part of this scope.
- Source: MB section 16 — "The November 28 policy says an identical failure/error/skip already observed on current main on the same host is a documented baseline, not a blocker for unrelated integration. Retain both results. New or worsened failures block. Do not add a blanket requirement to repair all historical failures before delivering the memory change."
- Source: AG — "Use main's recorded run, or run main once if none is recorded. Keep both results." and "Fixing main's known failures is separate work, never a precondition of another branch."; MB section 17 — CL-09.
- Acceptance: Both runs, the branch's and main's, are retained with their revisions, the host, the temporary-directory setting and the outcome of each test.
- Acceptance: Each failure of the branch's run is classified as a known baseline, with the same test ID and reason on main, or as new or worsened; a new or worsened failure blocks integration until it is resolved.
- Acceptance: No repair of a known baseline failure is part of this scope's changes.
- Acceptance: A check that fails and that this document requires for one of its own results is not reported as passed for that result, whatever the baseline shows.
- Depends on: REQ-046

### REQ-048 — An independent reviewer accepts the exact candidate
- Requirement: An independent reviewer, that is a separate worker with fresh context, inspects the actual candidate, the migration, the risks of false confidence, the authority boundaries and the handling of interrupted and conflicting writes against this document. Mandatory findings are resolved and the affected checks are run again before integration.
- Source: MB section 16 — "Independent review should inspect the actual candidate, migration, false-confidence risks, authority boundaries and interrupted/conflicting writes. Resolve mandatory findings and rerun affected checks."; MB section 13 — "Use checkpoints and independent review."; MB section 17 — CL-10.
- Source: WF, ROLE — "Independence requires an actual separate worker inspecting the candidate. Without subagents, work sequentially, label self-review and leave required independent review unmet."; PROTOCOL section 5 — "Resolve mandatory findings; re-review affected changes; self-review cannot close this gate."
- Source: WF, the worker template — the field "Context mode (fresh/no inherited history when supported), and actual independence".
- Acceptance: The review record names the reviewer, the exact commit reviewed, the acceptance criteria applied and the findings, and the assignment records the reviewer's context mode and actual independence.
- Acceptance: The review covers the migrated catalogs against the pre-migration bytes, the cases in which a record could look more verified than it is, the authority boundaries of REQ-005, and the exercises of MEM-AC-14 and MEM-AC-15.
- Acceptance: Every mandatory finding is resolved, the affected checks are run again and the affected change is reviewed again; a self-review is labeled as such and does not meet this requirement.
- Acceptance: With two tasks (REQ-004), each integrated candidate has its own review.
- Depends on: REQ-043, REQ-045, REQ-046, REQ-047

### REQ-049 — The reviewed work is integrated, the resulting main is verified and the branch is resolved
- Requirement: The reviewed work is integrated into main under the current ownership rules, the resulting main is verified with the applicable checks, the evidence is retained, the push and integration state is observed, and the completed branch is resolved with its history retained.
- Source: MB section 17 — CL-11: "The merged revision receives applicable checks, evidence is retained, push/integration state is observed and branch disposition follows the existing policy."; MB section 13 — "integrate it under the existing branch policy".
- Source: MB section 16 — "Ordinary authorized Git pushes and PR integration still follow the existing workflow."
- Source: WF, PROTOCOL section 7 — one branch for each bounded scope; "conditional nonforce update or protected expected-head PR merge; read back actual merge commit/tree; applicable resulting-main checks"; deletion of a completed branch only after its retained history, its integration and its latest head are verified.
- Acceptance: The scope's work is on its own branch, and main receives it by a conditional, non-forced update or a protected expected-head pull-request merge, made by an agent that holds the main-integration lease, acquired against the observed head and released afterwards.
- Acceptance: The actual merge commit and tree are read back from the remote, and the checks that apply to the resulting main are run on it and recorded, with known baseline failures classified as in REQ-047.
- Acceptance: The disposition of the branch is observed and recorded, with its history retained.
- Acceptance: The integration record says that integration is neither release acceptance nor product qualification.
- Depends on: REQ-048

### REQ-050 — The scope closes with records that say exactly what shipped
- Requirement: The scope closes under the existing local workflow. Its task and session records and its closing report identify exactly what shipped, what remains optional and the next selected product action, link the implementation, migration, evaluation and review evidence, and state whether fixed packets and semantic retrieval were included or deferred.
- Source: MB section 17 — CL-12, and "The closing report should link implementation, migration, evaluation and review evidence. State clearly whether fixed packets and semantic retrieval were included or deferred."
- Source: WF, HANDOFF's local section — the four closing items, and "**Local scope completion** needs all task acceptance, verified integration and resulting main, observed branch and worktree disposition, and a closing report."
- Source: WF, PROTOCOL section 5 — "Distinguish passed/failed/not-run; preserve failures/interruptions."; PROTOCOL section 6 — "record useful supported finding or skip rationale; respect opt-outs/ownership."
- Acceptance: The closing report lists each checklist item CL-01 to CL-12 with its state and its evidence, and each of the 18 first-release acceptance cases with its outcome.
- Acceptance: The report states that fixed context packets (M3) and semantic retrieval (M4) are deferred, with MB's condition for each.
- Acceptance: Failed and not-run checks, uncovered acceptance cases, unreviewed records and remaining evidence gaps are listed as such; none is left out or reported as passed.
- Acceptance: `task.json` agrees with the actual acceptance of each requirement, the session checkpoint follows the session template, CURRENT points to both, and STATUS and CURRENT state the result and the next action concisely, with the lease recorded as released.
- Acceptance: The scope applies its own closeout procedure (REQ-036) and records its disposition. The task is recorded as done only when all its acceptance, the verified integration and resulting main, the observed disposition of branch and worktree and the closing report exist; otherwise it stays `in_progress`, `blocked` or `review` with one exact next action.
- Depends on: REQ-049

### REQ-051 — Results are described within their limits
- Requirement: Every record, report and summary of the scope describes the result as development memory within its limits. It claims no running 3D object memory, no change of the language, no trained model, no proof that OntoKin improves agent performance, no qualification of the language, no completed Blender baseline, no comparative authoring benefit, no automatic learning by the application, and nothing about C272 beyond what C272's report states.
- Source: MB, "Purpose and decision" — "This is **development memory**. It helps agents develop and assess OntoKin. It does not give a running 3D object memory, change the language, train a model, or establish that OntoKin improves agent performance."
- Source: MB section 17 — "Do not imply that a successful memory upgrade qualifies the language, completes the Blender baseline or demonstrates comparative authoring benefit."; MB section 9.4 — "C272 used a scripted client on three fixed cases from one known family. It did not run a model comparison. Memory work must not turn those results into a claim of agent advantage."
- Source: MB section 8.1 — "Do not claim that the application has automatically learned or that all future agents will retrieve the record without a workflow step."; MB, "Basis and limits of this brief" — "Performance and usability targets in this document are proposed targets, not measured results."
- Source: MB section 9.3 — "If private persistent memory or full-history inheritance cannot be controlled, label the limitation and do not claim a clean independent or repository-only recovery test."; AG — "Claim no untested destination, universal numerical accuracy, unrun benchmark/job or whole-product coverage from a small corpus."
- Acceptance: The report has a part on limits that names each of these non-claims and gives the environment and the corpus revision of every measured number.
- Acceptance: No changed capability record, memory record or summary states more about C267, C268 or C272 than their own sources state.
- Acceptance: A session that had private application memory or inherited history is not described as a repository-only recovery or as a clean independent test.
- Depends on: None.

### REQ-052 — The effort stays in proportion, and the scope does not grow
- Requirement: The effort of each check and gate stays in proportion to what it checks, the owner is told plainly before a step goes on whose cost is far larger than the change it checks, and the scope adds no memory function beyond this document because the function would be possible.
- Source: AG, owner direction of 2026-11-28 — "When checking would cost far more than the change it checks, tell the owner plainly before going on."
- Source: MB section 13 — "Do not keep expanding memory infrastructure because additional features are possible."; MB section 2 — its heading "Keep the first release small"; MB section 11, step 4 — "Do not make complete historical requalification a prerequisite for useful new retrieval."
- Source: WF, PROTOCOL section 4 — "no repeated capability-only phases".
- Acceptance: Before a verification or pre-merge step whose cost is far larger than the change it checks is continued, a plain statement to the owner names the step, its estimated cost and the ordinary alternative.
- Acceptance: The task's plan has no phase whose only result is a record of capability, readiness or audit that no requirement of this document needs.
- Acceptance: The report does not offer the number of tests or checks as evidence of correctness.
- Depends on: None.

## Decisions

- D01 — One document for the first release. MB names M1 and M2 as "the recommended first release", makes fixed context packets "a following bounded increment" and allows semantic retrieval "only after measured keyword-search failures justify it". This document therefore carries M1 and M2. M3 and M4 are listed under "Out of scope" with MB's conditions; they are not requirements here, and the closing report names them as deferred (REQ-050).
- D02 — MB is a brief that the owner supplied. Its recommendations for the first release are captured as requirements because the owner made it the subject of this document. They are settled by the owner's approval of this document, not by this capture. Each checkable statement of MB about the OntoKin repository was compared with the files at MB's reviewed revision, which is also the head at capture; the table "MB's statements checked at capture" gives the result. None was contradicted, and one is imprecise: relationships have no identifier of their own (REQ-009).
- D03 — No selection is recorded. MB says that it "does not assert that a new task is already active", CURRENT says that the owner chooses the next scope, and LOCAL-START-HERE tells a session with no selected scope to report the state and ask. The invocation of to-trd asks for requirements. This document therefore treats the selection as a separate act of the owner (REQ-002), and its approval approves the requirements only.
- D04 — How MB's parts map to this document's requirements:

| MB | This document |
| --- | --- |
| "Purpose and decision", "Basis and limits of this brief" | Destination; REQ-001, REQ-002, REQ-004, REQ-051 |
| Section 1 | REQ-006, REQ-027, REQ-036, REQ-043 |
| Section 2 | REQ-005, REQ-006 |
| Section 3 | REQ-007 to REQ-013 |
| Section 4 | REQ-014 to REQ-020 |
| Section 5 | REQ-022, REQ-032 |
| Section 6 | REQ-021, REQ-028 to REQ-033 |
| Section 7 | REQ-034 for the first release; the rest is out of scope |
| Section 8 | REQ-035 to REQ-039 |
| Section 9 | Out of scope (M3); its limits on claims appear in REQ-051 |
| Section 10 | REQ-031, REQ-040, REQ-041 |
| Section 11 | REQ-023 to REQ-027 |
| Section 12 | REQ-007, REQ-042 |
| Section 13 | REQ-004, REQ-052 |
| Section 14 | REQ-043, REQ-044 |
| Section 15 | REQ-045 |
| Section 16 | REQ-046 to REQ-048 |
| Section 17 | REQ-049, REQ-050, REQ-051 |

| MB's acceptance case | Requirement that states it |
| --- | --- |
| MEM-AC-01 | REQ-009, REQ-024 |
| MEM-AC-02, MEM-AC-03 | REQ-008 |
| MEM-AC-04, MEM-AC-05 | REQ-016 |
| MEM-AC-06, MEM-AC-07, MEM-AC-08 | REQ-017; for the absence of a fetch also REQ-033 |
| MEM-AC-09 | REQ-019 |
| MEM-AC-10 | REQ-036 |
| MEM-AC-11 | REQ-030, REQ-032 |
| MEM-AC-12 | REQ-029, REQ-030 |
| MEM-AC-13 | REQ-033 |
| MEM-AC-14 | REQ-040 |
| MEM-AC-15 | REQ-041 |
| MEM-AC-16 | REQ-037 |
| MEM-AC-17 | REQ-038 |
| MEM-AC-22 | REQ-028 |
| All 18 together | REQ-043 |
| MEM-AC-18 to MEM-AC-21 | Out of scope |

| MB's checklist item | Requirements |
| --- | --- |
| CL-01 | REQ-008, REQ-009, REQ-023, REQ-024, REQ-026 |
| CL-02 | REQ-011, REQ-014 to REQ-017 |
| CL-03 | REQ-029, REQ-030, REQ-044, REQ-045 |
| CL-04 | REQ-028 |
| CL-05 | REQ-033 |
| CL-06 | REQ-027 |
| CL-07 | REQ-036, REQ-037 |
| CL-08 | REQ-040, REQ-041 |
| CL-09 | REQ-046, REQ-047 |
| CL-10 | REQ-048 |
| CL-11 | REQ-049 |
| CL-12 | REQ-050 |

- D05 — How MB's wording is read. MB calls its field names, values, defaults, commands and file names recommendations or proposals. This document requires the behavior and takes MB's names as the starting point, and a departure needs a recorded reason (REQ-003). Where MB states a rule without that reservation, in words such as "must", "must not", "never" or "do not", the rule is required as MB states it. The diagnostic codes of section 4.2 are introduced by MB with "such as", and the assessment values of section 4.1 as "Suggested values"; both are therefore names under REQ-003, while the distinctions that they express are required.
- D06 — Choices left to planning and implementation, each bounded by the requirement named: the exact JSON shape of the version-2 fields and of a binding (REQ-007, REQ-010, REQ-011); whether `retracted` is added (REQ-022); the controlled list of tags (REQ-010); whether an alias table exists (REQ-029); whether a module beside the helper exists, and the names of the new files (REQ-042); the command forms of the audit, the migration and the summary generator (REQ-021, REQ-024, REQ-038); the ranking weights (REQ-029); the form and place of the evaluation fixture and who holds its unseen part (REQ-044); whether the exercises of MEM-AC-10 and MEM-AC-14 to MEM-AC-16 are automated tests or recorded exercises (REQ-043); one task or two (REQ-004); and the task ID, the branch, the worktree and the directories for records and evidence. MB delegates these when it says "Finalize the exact schema once", "Confirm naming against the current repository" and "if the local agent can keep the work reviewable".
- D07 — Increments. By MB's table, M1 is REQ-007 to REQ-027 and M2 is REQ-028 to REQ-039 with REQ-044 and REQ-045. REQ-001 to REQ-006, REQ-042, REQ-043 and REQ-046 to REQ-052 frame both. The update sequence of REQ-040 applies from the first change of a catalog, while its exercise and that of REQ-041 belong to M2, whose exit condition names "conflict handling". The snapshot rule of REQ-031 serves the audit of M1 and the lookup of M2; with two tasks the plan places it where the first reader needs it. The plan may move this boundary as long as each increment meets the exit condition of MB's table.
- D08 — The primary-hit rate has a target and no pass mark. MB says "aim to retrieve the designated primary useful record in the first five results for every core case" and "Treat failures as concrete ranking or metadata work", and it uses "Require" only for the two zeros: no known case of superseded guidance presented as current, and no invented verification claim. REQ-045 therefore makes the two zeros conditions, and makes a remaining miss a published, named item of open work. Whether recall is "useful on the frozen evaluation set" (CL-03) is judged in the independent review on the published numbers (REQ-048).
- D09 — Recovery accuracy is reported only if it is measured. MB lists it among its "Recommended measurements", introduces the comparison of agent recovery with "If comparing", does not name it in the checklist of section 17, and assigns the case of a repository-only recovery, MEM-AC-20, to M3. It is therefore no completion condition of the first release (REQ-045).
- D10 — Templates. MB's file table asks to add "compact declared-memory inputs and packet references where useful". Packets do not exist before M3, so the first release adds at most the compact recall entries (REQ-035), and packet references wait for M3.
- D11 — What comes from the repository and not from MB's words. Four points were added from inspection, each under a requirement that MB supplies: the disposition for the capability `localized-repair-qualification` after C272, which requires a recorded disposition and no particular change (REQ-036); the version-2 validation rule for a cited path that no longer exists, because today's validator fails on it (REQ-017); the statement that relationships have no identifier of their own (REQ-009); and the name of the existing test whose expectation changes deliberately (REQ-008).
- D12 — Wording. Acceptance lines that go beyond the words of a source only make a sourced requirement observable, for example by naming the test, the record or the comparison that shows it. Quotations of MB leave out its reference-link markers, and quotations of repository files join lines that the file wraps and leave out link targets; no other change is made inside quotation marks.
- D13 — Æther-Flow is reference design. MB asks to "Adapt the useful evidence and retrieval practices from Æther-Flow" and to "Adapt the behavior to OntoKin's existing ownership model". The adapted practices are the ones that MB writes out, and they are captured here from MB. The four Æther-Flow documents were not read at capture, and nothing of that project's framework is imported (REQ-006). Whether a design choice needs them to be read is a matter for the plan.

## Open questions

None.

## Not yet specified

None.

## Assumptions

- Accepted: "The local OntoKin development agents" in MB are sessions that work in local mode in the owner's persistent clone or its worktrees. Basis: MB section 16, "Use the actual checkout's prepared environment."
- Accepted: The phrases "the existing workflow" and "existing authorization" in MB's first action mean the repository workflow of AGENTS, PROTOCOL and the three workflow skills, in which the owner selects a scope and the agent then works within it. Basis: MB section 2, "Use the existing authorization and integration process for scoped updates."; AG, "within selected scope".
- Accepted: "The first release" is M1 and M2 together. Basis: MB section 13, "M1 and M2 constitute the recommended first release."
- Accepted: The phrase "existing lookup consumers" in MEM-AC-22 means the callers of `lookup` in the current instructions and the helper's own tests, as the scope finds them at its start. Basis: G, the callers observed at capture; REQ-028 has them inspected again.
- Accepted: The phrase "the assigned canonical writer" in MB section 8.2 means the one agent that the scope's Director assigns to edit the catalogs, and writes to main belong to the holder of the lease. Basis: SK, ontokin-learning, "Only the assigned canonical writer edits memory; others propose evidence/allowed scope through the Director."; WF, PROTOCOL section 7.
- Accepted: The phrase "every core case" in MB section 15 means each of the twelve questions EQ-01 to EQ-12. The two no-match questions are judged by their empty result, and the paraphrases are reported as their own class. Basis: MB section 15, "For the initial curated questions"; MB section 14.
