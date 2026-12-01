# C278 scripts

There are two kinds of script, and they never share an interpreter (REQ-009).

- **`host/`** runs in OntoKin's own environment (`.venv/bin/python -B`).
  - `deliver_inputs.py` delivers the three trial objects through `ontokin.author/0.1` and checks
    each sidecar's binding.
  - `make_project.py` writes the trial's project, which holds no content of its own, into a new
    directory outside every checkout.
  - `run_editor.py` starts the pinned editor unattended with one editor script, as a separate
    process. It keeps the derived-data cache in `OntoKin-local/c278/ddc` through the engine's own
    override, and writes the editor's output and a `run.json` record into a new run directory.
  - `glb_parts.py` reads each part's vertices, normals and node pose from a delivered GLB, for
    the import check.
  - `record_outputs.py` adds the files of one run directory to `evidence/OUTPUTS.json`.
  - `route_prescription.py` builds the route test's prescription at the captured times.
  - `check_timeline.py` checks that a capture's timeline is regular where its simulated parts
    move. A case run is valid only if it is.
  - `case_evidence.py` assembles COLLISION.json, FALLING-BOX.json and PENDULUM.json from the
    judged runs.
- **`editor/`** runs inside the Unreal Engine 5.8.4 editor, in its embedded Python, and uses only
  what the engine ships. These scripts set up and orchestrate the scene. They do not record
  motion: an engine-side route records it ([CAPTURE-ROUTE.md](../CAPTURE-ROUTE.md)).
  - `probe.py` reports the engine's version, its Python and the engine functions the trial uses
    (TASK-009).
  - `settings.py` reads back the project's physics, frame-rate and gravity settings, and the
    signatures of the engine functions that the later scripts call (TASK-014).
  - `import_case.py` imports one delivered object into an unsaved blank map with Interchange. It
    measures each part, tags its identity, and renders fixed views (TASK-015). It runs one step per
    editor tick and is started with `--launch exec-cmds`.
  - `route_test.py` runs the capture route test (TASK-017) on the falling box's crate, with
    engine-driven or simulated motion.
  - `run_case.py` builds, simulates and records the falling box or the pendulum from the sidecar
    and the declaration (TASK-016, TASK-018, TASK-019), with an optional control gravity.
  - `c278_capture.py` holds Simulate In Editor and the Take Recorder route, `c278_scene.py` the
    import, identity, collision and body settings, `c278_convert.py` the declared conversions,
    and `c278_editor.py` the first shared helpers.

[RERUN.md](../RERUN.md) gives the command form for every editor run.

The two sides exchange files only: the GLB, the sidecar, the declarations, the captures and the
measurements, each with a recorded hash.
