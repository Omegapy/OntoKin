"""Phase timing of the product's own GLB export (C277, REQ-025, DEC-014).

Drives the product in process and takes the time of each phase at the product's own function
boundaries, by wrapping module attributes inside this measuring process only; no product file
changes. Phases:

- ``compile_evaluate``: ``ontokin.program_runtime.compile_program`` (and, for the parametric
  route, the compiler's materialization is reported apart as ``tessellate``);
- ``tessellate``: ``ontokin.scene.box_mesh`` and ``ontokin.scene.sphere_mesh`` for primitives, and
  the parametric backend's ``tessellate`` when the parametric subpackage is present;
- ``sample_motion``: ``ontokin.scene.sampled_states``;
- ``scene_other``: the rest of ``ontokin.scene.build_scene``;
- ``encode``: ``ontokin.gltf._encode`` (or the parametric writer's encoder);
- ``validate``: ``ontokin.gltf._validate_export`` (or the parametric validity check);
- ``render``: not run by this harness; marked absent.

Times are exclusive (a phase's time excludes the phases nested inside it). ``other`` is the
measured total minus the phases. Two modes:

- ``service``: one ``create`` and one ``export`` request to ``ontokin.agent/0.2``'s program
  service with its ordinary budgets, as the concise interface sends them; the outcome is recorded
  as the service gives it, and no ceiling is raised;
- ``direct``: the same product functions called directly, outside the service's limit, so that
  phases after a stop at the ceiling are timed too. Labelled as such in the record.

A third run without timers records the harness's own overhead. Run from the repository root:

    .venv/bin/python -B docs/engineering/stage2-geometry-c277/measure/measure_export.py \
        --bundle examples/authoring/rack-100/bundle.json --output-dir ../OntoKin-local/c277/measures/NAME
"""
from __future__ import annotations

import argparse
import contextlib
import hashlib
import inspect
import json
import os
import platform
import subprocess
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

PHASES = ("compile_evaluate", "tessellate", "sample_motion", "scene_other", "encode", "validate", "render")


class Timers:
    """Exclusive per-phase timers with a call stack."""

    def __init__(self):
        self.exclusive = {phase: 0.0 for phase in PHASES}
        self.calls = {phase: 0 for phase in PHASES}
        self._stack: list[list] = []

    def wrap(self, phase, function):
        timers = self

        def step(call):
            frame = [phase, time.perf_counter(), 0.0]
            timers._stack.append(frame)
            try:
                return call()
            finally:
                elapsed = time.perf_counter() - frame[1]
                timers._stack.pop()
                timers.exclusive[phase] += elapsed - frame[2]
                if timers._stack:
                    timers._stack[-1][2] += elapsed

        def timed_generator(generator):
            # A generator's work runs while it is iterated: time each step as the same phase.
            while True:
                try:
                    item = step(lambda: next(generator))
                except StopIteration:
                    return
                yield item

        def timed(*args, **kwargs):
            timers.calls[phase] += 1
            result = step(lambda: function(*args, **kwargs))
            return timed_generator(result) if inspect.isgenerator(result) else result
        timed.__wrapped__ = function
        return timed


@contextlib.contextmanager
def installed(timers: Timers | None):
    """Wrap the product's phase functions in this process; restore them afterwards."""
    if timers is None:
        yield
        return
    from ontokin import gltf, program_runtime, scene
    targets = [(program_runtime, "compile_program", "compile_evaluate"),
               (scene, "box_mesh", "tessellate"), (scene, "sphere_mesh", "tessellate"),
               (scene, "sampled_states", "sample_motion"), (scene, "build_scene", "scene_other"),
               (gltf, "build_scene", "scene_other"),
               (gltf, "_encode", "encode"), (gltf, "_validate_export", "validate")]
    try:
        from ontokin.parametric import backend, delivery
        targets += [(backend, "tessellate", "tessellate"), (delivery, "encode_glb", "encode"),
                    (delivery, "check_validity", "validate")]
    except ImportError:
        pass
    saved = []
    for module, name, phase in targets:
        if hasattr(module, name):
            original = getattr(module, name)
            saved.append((module, name, original))
            setattr(module, name, timers.wrap(phase, original))
    try:
        yield
    finally:
        for module, name, original in reversed(saved):
            setattr(module, name, original)


def run_direct(bundle_data: dict, timers: Timers | None) -> dict:
    from ontokin.bundle import load_bundle
    from ontokin import program_runtime
    from ontokin.gltf import export_glb
    from ontokin.scene import ExportOptions
    bundle = load_bundle(bundle_data)
    start = time.perf_counter()
    with installed(timers):
        compiler = program_runtime.compile_program(bundle)
        artifact = export_glb(compiler.model, options=ExportOptions(helpers=False), source_uri=bundle.entry.filename,
                              source_sha256=bundle.entry.revision, target_contract="ontokin.glb/0.2")
    total = time.perf_counter() - start
    return {"outcome": "succeeded", "total_s": total, "glb_bytes": len(artifact.data),
            "glb_sha256": hashlib.sha256(artifact.data).hexdigest()}


