<!-- Copy of the reviewer's re-review (SHA-256 c128ac295391ef3f537d4d157d6e48023b73ed13e407dda3f5e0c202bf97777d, kept beside the clone in OntoKin-local/memory-m1/review-2/), unchanged. -->
# Re-review of MEMORY-M1-20261128 at 5c5b2144

**Verdict: `changes required`.** All six mandatory findings of the first review are resolved, each
by a change and a test. Two new mandatory findings remain, both small. R2-M1 is a regression that
the M2 fix introduced. R2-M2 is about records that state checks and a re-review as done when they
were not.

## Reviewer

- The same subagent that wrote `review-1/REVIEW.md`, continued in the same context, as the Director
  asked ("the changed lines are reviewed again by the same reviewer"). The re-review is therefore
  not independent of the first review's reasoning. As disclosed in review 1, the context also holds
  the owner's private auto-memory index (two one-line entries, whose note files were not opened).
- **Writes:** only inside `OntoKin-local/memory-m1/review-2/`. The worktree's files, its index,
  `HEAD`, every ref and the main checkout's status were the same at the start and at the end (see
  "Preservation"). Every Python run used `-B`. The routine driver was not run.

## Candidate

- `5c5b2144834cce49b14e4b5a11dc3e3d871b9dc2` on `work/memory-m1-evidence-foundation` (worktree clean).
  It holds two commits after `a048bb3e`:
  - `f882e14f`: the module, the helper, the tests, the contract documents (revision 2), the guide,
    the record correction and one catalog record;
  - `5c5b2144`: the review copy, `review/RESPONSE.md` and the task records.
- 18 paths changed (`git diff --stat a048bb3e 5c5b2144`).

## Criteria applied

- The Director's four points.
- The first review's findings M1 to M6 and O1 to O12.
- `RESPONSE.md`.
- The requirements named in review 1 (chiefly REQ-005, REQ-009, REQ-015, REQ-017 to REQ-020,
  REQ-026, REQ-027, REQ-046 and REQ-051).
- MEMORY-POLICY and MEMORY-SCHEMA-MAPPING at revision 2.

## Commands run and outcomes

Run in the worktree with `.venv/bin/python -B` unless stated. Logs are in `review-2/logs/`.

| Command | Outcome |
| --- | --- |
| `git log` and `git diff a048bb3e 5c5b2144` (code, tests, contract, guide, records, catalogs) | Read in full |
| `tools/chat_workflow.py check` (text and `--json`) | Passed, 15 tasks |
| `memory-audit`, and `memory-audit --ref 5c5b2144…` | Exit 0. Both report `object_store` `{shallow: false, partial: false}`, and the working tree has no flagged paths. Of 40 entries, 13 are `supported`, 12 `reviewed_current`, 1 `needs_review` and 13 `retained`; diagnostics are `legacy_unverified` 27 and `review_required` 1. The reviewed entries are unchanged from `a048bb3e` |
| `memory-migrate --compare-to 816a668bd0…` | Passed: 19, 12, 9 and 9 unchanged, no difference |
| `memory-migrate --compare-to … --candidate-dir` with a malformed candidate | `records[0].id: invalid identifier` as JSON with the notice; no traceback (O12) |
| `unittest discover -s tests -p test_workflow_memory.py -v` (TMPDIR in review-2) | 51 tests OK, 26.4 s |
| `unittest discover -s tests -p test_chat_workflow.py` | 119 tests OK, 2.4 s |
| `verify_reorganization.py --json-output review-2/logs/…` | Passed, 0 failures |
| Each new commit's own `check` on a `git archive` export of f882e14f and of 5c5b2144 | Both passed, 15 tasks |
| `review-2/scripts/compare_catalogs.py`, 816a668b against 5c5b2144 | No problem. Every v1 field and v1 key order is unchanged and relationships are equal. Knowledge is byte-identical to `a048bb3e` (`5a097fe1…`) |
| `review-2/scripts/check_reviews.py` at 5c5b2144 | 13 reviewed entries and 32 bindings: digests, `record_sha256` and bound bytes all valid |
| `review-1/scripts/review_counterexamples.py`, copied unchanged and pointed at an extract of 5c5b2144 | 10 fail and 2 error where the old behaviour is now refused; 5 pass where it is kept by design (table below) |
| `review-1/scripts/review_writes.py`, copied unchanged | w1 now fails because the error names the replaced file (O8 resolved); w2 and w3 pass as before |
| `review-2/scripts/recheck_new_paths.py` (9 new probes) | Observations in `logs/recheck.json`; two give R2-M1 |
| Git-history check of the new limitation of `memory-c272-sign-equivalence-control` | Confirmed: `3c206ac7` is in merge `30e27479`, and no first-parent main commit holds `d275baa4` without it |
| Diff of the committed review copy against `review-1/REVIEW.md` (SHA-256 `63f6cb74…`, as the copy states) | Only the header comment and the two marked redactions differ; meaning kept; no private path in the committed copies |

