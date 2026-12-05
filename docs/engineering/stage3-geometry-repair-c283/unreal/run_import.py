"""Import the judged exterior into the installed Unreal Engine 5.8.4 editor once (C283, TASK-034, REQ-024).

    .venv/bin/python -B docs/engineering/stage3-geometry-repair-c283/unreal/run_import.py \
        --glb EXTERIOR.glb --sidecar EXTERIOR.semantic.json --out ../OntoKin-local/c283/unreal/NAME

C283's copy of C282's ``unreal/run_import.py``, which keeps its bytes: its C282 names, paths and schemas renamed to
C283's, its code otherwise unchanged (C282 copied C281's in the same way). The host side, in OntoKin's environment. It uses C278's scripts
unchanged where they fit:

- ``make_project.py`` writes a new project with no content of its own, into NAME/project;
- ``run_editor.py`` starts the pinned editor unattended with ``--launch exec-cmds``. Only its derived-data
  cache is pointed at ``OntoKin-local/c283/ddc`` instead of C278's.

The editor script is this scope's ``import_exterior.py``. The run records the editor's SHA-256 against C278's
pin and the SHA-256 of every project file before and after, so that a rewrite by the engine shows. No
physics case is run. The editor's window appears on the owner's screen for about a minute and a half.
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[4]
C278 = ROOT / "docs/engineering/unreal-trial-c278/scripts"
PIN = "029ddb22b14b6d935716cb2efb5afa6befa5907b4ddf0a1d54654eddea70608b"   # UNREAL-DEPENDENCY.json of C278


def load(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def tree_hashes(folder: Path) -> dict:
    return {str(p.relative_to(folder)): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in sorted(folder.rglob("*")) if p.is_file() and "Saved" not in p.parts and "Intermediate" not in p.parts}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--glb", type=Path, required=True)
    parser.add_argument("--sidecar", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--timeout-s", type=float, default=900.0)
    args = parser.parse_args(argv)
    out = args.out.resolve()
    if out.exists():
        parser.error("the output directory must not exist")
    inputs = out / "inputs"
    inputs.mkdir(parents=True)
    shutil.copyfile(args.glb, inputs / "exterior.glb")
    shutil.copyfile(args.sidecar, inputs / "exterior.semantic.json")
    project_dir = out / "project"
    subprocess.run([sys.executable, "-B", str(C278 / "host/make_project.py"), "--out", str(project_dir)], check=True,
                   cwd=ROOT, capture_output=True)
    uproject = next(project_dir.glob("*.uproject"))
    before = tree_hashes(project_dir)
    runner = load(C278 / "host/run_editor.py", "c278_run_editor")
    runner.DDC = runner.LOCAL / "c283" / "ddc"
    editor_sha = hashlib.sha256(runner.EDITOR.read_bytes()).hexdigest()
    code = runner_main(runner, ["--project", str(uproject), "--script", str(Path(__file__).with_name("import_exterior.py")),
                                "--run-dir", str(out / "run"), "--launch", "exec-cmds", "--timeout-s", str(args.timeout_s),
                                "--env", f"C283_INPUTS={inputs}", "--env", f"C278_EDITOR_SCRIPTS={C278 / 'editor'}",
                                "--expect", "import-exterior.json", "--allow-shutdown-crash"])
    after = tree_hashes(project_dir)
    record = {"schema": "ontokin.c283.unreal-run/1", "editor_sha256": editor_sha, "editor_matches_c278_pin": editor_sha == PIN,
              "glb_sha256": hashlib.sha256((inputs / "exterior.glb").read_bytes()).hexdigest(),
              "sidecar_sha256": hashlib.sha256((inputs / "exterior.semantic.json").read_bytes()).hexdigest(),
              "runner_exit": code, "project_files_before": before, "project_files_after": after,
              "project_unchanged": before == {k: v for k, v in after.items() if k in before},
              "project_files_added": sorted(set(after) - set(before)), "ddc": "OntoKin-local/c283/ddc"}
    (out / "RUN-IMPORT.json").write_text(json.dumps(record, indent=1) + "\n", encoding="utf-8")
    print(json.dumps({k: record[k] for k in ("editor_matches_c278_pin", "runner_exit", "project_unchanged")}))
    return code


def runner_main(runner, argv) -> int:
    saved = sys.argv
    sys.argv = ["run_editor.py", *argv]
    try:
        return runner.main()
    finally:
        sys.argv = saved


if __name__ == "__main__":
    sys.exit(main())
