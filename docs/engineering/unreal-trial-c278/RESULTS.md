# C278 results: Unreal Engine 5.8.4 feasibility trial

REQ-021 to REQ-024, TASK-022 and TASK-023. This record reports what ran in the installed editor
on 2026-12-01, the five results of each judged run, and the go or no-go for stage 3 and for
stage 5. [RESULT.json](evidence/RESULT.json) carries the same in machine form. Every number below
comes from an evidence file named beside it. Those files name the runs, and
[OUTPUTS.json](evidence/OUTPUTS.json) lists every run's files with their SHA-256.

## Outcome

- **Stage 3 (import and boundary): go.** The calibration object imports exactly, by Interchange,
  under the declared conversion, in three judged imports with identical measurements. That
  conversion is also what the shipped glTF source states, and the mirror control fails as it should. Identity holds through import, simulation, capture and
  replay in every run.
- **Stage 5 (physics, capture and replay): no-go at the trial's declared settings.** The capture
  route test, the replay and the falling box pass in all three runs. The pendulum fails in all three runs
  on one check: its angle over time departs from the reference by 0.228 rad, against 0.05 rad. The
  engine's hinge holds its geometry exactly but loses amplitude, from 0.524 rad to 0.299 rad in two
  periods, with damping 0. This is a precise and reproducible finding at a 1/60 s step without
  substeps. The route and the setup checks pass. That the loss lies in the engine's stepping, not
  in the setup, is an inference: the diagnostics show that it depends on the step, and the
  engine's solver defaults (below) were left in place and not varied.
- **Diagnostic, not judged:** with the engine's physics substepping on, one pendulum run passed
  every check at 8 substeps per frame (480 Hz) and failed at 4.
- **Owner's decision** (2026-12-01 at 17:44:56Z, [OWNER-DECISIONS.md](OWNER-DECISIONS.md)): close
  with stage 5 a no-go at the declared settings. The substepping runs stay diagnostics, and DEC-008
  is unchanged. Stage 5, and the separate wheel-and-axle qualification, would declare their physics
  step and substepping in their own requirements.

The trial used Unreal Engine 5.8.4 (changelist 58902052) with the owner's Xcode 27.2. Epic's page gives a minimum of Xcode 26.0, recommends 26.1.1 and calls 26.4 not compatible; the range 26.0 to 26.3 is derived from those statements. This result shows what ran with 27.2 on this Mac. It does not show
Epic support for that pairing.

## The five results of the judged runs

Three runs per case came from one commit (`3018e96d`). Each run imported its case again into a
blank map and recorded with the Take Recorder route of [CAPTURE-ROUTE.md](CAPTURE-ROUTE.md). Every
run's timeline was regular, and every run's editor SHA-256 equals the dependency record
([RUNS.json](evidence/RUNS.json)).

| Case | Run | Import | Physical reconstruction | Capture | Identity | Replay |
| --- | --- | --- | --- | --- | --- | --- |
| Falling box | `falling-box-final-1` | pass | pass | pass | pass | pass |
| Falling box | `falling-box-final-2` | pass | pass | pass | pass | pass |
| Falling box | `falling-box-final-3` | pass | pass | pass | pass | pass |
| Pendulum | `pendulum-final-1` | pass | pass | **fail** (angle) | pass | pass |
| Pendulum | `pendulum-final-2` | pass | pass | **fail** (angle) | pass | pass |
| Pendulum | `pendulum-final-3` | pass | pass | **fail** (angle) | pass | pass |

**Repeatability.** The three captures of each case are identical: the largest difference between
runs is 0 for every compared quantity. Each run is paired with its own judged calibration import
(`import-calibration-4`, `5` and `6`), and the three import measurements are identical. The pairing
is nominal: imports 5 and 6 ran at 18:06Z to 18:09Z, after the case runs and the replays, from a
later commit with the same import script. A rerun from a fresh checkout on a new project
reproduced both cases' tracks exactly ([FRESH-RERUN.json](evidence/FRESH-RERUN.json)).

