#!/usr/bin/env python3
"""The OntoKin route's prepared projects, starting states and scripted assembly (C284, TASK-011; REQ-009, REQ-016,
REQ-018, REQ-029).

    .venv/bin/python -I -B docs/engineering/route-comparison-c284/routes/ontokin/projects.py [--check]
    TMPDIR=... .venv/bin/python -I -B docs/engineering/route-comparison-c284/routes/ontokin/projects.py \
        --assemble NEW_DIR --tools TOOLS_DIR [--record FILE]

Writes, from the specifications (``assemblies/<assembly>/SPEC.md``, through ``assemblies/geometry.py``):

- ``examples/authoring/workbench`` and ``examples/authoring/lamp-post`` (``main.ok`` and ``bundle.json``): each a
  project with one placeable component (class) for each part class of the specification, with the specification's
  parameters, a public ``parent_frame`` and ``offset``, and an assembly object (``workbench``, ``lamp_post``) that
  holds the named dimensions as authored values and the derived values as declarations, and no part. This is the
  **empty** starting state;
- ``routes/ontokin/starts/<assembly>-assembled.json``: the bundle of the **assembled** starting state, which is the
  source that the concise interface writes when the scripted construction instantiates every occurrence of the
  specification's assembled table into the empty project (``--assemble`` checks that it is).

``--assemble`` runs, in a new store under NEW_DIR, through the concise interface in process: for each assembly the
scripted construction of the assembled state from the empty project, then, from the assembled state, the scripted
reference of each **practice** case (``reference.py``; scored variants are never run here: their one permitted
execution is TASK-018's reference run). Each state that a task starts from or that a practice case reaches is exported
and judged by C279's ``check_delivery.check_dir`` unchanged (T2: the independent deviation bound against 1.0 mm; GLB;
normals; Khronos with Three.js) and by row RS (the product's tessellation counter beside its limits, and each request's
counted operations and elapsed time under C279's unchanged harness, beside 100,000 operations and 30,000 ms). The empty
state holds no mesh; the rows that judge a mesh record that they do not apply to it.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
SCOPE = HERE.parents[1]
ROOT = SCOPE.parents[2]
for p in (str(ROOT), str(SCOPE / "assemblies"), str(HERE)):
    if p not in sys.path:
        sys.path.insert(0, p)
import geometry as G  # noqa: E402

PROJECTS = {"workbench": ROOT / "examples/authoring/workbench", "lamp-post": ROOT / "examples/authoring/lamp-post"}
STARTS = HERE / "starts"
OBJECT = {"workbench": "workbench", "lamp-post": "lamp_post"}
MODULE = {"workbench": ("Workbench", "workbench"), "lamp-post": ("LampPost", "lamp-post")}
SCENE = {"workbench": ("WorkbenchScene", "workbench-scene"), "lamp-post": ("LampPostScene", "lamp-post-scene")}
CLASS = {"top": "Top", "leg": "Leg", "leg-tapered": "LegTapered", "rail-long": "RailLong", "rail-short": "RailShort",
         "shelf": "Shelf", "base": "Base", "pole": "Pole", "crossbar": "Crossbar", "lantern": "Lantern",
         "lantern-cone": "LanternCone"}
WOOD = 'material("wood", rgba(0.55, 0.4, 0.25, 1), 0.0, 0.6)'
GREY = 'material("dark-grey", rgba(0.15, 0.17, 0.2, 1), 0.3, 0.5)'
WHITE = 'material("warm-white", rgba(0.95, 0.93, 0.85, 1), 0.0, 0.3)'
STEPS = G.ANGULAR_STEPS
# Divisions of each straight profile segment of a solid of revolution. With one division, the independent deviation
# bound of the 48-step solids exceeded the unchanged target of 1.0 mm (base 6.24 mm, lantern 1.85 mm, pole 1.71 mm at
# the named dimensions; ontokin-assembly-2); measured in scratch at the named dimensions: base 1.85 / 1.12 / 0.75 mm
# with 4 / 8 / 16 divisions, lantern 0.56 / 0.38 mm and pole 0.51 / 0.31 mm with 4 / 8. The base reaches a radius of
# 220 mm in a practice case, so it takes 24; the others 8. A subdivided straight segment adds no shape: the bounds and
# the place of every part are unchanged (OntoKin route preparation, ROUTE-PREPARATION.md).
DIVISIONS = {"base": 24, "pole": 8, "lantern": 8, "lantern-cone": 8}


def mm(value: float) -> str:
    return f"{value:g}[mm]"


def param(name: str, kind: str, default: str) -> str:
    return f'    public param {name} @ "{name.replace("_", "-")}": {kind} = {default};\n'


def mounting(offset: str) -> str:
    return ('    public follow mounting @ "mounting" {\n        parent = self.parent_frame;\n        child = self;\n'
            f"        offset = pose(self.parent_frame, self.offset + {offset}, quat(1, 0, 0, 0));\n    }}\n")


def knots(points) -> str:
    return ",\n".join(f'            knot("{n}", vec3({x}, {y}, 0[m]), "sharp")' for n, x, y in points)


def box_geometry(key: str, x0: str, x1: str, y0: str, y1: str, z0: str, z1: str, material: str) -> str:
    """A closed box: a profile in X and Y lofted along Z between two sections."""
    return quad_geometry(key, ((x0, y0), (x1, y0), (x1, y1), (x0, y1)), z0, z1, material)


def quad_geometry(key: str, corners, z0: str, z1: str, material: str) -> str:
    names = ("low-left", "low-right", "high-right", "high-left")
    prof = "cubic_profile(\"closed\",\n" + knots([(n, x, y) for n, (x, y) in zip(names, corners)]) + ")"
    return (f'    geometry = section_loft("{key}", "closed_solid", "both", 1, 1, {material},\n'
            f'        section("near", {z0}, {prof}),\n        section("far", {z1}, {prof}));\n')


def revolve_geometry(key: str, points, material: str) -> str:
    return (f'    geometry = revolve("{key}", "closed_solid", cubic_profile("closed",\n{knots(points)}),\n'
            f"        {STEPS}, {DIVISIONS[key]}, {material});\n")


def appearance(material: str) -> str:
    return "    appearance = " + material.split(", ", 1)[1].rsplit(", ", 2)[0] + ";\n"


def component(assembly: str, cls: str) -> str:
    """One placeable component: its parameters with the assembled state's values as defaults, its geometry, its mounting."""
    role = next(r for r, (c, _) in G.ROLES[assembly].items() if c == cls.replace("-tapered", "").replace("-cone", ""))
    fixed = G.ROLES[assembly][role][1]
    values = G.part(assembly, cls, G.NAMED[assembly], fixed, {})["values"]
    text = f'public class {CLASS[cls]} @ "{cls}" {{\n' + param("parent_frame", "FrameRef", "world")
    text += param("offset", "Vec3<Length>", "vec3(0[m], 0[m], 0[m])")
    for name, value in values.items():
        text += param(name, "Real", f"{value:g}") if name in ("x_side", "z_side", "side") else param(name, "Length", mm(value))
    if assembly == "workbench":
        if cls in ("top", "shelf"):
            text += box_geometry(cls, "-self.length / 2", "self.length / 2", "0[m]", "self.thickness",
                                 "-self.depth / 2", "self.depth / 2", WOOD) + appearance(WOOD)
            text += mounting("vec3(0[m], self.elevation, 0[m])")
        elif cls == "leg":
            text += box_geometry(cls, "-self.size / 2", "self.size / 2", "0[m]", "self.length",
                                 "-self.size / 2", "self.size / 2", WOOD) + appearance(WOOD)
            text += mounting("vec3(self.x_side * self.span_x / 2, 0[m], self.z_side * self.span_z / 2)")
        elif cls == "leg-tapered":
            text += quad_geometry(cls, (("-self.foot / 2", "0[m]"), ("self.foot / 2", "0[m]"),
                                        ("self.size / 2", "self.length"), ("-self.size / 2", "self.length")),
                                  "-self.size / 2", "self.size / 2", WOOD) + appearance(WOOD)
            text += mounting("vec3(self.x_side * self.span_x / 2, 0[m], self.z_side * self.span_z / 2)")
        elif cls == "rail-long":
            text += box_geometry(cls, "-self.run / 2", "self.run / 2", "-self.height", "0[m]",
                                 "-self.thickness / 2", "self.thickness / 2", WOOD) + appearance(WOOD)
            text += mounting("vec3(0[m], self.top, self.z_side * self.span_z / 2)")
        elif cls == "rail-short":
            text += box_geometry(cls, "-self.thickness / 2", "self.thickness / 2", "-self.height", "0[m]",
                                 "-self.run / 2", "self.run / 2", WOOD) + appearance(WOOD)
            text += mounting("vec3(self.x_side * self.span_x / 2, self.top, 0[m])")
    else:
        if cls == "base":
            text += revolve_geometry(cls, (("axis-low", "1[mm]", "0[m]"), ("rim", "self.radius", "0[m]"),
                                           ("shoulder", "self.radius * 0.7", "self.height"),
                                           ("axis-high", "1[mm]", "self.height")), GREY) + appearance(GREY)
            text += mounting("vec3(0[m], 0[m], 0[m])")
        elif cls == "pole":
            text += revolve_geometry(cls, (("axis-low", "1[mm]", "0[m]"), ("foot", "self.radius", "0[m]"),
                                           ("head", "self.radius", "self.length"),
                                           ("axis-high", "1[mm]", "self.length")), GREY) + appearance(GREY)
            text += mounting("vec3(0[m], self.elevation, 0[m])")
        elif cls == "crossbar":
            text += box_geometry(cls, "-self.size / 2", "self.size / 2", "0[m]", "self.size",
                                 "-self.length / 2", "self.length / 2", GREY) + appearance(GREY)
            text += mounting("vec3(0[m], self.elevation, 0[m])")
        elif cls == "lantern":
            text += revolve_geometry(cls, (("axis-low", "1[mm]", "0[m]"), ("rim", "self.radius * 0.6", "0[m]"),
                                           ("shoulder", "self.radius", "self.height * 0.2"),
                                           ("waist", "self.radius", "self.height * 0.8"),
                                           ("cap", "self.radius * 0.5", "self.height"),
                                           ("axis-high", "1[mm]", "self.height")), WHITE) + appearance(WHITE)
            text += mounting("vec3(0[m], self.mount, self.side * self.station)")
        elif cls == "lantern-cone":
            text += revolve_geometry(cls, (("axis-low", "1[mm]", "0[m]"), ("rim", "self.radius * 0.5", "0[m]"),
                                           ("shoulder", "self.radius", "self.height * 0.7"),
                                           ("axis-high", "1[mm]", "self.height")), WHITE) + appearance(WHITE)
            text += mounting("vec3(0[m], self.mount, self.side * self.station)")
    return text + "}\n"


