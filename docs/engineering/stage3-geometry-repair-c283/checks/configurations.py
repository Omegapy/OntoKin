"""The complete exterior at the configurations (C283, TASK-016; REQ-005, REQ-016, REQ-023, REQ-025).

C283's copy of C282's ``checks/configurations.py``, which keeps its bytes. C283 changes: the configuration ``crown60``
(2,600 mm, 1,450 mm, 140 mm, a crown clearance of 60 mm: the earlier shell's, C281's S281) is added to ``CONFIGURATIONS``
and ``BRANCHES``; the materials of the subset include the floor closures (``floor-closure``), which bind the paint; the
module's functions are used by ``checks/readiness_sequence.py``, whose ``main`` is the sequence (this module's ``main``
is C282's, kept for comparison, without row SL). Exterior and project: C283's ``checks/exterior_source.py``
(``examples/authoring/closed-exterior``). C282's description follows.

C282's adaptation of C281's ``checks/configurations.py``, which keeps its bytes. C281 wrote each configuration
as an engineering copy; here a scripted client assembles the exterior through the concise interface, in process
(``AuthoringInterface``), as the model would (REQ-021, TASK-021):

1. **Build.** ``create`` of the starting project ``examples/authoring/static-exterior`` (``exterior_source.starting()``)
   in a new store, then the 14 ``instantiate`` actions of ``exterior_source.instantiate_plan()``: configuration
   ``start``. On one line of revisions in the same store, DEC-009's exercises: ``edit`` of the wheelbase (``ex1``); four
   ``replace`` actions, each wheel set by ``WheelSetDished`` under the name ``<wheel>_dished`` (``ex2``); the paint
   (``ex3``); the invalid height ``1500`` (refused) and its recovery ``1500[mm]`` (``ex4``); the ground clearance sent
   against the starting revision (refused as stale), ``state``, then sent against the accepted one (``ex5``). The
   other configurations (``crown20``, ``crown85``, ``low``, ``high``) start from ``start``'s accepted source in stores of
   their own and are reached by ``edit`` (and the four ``replace`` actions for the variant wheels). Every action runs
   under C279's unchanged counting harness (``stage3-first-shell-c279/measure/measure_edit.py``) in its ordinary mode,
   through the interface's transport: each service request's counted operations, elapsed time and tessellation units,
   and each tool result's size.
2. **Preservation (row PR).** After each exercise, ``compare_revisions.judge`` compares the revision before and after
   by store read and by delivered mesh against the exercise's declaration (``evidence/EXERCISE-DECLARATIONS.json``).
3. **Judging, at each configuration**, from the accepted source of its revision (read from its store):
   - row DL: two fresh deliveries through the interface in new stores, byte-identical, the sidecar naming its GLB and
     the revision, and equal to the GLB the building store exported for that revision;
   - C279's ``check_delivery.check_dir`` (unchanged): the independent GLB checker with normals (T8, T9) and free edges,
     the deviation bound against 1.0 mm, the Khronos validator with the Three.js loader (Node 22, the pinned packages
     of TOOLS);
   - the shape rows of ``tools/parametric_shape_check.py`` with ``checks/exterior_declaration.py`` computed from the
     configuration's own named dimensions (read back with ``inspect``): E1, E2, B1, B2, S1, O1, O2, G1, G2, SI;
   - the rows that read the delivered GLB (``checks/mesh_rows.py``): GZ, LP, SB (and SB on the sidecar's curves), T3,
     the arch's mesh probe (B2), E1 on every delivered body position, ID; the replaced wheels' identities against
     ``start``'s; the materials of the subset (DEC-006) against the configuration's paint;
   - row RS: each action's counted operations and elapsed time (and the fresh delivery's create and export), each
     beside the ordinary ceiling of 100,000 operations and 30,000 ms; tessellation units, triangles per scene and of
     the largest geometry, mesh memory (the product's own counter), the GLB's size, the largest tool result, each
     beside its unchanged limit.
4. (C282's row SL, ``--slot``, is not in C283's copy: CB and CV replace it.)

Outputs go to NEW_DIR/<configuration>/ (outside Git); the record keeps each row's verdict and figures.
"""
from __future__ import annotations

import argparse
import concurrent.futures
import hashlib
import importlib.util
import json
from pathlib import Path
import sqlite3
import subprocess
import sys
import tempfile
import threading
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
C279_CHECKS = ROOT / "docs/engineering/stage3-first-shell-c279/checks"
HARNESS = ROOT / "docs/engineering/stage3-first-shell-c279/measure/measure_edit.py"
for path in (str(ROOT), str(HERE)):
    if path not in sys.path:
        sys.path.insert(0, path)
import compare_revisions  # noqa: E402
import exercise_declarations  # noqa: E402
import exterior_declaration  # noqa: E402
import exterior_source  # noqa: E402
import mesh_rows  # noqa: E402

