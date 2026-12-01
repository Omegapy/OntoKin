# C278 report: Stage 1U, Unreal Engine 5.8.4 feasibility trial

TASK-026, written 2026-12-01. Scope C278, plan PLAN-20261201-74587994 revision 3, requirements
TRD-20261130-E9091DAD. This report says what the scope did, what it found, what failed and where it
stops. The numbers and their evidence are in [RESULTS.md](RESULTS.md); each run's files are listed in
[OUTPUTS.json](evidence/OUTPUTS.json).

## Result

- **Stage 3 (import and boundary): go.**
  - A dimensioned, asymmetric object imports into the Unreal Engine 5.8.4 editor through Interchange
    under the declared conversion, in three judged imports with identical measurements. The engine's
    shipped source states the same conversion.
  - The mirror control fails as it should.
  - Every part keeps its identity through import, simulation, capture and replay, in every run.
- **Stage 5 (physics, capture and replay): no-go at the declared settings.**
  - The recording route, the replay and the falling box pass in all three runs.
  - The pendulum fails its angle check in all three identical runs. The engine's hinge holds its
    geometry exactly but loses about 43 % of its amplitude in two periods, at a 1/60 s step without
    substeps.
  - Two diagnostic runs, which are not judged, show that the loss depends on the step: 4 substeps
    still fail and 8 pass.
  - The owner closed the trial with this no-go and did not adopt a revised setting (2026-12-01 at
    17:44:56Z, [OWNER-DECISIONS.md](OWNER-DECISIONS.md)).

## What was done

| Phase | What | Where |
| --- | --- | --- |
| Opening | Requirements, task record, host inspection, verification of the shared approval record; integrated as PR301 at `4581ee02` | [INTEGRATION.json](INTEGRATION.json), review-0/ |
| Inputs | Three construction-0.1 sources, delivered by `ontokin.author/0.1` as GLB and sidecar, reproducing byte for byte after each merge of main; trial declarations; tolerances committed before any run | [INPUTS.json](evidence/INPUTS.json), [declarations](declarations/), [REFERENCE-AND-TOLERANCES.md](REFERENCE-AND-TOLERANCES.md) |
| Installation | Epic Games Launcher; Unreal Engine 5.8.4, changelist 58902052, Core Components only; the owner's Xcode 27.2 and its Metal Toolchain | [UNREAL-DEPENDENCY.json](evidence/UNREAL-DEPENDENCY.json), [OWNER-STEPS.md](OWNER-STEPS.md) |
| Import | Calibration object, measured and rendered | [IMPORT.json](evidence/IMPORT.json) |
| Route | Take Recorder in Simulate In Editor, its time mapping, two judged route tests | [CAPTURE-ROUTE.md](CAPTURE-ROUTE.md), [CAPTURE-ROUTE.json](evidence/CAPTURE-ROUTE.json) |
| Cases | Falling box, control gravity and pendulum, three runs each from one commit; replays; identity | [RUNS.json](evidence/RUNS.json) and the case files |
| Records | Result, boundary document, rerun steps, outputs with a second copy | RESULTS.md, [BOUNDARY.md](../unreal-editor-boundary/BOUNDARY.md), [RERUN.md](RERUN.md) |
| Rerun | RERUN.md followed from a fresh checkout of the review candidate on a new project: both cases' tracks reproduce exactly | [FRESH-RERUN.json](evidence/FRESH-RERUN.json) |

Preparation ran from 02:52Z to 16:24:37Z on 2026-12-01. Most of that was waiting for the owner's
steps (B1 and B2). The trial itself ran from 16:24:37Z to 18:12Z, one prepared-environment day of
the box of two ([task.json](../../workflow/tasks/C278/task.json), `time_tallies`). The runs from
17:46Z on answer the requirements audit: two more calibration imports, the solver settings and the
scene images.

## Installation and run times

- **Engine installation:** 43,569,256 KiB in 220,847 files. The Engine folder is 43,499,364 KiB.
  Installed from about 14:57Z to 15:02Z ([UNREAL-DEPENDENCY.json](evidence/UNREAL-DEPENDENCY.json),
  `installed_size`, `installed_at`).
- **Editor starts:** the first start, without Xcode, ran from 15:16:43Z to 15:18:28Z. The first
  start with the renderer ran from 16:22:42Z to 16:23:40Z.
- **The judged runs**, each recorded in its `run.json` and listed in OUTPUTS.json:

