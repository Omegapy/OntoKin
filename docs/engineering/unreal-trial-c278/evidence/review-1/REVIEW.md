# C278 review 1: independent review of the result

Written on 2026-12-01 under [ASSIGNMENT.md](ASSIGNMENT.md). This review checks the candidate
against TRD-20261130-E9091DAD revision 3 (REQ-001 to REQ-030). It is one review pass. It does not
merge, and it changes nothing but this file.

## Reviewer, candidate and context

- **Reviewer as launched:** a general-purpose subagent, started with the Agent tool by the C278
  Director's Claude Code session. It inherits that session's model. My own context names that
  model as Claude Opus 5.5 (`claude-opus-5-5`). No settings were supplied.
- **Inspected commit:** `7cf09b9eb3284cd271dda608926da9782458961b`. It is checked out on
  `work/c278-review` in `../OntoKin-worktrees/c278-review`, and that worktree was clean before
  this file was written.
  - Main is `8b489fc212c33e6d8a0849dcec6a95c0be0d44e6`, which is also the merge base.
  - `git diff --name-status 8b489fc2...HEAD` lists 75 files.
  - `945c3002..7cf09b9e` changes only CHECKS.json, PRESERVATION.json, SESSION.md and task.json.
- **TRD identity:** the file's SHA-256 is `aedbac11979e11567c666ce411d2b080a3532e81f12adacbc481e62ff61fff88`.
  That is the value in the assignment and in task.json.
- **Context actually received:**
  - The Director's brief.
  - The project instructions that the harness loads: CLAUDE.md, which imports AGENTS.md.
  - A git-status snapshot of the owner's main checkout.
  - The owner's private memory index of the project, with three entries. One of them says that
    the owner rejects disproportionate pre-merge process. That may have led me to size the
    mandatory fixes small. It did not change any verdict.
  - I had none of the authoring session's history. I wrote no file of the candidate.
- **Files read in full or in the parts cited:**
  - AGENTS.md, ROLE.md and PROTOCOL sections 4 to 7.
  - The TRD in full, and the plan as `plan` in `docs/workflow/tasks/C278/task.json`.
  - RESULTS.md, REPORT.md, REQUIREMENTS-AUDIT.md, RERUN.md, CAPTURE-ROUTE.md,
    REFERENCE-AND-TOLERANCES.md, OWNER-DECISIONS.md, BLOCKERS.md and BOUNDARY.md.
  - The evidence JSON files named below, the scripts under `compare/`, `reference/` and
    `scripts/`, and the three `examples/unreal-trial` sources (calibration and pendulum read in
    full).
  - The run outputs under `../OntoKin-local/c278/` (read only) and the second copy on the "Mac
    internal disk" (read only).
- **Scratch output:**
  - Command outputs, a reproduced delivery and a reproduced project went to a `c278-review`
    folder in the system temporary directory.
  - One file list was written by mistake into the Director's scratch folder, which is also under
    the system temporary directory. I removed it at once.
  - Nothing else was written.
- **Not done, as the assignment requires:** no Unreal editor, launcher or crash reporter was
  started, and no process was signalled.

## Commands run and their results

All commands ran in the review worktree with `.venv/bin/python -B` (CPython 3.12.13). For the
unit tests, TMPDIR was set to the resolved temporary directory. I read the full output of each
command.

| Command | Result |
| --- | --- |
| `docs/maintenance/reorganization-2026-10-17/verify_reorganization.py` | exit 0, `"status": "passed"`, `failures: []` (1668 documents, 7730 local links) |
| `tools/chat_workflow.py check` | exit 0, "Workflow structure passed (22 tasks)" |
| `tools/chat_workflow.py knowledge-summary --check` | exit 0, `passed: true`, `drift: false` |
| `-m unittest discover -s docs/engineering/unreal-trial-c278/compare` | exit 0, 22 tests OK |
| `-m unittest discover -s .../reference` | exit 0, 10 tests OK |
| `-m unittest discover -s .../scripts/editor` | exit 0, 4 tests OK |
| `scripts/host/verify_outputs.py --base <directory holding OntoKin-local> --second-copy <Mac internal disk copy>` | exit 0: 537 listed, 537 checked, 0 problems; second copy 129 checked, 0 problems |
| `checks/verify_req002_record.py` | 0 missing; control 1 True; control 2 28 of 28 |
| `scripts/host/deliver_inputs.py --out <temp> --check evidence/INPUTS.json` | exit 0, `{"reproduced": true}` |
| `scripts/host/make_project.py --out <temp>` | exit 0; the listing differs from the judged runs' project (finding M3) |
| `git diff --name-status 8b489fc2...HEAD` | 75 files, none under `ontokin/`, `tests/`, `tools/`, STATUS.md, CURRENT.json or a C277-owned path |

