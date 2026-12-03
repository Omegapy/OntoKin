"""The engineering measures of the arch-corrected shell's sessions and of its judged shell (C281, TASK-014, REQ-013;
C280's copy, with C279's unchanged counting harness ``stage3-first-shell-c279/measure/measure_edit.py``).

    .venv/bin/python -B docs/engineering/stage3-arch-correction-c281/measure/measure_sessions.py \
        --session DIR [--session DIR ...] --judged-bundle BUNDLE.json --output FILE

From each session's adapter log (``car/adapter.log``) and session record it computes the following:

- the time from each accepted edit or construction action to the next preview that delivered an image;
- the bytes of each kind of tool result against the interface's bound of 16,384 bytes;
- the number of tool round trips of the construction and of each declared edit.

From the judged revision's bundle, compiled in this process, it computes the number of distinct geometry
recipes, the parts and the triangles, the tessellation units and the memory estimate, and the GLB's size,
each against the tessellation budget's limits. With the counting harness of measure_edit.py it also counts
the ordinary operations and tessellation units of one construction action, one edit and one delivery on
the starting project (examples/authoring/arch-corrected-shell), through the service as the interface drives it,
each body component bound as the prepared project intends (``checks/shell_source.py``'s ``bound``).

These are engineering measurements on one host with one model. They are not a scale limit, a benchmark
or an advantage.
"""
from __future__ import annotations

import argparse
import importlib.util
import json
from pathlib import Path
import sys
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
for path in (str(ROOT), str(HERE.parent / "checks")):
    if path not in sys.path:
        sys.path.insert(0, path)
import shell_source  # noqa: E402
RESULT_BOUND = 16384
SHELL = ROOT / "examples/authoring/arch-corrected-shell/bundle.json"
HARNESS = ROOT / "docs/engineering/stage3-first-shell-c279/measure/measure_edit.py"


def harness():
    spec = importlib.util.spec_from_file_location("c279_measure_edit", HARNESS)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def session_measures(directory: Path) -> dict:
    log = directory / "car" / "adapter.log"
    entries = [json.loads(line) for line in log.read_text(encoding="utf-8").splitlines() if line.strip()] if log.exists() else []
    calls = [e for e in entries if e.get("event") == "tool-call"]
    by_tool = {}
    for c in calls:
        kind = by_tool.setdefault(c["tool"], {"calls": 0, "max_result_bytes": 0, "max_seconds": 0.0, "images": 0})
        kind["calls"] += 1
        kind["max_result_bytes"] = max(kind["max_result_bytes"], c.get("result_bytes") or 0)
        kind["max_seconds"] = max(kind["max_seconds"], c.get("duration_s") or 0.0)
        kind["images"] += 1 if c.get("image_bytes") else 0
    for kind in by_tool.values():
        kind["within_bound"] = kind["max_result_bytes"] <= RESULT_BOUND
    latencies, pending = [], None
    for c in calls:
        if c["tool"] in ("edit", "instantiate") and c.get("outcome") == "accepted":
            pending = c
        elif c["tool"] == "preview" and c.get("image_bytes") and pending is not None:
            latencies.append({"after": pending["tool"], "seconds_from_answer_to_image": round(c["t"] - pending["t"], 3),
                              "preview_call_seconds": c.get("duration_s")})
            pending = None
    record = json.loads((directory / "SESSION-RECORD.json").read_text(encoding="utf-8")) if (directory / "SESSION-RECORD.json").exists() else {}
    return {"session": record.get("session"), "name": record.get("name"), "tool_calls": len(calls), "by_tool": by_tool,
            "edit_to_preview": latencies, "accepted_actions": sum(1 for c in calls if c.get("outcome") == "accepted"),
            "seconds": record.get("seconds")}


