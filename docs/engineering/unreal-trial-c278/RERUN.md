# C278: how to run the trial again

REQ-007 and REQ-024, TASK-014 (TASK-025 completes it). These steps recreate every output of the
trial from committed scripts and inputs. Nothing of the engine, the project, its caches, its
captures or its renders is tracked by Git. Every output lies under `OntoKin-local/` beside the
clone, and [OUTPUTS.json](evidence/OUTPUTS.json) lists each one with its size, its SHA-256 and
the command that made it.

All commands run from a checkout of `work/c278-unreal-trial`, or of main once the result is
integrated, with OntoKin's prepared environment (`.venv/bin/python`). Paths in `OntoKin-local/`
are written here as location labels. Give them to the scripts as absolute paths: a relative path
resolves against the current checkout, which may be a worktree.

## What must be present

- **Unreal Engine 5.8.4**, changelist 58902052, Core Components only, in
  `OntoKin-local/tools/unreal-engine-5.8.4/UE_5.8`. Its pin is checked by the SHA-256 of
  `Engine/Binaries/Mac/UnrealEditor.app/Contents/MacOS/UnrealEditor`, recorded in
  [UNREAL-DEPENDENCY.json](evidence/UNREAL-DEPENDENCY.json) and in each run's `run.json`.
- **Xcode** with its Metal Toolchain, selected with `xcode-select` or found through
  `DEVELOPER_DIR`. The trial ran with Xcode 27.2 (27B52) and Metal Toolchain 27B47. Epic's page gives a minimum of Xcode 26.0, recommends 26.1.1 and calls 26.4 not compatible; the range 26.0 to 26.3 is derived from those statements. Without Xcode the editor stops at its Metal renderer
  (blocker B2, [BLOCKERS.md](BLOCKERS.md)).
- **The delivered inputs**, made again by OntoKin's own route:

  ```bash
  .venv/bin/python -B docs/engineering/unreal-trial-c278/scripts/host/deliver_inputs.py \
      --out OntoKin-local/c278/inputs/NAME \
      --check docs/engineering/unreal-trial-c278/evidence/INPUTS.json
  ```

  The check exits 1 if any GLB, sidecar or binding differs from the committed record.

## The project

```bash
.venv/bin/python -B docs/engineering/unreal-trial-c278/scripts/host/make_project.py \
    --out OntoKin-local/c278/project/NAME
```

The project holds no content of its own: four text files. A rerun uses a new project written by
the current command. Its listing is kept in `OntoKin-local/c278/logs/rerun-1/` (descriptor
`b3b7f47c…`, editor settings `5056e8f7…`). On its first start the editor adds a section with a
per-project token to `DefaultEngine.ini` and writes `DefaultInput.ini`.

The judged runs used an earlier project, `trial-1`. Its listing as first written is
`OntoKin-local/c278/logs/project-trial-1-listing.txt` (descriptor `b5966aad…`). Its descriptor was
rewritten in the engine's format at 17:05:31Z, before every judged case run, to the same content
as the current writer's (ENGINE-SIDE-EFFECTS.json, `project_states`). The fresh-checkout rerun on a
new project reproduced the judged tracks exactly ([FRESH-RERUN.json](evidence/FRESH-RERUN.json)).
Every engine setting the trial depends on is in those files or
is set by the case scripts, and [MAPPING.json](evidence/MAPPING.json) records how the installed
build reports it.

## Editor runs

Every editor step runs through one command form:

```bash
.venv/bin/python -B docs/engineering/unreal-trial-c278/scripts/host/run_editor.py \
    --project OntoKin-local/c278/project/NAME/C278Trial.uproject \
    --script docs/engineering/unreal-trial-c278/scripts/editor/SCRIPT.py \
    --run-dir OntoKin-local/c278/runs/RUN \
    --expect RESULT.json --allow-shutdown-crash
```

- The run directory must not exist yet. It receives the editor's output, `run.json` and the
  script's own result.
- The derived-data cache goes to `OntoKin-local/c278/ddc` through the engine's own override.
- The installed editor crashes in its teardown after it logs "LogExit: Exiting.", and then exits
  with 1. `--allow-shutdown-crash` accepts only that case, and only when the expected files
  exist. `run.json` records it either way.

| Step | Script | Result | Task |
| --- | --- | --- | --- |
| First start | `scripts/editor/probe.py` | `probe.json` | TASK-009 |
| Engine settings | `scripts/editor/settings.py` | `settings.json` | TASK-014 |
| Import of one object | `scripts/editor/import_case.py`, with `--launch exec-cmds --env C278_CASE=calibration --env C278_INPUTS=OntoKin-local/c278/inputs/NAME` | `import-measurement.json`, `identity-lookup.json`, `renders/` | TASK-015 |

