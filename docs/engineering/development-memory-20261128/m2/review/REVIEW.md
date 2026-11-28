# Independent review 1 of MEMORY-M2-20261128

**Verdict: changes required.** Four mandatory findings (M-1 to M-4) and twelve optional
observations (O-1 to O-12). Recall on the frozen set is useful as published: my rerun at the
candidate reproduces every public row. The read-only guarantee and the literal compatibility hold
in everything I executed. The changes required are small. Two latent paths let stale guidance
look current in default ranked recall (M-1). A compact reference drops the `scope` that its own
output says it keeps (M-2). The policy overstates how far the working-tree reader detects a
half-applied update (M-3). The checks and the acceptance table describe an earlier revision and
contain one statement that is false at the candidate (M-4).

## Reviewer, candidate and independence

- **Reviewer:** a separate Claude Code subagent (type general-purpose), launched by Director
  `memory-m2-f77915067a9f` with the Agent tool. Fresh context: no conversation history, only the
  Director's prompt and this assignment. The model reports itself as Opus 5.5
  (`claude-opus-5-5`); the model was not overridden. Review written 2026-11-28, finished about
  22:35Z.
- **Commit reviewed:** `e0a982f10654355c30abedb59a9406bd8172bd9c` on
  `work/memory-m2-recall-and-maintenance`. The worktree `OntoKin-worktrees/memory-m2` was at
  this commit with a clean status at the start and at the end of the review. The branch ref was
  unchanged. Base: main `47e0194d32acbb4c95311d04815884042b1f15c6`.
- **Context received:** see "Persistent or private memory in my context" at the end.

## Criteria applied

- TRD-20261128-54FA8D46 revision 3 (SHA-256 `139f1b6e…`, unchanged since `3af6d9c2`): MB's
  contract in MB's words, REQ-005, REQ-022, REQ-028 to REQ-048 and REQ-051 for the M2 share, and
  MEM-AC-10 to MEM-AC-17 and MEM-AC-22 for the first release.
- `docs/workflow/MEMORY-POLICY.md` revision 3; AGENTS.md; ROLE.md; PROTOCOL sections 5 to 7.
- The task's REQUIREMENTS.md, PLAN.md and task.json, and the ten checks of the assignment.

## What I executed

Everything ran with the M2 worktree's interpreter
(`OntoKin-worktrees/memory-m2/.venv/bin/python`, CPython 3.12.13, macOS 26.6.2 arm64). It ran with
`-B` or `-I -B` and with `TMPDIR` inside this directory. Each command ran against copies made
under `review-1/`, never inside a checkout:

- `review-1/clone`: a `git clone --shared` of the main repository, detached at the candidate.
  `review-1/clone-base` is the same at the base `47e0194d`. `review-1/clone-v1` is the same at
  MB's revision `816a668b`, whose catalogs are schema 1. `review-1/base-tools` holds the base
  helper, extracted with `git archive`.
- Repository Git commands on the worktree were read-only (`log`, `diff`, `show`, `ls-files`,
  `ls-tree`, `rev-parse`, and `status` with `GIT_OPTIONAL_LOCKS=0`).

| What | Result | Log |
| --- | --- | --- |
| `check`, `knowledge-summary --check` at the candidate | passed (16 tasks); no drift | console |
| `unittest discover -p test_workflow_memory.py` at the candidate | 83 tests OK | `logs/test_workflow_memory.log` |
| `unittest discover -p test_chat_workflow.py` at the candidate | 119 tests OK | `logs/test_chat_workflow.log` |
| Documentation verifier at the candidate | passed, `failures: []` | `logs/verify.log` |
| `measure_retrieval.py`, both modes, the 24 public questions, at the candidate | Equal to the published d7d12f47 rows in first five, hits, ranks, returned and misleading. Output sizes are 35 characters smaller in every ranked row, which is the branch name a detached HEAD lacks | `measure/*-e0a982f1.json` |
| Each public question in ranked mode, twice | 24 of 24 byte-identical | `logs/determinism.log` |
| Literal `lookup` (40 queries, with and without `--json`), `check` and `brief`: base helper vs candidate helper, byte for byte | 0 differences in 168 comparisons on the candidate's and the base's catalogs; 0 in 84 on the schema-1 catalogs of `816a668b` | `logs/literal-compat.log` |
| 16 read commands under a hostile `GIT_DIR`/`GIT_WORK_TREE`: check, brief, lookup in both modes with and without `--ref` and with filters, memory-audit with `--ref`, `--path`, `--capability` and `--task`, `knowledge-summary --check`, plus a refused `memory-apply` | 21,350 paths of the clone, `.git` included, unchanged in content and mtime | `logs/readonly.log` |
| Entry sizes against the budget at the candidate | 42 entries; largest 4,440; five largest 19,909 | `logs/limits-check.log` |
| Counterexamples CE-1 to CE-9 with the candidate's own test fixtures and helper | as reported below | `scripts/counterexamples.py`, `logs/counterexamples.log` |

