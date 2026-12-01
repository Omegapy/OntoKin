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
- **`editor/`** runs inside the Unreal Engine 5.8.4 editor, in its embedded Python, and uses only
  what the engine ships. These scripts set up and orchestrate the scene. They do not record
  motion: an engine-side route records it ([CAPTURE-ROUTE.md](../CAPTURE-ROUTE.md)).
  - `probe.py` reports the engine's version, its Python and the engine functions the trial uses
    (TASK-009).
  - `settings.py` reads back the project's physics, frame-rate and gravity settings, and the
    signatures of the engine functions that the later scripts call (TASK-014).
  - `c278_convert.py` holds the declared conversions, and `c278_editor.py` the shared helpers.

[RERUN.md](../RERUN.md) gives the command form for every editor run.

The two sides exchange files only: the GLB, the sidecar, the declarations, the captures and the
measurements, each with a recorded hash.