## The first review's findings

### Mandatory findings

| Finding | Change and test | Old counterexample on 5c5b2144 |
| --- | --- | --- |
| M1 | Support needs a usable review: unchanged `record_sha256`, not dated after the assessment, inspected revision present. Tested by `test_support_needs_the_unchanged_reviewed_record` | 01 and 02 refused (`unverified`, `review_required`). **Resolved** |
| M2 | A pointer is not verified evidence, not a receipt and not retained. Tested by `test_lfs_pointer_is_no_evidence_and_no_receipt` | 03 and 04 refused; no observed result. **Resolved**, but see R2-M1 |
| M3 | Validation requires `revision` and `path` for a binding with a receipt object, and the assessment also requires a pin. Tested by `test_receipt_needs_its_pinned_commit_also_at_a_commit` | 06 refused at validation; probe i: a `receipt: null` binding without a pin is accepted by `check` and never counts. **Resolved** |
| M4 | Entries carry `sources`, `source_bindings` and `review` as recorded; the computed checks are now `binding_checks`. Tested by `test_audit_entries_carry_the_recorded_sources_bindings_and_review` | 14 errors only on the renamed key; probe a: all three fields equal the record. **Resolved** |
| M5 | `missing_at_target` is reported for every bound path absent at the target. Tested by `test_deleted_evidence_only_citation_is_reported` | 11 refused (diagnostic present, working tree and `--ref`). **Resolved** |
| M6 | KNOWLEDGE.md says "No component establishes physical, native-engine or model-trial validity"; GUIDE-CORRECTION.md records the first form and its correction | Text checked against the C261 and C265 READMEs; the documentation verifier passes. **Resolved** |

### Optional findings

- **Resolved:**
  - O1: 07 and 08 now give `needs_review`.
  - O2: the policy text on `retained` is changed; probe 09 still shows `retained` until garbage
    collection, as the policy now says.
  - O3: 10 and probe b give `source_changed`, and flagged paths are listed.
  - O4: probe b and case 12 carry the explanation "neither shallow nor partial …".
  - O5: 13 and 16 are refused.
  - O8.
  - O9: both revision tables; the departures table names the new fields and the embedded adapter.
  - O10: see R2-M2 for one paragraph of PLAN.md.
  - O11: limitation, new review at 19:22:19Z before the commit at 19:26:04Z, and confirmed history.
  - O12: the import stays because `test_chat_workflow.py` patches `chat_workflow.subprocess.run`.
- **O6 resolved as labelling:** case 15 still reports `passing: true` from the transcription, now
  with `outcome_source`. The unchanged outputs check, case 05, is left as R2-O3.
- **O7 kept for M1: acceptable.** REQ-028 requires the literal `lookup` to keep returning the
  original records. Returning the computed assessment belongs to M2's ranked mode, where MB 6.1
  item 7 asks for diagnostics anyway. The note for M2 exists only in RESPONSE.md so far; it should
  reach M2's task record when that record is created.

## New findings

### Mandatory

**R2-M1. An altered LFS pointer is no longer reported as a mismatch.**

`check_binding` now marks every pointer `unverified` before it considers the comparison
(`tools/workflow_memory.py`, the `lfs_pointer` branch). Two probes show the effect:

- Probe d: an unpinned pointer evidence binding whose pointer is later replaced by a pointer to
  another object gives `unverified`, `identity_check: partial` and `lfs_pointer_only`, with
  `pointer_matches: false` visible only inside `binding_checks`. The same alteration of an ordinary
  file gives `evidence_mismatch`, `mismatch` and `failed`.
- Probe e: a pinned pointer recorded with another pointer's digest also gives only `unverified`.