### Recomputations from the recorded captures

The commands are those of RERUN.md, run on the files under `../OntoKin-local/c278/runs/` with the
delivery `../OntoKin-local/c278/inputs/delivery-1`.

- **Falling box, `falling-box-final-2`:**
  - `check_timeline.py --until 0.40` exits 0: regular, 25 of 25 samples.
  - `compare.py falling-box` exits 0. Worst height error 0.03270016787 m (ratio 0.97033 of the
    bound), drift 0 and rotation 9.88e-9 rad.
  - Observed: departure from free fall at 0.4667 s, penetration 1.22 mm and final y 0.0999946 m.
  - These equal RUNS.json and FALLING-BOX.json digit for digit.
  - The error equals ½ g Δt t, the semi-implicit Euler term, which shows that the time mapping
    has no step offset.
- **Control:** the arithmetic in FALLING-BOX.json `control` holds. The captured difference
  0.40875 m equals the predicted 0.3924 m plus the stepping term 0.01635 m.
- **Pendulum, `pendulum-final-2` and `pendulum-final-3`:**
  - `check_timeline.py --until 3.0` exits 0: regular, 181 of 181 samples.
  - `compare.py pendulum` exits 1, as recorded. Separation 2.339e-5 m, axis 0, angle
    0.22828 rad, period 1.27961 s against 1.29155 s, amplitude after two periods 0.29927 rad.
    These equal RUNS.json and PENDULUM.json.
  - I also checked the reference by hand. With I_h = 0.120133 kg m², the small-angle period is
    1.2694 s, and the finite-amplitude series gives 1.2915 s at π/6.
- **Diagnostics:** `pendulum-diagnostic-substeps-4` fails (angle 0.0714 rad) and
  `pendulum-diagnostic-substeps-8` passes (0.0372 rad). These equal RESULT.json.
- **Replays:** three comparisons exit 0, each identical to its run's recorded `check-replay.json`:
  - `replay-pendulum-final-2` against `pendulum-final-2`: 189 samples, 1.03e-7 m and 3.41e-7 rad;
  - `replay-falling-box-final-3` against `falling-box-final-3`: 64 samples, 2.08e-7 m and
    1.91e-7 rad;
  - `replay-falling-box-final-1b` against `falling-box-final-1`: the same values.
- **Identity:**
  - `compare.py identity` passes on all seven judged captures and all six replays, and the
    results equal IDENTITY.json.
  - I also checked exchange independently. In all 13 files, each track's engine object
    (`..._node_N`) is the GLB node of its own part, and no engine object carries two keys.
- **Repeatability:** the samples of the three captures of each case are identical. My hashes of
  the tracks begin `bec80c4b…` and `f332d546…`, equal to the recorded `tracks_sha256`.
- **Calibration import, `import-calibration-5`:**
  - `glb_parts.py` gives the recorded `glb-parts.json`.
  - `compare.py import` exits 0. Every part passes: position error 0, rotation error at most
    9.4e-11 rad, size error at most 1.9e-8 m, vertex error at most 3.7e-9 m, and no material
    difference.
  - `--mirrored` exits 1, with position errors of 0.70, 0.81 and 0.79 m.
  - The measurements of imports 4, 5 and 6 are byte-identical, and all three have the same
    script SHA-256 (`72040d1a…`).
- **Physical reconstruction per run:** each judged run's own `setup.json` reports the same
  values. The crate is 1.99999988 kg, (170.83, 216.67, 254.17) kg cm², with one box of
  30 × 25 × 20 cm. The bar is 0.99999994 kg, (301.33, 301.33, 2.667) kg cm². Gravity is
  -981 cm/s². The hinge pos2 is the same in all three runs.
  - These equal my own conversion of the declarations: the uniform-box inertia with its axes
    permuted (x, z, y), times 1e4.

### Images viewed

