<!-- Copy of the reviewer's third round (SHA-256 001a55405738a747cafb98581a9c40f958fe295d2c149250973a7c7d3d02c20e, kept beside the clone in OntoKin-local/memory-m1/review-3/), unchanged. -->
# Third-round review of MEMORY-M1-20261128 at 407fef2a

**Verdict: `changes required`, with one item left, and that item is records only.**

- R2-M1 is resolved: code, test and policy text.
- The three documents of R2-M2 now state only what happened.
- The other half of R2-M2 is not done yet. CHECKS.json still describes `494beb2c` and `e134d1d2`.
  It must record the checks of the changed candidate (contents below).
- No further code review is needed. Once CHECKS.json is recorded in a records-only commit, I can
  confirm it against the logs.

## Reviewer, scope and rules

- **Reviewer.** The same subagent as rounds 1 and 2, continued in the same context. This round is
  therefore not independent of the earlier rounds. The private-memory disclosure of round 1
  applies.
- **Scope.** Only the fixes of R2-M1 and R2-M2 and the optional R2-O1 to R2-O4:
  `git diff 5c5b2144 407fef2a`. That covers `ac378007` (code, tests, policy) and `407fef2a`
  (review copy, RESPONSE.md, ACCEPTANCE.md, PLAN.md, MANIFEST.json).
- **Writes.** Only in `OntoKin-local/memory-m1/review-3/`. All Python ran with `-B`. The driver was
  not run.
- **Preservation.** The worktree's files, index, `HEAD` and every ref, and the main checkout's
  status, were identical at the start and at the end.

## Commands run and outcomes

Logs are in `review-3/logs/`.

| Command | Outcome |
| --- | --- |
| `review-2/scripts/recheck_new_paths.py` (copied unchanged; candidate extracted from 407fef2a) | **d** (unpinned pointer replaced): `evidence_mismatch`, support `mismatch`, identity `failed`, `pointer_matches: false`. **e** (pinned pointer, wrong digest): the same. **d before** (matching pointer): `unverified`, `pointer_matches: true`. **h** (stale `not_applicable`): now `needs_review`. Other probes as in round 2 |
| `review-1/scripts/review_counterexamples.py` and `review_writes.py` (copied unchanged) | Same outcomes as round 2: the refusals hold and nothing regressed |
| `unittest … test_workflow_memory.py -v` | 53 tests OK (28.1 s) |
| `unittest … test_chat_workflow.py` | 119 tests OK |
| `tools/chat_workflow.py check` | Passed, 15 tasks |
| Documentation verifier | Passed, 0 failures |
| `check` of `ac378007` on a `git archive` export | Passed, 15 tasks |
| `compare_catalogs.py` (816a668b vs 407fef2a); `check_reviews.py` | No problem; 13 reviews and 32 bindings valid; catalogs and mapping document unchanged since 5c5b2144 |
| Committed `review/REVIEW-2.md` vs `review-2/REVIEW.md` (`c128ac29…`) | Only the header comment differs; no private path in the copies |
| Read `checks-focused-407fef2a/` | REVISION 407fef2a. Memory tests 53 OK, helper 119 OK, doctor 71 OK, check passed, verifier passed, audit equal to mine |
| Read `checks/driver-5c5b2144/` and `checks/driver-407fef2a/` | 5c5b2144: `summary.json` still says `running`, with no finish time and no `source-after.json`, consistent with "stopped, unfinished". 407fef2a: running, `local_head` 407fef2a |

## R2-M1: resolved

`check_binding` now sets `unverified` only for a pointer that matches its recorded digest. A
pointer that differs on the same basis gives `evidence_mismatch`, as any other retained file does.
Retention and receipts still exclude every pointer.

The test `test_altered_lfs_pointer_is_a_mismatch` covers both the unpinned and the pinned case. The
policy's `mismatch` row now names pointers.

## R2-M2: the documents are resolved; CHECKS.json is outstanding

- **ACCEPTANCE.md** says the final candidate's run "is recorded in CHECKS.json once it has taken
  place". Accurate.
- **PLAN.md** says the changes were made and that the checks and the further re-review "are
  recorded as they happen". Accurate.
- **RESPONSE.md** says that the Director ran five checks before `f882e14f`, "and all passed; those
  runs kept no log". It also says that the 5c5b2144 driver was stopped unfinished, and that the
  results are recorded once the checks have run. All of this is consistent with what I can see,
  and it states its own limit. The unlogged runs cannot be verified, so they must not be used as
  evidence.

### What CHECKS.json must contain for acceptance

1. **Revisions.** The revision whose code was checked, 407fef2a. If CHECKS.json lands in a later
   records-only commit, name that range and show that it changes only records: an empty diff for
   `ontokin/`, `tools/`, `tests/`, `examples/`, `pyproject.toml` and both catalogs.
2. **Changed files.** The changed-file list against 816a668b, now 32 paths and more once CHECKS.json
   is added.
3. **Focused checks** at 407fef2a, with executor and interpreter:
   - check: 15 tasks;
   - helper tests: 119;
   - memory tests: 53;
   - doctor tests: 71, if counted;
   - documentation verifier: passed.

   Point to the logs in `checks-focused-407fef2a/` and give their SHA-256.
4. **The routine driver** on 407fef2a:
   - tree, clean status, resolved TMPDIR, start and finish times, exit code;
   - each step's status, the unit-test count, every failing test ID with its reason, the skips;
   - `source_unchanged`, and the SHA-256 of `summary.json` and the unit log.
5. **Classification against main's recorded run** at 8e847c15. The identity condition still
   holds: the diff from 8e847c15 to 816a668b is empty for code paths. Each failure and skip is
   either the known baseline, with the same ID and reason, or listed as new or worsened, which
   blocks.
6. **The stopped driver** at 5c5b2144, recorded as stopped by the Director before completion, with
   no result claimed. Its `summary.json` still reads `running`.
7. **The earlier driver** at e134d1d2, kept as history and marked as not applying to the code
   changed in f882e14f and ac378007. The `later_commits` statement that later commits change
   records only must be replaced.
8. **The unlogged runs** before f882e14f, either omitted or recorded as not retained and not used as
   evidence.
9. **Not run:** `--full` and `--force-agent`, with DEC-010's reason. No hosted CI.
10. **Matching records:** `task.json` checks and `MANIFEST.json` updated to match.

## Optional findings (R2-O1 to R2-O4): resolved

- R2-O1: the policy says that support needs an evidence binding, and that input-only records never
  reach `reviewed_current`. RESPONSE.md lists the four adjusted test expectations.
- R2-O2: an unusable review gives `needs_review`, tested by
  `test_unusable_review_gives_no_applicability_verdict`.
- R2-O3: `outcome_source` and the policy now say that listed outputs and digests are not checked.
- R2-O4: the policy states which form of `ontokin.memory-audit/1` applies and what a term's
  `sources` holds.

### New optional finding

**R3-O1.** MEMORY-POLICY's revision 2 now exists in two committed forms, at 5c5b2144 and at
407fef2a. Its row records the second round's changes. That is acceptable because neither form has
reached main. To make the record unambiguous, number it revision 3 or say "revision 2 as completed
at 407fef2a".
