# C278 review 1, round 2: re-review of the fixes

Written on 2026-12-01 by the same reviewer as [REVIEW.md](REVIEW.md): a general-purpose subagent
started with the Agent tool by the C278 Director's Claude Code session, inheriting its model, which
my context names as Claude Opus 5.5 (`claude-opus-5-5`). This round re-reviews the fixes to
findings M1 to M4 and the optional findings taken, as [RESPONSE.md](RESPONSE.md) describes them.

## Candidate and context

- **Inspected commit:** `6ef82958d3bb310bcfc0f77a23b81be6139f18db` on `work/c278-review`. The
  worktree was clean before this file was written.
  - `39b8cd51` carries the fixes.
  - `6ef82958` changes only CHECKS.json, PRESERVATION.json, SESSION.md and task.json.
  - `git diff --name-status 8b489fc2...HEAD` lists 78 files: the 75 of round 1, plus
    FRESH-RERUN.json, RESPONSE.md and REVIEW.md.
  - REVIEW.md is committed unchanged (SHA-256 `0b7949d1…`).
- **Context:**
  - The coordinator's round-2 message and RESPONSE.md.
  - The diffs `7cf09b9e..6ef82958` of every changed file.
  - The run outputs under `../OntoKin-local/c278/`, the second copy on the "Mac internal disk" and
    the rerun worktree `../OntoKin-worktrees/c278-rerun`, all read only.
  - My round-1 context, as REVIEW.md states it.
- **Scratch output** went only to a `c278-review2` folder in the system temporary directory. It
  held:
  - a regenerated copy of the scope folder;
  - a reproduced delivery;
  - a damaged copy of the second copy, for the O8 control (removed).
- No editor, launcher or crash reporter was started, and no process was signalled.

## Checks rerun on `6ef82958`

| Command | Result |
| --- | --- |
| `verify_reorganization.py` | exit 0, `passed`, `failures: []` (1670 documents, 7744 local links) |
| `tools/chat_workflow.py check` | exit 0, "Workflow structure passed (22 tasks)" |
| `knowledge-summary --check` | passed, drift false |
| unit tests: `compare`, `reference`, `scripts/editor` | exit 0 each; 22, 10 and 4 tests OK |
| `checks/verify_req002_record.py` | 0 missing; controls True and 28 of 28 |
| `deliver_inputs.py --out <temp> --check evidence/INPUTS.json` | exit 0, reproduced |
| `verify_outputs.py` against the base and the "Mac internal disk" copy | exit 0: 571 listed, 571 checked, 0 problems; second copy 129 checked, 0 problems |
| the product-path diff (`ontokin`, `tests`, `tools`, `pyproject.toml`, STATUS, CURRENT) against `8b489fc2` | empty |
| audit verdict counts | 104 met, 9 met with a recorded departure, 0 not met, 7 pending integration, 6 pending review: 126 rows, as the audit's table states |

## The mandatory findings

### M1: closed

- **Regeneration:** `scripts/host/results_evidence.py` was run from a temporary copy of the scope
  folder, because it writes into its own `evidence/`, with `--runs` on the real run outputs. Its
  output REPLAY.json, IDENTITY.json and RUNS.json are byte-identical to the committed ones.
- **Setup checks recomputed independently:**
  - Inputs: each judged run's `setup.json` (`simulation_report_at_W0`, `world_gravity_simulation`)
    and the committed declarations.
  - Mass agrees within a relative 6.0e-8.
  - Inertia, with axes (x, z, y) and kg m² to kg cm², agrees within 3.0e-8 for the crate and
    1.4e-7 for the bar.
  - Damping is 0, and gravity is -981 cm/s².
  - All six runs pass, matching `rows[].setup_check`.
  - Each declaration has exactly one `mass` entry for the simulated part, so the generator's
    prefix match is unambiguous.
- **The table now follows D10:**
  - Falling box: all five results pass.
  - Pendulum: reconstruction passes (setup, one box per body, constraint frames) and capture fails
    (timeline regular, motion check failed).
  - RUNS.json `passed_in_all_three` and RESULT.json `passed_in_all_three` and `stage_5.basis`
    agree with this.
  - RESULTS.md's table and "Classification", REPORT.md "Limits", the TASK-022 record and the audit
    rows for REQ-015 line 2, REQ-021 line 2 and REQ-022 line 3 say the same, and name the earlier
    classification.
- **Outcome:** the stage 5 no-go is unchanged.

### M2: closed

- REPLAY.json now has `failed_runs` for `replay-falling-box-final-1`, and it agrees with the run:
  - The times (17:22:14Z to 17:22:31Z), exit 0, `succeeded: false` and script `849a01d2…` match
    its `run.json`.
  - The outcome matches its `replay-log.json` and editor log: `AttributeError:
    'LevelSequenceActor' object has no attribute 'get_sequence_player'`.
  - The named rerun `replay-falling-box-final-1b` used script `e623a966…`, as did all six judged
    replays.
- `git diff a2fc0d45 d3c7d4a6` confirms the stated reason: the commit changes only how the script
  obtains the player.
- The citing rows now say that the field was added after review 1.

### M3: closed

- **ENGINE-SIDE-EFFECTS.json `project_out_of_date`** now says what I observed:
  - the descriptor rewritten at 17:05:31Z during `pendulum-run-3`;
  - an unknown cause;
  - `dd2145da…`, byte-identical to the owner-view copy;
  - the earlier wrong statements named as wrong.
  - Its `project_states` lists the descriptor as written (`b5966aad…` and the other three
    hashes), the engine's two writes at 16:27:59Z and 16:28:01Z, and the rewrite.
  - These match the files on disk.
  - Its `judged_runs` matches my log search: `route-kinematic-judged-1` and `import-calibration-4`
    were the only runs used for results that logged the prompt (on the old descriptor). No run
    from `pendulum-run-4` on logs it.
