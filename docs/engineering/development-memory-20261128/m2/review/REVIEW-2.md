# Independent re-review of MEMORY-M2-20261128 (review 2)

**Verdict: accept.** No mandatory finding. All four findings of review 1 (M-1 to M-4) are
resolved, and I verified each one against the code, the records and my own runs. The twelve
observations are handled as RESPONSE.md says. My first review was wrong on one point, O-7, and
the Director's correction of it is right. The GOAL.md edit is exactly the approved wording and
stays within C268's sources. Seven new optional observations follow; none blocks integration.

## Reviewer, candidate and scope

- **Reviewer:** the same subagent that wrote review 1, continued by the Director with its
  context. Model: Opus 5.5 (`claude-opus-5-5`), not overridden. It is still a separate worker from
  the Director. Because it is the same worker, this re-review is not a fresh-context review; it
  is anchored on review 1's own findings. Written 2026-11-28, finished about 23:20Z.
- **Commit reviewed:** `c593ce4ff49141aa9701fc64ed95146ddfd8a48c` on
  `work/memory-m2-recall-and-maintenance`. The worktree and branch ref were at this commit, with a
  clean status, at the start and at the end.
- **Scope:** `git diff e0a982f1..c593ce4f` (10 commits, 24 files), judged against review 1's
  findings and observations, the requirements of TRD-20261128-54FA8D46 revision 3, and the new
  checks record. RESPONSE.md was read as the Director's claims, which I checked.

## What I executed

I used the M2 worktree's `.venv/bin/python` (CPython 3.12.13, macOS 26.6.2 arm64), with `-B` and
`TMPDIR` inside `review-2/`. Commands ran against `review-2/clone`, a `git clone --shared` detached
at the candidate. The literal comparison also used review 1's base helper and base clones, read
only. Logs are in `review-2/logs/` and scripts in `review-2/scripts/`.

| What | Result |
| --- | --- |
| `check` and `knowledge-summary --check` at each of the 10 new commits | passed (16 tasks) and no drift, at every commit |
| `test_workflow_memory.py` and `test_chat_workflow.py` at the candidate | 88 tests OK (83 plus `ReviewOneFindingTests`, 5); 119 tests OK |
| Documentation verifier at the candidate | `failures: []` |
| `memory-audit --ref c593ce4f` | `MEM-001`, `MEM-002`, `accepted-source` and `memory-local-state-in-checkpoint` are `supported`/`reviewed_current` with no diagnostic; the only `needs_review` is `memory-c272-ignored-evidence-files`, by its own review |
| Re-review bindings | the blob of `GOAL.md` at `74c7ff93` hashes to `7ae1f364…`, and `PROTOCOL.md` at `eb35a9dc` and at the candidate to `7d89fe99…`, as the bindings record; both re-reviews went through `memory-apply` with expected digests (`catalog-updates/goal-rereview`, `local-state-rereview`) |
| Counterexamples of review 1, rewritten for the fixes (`scripts/counterexamples2.py`) | 9 of 9 behave as RESPONSE.md says (details under M-1 to M-3 and O-7) |
| `measure_retrieval.py`, both modes, the 24 public questions | equal to RETRIEVAL-RESULTS-3bec31dc.json in every field, output sizes included; same classes as the d7d12f47 measurement; no exclusion by the new rules on the real corpus (`excluded_with_successor` and `excluded_by_review` are 0 for all 24) |
| Literal `lookup`, `check` and `brief`: base helper `47e0194d` against the candidate helper | 0 differences in 168 comparisons (candidate and base catalogs) and 0 in 84 (the schema-1 catalogs of `816a668b`) |
| 16 read commands under a hostile `GIT_DIR` | 21,356 paths of the clone, `.git` included, unchanged |
| Determinism; entry sizes | 24 of 24 byte-identical; 42 entries, largest 4,124, five largest 19,702, equal to LIMITS-CHECK.json |
| Routine driver record at `3b723bd4` | summary (`47eadcb9…`) and unit log (`b00d5ede…`) digests match CHECKS.json; 5,077 tests, the one known baseline failure and the three known skips; every other step passed; `git diff 3b723bd4 c593ce4f` is empty for `tools/`, `tests/`, `ontokin/`, `examples/` and `pyproject.toml` |

I did not rerun the routine driver, and I did not open `held-back/`.

## Review 1's findings

- **M-1, resolved.** `ranked_lookup` now leaves a memory record out by default when a successor
  names it, whatever its own status says, and counts it as `excluded_with_successor`. A current
  record, term or capability whose usable review says `historical_only` or `not_applicable` is
  left out and counted as `excluded_by_review`. Asked for, by `--include-history` or a named ID,
  these carry `successor_exists`, `review_historical_only` or `review_not_applicable`. My
  counterexamples confirm this, including with `--status current` and for a capability reviewed
  `historical_only`. `check` still accepts a predecessor left `current`; RESPONSE.md and the
  policy say so. A not-applicable value that comes from the execution mode is excluded earlier, as
  before, so nothing is counted twice.
- **M-2, resolved.** A compact reference keeps `scope`, `claim_class` and `review`. The output
  text, the docstring and the policy name exactly what it keeps. A legacy record keeps its scope
  (CE-4b), and a self-review stays visible (CE-4).
