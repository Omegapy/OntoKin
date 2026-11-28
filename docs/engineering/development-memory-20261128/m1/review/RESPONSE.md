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

## Checks after the changes

The changes are in commit `f882e14f5acff86ca0726d77806588e97ee22452`.

The memory tests (51), the helper's tests (119), the doctor's tests, the workflow check, the
documentation verifier and the routine driver were run again on the changed candidate; the results
are in [CHECKS.json](../CHECKS.json). The changed lines are reviewed again by the same reviewer.