- **The engine's first-start writes:** the record says the engine writes the same two config files
  on the first start of every project. On disk, `trial-2`, `trial-3` and `rerun-1` each have
  `DefaultInput.ini` `e1b7a60e…` and a project-specific `DefaultEngine.ini`, as stated. The
  committed records give no token value.
- **The other records:** RESULTS.md "Engine findings", REPORT.md, RERUN.md "The project", and the
  audit rows for REQ-007 line 4 and REQ-018 line 1 (now "met with a recorded departure") are
  corrected. Departure 12 is added.

### M4: closed

The rerun from a fresh checkout was executed, and its outputs agree with FRESH-RERUN.json.

- **The checkout:** `../OntoKin-worktrees/c278-rerun` is detached at `7cf09b9e` and clean. Both
  runs' `run.json` commands name that worktree and `project/rerun-1`. Between `7cf09b9e` and the
  candidate, no editor-side script, `make_project.py`, `run_editor.py` or `deliver_inputs.py`
  changed.
- **The inputs:** every GLB and sidecar in `inputs/rerun-1` is byte-identical to `delivery-1`.
- **The project:** it has the current writer's descriptor (`b3b7f47c…`).
- **The runs:**
  - `rerun-falling-box-1` and `rerun-pendulum-1` exit 0 and succeeded, with the pinned editor
    SHA-256, launched with `exec-cmds`, and with substepping off.
  - Their logs have no "requires update" line and no "Ensure condition failed", and each logs
    "LogExit: Exiting".
- **Recomputed:**
  - Both timelines are regular.
  - The falling box passes, with the same worst values as the judged runs (0.03270016787 m, ratio
    0.97033).
  - The pendulum fails with the same values (angle 0.22828 rad, period 1.27961 s, amplitude
    0.29927 rad).
  - Identity passes, and each track is on its own GLB node.
- **Tracks:** the samples of both rerun captures are identical to the judged captures'. My tracks
  hashes begin `bec80c4b…` and `f332d546…`, equal to the judged `tracks_sha256`.
- **What differs:** the falling-box rerun started its take two ticks earlier in world time
  (W_0 0.1333 s against 0.1667 s). The time mapping removes this, as RERUN.md and FRESH-RERUN.json
  say.
- **The records:** TASK-025 and the audit row for REQ-024 line 4 now cite this record, and say
  what was not rerun (calibration import, route tests, replays, renders).

## The optional findings taken

- **O1: taken. My round-1 remark on the image was partly wrong.**
  - Compared with the unlit front view, the lit front view of `calibration-front-lit-pass-1.png`
    shows the rig's front face black as well (it merges with the black background), besides the
    column's right face and the arm's end.
  - IMPORT.json now names all three, which is correct.
  - The crash-report count (21 of 25) and the 0.92 % are corrected in RESULTS.md.
- **O2:** taken. RESULTS.md marks the cause of the loss as an inference.
- **O3:** taken in RESULTS.md, RESULT.json, RERUN.md, BOUNDARY.md and REPORT.md. N1 lists a stale
  quote in the audit.
- **O4:** taken in part. The limit is stated in BOUNDARY.md, RESULTS.md and REPORT.md. The proxy's
  centre is still not compared, and the response records that.
- **O5:** taken. The basis of rest is stated, and the field's span is explained.
- **O6:** taken. RERUN.md says what the identity check covers without `--lookup`.
- **O7:** taken in CAPTURE-ROUTE.md, BOUNDARY.md, RESULTS.md and REPLAY.json `route`. N1 lists a
  script docstring that still says otherwise.
- **O8:** taken and checked by a control. I built a temporary copy of the second copy, removed
  `pendulum-final-2/capture.json` and altered one byte of `replay-pendulum-final-3/replay.json`.
  `verify_outputs.py` then exits 1, and reports the first as "missing from the second copy" and the
  second as "changed". On the real copy it exits 0. The copy's run list is in OUTPUTS.json
  `second_copy.runs`.
- **O9:** taken as a note in RERUN.md.
- **O10:** taken in RESULTS.md.
- **O11:** taken in BOUNDARY.md.
- **O12:** deferred to TASK-031, which is acceptable: it belongs to the disposition of the
  worktree and project.

## New findings

Both are optional. Neither is mandatory.

- **N1. Stale strings that the fixes missed.**
  - REQUIREMENTS-AUDIT.md, REQ-029 line 3, still quotes "Epic states a range of 26.0 to 26.3" as
    the text of RESULTS.md and BOUNDARY.md, which now say the range is derived.
  - task.json TASK-019 `verification_result` still gives "0.94 %".
  - task.json TASK-020 still says "physics and collision off on every part".
  - task.json TASK-028 still gives the audit's earlier counts (105, 7, 7, 7) without saying that
    the audit has since been revised (104, 9, 7, 6).
  - The docstring of `scripts/editor/render_case.py` still says "physics and collision off".
  - Fix: update these, or mark them as the state before review 1.
- **N2. One sentence of RESULTS.md "Outcome" can be misread.** It says "The capture route, the
  replay and the falling box pass in all three runs". Under D10 the pendulum's capture result now
  fails, so "the capture route test" would say exactly what passed.

## Overall verdict

**Accepted for integration.**

- M1 to M4 are closed, each checked against the run outputs rather than against the response.
- The fresh-checkout rerun reproduces the judged tracks exactly, including the pendulum's failing
  check.
- The stage 5 no-go stays the stated outcome.
- The two new findings are optional.
- Still pending integration (TASK-030 to TASK-032): the lines of REQ-003, REQ-007, REQ-022,
  REQ-025 and REQ-028 that REVIEW.md lists, and REQ-027's closure on this record.
