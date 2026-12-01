"""Counted phases of one edit and one instantiate of a parametric assembly (C279, TASK-009, DEC-007).

Drives the product in process, as the concise interface ``ontokin.author/0.2`` drives it: a ``create``
from the bundle, then one service ``edit`` request (level ``evaluated``) that carries either a
replaced literal (``edit``) or the two insertions of ``instantiate``, then one ``export`` request
(the delivery). Requests go to ``ParametricService`` with the ordinary budgets; no ceiling is
raised in the ``ordinary`` mode.

Counting is taken at the product's own function boundaries by wrapping attributes inside this
measuring process only; no product file changes. For each request it reports the service check's
counted ordinary operations (``_Check.operations``) and the elapsed time, exclusively by phase:

- ``prepare``: the runtime's ``apply_patches`` (preparing the candidate);
- ``validate``: the runtime's ``validate_revision``;
- ``comparison``: the service's ``_identity_gate`` (everything it calls, less nested phases above);
- ``deliver``: the export request's work (``_export`` and the validation before it);
- ``other``: the rest of the request.

Tessellation units are the parametric tessellation budget's ``units`` after each call of
``ontokin.parametric.entry.materialize``, summed by phase.

Modes: ``ordinary`` (the service's own budgets) and ``diagnosis`` (the service's operation and time
ceilings set to 10**9 inside this process, so that the phases after a stop at the ordinary ceiling
can be counted). A diagnosis run is labelled as one and never reported as a completed request.

    .venv/bin/python -B docs/engineering/stage3-first-shell-c279/measure/measure_edit.py \
        --bundle examples/authoring/static-assembly/bundle.json --output OUT.json [--mode diagnosis]
"""
from __future__ import annotations

import argparse
import contextlib
import json
import platform
import subprocess
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

PHASES = ("prepare", "validate", "comparison", "deliver")
PROTOCOL = "ontokin.agent/0.2"

# The fixture's meaningful edit and construction (TASK-009). The edit changes a delivered dimension
# of the four tires (their section width), the instantiate adds one placeable Block to the assembly.
EDIT = {"path": "exterior.tire_section_width", "value": "215[mm]"}
FOLLOW_UP_EDIT = {"path": "exterior.tire_section_width", "value": "225[mm]"}
INSTANTIATE = {"assembly": "exterior", "component": "Block", "name": "c279_probe_block",
               "offset": [0.0, 1.0, 0.0], "set": [{"param": "size", "value": "vec3(0.1[m], 0.05[m], 0.1[m])"}]}


class Counter:
    """Exclusive operations, time and tessellation units by phase for the current request."""

    def __init__(self):
        self.check = None
        self.stack: list[list] = []
        self.reset()

    def reset(self):
        self.ops = {p: 0 for p in PHASES}
        self.seconds = {p: 0.0 for p in PHASES}
        self.units = {p: 0 for p in PHASES}
        self.units_other = 0
        self.calls = {p: 0 for p in PHASES}
        self.compilations = {p: 0 for p in PHASES}
        self.compilations_other = 0

    def current(self):
        return self.stack[-1][0] if self.stack else None

    def operations(self):
        return 0 if self.check is None else self.check.operations

    def wrap(self, phase, function):
        counter = self

        def wrapped(*args, **kwargs):
            counter.calls[phase] += 1
            frame = [phase, counter.operations(), time.perf_counter(), 0, 0.0]
            counter.stack.append(frame)
            try:
                return function(*args, **kwargs)
            finally:
                ops = counter.operations() - frame[1]
                seconds = time.perf_counter() - frame[2]
                counter.stack.pop()
                counter.ops[phase] += ops - frame[3]
                counter.seconds[phase] += seconds - frame[4]
                if counter.stack:
                    counter.stack[-1][3] += ops
                    counter.stack[-1][4] += seconds
        wrapped.__wrapped__ = function
        return wrapped

    def materialized(self, function):
        counter = self

        def wrapped(compiler):
            try:
                return function(compiler)
            finally:
                units = getattr(getattr(compiler, "tessellation_budget", None), "units", 0)
                phase = counter.current()
                if phase is None:
                    counter.units_other += units
                    counter.compilations_other += 1
                else:
                    counter.units[phase] += units
                    counter.compilations[phase] += 1
        wrapped.__wrapped__ = function
        return wrapped


