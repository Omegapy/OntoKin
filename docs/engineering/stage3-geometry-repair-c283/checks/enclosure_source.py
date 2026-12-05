"""The corrected non-car project and its scripted assembly with every judged row (C283, TASK-015; REQ-013, REQ-014,
REQ-022, DEC-010; adapted from C282's checks/enclosure_source.py, which keeps its bytes).

    .venv/bin/python -B docs/engineering/stage3-geometry-repair-c283/checks/enclosure_source.py [--check]
    TMPDIR=... .venv/bin/python -B docs/engineering/stage3-geometry-repair-c283/checks/enclosure_source.py \
        --assemble WORK_DIR --tools TOOLS_DIR [--record FILE]

Writes ``examples/authoring/instrument-enclosure-fine/main.ok`` and its ``bundle.json``: C282's enclosure with one
difference, the case's divisions (``CASE_DIVISIONS``: 13 along each profile segment and 13 across each section span,
in place of 6 and 6), chosen so that the independent deviation bound of the case stays within the unchanged target of
1.0 mm at the widths that the task reaches (NONCAR-TASK.md). Every other byte of the source is C282's. Its entry declares four placeable components (each with a public ``parent_frame`` and ``offset``):

- ``Case``: the enclosure's body, a section loft along its width with flat faces and rounded edges, open over a
  display opening on its front face between the sections ``display-left`` and ``display-right``;
- ``DisplayGlass``: a thin closed box over the opening, just in front of the face, that reaches past the opening's
  edges by a declared overlap;
- ``KnobDome`` and ``KnobPointer``: two kinds of control knob, solids of revolution with the same attachment
  parameters (station along the width, face, height, side), so that one can replace the other.

and one assembly object ``enclosure`` with the named dimensions, the paint and derived values (the display's right
edge and the controls' station follow the width). The assembly holds no component.

``--assemble`` performs the task's scripted assembly through the concise interface in process, in a new store under
WORK_DIR: four ``instantiate`` actions, the width edit and the replacement of the upper knob; then it exports each
revision's GLB and sidecar and judges the three states that the task reaches (assembled, widened, replaced) by every
row that C282 judged the enclosure's deliveries by (``states.<state>.rows``):

- **T2**: the independent deviation bound (``tools/parametric_deviation_bound.py``) for every region of every part,
  against the unchanged target of 1.0 mm;
- **GLB**: the independent GLB checker (``tools/verify_parametric_glb.py``'s structure) and the sidecar naming the GLB;
- **normals**: the checker's normal rows (T8 and T9);
- **khronos**: the Khronos validator with the Three.js loader (Node 22, the pinned packages of TOOLS_DIR);
- **RS**: the tessellation and output limits of the revision, and the counted operations and elapsed time of each
  request of the assembly under C279's unchanged harness, in its ordinary mode, beside 100,000 operations and
  30,000 ms.

These four are C279's ``check_delivery.check_dir``, unchanged. This is the host's check that the project can be
assembled and judged (TASK-015), not the model's session.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[4]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
PROJECT = ROOT / "examples/authoring/instrument-enclosure-fine"
CASE_DIVISIONS = (13, 13)   # DEC-010: C282 used (6, 6), whose bound was 3.28 mm at 240 mm and 4.32 mm at 300 mm

PAINT = "rgba(0.2, 0.22, 0.25, 1)"
# The profile starts at the back, as in C282 (DEC-009: the corrected enclosure differs from C282's only in its
# divisions). C282 wrote it so because an opening at a closed profile's first knot then failed inside the loft's
# tessellation; C283 repaired that (SEAM-REPAIR.md), and its own regression case writes the profile from the opening.
KNOTS = (("back-high", "-self.depth / 2", "self.height / 2 - self.corner"),
         ("back-low", "-self.depth / 2", "-self.height / 2 + self.corner"),
         ("bottom-back", "-self.depth / 2 + self.corner", "-self.height / 2"),
         ("bottom-front", "self.depth / 2 - self.corner", "-self.height / 2"),
         ("front-low", "self.depth / 2", "-self.height / 2 + self.corner"),
         ("front-high", "self.depth / 2", "self.height / 2 - self.corner"),
         ("top-front", "self.depth / 2 - self.corner", "self.height / 2"),
         ("top-back", "-self.depth / 2 + self.corner", "self.height / 2"))
CASE_SECTIONS = (("left", "0[m]"), ("display-left", "self.display_left"), ("display-right", "self.display_right"),
                 ("right", "self.width"))
GLASS = 'material("glass", rgba(0.04, 0.06, 0.08, 1), 0.0, 0.05)'
CHROME = 'material("chrome", rgba(0.9, 0.9, 0.92, 1), 1.0, 0.15)'
RUBBER = 'material("rubber", rgba(0.05, 0.05, 0.05, 1), 0.0, 0.9)'
# Profiles of the knobs (radius, along the axis), the axis out of the case's front face; 3 mm sit inside the face.
KNOB_PROFILES = {
    "KnobDome": (("back-centre", "1[mm]", "-3[mm]", "sharp"), ("back-rim", "12[mm]", "-3[mm]", "sharp"),
                 ("side-top", "12[mm]", "12[mm]", "smooth"), ("dome", "7[mm]", "17[mm]", "smooth"),
                 ("top-centre", "1[mm]", "18[mm]", "sharp")),
    "KnobPointer": (("back-centre", "1[mm]", "-3[mm]", "sharp"), ("back-rim", "12[mm]", "-3[mm]", "sharp"),
                    ("skirt", "12[mm]", "3[mm]", "sharp"), ("waist", "6[mm]", "6[mm]", "sharp"),
                    ("cap", "6[mm]", "22[mm]", "sharp"), ("top-centre", "1[mm]", "22[mm]", "sharp")),
}
KNOB_MATERIAL = {"KnobDome": CHROME, "KnobPointer": RUBBER}
KNOB_WHAT = {"KnobDome": "a round knob with a domed top, chrome",
             "KnobPointer": "a knob with a wide skirt and a narrow cap, black rubber"}

MOUNTING = ('    public follow mounting @ "mounting" {\n'
            "        parent = self.parent_frame;\n"
            "        child = self;\n"
            "        offset = pose(self.parent_frame, OFFSET, QUAT);\n"
            "    }\n")


def param(name: str, kind: str, default: str) -> str:
    return f'    public param {name} @ "{name.replace("_", "-")}": {kind} = {default};\n'


def header(cls: str, key: str, params) -> str:
    return (f'public class {cls} @ "{key}" {{\n' + param("parent_frame", "FrameRef", "world")
            + param("offset", "Vec3<Length>", "vec3(0[m], 0[m], 0[m])") + "".join(param(*p) for p in params))


def profile(knots, indent: str, joint: str = "bounded", x_extra: str = "", y_scale=None) -> str:
    return ",\n".join(f'{indent}knot("{n}", vec3({x}{x_extra}, {y}, 0[m]), "{joint}")' for n, x, y in knots)


def case_class() -> str:
    params = (("width", "Length", "240[mm]"), ("height", "Length", "90[mm]"), ("depth", "Length", "120[mm]"),
              ("corner", "Length", "10[mm]"), ("display_left", "Length", "15[mm]"),
              ("display_right", "Length", "170[mm]"), ("paint", "Color", PAINT))
    # The interior sections join knotwise (C279's joint): with the default joint the uneven spacing of the stations
    # (15 mm, then 155 mm) carries the loft past its first section and folds the surface there.
    sections = ",\n".join(f'        section("{name}", {station}, cubic_profile("closed",\n'
                          + profile(KNOTS, "            ") + ")" + (', "knotwise"' if 0 < i < len(CASE_SECTIONS) - 1 else "")
                          + ")" for i, (name, station) in enumerate(CASE_SECTIONS))
    return (header("Case", "case", params)
            + f'    geometry = section_loft("case", "open_surface", "both", {CASE_DIVISIONS[0]}, {CASE_DIVISIONS[1]}, '
            + 'material("paint", self.paint, 0.0, 0.35),\n'
            + sections + ',\n        opening("display", "display-left", "display-right", "front-low", "front-high"));\n'
            + "    appearance = self.paint;\n"
            + MOUNTING.replace("OFFSET", "self.offset").replace("QUAT", "quat(1, 0, 0, 0)") + "}\n")


def glass_class() -> str:
    params = (("height", "Length", "90[mm]"), ("depth", "Length", "120[mm]"), ("corner", "Length", "10[mm]"),
              ("display_left", "Length", "15[mm]"), ("display_right", "Length", "170[mm]"),
              ("standoff", "Length", "1[mm]"), ("thickness", "Length", "2[mm]"), ("overlap", "Length", "3[mm]"))
    box = (("low-inner", "self.depth / 2 + self.standoff", "-self.height / 2 + self.corner - self.overlap"),
           ("low-outer", "self.depth / 2 + self.standoff + self.thickness", "-self.height / 2 + self.corner - self.overlap"),
           ("high-outer", "self.depth / 2 + self.standoff + self.thickness", "self.height / 2 - self.corner + self.overlap"),
           ("high-inner", "self.depth / 2 + self.standoff", "self.height / 2 - self.corner + self.overlap"))
    sections = ",\n".join(f'        section("{name}", {station}, cubic_profile("closed",\n'
                          + profile(box, "            ", "sharp") + "))"
                          for name, station in (("left", "self.display_left - self.overlap"),
                                                ("right", "self.display_right + self.overlap")))
    return (header("DisplayGlass", "display-glass", params)
            + f'    geometry = section_loft("display-glass", "closed_solid", "both", 1, 1, {GLASS},\n' + sections + ");\n"
            + "    appearance = rgba(0.04, 0.06, 0.08, 1);\n"
            + MOUNTING.replace("OFFSET", "self.offset").replace("QUAT", "quat(1, 0, 0, 0)") + "}\n")


def knob_class(cls: str) -> str:
    params = (("station", "Length", "205[mm]"), ("face", "Length", "60[mm]"), ("height", "Length", "90[mm]"),
              ("side", "Real", "1"))
    knots = ",\n".join(f'        knot("{n}", vec3({r}, {a}, 0[m]), "{j}")' for n, r, a, j in KNOB_PROFILES[cls])
    key = "knob-" + cls[4:].lower()
    return (f"// {cls}: {KNOB_WHAT[cls]}. Its axis leaves the case's front face at the station, a fifth of the\n"
            "// case's height above (side 1) or below (side -1) the middle.\n"
            + header(cls, key, params)
            + f'    geometry = revolve("{key}", "closed_solid", cubic_profile("closed",\n{knots}),\n'
            + f"        48, 4, {KNOB_MATERIAL[cls]});\n"
            + "    appearance = rgba(0.5, 0.5, 0.5, 1);\n"
            + MOUNTING.replace("OFFSET", "self.offset + vec3(self.face, self.side * self.height / 5, self.station)")
                      .replace("QUAT", "quat(0.7071067811865476, 0, 0, -0.7071067811865476)") + "}\n")


HEADER = """ontokin "0.2";
module InstrumentEnclosure @ "instrument-enclosure";
profile "parametric-0.1";

