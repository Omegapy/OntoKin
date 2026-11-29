# C273 requirements audit (TASK-033)

This is the Director's audit of the scope branch at the commit that adds it. It checks each of
TRD-20261128-8B357632's 32 requirements against the evidence files themselves.

- **Not the independent review.** That review is REQ-027, which follows in TASK-034. Where a
  requirement depends on the review, on integration or on closing, the audit says so and
  leaves it open.
- **Review 1 and its fixes.** Review 1 inspected `0a0dbf49` and found four mandatory findings
  ([REVIEW.md](evidence/review-1/REVIEW.md)). Their fixes are listed in
  [RESPONSE.md](evidence/review-1/RESPONSE.md): the checking worker's `205c09c0`, merged at
  `1343526b`, and the Director's `3c59e828`. This audit was revised for that candidate.
- **Code identity.** The package's code, and everything it runs, is the code of its runs at
  `3c59e828`. The commit that adds this audit changes records only.
  [ADMISSION.json](ADMISSION.json) states the comparison over every input the package executes.

## Changed files and their requirements

`git diff --name-only 9b8a7427 HEAD` changes these paths, and only these:

| Path | Files | Requirement |
| --- | ---: | --- |
| `TRDs/trd_c253-blender-python-route-and-comparison-package_2026-11-28.md` | 1 | REQ-001: the approved TRD, unchanged bytes (SHA-256 `73957068…edd351`) |
| `docs/workflow/CURRENT.json` | 1 | REQ-001, REQ-028 |
| `docs/workflow/knowledge.json` | 1 | REQ-025: the review of `localized-repair-qualification` (TASK-005) |
| `docs/workflow/tasks/C273/` | 6 | REQ-001, REQ-005, REQ-025, REQ-026 |
| `docs/engineering/localized-repair-c273/blender_route/` | 14 | REQ-008, REQ-009, REQ-011, REQ-012: the design worker's files only |
| `docs/engineering/localized-repair-c273/checks/` | 32 | REQ-014, REQ-015, REQ-016, REQ-017: the checking worker's files only |
| `docs/engineering/localized-repair-c273/harness/` | 19 | REQ-007, REQ-013, REQ-017, REQ-018, REQ-020 to REQ-023 |
| `docs/engineering/localized-repair-c273/*.md`, `*.json` | 12 | REQ-003 to REQ-006, REQ-017, REQ-020 to REQ-024, REQ-029, REQ-031 |
| `docs/engineering/localized-repair-c273/evidence/` | the rest | REQ-007, REQ-009 to REQ-020, REQ-026, REQ-031: listed with SHA-256 in each run's RECEIPT.json |

## Preservation

`git diff --name-only 9b8a7427 HEAD` lists no file under any of these:

- C253's directory: protocol, scoring, run plan and corpus;
- C255's directory: `oracle.py`, contract and tests;
- the C210 proof (`docs/engineering/semantic-export-c210/`) and the keyed-rack fixture
  (`docs/language-design/construction-v0.1/01-keyed-rack/`);
- the directories of C256, C257, C258, C261, C265, C266, C267, C268, C270, C271 and C272,
  C272's `evidence/` included;
- C272's task record;
- `ontokin/`, `tests/`, `tools/`, `examples/` and `pyproject.toml`;
- STATUS, GOAL, AGENTS, `.agents/` and `docs/workflow/memory.json`.

## Independence of the checks and the design

- **The checks.** `checks/test_imports.py` parses every module of the checks without importing
  it, and asserts three things:
  - each module imports only the standard library and the checks' own modules;
  - nothing in `checks/` names the design's directory or branch;
  - C255 is loaded only from its pinned bytes.

  It passed at `0152fc8f` (68 tests).
- **The harness.** `harness/test_harness.py` asserts that no harness module imports the reader,
  the extension, the scoring, the design's modules, C255's oracle or the product, and that no
  harness module shares a name with a checks module. It passed (13 tests).
- **The design.** The audit parsed every module of `blender_route/`. They import only the
  standard library, Blender's `bpy` and `mathutils`, and the design's own modules. No module
  names an `.ok` file, a sidecar, an OntoKin output or the product; the only match for
  "ontokin" is the manifest's schema string in a test.