def shell_measures(bundle_path: Path) -> dict:
    from ontokin.bundle import load_bundle
    from ontokin import program_runtime
    from ontokin.parametric import (MAX_GLB_BYTES, MAX_TESSELLATION_MEMORY_BYTES, MAX_TESSELLATION_UNITS,
                                    MAX_TRIANGLES_PER_SCENE)
    from ontokin.parametric.delivery import build_glb
    from ontokin.parametric.entry import recipe_key
    program = load_bundle(json.loads(bundle_path.read_text(encoding="utf-8")))
    compiler = program_runtime.compile_program(program, profile="parametric-0.1")
    recipes = {recipe_key(o.geometry) for o in compiler.model.objects.values()
               if isinstance(o.geometry, dict) and o.geometry.get("kind") == "parametric"}
    budget = compiler.tessellation_budget
    glb, _ = build_glb(compiler, program_revision=program.program_revision, entry_sha256=program.entry.revision)
    return {"program_revision": program.program_revision, "parts": len(compiler.model.objects),
            "parametric_parts": len(compiler.parametric_meshes), "distinct_recipes": len(recipes),
            "triangles": budget.triangles, "triangle_limit": MAX_TRIANGLES_PER_SCENE,
            "tessellation_units": budget.units, "unit_limit": MAX_TESSELLATION_UNITS,
            "memory_estimate_bytes": budget.memory, "memory_limit": MAX_TESSELLATION_MEMORY_BYTES,
            "glb_bytes": len(glb), "glb_limit": MAX_GLB_BYTES}


def counted_actions() -> dict:
    """One instantiate, one edit and one delivery on the starting project, counted as measure_edit.py counts."""
    m = harness()
    from ontokin.parametric.service import ParametricService
    from ontokin.parametric import DESTINATION, entry
    from ontokin.authoring.interface import AuthoringInterface
    bundle = json.loads(SHELL.read_text(encoding="utf-8"))
    entry.MEMO.clear()
    out = {}
    with tempfile.TemporaryDirectory(prefix="c281-measures-") as tmp:
        service = ParametricService(Path(tmp) / "store")
        counter = m.Counter()
        try:
            with m.instrumented(service, counter):
                created = m.counted(service, counter, {"schema_version": m.PROTOCOL, "project_id": "car", "request_id": "create",
                                                       "operation": "create", "bundle": bundle, "expected_program_revision": None,
                                                       "requested_level": "evaluated"})
                revision = created["accepted_program_revision"]
                for component, params in ((cls, shell_source.bound(cls)) for cls in ("RearBody", "Cabin", "FrontBody")):
                    patches, _ = AuthoringInterface._construction_patch(service.read_program("car", revision), {
                        "assembly": "car", "component": component, "name": component.lower(), "offset": [0.0, 0.0, 0.0],
                        "set": [{"param": p, "value": f"car.{p}"} for p in params]})
                    step = m.counted(service, counter, {"schema_version": m.PROTOCOL, "project_id": "car", "request_id": component,
                                                        "operation": "edit", "expected_program_revision": revision,
                                                        "requested_level": "evaluated", "patches": patches})
                    step.pop("_response")
                    out["instantiate " + component] = step
                    revision = step["accepted_program_revision"]
                patches = m.edit_patches(service, "car", revision, {"path": "car.wheelbase", "value": "2700[mm]"})
                step = m.counted(service, counter, {"schema_version": m.PROTOCOL, "project_id": "car", "request_id": "edit",
                                                    "operation": "edit", "expected_program_revision": revision,
                                                    "requested_level": "evaluated", "patches": patches})
                step.pop("_response")
                out["edit car.wheelbase"] = step
                revision = step["accepted_program_revision"]
                step = m.counted(service, counter, {"schema_version": m.PROTOCOL, "project_id": "car", "request_id": "export",
                                                    "operation": "export", "program_revision": revision, "destination": DESTINATION})
                step.pop("_response")
                out["export"] = step
        finally:
            service.close()
    return {"note": "a fresh process memo at the start; ordinary ceilings 100,000 operations and 30,000 ms per request",
            "requests": out}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--session", type=Path, action="append", default=[])
    parser.add_argument("--judged-bundle", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args(argv)
    record = {"schema": "ontokin.c281.measures/1",
              "label": "engineering measurements on one host (the owner's Mac) with one model; not a scale limit, a benchmark or an advantage",
              "sessions": [session_measures(d) for d in args.session], "counted_actions": counted_actions()}
    if args.judged_bundle:
        record["judged_shell"] = shell_measures(args.judged_bundle)
    args.output.write_text(json.dumps(record, indent=1, default=str) + "\n", encoding="utf-8")
    print(json.dumps({k: v for k, v in record.items() if k != "counted_actions"}, default=str)[:1500])
    return 0


if __name__ == "__main__":
    sys.exit(main())