PAINTS = {"starting": exterior_source.PAINT_DEFAULT, "exercise 3": exercise_declarations.PAINT_AFTER}
# CONFIGURATIONS.md, "The configurations", in its order (wheelbase, overall height, ground clearance and arch crown
# clearance in millimetres).
CONFIGURATIONS = (
    {"name": "start", "wheelbase": 2600, "overall_height": 1450, "ground_clearance": 140, "arch_crown_clearance": 45,
     "wheels": "WheelSet", "paint": "starting"},
    {"name": "ex1", "wheelbase": 2700, "overall_height": 1450, "ground_clearance": 140, "arch_crown_clearance": 45,
     "wheels": "WheelSet", "paint": "starting"},
    {"name": "ex2", "wheelbase": 2700, "overall_height": 1450, "ground_clearance": 140, "arch_crown_clearance": 45,
     "wheels": "WheelSetDished", "paint": "starting"},
    {"name": "ex3", "wheelbase": 2700, "overall_height": 1450, "ground_clearance": 140, "arch_crown_clearance": 45,
     "wheels": "WheelSetDished", "paint": "exercise 3"},
    {"name": "ex4", "wheelbase": 2700, "overall_height": 1500, "ground_clearance": 140, "arch_crown_clearance": 45,
     "wheels": "WheelSetDished", "paint": "exercise 3"},
    {"name": "ex5", "wheelbase": 2700, "overall_height": 1500, "ground_clearance": 150, "arch_crown_clearance": 45,
     "wheels": "WheelSetDished", "paint": "exercise 3"},
    {"name": "crown20", "wheelbase": 2600, "overall_height": 1450, "ground_clearance": 140, "arch_crown_clearance": 20,
     "wheels": "WheelSet", "paint": "starting"},
    {"name": "crown85", "wheelbase": 2600, "overall_height": 1450, "ground_clearance": 140, "arch_crown_clearance": 85,
     "wheels": "WheelSet", "paint": "starting"},
    {"name": "low", "wheelbase": 2550, "overall_height": 1420, "ground_clearance": 130, "arch_crown_clearance": 45,
     "wheels": "WheelSetDished", "paint": "starting"},
    {"name": "high", "wheelbase": 2750, "overall_height": 1520, "ground_clearance": 160, "arch_crown_clearance": 45,
     "wheels": "WheelSetDished", "paint": "starting"},
    {"name": "crown60", "wheelbase": 2600, "overall_height": 1450, "ground_clearance": 140, "arch_crown_clearance": 60,
     "wheels": "WheelSet", "paint": "starting"},
)
LINE = ("ex1", "ex2", "ex3", "ex4", "ex5")         # DEC-009's line of revisions, in one store
BRANCHES = ("crown20", "crown85", "low", "high", "crown60")   # each from start's accepted source, in a store of its own
PROJECT = "car"
WHEELS = tuple(name for name, *_ in exterior_source.WHEEL_PLACES)
DIMENSIONS = ("wheelbase", "front_overhang", "rear_overhang", "body_width", "overall_height", "ground_clearance",
              "tire_radius", "arch_crown_clearance", "arch_minimum_clearance", "front_track", "rear_track",
              "hub_height", "front_axle_station", "rear_axle_station", "tire_section_width", "paint")
CEILING = {"max_operations": 100_000, "max_elapsed_ms": 30_000}   # the ordinary ceiling (REQ-032), unchanged
MAX_RESULT_BYTES = 16_384                                          # the interface's bound on a tool result, unchanged
CALL_TIMEOUT_S = 600
NODE = "/opt/homebrew/opt/node@22/bin/node"
OUTSET_M = exterior_source.OUTSET