- **Calibration, `import-calibration-4/renders`:** I viewed the three-quarter lit view, the front
  lit and unlit views, and the top unlit view (pass 2).
  - They show the red rig box, the green column and the blue arm, in the source's colours and
    arrangement, with non-trivial orientations, as IMPORT.json says.
  - In the front lit view, the face shown black is the green column's (and the arm's end), not
    the rig's, as IMPORT.json says (O1).
  - Lit passes 1 and 2 are byte-identical. The unlit passes differ in bytes; I did not decode
    them to check that their pixels are identical.
- **Falling box, `render-falling-box-final-1/renders`:** I viewed t = 0.00 side lit, 0.40 side
  unlit, 0.50 three-quarter lit, 0.70 three-quarter unlit and 1.00 side lit.
  - At t = 0 the crate is high above the floor. At 0.40 s it is just above the floor. At 0.50 s
    and 0.70 s it is on the floor, lifted and tilted by the bounce that the capture records. At
    1.00 s it rests on the floor.
  - This agrees with RENDERS.json and with the capture.
- **Pendulum, `render-pendulum-final-1/renders`:** I viewed t = 0.00, 0.64, 1.28 and 2.56 in the
  side views.
  - The bar hangs from the anchor at about 31° at t = 0 and has swung to the other side at
    0.64 s.
  - The angles I measured from the images, about 27° at 0.64 s, 23° at 1.28 s and 18° at 2.56 s,
    show the loss of amplitude that the captures record (0.299 rad after two periods).

### Boundary document

I checked BOUNDARY.md against the evidence.

- It claims a feasibility trial on one host and one build, says that it is not destination
  support, and keeps UEFN, Verse and other engines outside.
- Each row cites an evidence file, and what was not tested is named.
- Its statements hold against the records and the outputs, with these exceptions:
  - The label rule is wider than what was observed (O11).
  - "Physics and collision off" during replay holds only in the editor world (O7).
  - The 26.0 to 26.3 Xcode range is derived, not stated by Epic (O3).
  - Its Limits do not say that a collision proxy different from the visual mesh was not tested
    (O4).
- The link added to UNREAL-INTEROP.md (one line and a blank line) and the index row in
  docs/README.md are the only changes outside the owned paths.
- `DECISION.md` differs from `95892ba5` only by the link permitted under REQ-002.

### Audit rows opened

I opened the evidence behind every row that the audit's "Not met" section lists as answered
after the first draft.

- **REQ-011, SOLVER-SETTINGS.json:** holds. The run is `solver-settings-2`, and the values are
  as cited.
- **REQ-021, `import-calibration-5` and `6`:** holds. The script is the same and the measurements
  are identical. Imports 5 and 6 ran about 50 minutes after the case runs (O10).
- **REQ-022, `calibration_import` per run:** holds.
- **REQ-024, scene images:** holds (viewed).
- **REQ-024, installation size and run times in REPORT.md:** holds. I compared eight `run.json`
  files with the table.
- **REQ-029, limits:** holds.
- **REQ-030, the failed replay and the Xcode download in REPORT.md:** REPORT.md's text holds.
  The cited `REPLAY.json` `failed_runs` does not exist (M2).

I also opened a sample of other rows.

- **REQ-005:** `engine.reported_version`, `reported_build`, `installed_location`,
  `installed_at`, `installed_size`, `editor_executable.sha256` and `build_version_file` hold.
  Every judged `run.json` has the same editor SHA-256.
- **REQ-004:** HOST-INSPECTION.json has `made_before_download: true`, observed at 02:52:39Z.
- **REQ-009:** `engine.embedded_python` (3.11.8) and the `doctor` notes of both first starts are
  as cited.
- **REQ-010:** `binding_checks` hold, `later_reproduction_checks` hold, and my reproduction above
  agrees.
- **REQ-012:**
  - REFERENCE-AND-TOLERANCES.md was committed in `4972db7d` at 03:08:50Z and changed once, in
    `9ecfa971` at 16:45:51Z, before the first route test at 16:47:53Z, by its dated entry only.
  - The declarations and `references.py` have not changed since `4972db7d`.
- **REQ-016:** COLLISION.json holds. It shows that the box is fitted to the mesh (O4).
- **REQ-017:** INPUTS.json `glb_animation.any_varying` is false for all three GLBs, so every
  channel is constant.
- **REQ-020:** IDENTITY-LOOKUP.json holds.
- **REQ-023 and REQ-030 (the links):** the diffs hold.
- **REQ-015 line 2:** does not hold as written (M1).

