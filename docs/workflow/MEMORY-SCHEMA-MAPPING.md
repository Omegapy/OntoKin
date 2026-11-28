# Memory and knowledge catalogs: schema version 2 and its mapping

**Revision 2, 2026-11-28.** Task
[MEMORY-M1-20261128](tasks/MEMORY-M1-20261128/REQUIREMENTS.md), requirements REQ-007 to
REQ-013, REQ-017, REQ-018, REQ-022 to REQ-024 and REQ-026 of
[TRD-20261128-54FA8D46](../../TRDs/trd_development-memory-first-release-evidence-and-ranked-recall_2026-11-28.md).
Tools: [chat_workflow.py](../../tools/chat_workflow.py) and
`tools/workflow_memory.py`. Meanings and rules of use:
[MEMORY-POLICY](MEMORY-POLICY.md).

The [memory catalog](memory.json) and the [knowledge catalog](knowledge.json) move to
`schema_version` 2. The helper reads and validates both versions, so a version-1 file keeps
its meaning and still validates. The two catalogs of one snapshot have the same schema
version, and any other version is refused. These versions are independent of version 2 of
the [registry](registry.json) and of [CURRENT](CURRENT.json), and task records stay at
version 1. Reading a catalog of either version writes nothing.

## Pre-migration identity

| Catalog | Commit | Git blob | SHA-256 of the blob bytes |
| --- | --- | --- | --- |
| `docs/workflow/memory.json` | `816a668bd0288b0f841c903c3e62ec3592dad562` | `826f3980917f5b23a3b4cfbdb711370e8eeb4f8f` | `6cd249d5b5f922f7b67cd8ef16b11309e6d4a57360fdd086f075f746e1088e47` |
| `docs/workflow/knowledge.json` | `816a668bd0288b0f841c903c3e62ec3592dad562` | `cc3f073f880fa842a16fae0a44ccf030248f9cd8` | `b785e168ccafcf5887b5eb83e0b6a92f701151f2ec39b41ce3cd3835a807c2bf` |

The [baseline inventory](../engineering/development-memory-20261128/m1/BASELINE-INVENTORY.json)
lists every record of that revision with its identity, status, sources and supersession
link. The test fixtures `tests/fixtures/workflow_memory/memory-v1.json` and
`tests/fixtures/workflow_memory/knowledge-v1.json` are exact copies of those two blobs.

## Memory records

Every version-1 field keeps its name, position and meaning. Version 2 appends eight fields
after them, in this order, and every one of them is present in every version-2 record. A
value that nobody has assessed is written as `null` or as the empty list that the table
names, so that a reader never has to interpret an absent field.

| Field | Version 1 | Version 2 |
| --- | --- | --- |
| `id`, `kind`, `status`, `summary`, `scope`, `recorded_at`, `sources`, `supersedes` | As defined | Unchanged: same values, same validation, same meaning |
| `claim_class` | None | One of `accepted_decision`, `implementation_observation`, `execution_result`, `failure_observation`, `interpretation`, `open_question`, `legacy_unclassified` |
| `limitations` | None | `null` (not assessed) or a list of nonempty texts; an empty list means reviewed with no material limitation recorded |
| `tags` | None | A list of distinct values from the controlled list of the policy; the empty list means no tag is assigned |
| `related_capabilities` | None | A list of distinct capability IDs that exist in the knowledge catalog of the same snapshot; may be empty |
| `source_bindings` | None | A list of bindings (below); may be empty |
| `applicability` | None | `null` or an applicability object (below) |
| `review` | None | `null` or a review object (below) |
| `origin` | None | `null` or an origin object (below) |

The `kind` values (`decision`, `lesson`, `constraint`, `open_question`) and the `status`
values (`current`, `historical`, `proposed`, `unresolved`, `superseded`) are those of
version 1. Version 2 at this revision defines no `retracted` status. `supersedes` stays
`null` or the ID of one other existing record; self-links, unknown IDs and cycles are
refused. No catalog holds a `superseded_by` field: the successor is computed.

### Source binding

A binding enriches one citation of the record's `sources` (for a term, its `authority`;
for a capability, its `sources`). A citation may have several bindings, and it may have
none.

