# M1 acceptance table

Task [MEMORY-M1-20261128](../../../workflow/tasks/MEMORY-M1-20261128/REQUIREMENTS.md), TASK-016,
REQ-043. The cases are those of the brief, captured in
[TRD-20261128-54FA8D46](../../../../TRDs/trd_development-memory-first-release-evidence-and-ranked-recall_2026-11-28.md).
M1 covers MEM-AC-01 to MEM-AC-09; MEM-AC-10 to MEM-AC-17 and MEM-AC-22 belong to M2, and
MEM-AC-18 to MEM-AC-21 to the later increments M3 and M4.

**Revision tested:** `c495094e5b2b0bfffd7246c5e2f4eb451e192bb2` (branch
`work/memory-m1-evidence-foundation`), in its worktree, with the worktree's own `.venv`
(CPython 3.12.13, macOS 26.6.2 arm64). The commit that adds this table changes records only.

**Command:** `.venv/bin/python -m unittest discover -s tests -p test_workflow_memory.py -v`:
39 tests, all `ok`, in 13.6 s. `tests/test_chat_workflow.py`: 119 tests, all `ok`. Logs are
kept beside the clone in `OntoKin-local/memory-m1/checks-focused/`.

**After the independent review** the module and its tests changed ([response](review/RESPONSE.md)):
the memory tests are 51, among them the class `ReviewFindingTests`, whose negative cases extend
MEM-AC-04 (a broadened claim or a replaced binding after its review), MEM-AC-06 (a deleted
evidence-only citation), MEM-AC-07 (an absent commit in a complete clone), MEM-AC-08 (an LFS
pointer as evidence) and MEM-AC-09 (a pointer, an unpinned receipt and a receipt with two tested
identities), and after the re-review two more: an altered LFS pointer and an unusable review's
verdict. Their run on the final candidate is recorded in [CHECKS.json](CHECKS.json) once it has
taken place.

Every evidence test below builds a fixture project, mostly a real Git repository (with shallow
and partial clones made from local `file://` remotes, so that no test contacts a network),
changes real bytes of a file or of the Git object store, and then runs the helper's own reader:
`main([... "memory-audit" ...])`, `main([... "memory-migrate" ...])` or `Project.validate()`.
No evidence test edits a value that a reader had already decoded.