### Privacy

- I searched the 75 changed files for:
  - home-directory paths;
  - the macOS account name;
  - e-mail addresses;
  - exchange codes and Epic account or user identifiers;
  - tokens and passwords;
  - 32-hex identifiers.
- I found none. The only 32-hex string is the launcher image's MD5 ETag in
  UNREAL-DEPENDENCY.json.
- The only absolute paths are system locations (`/Applications/Xcode.app`,
  `/Library/Developer/CommandLineTools`, `/System/Library/AssetsV2/...`).
- The run outputs outside Git do hold home-directory paths in the editor logs. They are not
  committed.

## Verdict per requirement

"Pending integration" marks lines that only TASK-030 to TASK-032 can show. It is not a failure.

| REQ | Verdict | Evidence opened | Findings |
| --- | --- | --- | --- |
| 001 | accepted | task.json `execution_mode`, `sources`; review 0's REVIEW-3.md; the startup reply itself is not in the repository, as review 0 noted | |
| 002 | accepted | `git diff 95892ba5 HEAD` on DECISION.md (link only); `verify_req002_record.py` (0 missing) | |
| 003 | accepted; line 2 pending integration | task.json `ownership`, `sources.sibling`; the 75-file diff touches no C277-owned path | |
| 004 | accepted | HOST-INSPECTION.json (made before the download; comparison); UNREAL-DEPENDENCY.json component sizes | |
| 005 | accepted | UNREAL-DEPENDENCY.json `engine.*`; every judged run.json's editor SHA-256 | |
| 006 | accepted | BLOCKERS.md B1, B2; OWNER-DECISIONS.md; the click by the C277 Director at the owner's "Accept" and Xcode 27.2 are recorded departures | |
| 007 | accepted with findings; line 5 pending integration | RERUN.md; project/trial-1 on disk; `make_project.py` output | M3, O12 |
| 008 | accepted | task.json `time_tallies` | |
| 009 | accepted | UNREAL-DEPENDENCY.json `embedded_python`, `doctor`; task.json TASK-014 (not re-run: needs the editor) | |
| 010 | accepted | INPUTS.json; my `deliver_inputs.py --check` (reproduced); IMPORT.json `inputs.checked_in_editor`; recomputed vertex errors | |
| 011 | accepted with findings | declarations; MAPPING.json; SOLVER-SETTINGS.json; run_case.py | O4, O9 |
| 012 | accepted | git history of REFERENCE-AND-TOLERANCES.md, the declarations and references.py | |
| 013 | accepted | recomputed import check and mirror control; IMPORT.json; renders viewed | O1 |
| 014 | accepted with findings | recomputed `falling-box-final-2`; each run's setup.json; COLLISION.json | O5 |
| 015 | accepted with findings | recomputed pendulum checks; PENDULUM.json `engine_report.constraint_frames`; RUNS.json | **M1** |
| 016 | accepted with findings | COLLISION.json; run_case.py, `c278_scene.box_collision` | O4 |
| 017 | accepted | INPUTS.json `glb_animation`; FALLING-BOX.json `control` (arithmetic checked); COLLISION.json `body_at_W0` | |
| 018 | accepted with findings | CAPTURE-ROUTE.md and .json; RUNS.json `route_tests`; run logs | M3 |
| 019 | accepted with findings | three replays recomputed; replay_case.py; replay-setup.json | **M2**, O7 |
| 020 | accepted with findings | identity recomputed on 13 files plus my independent node check; IDENTITY-LOOKUP.json | O6 |
| 021 | accepted with findings | RUNS.json; three captures per case compared; imports 4 to 6 compared | **M1**, O10 |
| 022 | accepted with findings; line 5 pending integration | RESULTS.md "Outcome"; RESULT.json `go_no_go`; OWNER-DECISIONS.md (17:44:56Z) | **M1**, M3, M4 |
| 023 | accepted with findings | BOUNDARY.md against the evidence; the two link diffs; the verifier passes | O3, O4, O7, O11 |
| 024 | accepted with findings | OUTPUTS.json and `verify_outputs.py`; second copy (129 files, 15 captures and replays); renders; REPORT.md times | **M3**, **M4**, O8 |
| 025 | accepted; line 3 pending integration | declarations; UNREAL-DEPENDENCY.json (Core Components only); BOUNDARY.md Limits | |
| 026 | accepted | all required checks re-run on `7cf09b9e` (table above); CHECKS.json; no product path changed | |
| 027 | pending: this review is its first step; mandatory findings must be resolved and re-reviewed | this record | |
| 028 | pending integration | INTEGRATION.json (`result` pending) | |
| 029 | accepted with findings | REPORT.md and RESULTS.md "Limits"; a search of the result documents for support, accuracy, determinism and reproducibility | O2, O3 |
| 030 | accepted with findings | REPORT.md "Failures and blockers"; ENGINE-SIDE-EFFECTS.json; REPLAY.json; run logs | **M2**, **M3**, O1 |