| Field | Rule |
| --- | --- |
| `id` | Identifier, unique within the record |
| `source_ref` | Exactly one string of the record's citation list |
| `role` | One of `decision`, `specification`, `implementation`, `test`, `receipt`, `artifact`, `context` |
| `path` | For a repository citation: its path, without the `#` fragment, under the helper's path confinement. For a citation `https://github.com/Omegapy/OntoKin/blob/<commit>/<path>`: that path, or `null`. For any other URL: `null` |
| `revision` | `null` or a full 40-character commit SHA: the pinned version on which the claim depends. For an OntoKin blob URL it equals the URL's commit when `path` is given |
| `sha256` | `null` or 64 lowercase hexadecimal characters |
| `byte_basis` | `null`, `git_blob` (the raw bytes of the Git blob) or `working_tree` (the bytes of the file as a checkout held them). `sha256` and `byte_basis` are both `null` or both given; `git_blob` needs a `revision` |
| `locator` | `null` or a text: section, symbol, line range or JSON pointer |
| `use` | `input` (its current version matters when the claim is applied), `evidence` (retained historical evidence) or `both` |
| `receipt` | Only with role `receipt`: `null` or a receipt object (below). Absent for every other role. A binding with a receipt object names `path` and `revision`: the commit that publishes the receipt |

A binding of a URL that is not an OntoKin blob URL has `path`, `revision`, `sha256` and
`byte_basis` all `null`; its evidence is reported as uninspected and nothing is fetched.

### Receipt

The receipt object is the small adapter that MB section 4.4 allows for an existing receipt
file: it names, for the receipt that the binding pins, the contents that an execution claim
needs. The binding's `revision` and `path` are the evidence location E; the receipt's
tested revision is C; the commit that adds or changes the memory record, M, is never
recorded.

| Field | Rule |
| --- | --- |
| `command` | Nonempty text: the command or action that ran |
| `observed_at` | Explicit UTC timestamp of the observation |
| `tested_revision` | `null` or a commit SHA: the code and inputs that were actually tested |
| `tested_base`, `tested_dirty`, `tested_patch_sha256` | For a run on uncommitted changes: the base commit, `true`, and the SHA-256 of a retained patch. Otherwise `null`, `false`, `null` |
| `environment` | Nonempty text: interpreter, platform and relevant dependency or profile identity |
| `outcome` | `passed`, `failed`, `cancelled`, `not_run` or `partial` |
| `outputs` | List of objects with `path` and `sha256`: results, logs and artifacts |
| `scope` | Nonempty text: scope and important limitations |
| `known_baseline_failures` | List of texts, possibly empty |

Exactly one of `tested_revision` or the three uncommitted-run fields identifies the tested
code. A receipt that lacks any required content is reported as insufficient.

### Applicability

| Field | Rule |
| --- | --- |
| `conditions` | List of texts: the conditions under which the claim applies; may be empty |
| `execution_modes` | List of distinct values from `local` and `browser`; the empty list means that the claim is not specific to a mode |
| `environments` | List of texts naming a profile or environment where that matters; may be empty |
| `check_bindings` | List of the record's binding IDs that must be checked when the claim is applied. It equals the set of the record's bindings whose `use` is `input` or `both` |

### Review

| Field | Rule |
| --- | --- |
| `reviewed_at` | Explicit UTC timestamp |
| `reviewer` | `null` or a text: the actual reviewer's identity when it is available |
| `inspected_revision` | Full commit SHA at which the bound sources were inspected |
| `record_sha256` | SHA-256 of the record without its `review` field, as UTF-8 JSON with sorted keys, the separators `,` and `:` and no ASCII escaping |
| `support` | `supported`, `context_only` or `insufficient` |
| `applicability` | `current`, `historical_only`, `not_applicable` or `needs_review` |
| `rationale` | Nonempty text |

### Origin

`null`, or an object with `task` (`null` or a task identifier) and `work_ref` (`null` or a
citation: a repository path or an HTTPS URL), at least one of them not `null`.

## Knowledge entries