DERIVED = {
    "workbench": (("leg_length", "self.height - self.top_thickness"),
                  ("span_x", "self.length - 2 * self.inset - self.leg_size"),
                  ("span_z", "self.depth - 2 * self.inset - self.leg_size"),
                  ("inner_x", "self.length - 2 * self.inset - 2 * self.leg_size"),
                  ("inner_z", "self.depth - 2 * self.inset - 2 * self.leg_size")),
    "lamp-post": (("crossbar_elevation", "self.base_height + self.pole_height"),
                  ("mount", "self.base_height + self.pole_height + self.crossbar_size"),
                  ("station", "self.crossbar_length / 2 - self.lantern_margin")),
}
CLASSES = {"workbench": ("top", "leg", "rail-long", "rail-short", "shelf", "leg-tapered"),
           "lamp-post": ("base", "pole", "crossbar", "lantern", "lantern-cone")}
WHAT = {
    "workbench": "a workbench: a top on four legs, two long and two short rails under the top, and a lower shelf",
    "lamp-post": "a lamp post: a base, a pole, a crossbar on the pole's top and three lanterns on the crossbar",
}


def source(assembly: str) -> str:
    mod, mod_key = MODULE[assembly]
    named = G.NAMED[assembly]
    text = (f'ontokin "0.2";\nmodule {mod} @ "{mod_key}";\nprofile "parametric-0.1";\n\n'
            f"// C284 (TASK-011): the prepared project of {WHAT[assembly]}. Its placeable components are the part classes\n"
            f"// of the assembly's specification (docs/engineering/route-comparison-c284/assemblies/{assembly}/SPEC.md),\n"
            "// each with a public parent_frame and offset. The assembly object holds the named dimensions and the values\n"
            "// derived from them, and no part: parts are added with instantiate, binding their parameters to the\n"
            f"// assembly's. Y is up. Written by docs/engineering/route-comparison-c284/routes/ontokin/projects.py.\n\n")
    for cls in CLASSES[assembly]:
        text += component(assembly, cls) + "\n"
    text += f'public class {mod} @ "{mod_key}" {{\n'
    for name, value in named.items():
        text += param(name, "Length", mm(value))
    for name, expr in DERIVED[assembly]:
        text += f'    public derive {name} @ "{name.replace("_", "-")}": Length = {expr};\n'
    text += "    geometry = empty();\n}\n\n"
    scene, scene_key = SCENE[assembly]
    text += (f'scene {scene} @ "{scene_key}" {{\n    duration = 1[s];\n'
             "    gravity = vector(world, 0[m/s^2], 0[m/s^2], 0[m/s^2]);\n"
             f'    object {OBJECT[assembly]} @ "{mod_key}": {mod} {{\n'
             "        placement = pose(world, vec3(0[m], 0[m], 0[m]), quat(1, 0, 0, 0));\n")
    for name, value in named.items():
        text += f"        {name} = {mm(value)};\n"
    return text + "    }\n}\n"