I only read, and did not run: the routine driver, the closeout exercise, the update exercise and
main's raw driver log. That log lies in `OntoKin-local/memory-m1`, outside my allowed reads. I
opened nothing in `held-back/`.

## Results by check

1. **Recall on the frozen set.** Fixture version 1 (SHA-256 `9818c214…`) was committed in
   `7c59a1f3`, at 20:43:27Z. That is before the first ranking commit `b62912c8`, at 20:50:45Z, and
   the fixture has not changed since. The helper files are byte-equal to the freeze record of
   `6878352f` (`de79b9af…`, `2ab9c676…`) and unchanged since `85f4d89f`. Both published
   measurements use one fixture version and one corpus revision for both modes. The counts
   recompute from the published rows. Among the 27 questions with a primary record, 26 hit and 21
   rank first. The ranked miss PP-01 is explained correctly; I recomputed its terms. NM-01's miss
   at `d7d12f47` is published with its cause. The held-back handling agrees across the fixture,
   task.json and the results: written at 20:41:25Z, ranking frozen at 21:26:06Z, file opened at
   21:26:17Z. I cannot verify that the file was not opened before the freeze. "What this does not
   show" stays within the questions. The misleading-result rules are narrower than "every way
   stale guidance can look current" (O-8, M-1).
2. **Stale or unverified guidance looking current.** The status paths are safe. Superseded,
   historical and proposed records are excluded by default and counted. Those included by
   `--include-history`, `--status` or an ID named in the query carry a status warning, and a
   superseded one names its successor (CE-6; `MEM-005` on the real catalogs at `--ref`). Other-mode,
   needs-review, unverified, mismatched and unavailable entries carry warnings. Two latent paths
   carry none (M-1). The compact reference loses applicability wording and review attribution
   (M-2).
3. **Ranking contract.** The code matches REQ-029 and REQ-030. Any informative term counts once by
   its best field, weighted by rarity. Several terms, adjacent pairs and an exact or named ID weigh
   more. The fields searched are those REQ-029 lists. Ties go to applicability, then evidence,
   then ID, inside exact score groups only. The output is deterministic. The limit is 5 and at most
   20, with a notice. The budget is counted in characters, the counts are complete, an empty result
   generates nothing, and there is no alias table. The 20,000 default departs from the brief's
   12,000 and is recorded with its measured reason, as REQ-003 asks (see O-6 for staleness).
4. **Compatibility.** Without a mode, the outputs are byte-identical to the base helper's (see the
   table). `--mode literal` is equal to the default, and ranked-only options are refused in the
   literal mode (but see O-12). The callers in `task.json` `lookup_callers` match a search of the
   current instructions. The two skills call `--mode ranked` explicitly. The default stays literal.
5. **Read-only and offline.** Every Git call of the helper goes through `run_git`, which uses
   `GIT_NO_LAZY_FETCH=1`, `protocol.allow=never`, `--no-optional-locks` and the caller's `GIT_`
   variables removed. The measurement script does the same. `--ref` builds one `CommitSnapshot`
   for both catalogs. No code path reads `observed_main` to choose a snapshot; it appears only in
   validation and in `new-task`'s note. The partial-clone test shows that an absent object is not
   fetched. My snapshot run found no write.
6. **Writes.** `memory-apply` requires both expected digests and validates the whole candidate
   over the working tree. It plans every file before writing, refuses a file that holds neither
   the base nor the candidate before any write (CE-8), rechecks each digest immediately before
   that file's replacement, and reuses an applied file. It claims no two-file transaction.
   `knowledge-summary --write` rewrites only the section between the markers and refuses if the
   guide changed while it ran. The MEM-AC-14 and MEM-AC-15 tests and UPDATE-EXERCISE.json agree
   with UPDATE-EXERCISES.md; see M-3 and O-9 for their limits.