@contextlib.contextmanager
def instrumented(service, counter: Counter):
    from ontokin.parametric import entry
    runtime = service._runtime
    saved = []

    def patch(owner, name, replacement):
        saved.append((owner, name, owner.__dict__.get(name, None), name in owner.__dict__))
        setattr(owner, name, replacement)

    patch(runtime, "apply_patches", counter.wrap("prepare", runtime.apply_patches))
    patch(runtime, "validate_revision", counter.wrap("validate", runtime.validate_revision))
    patch(service, "_identity_gate", counter.wrap("comparison", service._identity_gate))
    patch(service, "_export", counter.wrap("deliver", service._export))
    original_make_check = service._make_check

    def make_check(task):
        check = original_make_check(task)
        counter.check = check
        return check
    patch(service, "_make_check", make_check)
    patch(entry, "materialize", counter.materialized(entry.materialize))
    try:
        yield
    finally:
        for owner, name, value, had in reversed(saved):
            if had:
                setattr(owner, name, value)
            else:
                delattr(owner, name)


def summarize(response: dict) -> dict:
    out = {"status": response.get("status"),
           "accepted_program_revision": response.get("accepted_program_revision"),
           "program_revision": response.get("program_revision")}
    diagnostics = response.get("diagnostics") or []
    if diagnostics:
        out["diagnostics"] = [{"code": d.get("code"), "category": d.get("category"),
                               "message": (d.get("message") or "")[:200],
                               "details": {k: v for k, v in (d.get("details") or {}).items()
                                           if k in ("budget", "limit", "consumed")}} for d in diagnostics[:3]]
    if response.get("protocol_error"):
        out["protocol_error"] = {k: response["protocol_error"].get(k) for k in ("code", "message")}
    return out


def counted(service, counter: Counter, request: dict) -> dict:
    counter.reset()
    counter.check = None
    start = time.perf_counter()
    response = service.handle(request)
    total = time.perf_counter() - start
    operations = counter.operations()
    phases = {p: {"operations": counter.ops[p], "seconds": round(counter.seconds[p], 4),
                  "tessellation_units": counter.units[p], "compilations": counter.compilations[p],
                  "calls": counter.calls[p]} for p in PHASES if counter.calls[p]}
    phase_ops = sum(v["operations"] for v in phases.values())
    phase_s = sum(v["seconds"] for v in phases.values())
    return {"request_id": request["request_id"], "operation": request["operation"], **summarize(response),
            "operations_total": operations, "elapsed_s": round(total, 4),
            "tessellation_units_total": sum(counter.units.values()) + counter.units_other,
            "phases": phases,
            "other": {"operations": operations - phase_ops, "seconds": round(total - phase_s, 4),
                      "tessellation_units": counter.units_other, "compilations": counter.compilations_other},
            "_response": response}


def edit_patches(service, project: str, base: str, change: dict) -> list:
    from ontokin.authoring.interface import AuthoringInterface
    interface = AuthoringInterface.__new__(AuthoringInterface)
    interface.service, interface.project = service, project
    interface._transport = service.handle
    interface.call_timeout = 600.0
    patch, _ = AuthoringInterface._target(interface, "measure-target:" + base.split(":")[-1][:16] + ":" + change["value"], 0, base, change["path"], change["value"])
    return [patch]


def instantiate_patches(service, project: str, base: str, args: dict) -> list:
    from ontokin.authoring.interface import AuthoringInterface
    patches, _ = AuthoringInterface._construction_patch(service.read_program(project, base), args)
    return patches