**Classification.** The table follows TRD D10:
- **Physical reconstruction** is the setup: one box proxy per body, and the engine's report at the
  start of physics of mass, inertia, damping and gravity, and of the pendulum's constraint frames
  and axis, each equal to the declaration (RUNS.json, `setup_check`).
- **Capture** is the recording route with the case's motion checks.

The pendulum's capture fails because its angle check fails. The table was revised after review 1
(finding M1); before that it counted the angle failure under physical reconstruction. The stage 5
no-go is the same either way, because stage 5 needs reconstruction, capture and replay
([RUNS.json](evidence/RUNS.json), `classification_note`).

### Import ([IMPORT.json](evidence/IMPORT.json), [IDENTITY-LOOKUP.json](evidence/IDENTITY-LOOKUP.json))

- The calibration object's three parts match the source. Position and rotation error are 0, and
  size, vertex and normal errors are at most 1.9e-8 m and 1.5e-8 rad. Pivot sites are exact, and
  material factors and the revision binding are equal.
- The check run with the mirrored conversion fails, with position errors of 0.70 to 0.81 m.
- The shipped Interchange source applies (X, Z, Y) to positions, (-x, -z, -y, w) to quaternions and a
  factor of 100, which is the declared conversion. It was read after the comparison, not before it
  as the record asks. That is recorded as a departure.
- Fixed-view renders, unlit and lit, show the source's colors, sizes and arrangement. They are
  pixel-identical between two passes.
- Two more judged imports (`import-calibration-5`, `6`) with the same script give identical
  measurements, and their mirror controls fail too (IMPORT.json, `repeat_runs`).

### Physical reconstruction, and the motion checks that count under capture

| Quantity | Engine's report | Declaration or reference | Evidence |
| --- | --- | --- | --- |
| Collision proxies | one box per body, equal to the declared proxy and the visual mesh within 4e-6 cm | the declared boxes | [COLLISION.json](evidence/COLLISION.json) |
| Crate mass and inertia | 2.000 kg; (170.83, 216.67, 254.17) kg cm² | 2.0 kg; (0.017083, 0.025417, 0.021667) kg m² mapped | [FALLING-BOX.json](evidence/FALLING-BOX.json) |
| Gravity | -981 cm/s² in the editor and simulation worlds | (0, -9.81, 0) m/s² | FALLING-BOX.json |
| Bar mass and inertia | 1.000 kg; (301.33, 301.33, 2.667) kg cm² | 1.0 kg; (0.030133, 0.000267, 0.030133) kg m² mapped | [PENDULUM.json](evidence/PENDULUM.json) |
| Hinge frames and axis | on the declared sites within 3.8e-8 m; axis error 0 rad; twist limited to 90 degrees, swing and linear motion locked, no collision between anchor and bar | the declared sites and axis | PENDULUM.json |

**Falling box.** In all three runs the free fall up to 0.40 s stays within the bound
½ |g| Δt t + 0.001 m. The worst error is 0.0327 m, 0.970 of the bound, which is what a first-order
integrator at 1/60 s gives. Drift is 0 and rotation 1e-8 rad. The crate leaves free fall at
0.467 s (0.452 s predicted for contact), sinks 1.2 mm into the floor, bounces and settles at
y = 0.09999 m. Its last key is at 1.033 s of the 2.0 s run, so the crate does not move after that;
the record's `max_speed_last_0.5_s_m_per_s` (0.71 m/s) is taken over the 0.5 s before that last
key, during the bounce. The control run, at 4.905 m/s², passes its own formula and lies 0.376 m from the
9.81 reference at 0.40 s, against a bound of 0.034 m. The captured difference between the two
runs, 0.409 m, is the predicted 0.392 m plus the expected stepping term of 0.016 m.

**Pendulum.**

