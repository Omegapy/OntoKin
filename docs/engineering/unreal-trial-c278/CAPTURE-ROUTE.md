# C278 capture route

REQ-018 and REQ-019, DEC-012, TASK-017. This record fixes the capture's format before the
falling box and the pendulum are run, so that the comparison code reads exactly what the route
writes. The route itself, the routes tried before it and its test with a prescribed motion are
added once they are executed in the installed build. Until then nothing here is observed.

## Capture format `ontokin.c278.capture/1`

A capture is one JSON file, written outside the checkout under `../OntoKin-local/c278/captures/`.
It is written by the committed editor scripts after the engine-side recording has finished.
Python never samples transforms during a simulation. It only exports what the engine-side route
recorded.

```json
{
  "schema": "ontokin.c278.capture/1",
  "case": "falling-box | falling-box-control | pendulum | route-test | replay-falling-box | replay-pendulum",
  "run": "a label such as run-1",
  "engine": {"version": "as the editor reports it", "build": "as the editor reports it"},
  "route": "the recording route's name, as in this record",
  "inputs": {"glb_sha256": "...", "sidecar_sha256": "...", "declaration_sha256": "..."},
  "settings": {"physics_step_s": 0.016666666666666666, "...": "every physics, frame-rate, gravity and collision setting of the run"},
  "frame": {"length": "cm", "axes": "engine world: X forward, Y right, Z up, left-handed", "rotation": "quaternion [x, y, z, w]"},
  "time": {"unit": "s", "meaning": "the simulation time of the state that the sample holds; 0 is the state before the first step"},
  "tracked": ["the element IDs of the source parts that the case tracks, from the trial declaration"],
  "tracks": {
    "ELEMENT-ID": {
      "engine_object": "the engine object's path, for reference only",
      "samples": [{"t": 0.0, "p": [0.0, 0.0, 110.0], "q": [0.0, 0.0, 0.0, 1.0]}]
    }
  }
}
```

- **Track keys.** Each key under `tracks` is the source part's stable element ID, as the sidecar
  states it, with its components joined by `/`. An example is
  `unreal-falling-box/drop/crate`. The engine object's own name or path is kept beside it for
  reference, and is never the key.
- **Samples.** Positions are engine world centimeters and rotations are engine quaternions. The
  comparison code converts both into source frames by the declared conversion of
  [REFERENCE-AND-TOLERANCES.md](REFERENCE-AND-TOLERANCES.md).
- **Settings.** `settings` holds the build, the physics step, the frame or step rate, gravity,
  substepping, asynchronous physics, damping, the collision settings and every other value that
  the run left at an engine default, as the engine reports them.

## Route

The route is chosen as DEC-012 orders it:

1. a recording facility that the editor ships;
2. a Blueprint asset created by a committed editor script;
3. a small compiled runtime component. A C++ toolchain would be needed, which this scope does not
   install, so this option would be reported as a blocker, not built.

**First route tried: Take Recorder**, which the editor ships in its Takes plugin. The probe found
all of its functions in the installed build (TASK-009, TASK-014). The settings below were fixed
on 2026-12-01 before the first route-test run:

- The case runs in Simulate In Editor (`LevelEditorSubsystem.editor_play_simulate`). The bodies
  are configured in the editor world with physics off. In the simulation world they are found by
  their tags `ontokin:<element-id>`.
- One `TakeRecorderActorSource` per tracked part, targeting the part's actor in the simulation
  world, with `reduce_keys` false.
- Project parameters: `record_to_possessable` true, `start_at_current_timecode` false, the
  clock source `recording_clock_source` set to the engine tick, notifications off.
- User parameters: countdown 0, `save_recorded_assets` false, so nothing is written to the
  project; engine time dilation 1.
- The recorded transform track of each binding is read from the take's level sequence after
  recording stops: Location X, Y and Z in centimeters, Rotation as roll, pitch and yaw in degrees,
  each key with its time in the take's tick resolution. The editor turns each rotation into an
  engine quaternion (`Rotator.quaternion()`).
- Python acts only in Slate post-tick callbacks, which run between engine frames. There it starts
  and stops the recording, starts the motion, and reads the simulation world's time
  (`GameplayStatics.get_time_seconds`). It never reads or writes a tracked transform while the
  simulation runs.