def run_service(bundle_data: dict, timers: Timers | None, workdir: Path) -> dict:
    from ontokin.program_agent import ProgramAgentService
    service = ProgramAgentService(workdir / "store.sqlite3", protocol="ontokin.agent/0.2")
    try:
        created = service.handle({"schema_version": "ontokin.agent/0.2", "project_id": "measure",
                                  "request_id": "measure-create", "operation": "create", "bundle": bundle_data,
                                  "expected_program_revision": None, "requested_level": "evaluated"})
        if created["status"] != "succeeded":
            return {"outcome": "create_" + created["status"], "diagnostics": created.get("diagnostics")}
        revision = created["accepted_program_revision"]
        start = time.perf_counter()
        with installed(timers):
            response = service.handle({"schema_version": "ontokin.agent/0.2", "project_id": "measure",
                                       "request_id": "measure-export", "operation": "export",
                                       "program_revision": revision, "destination": "ontokin.glb/0.2",
                                       "options": {"helpers": False}})
        total = time.perf_counter() - start
        record = {"outcome": response["status"], "total_s": total}
        if response["status"] != "succeeded":
            record["diagnostics"] = [{k: d.get(k) for k in ("code", "category", "message")}
                                     for d in response.get("diagnostics") or []]
            record["protocol_error"] = response.get("protocol_error")
        else:
            record["glb_sha256"] = response["result"]["sha256"]
        return record
    finally:
        service.close()


def phase_record(timers: Timers, total: float) -> dict:
    measured = sum(timers.exclusive.values())
    phases = {}
    for phase in PHASES:
        phases[phase] = ({"status": "absent"} if timers.calls[phase] == 0 else
                         {"seconds": round(timers.exclusive[phase], 6), "calls": timers.calls[phase]})
    phases["other"] = {"seconds": round(total - measured, 6)}
    return phases


def git(*args) -> str:
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, check=True).stdout.strip()


def measure(bundle_path: Path, output_dir: Path, modes=("direct", "service"), repeat_overhead=True) -> dict:
    bundle_data = json.loads(bundle_path.read_text(encoding="utf-8"))
    record = {
        "schema": "ontokin.c277.export-phases/1",
        "bundle": str(bundle_path.relative_to(ROOT)) if bundle_path.is_relative_to(ROOT) else bundle_path.name,
        "bundle_sha256": hashlib.sha256(bundle_path.read_bytes()).hexdigest(),
        "revision": git("rev-parse", "HEAD"),
        "ontokin_tree": git("rev-parse", "HEAD:ontokin"),
        "pyproject_blob": git("rev-parse", "HEAD:pyproject.toml"),
        "python": platform.python_version(), "platform": platform.platform(), "machine": platform.machine(),
        "runs": {},
    }
    for mode in modes:
        timers = Timers()
        with tempfile.TemporaryDirectory(dir=output_dir) as work:
            result = (run_direct(bundle_data, timers) if mode == "direct" else
                      run_service(bundle_data, timers, Path(work)))
        if "total_s" in result:
            result["phases"] = phase_record(timers, result["total_s"])
        result["label"] = ("outside the service's limit: the product's functions called directly" if mode == "direct"
                           else "through ontokin.agent/0.2's export request with its ordinary budgets")
        record["runs"][mode] = result
    if repeat_overhead and "direct" in modes:
        plain = run_direct(bundle_data, None)
        record["runs"]["direct_without_timers"] = {"outcome": plain["outcome"], "total_s": plain["total_s"],
                                                   "glb_sha256": plain["glb_sha256"]}
        record["harness_overhead_s"] = record["runs"]["direct"]["total_s"] - plain["total_s"]
    return record


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Time the phases of the product's GLB export.")
    parser.add_argument("--bundle", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--mode", choices=("direct", "service", "both"), default="both")
    args = parser.parse_args(argv)
    output = args.output_dir.resolve()
    if output.is_relative_to(ROOT):
        print("The output directory must lie outside the checkout.", file=sys.stderr)
        return 2
    output.mkdir(parents=True, exist_ok=False)
    modes = ("direct", "service") if args.mode == "both" else (args.mode,)
    record = measure(args.bundle.resolve(), output, modes)
    text = json.dumps(record, indent=1, sort_keys=True)
    (output / "export-phases.json").write_text(text + "\n", encoding="utf-8")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