| Case | Required outcome | Covering tests (`tests/test_workflow_memory.py`) | Real bytes changed | Outcome |
| --- | --- | --- | --- | --- |
| MEM-AC-01 | Every ID, source, claim and supersession link survives the migration | `MigrationTests`: `test_every_field_is_kept_and_only_conservative_defaults_are_added`, `test_write_needs_the_expected_digests_and_a_second_run_changes_nothing`, `test_comparison_reads_the_pre_migration_bytes_from_git_history`; on the real catalogs [COMPARISON.json](COMPARISON.json) | Exact copies of the pre-migration catalogs migrated, written and compared with their blobs read from Git; injected edits of a summary and a supersession link are reported | Passed; the real catalogs: 19 records, 12 terms, 9 capabilities, 9 relationships unchanged |
| MEM-AC-02 | Version-1 data stays readable; no implicit write or invented evidence | `LegacyCatalogTests`: `test_legacy_fixtures_load_validate_and_are_not_rewritten`, `test_legacy_lookup_keeps_its_four_keys` | The fixtures `memory-v1.json` and `knowledge-v1.json` (the pre-migration blobs) read by `check`, `brief` and `lookup` | Passed; every file byte-identical, no version-2 field invented |
| MEM-AC-03 | Malformed schema, duplicate keys or IDs, unsafe paths and cycles are refused, naming the field or record | `RejectionTests` (all four tests, each in schema 1 and 2); `SchemaTwoTests` for the version-2 fields | Catalog files with each defect written to disk | Passed |
| MEM-AC-04 | A changed bound implementation, test or fixture gives precise diagnostics; evidence unchanged | `AssessmentTests.test_changed_bound_input_marks_only_its_dependents`; `ByteCheckTests.test_digest_is_compared_only_with_bytes_of_its_basis` | The bound `src/feature.py` and `tests/test_feature.py` edited in the working tree; a real CRLF checkout conversion | Passed; `source_changed` and `needs_review` on the dependent record and capability only; historical support stays `supported` |
| MEM-AC-05 | An unrelated change invalidates nothing | `AssessmentTests.test_unrelated_change_and_a_new_head_change_no_assessment` | An unrelated file committed, moving the head | Passed; every assessment equal |
| MEM-AC-06 | A deleted path keeps historical support apart from current applicability | `AssessmentTests.test_deleted_path_keeps_historical_support` | The bound file deleted and the deletion committed | Passed; `supported` with `missing_at_target` and `needs_review`, in the working tree and at the commit; `check` still passes |
| MEM-AC-07 | An absent pinned object is unavailable, not disproved, and nothing is fetched | `AssessmentTests.test_pinned_object_unavailable_in_shallow_and_partial_clones`; `ByteCheckTests.test_pinned_revision_is_read_locally_without_the_callers_git_variables` | A `--depth 1` clone and a `--filter=blob:none` clone of the fixture | Passed; `unavailable` naming the commit or blob, the object still absent afterwards, the clone byte-identical; every Git call with `GIT_NO_LAZY_FETCH=1` and without the caller's `GIT_` variables |
| MEM-AC-08 | Altered evidence or a lost log is reported although the narrative report matches | `AssessmentTests.test_altered_or_lost_evidence_is_reported_although_the_report_matches` | A retained log edited; a log ignored by `*.log` and never committed | Passed; `evidence_mismatch` while the report binding still verifies |
| MEM-AC-09 | Test source without a passing receipt is no observed passing result | `AssessmentTests.test_test_source_without_a_passing_receipt_is_no_observed_result`, `test_matching_bytes_without_review_are_unverified` | Receipt bindings with missing, complete and failed contents committed | Passed; `receipt_required` and no observed result until a complete pinned receipt, which reports its outcome |

The read-only and offline rule of the audit is covered by
`AuditCommandTests.test_audit_writes_nothing_contacts_nothing_and_runs_no_record_text`: three
audits with hostile shell text in a record and sockets patched to fail leave every file of the
repository, `.git` included, byte-identical. Its full form for every read command, MEM-AC-13, is
an M2 case.

No case of M1 is uncovered.

## Existing protections

`tests/test_chat_workflow.py` keeps its tests for legacy schemas, malformed records, unsafe
paths, symbolic-link escapes, duplicate keys and byte-preserving read commands. Its one changed
test is named in [MEMORY-SCHEMA-MAPPING](../../../workflow/MEMORY-SCHEMA-MAPPING.md#tests-changed-deliberately).

## Remaining evidence gaps

- 27 of the 40 catalog entries are unreviewed and `legacy_unverified`; the reviewed 13 and the
  one that keeps `needs_review` are in [RECORD-REVIEW.md](RECORD-REVIEW.md).
- The reviews of the 13 entries are the Director's self-review of their sources, labeled as such.
- MEM-AC-10 to MEM-AC-17 and MEM-AC-22 are M2's cases; MEM-AC-18 to MEM-AC-21 apply only when
  fixed context packets (M3) or an index or semantic backend (M4) exist.

## Changed paths and constraints

`git diff --name-status 816a668b HEAD` names only: the two catalogs, the guide, the helper and
the new module beside it, the helper's tests, the new memory tests and their two fixtures, the
policy and mapping documents, `docs/workflow/README.md` (the links to those two documents,
TASK-007), the requirements document (DEC-004), the task record, CURRENT and the evidence of
this directory. The root `.gitignore` keeps SHA-256
`a240eee582b8da51dc16841e5ebc00fdecb5505dca2a4bf6f29c43f962356f4e`; the registry,
`pyproject.toml`, the environment specification and the locks are unchanged; no dependency was
added; the registry still names one memory and one knowledge file and no other catalog,
database, service, watcher or index exists; no earlier evidence file changed; `CLAUDE.md` still
imports `AGENTS.md` and the six entries of `.claude/skills` are links into `.agents/skills`.