def bundle(text: str) -> dict:
    return {"schema_version": "ontokin.bundle/0.1", "entry": {"filename": "main.ok", "source": text}, "modules": []}


def dumps(data) -> str:
    return json.dumps(data, indent=1, ensure_ascii=False) + "\n"


def sha(data: bytes) -> str:
    return "sha256:" + hashlib.sha256(data).hexdigest()


C279_CHECKS = ROOT / "docs/engineering/stage3-first-shell-c279/checks"
HARNESS = ROOT / "docs/engineering/stage3-first-shell-c279/measure/measure_edit.py"
NODE = "/opt/homebrew/opt/node@22/bin/node"
CEILING = {"max_operations": 100_000, "max_elapsed_ms": 30_000}


def load(name: str, path: Path):
    import importlib.util
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def resources(program, glb: bytes) -> dict:
    """C283's ``enclosure_source.resources``: the product's tessellation counter beside its limits."""
    c283 = load("c283_enclosure_source", ROOT / "docs/engineering/stage3-geometry-repair-c283/checks/enclosure_source.py")
    return c283.resources(program, glb)


def counted(requests: list) -> dict:
    """Each request of a sequence under C279's unchanged counting harness, ordinary mode, in a new store."""
    import tempfile
    from ontokin.authoring.interface import AuthoringInterface
    from ontokin.parametric import entry
    from ontokin.parametric.service import ParametricService
    m = load("c279_measure_edit", HARNESS)
    rows, n = [], [0]
    entry.MEMO.clear()
    with tempfile.TemporaryDirectory(prefix="c284-ops-") as tmp:
        service = ParametricService(Path(tmp) / "s.sqlite3")
        counter = m.Counter()

        def send(label, request):
            n[0] += 1
            out = m.counted(service, counter, {"schema_version": m.PROTOCOL, "project_id": "p", "request_id": f"r{n[0]}",
                                               **request})
            rows.append({"request": label, "status": out["status"], "operations": out["operations_total"],
                         "elapsed_s": out["elapsed_s"],
                         "within_ceiling": out["status"] == "succeeded" and out["operations_total"] <= CEILING["max_operations"]
                         and out["elapsed_s"] * 1000 <= CEILING["max_elapsed_ms"]})
            return out
        try:
            with m.instrumented(service, counter):
                revision = None
                for label, kind, payload in requests:
                    if kind == "create":
                        revision = send(label, {"operation": "create", "bundle": payload, "expected_program_revision": None,
                                                "requested_level": "evaluated"})["accepted_program_revision"]
                        continue
                    if kind == "instantiate":
                        patches = m.instantiate_patches(service, "p", revision, payload)
                    elif kind == "edit":
                        (change,) = payload["set"]  # the harness edits one value; every scripted edit sets one
                        patches = m.edit_patches(service, "p", revision, change)
                    else:
                        patches, _, _ = AuthoringInterface._replacement_patch(service.read_program("p", revision), payload)
                    revision = send(label, {"operation": "edit", "expected_program_revision": revision,
                                            "requested_level": "evaluated", "patches": patches})["accepted_program_revision"]
                send("export", {"operation": "export", "program_revision": revision, "destination": "ontokin.parametric-glb/0.1"})
        finally:
            service.close()
    entry.MEMO.clear()
    return {"harness": "docs/engineering/stage3-first-shell-c279/measure/measure_edit.py (unchanged), ordinary mode",
            "ceiling": CEILING, "requests": rows, "largest_operations": max(r["operations"] for r in rows),
            "passed": all(r["within_ceiling"] for r in rows)}