**The stage 5 no-go is the stated outcome.**

- It is stated in RESULTS.md, REPORT.md, RESULT.json, the audit's "Not met" section and the
  docs/README.md row.
- It is not softened. The tolerance is unchanged, and the 8-substep pass is labelled a single
  diagnostic run that is not judged.
- No text claims destination support, general engine accuracy, a wheel, axle or car, or
  coverage beyond the three objects and three runs.

## Findings

### Mandatory

**M1. The five-results table departs from TRD D10 and REQ-015.**

- **Files:**
  - RESULTS.md: the table and "Classification";
  - evidence/RUNS.json: `meaning`, `rows[].results`, `passed_in_all_three`;
  - evidence/RESULT.json: `passed_in_all_three`, `go_no_go.stage_5.basis`;
  - scripts/host/results_evidence.py, which generates them;
  - task.json: the TASK-022 `verification_result`;
  - REQUIREMENTS-AUDIT.md: rows REQ-015 line 2, REQ-021 line 2 and REQ-022 line 3.
- **What is wrong:**
  - REQ-015 line 2 makes the engine's report of the constraint frames and axis "the result for
    physical reconstruction in this case". D10 counts the motion checks of REQ-014 and REQ-015
    under capture.
  - The records count the pendulum's angle failure under physical reconstruction, and report
    the pendulum's capture as "pass" in all three runs. Under the TRD, the pendulum's
    reconstruction passes and its capture fails.
  - The audit marks both lines "met" and lists no departure. Its REQ-015 row says "No record
    names this difference", while RUNS.json `classification_note` and RESULTS.md do name it.
- **Fix:** tabulate the five results as D10 defines them: pendulum reconstruction pass and
  capture fail in all three runs; the falling box is unchanged. Regenerate RUNS.json and
  RESULT.json, keep the route's timeline validity as a note, and correct the three audit rows.
  If the Director prefers the present classification, record it instead as a departure from the
  TRD that the owner decides. The stage 5 outcome is the same either way.

**M2. REPLAY.json has no `failed_runs`, although four records cite it.**

- **Files:**
  - evidence/REPLAY.json, cited at REPORT.md "Failures and blockers, all kept";
  - REQUIREMENTS-AUDIT.md: the REQ-030 rows 1 and 2, and the REQ-030 row of the answered lines;
  - task.json: the TASK-028 `verification_result`.
- **What is wrong:**
  - REPLAY.json was committed once, in `fb1f1f38`, and has never held that field.
  - The failed first replay `replay-falling-box-final-1` appears in no evidence record except
    as files in OUTPUTS.json and as an example in PRESERVATION.json.
  - The audit's statement that "each row says only what the file says" therefore does not hold
    for these rows.
- **Fix:** either correct the citations, or add `failed_runs` to REPLAY.json. The added field
  would give:
  - the run, its times and exit code;
  - its outcome: failed before playing, because `LevelSequenceActor.get_sequence_player` is not
    exposed to Python;
  - the rerun `replay-falling-box-final-1b` with its reason;
  - the log's location label.

**M3. The project state of the judged runs is recorded wrongly.**

Observed, read only, in `../OntoKin-local/c278/project/trial-1`:

- **`C278Trial.uproject`:**
  - Its SHA-256 is now `dd2145da…`, last written at 17:05:31Z. That is inside `pendulum-run-3`
    (17:05:13Z to 17:05:36Z), the last run whose log contains "Project C278Trial requires
    update".
  - It now carries the `SupportedTargetPlatforms` lists, and it is byte-identical to the
    owner-view copy that the owner updated at 17:00:56Z.
  - No log from `pendulum-run-4` on contains that line. That includes every judged case run,
    replay, route test 3, import 5 and 6 and both renders.
