"""The visual check of the closing ends: renders and measure (C283, TASK-013; REQ-010, REQ-011, DEC-008).

    TMPDIR="$(cd "$TMPDIR" && pwd -P)/" .venv/bin/python -B docs/engineering/stage3-geometry-repair-c283/checks/closing_views.py \
        --set NAME CANDIDATE.glb C282.glb OPEN.glb --stations FRONT_M REAR_M [--set ...] --output-dir NEW_DIR

A **compared set** is three deliveries of one configuration: the candidate, the control ``c282`` (C282's closing
construction, the strip alone: DEC-008's bright control) and the control ``open`` (the candidate without its closing
parts, which leaves the slot and the slit open: DEC-008's dark control). Each set is rendered by the pinned Blender 5.2.5 with the committed studio of the
concise interface's preview (``ontokin/authoring/blender_studio.py``'s ``load``, ``studio`` and its settings,
``ontokin/authoring/preview_settings.py``), with one camera for each view of the set, and measured by
``line_visibility.py`` on one path per view.

**The framings and views** (DEC-008):

- ``kept``: C282's judged camera (C282's ``evidence/VIEWS.json``, ``framing_cameras.views_camera``), front, rear and
  three-quarter views;
- ``fresh``: the candidate's own fresh framing by the preview's rule (``framing_from_bounds``), the same three views;
- ``detail``: one orthographic camera at each end, looking at it along the car's length (the front view's direction at
  the nose, the rear view's at the tail), centred on the centre line at ``DETAIL_HEIGHT`` above the ground and
  ``DETAIL_SCALE`` wide, so that a pixel is about a quarter of a millimetre: the closing slot (0.25 mm) and the floor's
  slit (0.6 mm) are each resolved; and one in the three-quarter view's direction at the nose, centred on the centre
  line at ``DETAIL_HEIGHT_THREE_QUARTER``. Their studio is the fresh framing's.

**What is judged.** The set's verdict (row CV) is taken on ``JUDGED``, the three detail views: they are the visual
check's declared framings (REQ-010, REQ-011). The six whole-car views, front, rear and three-quarter under the kept and
the fresh framing, are rendered, measured and recorded for the reading of the views (REQ-023), and decide nothing in
CV: at their scales a pixel is about 5 mm, a twentieth of a pixel for the slot and about a tenth for C282's slit. In
the first qualification run (CLOSING-REPAIR.md) neither control showed a line in the whole-car three-quarter views;
in the probe of TASK-008 C282's construction showed none in the fresh front view at 2,700 mm (its statistic 1.03
against a threshold of 1.12), so that those views would make CV inconclusive by chance of a pixel's phase. TASK-013's
rule, a framing in which a control is not detected is changed before the criteria record is committed, gave the
three-quarter detail first and then this set of judged views (CLOSING-REPAIR.md keeps both runs' results).

The kept and fresh studios are the preview's, built for their framing; every image is 1,024 by 768 pixels, without a
stamp. **The path** of a view is the closing end's centre line in the candidate's delivery: the vertices, within
``END_REACH`` of the end's closing station, of the bumper halves' closing-section curve and their floor-centre curve,
moved to the centre plane (x = 0). Blender projects each point with the render's camera and casts a ray from the camera
to it in the candidate's scene; a point counts unless the ray meets the scene more than ``VISIBLE_M`` before reaching it.
A point that something nearer hides is left out; a point at an opening of the candidate, where the ray passes through,
still counts, so that a candidate cannot hide its own opening from the path (in the first form of this rule a point
counted only where the ray met the scene within ``VISIBLE_M`` of it, which left out exactly the points of an opening:
CLOSING-REPAIR.md). The front and three-quarter views carry the front end's path, the rear view the rear end's, and
each detail its own end's.

The record binds every image to its delivery's SHA-256, its camera, its studio framing and the renderer, and gives each
view's three measures and the set's verdict. A set's verdict is ``passed`` only when every view's is.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

try:
    import bpy  # noqa: F401  (inside Blender)
    IN_BLENDER = True
except ImportError:
    IN_BLENDER = False

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
C282_VIEWS = ROOT / "docs/engineering/stage3-static-exterior-c282/evidence/VIEWS.json"
STUDIO = ROOT / "ontokin/authoring/blender_studio.py"
DETAIL_SCALE = 0.24         # metres across the detail image (1,024 pixels): 0.234 mm a pixel
DETAIL_HEIGHT = 0.19        # metres above the ground at the detail image's centre
DETAIL_DISTANCE = 3.0       # metres from the centre to the detail camera
DETAIL_HEIGHT_THREE_QUARTER = 0.30   # metres above the ground at the three-quarter detail's centre
JUDGED = ("detail-front", "detail-rear", "detail-three-quarter")
ROLES = ("candidate", "c282", "open")
END_REACH = 0.32            # metres from the closing station within which the path's vertices are taken
VISIBLE_M = 0.002           # a path point counts unless the camera's ray meets the scene more than this before it
VIEWS = {"front": [0.0, -1.0, 0.0], "rear": [0.0, 1.0, 0.0], "three-quarter": [1.0, -1.0, 0.7]}
END_OF_VIEW = {"front": "front", "three-quarter": "front", "rear": "rear"}
CURVES = {"front": ("car.front_bumper", ("nose-closure", "nose-closure:mirror", "floor-centre", "floor-centre:mirror")),
          "rear": ("car.rear_bumper", ("tail-closure", "tail-closure:mirror", "floor-centre", "floor-centre:mirror"))}


# ----------------------------------------------------------------------------------------------- inside Blender
def blender_main():
    from mathutils import Vector
    from bpy_extras.object_utils import world_to_camera_view
    job = json.loads(Path(sys.argv[sys.argv.index("--") + 1]).read_text(encoding="utf-8"))
    source = STUDIO.read_text(encoding="utf-8")
    studio = {"__name__": "blender_studio_module", "__file__": str(STUDIO)}
    exec(compile(source[:source.rindex("\nmain()")], str(STUDIO), "exec"), studio)
    sys.path.insert(0, str(ROOT))
    from ontokin.authoring.preview_settings import SETTINGS
    settings = dict(SETTINGS)
    out = {"renders": []}
    for task in job["tasks"]:
        for lighting in ("kept", "fresh"):
            # a fresh scene for each studio; the first import is checked against the GLB's own accessors
            imported, result, low, high = studio["load"](settings, task["glb"], check=lighting == "kept")
            if lighting == "kept":
                check = result
                fresh = task.get("fresh") or studio["framing_from_bounds"](low, high, settings)
                out.setdefault("fresh_framings", {})[task["label"]] = fresh
            scene = bpy.context.scene
            framing = job["kept"] if lighting == "kept" else fresh
            studio["studio"](settings, framing)
            cameras = []
            if lighting == "kept":
                cameras = [(f"kept-{v}", v, job["kept"]) for v in VIEWS]
            else:
                cameras = [(f"fresh-{v}", v, fresh) for v in VIEWS]
                for name, (view, centre) in job["detail_centres"].items():
                    cameras.append((name, view, {"center": centre, "ortho_scale": DETAIL_SCALE,
                                                 "distance": DETAIL_DISTANCE}))
            for name, view, cam in cameras:
                data = bpy.data.cameras.new("camera-" + name)
                data.type = "ORTHO"
                data.ortho_scale = cam["ortho_scale"]
                data.clip_end = cam["distance"] * 10
                camera = bpy.data.objects.new("camera-" + name, data)
                direction = Vector(VIEWS[view]).normalized()
                camera.location = Vector(cam["center"]) + direction * cam["distance"]
                camera.rotation_euler = (-direction).to_track_quat("-Z", "Y").to_euler()
                scene.collection.objects.link(camera)
                scene.camera = camera
                render = scene.render
                render.resolution_x, render.resolution_y = settings["view_pixels"]
                render.resolution_percentage = 100
                render.use_stamp = False
                render.image_settings.file_format = "PNG"
                render.image_settings.color_mode = "RGB"
                render.image_settings.compression = settings["png_compression"]
                path = os.path.join(job["output_dir"], f"{task['label']}-{name}.png")
                render.filepath = path
                bpy.ops.render.render(write_still=True)
                bpy.context.view_layer.update()
                end = END_OF_VIEW.get(view, view)
                projected = []
                depsgraph = bpy.context.evaluated_depsgraph_get()
                for p in job["paths"][end]:
                    world = Vector((p[0], -p[2], p[1]))
                    ndc = world_to_camera_view(scene, camera, world)
                    origin = world + direction * cam["distance"]
                    hit, location, *_ = scene.ray_cast(depsgraph, origin, -direction, distance=cam["distance"] * 2)
                    seen = not (hit and (location - origin).length < cam["distance"] - VISIBLE_M)   # not occluded
                    projected.append([ndc.x * render.resolution_x - 0.5, (1 - ndc.y) * render.resolution_y - 0.5, seen])
                out["renders"].append({"label": task["label"], "name": name, "view": view, "end": end, "file": os.path.basename(path),
                                       "camera": {"center": list(cam["center"]), "ortho_scale": cam["ortho_scale"],
                                                  "distance": cam["distance"], "direction": list(VIEWS[view])},
                                       "studio_framing": lighting, "path": projected})
                bpy.data.objects.remove(camera)
        out.setdefault("import_checks", {})[task["label"]] = {
            "passed": check["passed"], "failures": check["failures"][:3],
            **{k: check.get(k) for k in ("tolerance_m", "objects_checked", "max_coordinate_difference_m")},
            "normals": {k: (check.get("normals") or {}).get(k) for k in ("method", "correspondence", "corners_compared",
                                                                         "max_angle_deg", "tolerance_deg", "enforced")}}
    Path(job["output_dir"], f"blender-{job['name']}.json").write_text(json.dumps(out), encoding="utf-8")


# ----------------------------------------------------------------------------------------------- host side
def sha(data: bytes) -> str:
    return "sha256:" + hashlib.sha256(data).hexdigest()


def blender() -> Path:
    base = ROOT.parent.parent if ROOT.parent.name == "OntoKin-worktrees" else ROOT.parent
    return base / "OntoKin-local/tools/blender-5.2.5-macos-arm64/Blender.app/Contents/MacOS/Blender"


def kept_camera() -> dict:
    return json.loads(C282_VIEWS.read_text(encoding="utf-8"))["framing_cameras"]["views_camera"]


def glb_json(data: bytes) -> tuple[dict, bytes]:
    import struct
    length = struct.unpack_from("<I", data, 12)[0]
    return json.loads(data[20:20 + length]), data[20 + length + 8:]


def end_paths(glb: bytes, stations: dict) -> dict:
    """Each end's path: its curves' vertices within END_REACH of its closing station, moved to x = 0 (glTF metres)."""
    import struct
    doc, binary = glb_json(glb)
    objects = {o["path"]: o for o in doc["extras"]["ontokin"]["objects"]}
    nodes = {n.get("name"): n for n in doc["nodes"]}
    out = {}
    for end, (path, names) in CURVES.items():
        obj, node = objects[path], nodes[path]
        t = node.get("translation", [0.0, 0.0, 0.0])
        if node.get("rotation", [0, 0, 0, 1]) != [0, 0, 0, 1] or node.get("scale", [1, 1, 1]) != [1, 1, 1]:
            raise ValueError(f"{path}: a rotated or scaled node is not read here")
        primitives = {r["name"]: r["primitive"] for r in obj["regions"]}
        points = []
        for curve in obj["curves"]:
            if curve["name"] not in names:
                continue
            for on in curve["on"]:
                prim = doc["meshes"][node["mesh"]]["primitives"][primitives[on["region"]]]
                acc = doc["accessors"][prim["attributes"]["POSITION"]]
                view = doc["bufferViews"][acc["bufferView"]]
                start = view.get("byteOffset", 0) + acc.get("byteOffset", 0)
                stride = view.get("byteStride", 12)
                for v in on["vertices"]:
                    x, y, z = struct.unpack_from("<3f", binary, start + v * stride)
                    x, y, z = x + t[0], y + t[1], z + t[2]
                    if abs(z - stations[end]) <= END_REACH:
                        points.append((0.0, round(y, 6), round(z, 6)))
        out[end] = sorted(set(points), key=lambda p: (p[2], p[1]))
    return out


def detail_centres(stations: dict) -> dict:
    """Each detail camera's view and centre, in Blender coordinates (x, -z, y), on the centre line at the closing station."""
    return {"detail-front": ("front", [0.0, -stations["front"], DETAIL_HEIGHT]),
            "detail-rear": ("rear", [0.0, -stations["rear"], DETAIL_HEIGHT]),
            "detail-three-quarter": ("three-quarter", [0.0, -stations["front"], DETAIL_HEIGHT_THREE_QUARTER])}