def judge_state(ui, revision: str, target: Path, tools_dir: Path, check_delivery) -> dict:
    glb = ui.call("artifact", {"kind": "glb", "revision": revision})
    semantic = ui.call("artifact", {"kind": "semantic", "revision": revision})
    if "error" in glb or "error" in semantic:
        raise RuntimeError(f"export failed: {glb.get('error') or semantic.get('error')}")
    target.mkdir(parents=True)
    shutil.copy(glb["handle"]["path"], target / "delivery.glb")
    shutil.copy(semantic["handle"]["path"], target / "delivery.semantic.json")
    data = (target / "delivery.glb").read_bytes()
    program = ui.service.read_program(ui.project, revision)
    meshes = len(json.loads(data[20:20 + int.from_bytes(data[12:16], "little")]).get("meshes", []))
    out = {"revision": revision, "glb_sha256": sha(data), "glb_bytes": len(data), "meshes": meshes}
    if not meshes:
        out["rows"] = {r: {"passed": None, "not_applicable": "the state holds no part, so no mesh"}
                       for r in ("T2", "GLB", "normals", "khronos")}
        out["rows"]["RS"] = {"tessellation": None, "not_applicable": "no mesh to count"}
        return out
    delivery = check_delivery.check_dir(target, Path(NODE), tools_dir.resolve())
    regions = delivery["deviation_bound"].get("regions", [])
    worst = max(((r.get("bound_mm") if r.get("bound_mm") is not None else (r.get("bound_m") or 0) * 1000) for r in regions),
                default=None)
    out["largest_bound_mm"] = worst
    out["rows"] = {"T2": {"passed": delivery["verdicts"]["deviation"], "largest_bound_mm": worst, "target_mm": 1.0},
                   "GLB": {"passed": delivery["verdicts"]["structure"] and delivery["verdicts"]["sidecar_names_glb"]},
                   "normals": {"passed": delivery["verdicts"]["normals"]},
                   "khronos": {"passed": delivery["verdicts"]["khronos"],
                               **{k: delivery["khronos_and_three"].get(k) for k in
                                  ("validator_version", "errors", "warnings", "three_version", "failed")
                                  if k in delivery["khronos_and_three"]}},
                   "RS": {"tessellation": resources(program, data)}}
    return out