- **`Config/DefaultEngine.ini` (`76f79469…`) and `Config/DefaultInput.ini`:** the engine wrote
  them during `settings-1`, at 16:27:59Z and 16:28:01Z. It added an Android file-server section
  and an input file.

What the records say instead:

- ENGINE-SIDE-EFFECTS.json `project_out_of_date.accepted_by_any_run` reads "no run of this scope
  accepted the update; project/trial-1's .uproject still hashes to b5966aad…". Its `judged_runs`
  says the prompt "was pending in the unattended editor".
- RESULTS.md, "Engine findings", says "No run accepted the update".
- RERUN.md, "The project", gives the four-file listing of the project as first written
  (`b5966aad…`, `be4e6b6e…`). It adds that a second project "gave an identical listing".
- That listing is neither the state the judged runs used nor what the candidate's
  `make_project.py` writes now: `b3b7f47c…`, and `5056e8f7…` for DefaultEditorSettings.ini.
  Commits `efe02b86` and `aada5b44` changed the writer after the judged runs.

Consequences:

- What wrote the descriptor at 17:05:31Z is unknown. Possibly the update prompt was answered on
  the screen during an unattended run.
- REQ-030 asks that such an unknown outcome be kept, and REQ-018 asks that no person acts during
  a run.
- I found no effect on the results: the crate track of `falling-box-run-2`, run at 17:01Z before
  the rewrite, equals that of `falling-box-final-1` sample for sample.

**Fix:**

- Record the three project states, each with its hashes and times.
- Name the cause of the 17:05:31Z write as unknown.
- Correct ENGINE-SIDE-EFFECTS.json and RESULTS.md.
- In RERUN.md, say which project a rerun should use: the judged runs' state, or the current
  writer's.
- Mark exact reproduction of the tracks with the current writer as an expectation that has not
  been observed.
- Note that `import-calibration-4` ran with the old descriptor and imports 5 and 6 with the new
  one, with identical measurements.

**M4. The rerun from a fresh checkout was left to this review, which may not start an editor.**

- **Files:**
  - task.json: TASK-025, marked done, whose `verification_result` reads "A rerun from a clean
    detached worktree is left to review 1";
  - REQUIREMENTS-AUDIT.md: REQ-024 line 4, `pending: review`.
- **What this review did:** only the host-side steps. `deliver_inputs.py --check` reproduced
  every input. `make_project.py` wrote a project that differs from the judged runs' project
  (M3). No editor step was run.
- **What is wrong:** TASK-025's third verification step is therefore unexecuted, but the task is
  recorded as done.
- **Fix:** either record that step as not executed, with its reason, or have it executed in a
  run that the owner accepts. Then set REQ-024 line 4 to what is shown: the steps are
  documented, the host-side steps reproduce, and the editor rerun was not executed.

### Optional

- **O1. Small corrections of fact.**
  - RESULTS.md "Engine findings" says that 23 crash reports name this session.
    ENGINE-SIDE-EFFECTS.json, which was corrected after 18:17Z, and REPORT.md both say 21.
  - RESULTS.md gives the period error as "0.94 %". |1.29155 − 1.27961| / 1.29155 is 0.92 %.
  - IMPORT.json `renders.inspection` names the rig's face as black in the lit front view. In the
    image it is the column's face.
- **O2. "not a fault of the route or of the setup" (RESULTS.md, "Outcome") goes further than the
  evidence.** The setup left the constraint's projection and mass conditioning and the solver
  iterations (8, 2 and 1) at their defaults, and their part in the energy loss was not
  isolated. The diagnostics show that the loss depends on the step. Qualify the sentence as an
  inference.
- **O3. "Epic states a range of 26.0 to 26.3" is derived, not stated** (RESULTS.md, RERUN.md,
  BOUNDARY.md, and "not Epic-supported" in BOUNDARY). Epic's page gives a minimum of 26.0,
  recommends 26.1.1, says 26.4 is not compatible, and says nothing of 27.x. Mark the range as
  derived from those statements.
- **O4. The collision proxy is fitted to the visual mesh.**
  - `c278_scene.box_collision` uses `add_simple_collisions(BOX)`. `run_case.py` then compares
    only the proxy's size with the declaration; the declared centre is recorded but not
    compared.
  - Because every mesh here equals its proxy, a declared proxy that differs from the visual mesh
    was never tested. Stage 5's wheels will need exactly that.
  - Say so in BOUNDARY.md "Limits" and in MAPPING. Compare the centre too.
