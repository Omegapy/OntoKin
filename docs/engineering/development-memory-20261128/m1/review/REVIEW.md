<!-- Copy of the reviewer's REVIEW.md (SHA-256 63f6cb7450bd956a8dddb9b1da0cf37493b9bd16c0c28d44e38606ad9f7e4cf2, kept beside the clone in OntoKin-local/memory-m1/review-1/) with two redactions marked in square brackets: a home-directory path and the wording of the owner's private memory entries. Nothing else differs. -->
# Independent review of MEMORY-M1-20261128 at a048bb3e

**Verdict: `changes required`** (six mandatory findings, each small; twelve optional observations).

## Reviewer and independence

- **Reviewer:** a separate Claude Code subagent with fresh context, launched by the Director
  `memory-m1-8c221f286adc` with the Agent tool, acting as Reviewer under ROLE.md. Model as its own
  context states it: Opus 5.5 (`claude-opus-5-5`); the assignment did not override it.
- **What the reviewer's context held at the start, as observed:** no earlier conversation; the
  Director's task message; the project instructions `CLAUDE.md` and `AGENTS.md` as the application
  loads them; a Git status snapshot of the main checkout; and the contents of the owner's private
  auto-memory index of the application [path redacted], two one-line entries [wording redacted: one
  about reading a local download folder, one about keeping pre-merge process proportionate]. The
  note files were not supplied and were not opened. The review is fresh in conversation history but
  **not free of private application memory**; the second entry concerns review proportion and is
  disclosed as a possible influence.
  This is the behaviour that `memory-local-state-in-checkpoint` records; the review must not be
  described as a clean or repository-only test.
- **Writes:** only inside `OntoKin-local/memory-m1/review-1/`. No checkout file, index, ref, Git
  configuration or GitHub state changed: the worktree's 19,052 files outside `.venv` hash identically
  before and after (`logs/worktree-before.sha256`, `logs/worktree-final.sha256`); no `.venv` file is
  newer than the start marker; the worktree index (`770c6ee8…`), `HEAD` and every ref are unchanged;
  the main checkout's status is as it was. Every Python run used `-B`.

## Candidate

- Commit `a048bb3e3f894e9a8d37a99700bfed92f127ef28` on `work/memory-m1-evidence-foundation`, worktree
  `OntoKin-worktrees/memory-m1` (clean; ignored only `.venv/` and the bootstrap report in `build/`).
- Base `816a668bd0288b0f841c903c3e62ec3592dad562`; 13 commits in `816a668b..a048bb3e` (3af6d9c2 to
  a048bb3e); 28 changed paths
  (`git diff --name-status 816a668b a048bb3e`).

## Criteria applied

- The ten areas of `ASSIGNMENT.md`.
- TRD-20261128-54FA8D46 revision 3 (SHA-256 `139f1b6e…57ba1`, identical in the branch and in the main
  checkout): REQ-005 to REQ-027, REQ-031, REQ-033, REQ-034, REQ-040, REQ-042, REQ-043, REQ-051 for M1's
  share, REQ-046 and REQ-047 for area 10, and MB's contract as the TRD reproduces it.
- PROTOCOL sections 5 and 6; the task's `REQUIREMENTS.md`, `PLAN.md`, `task.json`; the acceptance
  criteria of PHASE-002 to PHASE-005.
- `MEMORY-POLICY.md` and `MEMORY-SCHEMA-MAPPING.md` revision 1, read as statements that the code must
  satisfy.

## Commands run and outcomes

Run in the worktree with `.venv/bin/python -B` unless stated; logs in `review-1/logs/`.

