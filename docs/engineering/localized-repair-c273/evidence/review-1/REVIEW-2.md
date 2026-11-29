# Independent review 2 of the C273 candidate (REQ-027)

## Reviewer, revision and criteria

- **Reviewer.** The same reviewer as review 1: a Claude Code subagent (type general-purpose)
  launched with the Agent tool by the Director's session (Director `c273-619c8efe6a1c`). For this
  review it was continued by the coordinator's message, with its own context from review 1. It
  built no part of the candidate or of the fixes. It edited no file in any checkout, made no
  commit, changed no ref and changed nothing on GitHub.
- **Inspected revision.** `9e329f0bff23a4cbfde6b50be55f658320e18d48` (tree `1295f87e…`) on
  `work/c273-blender-python-route`, in the detached worktree
  `<parent>/OntoKin-worktrees/c273-review`. One read-only `git ls-remote` showed that the remote
  branch head is the same commit. Its commits after review 1's `0a0dbf49`:
  - `a0171e61` and `1de41836`, the assignment;
  - `205c09c0`, the checking worker's fixes, touching only `checks/`, merged at `1343526b`;
  - `3c59e828` (tree `32aa0977…`), the Director's fixes in the harness and the records: the
    code-final revision;
  - `9e329f0b`, records and evidence only.
- **Criteria.** Those of review 1: TRD-20261128-8B357632 revision 2, REQ-001 to REQ-032,
  REQ-027's items, REQ-015 and REQ-021, and the assignment at `1de41836`. In addition:
  `docs/engineering/localized-repair-c273/evidence/review-1/RESPONSE.md`'s disposition of each
  finding and observation, and the coordinator's request to review every affected change.
- **Review 1's record.** The committed copy `evidence/review-1/REVIEW.md` is byte-identical to
  the review I wrote (SHA-256 `a1383a51…`).

## Verdict: accept

All four mandatory findings of review 1 are resolved. M4 still needs its agreed last step:
`reviewedRevision` is filled with this revision in a records-only commit, which I then confirm
(see M4). The changes introduce no new mandatory finding. Every disposition of the optional
observations is acceptable, and five small optional notes follow (N1 to N5).