- **O5. The falling box's "state of rest" rests on missing keys.**
  - FALLING-BOX.json `max_speed_last_0.5_s_m_per_s` (0.71 m/s) is taken over the last 0.5 s
    before the last key, 0.53 to 1.03 s, during the bounce. It is not the run's last 0.5 s.
  - "Comes to rest" (RESULTS.md) actually rests on the absence of keys after 1.033 s of a 2.0 s
    run.
  - State that basis, and compute or rename the field.
- **O6. The identity checks of captures and replays run without `--lookup`** (RERUN.md, and the
  `check-identity.json` files). Their `exchanged` and `engine_objects_with_two_keys` fields are
  therefore empty by construction, and the expected set is the capture's own `tracked` list.
  My node-index check found no exchange. Either pass a per-run lookup, or say what the check
  covers.
- **O7. Collision is not off in the simulation world during replays.** CAPTURE-ROUTE.md, REPLAY.json
  `route` and BOUNDARY.md say "physics and collision off". `replay-setup.json`
  `physics_during_replay` reports `QUERY_AND_PHYSICS` for the simulation-world copies; only
  physics is off there.
- **O8. `verify_outputs.py` does not detect a missing second copy.** It counts only the copies
  that exist. A missing file is not a problem to it, although 129 of 129 are present today.
  Make a missing copy a problem.
- **O9. The control gravity comes from the command line.** `run_case.py` reads it from
  `C278_GRAVITY_M_S2`, not from the declaration's "control gravity". The values are equal.
  Read it from the declaration, or check that the two are equal.
- **O10. The "pairing" of imports 5 and 6 with the case runs is nominal.** In RESULTS.md and
  RUNS.json `calibration_import`, imports 5 and 6 ran at 18:06Z to 18:09Z, after the case runs
  and the replays, from a later commit (same script). Say so, so that the runs are not read as
  three sequential chains.
- **O11. BOUNDARY.md's label rule is wider than what was observed.** It says that every
  character other than a letter, a digit or `_` becomes `_`. Only `.` occurred, and the general
  rule is the trial script's assumption (`interchange_label`).
- **O12. Two final sizes are missing (REQ-007).** The project folder and the DDC are sized only
  at the first starts, or as the as-written listing. Record their sizes at TASK-031.

## What I could not check

- **Anything that needs the editor:**
  - a rerun of any editor step, including the fresh-checkout rerun;
  - the editor interpreter's package list;
  - behaviour in Play In Editor.
  The engine's behaviour is judged here only from the recorded runs.
- **The owner's words.** They are quoted from the C277 Director's session transcript, which I
  cannot read. That covers the "Accept" at 14:56:06Z, the Xcode answers and the "ok" at
  17:44:56Z.
- **The 17:05:31Z write.** Who or what rewrote `trial-1/C278Trial.uproject` (M3).
- **The engine's shipped glTF source**, read by the scope for the conversion (IMPORT.json
  `conversion_from_shipped_source`). It lies in the engine installation, outside my allowed
  reads.
- **The crash-report count of 25 and 21.** It is in the user's Library, outside my allowed reads.
- **The installation size.** I did not recompute it (43.5 GB).
- **Epic's requirements page.** I did not reread it, so the HOST-INSPECTION comparison is taken
  as recorded.
- **The unlit render passes.** I checked them only as byte-different, not decoded as
  pixel-identical.
- **The plan file itself.** It is untracked in the owner's main checkout. I read the plan as
  `task.json` `plan`.

## Overall verdict

**Accepted with mandatory fixes: M1 to M4.**

- The measurements reproduce exactly from the retained captures: the falling box, the pendulum
  and its failure, the diagnostics, the replays, the identities, the repeatability and the
  calibration import.
- The stage 5 no-go is stated plainly as the outcome. Failures are kept, and no claim reaches
  beyond the runs.
- The four mandatory findings are corrections of records. None changes a measured value or the
  go and no-go:
  - the five-results classification (M1);
  - a citation of a field that does not exist (M2);
  - a false statement about the judged runs' project, and an unknown outcome not recorded (M3);
  - a rerun that is recorded as done but was not executed (M4).
- The changed records need a second look after the fixes.
