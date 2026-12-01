# C278 scripts

There are two kinds of script, and they never share an interpreter (REQ-009).

- **`host/`** runs in OntoKin's own environment (`.venv/bin/python -B`). `deliver_inputs.py`
  delivers the three trial objects through `ontokin.author/0.1` and checks each sidecar's
  binding.
- **`editor/`** runs inside the Unreal Engine 5.8.4 editor, in its embedded Python, and uses only
  what the engine ships. These scripts set up and orchestrate the scene. They do not record
  motion: an engine-side route records it ([CAPTURE-ROUTE.md](../CAPTURE-ROUTE.md)). They are
  added once the engine is installed.

The two sides exchange files only: the GLB, the sidecar, the declarations, the captures and the
measurements, each with a recorded hash.
