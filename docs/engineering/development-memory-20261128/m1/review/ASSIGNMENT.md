# Bounded worker assignment: independent review of the MEMORY-M1-20261128 candidate

## Identity and objective

- Task and requirement IDs: MEMORY-M1-20261128; REQ-048 (independent review) for the M1 share of REQ-001 to REQ-052 of TRD-20261128-54FA8D46 revision 3, chiefly REQ-005 to REQ-027, REQ-031, REQ-033, REQ-034, REQ-040, REQ-042, REQ-043 and REQ-051.
- Assigning Director and actual worker identity: Director `memory-m1-8c221f286adc`. The worker is a separate Claude Code subagent (type general-purpose) with fresh context, launched by the Director with the Agent tool; its identity is recorded below after launch.
- Role: Reviewer under ROLE.md. Independently challenge the candidate's acceptance claims and record findings. The review neither edits the repository nor merges.
- One bounded objective: decide whether the exact candidate commit a048bb3e3f894e9a8d37a99700bfed92f127ef28 and its evidence meet the M1 requirements, with particular attention to the migration, to every way in which a record could look more verified than it is, to the authority boundaries of REQ-005, to the contract documents and to the handling of interrupted and conflicting writes.
- Completion criteria and stopping condition: a written review with a verdict (`accept`, or `changes required` with numbered mandatory findings) and separately labeled optional observations. Stop after writing it.
- Context mode: fresh; no conversation history is inherited. The worker reports what it observes about persistent or private memory in its own context.
- Model: inherited from the Director's session (not overridden).
- Applicable current user instructions: the owner approved PLAN-20261128-C8D6C4DD (revision 3) with DEC-002 to DEC-012 and instructed its execution; DEC-009 requires an actual separate worker that inspects, reports and changes nothing. A self-review does not meet REQ-048.
- Governing instructions to read: AGENTS.md, ROLE.md, docs/workflow/PROTOCOL.md sections 5 and 6, docs/workflow/tasks/MEMORY-M1-20261128/REQUIREMENTS.md and PLAN.md, the requirements document TRDs/trd_development-memory-first-release-evidence-and-ranked-recall_2026-11-28.md (its sections "MB's recommended contract in MB's words" and the requirements named above), and the plan's PHASE-002 to PHASE-005 files.

## Inputs and ownership

- Repository: worktree <parent>/OntoKin-worktrees/memory-m1 (branch `work/memory-m1-evidence-foundation`). The base is main `816a668bd0288b0f841c903c3e62ec3592dad562`.
- Candidate commit: a048bb3e3f894e9a8d37a99700bfed92f127ef28.
- Allowed reads: the whole repository and its Git history; <parent>/OntoKin-local/memory-m1/ (working evidence: migration steps, the driver output, focused-check logs).
- Exclusive allowed writes: <parent>/OntoKin-local/memory-m1/review-1/ (new), outside every checkout. Write nothing inside any checkout, change no file, ref or Git configuration of the repository, push nothing and change no GitHub state.
- Protected: everything in the repository, the main checkout, Git refs, GitHub, CURRENT, STATUS and the plan tracker.
- Available tools: reading files; running read-only commands; running the helper and the tests, with copies or fixture repositories made under the review directory.

## What to check

1. **Migration.** The catalogs at the candidate against the pre-migration bytes of 816a668b read from Git: every identifier, every version-1 field, status, source and supersession link; only the contract's defaults or reviewed additions are new; the migration command's behavior (candidate only, digest-guarded write, idempotence).
2. **False confidence.** Every path by which the helper could report `supported`, `reviewed_current`, `retained`, a verified byte match or an observed execution result, and whether a negative case refuses it: matching bytes without a review, a changed record after its review, supersession, a changed input, a basis difference, an unavailable object, altered evidence, an LFS pointer, an external URL, an incomplete receipt, a binding without a digest. Try to construct a counterexample with the actual helper in a fixture repository.
3. **Authority boundaries (REQ-005).** No output presents a record as an instruction, a permission, a test result of the present revision or the live head; every output keeps the helper's notice; no catalog field holds current task state; CURRENT and STATUS keep their roles.
4. **Contract documents.** docs/workflow/MEMORY-POLICY.md and MEMORY-SCHEMA-MAPPING.md against the code and against the requirements: fields, vocabularies, null rules, validation rules, departures and their reasons, the rollback, and whether any requirement was weakened.
5. **Read-only and offline.** check, brief, lookup and memory-audit write nothing, fetch nothing, contact nothing and execute no record text; every Git call goes through one function with the lazy fetch disabled.
6. **Interrupted and conflicting writes.** The expected-digest rule of every write path, the statement that two file replacements are no transaction, and that no lease, lock or journal was added. (The exercises MEM-AC-14 and MEM-AC-15 belong to M2.)
7. **Tests.** Whether the tests in tests/test_workflow_memory.py change real bytes and run the helper's own reader; whether the one changed expectation in tests/test_chat_workflow.py is the one that REQ-008 names and nothing else changed.
8. **Reviewed records.** For at least four of the thirteen reviewed entries of RECORD-REVIEW.md, whether the bindings, class, limitations and verdict rest on the bound sources and whether any states more than its sources.
9. **Guide correction and limits.** The changed paragraph of docs/workflow/KNOWLEDGE.md against the C267 and C268 sources; REQ-051's non-claims in every new record.
10. **Checks and preservation.** CHECKS.json's classification of the driver's failures against main's recorded run; the changed paths, the root .gitignore, the registry and the earlier evidence directories against the base.

## Worker return

Write <parent>/OntoKin-local/memory-m1/review-1/REVIEW.md with the reviewer, the commit reviewed, the criteria applied, the commands run, the findings numbered as mandatory or optional, and the verdict.

Return at most about 250 words: the verdict, the mandatory findings, what was executed, and what you observed about persistent or private memory in your context.

## Launch and independence, as observed

- Launched by the Director on 2026-11-28 with the Agent tool as a separate subagent (type general-purpose) with
  fresh context; the model was not overridden, and the reviewer states it as Opus 5.5.
- The reviewer reports that its context held no earlier conversation, the Director's task message, the project
  instructions and the owner's private auto-memory index of the application (two one-line entries, whose note
  files it did not open). The review is therefore fresh in conversation history but not free of private
  application memory, and it is not described as a clean or repository-only test.
- The reviewer reports that it wrote only in its own review directory beside the clone and that the worktree,
  its index and every ref were unchanged; the Director found the worktree clean afterwards.