| Check | Measured | Tolerance | Result |
| --- | --- | --- | --- |
| Separation of the constraint points | 2.3e-5 m | 0.002 m | pass |
| Deviation of the rotation axis | 0 rad | 0.01 rad | pass |
| Period of the first swings | 1.2796 s against 1.2916 s (0.92 %) | 1 % | pass |
| Angle over time | 0.228 rad | 0.05 rad | **fail** |

The amplitude after two periods is 0.299 rad, where the reference keeps 0.524 rad. The tolerances
are unchanged.

**The engine's defaults that the runs left in place** ([SOLVER-SETTINGS.json](evidence/SOLVER-SETTINGS.json)):

- the bodies' solver iterations: 8 position, 2 velocity and 1 projection;
- the constraint's projection and mass conditioning, both on;
- the constraint's soft limits and drives, at their defaults;
- friction 0.7 and restitution 0.3 from the default physical material, combined by average.

**Scene images.** Fixed views of the falling box and the pendulum, drawn from their judged captures
at six times each, show the motion that the captures record ([RENDERS.json](evidence/RENDERS.json)).

### Capture ([CAPTURE-ROUTE.md](CAPTURE-ROUTE.md), [CAPTURE-ROUTE.json](evidence/CAPTURE-ROUTE.json))

The route is Take Recorder in Simulate In Editor, at 60 fps, with the mapping
t = W_s + τ - W_0. The judged route tests pass on 65 samples each, for engine-driven motion and for
a simulated body in zero gravity. The worst errors are 1.4e-8 m and 1.2e-5 rad, against 0.001 m and
0.001 rad. A one-step offset would give 3.8 mm and 0.013 rad, so the test can see it.

### Identity ([IDENTITY.json](evidence/IDENTITY.json)) and replay ([REPLAY.json](evidence/REPLAY.json))

