# MEMORY-M1-20261128 report: development memory, evidence foundation

**Task:** [MEMORY-M1-20261128](../../../workflow/tasks/MEMORY-M1-20261128/task.json), M1 of the
development-memory first release, executing PLAN-20261128-C8D6C4DD (revision 3) on the owner's
instruction of 2026-11-28, from the requirements TRD-20261128-54FA8D46 (revision 3). Local mode,
on the owner's Mac (macOS 26.6.2 arm64, CPython 3.12.13).

## Result

**MEMORY-M1-20261128 is complete.** The evidence foundation of OntoKin's development memory is
integrated into main at `1c9fab46b2490882ee9c5e4bf1168ee3a7ce1c9a` with
[PR286](https://github.com/Omegapy/OntoKin/pull/286) ([scope285](https://github.com/Omegapy/OntoKin/issues/285)).
An independent reviewer accepted the exact candidate `455589d5` after three rounds of changes; the
resulting main passed its checks; the branch is deleted and its history retained. This meets MB's
exit condition for M1: legacy records preserved, source diagnostics truthful, versioned compatibility
and evidence controls passing.

## What M1 shipped

- **Contract, revision 1.** [MEMORY-POLICY](../../../workflow/MEMORY-POLICY.md) states the authority
  boundaries, the record semantics, the source checks with the four computed assessments and their
  diagnostic codes, reviews, receipts, the lifecycle with its six dispositions and the catalog update
  sequence. [MEMORY-SCHEMA-MAPPING](../../../workflow/MEMORY-SCHEMA-MAPPING.md) gives the exact
  version-2 fields, the validation of both versions, the migration defaults, the unknowns, the
  rollback, the one deliberately changed test and every departure from the brief's names.
- **Helper.** `tools/chat_workflow.py` reads and validates catalog schemas 1 and 2; the new
  standard-library module `tools/workflow_memory.py` holds the version-2 rules, the byte checks of
  bindings, the shared assessment and the reverse map. Two commands are new: the read-only
  `memory-audit` (working tree or `--ref COMMIT`, `--path`, `--capability`) and the explicit
  `memory-migrate` (candidate outside the checkout, a write guarded by expected SHA-256 values,
  `--compare-to COMMIT`). `check`, `brief` and the literal `lookup` keep their behavior.
- **Catalogs.** Both are at schema version 2. Every one of the 19 memory records, 12 terms, 9
  capabilities and 9 relationships keeps its identity and every version-1 field
  ([comparison](COMPARISON.json) with the pre-migration blobs read from Git). Thirteen entries of
  the five priority groups carry reviewed bindings, classes, limitations, applicability and a
  recorded self-review of their sources ([record review](RECORD-REVIEW.md)); 27 stay
  `legacy_unverified`.
- **Guide.** The hinge paragraph of [KNOWLEDGE.md](../../../workflow/KNOWLEDGE.md#read-the-records)
  now says what C267 and C268 establish, within their finite limits ([correction](GUIDE-CORRECTION.md)).
- **Tests.** 39 new tests in `tests/test_workflow_memory.py` on fixture repositories with real
  byte changes; `tests/test_chat_workflow.py` keeps its protections, with the one changed test that
  REQ-008 names.

## Acceptance cases of M1

| Case | Outcome | Evidence |
| --- | --- | --- |
| MEM-AC-01 migration keeps every ID, source, claim and supersession link | Passed: 19 records, 12 terms, 9 capabilities, 9 relationships unchanged in every version-1 field | [COMPARISON.json](COMPARISON.json), `MigrationTests` |
| MEM-AC-02 version-1 data stays readable without writes | Passed | `LegacyCatalogTests` |
| MEM-AC-03 malformed, duplicate, unsafe and cyclic data refused with the field or record named | Passed in both schemas | `RejectionTests`, `SchemaTwoTests` |
| MEM-AC-04 a changed bound input gives precise diagnostics | Passed | `AssessmentTests`, `ByteCheckTests`, `ReviewFindingTests` |
| MEM-AC-05 an unrelated change invalidates nothing | Passed | `AssessmentTests` |
| MEM-AC-06 a deleted path keeps historical support apart from applicability | Passed, evidence-only bindings included | `AssessmentTests`, `ReviewFindingTests` |
| MEM-AC-07 an absent pinned object is unavailable, not disproved, and nothing is fetched | Passed in shallow and partial clones from local remotes | `AssessmentTests`, `ReviewFindingTests` |
| MEM-AC-08 altered or lost evidence is reported although the report matches | Passed, LFS pointers included | `AssessmentTests`, `ReviewFindingTests` |
| MEM-AC-09 test source without a passing receipt is no observed result | Passed | `AssessmentTests`, `ReviewFindingTests` |

Every case is covered by tests that change real bytes in fixture repositories and run the helper's
own reader ([acceptance table](ACCEPTANCE.md)). No M1 case is uncovered. MEM-AC-10 to MEM-AC-17 and
MEM-AC-22 belong to M2; MEM-AC-18 to MEM-AC-21 to the deferred M3 and M4.

## Checks

On the final code `407fef2a` ([CHECKS.json](CHECKS.json)): the memory tests (53), the helper's tests
(119), the doctor's tests (71), the workflow check and the documentation verifier passed with logs
kept beside the clone. The routine driver with the resolved temporary directory ran 5,042 unit tests
with one failure and three skips; the failure,
`test_force_contract.ForceContractReviewTests.test_original_corpus_and_author_remain_byte_identical`,
and the skips equal main's recorded run at `8e847c15` by test ID and reason, so they are the known
baseline; every other step passed; nothing is new or worsened. An earlier driver run at `e134d1d2` is
superseded, and one at `5c5b2144` was stopped unfinished when the re-review found a defect; neither is
claimed as a result. No hosted job was requested.

## Independent review

A separate subagent with fresh context reviewed the candidate three times
([review](review/REVIEW.md), [second round](review/REVIEW-2.md), [third round](review/REVIEW-3.md),
[confirmation](review/CONFIRMATION.md)); the application injected the owner's private memory index
into its context, so the review is fresh in conversation history but not free of private memory.
Round 1 required six changes, among them a support verdict that ignored a changed record, an LFS
pointer counted as evidence and a guide correction that dropped a limit; round 2 found that one fix
hid pointer mismatches and that three records stated checks before they had run; round 3 confirmed
the fixes, and the reviewer accepted `455589d5`. Every finding is mapped to its change and test in
[RESPONSE.md](review/RESPONSE.md).

## Integration

The lease was acquired at 20:11:11Z by `47da0698`, whose only parent is the observed main
`816a668b`; PR286 merged at 20:11:29Z with an expected-head match on `05642d32`, as
`1c9fab46b2490882ee9c5e4bf1168ee3a7ce1c9a`, whose tree equals the expected merge and differs from the
candidate only by the lease lines. In a clean worktree with its own environment the doctor, the
workflow check, the helper's and the memory tests, the documentation verifier and the audit at the
commit passed; the driver run at `407fef2a` applies by identity of the code. GitHub deleted the remote
branch after the merge; the local branch, its tracking ref and the three worktrees were removed; the
main checkout was fast-forwarded with every uncommitted file preserved. [Integration record](INTEGRATION.json).
Integration is neither release acceptance nor product qualification.

## Learning checkpoint

The existing learning skill was applied. One durable lesson is captured: `memory-subagent-private-memory`,
that a fresh-context subagent in this application still receives the owner's private memory index, so
its review is not free of private memory (bound to the review records and to the worker template).
Not captured, with the reason: the byte-basis rule, the receipt rule and the other review findings
are now part of the policy, the code and its tests, which govern; the correction of two unobserved
times is covered by the existing rule to record only observed values. No capture opt-out was given,
and no persistent capture preference was added.

## What remains

- **Next step of the selected first release: M2** (MEMORY-M2-20261128, PLAN-20261128-C8D6C4DD PHASE-006 to PHASE-008): ranked, bounded, offline
  recall beside the unchanged literal lookup, recorded recall at session start, closeout
  reconciliation, the generated capability summary with its drift check, the exercises of
  MEM-AC-10 to MEM-AC-17 and MEM-AC-22, and the measured comparison on a frozen question set. Under
  DEC-003 the owner can stop or redirect the work at this boundary.
- **Deferred:** fixed context packets (M3), tied to an actual evaluation need, and a
  documentation index or semantic backend (M4), only if measured keyword-search failures justify it.
- **Open in the records:** 27 unreviewed entries; `memory-c272-ignored-evidence-files` keeps
  `needs_review` because it does not cite the `.gitignore` its claim is about.

## Limits

This is development memory: it helps agents develop and assess OntoKin. It gives no running 3D
object memory, changes no language, trains no model and shows no improvement of agent performance.
It qualifies no part of the language, completes no Blender baseline and demonstrates no comparative
authoring benefit. Nothing is learned automatically: a record is found only when a session runs the
helper or reads the files. The reviews of the 13 entries are the Director's self-review of their
sources. The checks ran on one Mac at the revisions named; the number of tests is no evidence of
correctness. Nothing here says more about C267, C268 or C272 than their own reports state.