**Time of a sample.** Let W_r be the simulation world's time read in the callback that started
the recording. Let W_0 be the time read in the callback that started the motion: physics turned
on, or the movement components added. The state at W_0 is the state at t = 0. A key at take time
τ is taken to hold the state at world time W_r + τ, so its simulation time is

    t = W_r + τ - W_0.

Samples with t < 0 are kept in the raw export and left out of the capture. The route test judges
this mapping.

### Revision of 2026-12-01: when a take's timeline begins, and its frame rate

The first judged run of the route test failed, and the failure showed that the mapping above was
wrong.

- **Run `route-kinematic-6`** (kinematic motion, mapping t = W_r + τ - W_0): every sample was off
  by a constant 0.03819 m. At the prescribed 22.9 cm/s that is 0.1667 s, four take frames.
- **Two diagnostic runs, not judged**, which logged the recorder's state and the world time at
  every tick:
  - **`route-kinematic-7-diagnostic`:** after `start_recording` the recorder passes through
    PRE_RECORD and TICKING_AFTER_PRE and reaches STARTED some ticks later. The key at τ = 0 holds
    the state at the world time W_s of the first tick that reports STARTED, not at W_r. W_s + τ
    equaled the world time of every key's state.
  - **Frame rate:** the take ran at 24 fps, and while it recorded it also stepped the simulation at
    1/24 s. The take metadata takes its frame rate from the timecode provider unless
    `set_frame_rate_from_timecode(False)` is called (`TakeMetaData.h` in the installed plugin).
  - **`route-kinematic-8-diagnostic`**, with that call and a frame rate of 60: the take recorded
    at 60 fps, the simulation stepped at 1/60 s, and W_s + τ again equaled the world time of every
    key's state.
- **Keys while nothing moves:** while the crate did not move, the take held no keys between τ = 0
  and the first moving frame, although key reduction is off. A part that does not move may
  therefore have fewer samples than one that does.

**A take must not stop by itself.** In run `falling-box-run-1` the take stopped one tick after
it reached STARTED. The editor's timecode estimator logged a backward step ("could be because of
timecode rollover"), and the user parameter `stop_on_rollover`, left at its default, ended the
recording. That parameter is now set to false. While the motion is recorded, the case scripts
check every tick that the recorder still reports STARTED. A take that stops early fails the run.
The two judged route-test runs were not affected: their takes ran until the scripts stopped
them.

**A part that never moves.** In runs `falling-box-run-2` and `pendulum-run-1` the take kept no
key at all for the floor and for the pendulum's anchor, which never move. That held whether the
part was Static or Movable. The user parameter `remove_redundant_tracks` is now set to false.
That alone did not help (run `pendulum-run-2`). The shipped header
`MovieScene3DTransformTrackRecorder.h` shows why: the recorder adds a key only when the
transform changes (`ShouldAddNewKey`), and it keeps the pose of a part that never moves as the
section's default transform (`DefaultTransform`). The export therefore also reads each channel's
default value. A part with no key in the take gets one sample at t = 0, taken from those default
values and marked as such in the capture's notes. That sample is still the recording route's
output. Run `falling-box-run-2` passed its check of the crate,
and it is kept with its empty floor track. Run `pendulum-run-1` could not be checked without the
anchor.

**The mapping from now on.** W_s is the world time read in the first callback in which the
recorder reports STARTED. The motion starts at W_0, three ticks later. The simulation time of a
key at take time τ is

    t = W_s + τ - W_0.

The take's metadata is set to 60 fps with the frame rate not taken from timecode. The route test
below judges this mapping, starting with the next runs. Run `route-kinematic-6` stays a failed
run.

## Route test

Two runs, on the falling box's crate, keyed by its element ID
`unreal-falling-box/drop/crate`:

1. **Prescribed motion, not simulated** (REFERENCE-AND-TOLERANCES.md, "Capture route test"). Physics
   stays off. In the callback at W_0 the editor script adds a `ProjectileMovementComponent` (gravity
   scale 0, a constant velocity) and a `RotatingMovementComponent` (a constant yaw rate) to the
   crate's actor in the simulation world. The engine then moves the crate each frame. The
   prescription is p(t) = p_0 + v t and q(t) = q_z(ω t) q_0, built on the host from the logged
   p_0, q_0, v and ω at every captured time.
2. **Time alignment of a simulated body**, added as the dated entry of 2026-12-01 in
   REFERENCE-AND-TOLERANCES.md. The crate simulates with gravity off on its body, damping 0 and no
   collision. In the callback at W_0 physics is turned on and the body gets a linear velocity v and
   an angular velocity ω about one of its principal axes. The prescription is the same as in run 1.