// C282 (TASK-016, REQ-027): the prepared project of the non-car task, a small instrument enclosure. The host
// supplies four placeable components (each with a public parent_frame and offset): the body Case, open over a
// display opening on its front face; DisplayGlass, which lies over that opening; and two kinds of control knob,
// KnobDome and KnobPointer, with the same attachment parameters. The assembly object `enclosure` holds the named
// dimensions, the paint and derived values, and no component: the model adds them with instantiate, binding their
// parameters to the assembly's (for example `enclosure.width`). The display's right edge and the controls' station
// follow the width. The enclosure's width runs along its local Z axis and its front face looks along +X. Written by
// docs/engineering/stage3-static-exterior-c282/checks/enclosure_source.py. Not a product of any maker.

"""

ASSEMBLY = f"""// The assembly: the named dimensions, the paint and the values derived from them. The model adds the components.
public class Enclosure @ "enclosure" {{
    public param width @ "width": Length = 240[mm];
    public param height @ "height": Length = 90[mm];
    public param depth @ "depth": Length = 120[mm];
    public param corner @ "corner": Length = 10[mm];
    public param display_margin @ "display-margin": Length = 15[mm];
    public param control_zone @ "control-zone": Length = 70[mm];
    public param paint @ "paint": Color = {PAINT};
    public derive display_right @ "display-right": Length = self.width - self.control_zone;
    public derive control_station @ "control-station": Length = self.width - self.control_zone / 2;
    public derive face @ "face": Length = self.depth / 2;
    geometry = empty();
}}