7. **Skills, template and protocol.** The session skill places recall after the mode's reads and
   the task's records ("never before them") and calls it explicit. The learning skill carries
   MB's eight steps; MB's step 6 is split over steps 6 and 7. It names the four dispositions and
   keeps "Respect opt-outs; the user's current direction overrides any recorded preference". The
   delivery skill and PROTOCOL section 6 only refer to it. The template line is compact and names
   no packets. No changed instruction claims automatic learning or lets a recalled record override
   current instructions.
8. **Closeout exercises and dispositions.** CLOSEOUT-EXERCISES.md and the worker's record match
   MEM-AC-10 and MEM-AC-16. In MEM-AC-10, the old report keeps its SHA-256 and the capability is
   found by path and by capability ID. In MEM-AC-16, the "no durable change" disposition is in
   T3's record, and the repeat shows `already_applied` twice with nothing added. The corrections
   that followed were not exercised again, and the record says so. The new limits of
   `localized-repair-qualification` stay within C272's REPORT.md: one family, three frozen cases,
   one host, a scripted client, no model, delivered producer metadata, and no live physics or
   other destinations. The status stays `partial` and the report was added to its sources. GOAL.md
   is unchanged, with the disposition `review required` and a proposed wording for the owner.
9. **Policy revision 3 and the summary.** The section between the markers equals the rendering of
   the catalog (no drift), and the hand-written text outside it is new prose only. The policy
   matches the code except M-3, O-5 and O-7. The output text behind M-2 is in the code, not in the
   policy.
10. **Checks, acceptance and preservation.** CHECKS.json's classification holds as far as I can
    check it. The digests of the driver's summary and unit log match (`c9c61d0c…`, `dda8f920…`).
    The one failure, `test_force_contract…test_original_corpus_and_author_remain_byte_identical`
    (an `acceptance.json` digit), and the three Node-readback skips have the same IDs as main's
    recorded run in M1's CHECKS.json. `git diff 407fef2a 47e0194d` is empty for `ontokin/`,
    `tools/`, `tests/`, `examples/` and `pyproject.toml`. I could not compare the reason text with
    main's raw log. The root `.gitignore`, `CLAUDE.md` (it still imports `@AGENTS.md`), the
    registry, `pyproject.toml`, GOAL.md and `MEMORY-SCHEMA-MAPPING.md` are unchanged. The six
    entries of `.claude/skills` are mode `120000` links. No existing test expectation changed;
    only a docstring line was removed. The evidence manifest matches all 13 files. The only
    ignored file in the worktree besides `.venv` is the documented `build/local-environment`
    report. See M-4 for revision accuracy.

## Mandatory findings

**M-1. Default ranked recall warns only about stale states carried by `status`.**
`_warnings` (`tools/workflow_memory.py` line 1175) adds lifecycle warnings only from `status`. It
uses the computed successors only when the status is `superseded` (line 1181). The default
exclusion (line 1281) also keys on `status` alone. Two catalog states pass `check` and come back
from default recall with nothing in `warnings`:

- (a) A `current` record whose usable review says `applicability: historical_only` or
  `not_applicable`, which line 888 turns into the computed value. The policy permits this state:
  "or its review says so" (MEMORY-POLICY line 168), and the closeout table allows "applicability
  narrowed" without a status change (line 267). In CE-1 and CE-2, `M02` is returned by
  `lookup "feature value" --mode ranked` with `current_applicability: historical_only` (or
  `not_applicable`), `historical_support: supported` and `warnings: []`.
- (b) A record that a successor names in `supersedes` while its own status was left `current`.
  This is the half-done form of the policy's "publish a successor … and mark the predecessor
  superseded". `check` passes it, since `chat_workflow.py` line 383 checks existence and cycles
  only. In CE-3, the predecessor `M02` comes back by default with only `support_unverified`; its
  successor `M06` appears only in `navigation.successors`. Once reviewed current, the
  `needs_review` warning does name the successor (CE-3b).

Neither state occurs in the real catalogs at the candidate, so the published "0 misleading"
stands. These are exactly the paths that REQ-030 rules out: endorsed current guidance by
default, and obsolete guidance only on explicit inclusion and marked. REQ-045 adds zero stale
guidance that looks current, and MB 6.3 says free-text default searches must not return obsolete
guidance as current. The fix: treat computed `historical_only` or `not_applicable` applicability
and non-empty computed successors like their status counterparts, by default exclusion with a
count or at least a warning that names the reason or the successor. Add a test for each.
Optionally, let `check` or the audit flag a non-superseded record that has a successor.

