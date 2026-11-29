"""Build the checking worker's Blender probe GLB (a labelled test fixture, never route evidence).

Runs ``probe_scene.py`` twice with the recorded Blender executable through the harness's recipe
(``harness/blender_env.py``: background, factory settings, offline, no autoexec, an isolated empty
environment), in new directories under the working output beside the clone, and keeps:

* ``fixtures/probe.glb``: the exported bytes (both runs must agree byte for byte);
* ``fixtures/probe-authored.json``: what the scene authored (Blender world matrices at the seven
  observation frames, local vertices, colors, custom properties) and the run record.

Usage: ``.venv/bin/python -I -B docs/engineering/localized-repair-c273/checks/make_probe.py``.
Standard library only; it imports no OntoKin product module and nothing of the Blender design.
"""
from __future__ import annotations

import datetime
import hashlib
import importlib.util
import json
from pathlib import Path
import sys

CHECKS = Path(__file__).resolve().parent
HARNESS = CHECKS.parent / "harness" / "blender_env.py"
MARKER = "C273-CHECKS-PROBE "


def blender_env():
    spec = importlib.util.spec_from_file_location("_c273_checks_blender_env", HARNESS)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def work_root(env) -> Path:
    root = env.checkout_root()
    base = root.parent.parent if root.parent.name == "OntoKin-worktrees" else root.parent
    return base / "OntoKin-local" / "c273" / "checks"


def run_once(env, blender: Path, work: Path) -> tuple[dict, bytes, dict]:
    out_dir, scratch = work / "output", work / "isolation"
    out_dir.mkdir(parents=True)
    result = env.run(blender, CHECKS / "probe_scene.py", [str(out_dir)], scratch, cwd=work)
    lines = [line for line in result.stdout.splitlines() if line.startswith(MARKER)]
    if result.returncode != 0 or len(lines) != 1:
        raise RuntimeError(f"probe run failed: exit {result.returncode}; stderr tail {result.stderr.splitlines()[-5:]}")
    log = json.loads(lines[0][len(MARKER):])
    raw = (out_dir / "probe.glb").read_bytes()
    labels = {str(blender): env.EXECUTABLE_LABEL, str(work): "<work>", str(CHECKS): "<checks>"}
    run = {"exit_status": result.returncode, "argv": env.labelled(env.command(blender, CHECKS / "probe_scene.py", [str(out_dir)]), labels),
           "environment": "harness/blender_env.isolated_env: PATH, a new HOME and TMPDIR, LANG and LC_ALL C, new empty BLENDER_USER_* directories",
           "glb": {"bytes": len(raw), "sha256": hashlib.sha256(raw).hexdigest()}}
    return log, raw, run


def main() -> int:
    env = blender_env()
    blender = env.default_blender()
    stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    base = work_root(env) / f"probe-{stamp}"
    logs, raws, runs = [], [], []
    for index in (1, 2):
        log, raw, run = run_once(env, blender, base / f"run-{index}")
        logs.append(log)
        raws.append(raw)
        runs.append(run)
    if raws[0] != raws[1]:
        raise RuntimeError("the two probe exports differ; the probe is not repeatable")
    fixtures = CHECKS / "fixtures"
    fixtures.mkdir(exist_ok=True)
    (fixtures / "probe.glb").write_bytes(raws[0])
    record = {"schema": "ontokin.c273.checks-probe/1",
              "label": "test fixture of the checking worker; not the keyed-rack assembly, no part of the design, never route evidence",
              "recorded_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
              "blender": {"label": env.EXECUTABLE_LABEL, "sha256": env.sha256_file(blender), "version": env.BLENDER_VERSION},
              "script": "docs/engineering/localized-repair-c273/checks/probe_scene.py",
              "script_sha256": hashlib.sha256((CHECKS / "probe_scene.py").read_bytes()).hexdigest(),
              "runs": runs, "repeatable": True, "working_output": f"../OntoKin-local/c273/checks/probe-{stamp}/",
              "authored": logs[0]}
    (fixtures / "probe-authored.json").write_text(json.dumps(record, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({"glb": runs[0]["glb"], "repeatable": True, "working_output": record["working_output"]}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