| Run | Started (2026-12-01) | Ended | Seconds | Exit code |
| --- | --- | --- | --- | --- |
| `import-calibration-4` | 16:37:28Z | 16:38:46Z | 78.5 | 0 |
| `import-calibration-5` | 18:06:39Z | 18:07:56Z | 77.6 | 0 |
| `import-calibration-6` | 18:07:57Z | 18:09:14Z | 77.4 | 0 |
| `falling-box-final-1` | 17:16:02Z | 17:16:24Z | 21.6 | 0 |
| `falling-box-final-2` | 17:16:24Z | 17:16:46Z | 21.7 | 0 |
| `falling-box-final-3` | 17:16:46Z | 17:17:08Z | 22.1 | 0 |
| `falling-box-control-final-1` | 17:18:18Z | 17:18:40Z | 21.8 | 0 |
| `pendulum-final-1` | 17:17:08Z | 17:17:31Z | 22.8 | 0 |
| `pendulum-final-2` | 17:17:31Z | 17:17:55Z | 23.4 | 0 |
| `pendulum-final-3` | 17:17:55Z | 17:18:18Z | 23.0 | 0 |
| `replay-falling-box-final-1b` | 17:22:51Z | 17:23:12Z | 21.2 | 0 |
| `replay-falling-box-final-2` | 17:23:23Z | 17:23:44Z | 21.0 | 0 |
| `replay-falling-box-final-3` | 17:23:44Z | 17:24:05Z | 20.7 | 0 |
| `replay-pendulum-final-1` | 17:24:05Z | 17:24:28Z | 23.4 | 0 |
| `replay-pendulum-final-2` | 17:24:28Z | 17:24:52Z | 23.3 | 0 |
| `replay-pendulum-final-3` | 17:24:52Z | 17:25:15Z | 23.4 | 0 |
| `route-kinematic-judged-3` | 17:15:03Z | 17:15:25Z | 22.1 | 0 |
| `route-physics-judged-3` | 17:15:25Z | 17:15:46Z | 20.7 | 0 |
| `render-falling-box-final-1` | 18:10:04Z | 18:11:05Z | 60.6 | 1 |
| `render-pendulum-final-1` | 18:11:05Z | 18:12:04Z | 58.8 | 0 |
| `rerun-falling-box-1` (fresh checkout, not judged) | 18:41:49Z | 18:42:14Z | 25.4 | 0 |
| `rerun-pendulum-1` (fresh checkout, not judged) | 18:42:24Z | 18:42:46Z | 21.8 | 0 |


## Failures and blockers, all kept

- **Blockers B1 and B2.** B1 was the owner's Epic sign-in and agreements. B2 was Xcode for the
  editor's Metal shaders. Both were reported once and removed by the owner's steps
  ([BLOCKERS.md](BLOCKERS.md)).
- **The pendulum's angle check** failed in all three judged runs. That is the stage 5 no-go.
- **The route's failed judged test.** Run `route-kinematic-6` was off by four take frames. It led to
  the revised time mapping.
- **Route development runs** failed on the way to a working recording, and are listed in
  CAPTURE-ROUTE.json:
  - a missing base sequence and slate;
  - an empty take folder;
  - components that could not be added during the simulation;
  - keys read too early;
  - re-entrant ticks.
- **Runs that do not count:**
  - `pendulum-run-6` is invalid: its timeline jumped under load.
  - `falling-box-run-1`: the take stopped itself on a timecode rollover.
  - `pendulum-run-1` to `3`: the static anchor was not recorded, and the hinge was not connected in
    the simulation world.
  - Six invalid invocations from a shell loop are kept apart.
- **Import development runs.** `new_level` crashed in SaveWorld. The Python plugin quit the editor
  early. The base-color capture source was blank.
- **The first replay**, `replay-falling-box-final-1`, failed before playing:
  `LevelSequenceActor.get_sequence_player` is not exposed to Python. It was rerun as
  `replay-falling-box-final-1b` once the script read the actor's `sequence_player` property
  ([REPLAY.json](evidence/REPLAY.json), `failed_runs`).
- **The play-every-frame route tests** (`route-kinematic-judged-2`, `route-physics-judged-2`) recorded
  every key at τ = 0 and no sample, so that clock was withdrawn (CAPTURE-ROUTE.json).
- **The falling box's scene render**, `render-falling-box-final-1`, wrote all 24 images and then
  crashed in Chaos as Simulate In Editor ended, after a Chaos ensure during its setup
  ([RENDERS.json](evidence/RENDERS.json)).
- **The Xcode 26.1.1 download** that the owner chose never arrived on this Mac. The owner installed
  Xcode 27.2 instead ([OWNER-STEPS.md](OWNER-STEPS.md), "What the owner reported (Xcode)").
- **Crashes and dialogs on the owner's screen.** Runs launched through `-ExecutePythonScript` crashed
  in the editor's teardown. Kinematic route runs tripped a Chaos ensure. Each of these started a crash
  reporter that crashed and showed the owner a dialog. The machine holds 25 such reports from the
  day; 21 name this session's application, and the owner reported four. The launch form was
  changed, and runs now exit cleanly. The last dialog, at 18:11:13Z, came from the falling box's
  scene render ([ENGINE-SIDE-EFFECTS.json](evidence/ENGINE-SIDE-EFFECTS.json)).