**M-2. A compact reference drops `scope`, while the output says it keeps it.** `_compact` (line
1207) keeps a fixed list of fields (line 1210) that has no `scope`. Its docstring and the
output's `limits.compact_reference` (line 1358) both say it "keeps its status, warnings,
diagnostics, limitations, scope, sources and source bindings". For a legacy record, `scope` holds
the original applicability wording, because the migration kept it there instead of inventing
`limitations`, and `limitations` and `applicability` are both `null`. Its compact form then says
nothing about where the claim applies. A real case: `lookup "Why can current navigation be
misleading?" --mode ranked --budget-chars 1300` returns `MEM-009` as compact. Its dropped scope
reads "Browser-chat recovery and current documentation navigation; does not invalidate historical
observations.", and what remains is `limitations: null` and `applicability: null` (CE-4b gives the
same on a fixture). The compact form also drops `review`. A self-reviewed record therefore keeps
`supported`/`reviewed_current` but loses the review that says it is a self-review (CE-4). The new
`memory-routine-driver-partial-copy` is such a record.

Compact references did not occur in the 24 measured questions. They do occur with
`--budget-chars` or larger results, and at the candidate the five largest entries, measured as in
LIMITS-CHECK.json, fit the default budget by only 91 characters. This conflicts with REQ-030 ("No returned record lacks its
limitations or its source warnings") and with the helper's own description of its output. The
fix: keep `scope`, and preferably `claim_class` and `review` or at least its `reviewer`, in the
compact record, or correct the text. Add a test that asserts what the compact form keeps.

**M-3. The policy overstates the working-tree reader's detection of a mixed pair.** MEMORY-POLICY
line 403 ("After an interrupted write", step 3) says: "The working-tree reader refuses a mixed
pair with `catalog_inconsistent`." The reader refuses only pairs that contradict each other, such
as a memory link to a capability absent from the knowledge catalog. In CE-9, an interrupted update
whose halves do not reference each other is accepted. Afterwards, `check`, `memory-audit` and the
ranked lookup all exit 0 and return the half-applied record `M12`; only `dirty: true` shows the
state. The test and the exercise (UPDATE-EXERCISES.md B2; ACCEPTANCE.md line 41, "the working tree
is diagnosed") use a linked candidate, so they show only the detectable case. Recovery still works
if step 2 (compare the digests) is followed. Even so, the contract claims more than the code does
(REQ-041, REQ-051). The fix: reword step 3 and the MEM-AC-15 outcome to say that the reader refuses
a pair only when the two files contradict each other and otherwise reports a provisional, dirty
snapshot. Name this limit in UPDATE-EXERCISES.md "What these exercises do not show".

**M-4. The checks and the acceptance table describe `4bfd28ab`, not the candidate.** CHECKS.json
names `"candidate": "4bfd28ab…"`. ACCEPTANCE.md says "Revision tested: 4bfd28ab … The commits after
it change records only" (lines 10 to 11) and "`memory.json` … unchanged" (line 72). At
`e0a982f1`, commit `d7d12f47` has added the memory record `memory-routine-driver-partial-copy`.
That catalog change is an input of `check`, of the real-catalog test
`test_real_catalogs_navigate_the_mem_005_chain` and of every ranked result. task.json still records
TASK-034 as `not_done`, and its next action is work that CHECKS.json already records. REQ-046 asks
for `check`, both focused test files and the documentation verifier on the candidate's exact
revision, and REQ-043's table must give the revision. PROTOCOL section 5 adds "Changed inputs:
affected checks."

My own runs of these checks at `e0a982f1` passed, so this is a gap in the record, not a failure.
After M-1 to M-3, run and record those checks on the final candidate. Since the fixes change code,
the classified routine driver run is also needed. Correct ACCEPTANCE.md's revision and the two
false statements.

## Optional observations

- **O-1.** A review with support `context_only` and applicability `current` gives `reviewed_current`
  without a warning, and `--applicable-only` returns it (CE-1c). M1's policy allows this, but "the
  sources give context, not support" deserves a warning like `support_unverified`.
- **O-2.** Capability statuses `documented`, `deferred` and `unimplemented` carry no warning text.
  For example, EQ-07 returns `local-validation` (`documented`) as `supported`/`reviewed_current`
  with no warning. A short status note would make "no output reports `documented` as verified"
  explicit.
- **O-3.** The checkpoint pointers are stale at the candidate. CURRENT.json's `suggested_task`
  still names TASK-022. SESSION.md (21:17:45Z) names TASK-029 and then TASK-032 as next. task.json's
  `next_action` names completed TASK-034 work, and PLAN.md shows TASK-034 not done. PROTOCOL
  section 7 asks a reviewable checkpoint to record the exact head, the executed tests and the exact
  handoff action.
- **O-4.** M2's change of PROTOCOL section 6 turned `memory-local-state-in-checkpoint` from
  `reviewed_current` at the base into `needs_review` at the candidate (`source_changed` on its
  `protocol` binding). It appears, correctly warned, in the first five of five public questions
  (EQ-05, EQ-08, EQ-12, PP-01 and PP-06). No
  record names it yet. The scope's own closeout (TASK-037) should re-review it or record
  `review required`.
- **O-5.** The audit schema `ontokin.memory-audit/1` gained fields after M1 was released on main:
  `origin`, `reverse_map.tasks` and `filter.tasks`. Yet the policy (line 133) still says the output
  is "in the form that revision 2 of this document describes". Either bump the version or state
  that additive fields keep it, and fix the sentence.
- **O-6.** The budget counts entries as compact JSON, but the command prints indented JSON with
  overhead. For EQ-08, `used_chars` is 18,106 of 20,000 while the printed output is 26,932
  characters. LIMITS-CHECK.json (`b62912c8`, 41 entries, five largest 19,411) predates two catalog
  changes. At the candidate I measured 42 entries and a five-largest total of 19,909.
- **O-7.** The policy (line 294) says an ID "with a digit, hyphen, underscore or dot" counts as
  named inside a longer query. `TOKEN` splits on underscores, though, and `IDENTIFIER` forbids
  dots, so an underscore ID is named only as the whole query. No real ID has one. `stem` also maps
  a final y to i, which the policy's description omits.
- **O-8.** The third misleading rule of `measure_retrieval.py` compares the ranked lookup's
  assessment with the audit's computation, which is the same code on the same snapshot, so it
  cannot fail in ranked mode. None of the rules would catch the M-1 states. RETRIEVAL.md could say
  this.
- **O-9.** MEM-AC-14 is exercised with both writers on one working tree. Writers in two worktrees
  would each pass `memory-apply` and meet only at the Git merge. UPDATE-EXERCISES.md could say so.
- **O-10.** The session skill's recall command uses `python3`, while local mode runs
  `.venv/bin/python`. README says so, but the skill line does not.
- **O-11.** ASSIGNMENT.md says the worker's identity "is recorded below after launch", but it was
  not recorded when I read it. REQ-048 wants the assignment to record context mode and
  independence. This review records both.
- **O-12.** In literal mode, `lookup hinge --limit 0` (or `--budget-chars 0`) is silently accepted
  because the guard tests truthiness, while `--limit 3` is refused.

## Re-review

The fixes are local. M-1 and M-2 need code and tests in `tools/workflow_memory.py` and
`tests/test_workflow_memory.py`; M-3 is wording in the policy, ACCEPTANCE.md and
UPDATE-EXERCISES.md; M-4 is a rerun and a correction of the records. A re-review limited to those
diffs and the new checks record would be proportionate. If the ranking code changes, the
measurement no longer has unseen held-back entries (task.json `rule`). A remeasurement, which the
M-1 change can leave unchanged on this corpus, should say so.

## Writes and preservation

I wrote only under `OntoKin-local/memory-m2/review-1/`: this file, `scripts/`, `logs/`,
`measure/`, `tmp/`, `base-tools/` and three clones. The clones take about 3 GB of working trees and
borrow the main repository's object store through alternates; delete them at will. I changed no
checkout, worktree, ref, index, Git configuration or GitHub state, used no network and installed
nothing.

## Persistent or private memory in my context

The application loaded the owner's private auto-memory index for this project into my context. It
has two one-line entries: "Downloads reads can stall" and "Proportionate merges". This is what
`memory-subagent-private-memory` describes. The same context also held CLAUDE.md, AGENTS.md and a
Git-status snapshot of the main checkout. I opened neither memory file, used neither entry as
evidence, and weighed proportion only through AGENTS and REQ-052. This review is therefore
independent of the Director's conversation but not free of private memory.