def load(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def tool(name: str):
    return load(ROOT / "tools" / f"{name}.py", f"c283_{name}")


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def by_name(name: str) -> dict:
    return next(c for c in CONFIGURATIONS if c["name"] == name)


def stored_bundle(store: Path, revision: str) -> dict:
    db = sqlite3.connect(f"file:{store / 'program-agent.sqlite3'}?mode=ro", uri=True)
    try:
        raw = db.execute("SELECT raw FROM sources WHERE project_id=? AND revision=?", (PROJECT, revision)).fetchone()[0]
    finally:
        db.close()
    return json.loads(raw)


# -- the scripted client ----------------------------------------------------------------------------
class Client:
    """The concise interface in process, with C279's counting harness on its transport."""

    def __init__(self, store: Path, outputs: Path, bundle: dict | None = None):
        from ontokin.authoring.interface import AuthoringInterface, SERVICE_PROTOCOL
        self.m = load(HARNESS, "c279_measure_edit")
        self.ui = AuthoringInterface(store, PROJECT, outputs, call_timeout=CALL_TIMEOUT_S, profile="parametric-0.1")
        self.counter = self.m.Counter()
        self.lock = threading.Lock()
        self.requests: list[dict] = []
        self.actions: list[dict] = []
        service = self.ui.service

        def transport(request):
            with self.lock:
                counted = self.m.counted(service, self.counter, request)
            self.requests.append({k: counted[k] for k in ("request_id", "operation", "status", "operations_total",
                                                           "elapsed_s", "tessellation_units_total")})
            return counted["_response"]
        self.ui._transport = transport
        self._instrumented = self.m.instrumented(service, self.counter)
        self._instrumented.__enter__()
        if bundle is not None:
            started = len(self.requests)
            t = time.perf_counter()
            response = transport({"schema_version": SERVICE_PROTOCOL, "project_id": PROJECT, "request_id": "author-create",
                                  "operation": "create", "bundle": bundle, "expected_program_revision": None,
                                  "requested_level": "evaluated"})
            if response["status"] != "succeeded":
                raise RuntimeError(f"create failed: {response.get('diagnostics')}")
            self._record("create", "create (host)", {}, {"outcome": "accepted"}, started, t)

    def close(self):
        self._instrumented.__exit__(None, None, None)
        self.ui.close()

    def accepted(self) -> str:
        return self.ui.accepted()

    def _record(self, label, operation, args, result, started, t):
        from ontokin.authoring.interface import compact
        requests = self.requests[started:]
        row = {"label": label, "operation": operation, "outcome": result.get("outcome"), "reason": result.get("reason"),
               "elapsed_s": round(time.perf_counter() - t, 3), "result_bytes": len(compact(result)),
               "requests": requests,
               "largest_request_operations": max((r["operations_total"] for r in requests), default=0),
               "largest_request_elapsed_ms": round(1000 * max((r["elapsed_s"] for r in requests), default=0.0), 1),
               "tessellation_units": sum(r["tessellation_units_total"] for r in requests)}
        row["within_ceiling"] = (row["largest_request_operations"] <= CEILING["max_operations"]
                                 and row["largest_request_elapsed_ms"] <= CEILING["max_elapsed_ms"])
        row["result_within_bound"] = row["result_bytes"] <= MAX_RESULT_BYTES
        if result.get("diagnostics"):
            row["diagnostics"] = result["diagnostics"].get("items", [])[:3]
        self.actions.append(row)
        return row

    def act(self, label: str, operation: str, args: dict, base: str | None = None) -> dict:
        args = dict(args)
        if operation in ("edit", "instantiate", "replace"):
            args.setdefault("request_id", f"{label}-{len(self.actions)}")
            args.setdefault("expected_revision", base or self.accepted())
        started, t = len(self.requests), time.perf_counter()
        result = self.ui.call(operation, args)
        if result.get("outcome") == "accepted":
            self.ui.glb_bytes(result["edit_revision"], timeout=CALL_TIMEOUT_S)   # the edit's export, finished
        self._record(label, operation, {k: v for k, v in args.items() if k != "set"}, result, started, t)
        self.actions[-1]["arguments"] = {k: v for k, v in args.items() if k not in ("request_id",)}
        return result


def _accept(result: dict, what: str) -> str:
    if result.get("outcome") != "accepted":
        raise RuntimeError(f"{what} was not accepted: {json.dumps(result)[:1500]}")
    return result["edit_revision"]


def set_values(config: dict, current: dict | None = None) -> list:
    """The edits of car's authored values that take a configuration from ``current`` (default: start)."""
    current = current or by_name("start")
    out = []
    for key in ("wheelbase", "overall_height", "ground_clearance", "arch_crown_clearance"):
        if config[key] != current[key]:
            out.append({"path": f"car.{key}", "value": f"{config[key]}[mm]"})
    if config["paint"] != current["paint"]:
        out.append({"path": "car.paint", "value": PAINTS[config["paint"]]})
    return out


def replace_wheels(client: Client, label: str) -> str:
    revision = None
    for wheel in WHEELS:
        revision = _accept(client.act(label, "replace", {"assembly": "car", "part": wheel, "component": "WheelSetDished",
                                                         "name": f"{wheel}_dished", "set": []}), f"replace {wheel}")
    return revision


def build_start(work: Path) -> dict:
    _, bundle = exterior_source.bundle(exterior_source.starting())
    client = Client(work / "line" / "store", work / "line" / "outputs", bundle)
    try:
        created = client.accepted()
        for action in exterior_source.instantiate_plan():
            _accept(client.act("start", "instantiate", action), f"instantiate {action['name']}")
        start = client.accepted()
        snap = compare_revisions.snapshot(client.ui, start)
    finally:
        client.close()
    return {"store": str(work / "line" / "store"), "created": created, "start": start, "actions": client.actions,
            "snapshot": snap}


def build_line(work: Path, start: dict) -> dict:
    """DEC-009's exercises on one line of revisions, from start, in the building store."""
    client = Client(Path(start["store"]), work / "line" / "outputs-line")
    declarations = exercise_declarations.declarations()["exercises"]
    revisions, preservation, refusals = {"start": start["start"]}, {}, {}
    previous = start["snapshot"]
    try:
        for name in LINE:
            config = by_name(name)
            if name == "ex2":
                revision = replace_wheels(client, name)
            elif name == "ex4":
                before = client.accepted()
                invalid = client.act(name, "edit", {"set": [{"path": "car.overall_height", "value": "1500"}]})
                refusals["ex4 invalid"] = {"outcome": invalid.get("outcome"), "reason": invalid.get("reason"),
                                           "diagnostics": (invalid.get("diagnostics") or {}).get("items"),
                                           "accepted_unchanged": client.accepted() == before,
                                           "source_unchanged": stored_bundle(Path(start["store"]), before)
                                           == stored_bundle(Path(start["store"]), client.accepted())}
                revision = _accept(client.act(name, "edit", {"set": set_values(config, by_name("ex3"))}), name)
            elif name == "ex5":
                before = client.accepted()
                stale = client.act(name, "edit", {"set": set_values(config, by_name("ex4"))}, base=start["start"])
                state = client.act(name, "state", {})
                refusals["ex5 stale"] = {"outcome": stale.get("outcome"), "reason": stale.get("reason"),
                                         "names_current": (stale.get("accepted_revision") == before),
                                         "accepted_unchanged": client.accepted() == before,
                                         "state_accepted_revision": state.get("accepted_revision")}
                revision = _accept(client.act(name, "edit", {"set": set_values(config, by_name("ex4"))},
                                              base=state.get("accepted_revision")), name)
            else:
                prior = by_name(LINE[LINE.index(name) - 1]) if name != "ex1" else by_name("start")
                revision = _accept(client.act(name, "edit", {"set": set_values(config, prior)}), name)
            revisions[name] = revision
            snap = compare_revisions.snapshot(client.ui, revision)
            number = LINE.index(name) + 1
            declaration = next(e for e in declarations if e["exercise"] == number)
            preservation[f"exercise {number}"] = compare_revisions.judge(previous, snap, declaration)
            previous = snap
    finally:
        client.close()
    return {"revisions": revisions, "actions": client.actions, "preservation": preservation, "refusals": refusals}


def build_branch(name: str, work: Path, start: dict) -> dict:
    config = by_name(name)
    bundle = stored_bundle(Path(start["store"]), start["start"])
    client = Client(work / name / "store", work / name / "outputs", bundle)
    try:
        revision = _accept(client.act(name, "edit", {"set": set_values(config)}), name)
        if config["wheels"] == "WheelSetDished":
            revision = replace_wheels(client, name)
    finally:
        client.close()
    return {"store": str(work / name / "store"), "revision": revision, "actions": client.actions}


def pr_control(work: Path, start: dict, line: dict) -> dict:
    """PR's control: exercise 1's revision with one must-stay part (the tail lamps) moved 1 mm by an edit of its
    offset, judged against exercise 1's declaration from start; it must fail on that part."""
    bundle = stored_bundle(Path(start["store"]), line["revisions"]["ex1"])
    client = Client(work / "pr-control" / "store", work / "pr-control" / "outputs", bundle)
    try:
        moved = client.act("pr-control", "edit", {"set": [{"path": "car.tail_lamps.offset",
                                                             "value": "vec3(0[m], 0[m], 1[mm])"}]})
        revision = _accept(moved, "the tail lamps' offset")
        snap = compare_revisions.snapshot(client.ui, revision)
    finally:
        client.close()
    declaration = next(e for e in exercise_declarations.declarations()["exercises"] if e["exercise"] == 1)
    result = compare_revisions.judge(start["snapshot"], snap, declaration)
    tail = result["objects"].get("tail_lamps", {})
    return {"control": "exercise 1 with the tail lamps' offset edited by 1 mm, judged against exercise 1",
            "failed": not result["passed"], "tail_lamps": {k: tail.get(k) for k in ("declared", "changed", "matches", "mesh")},
            "summary": result["summary"]}


# -- judging a configuration ------------------------------------------------------------------------
def deliver(bundle: dict, work: Path) -> dict:
    """A fresh delivery through the interface in a new store: the GLB, the sidecar, the dimensions, the gaps."""
    client = Client(work / "store", work / "outputs", bundle)
    try:
        ui = client.ui
        revision = client.accepted()
        started, t = len(client.requests), time.perf_counter()
        glb = Path(ui.call("artifact", {"kind": "glb"})["handle"]["path"]).read_bytes()
        side = Path(ui.call("artifact", {"kind": "semantic"})["handle"]["path"]).read_bytes()
        client._record("deliver", "artifact (glb, semantic)", {}, {"outcome": "delivered"}, started, t)
        car = ui.call("inspect", {"selector": {"path": "car"}, "fields": ["parameters"]})["items"][0]["parameters"]
        values = {p["name"]: p["value"] for p in car if p["name"] in DIMENSIONS}
        gaps = {}
        for part in ("front_bumper", "rear_bumper"):
            item = ui.call("inspect", {"selector": {"path": f"car.{part}"}, "fields": ["parameters"]})
            gaps[part] = next(p["value"] for p in item["items"][0]["parameters"] if p["name"] == "closure_gap")
    finally:
        client.close()
    return {"revision": revision, "glb": glb, "sidecar": side, "values": values, "gaps": gaps, "actions": client.actions}


def resources(bundle: dict, glb: bytes) -> dict:
    """The product's own tessellation counter for the scene, beside its limits; triangles read from the GLB."""
    from ontokin.bundle import load_bundle
    from ontokin import program_runtime
    from ontokin.parametric import (MAX_TESSELLATION_UNITS, MAX_TRIANGLES_PER_SCENE, MAX_TRIANGLES_PER_GEOMETRY,
                                    MAX_TESSELLATION_MEMORY_BYTES, MAX_GLB_BYTES)
    from ontokin.parametric.delivery import build_glb
    program = load_bundle(bundle)
    compiler = program_runtime.compile_program(program, profile="parametric-0.1")
    build_glb(compiler, program_revision=program.program_revision, entry_sha256=program.entry.revision)
    counter = compiler.tessellation_budget
    document, _ = mesh_rows.read_glb(glb)
    per_mesh = {}
    for node in document["nodes"]:
        if "mesh" in node:
            per_mesh[node.get("name")] = sum(document["accessors"][p["indices"]]["count"] // 3
                                             for p in document["meshes"][node["mesh"]]["primitives"])
    largest = max(per_mesh, key=per_mesh.get)
    out = {"tessellation_units": counter.units, "units_limit": MAX_TESSELLATION_UNITS,
           "triangles_scene": counter.triangles, "triangles_scene_limit": MAX_TRIANGLES_PER_SCENE,
           "triangles_scene_in_glb": sum(per_mesh.values()),
           "largest_geometry": largest, "largest_geometry_triangles": per_mesh[largest],
           "triangles_per_geometry_limit": MAX_TRIANGLES_PER_GEOMETRY,
           "mesh_memory_bytes": counter.memory, "memory_limit": MAX_TESSELLATION_MEMORY_BYTES,
           "glb_bytes": len(glb), "glb_limit": MAX_GLB_BYTES}
    out["within_limits"] = (out["tessellation_units"] <= out["units_limit"] and out["triangles_scene"] <= out["triangles_scene_limit"]
                            and out["largest_geometry_triangles"] <= out["triangles_per_geometry_limit"]
                            and out["mesh_memory_bytes"] <= out["memory_limit"] and out["glb_bytes"] <= out["glb_limit"])
    return out


def material_rows(glb: bytes, paint: str) -> dict:
    """DEC-006's subset as delivered: the panels and strips in the configuration's paint, the glazing glass, the head
    lamps lamp-clear and the tail lamps lamp-red, each with its declared factors (exterior_source's materials)."""
    import re

    def factors(text):
        m = re.search(r'material\("([\w-]+)", (?:rgba\(([^)]*)\)|self\.paint), ([\d.]+), ([\d.]+)\)', text)
        colour = [float(v) for v in m.group(2).split(",")] if m.group(2) else compare_revisions.parse_value(paint)
        return m.group(1), colour, float(m.group(3)), float(m.group(4))
    want = {cls: factors(exterior_source.PAINT) for cls in mesh_rows.PANELS + (mesh_rows.STRIP, "floor-closure")}
    want.update({cls: factors(exterior_source.GLASS) for cls in mesh_rows.GLAZING})
    want["head-lamp"] = factors(exterior_source.LAMP_CLEAR)
    want["tail-lamp"] = factors(exterior_source.LAMP_RED)
    rows = []
    for node in mesh_rows.nodes(glb):
        if node.cls not in want or not node.primitives:
            continue
        name, colour, metallic, roughness = want[node.cls]
        got = [p["material"] for p in node.primitives]
        ok = all(m and m.get("name") == name and m["pbrMetallicRoughness"].get("baseColorFactor") == colour
                 and m["pbrMetallicRoughness"].get("metallicFactor") == metallic
                 and m["pbrMetallicRoughness"].get("roughnessFactor") == roughness
                 and not any(k in m for k in ("emissiveFactor", "emissiveTexture", "alphaMode", "extensions"))
                 for m in got)
        rows.append({"node": node.name, "material": name, "passed": ok,
                     **({} if ok else {"delivered": got, "declared": [name, colour, metallic, roughness]})})
    return {"rows": rows, "passed": bool(rows) and all(r["passed"] for r in rows)}


def compact_row(row: dict) -> dict:
    keep = ("row", "name", "passed", "measured", "expected", "departure", "max_distance_m", "tolerance",
            "smallest_ratio", "largest_angle_deg", "largest_departure_m", "half_gap_m", "columns_not_monotone",
            "outward_signs", "sections_not_covered_once", "reason", "measured_min", "measured_max")
    out = {k: row[k] for k in keep if k in row}
    if row.get("failures"):
        out["failures"] = row["failures"][:12]
    return out


def judge_config(name: str, bundle_path: str, built_glb_sha: str | None, start_wheels: dict, output_dir: str,
                 tools_dir: str, config: dict | None = None) -> dict:
    """Judge one configuration. ``config`` defaults to CONFIGURATIONS.md's entry of that name; the judged sessions'
    revisions (checks/judged_checks.py) pass their own, whose ``replaced`` maps each replaced wheel to the name the
    model gave its successor (a wheel not in the map must still be the starting ``WheelSet``), and whose
    ``wheel_parts`` names the wheel sets as the model placed them (default: the prepared plan's names)."""
    started = time.time()
    config = config or by_name(name)
    bundle = json.loads(Path(bundle_path).read_text(encoding="utf-8"))
    target = Path(output_dir) / name
    target.mkdir(parents=True, exist_ok=True)
    from ontokin.parametric import entry
    entry.MEMO.clear()
    with tempfile.TemporaryDirectory(prefix=f"c283-{name}-") as tmp:
        first = deliver(bundle, Path(tmp) / "first")
        second = deliver(bundle, Path(tmp) / "second")
    glb, side = first["glb"], first["sidecar"]
    (target / "exterior.glb").write_bytes(glb)
    (target / "exterior.semantic.json").write_bytes(side)
    sidecar = json.loads(side)
    values = dict(first["values"])
    values["closure_gap"] = first["gaps"]["front_bumper"]
    declaration = exterior_declaration.declaration(sidecar, values)
    (target / "declaration.json").write_text(json.dumps(declaration, indent=1) + "\n", encoding="utf-8")
    check_delivery = load(C279_CHECKS / "check_delivery.py", "c279_check_delivery")
    delivery = check_delivery.check_dir(target, Path(NODE), Path(tools_dir).resolve())
    (target / "delivery-checks.json").write_text(json.dumps(delivery, indent=1, default=str) + "\n", encoding="utf-8")
    shape = tool("parametric_shape_check").check(sidecar, declaration)
    (target / "shape.json").write_text(json.dumps(shape, indent=1) + "\n", encoding="utf-8")
    nodes = mesh_rows.nodes(glb)
    rows = {"GZ": mesh_rows.glazing_rows(glb, sidecar, OUTSET_M, nodes), "LP": mesh_rows.lamp_rows(glb, values, nodes),
            "SB": mesh_rows.shared_boundary_rows(glb, nodes) + mesh_rows.shared_boundary_sidecar_rows(sidecar),
            "T3": mesh_rows.wheel_rows(glb, values, nodes)}
    probe = mesh_rows.arch_mesh_probe(glb, values, nodes)
    envelope = mesh_rows.envelope_rows(glb, values, nodes)
    identity = mesh_rows.identity_rows(glb, sidecar, nodes)
    sets = {n.name.split(".", 1)[1]: (n.cls, (n.identity or {}).get("element_id")) for n in nodes if n.cls in mesh_rows.WHEEL_SETS}
    identity["wheel_sets"] = {k: v[0] for k, v in sets.items()}
    replaced = config.get("replaced")
    if replaced is None:
        replaced = {w: f"{w}_dished" for w in WHEELS} if config["wheels"] == "WheelSetDished" else {}
    if replaced:
        identity["replacement"] = {w: {"successor": new, "old_absent": w not in sets, "new_present": new in sets,
                                       "new_class": sets.get(new, (None,))[0],
                                       "new_identity": sets.get(new, (None, None))[1] not in (None, start_wheels.get(w))}
                                   for w, new in replaced.items()}
    identity["replacement_passed"] = (
        all(v["old_absent"] and v["new_present"] and v["new_identity"] and v["new_class"] == "wheel-set-dished"
            for v in identity.get("replacement", {}).values())
        and all(sets.get(w, (None,))[0] == "wheel-set" for w in config.get("wheel_parts", WHEELS) if w not in replaced))
    materials = material_rows(glb, PAINTS[config["paint"]])
    budget = resources(bundle, glb)
    (target / "mesh-rows.json").write_text(json.dumps({"rows": rows, "probe": probe, "envelope": envelope,
                                                       "identity": identity, "materials": materials}, indent=1,
                                                      default=str) + "\n", encoding="utf-8")
    regions = delivery["deviation_bound"].get("regions", [])
    record = {
        "configuration": config, "revision": first["revision"], "dimensions": first["values"], "closure_gaps_m": first["gaps"],
        "delivery": {"glb_sha256": sha(glb), "glb_bytes": len(glb), "sidecar_sha256": sha(side),
                     "sidecar_contract": sidecar["contract"], "sidecar_names_revision": sidecar["program_revision"] == first["revision"],
                     "sidecar_names_glb": sidecar["glb"]["sha256"].split(":")[-1] == sha(glb),
                     "second_delivery_identical": (second["revision"] == first["revision"] and second["glb"] == glb
                                                   and second["sidecar"] == side),
                     "building_store_glb_sha256": built_glb_sha,
                     "identical_to_building_store_glb": built_glb_sha == sha(glb)},
        "delivery_checks": {"verdicts": delivery["verdicts"],
                            "normals": {o["object"]: {k: o.get(k) for k in ("smooth_max_deg", "sharp_min_deg",
                                                                             "back_facing_triangles", "problems")}
                                        for o in delivery["normals"]["objects"]},
                            "structure_problems": delivery["verify_parametric_glb"].get("problems", [])[:20],
                            "khronos": {k: delivery["khronos_and_three"].get(k) for k in
                                        ("validator_version", "errors", "warnings", "three_version", "failed")
                                        if k in delivery["khronos_and_three"]}},
        "deviation_bound": {"largest_bound_m": max((r.get("bound_m") or 0.0 for r in regions), default=None),
                            "regions": len(regions), "failed": [r for r in regions if not r.get("passed")][:10]},
        "shape": {"passed": shape["passed"], "rows": [compact_row(r) for r in shape["rows"]],
                  "failed_rows": [compact_row(r) for r in shape["rows"] if not r["passed"]],
                  "not_judged": shape.get("not_judged"), "exclusions": len(shape.get("exclusions", []))},
        "rows": {k: v for k, v in rows.items()}, "arch_mesh_probe": probe, "envelope_delivered": envelope,
        "identity": identity, "materials": {"passed": materials["passed"],
                                            "failed": [r for r in materials["rows"] if not r["passed"]],
                                            "nodes": len(materials["rows"])},
        "resources": {"fresh_delivery_actions": first["actions"], **budget},
    }
    passed = {
        "DL": (record["delivery"]["sidecar_names_revision"] and record["delivery"]["sidecar_names_glb"]
               and record["delivery"]["second_delivery_identical"]
               and (built_glb_sha is None or record["delivery"]["identical_to_building_store_glb"])),
        **{f"delivery:{k}": v for k, v in delivery["verdicts"].items()},
        "shape": shape["passed"],
        **{k: all(r["passed"] for r in v) for k, v in rows.items()},
        "B2 mesh probe": probe["passed"], "E1 delivered": envelope["passed"],
        "ID": identity["passed"] and identity["replacement_passed"], "materials": materials["passed"],
        "RS tessellation and output": budget["within_limits"],
        "RS fresh delivery requests": all(a["within_ceiling"] and a["result_within_bound"] for a in first["actions"]),
    }
    record["passed"] = passed
    record["seconds"] = round(time.time() - started, 1)
    return record


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--tools", type=Path, required=True, help="a tools/ directory with the pinned node_modules")
    parser.add_argument("--record", type=Path, required=True)
    parser.add_argument("--workers", type=int, default=6)
    parser.add_argument("--only", action="append", help="judge only these configurations (the build runs whole)")
    args = parser.parse_args(argv)
    args.output_dir.mkdir(parents=True, exist_ok=False)
    began = time.time()
    work = args.output_dir / "build"
    start = build_start(work)
    print("start", start["start"], round(time.time() - began, 1), flush=True)
    with concurrent.futures.ProcessPoolExecutor(max_workers=max(1, min(args.workers, 6))) as pool:
        line_f = pool.submit(build_line, work, start)
        branch_f = {name: pool.submit(build_branch, name, work, start) for name in BRANCHES}
        line = line_f.result()
        branches = {name: f.result() for name, f in branch_f.items()}
        control_f = pool.submit(pr_control, work, start, line)
        print("built", round(time.time() - began, 1), flush=True)
        revisions = dict(line["revisions"])
        stores = {name: start["store"] for name in revisions}
        for name, b in branches.items():
            revisions[name], stores[name] = b["revision"], b["store"]
        built = time.time() - began
        snap_ids = start["snapshot"]["store"]["objects"]
        start_wheels = {w: snap_ids.get(f"car.{w}", {}).get("element_id") for w in WHEELS}
        chosen = [c["name"] for c in CONFIGURATIONS if not args.only or c["name"] in args.only]
        futures = {}
        for name in chosen:
            bundle = stored_bundle(Path(stores[name]), revisions[name])
            path = args.output_dir / "bundles" / f"{name}.json"
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(json.dumps(bundle, indent=1) + "\n", encoding="utf-8")
            built_glb = built_glb_sha(Path(stores[name]), revisions[name])
            futures[pool.submit(judge_config, name, str(path), built_glb, start_wheels, str(args.output_dir),
                                str(args.tools))] = name
        results = {}
        for future in concurrent.futures.as_completed(futures):
            name = futures[future]
            try:
                results[name] = future.result()
            except Exception as exc:  # noqa: BLE001  (kept and reported, never dropped)
                import traceback
                results[name] = {"failed_to_run": f"{type(exc).__name__}: {exc}"[:2000], "trace": traceback.format_exc()[-3000:]}
            r = results[name]
            failed = [k for k, v in (r.get("passed") or {}).items() if not v]
            print(name, "failed rows:" if failed else "all rows pass", failed or "", r.get("seconds"), r.get("failed_to_run", ""),
                  flush=True)
        control = control_f.result()
        slot = None   # C283: row SL is replaced by CB and CV (checks/readiness_sequence.py)
    head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    dirty = subprocess.run(["git", "status", "--porcelain", "--", "ontokin", "tools", "examples/authoring/closed-exterior",
                            "docs/engineering/stage3-geometry-repair-c283/checks"], cwd=ROOT, capture_output=True,
                           text=True).stdout.strip()
    node = subprocess.run([NODE, "--version"], capture_output=True, text=True).stdout.strip()
    record = {"schema": "ontokin.c283.exterior-configurations/1", "task": "TASK-016", "code_revision": head,
              "tree_clean": dirty == "", "node": node,
              "starting_source_sha256": sha(exterior_source.bundle(exterior_source.starting())[0].encode("utf-8")),
              "tolerances": {"E1_m": mesh_rows.E1_M, "T3_m": mesh_rows.T3_M, "T2_mm": 1.0, "SB_m": mesh_rows.SB_TOLERANCE_M,
                             "GZ_outset_m": [OUTSET_M, mesh_rows.GZ_OUTSET_TOLERANCE_M], "LP_centre_m": mesh_rows.LP_CENTRE_TOLERANCE_M},
              "ceiling": CEILING, "result_bound_bytes": MAX_RESULT_BYTES,
              "build": {"created": start["created"], "start": start["start"], "start_actions": start["actions"],
                        "line_actions": line["actions"], "branch_actions": {k: v["actions"] for k, v in branches.items()},
                        "refusals": line["refusals"], "revisions": revisions, "seconds": round(built, 1)},
              "preservation": {k: {"passed": v["passed"], "summary": v["summary"], "car": v["car"],
                                   "failed": {p: r for p, r in v["objects"].items() if not r["matches"]}}
                               for k, v in line["preservation"].items()},
              "pr_control": control,
              "executed": chosen, "not_executed": [c["name"] for c in CONFIGURATIONS if c["name"] not in chosen],
              "configurations": {name: results[name] for name in chosen},
              "slot": slot, "wall_seconds": round(time.time() - began, 1)}
    actions = start["actions"] + line["actions"] + [a for b in branches.values() for a in b["actions"]]
    record["build"]["all_actions_within_ceiling"] = all(a["within_ceiling"] for a in actions)
    record["build"]["largest_request_operations"] = max(a["largest_request_operations"] for a in actions)
    record["build"]["largest_request_elapsed_ms"] = max(a["largest_request_elapsed_ms"] for a in actions)
    record["build"]["largest_result_bytes"] = max(a["result_bytes"] for a in actions)
    record["passed"] = {
        "configurations": {n: (isinstance(r.get("passed"), dict) and all(r["passed"].values())) for n, r in results.items()},
        "build_within_ceiling": record["build"]["all_actions_within_ceiling"],
        "results_within_bound": all(a["result_within_bound"] for a in actions),
        "refusals_as_declared": (line["refusals"]["ex4 invalid"]["outcome"] == "refused"
                                 and line["refusals"]["ex4 invalid"]["accepted_unchanged"]
                                 and line["refusals"]["ex5 stale"]["reason"] == "stale_revision"
                                 and line["refusals"]["ex5 stale"]["accepted_unchanged"]),
        "preservation": {k: v["passed"] for k, v in line["preservation"].items()},
        "pr_control_fails": control["failed"],
    }
    if slot is not None:
        record["passed"]["slot"] = slot.get("passed")
    text = json.dumps(record, indent=1, default=str) + "\n"
    if "/Users/" in text:
        text = text.replace(str(Path.home()), "~")
    args.record.write_text(text, encoding="utf-8")
    print(json.dumps(record["passed"], indent=1))
    print("wall seconds", record["wall_seconds"])
    return 0


def built_glb_sha(store: Path, revision: str) -> str | None:
    """The GLB that the building store exported for the revision (its artifacts table)."""
    db = sqlite3.connect(f"file:{store / 'program-agent.sqlite3'}?mode=ro", uri=True)
    try:
        rows = [bytes(r[0]) for r in db.execute("SELECT data FROM artifacts WHERE project_id=? AND source_revision=?",
                                                (PROJECT, revision))]
    finally:
        db.close()
    glbs = sorted({sha(g) for g in rows if g[:4] == b"glTF"})
    return glbs[0] if len(glbs) == 1 else (None if not glbs else ",".join(glbs))


if __name__ == "__main__":
    sys.exit(main())
