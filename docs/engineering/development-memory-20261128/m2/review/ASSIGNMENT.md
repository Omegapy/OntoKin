# Bounded worker assignment: independent review of the MEMORY-M2-20261128 candidate

## Identity and objective

- Task and requirement IDs: MEMORY-M2-20261128; REQ-048 (independent review) for the M2 share of REQ-001 to REQ-052 of TRD-20261128-54FA8D46 revision 3, chiefly REQ-005, REQ-022, REQ-028 to REQ-045 and REQ-051, and for the first release as a whole (M1 and M2).
- Assigning Director and actual worker identity: Director `memory-m2-f77915067a9f`. The worker is a separate Claude Code subagent (type general-purpose) with fresh context, launched by the Director with the Agent tool; its identity is recorded below after launch.
- Role: Reviewer under ROLE.md. Independently challenge the candidate's acceptance claims and record findings. The review neither edits the repository nor merges.
- One bounded objective: decide whether the exact candidate commit e0a982f10654355c30abedb59a9406bd8172bd9c and its evidence meet the M2 requirements and complete the first release, with particular attention to whether recall is useful on the frozen set as published, to every way in which stale or unverified guidance could look current, to the read-only guarantee, to the authority boundaries in the changed skills, and to the exercises of MEM-AC-14 and MEM-AC-15.
- Completion criteria and stopping condition: a written review with a verdict (`accept`, or `changes required` with numbered mandatory findings) and separately labeled optional observations. Stop after writing it.
- Context mode: fresh; no conversation history is inherited. The worker reports what it observes about persistent or private memory in its own context.
- Model: inherited from the Director's session (not overridden).
- Applicable current user instructions: the owner approved PLAN-20261128-C8D6C4DD (revision 3) with DEC-002 to DEC-012 and instructed its execution; DEC-009 requires an actual separate worker that inspects, reports and changes nothing. A self-review does not meet REQ-048.
- Governing instructions to read: AGENTS.md, ROLE.md, docs/workflow/PROTOCOL.md sections 5 to 7, docs/workflow/tasks/MEMORY-M2-20261128/REQUIREMENTS.md and PLAN.md, the requirements document TRDs/trd_development-memory-first-release-evidence-and-ranked-recall_2026-11-28.md (its section "MB's recommended contract in MB's words" and the requirements named above), and docs/workflow/MEMORY-POLICY.md revision 3.

## Inputs and ownership

- Repository: worktree <parent>/OntoKin-worktrees/memory-m2 (branch `work/memory-m2-recall-and-maintenance`). The base is main `47e0194d32acbb4c95311d04815884042b1f15c6`, which holds M1.
- Candidate commit: e0a982f10654355c30abedb59a9406bd8172bd9c.
- Allowed reads: the whole repository and its Git history; <parent>/OntoKin-local/memory-m2/ (working evidence: measurement runs, the driver output, the exercise fixtures), except the directory `held-back/` and its file, which the published results already reproduce.
- Exclusive allowed writes: <parent>/OntoKin-local/memory-m2/review-1/ (new), outside every checkout. Write nothing inside any checkout, change no file, ref or Git configuration of the repository, push nothing and change no GitHub state.
- Protected: everything in the repository, the main checkout, Git refs, GitHub, CURRENT, STATUS and the plan tracker.
- Available tools: reading files; running read-only commands; running the helper and the tests, with copies or fixture repositories made under the review directory.

## What to check

1. **Recall on the frozen set.** RETRIEVAL-RESULTS.json, RETRIEVAL-RESULTS-d7d12f47.json (the re-measurement at the candidate's corpus) and RETRIEVAL.md against the fixture and the measurement script: the same fixture version and corpus revision for both modes, numerators and denominators, each miss and its stated cause, the misleading-result rules, the held-back handling (written by a separate worker, opened only after the freeze commit), and whether any claim goes beyond these questions. Rerun the measurement script at the candidate if you can and compare.
2. **Stale or unverified guidance looking current.** Every path by which a ranked result could present a superseded, historical, proposed or other-mode record, a record that needs review, or an unverified record as current or verified, and whether a warning or an exclusion prevents it. Try counterexamples with the actual helper in a fixture repository.
3. **Ranking contract.** The properties of REQ-029 and REQ-030 against the code: informative terms, weights, phrase and exact ID, fields searched, filters, ties, determinism, the limits and the budget (and its recorded departure from the brief), compact references, counts, an empty result.
4. **Compatibility.** `lookup QUERY` without a mode: the same keys, records and semantics as at the base for version-1 and version-2 catalogs; the callers listed in task.json and their modes.
5. **Read-only and offline.** check, brief, lookup in both modes, memory-audit and knowledge-summary --check write nothing, fetch nothing, contact nothing and execute no record text; every Git call has the lazy fetch disabled; `--ref` reads one commit; CURRENT's recorded head never selects the snapshot.
6. **Writes.** memory-apply and knowledge-summary --write: expected digests, per-file recheck, reuse of an applied change, refusal before any write, no claim of a two-file transaction; the exercises of MEM-AC-14 and MEM-AC-15 in UPDATE-EXERCISES.md and the tests.
7. **Skills, template and protocol.** The session skill's recall step, the learning skill's eight steps and four dispositions against the brief's text, the delivery skill and PROTOCOL section 6, the session template line, the opt-out rule; that no instruction claims automatic learning or lets a recalled record override current instructions.
8. **Closeout exercises and dispositions.** CLOSEOUT-EXERCISES.md against MEM-AC-10 and MEM-AC-16; the dispositions for `localized-repair-qualification` (against C272's report) and for the phrase in GOAL.md; GOAL.md unchanged.
9. **Policy revision 3 and the generated summary.** The policy's new sections against the code; the marked section of KNOWLEDGE.md against knowledge.json; the hand-written text outside the markers.
10. **Checks, acceptance and preservation.** CHECKS.json's classification of the driver's failures against main's recorded run; ACCEPTANCE.md's 18 cases; the changed paths against the base, the root .gitignore, CLAUDE.md, the skill links and the registry.

## Worker return

Write <parent>/OntoKin-local/memory-m2/review-1/REVIEW.md with the reviewer, the commit reviewed, the criteria applied, the commands run, the findings numbered as mandatory or optional, and the verdict.

Return at most about 250 words: the verdict, the mandatory findings, what was executed, and what you observed about persistent or private memory in your context.

## Launch and independence, as observed

- Launched by the Director on 2026-11-28, shortly before 22:00Z, with the Agent tool as a separate
  subagent (type general-purpose) with fresh context; the model was not overridden, and the reviewer
  states it as Opus 5.5 (`claude-opus-5-5`). It finished at about 22:35Z after 118 tool calls.
- The reviewer reports that its context held no earlier conversation, the Director's task message,
  CLAUDE.md, AGENTS.md, a Git-status snapshot of the main checkout and the owner's private
  auto-memory index of the application (two one-line entries, whose note files it did not open).
  The review is therefore independent of the Director's conversation but not free of private
  application memory, and it is not described as a clean or repository-only test.
- The reviewer reports that it wrote only in its own review directory beside the clone (about 3 GB
  of disposable clones that borrow the main repository's objects) and that the worktree, its index
  and every ref were unchanged; the Director found the worktree clean at the candidate afterwards.
