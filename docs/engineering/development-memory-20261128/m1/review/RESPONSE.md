# Response to the independent review of `a048bb3e`

The [review](REVIEW.md) of the M1 candidate `a048bb3e3f894e9a8d37a99700bfed92f127ef28` required changes:
six mandatory findings and twelve optional observations. Each mandatory finding is resolved below
with the change and the negative test that shows it; the optional ones are resolved or kept, with
the reason. The contract documents moved to revision 2, which records what changed and why
([MEMORY-POLICY](../../../../workflow/MEMORY-POLICY.md#revisions),
[MEMORY-SCHEMA-MAPPING](../../../../workflow/MEMORY-SCHEMA-MAPPING.md#revisions)). The tests named are
in `tests/test_workflow_memory.py`, class `ReviewFindingTests` unless stated.

## Mandatory

| Finding | Change | Test |
| --- | --- | --- |
| M1: `supported` ignored the review's binding to the record | Support needs a usable review: bound to the unchanged record (`record_sha256`), dated no later than the assessment, with an inspected revision in the local object store; otherwise `unverified` with `review_required` | `test_support_needs_the_unchanged_reviewed_record` (a broadened claim; a replaced evidence binding), `test_review_metadata_is_checked` |
| M2: an LFS pointer counted as verified evidence and as a receipt | A pointer is reported (`lfs_pointer_only`, `pointer_matches`) but is no verified evidence, no receipt and no retained bytes | `test_lfs_pointer_is_no_evidence_and_no_receipt` |
| M3: an unpinned receipt was accepted under `--ref` | Validation: a binding with a receipt object names the commit that publishes it; the assessment accepts only a pinned receipt | `test_receipt_needs_its_pinned_commit_also_at_a_commit`; `SchemaTwoTests.test_review_receipt_and_origin_shapes` |
| M4: audit entries lacked the recorded sources and bindings | Each entry carries `sources`, `source_bindings` and `review` exactly as recorded; the computed checks are `binding_checks` | `test_audit_entries_carry_the_recorded_sources_bindings_and_review` |
| M5: a deleted evidence-only citation was reported nowhere | `missing_at_target` for every bound path absent at the target; a pinned evidence binding keeps its historical support | `test_deleted_evidence_only_citation_is_reported` |
| M6: the guide correction dropped the physical-validity limit of C261 and C265 | The guide says that no component establishes physical, native-engine or model-trial validity; [GUIDE-CORRECTION.md](../GUIDE-CORRECTION.md) describes the first form and its correction | Documentation verifier; the text against the C261 and C265 READMEs |

## Optional

| Finding | Disposition |
| --- | --- |
| O1: `reviewed_current` without classification or support | Resolved: `reviewed_current` needs historical support `supported` or `context_only` (`test_reviewed_current_needs_established_support`) |
| O2: `retained` means presence in the local object store | Resolved in the policy: reachability from a ref is not checked, and an unreachable object can later disappear |
| O3: the working-tree comparison trusted `git status` | Resolved: paths with assume-unchanged or skip-worktree flags are compared as they are and listed in the snapshot (`test_index_flags_do_not_hide_a_changed_input`) |
| O4: a fabricated pin looked like an unavailable commit | Resolved: each snapshot reports whether the object store is shallow or partial, and an absent commit in a complete clone is explained as possibly never present (`test_absent_commit_is_explained_by_the_object_store`) |
| O5: review metadata was not checked | Resolved with M1: a review dated after the assessment or whose inspected revision is absent is unusable |
| O6: the receipt object is a transcription | Resolved: the observed result names its `outcome_source`; a receipt with two tested-code identities is insufficient (`test_receipt_with_two_tested_identities_is_insufficient`); the departures table records the embedded adapter |
| O7: the literal `lookup` returns stored verdicts | Kept for M1: REQ-028 keeps the literal output unchanged. M2's ranked mode returns the computed assessment beside each record; noted for M2's records |
| O8: an interrupted write named only the OS error | Resolved: the error names the files already replaced and says to inspect both catalogs and Git before any retry (`MigrationTests.test_interrupted_write_names_what_was_replaced`) |
| O9: revision 1 was edited before the migration without an entry; missing departure names | Resolved: both revision tables record the earlier edit; the departures table names the fields MB does not give |
| O10: the task's records disagreed | Resolved: PLAN.md's states, SESSION.md and CURRENT's next step follow task.json |
| O11: record review wording | Resolved: `memory-c272-sign-equivalence-control` gained the limitation that main never held the defective reader (Git history checked) and a new review; the audit now carries `local-validation`'s review with its "no claim of execution" |
| O12: hygiene | Resolved: the `subprocess` import stays with a comment, because the helper's tests patch `chat_workflow.subprocess.run`; a malformed or duplicate candidate entry is refused with an error (`MigrationTests.test_malformed_candidate_is_refused_without_a_traceback`) |

## Test expectations adjusted for the new rules

The changes made four existing expectations of `tests/test_workflow_memory.py` follow the new
rules; none is weakened (finding R2-O1):

- `ByteCheckTests.test_digest_is_compared_only_with_bytes_of_its_basis` binds the implementation as
  `both` instead of `input` and gives the record a class, because support now needs an evidence
  binding and a classified claim, and `reviewed_current` needs support;
- `SchemaTwoTests.test_review_receipt_and_origin_shapes` pins its receipt, and refuses one without a pin;
- `AuditCommandTests.test_ref_reads_both_catalogs_from_the_named_commit` compares the snapshot's
  named fields, since the snapshot now also reports the object store;
- the computed checks are read from `binding_checks` instead of `bindings`.

## Second round: the re-review of `5c5b2144`

The same reviewer, continued in its own context, reviewed the changed lines
([review 2](REVIEW-2.md)). It confirmed M1 to M6 and the optional dispositions, accepted keeping O7
for M1, and found two new mandatory problems:

| Finding | Change and test |
| --- | --- |
| R2-M1: an altered LFS pointer was no longer reported as a mismatch | A pointer that differs from its recorded digest on the same basis is an `evidence_mismatch` again; only a matching pointer stays `unverified` (`test_altered_lfs_pointer_is_a_mismatch`) |
| R2-M2: three records stated checks and a re-review that had not happened | This file, ACCEPTANCE.md and PLAN.md now state only what happened; the results are recorded in CHECKS.json after the runs |
| R2-O1: the adjusted expectations and the input-only rule were not stated | Listed above; the policy says that support needs an evidence binding |
| R2-O2: an unusable review's negative verdict still applied | An unusable review gives `needs_review` whatever its verdict (`test_unusable_review_gives_no_applicability_verdict`) |
| R2-O3: the receipt label did not cover its outputs | `outcome_source` and the policy say that the listed outputs and digests are not checked |
| R2-O4: the audit schema kept its version while its shape changed | The policy says which form of `ontokin.memory-audit/1` applies and what a term's `sources` holds |
| O7 for M2 | To be carried into M2's task record when it is created |

## Checks

Before committing `f882e14f` the Director ran the memory tests (51), the helper's tests (119), the
doctor's tests, the workflow check and the documentation verifier, and all passed; those runs kept
no log. The routine driver started on `5c5b2144` was stopped by the Director, unfinished, when the
re-review found R2-M1, because its result could not cover the code that would merge.

On the candidate `407fef2a`, which carries the second round's changes, the focused checks ran with
logs kept beside the clone (53 memory tests, 119 helper tests and 71 doctor tests, all OK; the
workflow check and the documentation verifier passed), and the routine driver ran with the resolved
temporary directory: 5,042 unit tests with one failure and three skips, equal by test ID and reason to
main's recorded run at `8e847c15`, and every other step passed. Only the logged runs count as
evidence; [CHECKS.json](../CHECKS.json) records them with their digests. The third round of review,
[REVIEW-3](REVIEW-3.md), confirmed R2-M1 and the three corrected documents.