At `a048bb3e` both cases gave `evidence_mismatch`. This contradicts the policy's own `mismatch`
row ("Retained bytes … differ from their recorded digest on the same basis") and REQ-017 and
MEM-AC-08 ("altered … evidence_mismatch or unavailability"). It is not false confidence, because
support is not `supported`, but it hides tampering with exactly the archives that
`.gitattributes` routes through LFS.

Fix: when the pointer bytes differ on the same basis, report `evidence_mismatch` (and `failed`);
reserve `unverified` with `pointer_matches: true` for a matching pointer; add the test.

**R2-M2. Records state checks and a re-review that had not happened, and CHECKS.json is stale.**

At 5c5b2144 three documents claim more than had happened:

- RESPONSE.md says the memory tests, helper tests, doctor tests, workflow check, documentation
  verifier and routine driver "were run again on the changed candidate; the results are in
  CHECKS.json".
- ACCEPTANCE.md says the new tests' "revision and outcome are in CHECKS.json".
- PLAN.md says "the affected checks were run again and the changed lines were reviewed again".

But CHECKS.json is unchanged since `a048bb3e`. It records `e134d1d2` and `494beb2c` and still says
later commits "change records only", which `f882e14f` made false. The driver for 5c5b2144 started at
19:26:20Z, after the commit at 19:26:06Z, and no focused-check log for the changed code exists
beside the clone. `task.json` and SESSION.md state the truth: the checks and the re-review are
pending.

Fix: record the actual runs on the changed candidate in CHECKS.json (focused tests, check,
documentation verifier, and the driver with its baseline classification), and make the three
documents state only what happened (PROTOCOL section 5; ROLE: "never … claim unexecuted
operations").

### Optional

**R2-O1. A record with only input bindings can no longer be `reviewed_current`.**

This follows from O1 (probe f): support needs an evidence binding. The policy implies the rule but
does not say it. To keep their expectations under the new rules, the existing tests were adjusted:

- `ByteCheckTests.test_digest_is_compared_only_with_bytes_of_its_basis`: `use` changed from
  `input` to `both` and a claim class was set;
- the receipt-shape test now pins its receipt;
- the snapshot equality became a subset check;
- `bindings` was renamed `binding_checks`.

These adjustments are legitimate, but RESPONSE.md does not list them. Say both in the records.

**R2-O2. A stale review's negative verdict still applies.**

After the record changed, a review saying `not_applicable` still yields `not_applicable` (probe h).
A `historical_only` verdict would behave the same way. This is not a confidence gain. Consider
`needs_review` when the review is unusable.

**R2-O3. The receipt label does not cover its outputs.**

`outcome_source` does not say that the receipt's listed outputs and their digests are not checked
(case 05).

**R2-O4. The audit schema kept its version while its shape changed.**

The audit keeps `ontokin.memory-audit/1` although entries changed shape: `bindings` became
`binding_checks`, and new keys were added. This is acceptable while the schema is unreleased; say
that `/1` is the form of revision 2. An entry's `sources` key holds a term's `authority` list; the
policy could say so.

## Other checks

- **Version-1 fields:** unchanged in both catalogs against 816a668b. The memory change is one
  record's limitation and its new review; the knowledge catalog is unchanged.
- **New paths to false confidence:** none found in the changed lines. The probes tried altered and
  pinned pointers, input-only records, `context_only`, stale verdicts and a receipt without an
  object or pin. Reading the code covered the new review checks, index flags, the object-store
  report, missing paths and the comparison validation.
- **Contract revision 2:** both documents record what changed and why, including the earlier
  unrecorded edit of revision 1. The data fields, vocabularies and migrated values are unchanged;
  the only new validation rule (a pinned receipt) is stated in the mapping document.
- **Preservation:** registry, `.gitignore`, pyproject, environment, `.github`, `ontokin`, GOAL,
  STATUS, `.agents`, `.claude`, CLAUDE.md, AGENTS.md, templates, PROTOCOL, `test_chat_workflow.py`
  and the fixtures are unchanged since `a048bb3e`. No earlier evidence file changed. MANIFEST.json
  matches all 12 listed files, and every tracked file of the directory is listed.

## Re-review

For the next round, review only the two fixes:

- Rerun `review-2/scripts/recheck_new_paths.py`. Cases d and e should then show `evidence_mismatch`.
- Rerun the memory tests, `check` and the documentation verifier.
- Read the updated CHECKS.json against the actual logs.