| Entry | Version-1 fields | Version 2 |
| --- | --- | --- |
| Term | `id`, `term`, `definition`, `authority`, `status` | Unchanged, followed by `source_bindings`, `applicability`, `review` and `origin` with the rules above; bindings refer to `authority` |
| Capability | `id`, `name`, `description`, `status`, `sources`, `limits` | Unchanged, followed by the same four fields; bindings refer to `sources` |
| Relationship | `subject`, `relation`, `object`, `source` | Unchanged; no identifier of its own and no new field |

A capability's `status` is one of `documented`, `partial`, `unimplemented` and `deferred`,
and a term's `status` one of the memory status values; version 1 left both as free text.
Knowledge entries carry no `claim_class`, `limitations` or `tags`: a capability's claim is
its status with its `limits`, and a term's claim is its definition.

## Validation

| Rule | Version 1 | Version 2 |
| --- | --- | --- |
| Duplicate JSON keys, malformed JSON, unknown `schema_version` | Refused | Refused, naming the file |
| Duplicate or malformed IDs | Refused | Refused, naming the record; binding IDs are unique within their record |
| Cited repository path | Must exist as a regular file in the snapshot, under path confinement | The same, except that a path absent from the snapshot is valid when the record has a binding for that citation with a pinned `revision`; the audit then reports `missing_at_target` |
| Supersession | One existing other record or `null`; no cycle | Unchanged |
| Vocabularies | `kind` and memory `status` | Also `claim_class`, binding `role`, `byte_basis`, `use`, review verdicts, receipt `outcome`, tags, capability and term `status` |
| Bindings and citations | None | Each `source_ref` is a citation of its record, and each binding identifies the source that its citation names; a binding with a receipt object pins its revision |
| Cross-catalog | Relationships resolve to term and capability IDs | Also: both catalogs have the same schema version, and `related_capabilities` name existing capabilities. A violation is refused with the prefix `catalog_inconsistent:` |