def run_blender(job: dict, work: Path) -> dict:
    path = work / f"job-{job['name']}.json"
    path.write_text(json.dumps(job), encoding="utf-8")
    flags = ["--background", "--factory-startup", "--offline-mode", "--disable-autoexec", "--python-exit-code", "1"]
    done = subprocess.run([str(blender()), *flags, "--python", str(Path(__file__).resolve()), "--", str(path)],
                          capture_output=True, text=True, timeout=7200)
    (work / f"blender-{job['name']}.log").write_text(done.stdout[-20000:] + done.stderr[-20000:], encoding="utf-8")
    if done.returncode != 0:
        raise RuntimeError(f"Blender failed for {job['name']}: {done.stderr[-2000:]}")
    return json.loads((work / f"blender-{job['name']}.json").read_text(encoding="utf-8"))


def compared_set(name: str, glbs: dict, stations: dict, out_dir: Path) -> dict:
    """Render and measure one compared set: glbs maps candidate, c282 and open to their GLB files."""
    import line_visibility as L
    data = {role: Path(p).read_bytes() for role, p in glbs.items()}
    paths = end_paths(data["candidate"], stations)
    record = {"name": name, "stations_m": stations, "deliveries": {r: {"sha256": sha(d), "bytes": len(d)} for r, d in data.items()},
              "path_points": {e: len(p) for e, p in paths.items()}, "views": {}}
    base = {"output_dir": str(out_dir), "kept": kept_camera(), "detail_centres": detail_centres(stations), "paths": paths}
    first = run_blender(base | {"name": f"{name}-candidate", "tasks": [
        {"label": f"{name}-candidate", "glb": str(glbs["candidate"])}]}, out_dir)
    fresh = first["fresh_framings"][f"{name}-candidate"]
    rest = run_blender(base | {"name": f"{name}-controls", "tasks": [
        {"label": f"{name}-{role}", "glb": str(glbs[role]), "fresh": fresh}
        for role in ("c282", "open")]}, out_dir)
    record["fresh_framing"] = fresh
    record["import_checks"] = first["import_checks"] | rest["import_checks"]
    record["renders"] = {f"{r['label'].rsplit('-', 1)[1]}/{r['name']}": r for r in first["renders"] + rest["renders"]}
    return measure_set(record, out_dir)