Every editor run uses `--launch exec-cmds`, the default since 2026-12-01 17:36Z. With
`--launch execute-python-script` the Python plugin quits the editor by itself once the script file
has returned. A script that quits the editor itself also makes it crash in its teardown, and the
crash reporter that the crash starts shows a dialog (ENGINE-SIDE-EFFECTS.json). The runs before
17:36Z record their launch form in `run.json`.

The import is checked on the host:

```bash
.venv/bin/python -B docs/engineering/unreal-trial-c278/scripts/host/glb_parts.py \
    OntoKin-local/c278/inputs/NAME/calibration/calibration.glb --out RUN/glb-parts.json
.venv/bin/python -B docs/engineering/unreal-trial-c278/compare/compare.py import \
    RUN/import-measurement.json --inputs OntoKin-local/c278/inputs/NAME --glb-parts RUN/glb-parts.json
```

The same command with `--mirrored` is the control, and it must fail.

### The route test, the cases and the replays

| Step | Script and environment | Result | Then on the host |
| --- | --- | --- | --- |
| Route test | `scripts/editor/route_test.py`, `--env C278_MODE=kinematic` or `physics`, `--env C278_INPUTS=...` | `capture.json` | `scripts/host/route_prescription.py RUN`, then `compare/compare.py route-test RUN/capture.json RUN/prescription.json` |
| Falling box | `scripts/editor/run_case.py`, `--env C278_CASE=falling-box --env C278_INPUTS=...` | `capture.json`, `setup.json` | `scripts/host/check_timeline.py RUN/capture.json --until 0.40 --parts unreal-falling-box/drop/crate`, then `compare/compare.py falling-box RUN/capture.json --inputs ... --rows` |
| Control | the same with `--env C278_GRAVITY_M_S2=4.905`, the declaration's control gravity, given on the command line | the same | the same with `--gravity 4.905` |
| Pendulum | `scripts/editor/run_case.py`, `--env C278_CASE=pendulum` | the same | `check_timeline.py ... --until 3.0 --parts unreal-pendulum/swing/pendulum/bar`, then `compare/compare.py pendulum ... --rows` |
| Replay | `scripts/editor/replay_case.py`, `--env C278_CASE=... --env C278_CAPTURE=RUN/capture.json` | `replay.json` | `compare/compare.py replay RUN/capture.json REPLAY/replay.json` |
| Identity | | | `compare/compare.py identity CAPTURE --sidecar INPUTS/CASE/CASE.semantic.json` for each capture and replay. Without `--lookup` it checks that the tracks and the capture's tracked parts correspond one to one by element ID; it does not check which engine object carries each track |
| Diagnostic, not judged | `run_case.py` with `--env C278_DIAGNOSTIC_SUBSTEPS=N` | the same | the same as the case |

All editor steps above use `--launch exec-cmds`. A case run is valid only if its timeline check
exits 0.

### Evidence

```bash
.venv/bin/python -B docs/engineering/unreal-trial-c278/scripts/host/case_evidence.py --runs OntoKin-local/c278/runs --inputs OntoKin-local/c278/inputs/NAME
.venv/bin/python -B docs/engineering/unreal-trial-c278/scripts/host/results_evidence.py --runs OntoKin-local/c278/runs
.venv/bin/python -B docs/engineering/unreal-trial-c278/scripts/host/record_outputs.py --dir RUN --label ../OntoKin-local/c278/runs/NAME --produced-by ... --source-revision ... --kind ...
.venv/bin/python -B docs/engineering/unreal-trial-c278/scripts/host/verify_outputs.py --base DIR_HOLDING_OntoKin-local --second-copy SECOND_COPY
```

**What a rerun reproduces.** These steps were followed from a fresh detached checkout of the review
candidate, on a new project and new inputs, for both simulated cases
([FRESH-RERUN.json](evidence/FRESH-RERUN.json)). Reproduced exactly:
- the delivered inputs;
- each case's tracks, every sample's time and transform (`tracks_sha256` in FALLING-BOX.json and
  PENDULUM.json);
- the check values, including the pendulum's failing angle check;
- identity.

Different within the observed variability: the world time at which the take starts (two ticks
earlier on a project's first editor start, removed by the time mapping), the per-project token in
`DefaultEngine.ini`, and printed engine addresses in `setup.json`. The calibration import, the
route tests, the replays and the renders were not rerun from the fresh checkout.

## Where the engine writes outside OntoKin-local

The editor and the launcher also write in the user's Library and home folder. They write logs,
user settings, crash reports, the Zen server's executables and a trace-server folder, but no
trial result. [UNREAL-DEPENDENCY.json](evidence/UNREAL-DEPENDENCY.json) lists these locations
with their sizes.