Every track belongs to exactly one source part, and every tracked part has exactly one track. This
holds at import, in the seven judged captures and in the six replays. Each replay drives the same
bodies from a sequence built from the capture, with physics off (collision stays on in the
simulation world's copies, with nothing moving under physics). It equals the capture within
2.1e-7 m and 3.4e-7 rad.

## Diagnostics, not judged

| Run | Physics | Angle | Period | Amplitude after two periods | All checks |
| --- | --- | --- | --- | --- | --- |
| `pendulum-final-1` to `3` | 1/60 s, no substeps (declared) | 0.228 rad | 1.2796 s | 0.299 rad | fail |
| `pendulum-diagnostic-substeps-4` | 4 substeps of 1/240 s | 0.071 rad | 1.2879 s | 0.455 rad | fail |
| `pendulum-diagnostic-substeps-8` | 8 substeps of 1/480 s | 0.037 rad | 1.2896 s | 0.488 rad | pass |

## Values that the trial declared and OntoKin would have to carry

The source and its sidecar carry parts, poses, sizes, sites, the hinge, its limits and its initial
angle, gravity and duration. The [trial declarations](declarations/) supplied the rest, and those
values are not source meaning (REQ-011, D06). They are what OntoKin would have to declare before
stage 5's engine work, which would be a semantic change with its own versioned decision:

- whether each part is simulated, static or kinematic;
- mass, center of mass and principal inertia of each simulated body;
- a collision proxy per body (a box here), and whether two jointed bodies collide;
- linear and angular damping, and initial linear and angular velocities;
- that a joint is enforced as a dynamic constraint in the destination;
- the physics step and substepping, which this trial shows decide whether a hinge keeps its energy.

## Engine findings

[CAPTURE-ROUTE.md](CAPTURE-ROUTE.md), [IMPORT.json](evidence/IMPORT.json) and
[UNREAL-DEPENDENCY.json](evidence/UNREAL-DEPENDENCY.json) record each finding with its run.

- **Starting the editor.** Without Xcode, the editor stops at its Metal renderer (blocker B2). With
  Xcode 27.2 and its Metal Toolchain it starts. It crashes in its teardown after "Exiting." when it
  is quit through Python, and exits with 1.
- **Python's entry points.** `-ExecutePythonScript` quits the editor by itself once the script
  returns. A script that waits for the editor's ticks is started with `-ExecCmds="py SCRIPT"`.
  `LevelEditorSubsystem.new_level` crashed while saving the new level. Python cannot add components
  in the simulation world. `LevelSequenceActor.get_sequence_player` is not exposed.
- **Interchange.** Interchange relabels the GLB node names it imports ('.' becomes '_'). The base-color
  scene capture source gave blank images.
- **Take Recorder** needs a base sequence and a slate. Its other behaviour:
  - It follows the timecode provider's frame rate, and steps the simulation at that rate while it
    records, unless told otherwise.
  - Its timeline begins when it reports STARTED.
  - It may stop on a timecode "rollover" unless told otherwise.
  - It keys only on change, and keeps a resting part's pose as the section default.
  - Under load, its tick-clock timeline once jumped seven frames ahead of an identical simulation
    (run `pendulum-run-6`, invalid). The validity rule catches that.
  - The play-every-frame clock did not advance in Simulate In Editor.
- **Constraints.** A constraint connected in the editor world is not connected in the simulation
  world's copy. It is connected again there before physics starts.
- **Usage data.** The engine sends usage data to Epic by default. The trial's project turns that off
  for itself.
- **Dialogs on the owner's screen.** Every run that crashed, or that hit a Chaos ensure, started Unreal's
  crash reporter, which crashed on its own exit and showed the owner a macOS dialog.
  - The machine holds 25 such reports from the day; 21 name this session's application as
    responsible. The owner reported four of them.
  - The kinematic route test trips a Chaos ensure in every run.
  - Since 17:36Z the editor is launched through `-ExecCmds`, and the probe then exits cleanly
    and starts no reporter.
  - `-nocrashreports` and `bSendUnattendedBugReports=False` did not stop the reporter on this Mac.
  - [ENGINE-SIDE-EFFECTS.json](evidence/ENGINE-SIDE-EFFECTS.json) maps each report to its run.
- **Project file.** 5.8.4 reported the generated project as out of date because its Interchange plugin
  references lacked the plugins' `SupportedTargetPlatforms`. The descriptor of the judged runs'
  project was rewritten in the engine's format at 17:05:31Z, during the unjudged run
  `pendulum-run-3`; what made that write is unknown. Every judged case run ran after it, and no
  effect on the results was found (ENGINE-SIDE-EFFECTS.json, `project_states`). The project writer
  now includes the lists, and the editor leaves the file unchanged. This had no bearing on the
  shutdown crash (ENGINE-SIDE-EFFECTS.json).

## Limits

- One host: a Mac Studio with Apple M3 Ultra, macOS 26.6.2. One engine build, and an Xcode outside
  the range derived from Epic's statements.
- The editor ran unattended, with a window, in Simulate In Editor. Fully headless operation was not
  tested.
- Plain rigid bodies and one hinge were tested. No Chaos Vehicles, no wheel and axle, no car.
- Each collision proxy was fitted to its visual mesh, and the two are equal here. A declared proxy
  that differs from the visual mesh, as a wheel's would, was not tested.
- Three objects and three judged runs of each case. Images were made of the calibration import and
  of the two simulated scenes, from the captures.
- The tolerances are the scope's own, declared before the runs in
  [REFERENCE-AND-TOLERANCES.md](REFERENCE-AND-TOLERANCES.md). They are not a measure of the engine's
  accuracy in general.
- The diagnostics are single runs, and are not judged.
- This trial is not destination support, and it makes no claim about other engines, UEFN or Verse.

## What follows

- **Stage 3** can rely on the import route, the declared conversion and the identity lookup that are
  recorded here and in [BOUNDARY.md](../unreal-editor-boundary/BOUNDARY.md).
- **Stage 5** cannot rely on a hinge at a 1/60 s step without substeps. The owner closed the trial
  with that no-go. Stage 5's own requirements, and the separate qualification of one wheel and axle
  that RH2 asks for before the car is simulated, would declare the physics step and substepping.
  Each needs its own selection (D15).