def program_source(ui, revision: str) -> str:
    return ui.service.read_program(ui.project, revision).entry.text


def assemble(work: Path, tools_dir: Path) -> dict:
    from ontokin.authoring.interface import AuthoringInterface
    import reference
    check_delivery = load("c279_check_delivery", C279_CHECKS / "check_delivery.py")
    work.mkdir(parents=True, exist_ok=False)
    out = {"schema": "ontokin.c284.ontokin-assembly/1", "task": "TASK-011",
           "requirements": ["REQ-009", "REQ-016", "REQ-018", "REQ-029"],
           "code_revision": subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip(),
           "assemblies": {}}
    for assembly in G.NAMED:
        empty = json.loads((PROJECTS[assembly] / "bundle.json").read_text(encoding="utf-8"))
        record = {"empty_bundle_sha256": sha((PROJECTS[assembly] / "bundle.json").read_bytes()),
                  "assembled_bundle_sha256": sha((STARTS / f"{assembly}-assembled.json").read_bytes()),
                  "construction": [], "states": {}, "practice": {}}
        base = work / assembly
        ui = AuthoringInterface.create_project(base / "store", assembly, empty, outputs=base / "out", call_timeout=600)
        try:
            record["states"]["empty"] = judge_state(ui, ui.accepted(), base / "states/empty", tools_dir, check_delivery)
            steps = reference.construction_actions(assembly, list(G.ROLES[assembly]))
            for step in steps:
                record["construction"].append(reference.act(ui, step))
            assembled = ui.accepted()
            written = json.loads((STARTS / f"{assembly}-assembled.json").read_text(encoding="utf-8"))
            record["assembled_source_equals_start"] = program_source(ui, assembled) == written["entry"]["source"]
            record["states"]["assembled"] = judge_state(ui, assembled, base / "states/assembled", tools_dir, check_delivery)
            ops = counted([("create", "create", empty)] + [(s["label"], s["operation"], s["arguments"]) for s in steps])
            record["construction_operations"] = ops
            record["states"]["assembled"]["rows"]["RS"]["requests_within_ceiling"] = ops["passed"]
        finally:
            ui.close()
        manifest = json.loads((SCOPE / "MANIFEST.json").read_text(encoding="utf-8"))
        for entry in manifest["tasks"]:
            if entry["assembly"] != assembly or entry["set"] != "practice":
                continue
            declaration = json.loads((SCOPE / entry["path"] / "declaration.json").read_text(encoding="utf-8"))
            start = empty if declaration["start"] == "empty" else written
            tbase = base / "practice" / entry["id"]
            ui = AuthoringInterface.create_project(tbase / "store", assembly, start, outputs=tbase / "out", call_timeout=600)
            try:
                first = ui.accepted()
                actions = reference.task_actions(declaration)
                steps_done = [reference.act(ui, a) for a in actions]
                reached = ui.accepted()
                rec = {"start": declaration["start"], "steps": steps_done,
                       "all_as_expected": all(s["as_expected"] for s in steps_done),
                       "reached_differs_from_start": reached != first,
                       "state": judge_state(ui, reached, tbase / "reached", tools_dir, check_delivery)}
            finally:
                ui.close()
            replay = [("create", "create", start)] + [(a["label"], a["operation"], a["arguments"]) for a in actions
                                                      if a["expect"] == "accepted"]
            ops = counted(replay)
            rec["operations"] = ops
            rec["state"]["rows"]["RS"]["requests_within_ceiling"] = ops["passed"]
            record["practice"][entry["id"]] = rec
        out["assemblies"][assembly] = record

    def rows_pass(state):
        rows = state["rows"]
        mesh_rows = [rows[k]["passed"] for k in ("T2", "GLB", "normals", "khronos") if not rows[k].get("not_applicable")]
        rs = rows["RS"]
        rs_ok = rs.get("not_applicable") or (rs["tessellation"]["within_limits"] and rs.get("requests_within_ceiling", True))
        return all(mesh_rows) and bool(rs_ok)
    checks = []
    for a, r in out["assemblies"].items():
        checks += [all(s["as_expected"] for s in r["construction"]), r["assembled_source_equals_start"]]
        checks += [rows_pass(s) for s in r["states"].values()]
        checks += [p["all_as_expected"] and p["reached_differs_from_start"] and rows_pass(p["state"]) for p in r["practice"].values()]
    out["passed"] = all(checks)
    return out