- **Built from its listed files.** The exposure manifest's check built the V1 start in an empty
  directory from its five listed files only ([EXPOSURE-MANIFEST.json](EXPOSURE-MANIFEST.json)).

## Changed files and the workers' owned paths

- **Design worker:** its commit `25b68154` changes 14 files, all under `blender_route/`.
- **Checking worker:** its commit `cdba46f2` adds 30 files, all under `checks/`. Its fixes for
  review 1, `205c09c0`, change 17 files, all under `checks/`, and add 2 of them.
- **Both:** each branch was merged into the scope branch by a merge commit (`cb0251e5`,
  `a7db3505`, `1343526b`). No commit by the Director changes `blender_route/` or `checks/`:
  `git log` on both paths lists only `25b68154`, `cdba46f2`, `205c09c0` and the merges.
- **Director:** wrote every other file.

## Requirements

| Requirement | State | Evidence and note |
| --- | --- | --- |
| REQ-001 Local mode after selection | met | [START-STATE.json](START-STATE.json); task record (`execution_mode` `local`, `recommendation_base` `a3975b0c…`, `decisions_after_base`); the startup report preceded the first change |
| REQ-002 Frozen basis keeps its bytes | met | Preservation above. `package.py` checks C253's 14 corpus files by size and SHA-256 before each run and stops on a mismatch (`corpusCheck` in RESULTS.json: 14 files, no mismatch); C272's `qualify.py` checks them again. Tolerances are C255's constants, and no component accepts one from a caller (EXTENSION-CONTRACT.md; X-controls). |
| REQ-003 OntoKin qualification as reference; reuse | met | [COVERAGE.md](COVERAGE.md): behavior map, reuse table with interfaces and limits, practices taken over. The plan traces each new component (PLAN-20261129-53596DA6, TRACEABILITY.md). |
| REQ-004 Common data contract first | met | [CONTRACT.md](CONTRACT.md): version 1 at `bf5af364`, before both workers' first commits (both descend from version 3, `5218c840`). Versions 2 and 3 are recorded with their reasons in WORKER-DESIGN.md and WORKER-CHECKS.md. Every result names contract version 3 (RESULTS.json `contractVersion`; each judgment's `contractVersion`). |
| REQ-005 Three responsibilities apart | met | The task record's two worker records name each worker and its owned paths; the Director owns the shared records. The import inspection is above. No worker held two responsibilities. [REPORT.md](REPORT.md#workers-and-exposure) states the context each worker received, without calling either isolated, and lists who prepared solutions, expected outputs or scoring. |
| REQ-006 Applicability before qualification | met | [APPLICABILITY.md](APPLICABILITY.md) at `800e9706`, before the first route build (`9bc5899e`). No required property is unsupported. |
| REQ-007 Blender with approval, identity recorded | met | The owner's approval at 2026-11-29T03:29:56Z; [BLENDER-DEPENDENCY.json](evidence/BLENDER-DEPENDENCY.json). The isolated invocation (`--factory-startup`, `--disable-autoexec`, empty user directories) is recorded in every build record. No installed directory is committed. |
| REQ-008 Ordinary editable design | met | `blender_route/` with `Rack`, `Finger` and `Blade` definitions and occurrence parameters in `assembly.py`. The import and input inspection is above. Lengths carry units, and 18 stable keys are mapped. |
| REQ-009 Frozen equivalent starting states | met | [MANIFEST.json](blender_route/MANIFEST.json) binds starts, endpoints, the candidate and the definitions. The harness stops on a mismatch (`verify_route`). Each start delivery passes the shared checks for its length ("start delivery scored against C255's start expectations" in each judgment). Starts are never compared with the other route's bytes. |
| REQ-010 Recorded animation and meaning delivered | met | The GLB generator is "Khronos glTF Blender I/O v4.3.47" (VALIDATION.json), run by `route/build.py`. The 18 keys are found once each, and the node set is judged: `NODE_COUNT` (exactly 18 nodes), `NODE_UNKEYED` and `SCENE_ROOTS` (review 1, M1). The seven times are within 1e-6 s, and `extras.assembly` is checked under REQ-016 (judgment rows). Playback without Blender is in [PLAYBACK.md](evidence/visual/PLAYBACK.md). REPORT.md states the different exporters. |
| REQ-011 V1 and V2 change only the occurrence | met | V1 and V2 judgments: closures differ only in `assembly.py` within the manifest's patch, token locality, definitions unchanged, the locality gate with 16 of 16 unrelated objects unchanged, and a fresh baseline delivery per case. |
| REQ-012 N1 refused by the route | met | N1's decision: `script_unit_validator`, and the route's own `C273-REFUSAL` line kept beside the record's form. Retained bytes equal the start's; no other accepted state is ever recorded (exchanges.jsonl). E09 shows a harness-only refusal earns no credit. |
| REQ-013 One staging and promotion rule | met | `harness/staging.py`; the accepted-state and decision records, the decision's `decided_by` naming the route's part and the harness's part; the stale-parent refusal; the protocol exercise's failed build and retry; `notApplicable` for model fields; `exchanges.jsonl` per case. The tool identity in the records is the one each run measured before its cases and found equal to BLENDER-DEPENDENCY.json (RESULTS.json `blenderIdentity`; review 1, M3). |
| REQ-014 Independent reader | met | `checks/glb_reader.py`: SHA-256 and a pointer on every field, the stated frame rule, raw and decomposed transforms. The corruption controls C01 to C18 and P01 ran on actual V1 bytes, each asserting its intended fault code; C11 to C15 present extra, removed, re-keyed and added objects (review 1, M2). P03 is the single-node sign control end to end. C256 is unchanged. |
| REQ-015 Separately reviewed extension | met | `checks/route_extension.py` with `EXTENSION-CONTRACT.md`. It performs the checks this requirement lists and takes no tolerance from a caller. X01 to X18 cover the six named rejections, and C255 is unchanged and passing (31 tests). Review 1 reported on the extension as a separate item and accepted it (item 4); the fixes for review 1 left `route_extension.py`, `extension_controls.py` and `EXTENSION-CONTRACT.md` unchanged. |
| REQ-016 Same expectations and properties | met | Per case, a 257-row per-property table with origin and derivation, 126 poses within 0.001 m and 0.001 rad, and C255's sign-invariant quaternion comparison. Box and sphere come from decoded data, and V1 and V2 locality from the gate. Contract 3.4's node set is judged: `NODE_COUNT`, `NODE_UNKEYED` and `SCENE_ROOTS` (review 1, M1, fixed in `205c09c0`), so an extra object fails as it does on the OntoKin route. Relationship meanings are producer claims cross-checked against decoded motion. Differences from C255 were recorded in EXTENSION-CONTRACT.md before the actual deliveries were judged. No property is incomplete. |
| REQ-017 Wrong outputs detected | met | [CONTROLS.md](CONTROLS.md): every kind listed (E01 to E08b), the harness-only N1 control (E09), extra and omitted objects (E15 to E17), and the positives P01 to P04, each fault control with its clean twin. Each fault control asserts its intended fault code (review 1, O3). The per-fault coverage on both routes credits only executed controls and names the open items (review 1, M2). All are labelled evaluator controls. |
| REQ-018 Rebuild from declared inputs | met | Byte identity declared in contract 3.6 before the first comparison. Each rebuild record holds a listing of the empty workspace, the invocation and the tools, and the raw bytes are retained. The OntoKin route keeps C272's byte identity, and the two routes' bytes are never compared. |
| REQ-019 Validation and one playback | met | [VALIDATION.json](evidence/visual/VALIDATION.json), [PLAYBACK.md](evidence/visual/PLAYBACK.md), [ENVIRONMENT.json](evidence/visual/ENVIRONMENT.json). The run at `3c59e828` delivered the same two GLB files byte for byte, so both results apply to it. |
| REQ-020 The comparison package | met | `harness/package.py` and [README.md](README.md). [RESULTS.json](evidence/package-run/3c59e828/RESULTS.json) holds both routes at `3c59e828` on one host, and a second run compares equal. C272's runs are cited as history. The published evidence includes both routes' delivered files, the superseded and failed runs and their receipts. C272's machinery is unchanged and its tests pass. |
| REQ-021 Admission record | met | [ADMISSION.json](ADMISSION.json) from the run at `3c59e828`. Both routes are admitted, with the Blender identity as the run measured it (M3), the scope statement, the open null bindings and RUN-PLAN.json unchanged (`f0338df8…`). `reviewedRevision` is `9e329f0b`, the commit that review 2 accepted, and the executed-input comparison from the run revision to it is empty (M4). The reviewer confirmed the records-only commit that completed it ([CONFIRMATION.md](evidence/review-1/CONFIRMATION.md)). |
| REQ-022 Remaining trial requirements | met | [REMAINING-TRIAL-REQUIREMENTS.md](REMAINING-TRIAL-REQUIREMENTS.md), derived from the files at `3c59e828`, with T13 for an author's own refusal (review 1, O6). RUN-PLAN.json and C272's report are unchanged since, so the derivation holds at the candidate. |
| REQ-023 Trial-facing material apart | met | [EXPOSURE-MANIFEST.json](EXPOSURE-MANIFEST.json): per route and case, trial files and forbidden material. The empty-directory build check. Each case's trial files hold only its own start. V2's start equals V1's endpoint by C253's design, so V1's forbidden list includes `start-075`, V2's includes `start-065`, and the endpoints and candidate are forbidden in every case. REPORT.md states the public-repository limit. |
| REQ-024 Setup effort recorded | met | [SETUP-EFFORT.md](SETUP-EFFORT.md): entries to TASK-027 with measured spans and reported worker usage; C272's estimates named as estimates. Its closing entries are added at TASK-032 and at closing. |
| REQ-025 Released memory used | partly met | Recall at the start and at four later moments, recorded in SESSION.md. `localized-repair-qualification` was reviewed in TASK-005, and no retrieval change was made. **Open:** the closeout reconciliation at TASK-037. |
| REQ-026 Checks run and classified | met | [CHECKS.json](evidence/CHECKS.json): the driver at the code-final revision `3c59e828` with the resolved temporary directory (5077 tests; the one failure and three skips equal main's recorded run at `3b723bd4` by test ID and reason, so they are its known baseline). The focused tests of every new component, and C255's and C272's tests, passed at the same revision. The selection, with the reason for each check left out, is in the record, and so is each check not run. |
| REQ-027 Independent review | met | Review 1 ([REVIEW.md](evidence/review-1/REVIEW.md)) of `0a0dbf49`: changes required, four mandatory findings. The fixes and dispositions are in [RESPONSE.md](evidence/review-1/RESPONSE.md). Review 2 ([REVIEW-2.md](evidence/review-1/REVIEW-2.md)) accepted `9e329f0b`, with no new mandatory finding. The reviewer confirmed the records-only completion commit `ac5300df` ([CONFIRMATION.md](evidence/review-1/CONFIRMATION.md)). Both reviews state the reviewer's context; review 2 is not a fresh-context review. |
| REQ-028 Integration and closing | not met yet | TASK-035 to TASK-037 |
| REQ-029 Results within their limits | met | [REPORT.md](REPORT.md#limits-that-go-with-every-result): no model, one public family, seven times, no agent verdict, a direct authoring route, nothing claimed about Blender receiving OntoKin's output, no A1, C260, product or advantage claims, producer claims. PLAYBACK.md and ADMISSION.json keep the same limits. |
| REQ-030 No trial, nothing expanded | met | The client is scripted and no model is called (RESULTS.json `client`). Nothing under `ontokin/` changed. The code serves this assembly only, with no converter or adapter between the routes. |
| REQ-031 Failures stay visible | met | [FAILED-RUN.json](evidence/package-run/failed-c75c71e4/FAILED-RUN.json), the failed launch, the superseded runs ([028e6e4e](evidence/package-run/028e6e4e/SUPERSEDED.json), [2533f581](evidence/package-run/2533f581/SUPERSEDED.json)) and the run index [RESULTS.json](evidence/package-run/RESULTS.json), named in REPORT.md beside the runs that replaced them. The defect at `c75c71e4` was in the harness, not a shared check. The defect that review 1 found in a shared check (M1) is recorded, the results it affected are marked, and both routes were judged again in full at `3c59e828`. |
| REQ-032 Effort in proportion | met | No component beyond those the TRD names was built. The driver's cost was stated to the owner before it ran (CHECKS.json). The working package, not documentation alone, meets the requirements. |