scene InstrumentEnclosure @ "instrument-enclosure" {{
    duration = 1[s];
    gravity = vector(world, 0[m/s^2], 0[m/s^2], 0[m/s^2]);
    object enclosure @ "enclosure": Enclosure {{
        placement = pose(world, vec3(0[m], 0.045[m], 0[m]), quat(1, 0, 0, 0));
        width = 240[mm];
        height = 90[mm];
        depth = 120[mm];
        corner = 10[mm];
        display_margin = 15[mm];
        control_zone = 70[mm];
        paint = {PAINT};
    }}
}}
"""


def source() -> str:
    return (HEADER + case_class() + "\n" + glass_class() + "\n" + knob_class("KnobDome") + "\n" + knob_class("KnobPointer")
            + "\n" + ASSEMBLY)


def bundle(text: str) -> dict:
    return {"schema_version": "ontokin.bundle/0.1", "entry": {"filename": "main.ok", "source": text}, "modules": []}


# The scripted assembly of NONCAR-TASK.md.
def binds(*pairs) -> list:
    return [{"param": p, "value": v} for p, v in pairs]


CONSTRUCTION = (
    ("Case", "case", binds(("width", "enclosure.width"), ("height", "enclosure.height"), ("depth", "enclosure.depth"),
                           ("corner", "enclosure.corner"), ("display_left", "enclosure.display_margin"),
                           ("display_right", "enclosure.display_right"), ("paint", "enclosure.paint"))),
    ("DisplayGlass", "display_glass", binds(("height", "enclosure.height"), ("depth", "enclosure.depth"),
                                            ("corner", "enclosure.corner"), ("display_left", "enclosure.display_margin"),
                                            ("display_right", "enclosure.display_right"))),
    ("KnobDome", "knob_upper", binds(("station", "enclosure.control_station"), ("face", "enclosure.face"),
                                     ("height", "enclosure.height"), ("side", "1"))),
    ("KnobDome", "knob_lower", binds(("station", "enclosure.control_station"), ("face", "enclosure.face"),
                                     ("height", "enclosure.height"), ("side", "-1"))),
)
WIDTH = {"path": "enclosure.width", "value": "300[mm]"}
REPLACEMENT = {"assembly": "enclosure", "part": "knob_upper", "component": "KnobPointer", "name": "knob_upper_pointer",
               "set": []}


def sha(data: bytes) -> str:
    return "sha256:" + hashlib.sha256(data).hexdigest()


C279_CHECKS = ROOT / "docs/engineering/stage3-first-shell-c279/checks"
HARNESS = ROOT / "docs/engineering/stage3-first-shell-c279/measure/measure_edit.py"
NODE = "/opt/homebrew/opt/node@22/bin/node"
CEILING = {"max_operations": 100_000, "max_elapsed_ms": 30_000}
STATES = ("assembled", "widened", "replaced")


def load(name: str, path: Path):
    import importlib.util
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def resources(program, glb: bytes) -> dict:
    """The product's own tessellation counter for the revision's stored program, beside its limits; triangles from the GLB."""
    from ontokin import program_runtime
    from ontokin.parametric import (MAX_TESSELLATION_UNITS, MAX_TRIANGLES_PER_SCENE, MAX_TRIANGLES_PER_GEOMETRY,
                                    MAX_TESSELLATION_MEMORY_BYTES, MAX_GLB_BYTES)
    from ontokin.parametric.delivery import build_glb
    import struct
    compiler = program_runtime.compile_program(program, profile="parametric-0.1")
    build_glb(compiler, program_revision=program.program_revision, entry_sha256=program.entry.revision)
    counter = compiler.tessellation_budget
    length = struct.unpack_from("<I", glb, 12)[0]
    document = json.loads(glb[20:20 + length])
    per_mesh = [sum(document["accessors"][p["indices"]]["count"] // 3 for p in mesh["primitives"]) for mesh in document["meshes"]]
    out = {"tessellation_units": counter.units, "units_limit": MAX_TESSELLATION_UNITS,
           "triangles_scene": counter.triangles, "triangles_scene_limit": MAX_TRIANGLES_PER_SCENE,
           "largest_geometry_triangles": max(per_mesh), "triangles_per_geometry_limit": MAX_TRIANGLES_PER_GEOMETRY,
           "mesh_memory_bytes": counter.memory, "memory_limit": MAX_TESSELLATION_MEMORY_BYTES,
           "glb_bytes": len(glb), "glb_limit": MAX_GLB_BYTES}
    out["within_limits"] = (out["tessellation_units"] <= out["units_limit"] and out["triangles_scene"] <= out["triangles_scene_limit"]
                            and out["largest_geometry_triangles"] <= out["triangles_per_geometry_limit"]
                            and out["mesh_memory_bytes"] <= out["memory_limit"] and out["glb_bytes"] <= out["glb_limit"])
    return out


def operations() -> dict:
    """The assembly's requests under C279's unchanged counting harness, in its ordinary mode, in a new store."""
    import tempfile
    m = load("c279_measure_edit", HARNESS)
    from ontokin.parametric.service import ParametricService
    from ontokin.parametric import entry
    from ontokin.authoring.interface import AuthoringInterface
    rows, n = [], [0]
    entry.MEMO.clear()
    with tempfile.TemporaryDirectory(prefix="c283-enclosure-ops-") as tmp:
        service = ParametricService(Path(tmp) / "s.sqlite3")
        counter = m.Counter()

        def send(label, request):
            n[0] += 1
            counted = m.counted(service, counter, {"schema_version": m.PROTOCOL, "project_id": "p", "request_id": f"r{n[0]}",
                                                   **request})
            rows.append({"request": label, "status": counted["status"], "operations": counted["operations_total"],
                         "elapsed_s": counted["elapsed_s"],
                         "within_ceiling": counted["status"] == "succeeded"
                         and counted["operations_total"] <= CEILING["max_operations"]
                         and counted["elapsed_s"] * 1000 <= CEILING["max_elapsed_ms"]})
            return counted
        try:
            with m.instrumented(service, counter):
                revision = send("create", {"operation": "create", "bundle": bundle(source()), "expected_program_revision": None,
                                           "requested_level": "evaluated"})["accepted_program_revision"]
                for component, name, values in CONSTRUCTION:
                    action = {"assembly": "enclosure", "component": component, "name": name, "offset": [0, 0, 0], "set": values}
                    patches = m.instantiate_patches(service, "p", revision, action)
                    revision = send(f"instantiate {name}", {"operation": "edit", "expected_program_revision": revision,
                                                            "requested_level": "evaluated", "patches": patches})["accepted_program_revision"]
                patches = m.edit_patches(service, "p", revision, WIDTH)
                revision = send("width 240 -> 300 mm", {"operation": "edit", "expected_program_revision": revision,
                                                        "requested_level": "evaluated", "patches": patches})["accepted_program_revision"]
                patches, _, _ = AuthoringInterface._replacement_patch(service.read_program("p", revision), REPLACEMENT)
                revision = send("replace knob_upper", {"operation": "edit", "expected_program_revision": revision,
                                                       "requested_level": "evaluated", "patches": patches})["accepted_program_revision"]
                send("export", {"operation": "export", "program_revision": revision, "destination": "ontokin.parametric-glb/0.1"})
        finally:
            service.close()
    entry.MEMO.clear()
    return {"harness": "docs/engineering/stage3-first-shell-c279/measure/measure_edit.py (unchanged), ordinary mode",
            "ceiling": CEILING, "requests": rows, "largest_operations": max(r["operations"] for r in rows),
            "passed": all(r["within_ceiling"] for r in rows)}


def assemble(work: Path, tools_dir: Path) -> dict:
    from ontokin.authoring.interface import AuthoringInterface
    import shutil
    check_delivery = load("c279_check_delivery", C279_CHECKS / "check_delivery.py")
    work.mkdir(parents=True, exist_ok=False)
    ui = AuthoringInterface.create_project(work / "store", "instrument-enclosure", bundle(source()), outputs=work / "out",
                                           call_timeout=600)
    steps, revisions = [], {"starting": ui.accepted()}
    try:
        def act(label, operation, arguments):
            result = ui.call(operation, {"request_id": f"script-{len(steps) + 1}", "expected_revision": ui.accepted(),
                                         **arguments})
            ok = "error" not in result and result.get("outcome", "accepted") in ("accepted", "succeeded", None)
            steps.append({"step": label, "operation": operation, "accepted": ok,
                          "revision": ui.accepted(), "error": result.get("error")})
            if not ok:
                raise RuntimeError(f"{label}: {json.dumps(result)[:600]}")
            return result
        for component, name, values in CONSTRUCTION:
            act(f"instantiate {name}", "instantiate",
                {"assembly": "enclosure", "component": component, "name": name, "offset": [0, 0, 0], "set": values})
        revisions["assembled"] = ui.accepted()
        act("width 240 -> 300 mm", "edit", {"set": [WIDTH]})
        revisions["widened"] = ui.accepted()
        act("replace knob_upper by KnobPointer", "replace", REPLACEMENT)
        revisions["replaced"] = ui.accepted()
        states = {}
        for label in STATES:
            revision = revisions[label]
            glb = ui.call("artifact", {"kind": "glb", "revision": revision})
            semantic = ui.call("artifact", {"kind": "semantic", "revision": revision})
            if "error" in glb or "error" in semantic:
                raise RuntimeError(f"{label}: export failed: {glb.get('error') or semantic.get('error')}")
            target = work / "states" / label
            target.mkdir(parents=True)
            shutil.copy(glb["handle"]["path"], target / "delivery.glb")
            shutil.copy(semantic["handle"]["path"], target / "delivery.semantic.json")
            data = (target / "delivery.glb").read_bytes()
            text = json.loads((target / "delivery.semantic.json").read_text(encoding="utf-8"))
            delivery = check_delivery.check_dir(target, Path(NODE), tools_dir.resolve())
            regions = delivery["deviation_bound"].get("regions", [])
            bounds = [{k: r.get(k) for k in ("object", "region", "bound_m", "tolerance_m", "bound_within_tolerance", "observed_max_m", "observation_within_bound") if k in r} for r in regions]
            worst = max((r.get("bound_mm") if r.get("bound_mm") is not None else (r.get("bound_m") or 0) * 1000
                         for r in regions), default=None)
            states[label] = {"revision": revision, "glb_sha256": sha(data), "glb_bytes": len(data),
                             "sidecar_names_revision": text.get("program_revision") == revision,
                             "bounds": bounds, "largest_bound_mm": worst,
                             "rows": {"T2": {"passed": delivery["verdicts"]["deviation"], "largest_bound_mm": worst,
                                             "target_mm": 1.0},
                                      "GLB": {"passed": delivery["verdicts"]["structure"] and delivery["verdicts"]["sidecar_names_glb"]},
                                      "normals": {"passed": delivery["verdicts"]["normals"]},
                                      "khronos": {"passed": delivery["verdicts"]["khronos"],
                                                  **{k: delivery["khronos_and_three"].get(k) for k in
                                                     ("validator_version", "errors", "warnings", "three_version", "failed")
                                                     if k in delivery["khronos_and_three"]}}}}
        parts = ui.call("state", {}).get("parts")
        programs = {label: ui.service.read_program(ui.project, revisions[label]) for label in STATES}
    finally:
        ui.close()
    ops = operations()
    for label in STATES:
        data = (work / "states" / label / "delivery.glb").read_bytes()
        budget = resources(programs[label], data)
        states[label]["rows"]["RS"] = {"passed": budget["within_limits"] is True and ops["passed"], "tessellation": budget,
                                       "requests_within_ceiling": ops["passed"]}
    passed = all(s["accepted"] for s in steps) and all(r["passed"] for s in states.values() for r in s["rows"].values())
    return {"schema": "ontokin.c283.enclosure-assembly/1", "task": "TASK-015", "requirement": ["REQ-013", "REQ-014", "REQ-022"],
            "code_revision": subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip(),
            "bundle_sha256": sha((PROJECT / "bundle.json").read_bytes()), "case_divisions": list(CASE_DIVISIONS),
            "revisions": revisions, "steps": steps, "states": states, "operations": ops, "parts_after": parts,
            "passed": passed}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--check", action="store_true", help="report files that differ from the generator's output")
    parser.add_argument("--assemble", type=Path, help="run the scripted assembly in a new directory")
    parser.add_argument("--tools", type=Path, help="the directory with the pinned Node packages (Khronos validator)")
    parser.add_argument("--record", type=Path)
    args = parser.parse_args(argv)
    if args.assemble:
        record = assemble(args.assemble, args.tools)
        text = json.dumps(record, indent=1) + "\n"
        if "/Users/" in text or "/Volumes/" in text:
            raise SystemExit("a home-directory path would be recorded")
        if args.record:
            args.record.parent.mkdir(parents=True, exist_ok=True)
            args.record.write_text(text, encoding="utf-8")
        print(text)
        return 0 if record["passed"] else 1
    text = source()
    files = {PROJECT / "main.ok": text, PROJECT / "bundle.json": json.dumps(bundle(text), indent=1, ensure_ascii=False) + "\n"}
    stale = []
    for path, content in files.items():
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