def files() -> dict:
    out = {}
    for assembly, directory in PROJECTS.items():
        text = source(assembly)
        out[directory / "main.ok"] = text
        out[directory / "bundle.json"] = dumps(bundle(text))
    return out


def write_assembled_starts() -> list:
    """The assembled starting states: the source that the scripted construction writes into the empty project."""
    import tempfile
    from ontokin.authoring.interface import AuthoringInterface
    import reference
    written = []
    for assembly in G.NAMED:
        empty = json.loads((PROJECTS[assembly] / "bundle.json").read_text(encoding="utf-8"))
        with tempfile.TemporaryDirectory(prefix="c284-start-") as tmp:
            ui = AuthoringInterface.create_project(Path(tmp) / "store", assembly, empty, outputs=Path(tmp) / "out",
                                                   call_timeout=600)
            try:
                for step in reference.construction_actions(assembly, list(G.ROLES[assembly])):
                    r = reference.act(ui, step)
                    if not r["as_expected"]:
                        raise RuntimeError(json.dumps(r)[:800])
                text = program_source(ui, ui.accepted())
            finally:
                ui.close()
        written.append((STARTS / f"{assembly}-assembled.json", dumps(bundle(text))))
    return written


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--check", action="store_true", help="report files that differ from the generator's output")
    parser.add_argument("--assemble", type=Path, help="run the scripted assembly and the practice references in a new directory")
    parser.add_argument("--tools", type=Path, help="the directory with the pinned Node packages (Khronos validator)")
    parser.add_argument("--record", type=Path)
    args = parser.parse_args(argv)
    if args.assemble:
        started = time.time()
        record = assemble(args.assemble, args.tools)
        record["elapsed_s"] = round(time.time() - started, 1)
        text = dumps(record)
        if "/Users/" in text or "/Volumes/" in text:
            raise SystemExit("a machine path would be recorded")
        if args.record:
            args.record.parent.mkdir(parents=True, exist_ok=True)
            args.record.write_text(text, encoding="utf-8")
        print(json.dumps({"passed": record["passed"], "elapsed_s": record["elapsed_s"]}))
        return 0 if record["passed"] else 1
    stale = []
    targets = list(files().items())
    for path, content in targets:
        if (path.read_text(encoding="utf-8") if path.exists() else None) != content:
            stale.append(str(path.relative_to(ROOT)))
            if not args.check:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(content, encoding="utf-8")
    if not stale or not args.check:
        for path, content in write_assembled_starts():
            if (path.read_text(encoding="utf-8") if path.exists() else None) != content:
                stale.append(str(path.relative_to(ROOT)))
                if not args.check:
                    path.parent.mkdir(parents=True, exist_ok=True)
                    path.write_text(content, encoding="utf-8")
    for path in stale:
        print(("stale: " if args.check else "wrote: ") + path)
    return 1 if args.check and stale else 0


if __name__ == "__main__":
    sys.exit(main())