- **The out-of-date project prompt** came from missing plugin platform lists. The judged runs'
  project descriptor was rewritten at 17:05:31Z, during the unjudged `pendulum-run-3`, by an
  unknown cause; the records said until review 1 that no run accepted the update. No effect on the
  results was found, and the writer now includes the lists
  ([ENGINE-SIDE-EFFECTS.json](evidence/ENGINE-SIDE-EFFECTS.json), `project_states`).
- **The session's own slips** are recorded in [SESSION.md](../../workflow/tasks/C278/SESSION.md):
  - estimated times, all replaced by observed ones;
  - a relative output path;
  - two commits made after reading one line of a failing check's output (the last line the first
    time, the first line the second time);
  - the shell loop.

## Departures from the plan, recorded

- TASK-008 started before its listed dependency TASK-006.
- The Epic agreements were clicked by the C277 Director at the owner's direction.
- The owner installed Xcode 27.2, outside Epic's range, in place of the chosen 26.1.1.
- The shipped glTF source was read after the calibration comparison.
- The calibration renders, the scene renders and the captures stay in their runs' folders,
  instead of the planned `renders/<case>/` and `captures/<case>/`. Each image and capture stays
  beside the run that made it, and OUTPUTS.json lists them.
- The capture mapping and the recording settings were revised before the judged runs, each recorded
  in CAPTURE-ROUTE.md before the run it governs.
- The judged runs' project descriptor was rewritten at 17:05:31Z by an unknown cause, during an
  unjudged run, to the same content as the current writer's; review 1 found it (M3).
- The rerun from a fresh checkout was planned for review 1, which could not start an editor; it was
  run after review 1 (M4), and it reproduced both cases' tracks exactly.

## Limits

- One host (Mac Studio, Apple M3 Ultra, macOS 26.6.2), one build, and an Xcode outside the range
  derived from Epic's statements (minimum 26.0, 26.4 not compatible).
- Three objects (the calibration object, the falling box, the pendulum) and three judged runs of
  each case.
- The tolerances are the scope's own choices, declared in
  [REFERENCE-AND-TOLERANCES.md](REFERENCE-AND-TOLERANCES.md) before the runs. They are not a measure
  of the engine's accuracy in general.
- The five results follow TRD D10: the pendulum's reconstruction passes and its capture fails on
  the angle check. Until review 1 the records counted that failure under physical reconstruction;
  the stage 5 outcome is the same either way ([RUNS.json](evidence/RUNS.json),
  `classification_note`).
- Each collision proxy was fitted to its visual mesh; a proxy that differs from the mesh was not
  tested.
- An unattended editor with a window, in Simulate In Editor; fully headless operation was not
  tested.
- Plain rigid bodies, one box contact and one hinge. No wheel, axle, vehicle or car; no Chaos
  Vehicles.
- Diagnostics are single runs and are not judged.
- No claim of destination support, of engine accuracy in general, or about other engines, UEFN or
  Verse.

## What later stages can rely on

- **Stage 3:** the import route, the declared conversion confirmed by measurement and by the
  shipped source, material base color, metallic and roughness factors unchanged, and the identity
  lookup ([BOUNDARY.md](../unreal-editor-boundary/BOUNDARY.md)).
- **Stage 5:** a tested route that records and replays simulated motion against stable identities,
  and a falling body that matches its reference. It cannot rely on a hinge at a 1/60 s step without
  substeps.
- **Before stage 5's engine work:** OntoKin would have to declare the physical values that the trial
  supplied (RESULTS.md, "Values that the trial declared"). Stage 5's requirements, and the separate
  qualification of one wheel and axle, would declare the physics step and substepping. Each is a
  separate selection by the owner.

## Closing (2026-12-01)

- **Review:** review 1 accepted the result in its second round ([REVIEW-2.md](evidence/review-1/REVIEW-2.md)).
- **Merge:** the result merged as [PR304](https://github.com/Omegapy/OntoKin/pull/304) at `8c5397ca`,
  under the lease `ec7c67f4`. Every resulting-main check passed
  ([INTEGRATION.json](INTEGRATION.json)).
- **Branches and worktrees:** the branches and the scope's worktrees are removed.
- **Installation:** the engine stays installed, and its pin was checked again at closing
  ([UNREAL-DEPENDENCY.json](evidence/UNREAL-DEPENDENCY.json), `closing`).
- **Learning closeout:** four memory records.
- **Plan tracker:** the owner is asked for the one invocation of DEC-004 that retires
  PLAN-20261201-74587994.