def measure_set(record: dict, out_dir: Path) -> dict:
    """Measure a rendered set's images (again) from its record's renders and set its views and verdict."""
    import line_visibility as L
    renders = record["renders"]
    record["views"] = {}
    for view in sorted({k.split("/", 1)[1] for k in renders}):
        cand = renders[f"candidate/{view}"]
        entry = {"view": cand["view"], "end": cand["end"], "camera": cand["camera"], "studio_framing": cand["studio_framing"],
                 "judged": view in JUDGED, "visible_path_points": sum(1 for p in cand["path"] if p[2]), "images": {},
                 "measures": {}}
        for role in ROLES:
            r = renders[f"{role}/{view}"]
            png = (out_dir / r["file"]).read_bytes()
            entry["images"][role] = {"file": r["file"], "sha256": sha(png), "same_camera_as_candidate": r["camera"] == cand["camera"]}
            entry["measures"][role] = L.measure(L.read_png(png), cand["path"])
        entry["verdict"] = L.verdict(entry["measures"]["candidate"], {r: entry["measures"][r] for r in ROLES[1:]})
        if not all(i["same_camera_as_candidate"] for i in entry["images"].values()):
            entry["verdict"] = {"result": "inconclusive", "reason": "the set's images do not share one camera"}
        record["views"][view] = entry
    results = [v["verdict"]["result"] for v in record["views"].values() if v["judged"]]
    missing = [v for v in JUDGED if v not in record["views"]]
    record["result"] = ("inconclusive" if missing else "passed" if all(r == "passed" for r in results) else
                        "failed" if "failed" in results else "inconclusive")
    if missing:
        record["missing_views"] = missing
    return record


