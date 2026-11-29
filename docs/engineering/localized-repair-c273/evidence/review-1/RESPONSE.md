# C273 response to review 1

The independent review of candidate `0a0dbf49` ([REVIEW.md](REVIEW.md), SHA-256
`a1383a51…`) found four mandatory findings and made eight optional observations. This record
states what was done with each, where, and by whom.

The fixes keep REQ-005's split:

- The checking worker, who never read the design, changed `checks/` (M1 and its controls). It
  was continued with its own context and with the review's findings.
- The Director changed the harness and the records.

Review 2 inspected the corrected candidate `9e329f0b` and accepted it ([REVIEW-2.md](REVIEW-2.md)). Its notes are answered at the end of this record.

## Mandatory findings

| Finding | Disposition | Where |
| --- | --- | --- |
| M1: an extra object without extras passed the judgment | Fixed by the checking worker. Three failing rows now judge contract 3.4's node statements: `NODE_COUNT` (exactly 18 nodes), `NODE_UNKEYED` (every node carries a key in `extras.assembly`) and `SCENE_ROOTS` (scene 0's roots are exactly the two racks). The locality gate also compares the node sets. An extra unkeyed object now fails with `NODE_COUNT` and `NODE_UNKEYED`, and as a root also with `SCENE_ROOTS` | `checks/` at `205c09c0`, merged at `1343526b`; E15 and E16 |
| M2: the controls table credited controls that do not present the listed faults | Fixed. Executed controls now present each fault, each with a clean twin and an asserted reason: the checking worker's reader controls C11 and C12 (an extra object without extras, as a child and as a root), C13 (a removed object), C14 (a changed identity key) and C15 (an extra keyed object), and the end-to-end controls E15 (extra object without extras, as a child), E16 (the same as a root) and E17 (removed object, C255's `IDENTITY_SET`). CONTROLS.md's table names only executed controls and states the rest as test-level or open. | `checks/corruption_controls.py`, `harness/controls.py`, [CONTROLS.md](../../CONTROLS.md) |
| M3: the Blender identity was copied, not observed | Fixed, as described below. | `harness/record_blender_identity.py` (`observe`), `harness/package.py`, `harness/admission.py`; a test with a fake application bundle |
| M4: the admission records named `2533f581` and left the reviewed revision as a placeholder | Fixed, as described below. | `harness/admission.py`, [ADMISSION.json](../../ADMISSION.json), [REMAINING-TRIAL-REQUIREMENTS.md](../../REMAINING-TRIAL-REQUIREMENTS.md), [EXPOSURE-MANIFEST.json](../../EXPOSURE-MANIFEST.json) |

**M3, in detail.**

- Before any case runs, the package measures the executable it will use: its size and SHA-256,
  the bundle manifest over all 5,574 entries, the exporter directory's manifest, and the version
  and build hash from one isolated `--version` run.
- It compares them with BLENDER-DEPENDENCY.json and stops on any difference, a `--blender`
  override included.
- The measurement is recorded in RESULTS.json (`blenderIdentity`), and the admission record
  takes the Blender identity from there.

**M4, in detail.**

- The admission record names the run revision. It states the comparison over every input the
  package executes, with its command and its result, and notes that the OntoKin wheel digest is
  specific to the run's revision.
- Its `reviewedRevision` is null with a note until review 2 has inspected a candidate. Then it is
  completed with that commit by `admission.py --reviewed-revision`, and the reviewer confirms
  that change.
- The remaining trial requirements and the exposure manifest name the new run revision.

The defect of M1 is recorded as REQ-031 asks:

- The results it affected are the judgments of the Blender route in the runs at `028e6e4e`
  and `2533f581`, now marked superseded. They passed, but their judgment lacked the node-set
  rows. The actual deliveries have exactly 18 nodes (the reviewer's decoder and the new rows).
- Both routes were run again in full at the corrected revision `3c59e828`.

## Optional observations

| Observation | Disposition |
| --- | --- |
| O1: the publisher turned the label `<isolation>/tmp/` into `<isolation><path>` | Fixed: the pattern matches only absolute paths that no label or word precedes; a harness test covers it. The run at `3c59e828` is published with the label intact; the superseded runs' evidence is kept as it was. |
| O2: the reader accepted non-increasing sampler times and checked no stored rotation's norm away from the seven times | Adopted by the checking worker as profile rows, each with a control: `INPUT_TIMES` (stored input times strictly increasing, C16) and `ROTATION_NORM` (every stored rotation keyframe of unit norm, C17). |
| O3: the controls asserted only pass or fail | Fixed. Every end-to-end control now names its intended fault code and passes only when that code is among the faults, so E09 now requires `N1_ROUTE_REJECTION`. The checking worker's corruption controls assert their intended codes too. C18 adds the reflection `[1, 1, -1]` that moves no observed position and is caught by `RAW_REFLECTION`, and C08 is documented as caught by `TOLERANCE` first. |
| O4: CONTRACT.md 5.1 lists `decidedBy` and the route's own diagnostic under both routes | Not adopted in this scope. A change of the contract is a new version that every result must then name (REQ-004). The marking changes no rule: the OntoKin route's split between the service and the store is stated in sections 2 and 5.1. The observation is recorded here for the contract's next version. |
| O5: APPLICABILITY.md was not updated for contract version 3 | Fixed: a dated note states what version 3 changed in rows 15 to 17. |
| O6: a trial needs a record form for an author's own refusal | Recorded as a remaining trial requirement (T13). |
| O7: C272's package-smoke tool writes a report into the checkout's ignored `build/local-environment/` | Documented in README.md's "What a run writes". C272's machinery stays unchanged. |
| O8: `admission.py` read MANIFEST.json from the working tree | Fixed: it reads the manifest from the run's revision. |

## Review 2's notes

| Note | Disposition |
| --- | --- |
| N1: CONTROLS.md's E05c row did not name its asserted code | Fixed in the completion commit. |
| N2: E05a could assert `ACCEPTED_BYTES`, its primary reason | Not adopted. It would change the end-to-end controls' code after review. E05a's asserted fault is raised in every run, and so is `ACCEPTED_BYTES` (review 2). |
| N3: the checking worker's third round was not in its record | Fixed. WORKER-CHECKS.md records round 3, including what its message did and did not contain. |
| N4: the executed-input list omits the two documents that C255 pins | Not adopted. It would change the admission tool after review. C255's pin check stops any run in which either document differs, so no result could differ silently, and both are unchanged since the base. |
| N5: the audit's REQ-010 row did not name the node-set check | Fixed. |

One correction of the Director's own text, found while answering N3: REPORT.md said that the
checking worker reported not reading the design "also in its third round". Its round-3 return
does not say so. The report now states what the record shows: what that round was given and
forbidden, and what it reports using.

The completion commit also fills ADMISSION.json's `reviewedRevision` with `9e329f0b`, as review 2
agreed (`admission.py --reviewed-revision`). Only that field, its note and the comparison's
`comparedWith` and `command` changed. The comparison's `differences` stay empty.

