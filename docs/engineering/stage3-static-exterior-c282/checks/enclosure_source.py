"""The non-car project, a small instrument enclosure, and its scripted assembly (C282, TASK-016, REQ-027, DEC-011).

    .venv/bin/python -B docs/engineering/stage3-static-exterior-c282/checks/enclosure_source.py [--check]
    .venv/bin/python -B docs/engineering/stage3-static-exterior-c282/checks/enclosure_source.py --assemble WORK_DIR \
        [--record FILE]

Writes ``examples/authoring/instrument-enclosure/main.ok`` and its ``bundle.json``: the prepared project of
NONCAR-TASK.md. Its entry declares four placeable components (each with a public ``parent_frame`` and ``offset``):

- ``Case``: the enclosure's body, a section loft along its width with flat faces and rounded edges, open over a
  display opening on its front face between the sections ``display-left`` and ``display-right``;
- ``DisplayGlass``: a thin closed box over the opening, just in front of the face, that reaches past the opening's
  edges by a declared overlap;
- ``KnobDome`` and ``KnobPointer``: two kinds of control knob, solids of revolution with the same attachment
  parameters (station along the width, face, height, side), so that one can replace the other.

and one assembly object ``enclosure`` with the named dimensions, the paint and derived values (the display's right
edge and the controls' station follow the width). The assembly holds no component.

``--assemble`` performs the task's scripted assembly through the concise interface in process, in a new store under
WORK_DIR: four ``instantiate`` actions, the width edit, the replacement of the upper knob and a comparable preview
when a renderer is available; then it exports each revision's GLB and sidecar and runs ``tools/verify_parametric_glb.py``
on them. This is the host's check that the project can be assembled (TASK-016), not the model's session.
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
PROJECT = ROOT / "examples/authoring/instrument-enclosure"

PAINT = "rgba(0.2, 0.22, 0.25, 1)"
# The profile starts at the back so that the display opening (front-low to front-high) does not touch the closed
# profile's seam at its first knot: an opening there fails inside the loft's tessellation (OKA-E-INTERNAL, a KeyError in
# ontokin/parametric/backend.py's seam lines; recorded in NONCAR-TASK.md, not repaired in this scope).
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
            + '    geometry = section_loft("case", "open_surface", "both", 6, 6, material("paint", self.paint, 0.0, 0.35),\n'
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


def assemble(work: Path) -> dict:
    from ontokin.authoring.interface import AuthoringInterface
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
        deliveries = {}
        for label, revision in revisions.items():
            glb = ui.call("artifact", {"kind": "glb", "revision": revision})
            semantic = ui.call("artifact", {"kind": "semantic", "revision": revision})
            if "error" in glb or "error" in semantic:
                raise RuntimeError(f"{label}: export failed: {glb.get('error') or semantic.get('error')}")
            glb_path, sidecar_path = Path(glb["handle"]["path"]), Path(semantic["handle"]["path"])
            if label == "starting":            # no component placed: the document declares no parametric object
                deliveries[label] = {"revision": revision, "glb_bytes": glb_path.stat().st_size,
                                     "glb_sha256": sha(glb_path.read_bytes()), "verify_parametric_glb": None}
                continue
            check = subprocess.run([sys.executable, "-B", str(ROOT / "tools/verify_parametric_glb.py"), str(glb_path),
                                    "--sidecar", str(sidecar_path)], capture_output=True, text=True)
            deliveries[label] = {"revision": revision, "glb_sha256": sha(glb_path.read_bytes()),
                                 "glb_bytes": glb_path.stat().st_size,
                                 "sidecar_sha256": sha(sidecar_path.read_bytes()),
                                 "verify_parametric_glb": {"exit": check.returncode,
                                                           "last_lines": check.stdout.strip().splitlines()[-3:]
                                                           + check.stderr.strip().splitlines()[-3:]}}
        parts = ui.call("state", {}).get("parts")
    finally:
        ui.close()
    return {"schema": "ontokin.c282.enclosure-assembly/1", "task": "TASK-016", "requirement": ["REQ-027"],
            "code_revision": subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip(),
            "bundle_sha256": sha((PROJECT / "bundle.json").read_bytes()) if (PROJECT / "bundle.json").exists() else None,
            "revisions": revisions, "steps": steps, "deliveries": deliveries, "parts_after": parts,
            "passed": all(s["accepted"] for s in steps) and all(d["verify_parametric_glb"]["exit"] == 0
                                                                 for d in deliveries.values() if d["verify_parametric_glb"])}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--check", action="store_true", help="report files that differ from the generator's output")
    parser.add_argument("--assemble", type=Path, help="run the scripted assembly in a new directory")
    parser.add_argument("--record", type=Path)
    args = parser.parse_args(argv)
    if args.assemble:
        record = assemble(args.assemble)
        text = json.dumps(record, indent=1) + "\n"
        if "/Users/" in text:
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