def run(bundle_path: Path, mode: str, store_dir: Path) -> dict:
    from ontokin.parametric.service import ParametricService
    from ontokin.parametric import DESTINATION
    bundle = json.loads(bundle_path.read_text(encoding="utf-8"))
    results = {}
    for case in ("edit", "instantiate"):
        service = ParametricService(store_dir / f"{case}.sqlite3")
        if mode == "diagnosis":
            limits = dict(service._protocol.MAX_BUDGETS)
            limits.update(max_operations=10 ** 9, max_elapsed_ms=10 ** 9)
            service._protocol.MAX_BUDGETS = limits
        counter = Counter()
        project = "measure-" + case
        try:
            with instrumented(service, counter):
                created = counted(service, counter, {"schema_version": PROTOCOL, "project_id": project,
                    "request_id": "create", "operation": "create", "bundle": bundle,
                    "expected_program_revision": None, "requested_level": "evaluated"})
                base = created["accepted_program_revision"]
                patches = (edit_patches(service, project, base, EDIT) if case == "edit"
                           else instantiate_patches(service, project, base, INSTANTIATE))
                request = {"schema_version": PROTOCOL, "project_id": project, "request_id": case,
                           "operation": "edit", "expected_program_revision": base,
                           "requested_level": "evaluated", "patches": patches}
                changed = counted(service, counter, request)
                steps = [created, changed]
                if changed["status"] == "succeeded":
                    revision = changed["accepted_program_revision"]
                    follow = counted(service, counter, {"schema_version": PROTOCOL, "project_id": project,
                        "request_id": case + "-follow-up", "operation": "edit", "expected_program_revision": revision,
                        "requested_level": "evaluated",
                        "patches": edit_patches(service, project, revision, FOLLOW_UP_EDIT)})
                    steps.append(follow)
                    final = follow["accepted_program_revision"] if follow["status"] == "succeeded" else revision
                    steps.append(counted(service, counter, {"schema_version": PROTOCOL, "project_id": project,
                        "request_id": case + "-export", "operation": "export", "program_revision": final,
                        "destination": DESTINATION}))
                else:
                    steps.append(counted(service, counter, {"schema_version": PROTOCOL, "project_id": project,
                        "request_id": case + "-export-base", "operation": "export", "program_revision": base,
                        "destination": DESTINATION}))
                for step in steps:
                    response = step.pop("_response")
                    if step["operation"] == "export" and response.get("status") == "succeeded":
                        step["glb"] = {k: response["result"].get(k) for k in ("sha256", "total_bytes")}
                results[case] = {"steps": steps, "base_revision": base}
        finally:
            service.close()
    return results


def git(*args) -> str:
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, check=True).stdout.strip()


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--bundle", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--mode", choices=("ordinary", "diagnosis"), default="ordinary")
    args = parser.parse_args(argv)
    if args.output.exists():
        parser.error("the output file must be new")
    from ontokin.agent import implementation_identity
    with tempfile.TemporaryDirectory(prefix="c279-measure-") as tmp:
        results = run(args.bundle, args.mode, Path(tmp))
    record = {
        "schema": "ontokin.c279.measure-edit/1",
        "mode": args.mode,
        "label": ("ordinary ceilings (100,000 operations, 30,000 ms)" if args.mode == "ordinary" else
                  "DIAGNOSIS: the service's operation and time ceilings set to 10**9 in this process; not a completed request"),
        "revision": git("rev-parse", "HEAD"),
        "worktree_clean": git("status", "--porcelain", "--untracked-files=no", "--", "ontokin") == "",
        "implementation": implementation_identity(),
        "bundle": str(args.bundle),
        "edit": EDIT, "follow_up_edit": FOLLOW_UP_EDIT, "instantiate": INSTANTIATE,
        "host": {"platform": platform.platform(), "machine": platform.machine(), "python": sys.version.split()[0]},
        "results": results,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(record, indent=1) + "\n", encoding="utf-8")
    for case, data in results.items():
        for step in data["steps"]:
            print(case, step["request_id"], step["status"], step["operations_total"], step["elapsed_s"],
                  {p: v["operations"] for p, v in step["phases"].items()}, step["other"]["operations"],
                  step["tessellation_units_total"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
