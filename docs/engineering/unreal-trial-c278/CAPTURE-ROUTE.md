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

Not yet executed. The route is chosen as DEC-012 orders it:

1. a recording facility that the editor ships;
2. a Blueprint asset created by a committed editor script;
3. a small compiled runtime component. The Mac has no toolchain for it, so this option would be
   reported as a blocker, not built.

## Route test

Not yet executed.