| Command | Outcome |
| --- | --- |
| `git rev-parse HEAD`; `git status --porcelain --ignored`; `git log`/`git diff` 816a668b..a048bb3e | HEAD = candidate, clean; 13 commits, 28 paths |
| `tools/chat_workflow.py check` (text and `--json`) | Passed, 15 tasks, notice kept |
| `memory-audit` | Exit 0; `working_tree`, provisional, `dirty: false`; 40 entries: 13 `supported`, 27 `unverified`; 12 `reviewed_current`, 1 `needs_review`, 2 `historical_only`, 25 `unknown`; 13 `retained`; `legacy_unverified` 27, `review_required` 1 |
| `memory-audit --ref a048bb3e…` | Same totals; `snapshot_kind: commit` |
| `memory-audit --ref 816a668b…` / `--ref 816a668b` / `--ref 000…0` | 40 `legacy_unverified` at schema 1 / refused, not 40 hex / refused, "nothing was fetched" |
| `memory-audit --path GOAL.md --capability local-validation` | 11 entries from the reverse map |
| `memory-migrate --compare-to 816a668bd0…` | Passed: 19 records, 12 terms, 9 capabilities, 9 relationships unchanged; no difference |
| `memory-migrate --output-dir review-1/work/idem-out` on the candidate | `changed: false`, 0 fields added; output byte-identical to the committed catalogs; `--compare-to … --candidate-dir` passed |
| Reproduction: `git archive 816a668b` + the candidate's two tools and mapping document, then `memory-migrate --output-dir` | Memory `a0fd1a59…`, knowledge `68c2234e…` and `MAPPING-REPORT.json` (`a75e0760…`) byte-identical to those of 5ffcb342 |
| `brief`; `lookup "hinge admission"` | Exit 0; lookup keeps `query`, `matches`, `method`, `notice` and the pre-scope match order |
| `unittest discover -s tests -p test_workflow_memory.py -v` (TMPDIR in review-1) | 39 tests OK, 12.1 s |
| `unittest discover -s tests -p test_chat_workflow.py` | 119 tests OK, 2.0 s |
| `docs/maintenance/…/verify_reorganization.py --json-output review-1/logs/…` | Passed, 0 failures |
| Each commit's own `check` on a `git archive` export: 3af6d9c2, 098f6a76 (catalogs schema 1), 5ffcb342 (schema 2), 8bf054a6, c495094e, e134d1d2, 494beb2c, a048bb3e | All passed, 15 tasks; with the Director's `every-commit-1/RESULTS.txt` every one of the 13 commits is covered |
| `scripts/compare_catalogs.py` (reviewer's, no helper code), base against 5ffcb342, 8bf054a6, 494beb2c, a048bb3e | Every v1 field equal, v1 key order kept, v2 fields appended in contract order, relationships equal, top-level keys equal; at 5ffcb342 every v2 field is the contract default; the migration diff removes no line except for an added comma or the schema line |
| `scripts/check_reviews.py` (reviewer's) | 13 reviewed entries, 32 bindings: every digest recomputes from the Git blob at 816a668b, every `record_sha256` matches, every bound file is byte-identical at the candidate |
| `scripts/review_counterexamples.py` (17 fixture cases with the candidate's helper) | All 17 demonstrate the behaviour cited below; observations in `logs/counterexamples.json` |
| `scripts/review_writes.py` (3 fixture cases of `memory-migrate --write`) | Observations in `logs/writes.json` |
| Driver evidence (not rerun, as instructed): `checks/driver-e134d1d2` and `checks/main-8e847c15-tmpdir-20261125T2110Z` | Logs hash to the recorded `70af4dd2…` and `85e372a1…`; the one failure has the same test ID and the same reason line; the same three skips with the same reason; `git diff 8e847c15 816a668b` and `git diff e134d1d2 a048bb3e` empty for ontokin, tools, tests, examples, pyproject.toml |
| Preservation reads | `.gitignore` `a240eee5…` at both revisions; registry, pyproject, environment and locks, `.github`, `ontokin`, `GOAL.md`, `STATUS.md`, `.agents`, `.claude`, `CLAUDE.md`, `AGENTS.md`, templates and PROTOCOL unchanged; nothing changed under `docs/engineering` outside the new directory; `.claude/skills` holds six links; `MANIFEST.json` matches all nine files |

## Findings

### Mandatory (must be fixed before integration)

**M1. `supported` ignores the review's binding to the record.** `assess_entry`
(`tools/workflow_memory.py`, lines 768–785) grants `supported` or `context_only` without comparing
`record_digest(record)` with `review.record_sha256`; that comparison (line 803) affects only current
applicability. Counterexamples 01 and 02: after a reviewed record's summary is broadened and its
limitation dropped, or after its reviewed evidence binding is replaced by a different, never-reviewed
file with a real digest, `check` passes and the audit still reports `historical_support: supported`,
`identity_check: passed`, `retention: retained`. This contradicts MEMORY-POLICY ("still bound to the
unchanged record and inputs", line 202) and REQ-015 (support rests on "a recorded judgment that the
cited evidence supports the claim"). Fix: when `record_sha256` differs, support is at most
`unverified` with `review_required`; add both negative cases to the tests.

**M2. A Git LFS pointer counts as verified evidence for support and as a receipt.** `check_binding`
flags `lfs_pointer` but still sets `evidence: verified` (lines 613–617), and only retention excludes
it (line 831). Counterexamples 03 and 04: a pointer as the only evidence gives `supported`; a pointer
as the receipt binding gives `execution.observed.passing: true`. The policy says "A Git LFS pointer is
not its payload" and MB requires payload verification "when relevant"; the repository's
`.gitattributes` routes future evidence archives under `docs/engineering/lfs-archives/` through LFS
(none is tracked yet), so this is a path that records will meet. The candidate's only LFS test checks
retention. Fix: a pointer whose payload is not verified supports neither
`supported`/`context_only` nor receipt acceptance; add tests for both.

**M3. A receipt without a pinned evidence revision is accepted under `--ref`.** Receipt acceptance
(line 748) requires `check["immutable"]`, which a commit snapshot supplies for any binding
(line 598). Counterexample 06: an unpinned, `working_tree`-basis receipt is refused in the working
tree but accepted as an observed passing result with `--ref`, reporting `evidence_revision: null`. The
policy requires bytes that "match at their pinned evidence location" (line 209) and REQ-018 requires
the record to name the commit E that publishes the result. Fix: require a non-null `revision` for a
receipt binding (in the assessment, or in validation for role `receipt`); add the test.

**M4. Audit results do not carry the record's `sources` and its source bindings unchanged.** Each
audit entry (lines 848–852) holds computed check results only: no `sources`, and bindings without their
recorded `sha256`, `locator` or `receipt` (counterexample 14). REQ-005: "Every result of the ranked
lookup and of the audit carries the record's `sources` and source bindings unchanged". The audit is
M1's deliverable (TASK-011 lists REQ-005), and PHASE-003's criteria omitted this line. Fix: add
`sources` and the bindings as recorded (with the review's `reviewer` and `reviewed_at`, so that a
reader of `supported` can see it rests on a self-review) beside the computed checks; or record a
deviation that assigns it to M2 explicitly.

**M5. A deleted evidence-only citation is reported nowhere.** A pinned citation may now be absent
from the snapshot without failing `check`; the mapping justifies this with "the audit then reports
`missing_at_target`" (MEMORY-SCHEMA-MAPPING line 145), and the policy defines that code as "The bound
or cited path is absent at the target". `check_binding` looks at the snapshot only for `input`/`both`
bindings (line 625). Counterexample 11: after the bound evidence file of a reviewed record is deleted
and the deletion committed, `check` passes and the audit, working tree and `--ref`, reports no
diagnostic, `supported` and `reviewed_current`. REQ-017's MEM-AC-06 line asks for `missing_at_target`.
This weakens the existing `check` protection without the promised replacement. Fix: report
`missing_at_target` for every bound or cited path absent at the snapshot (it need not change the
applicability of an evidence-only binding); add the test.

**M6. The guide correction drops an existing limit and its record misdescribes the change.** The old
paragraph of `KNOWLEDGE.md` ended "Neither component [C261, C265] establishes physical, native-engine
or model-trial validity." The new text keeps physical behaviour only for C267 and C268 and says "no
component establishes native-engine or model-trial validity" (lines 56–58): the physical-validity
non-claim for C261 and C265 is gone, although both sources state it (C261 README: no call
"verifies … physical validity"; C265 README: it does not "evaluate site poses or physics"). `GUIDE-CORRECTION.md` says
"The sentences on unevaluated site poses and on native-engine and model-trial validity stay." The C267
and C268 statements themselves are accurate against both READMEs. Fix: restore "physical" for every
component (for example "no component establishes physical, native-engine or model-trial validity")
and correct the record.

### Optional

**O1. `reviewed_current` without classification or support.** A review on a `legacy_unclassified`
record (counterexample 07) or a review whose support verdict is `insufficient` (08) yields
`reviewed_current`; case 08 has no diagnostic at all. Consider refusing a review on an unclassified
record and emitting a diagnostic for an `insufficient` verdict.

**O2. `retained` means present in the local object store.** Evidence bound to a commit that no ref
reaches is `retained` until garbage collection, then `unavailable` (counterexample 09). State this in
the policy, or check reachability from a ref.

**O3. The working-tree comparison trusts `git status`.** With `assume-unchanged` set, a changed bound
input is compared through HEAD's blob, `matches`, the record stays `reviewed_current` and the snapshot
reports `dirty: false` (counterexample 10). Document it or read the index flags.

**O4. A fabricated pin keeps a never-existing citation valid.** A binding with a SHA-shaped revision
that is not a commit makes `check` pass and the audit report `unavailable` ("never a disproved
claim") in a complete, non-shallow clone (counterexample 12). Consider reporting whether the clone is
shallow or partial so that an absent commit in a complete clone is distinguished.

**O5. Review metadata is not checked.** A `reviewed_at` in 2099 and an `inspected_revision` that is
no commit are accepted and still give `supported`/`reviewed_current` (counterexamples 13, 16). The
Director's own correction in 494beb2c (an unobserved review time) shows the risk.

**O6. The receipt object is a transcription the helper never compares with the receipt bytes.** A
receipt file recording a failure, transcribed as `passed`, gives `observed.passing: true`
(counterexample 15); output paths and digests listed in a receipt are never checked (05); "exactly
one" tested-code identity is not enforced. This follows the policy's design, but the output word
"observed" should say that the outcome is the catalog's transcription and that only the receipt
file's digest was verified; the departures table should record that the adapter is an embedded
object rather than REQ-019's companion file.

**O7. The literal `lookup` now returns stored verdicts.** Matches carry `review.applicability:
"current"` after a bound input changed, while the audit says `needs_review` (counterexample 17). M2's
ranked mode should attach the computed assessment; until then the guide or the notice could say so.

**O8. An interrupted write.** When a replacement fails after the first file, the error names only
the OS error, not the file already replaced; `check` then reports `catalog_inconsistent` and the
migration cannot be rerun, so recovery is by Git (`logs/writes.json`, w1). A concurrent change is
detected and the other writer's file kept (w2); a stale expectation writes nothing (w3). No lease,
lock or journal was added, and no document calls two replacements a transaction. MEM-AC-14 and
MEM-AC-15 remain M2's.

**O9. Contract revision 1 was edited twice during implementation** (de2f81d5 policy byte-basis rule,
7ed02adf migration-diff text) without a revision entry or a plan deviation; the edits precede the data
migration and the migration cites the final digest `f5572afe…`. The departures table omits new names
that MB did not give: the applicability, origin and receipt field names, `record_sha256`,
`identity_check` and the outcome `partial`.

**O10. The task's own records disagree.** `PLAN.md` marks TASK-004 to TASK-017 "not done" while
`task.json` marks them done; `SESSION.md` and CURRENT's `suggested_task` still describe the declaration
step. A resuming session would read a stale checkpoint.

**O11. Record review.** `memory-c272-sign-equivalence-control` keeps "shipped such a defect" although
main never held the defect without its fix (no first-parent main commit contains d275baa4 without
3c206ac7); a limitation could say so. `capability:local-validation` (`documented`) shows as
`supported`/`reviewed_current` in the audit without the review's "no claim of execution".

**O12. Hygiene.** `import subprocess` is unused in `chat_workflow.py`; a malformed `--candidate-dir`
gives a Python traceback without the notice (KeyError in `compare_catalogs`), and duplicate IDs in a
candidate collapse silently there.

## Areas checked

1. **Migration: sound.** Every identifier, v1 field, status, source and supersession link is
   unchanged (helper comparison and the reviewer's own script, from Git objects); only contract
   defaults were added at 5ffcb342 and reviewed additions later; the migration is reproducible byte
   for byte from the base; it is idempotent on the migrated catalogs; the candidate path writes only
   outside the checkout, the write is digest-guarded and rechecks each file; no read command calls it.
2. **False confidence:** negative cases hold for matching bytes without review, supersession, a
   changed input, a basis difference, an unavailable object, altered or lost evidence, an external
   URL, an incomplete receipt and a binding without a digest. They fail for a changed record (M1), an
   LFS pointer (M2) and an unpinned receipt (M3); see also O1 to O6. No current catalog entry is
   misreported by M1 to M3: the 13 reviewed entries match their digests, and no receipt or LFS binding
   exists yet.
3. **Authority boundaries:** every output, errors included, keeps the notice; no output presents a
   record as an instruction, permission, present-revision test result or live head; no catalog field
   holds task state; CURRENT holds the pointer and STATUS the lease. Gap: M4 (and O7).
4. **Contract documents:** fields, vocabularies, null rules and validation match the code, apart from
   M1, M3, M5 and O9; rollback and the deliberate test change are stated; no requirement found weakened
   except through M4 and M5.
5. **Read-only and offline: sound.** The only `subprocess` call is `run_git` (no optional locks,
   `protocol.allow=never`, `GIT_NO_LAZY_FETCH=1`, caller `GIT_` variables removed); writes exist only in
   `memory-migrate` and the existing `new-task`; read commands left the worktree byte-identical.
6. **Interrupted and conflicting writes:** see O8.
7. **Tests:** they write real files and Git objects and run `main()` or `Project.validate()`; the one
   changed expectation is the test REQ-008 names, in its two classes, and nothing else in
   `test_chat_workflow.py` changed. Missing negative tests correspond to M1, M2, M3 and M5.
8. **Reviewed records:** MEM-001, MEM-002, MEM-006, `memory-local-state-in-checkpoint`,
   `memory-c272-sign-equivalence-control`, `memory-c272-homebrew-shared-dependency`,
   `memory-c266-recovery-closure`, the two hinge capabilities and `local-validation` were read against
   their bound sources: bindings, classes, limitations and verdicts rest on them, each labeled as the
   Director's self-review; only O11's wording points go beyond them.
9. **Guide correction and limits:** C267 and C268 statements accurate; M6. No new record claims
   anything REQ-051 excludes.
10. **Checks and preservation: sound.** The classification of the driver's single failure and three
    skips as main's known baseline holds; `check` passes at all 13 commits; the documentation verifier
    passes at the candidate; preservation as listed above.

## Re-review

After the fixes: rerun both focused test modules, `check`, the documentation verifier and
`scripts/review_counterexamples.py` (cases 01, 02, 03, 04, 06, 11 and 14 assert today's behaviour and
should then fail as written, showing the refusals), and have the changed lines reviewed again. The fixes touch only
`tools/workflow_memory.py`, its tests, `KNOWLEDGE.md` and the evidence records; whether the routine
driver must run again is the Director's decision under DEC-010.
