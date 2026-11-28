# First-release acceptance table

Task [MEMORY-M2-20261128](../../../workflow/tasks/MEMORY-M2-20261128/REQUIREMENTS.md), TASK-033,
REQ-043. The cases are those of the brief, captured in
[TRD-20261128-54FA8D46](../../../../TRDs/trd_development-memory-first-release-evidence-and-ranked-recall_2026-11-28.md).
This table covers the whole first release: MEM-AC-01 to MEM-AC-09 from M1
([M1's table](../m1/ACCEPTANCE.md)), run again here, and MEM-AC-10 to MEM-AC-17 and MEM-AC-22
from M2. MEM-AC-18 to MEM-AC-21 belong to later increments.

**Revision tested:** `ee0f7c9219cc3a48cc12e853852ee8ad45e5ad74` (branch
`work/memory-m2-recall-and-maintenance`), in its worktree with the worktree's own `.venv` (CPython
3.12.13, macOS 26.6.2 arm64), with this table's text as the only uncommitted change. Its code equals
the code-final revision `3b723bd4`, at which the routine driver ran. The commit that adds this
version of the table changes only it, CHECKS.json and the evidence manifest. An earlier version of the table named `4bfd28ab`; the first independent review
found it out of date (finding M-4).

**Commands:** `.venv/bin/python -B -m unittest discover -s tests -p test_workflow_memory.py -v`: 88
tests, all `ok`, in 45.3 s; `tests/test_chat_workflow.py`: 119 tests, all `ok`;
`tests/test_doctor_local.py`: 71 tests, all `ok`. Logs are kept beside the clone in
`OntoKin-local/memory-m2/checks-focused-ee0f7c92/`; their digests are in [CHECKS.json](CHECKS.json).
The routine driver's run of the whole suite at the same revision is classified there too.

Every evidence test builds a fixture project, mostly a real Git repository (shallow and partial
clones come from local `file://` remotes, so no test contacts a network), changes real bytes of a
file or of the Git object store, and then runs the helper's own reader through `main([...])` or a
subprocess of `tools/chat_workflow.py`. No evidence test edits a value that a reader had already
decoded. Tests named below are in `tests/test_workflow_memory.py`.

| Case | Required outcome | Covering tests or exercises | Real bytes changed | Outcome |
| --- | --- | --- | --- | --- |
| MEM-AC-01 | Every ID, source, claim and supersession link survives the migration | `MigrationTests` (four tests); [M1 COMPARISON.json](../m1/COMPARISON.json) | Exact copies of the pre-migration catalogs migrated and compared with their Git blobs | Passed |
| MEM-AC-02 | Version-1 data stays readable; no implicit write or invented evidence | `LegacyCatalogTests`; `LiteralCompatibilityTests.test_version_one_catalogs` | The pre-migration fixtures read by `check`, `brief` and `lookup` | Passed |
| MEM-AC-03 | Malformed schema, duplicate keys or IDs, unsafe paths and cycles are refused, naming the field or record | `RejectionTests`, `SchemaTwoTests`; `CloseoutToolTests.test_empty_and_repeated_closeouts_add_no_record` (a duplicate ID) | Catalog files with each defect | Passed |
| MEM-AC-04 | A changed bound input gives precise diagnostics; evidence unchanged | `AssessmentTests.test_changed_bound_input_marks_only_its_dependents`, `ByteCheckTests.test_digest_is_compared_only_with_bytes_of_its_basis`, `ReviewFindingTests`; ranked: `RecallBoundsTests.test_review_warning_and_strict_mode` | Bound implementation and test files edited | Passed |
| MEM-AC-05 | An unrelated change invalidates nothing | `AssessmentTests.test_unrelated_change_and_a_new_head_change_no_assessment` | An unrelated file committed | Passed |
| MEM-AC-06 | A deleted path keeps historical support apart from current applicability | `AssessmentTests.test_deleted_path_keeps_historical_support`, `ReviewFindingTests.test_deleted_evidence_only_citation_is_reported` | A bound file deleted and committed | Passed |
| MEM-AC-07 | An absent pinned object is unavailable, not disproved; nothing is fetched | `AssessmentTests.test_pinned_object_unavailable_in_shallow_and_partial_clones`; ranked: `RankedSnapshotTests.test_unavailable_object_is_reported_and_the_scan_still_returns` | Shallow and partial clones | Passed |
| MEM-AC-08 | Altered evidence or a lost log is reported although the report matches | `AssessmentTests.test_altered_or_lost_evidence_is_reported_although_the_report_matches`, `ReviewFindingTests` (LFS pointers) | A retained log edited; an ignored log | Passed |
| MEM-AC-09 | Test source without a passing receipt is no observed passing result | `AssessmentTests.test_test_source_without_a_passing_receipt_is_no_observed_result`, `ReviewFindingTests` (receipts) | Receipt bindings committed | Passed |
| MEM-AC-10 | Closeout catches the changed scope of a later milestone; the old report stays | Tool part: `CloseoutToolTests.test_later_milestone_is_found_through_the_reverse_map_and_the_old_report_stays`. Procedure: exercise 1 of [CLOSEOUT-EXERCISES.md](CLOSEOUT-EXERCISES.md), by a separate worker | A fixture's implementation, test and second report committed after the first report | Passed: the capability found by path and capability ID, its record updated and the summary rendered; the old report byte-identical |
| MEM-AC-11 | Default ranked recall presents current guidance; history and exact ID keep the navigation | `RecallBoundsTests.test_default_returns_current_guidance_and_counts_the_predecessor`, `test_exact_id_shows_status_and_both_directions`, `test_real_catalogs_navigate_the_mem_005_chain`; `ReviewOneFindingTests.test_review_verdicts_of_an_earlier_context_are_excluded_and_marked`, `test_a_record_with_a_successor_is_excluded_and_marked_whatever_its_status` | Superseded and current records written to the fixture catalogs; the real catalogs read | Passed |
| MEM-AC-12 | Limits hold, limitations stay visible, ordering is deterministic | `RecallBoundsTests.test_limit_budget_and_counts`, `RankingTests.test_identical_query_gives_identical_bytes`, `test_evidence_breaks_ties_only_and_ids_break_the_rest`, `ReviewOneFindingTests.test_compact_reference_keeps_scope_claim_class_and_review`; [LIMITS-CHECK.json](LIMITS-CHECK.json); the 24 public queries repeated byte-identically | Thirty extra records written; budgets from 10 to 200,000 characters | Passed |
| MEM-AC-13 | Read commands write, contact, install and execute nothing | `RankedSnapshotTests.test_read_commands_write_nothing_contact_nothing_and_run_no_record_text`; `AuditCommandTests.test_audit_writes_nothing_contacts_nothing_and_runs_no_record_text` | Hostile text in a record; every file of the repository, `.git` included, digested before and after | Passed |
| MEM-AC-14 | The second writer from one base is refused; neither proposal is lost | `UpdateSequenceTests.test_second_candidate_from_the_same_base_is_refused_and_both_survive`; [UPDATE-EXERCISES.md](UPDATE-EXERCISES.md) steps A0 to A7 | Two candidate pairs written and applied to a fixture repository | Passed |
| MEM-AC-15 | An interrupted update: committed readers use one revision, the working tree is diagnosed, recovery keeps the committed state | `UpdateSequenceTests.test_interrupted_coordinated_update_and_its_recovery`; [UPDATE-EXERCISES.md](UPDATE-EXERCISES.md) steps B1 to B8 | One catalog really replaced, the second replacement failed | Passed: the committed readers used one revision and the recovery kept the committed state. The working-tree reader refused the mixed pair because its halves refer to each other; halves that do not are accepted, and only the dirty state and the expected digests show them (review finding M-3) |
| MEM-AC-16 | No duplicate on a repeated closeout; a no-change disposition when nothing is durable | Tool part: `CloseoutToolTests.test_empty_and_repeated_closeouts_add_no_record`. Procedure: exercises 2 and 3 of [CLOSEOUT-EXERCISES.md](CLOSEOUT-EXERCISES.md) | Fixture catalogs and task records | Passed: `no durable change` recorded with its reason and no record added; the repeated closeout added nothing and `memory-apply` reported `already_applied` twice |
| MEM-AC-17 | Summary drift is reported; the check writes nothing | `KnowledgeSummaryTests` (three tests); on the real guide, the drift found and repaired in commit `ee70eae3` ([CLOSEOUT-EXERCISES.md](CLOSEOUT-EXERCISES.md)) | A fixture capability altered after rendering | Passed |
| MEM-AC-22 | Existing lookup callers keep their keys and semantics | `LiteralCompatibilityTests` (three tests); `tests/test_chat_workflow.py` (119 tests, unchanged); the callers in [task.json](../../../workflow/tasks/MEMORY-M2-20261128/task.json) `lookup_callers` | Version-1 and version-2 catalogs | Passed |

No case of the first release is uncovered. The procedure parts of MEM-AC-10 and MEM-AC-16 ran
once, by one worker, on the skill as committed in `02b5b021`; the corrections that its feedback
caused (`d995929e`) were not exercised again.

## Cases of later increments

| Case | Condition in the brief | State |
| --- | --- | --- |
| MEM-AC-18 | Applies when M3, fixed context packets, is implemented | Not applicable: no packet exists |
| MEM-AC-19 | Applies when M3 is implemented | Not applicable: no packet selection exists |
| MEM-AC-20 | Applies when M3 is implemented | Not applicable: no repository-only recovery run took place |
| MEM-AC-21 | Applies when an index or a backend exists | Not applicable: the release stores no index and uses no backend |

## Existing protections

`tests/test_chat_workflow.py` keeps its tests for legacy schemas, malformed records, unsafe
paths, symbolic-link escapes, duplicate keys and byte-preserving read commands; M2 changed none
of them. The tests of M1 run unchanged in the same file as M2's.

## Paths and preservation

At the candidate against the base `47e0194d`, the changed paths are the three skills under
`.agents/skills/`, `docs/workflow/` (`CURRENT.json`, `KNOWLEDGE.md`, `MEMORY-POLICY.md`,
`PROTOCOL.md`, `README.md`, `knowledge.json`, `templates/SESSION.md` and the task directory),
`tools/chat_workflow.py`, `tools/workflow_memory.py`, `tests/test_workflow_memory.py`, the
evaluation fixture under `tests/fixtures/workflow_memory/`, and this evidence directory. Each is
within the files that REQ-042 names. `memory.json` gained the lesson
`memory-routine-driver-partial-copy` (`d7d12f47`), the re-review of
`memory-local-state-in-checkpoint` (`b1466959`) and the re-reviews of `MEM-001` and `MEM-002`
(`09b37fd1`), which also re-reviewed the term `accepted-source` in `knowledge.json`; `MEMORY-SCHEMA-MAPPING.md` is unchanged, and
`docs/workflow/templates/WORKER.md` needed no entry.

- `GOAL.md` changed in one phrase, on historical input admission, with the owner's approval in the
  session on 2026-11-28 (`74c7ff93`), which sets aside DEC-012's no-edit choice for that phrase.
- The root `.gitignore` is byte-identical to the base; `CLAUDE.md` is unchanged and still
  imports `AGENTS.md`; the six entries of `.claude/skills` are still symbolic links (mode
  `120000`) into `.agents/skills`.
- `docs/workflow/registry.json`, `pyproject.toml` and the environment files are unchanged: no
  registered path, setting or dependency was added.
- The only ignored path in the worktree apart from `.venv` is
  `build/local-environment/run-20261128T201930682766Z.json`, the report that
  `tools/bootstrap_local.py` keeps in its documented, ignored state directory when it created the
  worktree's environment at 20:19:30Z. No command of the scope wrote inside the checkout: the
  measurements, exercises, candidates and driver output lie beside the clone.
- The candidate holds no second catalog, no packet construction, no stored index and no semantic
  backend.