Velocities are chosen so that one step of offset, 1/60 s, moves the crate by more than 3 mm and
turns it by more than 0.01 rad, ten times the tolerances. A capture whose times are off by one
step therefore fails.

### Revision of 2026-12-01: the recording clock, and a validity rule

In run `pendulum-run-6` the simulation was identical to runs `pendulum-run-4` and
`pendulum-run-5`: the same angles occurred in the same order. After t = 2.53 s, however, the take's
key times were seven frames later than the states they held. While it recorded, the editor logged
hundreds of timecode-estimator warnings that the game thread could not keep up. Two editors that
the owner had opened were running beside it at the time. The take's timeline therefore did not
advance exactly with the simulation under load, although the clock source was the engine tick.

From now on:

- **Clock (tried, then withdrawn; see below).** The recording clock source `PLAY_EVERY_FRAME`,
  which should advance the take exactly one frame per engine tick.
- **Validity rule.** A case run is valid only if `scripts/host/check_timeline.py` finds each
  simulated part's samples regular over the judged interval: one sample at every step, with no gap
  and no unchanged step. The judged interval is 0 to 0.40 s for the falling box, and 0 to 3.0 s for
  the pendulum. An invalid run is kept and reported, not judged. Run `pendulum-run-6` is invalid
  under this rule.
- **Route test again.** The judged route test is repeated with this clock before any further case
  run.

**The clock did not work.** In the repeated route tests (`route-kinematic-judged-2`,
`route-physics-judged-2`) the take's clock did not advance during Simulate In Editor: all 66 keys
lay at τ = 0, and the captures held no sample. The clock source therefore returns to the engine
tick, which is the best of this build's clock sources for the purpose. The validity rule stays, and
it detects a jump such as that of run `pendulum-run-6`. The judged route test is repeated with the
tick clock before any further case run.

The runs before this revision keep their results under their own settings.

### Replay route (TASK-020), fixed before the first replay

A replay drives the same bodies from a level sequence built in memory from a judged capture:

- one possessable binding per tracked part;
- one transform key per captured sample, at frame round(60 t) of a 60 fps sequence;
- the engine quaternion turned into the engine's rotator.

Physics is off on every part, so nothing is simulated. Collision is off in the editor world; the
simulation world's copies keep collision on (replay-setup.json, `physics_during_replay`). The replay is recorded by
the same route as the cases. W_0 is the world time of the callback that places the sequence at
frame 0 (a jump) and starts it playing. The replay's times are then t = W_s + τ - W_0, on the
original capture's timeline.

Because the recorder keys only on change, a part may have no key exactly at t = 0 when its state
there equals its last key before t = 0. The replay capture then gives that last key as its sample
at t = 0, and its notes say so. compare/compare.py replay judges the replay against the capture
at every captured time.

### Results of the route test

Both judged runs pass under the revised mapping ([CAPTURE-ROUTE.json](evidence/CAPTURE-ROUTE.json)).

| Run | Motion | Samples | Worst position | Worst rotation |
| --- | --- | --- | --- | --- |
| `route-kinematic-judged-1` | engine-driven, not simulated | 64 | 1.4e-8 m | 4.6e-8 rad |
| `route-physics-judged-1` | simulated, gravity off, set velocities | 64 | 1.4e-8 m | 1.2e-5 rad |
| `route-kinematic-judged-3` | engine-driven, after the clock revision | 65 | 1.4e-8 m | 4.6e-8 rad |
| `route-physics-judged-3` | simulated, after the clock revision | 65 | 1.4e-8 m | 1.2e-5 rad |

The `judged-2` repeats on the play-every-frame clock produced no sample and failed. The `judged-3`
repeats, on the tick clock and keeping their t = 0 sample, are the route tests of the settings that
the cases use.

Both runs are judged against tolerances of 0.001 m and 0.001 rad. One step of offset would give
3.8 mm and 0.013 rad. The route that the cases use is therefore Take Recorder, with the settings
and the mapping above. The routes after it in DEC-012's order were not needed.

Five earlier runs failed on the way to a working recording, one judged run failed on the mapping,
and two diagnostic runs established the revision. [CAPTURE-ROUTE.json](evidence/CAPTURE-ROUTE.json)
lists them all.