- **M-3, resolved.** Policy step 3, the MEM-AC-15 outcome in ACCEPTANCE.md and UPDATE-EXERCISES.md
  now say that the working-tree reader refuses a mixed pair only when the halves contradict each
  other. They say that otherwise only the dirty state and the expected digests show it, which
  matches CE-9.
- **M-4, resolved.** CHECKS.json records the driver at the code-final revision `3b723bd4` and the
  focused checks at `ee0f7c92`, with the code-identity rule. ACCEPTANCE.md names those revisions,
  corrects "records only" and "`memory.json` unchanged", and adds the GOAL.md change. My runs at
  `c593ce4f` cover the exact head (see R2-O7).

## Review 1's observations

| Observation | State |
| --- | --- |
| O-1, O-2 | Resolved: the `support_context_only` warning and the capability notes appear |
| O-3 | The pointers were updated in `1c67b05f` and lag one step behind the candidate (R2-O4) |
| O-4 | Resolved: the record is re-reviewed, and its rationale holds, since M2 changed only PROTOCOL section 6 (`02b5b021`) |
| O-5, O-6, O-8, O-9, O-10, O-11, O-12 | Resolved as RESPONSE.md says; O-12 by a test |
| O-7 | Policy wording corrected for dots and for the final-y rule. **My underscore claim was wrong.** `TOKEN`'s joiner class `[._/-]` contains `_`, so `TOKEN.findall("please explain mem_one now")` keeps `mem_one` whole. A ranked lookup on that query returns the record `mem_one` with the reason "ID named in the query". The Director's conclusion is right |

## The GOAL.md edit (`74c7ff93`) and the re-reviews (`09b37fd1`)

- **The edit.** A word diff shows one change, in line 29 only: "separate queued interface." became
  "the separate C268 interface, exact historical bytes only." That is the wording that
  CLOSEOUT-EXERCISES.md proposed at `e0a982f1`. Nothing else in GOAL.md changed (numstat 1/1).
- **Within C268's sources.** C268's README says that C268 "implements the fourth C260 interface"
  for "the original before and after source/GLB byte tuples". It also says that historical
  admission "means only that the original recorded bytes were read and their finite hinge
  declarations compared". The capability's limits read "Exact historical byte identity only". The
  new phrase says no more than these.
- **Authority.** The owner's approval is reported by the Director and recorded in task.json,
  PLAN.md's deviations and CLOSEOUT-EXERCISES.md. REQ-036 allows a reviewed GOAL.md edit by the
  scope's writer, which the closing report must name. I could not verify the owner's words myself.
- **Re-reviews.** The three entries that bind `GOAL.md` as an input were re-reviewed as labeled
  self-reviews. Each review postdates `74c7ff93`, pins it, and has a valid `record_sha256`, since
  the audit reports them `reviewed_current`. No other reviewed entry was left needing review.

## New optional observations

- **R2-O1.** The comment above `DEFAULT_BUDGET` (`tools/workflow_memory.py` line 991) still says
  "41 entries"; there are 42.
- **R2-O2.** ACCEPTANCE.md "Paths and preservation" lists the changes to `memory.json` as
  `d7d12f47` and `b1466959`. It omits `09b37fd1`, which re-reviewed `MEM-001` and `MEM-002` there
  and `accepted-source` in `knowledge.json`. CLOSEOUT-EXERCISES.md does name them.
- **R2-O3.** RETRIEVAL.md says every row at `3bec31dc` "equals the measurement at `f4a88cf6`".
  That holds for every scored field. The ranked output sizes differ, by −35 characters per row
  (the snapshot's branch field, since `3bec31dc` ran detached) and by +407 and +186 for EQ-01 and
  EQ-02 (the longer re-review rationales).
- **R2-O4.** CURRENT's `suggested_task`, task.json's `next_action` and SESSION.md's next action
  still say that the final candidate's checks are to be recorded. `c593ce4f` did that; the
  re-review is now the next step.
- **R2-O5.** With scope, claim class and review kept, a compact reference saves little: for
  `memory-local-state-in-checkpoint` it is 3,884 characters against about 4,119 in full. Under a
  tight budget, entries are therefore omitted, with a count and a reason, more often than
  shortened. This is correct under REQ-030 and only a trade-off to know about.
- **R2-O6.** The ranked output's `lifecycle` block still describes only status-based inclusion.
  The counts and the policy name the two new exclusions; the block could too.
- **R2-O7.** CHECKS.json's top-level `candidate` field means the code-final revision `3b723bd4`.
  The focused checks ran at `ee0f7c92` with ACCEPTANCE.md uncommitted. The reviewed head differs
  only in three record files, and my check, test and verifier runs there passed, so this is a
  labeling point only.

## Writes and preservation

I wrote only under `OntoKin-local/memory-m2/review-2/`: this file, `scripts/`, `logs/`,
`measure/`, `tmp/` and one clone of about 1 GB. The clone borrows the main repository's object
store through alternates and can be deleted, like review 1's three clones. I changed no checkout,
worktree, ref, index, Git configuration or GitHub state, used no network and installed nothing.

## Persistent or private memory in my context

The same as in review 1: the owner's private auto-memory index (two one-line entries; I opened no
note file), CLAUDE.md, AGENTS.md and a Git-status snapshot, plus now my own review-1 context. I
used none of it as evidence beyond review 1's published findings.