Validation is structural. It reads no Git object and compares no digest; the
[audit](MEMORY-POLICY.md#the-audit) does. A record without bindings or reviews validates.

## Migration

`memory-migrate` is the explicit write command; no read command calls it.

```sh
.venv/bin/python tools/chat_workflow.py memory-migrate --output-dir ../OntoKin-local/NAME
.venv/bin/python tools/chat_workflow.py memory-migrate --write --expect-memory-sha256 HASH --expect-knowledge-sha256 HASH
.venv/bin/python tools/chat_workflow.py memory-migrate --compare-to COMMIT [--candidate-dir DIR]
```

The first form writes a candidate of both catalogs and a mapping report into a new or empty
directory outside the checkout and changes nothing else. The second replaces both catalogs
in the checkout, each by an atomic replacement of its own file, only when their current
SHA-256 values equal the expected ones; otherwise it writes nothing. Two replacements are
not one transaction: the validated commit that holds both files is the publication
boundary. The third compares the catalogs of the working tree, or of a candidate directory,
with the catalogs of a commit read from Git objects, and writes nothing.

| Field | Migrated value | Reason |
| --- | --- | --- |
| `schema_version` | `2` in both catalogs | The new contract |
| Every version-1 field of every record, term, capability and relationship | Unchanged, in its original order | REQ-009: identity and substantive content are kept |
| `claim_class` | `legacy_unclassified` | No classification was reviewed |
| `limitations` | `null` | Not assessed; an empty list would claim a review |
| `tags`, `related_capabilities`, `source_bindings` | `[]` | None was assigned or bound |
| `applicability`, `review`, `origin` | `null` | Unknown; nothing is invented |

The migration keeps the order of records and keys and writes JSON with two-space
indentation and a final newline, which reproduces the version-1 files byte for byte. Its
diff therefore consists of the new fields, a comma after each entry's former last field and
the changed `schema_version`, and nothing else. On a version-2 catalog the migration changes
nothing. Real bindings, classes, limitations and reviews are added later, by a writer who
inspected the bound versions, and never by the migration.

## Unknowns

For every record of the pre-migration revision the claim class, the limitations, the tags,
the related capabilities, the bindings, the applicability, the review and the origin are
unknown until a review records them. The audit reports such a record as `legacy_unverified`
with no binding coverage. No migrated record gains a receipt, an execution date or a
statement of re-execution.

## Rollback

Revert the implementation and the migrated catalogs together, for example by reverting the
merge that introduced them; the helper of that revision reads its own catalogs. A reverse
migration, if one is ever written, is reviewed and reports every version-2 field that it
would lose. An old catalog is never restored over newer records without reconciling the
newer records first.

## Tests changed deliberately

In `tests/test_chat_workflow.py` the test `test_only_the_registry_and_current_have_a_second_schema`
asserted that memory and knowledge refuse schema 2. Under this contract they accept 1 and
2, so the test, in both classes that define it, becomes
`test_schema_versions_accepted_by_each_record` with the new rule: task records still accept
only 1, the catalogs accept 1 or 2, and every other value is refused. No other expectation
of the existing tests changes.

## Names taken from the brief and departures

MB's field names, values, assessment values, diagnostic codes, the command `memory-audit`
with `--ref`, and the proposed file names are kept. The choices and departures are these:

| Item | MB | This contract | Reason |
| --- | --- | --- | --- |
| Presence of the new memory fields | "can carry" | Always present, `null` or `[]` when unknown | Absence never has to be interpreted, and the migration shows each unknown explicitly |
| Binding field names | Contents listed without names, except `source_ref` | `id`, `source_ref`, `role`, `path`, `revision`, `sha256`, `byte_basis`, `locator`, `use`, `receipt` | Names were needed; MB's roles are kept |
| Byte bases | "raw Git blob" or "working-tree bytes" | `git_blob`, `working_tree` | Names for MB's two bases |
| Diagnostic codes | Six codes, introduced with "such as" | MB's six plus `basis_differs`, `digest_unrecorded`, `external_uninspected`, `lfs_pointer_only`, `input_too_large`, `receipt_required` and the prefix `catalog_inconsistent:` | Distinctions that REQ-011, REQ-012, REQ-017 to REQ-020 and REQ-031 require |
| Review verdicts | "separate support and applicability verdicts" | `support`: `supported`, `context_only`, `insufficient`; `applicability`: `current`, `historical_only`, `not_applicable`, `needs_review` | Values for MB's two verdicts, matching the assessments they feed |
| `retracted` | Only if needed | Not defined at this revision | No record has needed it; a recorded revision adds it with its reason and its link to corrective evidence when one does |
| Migration command | "explicit write command or script" | `memory-migrate` | A name beside `memory-audit` |
| Audit filters | None | `memory-audit --path PATH` and `--capability ID` | The reverse map of REQ-016 answers a question about one path or capability |
| Knowledge fields | "evidence and applicability metadata" | `source_bindings`, `applicability`, `review`, `origin`, without `claim_class`, `limitations` or `tags` | A capability already states its claim in `status` and `limits` |
| Relationship IDs | "Keep the existing ... relationship IDs" | Relationships keep their subject, relation, object and source | They have no identifier (the requirements document, D02) |
| Names that MB does not give | None | The applicability fields `conditions`, `execution_modes`, `environments`, `check_bindings`; the origin fields `task`, `work_ref`; the receipt fields of the table above, with the outcome `partial` beside MB's failed, cancelled and not-run; the review's `record_sha256`; the audit's `identity_check` and `binding_checks` | Names were needed for MB's contents; `partial` keeps a run that only partly completed apart from a pass |
| Receipt adapter | "a small adapter or companion" file that names the receipt it completes | An object inside the receipt binding | It is validated with the record and changes no frozen receipt file; a separate companion file is not needed for the contents listed |

## Revisions

| Revision | Date | Change |
| --- | --- | --- |
| 1 | 2026-11-28 | First version of the version-2 contract, written before any catalog data was migrated. Before the migration (commit `5ffcb342`) the sentence on the shape of the migration diff was corrected once (`7ed02adf`); the migration's report cites that final text (SHA-256 `f5572afe…`); no revision entry was made then |
| 2 | 2026-11-28 | After the independent review of `a048bb3e`: a binding with a receipt object must pin the commit that publishes the receipt (finding M3); a receipt gives exactly one tested-code identity; the departures table names the field names that MB does not give and the embedded receipt adapter (finding O9). No field, vocabulary or migrated value changes; the catalogs stay valid |