| Finding | Verdict | Main evidence |
| --- | --- | --- |
| M1: an extra object without extras passed | **resolved** | Three node-set rows and a node-set comparison in the locality gate. My probe now fails with `NODE_COUNT`, `NODE_UNKEYED` (and `SCENE_ROOTS` as a root) and `LOCALITY`. C11, C12, E15 and E16 pass in my run |
| M2: the controls table credited controls that do not present the faults | **resolved** | C11 to C18 and E15 to E17 exist and are executed in every run, and every control asserts its intended code. CONTROLS.md credits only executed controls |
| M3: the Blender identity was copied, not observed | **resolved** | `record_blender_identity.observe` measures the executable, the whole bundle, the exporter directory, the version and the build hash before any case, and the package stops on a difference. My run measured it equal |
| M4: the admission records were bound to `2533f581` with a placeholder | **resolved, with the agreed completion step** | `runRevision`, the executed-input comparison, the wheel note, and `reviewedRevision` null with a note. The comparison from `3c59e828` to `9e329f0b` is empty (checked with `admission.py`'s own function) |

## Mandatory findings of review 1

### M1: resolved

**The change** (`205c09c0`, the checking worker's).

- `checks/score_route.py` `profile_checks` adds three failing rows, which judge contract 3.4's
  node statements:
  - `NODE_COUNT`: exactly 18 nodes;
  - `NODE_UNKEYED`: every node carries a key in `extras.assembly`;
  - `SCENE_ROOTS`: scene 0's roots are exactly the two racks, by key.
- A failing profile row now raises its own code instead of `CHECK_FAILED`.
- `checks/judge.py` `locality` also requires the start and final deliveries to hold the same
  node set, counting an unkeyed node by its name.
- The reader is unchanged, as review 1 suggested: the reader reports, and the scoring judges.

**Evidence.**

- My review-1 probes, unchanged, read the corrected checks and the Director's run records at
  `3c59e828` (`run-3c59e828-first`); outputs are under `review-2/`.
  - A 19th node with a mesh and no `extras`, under the second rack, now fails `judge_case` with
    `NODE_COUNT` and `NODE_UNKEYED`, on both the final and the rebuild deliveries, and with
    `LOCALITY`.
  - As a third root it also fails `SCENE_ROOTS`.
  - `score_delivery` fails too.
  - The other variants fail as well: no mesh, or `extras: {}`.
- The rule now matches the OntoKin route's: C256's reader refuses anything but its 18 object
  nodes.
- The actual deliveries pass the new rows in both of the Director's runs at `3c59e828` and in
  mine, so the rows add no false failure. The per-property table has 257 rows: the 252 before
  and these five rows.
- New tests (`test_score_route.NodeStatements`, `test_judge`) cover:
  - the extra child and the extra root;
  - a lost key;
  - a removed node;
  - a rack that is not a root;
  - a second scene;
  - the clean file.
- **REQ-031.** The defect is recorded: REPORT.md no longer says that no shared-check defect was
  found. The runs at `028e6e4e` and `2533f581` are marked superseded, each with its reason, and
  their evidence is unchanged; their receipts still match. Both routes were judged again in full.

### M2: resolved

**Reader controls** (`checks/corruption_controls.py`, `205c09c0`).

- They now run C01 to C18 and P01. Each fault control:
  - asserts its intended code (`intendedCodeRaised`);
  - shows its expected rows (`expectedShown`);
  - passes only if its twin is judged as the unaltered file.
- The new controls:
  - C11 and C12: an extra unkeyed object, as a child and as a root;
  - C13: a removed leaf, with indices re-mapped;
  - C14: a changed identity key;
  - C15: an extra keyed object;
  - C16: non-increasing times;
  - C17: a rotation keyframe of norm 1.01;
  - C18: the position-neutral reflection `[1, 1, -1]`, caught by `RAW_REFLECTION`.
- C03 is now described as a display-name change and "no identity fault". C08's intended codes
  are `RAW_REFLECTION` or `TOLERANCE`; that is permissive, but it is documented, and C18 isolates
  `RAW_REFLECTION`.
- A test shows that a wrong intended code fails its control.

**End-to-end controls** (`harness/controls.py`, `3c59e828`).

- E15 and E16 add an extra unkeyed object (as a child and as a root) and assert `NODE_COUNT`,
  `NODE_UNKEYED` and, for E16, `SCENE_ROOTS`. E17 removes a leaf and asserts C255's
  `IDENTITY_SET`.
- Every fault control must name its intended reason (`control()` refuses one without), and
  passes only when that code is among all of the judgment's faults. E09 now requires
  `N1_ROUTE_REJECTION`.
- In my run every one of the 21 fault controls found its asserted code, and the four positives
  passed. The published `end-to-end.json` of `3c59e828` holds no internal `_all` field, and all
  25 rows passed.

**CONTROLS.md.** The coverage table now credits only executed controls:

- missing, extra and duplicate identity: E15, E16, C11, C12, C15, E17, C13, C14 and C04, with C03
  named as a display-name change only;
- an omitted object: E17 and C13;
- reflection: C08 and C18.

The tools identity against BLENDER-DEPENDENCY.json stays "test level", which is accurate: the
run measures the identity but no control presents a different binary. See N1 for one row.

### M3: resolved

**The change** (`3c59e828`).

- `harness/record_blender_identity.py` `observe` measures, with the methods of
  BLENDER-DEPENDENCY.json:
  - the executable's size and SHA-256;
  - the bundle manifest over all 5,574 entries;
  - the exporter directory's manifest;
  - the version and the build hash, from one isolated `--version` run.
- It compares each field with the committed record.
- `harness/package.py` calls it before the OntoKin route and before any Blender case. On any
  difference, a `--blender` override included, it writes a "stopped" RESULTS.json and exits
  with status 2.
- The measurement is recorded as `blenderIdentity`. `harness/admission.py` takes the Blender
  identity from it, and refuses a run whose identity was not measured equal.
- The exporter version and the Python version remain the recorded values. They are justified
  as lying inside the bundle whose manifest the run measured; that is sound, because the
  manifest hashes every file of the bundle.
- `test_harness` covers equality, a changed executable digest and a changed exporter file, with
  a fake application bundle.

**Evidence.**

- The published RESULTS.json of `3c59e828` shows `equal: true`, no mismatch, version exit
  status 0 and the default executable.
- My own run at `9e329f0b` measured the same eight observed values (`308713d5…`, 5,574 entries,
  `9fe58385…`, 117 exporter files, `d73ef2c7…`, `4.3.2`, `32f5fdce0a0a`) and found them equal.

**Residual, not a finding.** The executable is measured once, at the start of the run. A binary
replaced during a run would not be noticed. That is far beyond what the record claims.

### M4: resolved, with the agreed completion step

**What changed** (`3c59e828`, `9e329f0b`). ADMISSION.json now has:

- `runRevision` `3c59e828…`;
- `reviewedRevision` null, with a note;
- `executedInputs`: 24 paths, the files not run by the package, the command, the differences
  and the result;
- a `wheelNote` that the OntoKin wheel's digest is specific to the run's revision.

The admission writer also reads the manifest from the run's revision (O8).
REMAINING-TRIAL-REQUIREMENTS.md and EXPOSURE-MANIFEST.json name `3c59e828`, and REPORT.md and
the audit name the run and describe the code identity.

**What I verified.**

- The committed `executedInputs` compares `3c59e828` with itself, because the record was written
  at that commit. It proves nothing yet; it becomes the meaningful comparison when completed.
- `admission.executed_differences("3c59e828…", "9e329f0b…")`, the tool's own function run by me
  without writing anything, returns `[]`. My own `git diff` over the same paths, plus `examples/`,
  `tests/` and the two documents C255 pins, is empty too.
- My package run at `9e329f0b` compares equal with the Director's `run-3c59e828-first` in every
  field `compare_runs.py` compares, except the revision.

So the run's results hold at the reviewed revision.

**The binding.** I accept the Director's proposal: after this acceptance, a records-only commit
completes `reviewedRevision` with `9e329f0bff23a4cbfde6b50be55f658320e18d48`, by
`admission.py --run <run-3c59e828-first> --out ADMISSION.json --reviewed-revision 9e329f0b…`.
A commit cannot name itself, so this is the only way for the admission record to name the
reviewed revision. When asked to confirm that change, I will check that:

1. the commit changes only records: ADMISSION.json, and at most the ledger lines that cite it
   and the sentence of item 3;
2. against `9e329f0b`'s ADMISSION.json, only `reviewedRevision`, `reviewedRevisionNote` and
   `executedInputs.comparedWith` and `command` change, with `differences` still `[]` and
   `equal` still true;
3. optionally, for REQ-022's wording ("names that revision"), REMAINING-TRIAL-REQUIREMENTS.md
   gains one sentence that its sources are byte-identical at the reviewed revision `9e329f0b`.
   I verified that they are. Naming the run revision there, with the admission record carrying
   the binding, is otherwise acceptable.

## Optional observations of review 1: dispositions

| Observation | Disposition | My verdict |
| --- | --- | --- |
| O1: the publisher corrupted the label `<isolation>/tmp/` | Fixed: the pattern has a lookbehind, and a test covers it | Accepted. The `3c59e828` evidence carries `"TMPDIR": "<isolation>/tmp/"` 25 times, with no `<path>` and no machine path. The superseded runs are rightly kept as they were |
| O2: non-increasing times; stored rotation norms | Adopted: `INPUT_TIMES` and `ROTATION_NORM` rows, with C16 and C17 | Accepted. The 1e-6 residual equals C256's `ROTATION_RESIDUAL` and C255's structural delivery bound, so it is no tolerance of the component's own. My probe's swapped times now fail with `INPUT_TIMES` |
| O3: controls asserted only pass or fail | Fixed on both sides; C18 added | Accepted. See M2. E05a asserts `SEMANTIC` "origin/programRevision", which here comes from the rebuild delivery's provenance. The extension's `ACCEPTED_BYTES` and `REBUILD_SOURCE` are raised too, and either shows the detection (N2) |
| O4: route marking in CONTRACT.md 5.1 | Not adopted: any contract change is a new version that every result must name, and the marking changes no rule | Accepted. The reason is sound, and the observation is recorded for the next version |
| O5: APPLICABILITY.md under version 3 | Fixed: a dated note on rows 15 to 17 | Accepted. The note is accurate |
| O6: a trial needs an author-refusal record form | Recorded as T13 in REMAINING-TRIAL-REQUIREMENTS.md | Accepted |
| O7: the write inside the checkout | Documented in README.md ("One write lands inside the checkout"), together with the new `blender-identity/` output | Accepted |
| O8: `admission.py` read the working tree | Fixed: the manifest is read from the run's revision | Accepted |

## New optional notes

- **N1. One row of CONTROLS.md lacks its code.** The E05c row does not name its asserted code
  (`SEMANTIC`, "decision accepted revision"), although the text above the table says each row
  gives that code first. `controls.py` asserts it, and it is found in both runs.
- **N2. E05a could assert its primary reason.** E05a asserts the rebuild-side origin mismatch.
  Asserting the extension's `ACCEPTED_BYTES`, the rule that pairs the named source with the
  accepted artifact, would tie the control to its primary reason. Both codes are raised today.
- **N3. The checking worker's third round is not in its record.** WORKER-CHECKS.md records
  rounds 1 and 2 "as returned", but not round 3 (`205c09c0`). Yet SESSION.md says that file
  records the returns, and REPORT.md cites the worker's round-3 statement that it never read
  `blender_route/`.
  - Add round 3's message, return, usage and reported context, as for the earlier rounds.
  - If the round-3 message included review 1 in full, say so: its item 6 describes the design
    (not its code). That is no independence breach under REQ-005, since the checks still
    import nothing of the design (their import test passes), but it is context the record
    should state.
- **N4. Two pinned documents are not among the executed inputs.** `admission.py`'s executed
  paths omit the two documents that C255 pins and reads:
  `docs/language-design/OK-LANG-001-core-language-specification.md` and
  `docs/engineering/OK-ENG-002-3d-scene-animation-export-and-visual-validation.md`. A change to
  either stops the run at C255's pin check, so no result could silently differ. Listing them
  would make the comparison complete. Both are unchanged.
- **N5. One audit row is unchanged.** REQUIREMENTS-AUDIT.md's REQ-010 row still cites "the 18
  keys are found once each", without the new `NODE_COUNT` row. Review 1 suggested naming the
  node-set check there; REQ-016's row does.

## Every affected change, reviewed

| Change | Files | Verdict |
| --- | --- | --- |
| `205c09c0` | `score_route.py`, `judge.py`, `corruption_controls.py`, `glb_edit.py` (`delete_node`), `run_checks.py`, tests, README, `results/` | Correct and contained in `checks/`. `route_extension.py`, `extension_controls.py`, `EXTENSION-CONTRACT.md`, `glb_reader.py` and `c255.py` are unchanged, so review 1's acceptance of the extension (item 4) stands. Imports are unchanged: standard library, own modules, C255 by pin |
| `3c59e828` | `package.py`, `record_blender_identity.py`, `admission.py`, `controls.py`, `publish_evidence.py`, `test_harness.py`; CONTROLS.md, APPLICABILITY.md, README.md, SETUP-EFFORT.md; the copy of review 1 | Correct. The new import of `record_blender_identity` adds no module name shared with `checks/` (the harness test). The identity stop path is simple, and README documents it |
| `9e329f0b` | Evidence of the runs at `3c59e828`, ADMISSION.json, EXPOSURE-MANIFEST.json, REMAINING-TRIAL-REQUIREMENTS.md (T13), REPORT.md, REQUIREMENTS-AUDIT.md, CHECKS.json, PLAYBACK.md, the run index, SUPERSEDED records, RESPONSE.md, the ledger | Accurate against the evidence, with N1, N3 and N5 as small exceptions. The receipts of `3c59e828`, `2533f581` and `028e6e4e` all match their files, and the index digests match. The earlier evidence is unchanged apart from the added SUPERSEDED records and PLAYBACK.md's new section |

**The candidate's checks** (REQ-026, CHECKS.json at `3c59e828`).

- The driver's unit log at `3c59e828` (`f88c2a72…`) shows the same single failure (same
  assertion text) and the same three skips as main's recorded run at `3b723bd4`, so it is the
  known baseline. Its other six steps passed, and its source was clean.
- The focused checks at `3c59e828` exited 0: checks 83, harness 16, design 16, C255 31, C272's
  observer regression, documentation, workflow and knowledge summary.
- The selection and the checks not run are as in review 1, and correct.

**Frozen inputs.** C253, C255, C256, C272, the C210 proof, `docs/language-design/` and
`ontokin/` have no diff against the base `9b8a7427`.

## What I ran, with outcomes

All commands ran from the review worktree with `.venv/bin/python -I -B` and a resolved `TMPDIR`
under `review-2/`; all output is under `<parent>/OntoKin-local/c273/review-1/review-2/`.

| What | Outcome |
| --- | --- |
| `git log` and `git diff` of `205c09c0`, `1343526b`, `3c59e828` and `9e329f0b`; SHA-256 of the committed review 1 | As stated above |
| `harness/package.py --output-dir review-2/package-run` at `9e329f0b` (07:34:26Z to 07:38:20Z, 233.8 s; the package index was read once by C272's rebuild preparation) | Exit status 0. Blender identity measured equal. Both routes and all cases passed; 24 of 24 C272 controls, 19 of 19 reader controls (each with its intended code) and 25 of 25 end-to-end controls passed. Blender GLB `98aa6d82…` and `2570fd5d…`. RESULTS.json SHA-256 `c781f8ff…` |
| `harness/compare_runs.py` on `run-3c59e828-first` and the review run | The only difference is the revision |
| Focused tests at `9e329f0b` | checks 83 OK, harness 16 OK, design 16 OK, C255 31 OK |
| Review 1's probes (`review-1/probes/`, unchanged) on the corrected checks and the records of `run-3c59e828-first` | Extra unkeyed object: fails with `NODE_COUNT` and `NODE_UNKEYED` (plus `SCENE_ROOTS` as a root) and `LOCALITY`. Removed, renamed and extra keyed objects: fail. Swapped times: `INPUT_TIMES`. Reflection `[1, 1, -1]`: `RAW_REFLECTION` |
| `admission.executed_differences` (`3c59e828` to `9e329f0b`) and my own `git diff` over the executed inputs | Empty |
| The driver's unit log at `3c59e828` compared with main's recorded run | The same failing test, the same assertion text, the same three skips |
| The published receipts and the run index | All match, and the `3c59e828` evidence holds no machine path |

**Not run again, with reasons.**

- C272's observer regression: C272's and C255's code is unchanged since my run in review 1, and
  the Director ran it at `3c59e828`.
- The routine driver: I compared its log instead.
- The visual validation: the deliveries are byte-identical to those validated, as my run
  confirms.

**Side effects.** My package run added one more ignored report,
`build/local-environment/run-20261129T073523459648Z.json`, to the review worktree; README.md now
documents that write. `git status` shows no tracked or untracked change. Review 1's ignored files
are still there, and I deleted nothing.

## Context I actually received

- The coordinator's message for review 2, continuing the assignment at `1de41836`, received in
  my existing context from review 1. This review is therefore not a fresh-context review.
- The same instruction files (CLAUDE.md, AGENTS.md) and the owner's private memory index that
  the application supplied in review 1. I used nothing from the memory index.

The review is not a repository-only or clean independent test.