def run(sets: list, output_dir: Path) -> dict:
    output_dir.mkdir(parents=True, exist_ok=False)
    record = {"schema": "ontokin.c283.closing-views/1", "requirement": ["REQ-010", "REQ-011"],
              "code_revision": subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip(),
              "renderer": "Blender 5.2.5 (OntoKin-local/tools/blender-5.2.5-macos-arm64), the preview's committed settings",
              "measure": "checks/line_visibility.py", "parameters": __import__("line_visibility").PARAMETERS,
              "detail": {"scale_m": DETAIL_SCALE, "height_m": DETAIL_HEIGHT, "distance_m": DETAIL_DISTANCE},
              "path": {"end_reach_m": END_REACH, "visible_m": VISIBLE_M}, "kept_camera": kept_camera(), "sets": {}}
    for name, glbs, stations in sets:
        record["sets"][name] = compared_set(name, glbs, stations, output_dir)
    record["result"] = ("passed" if all(s["result"] == "passed" for s in record["sets"].values()) else
                        "failed" if any(s["result"] == "failed" for s in record["sets"].values()) else "inconclusive")
    (output_dir / "CLOSING-VIEWS.json").write_text(json.dumps(record, indent=1) + "\n", encoding="utf-8")
    return record


def remeasure(output_dir: Path) -> dict:
    """Measure a finished output directory's images again with the present measure (its renders are kept)."""
    import line_visibility as L
    record = json.loads((output_dir / "CLOSING-VIEWS.json").read_text(encoding="utf-8"))
    for s in record["sets"].values():
        measure_set(s, output_dir)
    record["parameters"] = L.PARAMETERS
    record["result"] = ("passed" if all(s["result"] == "passed" for s in record["sets"].values()) else
                        "failed" if any(s["result"] == "failed" for s in record["sets"].values()) else "inconclusive")
    record["measured_again"] = {"code_revision": subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True,
                                                                 text=True).stdout.strip()}
    (output_dir / "CLOSING-VIEWS.json").write_text(json.dumps(record, indent=1) + "\n", encoding="utf-8")
    return record


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--set", nargs=4, action="append", metavar=("NAME", "CANDIDATE", "C282", "OPEN"))
    parser.add_argument("--stations", nargs=2, type=float, action="append", metavar=("FRONT_M", "REAR_M"))
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--measure-only", action="store_true", help="measure an output directory's images again")
    args = parser.parse_args(argv)
    if args.measure_only:
        record = remeasure(args.output_dir)
    else:
        if not args.set or len(args.stations or ()) != len(args.set):
            parser.error("give one --stations for each --set")
        sets = [(n, {"candidate": c, "c282": b, "open": d}, {"front": f, "rear": r})
                for (n, c, b, d), (f, r) in zip(args.set, args.stations)]
        record = run(sets, args.output_dir)
    print(json.dumps({n: {v: e["verdict"]["result"] for v, e in s["views"].items()} | {"result": s["result"]}
                      for n, s in record["sets"].items()}, indent=1))
    return 0 if record["result"] == "passed" else 1


if IN_BLENDER:
    blender_main()
elif __name__ == "__main__":
    sys.path.insert(0, str(HERE))
    sys.exit(main())
