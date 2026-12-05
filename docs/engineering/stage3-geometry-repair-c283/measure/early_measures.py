"""The first assembled copy's measures beside their limits (C283, TASK-008; REQ-008, REQ-025, DEC-017; adapted from C282's measure/early_measures.py).

    .venv/bin/python -B docs/engineering/stage3-geometry-repair-c283/measure/early_measures.py \
        --output docs/engineering/stage3-geometry-repair-c283/evidence/EARLY-MEASURES.json

With C279's unchanged counting harness (``stage3-first-shell-c279/measure/measure_edit.py``), in its ordinary mode
(the service's own budgets; no ceiling is raised), this drives ``ParametricService`` in process as the concise
interface drives it:

1. ``create`` of the starting project (``checks/exterior_source.py --starting``'s source), then each construction
   action of ``exterior_source.instantiate_plan()`` in order, each one ``edit`` request carrying ``instantiate``'s
   insertions: the ten prepared components and the four wheels, so that the result is the complete exterior;
2. from that revision, on one line of revisions in DEC-009's order, each from the previous accepted revision: the
   wheelbase 2,600 → 2,700 mm (exercise 1); one replacement (exercise 2), ``wheel_front_left`` replaced by
   ``WheelSetDished`` through ``replace``'s one edit; the paint (exercise 3); the overall height 1,450 → 1,500 mm
   (exercise 4's recovery);
3. one ``export`` of the constructed revision.

Each request's counted operations stand beside the ordinary ceiling of 100,000 operations and 30,000 ms. The
constructed revision is then compiled in this process for the tessellation budget: units, triangles (per
geometry and per scene), mesh memory and the GLB's size, each beside its limit (``ontokin/parametric``). Last,
each lamp's setback is checked against its bumper's face in the delivered GLB: the lens's front centre must lie
in front of the face along the lamp's axis, and its back behind it, so that the lens shows and stays attached.

These are engineering measurements on one host. They are not a scale limit or a benchmark.
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import math
import platform
from pathlib import Path
import struct
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
for path in (str(ROOT), str(HERE.parent / "checks")):
    if path not in sys.path:
        sys.path.insert(0, path)
import exterior_source  # noqa: E402

HARNESS = ROOT / "docs/engineering/stage3-first-shell-c279/measure/measure_edit.py"
CEILING = {"max_operations": 100_000, "max_elapsed_ms": 30_000}
EDITS = (("wheelbase", {"path": "car.wheelbase", "value": "2700[mm]"}),
         ("replacement", None),
         ("paint", {"path": "car.paint", "value": "rgba(0.55, 0.08, 0.06, 1)"}),
         ("height", {"path": "car.overall_height", "value": "1500[mm]"}))
REPLACEMENT = {"assembly": "car", "part": "wheel_front_left", "component": "WheelSetDished", "name": "wheel_front_left_dished",
               "set": []}


def harness():
    spec = importlib.util.spec_from_file_location("c279_measure_edit", HARNESS)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def row(counted: dict) -> dict:
    out = {"status": counted["status"], "operations": counted["operations_total"], "elapsed_s": counted["elapsed_s"],
           "tessellation_units": counted["tessellation_units_total"],
           "phases": {k: v["operations"] for k, v in counted["phases"].items()},
           "within_ceiling": counted["operations_total"] <= CEILING["max_operations"]
           and counted["elapsed_s"] * 1000 <= CEILING["max_elapsed_ms"]}
    if counted["status"] != "succeeded":
        out["diagnostics"] = [{k: d.get(k) for k in ("code", "message")} for d in counted["_response"].get("diagnostics", [])][:3]
    return out


def glb_nodes(glb: bytes) -> tuple[dict, bytes]:
    length = struct.unpack_from("<I", glb, 12)[0]
    doc = json.loads(glb[20:20 + length])
    return doc, glb[20 + length + 8:]


def positions(doc, binary, mesh_index):
    out = []
    for prim in doc["meshes"][mesh_index]["primitives"]:
        acc = doc["accessors"][prim["attributes"]["POSITION"]]
        view = doc["bufferViews"][acc["bufferView"]]
        start = view.get("byteOffset", 0) + acc.get("byteOffset", 0)
        stride = view.get("byteStride", 12)
        out += [struct.unpack_from("<3f", binary, start + i * stride) for i in range(acc["count"])]
    return out


def world_points(doc, binary):
    """Each named node's mesh positions in the world frame (translation, rotation, scale of the node chain)."""
    parents = {c: i for i, n in enumerate(doc["nodes"]) for c in n.get("children", [])}

    def apply(node, p):
        s = node.get("scale", [1, 1, 1]); p = [p[k] * s[k] for k in range(3)]
        x, y, z, w = node.get("rotation", [0, 0, 0, 1])
        q = (w, x, y, z)
        t = [2 * (q[2] * p[2] - q[3] * p[1]), 2 * (q[3] * p[0] - q[1] * p[2]), 2 * (q[1] * p[1] - q[2] * p[0])]
        p = [p[0] + q[0] * t[0] + (q[2] * t[2] - q[3] * t[1]), p[1] + q[0] * t[1] + (q[3] * t[0] - q[1] * t[2]),
             p[2] + q[0] * t[2] + (q[1] * t[1] - q[2] * t[0])]
        tr = node.get("translation", [0, 0, 0])
        return [p[k] + tr[k] for k in range(3)]

    out = {}
    for i, node in enumerate(doc["nodes"]):
        if "mesh" not in node:
            continue
        pts = []
        for p in positions(doc, binary, node["mesh"]):
            j, q = i, list(p)
            while j is not None:
                q = apply(doc["nodes"][j], q)
                j = parents.get(j)
            pts.append(q)
        out[node.get("name", str(i))] = pts
    return out


def lamp_setbacks(glb: bytes) -> list:
    """Each lamp's front and back along the car's length against its bumper's face at the lamp's centre."""
    doc, binary = glb_nodes(glb)
    pts = world_points(doc, binary)

    def find(fragment):
        return [n for n in pts if fragment in n]
    out = []
    for lamp, bumper, sign in (("head_lamps", "front_bumper", 1), ("tail_lamps", "rear_bumper", -1)):
        faces = [p for n in find(bumper) if "closure_strip" not in n for p in pts[n]]
        for name in find(lamp):
            lens = pts[name]
            cx = sum(p[0] for p in lens) / len(lens); cy = sum(p[1] for p in lens) / len(lens)
            near = [p for p in faces if abs(p[0] - cx) < 0.02 and abs(p[1] - cy) < 0.02]
            face = max(p[2] * sign for p in near) * sign if near else None
            front = max(p[2] * sign for p in lens) * sign
            back = min(p[2] * sign for p in lens) * sign
            out.append({"lamp": name, "bumper": bumper, "centre_m": [round(cx, 4), round(cy, 4)],
                        "face_station_m": None if face is None else round(face, 5),
                        "lens_front_station_m": round(front, 5), "lens_back_station_m": round(back, 5),
                        "proud_of_face_mm": None if face is None else round((front - face) * sign * 1000, 2),
                        "behind_face_mm": None if face is None else round((face - back) * sign * 1000, 2),
                        "shows_and_attached": face is not None and (front - face) * sign > 0 and (face - back) * sign > 0})
    return out


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args(argv)
    m = harness()
    from ontokin.parametric.service import ParametricService
    from ontokin.parametric import (DESTINATION, entry, MAX_TESSELLATION_UNITS, MAX_TESSELLATION_MEMORY_BYTES,
                                    MAX_TRIANGLES_PER_GEOMETRY, MAX_TRIANGLES_PER_SCENE, MAX_GLB_BYTES)
    from ontokin.authoring.interface import AuthoringInterface
    from ontokin import program_runtime
    _, starting = exterior_source.bundle(exterior_source.starting())
    record = {"schema": "ontokin.c283.early-measures/1", "task": "TASK-008",
              "code_revision": subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip(),
              "harness": "docs/engineering/stage3-first-shell-c279/measure/measure_edit.py (unchanged), ordinary mode",
              "host": {"python": platform.python_version(), "machine": platform.machine(), "system": platform.system()},
              "ceiling": CEILING, "construction": [], "edits": {}, "replacement": None, "export": None}
    entry.MEMO.clear()
    with tempfile.TemporaryDirectory(prefix="c283-measure-") as tmp:
        service = ParametricService(Path(tmp) / "s.sqlite3")
        counter = m.Counter()
        n = 0

        def send(request):
            nonlocal n
            n += 1
            return m.counted(service, counter, {"schema_version": m.PROTOCOL, "project_id": "p",
                                                 "request_id": f"r{n}", **request})
        try:
            with m.instrumented(service, counter):
                created = send({"operation": "create", "bundle": starting, "expected_program_revision": None,
                                "requested_level": "evaluated"})
                record["create_starting"] = row(created)
                revision = created["accepted_program_revision"]
                for action in exterior_source.instantiate_plan():
                    patches = m.instantiate_patches(service, "p", revision, action)
                    counted = send({"operation": "edit", "expected_program_revision": revision,
                                    "requested_level": "evaluated", "patches": patches})
                    record["construction"].append({"component": action["component"], "name": action["name"],
                                                   "bindings": len(action["set"])} | row(counted))
                    if counted["status"] != "succeeded":
                        break
                    revision = counted["accepted_program_revision"]
                constructed = revision
                record["constructed_revision"] = constructed
                # DEC-009's order on one line of revisions: wheelbase (1), replacement (2), paint (3), height (4's recovery).
                current = constructed
                for label, change in EDITS:
                    if label == "replacement":
                        if not hasattr(AuthoringInterface, "_replacement_patch"):
                            continue
                        patches, replacement, _ = AuthoringInterface._replacement_patch(service.read_program("p", current),
                                                                                        REPLACEMENT)
                        counted = send({"operation": "edit", "expected_program_revision": current,
                                        "requested_level": "evaluated", "patches": patches})
                        record["replacement"] = {"args": REPLACEMENT, "replacement": replacement, "from": current} | row(counted)
                    else:
                        patches = m.edit_patches(service, "p", current, change)
                        counted = send({"operation": "edit", "expected_program_revision": current,
                                        "requested_level": "evaluated", "patches": patches})
                        record["edits"][label] = {"change": change, "from": current} | row(counted)
                    current = counted["accepted_program_revision"] or current
                exported = send({"operation": "export", "program_revision": constructed, "destination": DESTINATION})
                record["export"] = row(exported) | {"glb_bytes": exported["_response"]["result"].get("total_bytes")}
                artifact = exported["_response"]["result"]["artifact_id"]
            with service._store.connection() as db:
                glb = bytes(db.execute("SELECT data FROM artifacts WHERE project_id=? AND id=?", ("p", artifact)).fetchone()["data"])
            program = service.read_program("p", constructed)
        finally:
            service.close()
    entry.MEMO.clear()
    compiler = program_runtime.compile_program(program, profile="parametric-0.1")
    budget = compiler.tessellation_budget
    doc, _ = glb_nodes(glb)
    per_geometry = max(sum(doc["accessors"][prim["indices"]]["count"] // 3 for prim in mesh["primitives"])
                       for mesh in doc["meshes"])
    record["tessellation"] = {
        "objects": len(compiler.model.objects),
        "units": budget.units, "units_limit": MAX_TESSELLATION_UNITS,
        "triangles_scene": budget.triangles, "triangles_scene_limit": MAX_TRIANGLES_PER_SCENE,
        "largest_geometry_triangles": per_geometry, "triangles_per_geometry_limit": MAX_TRIANGLES_PER_GEOMETRY,
        "memory_bytes": budget.memory, "memory_limit": MAX_TESSELLATION_MEMORY_BYTES,
        "glb_bytes": record["export"]["glb_bytes"], "glb_limit": MAX_GLB_BYTES}
    t = record["tessellation"]
    t["within_limits"] = (t["units"] <= t["units_limit"] and t["triangles_scene"] <= t["triangles_scene_limit"]
                          and t["largest_geometry_triangles"] <= t["triangles_per_geometry_limit"]
                          and t["memory_bytes"] <= t["memory_limit"] and (t["glb_bytes"] or 0) <= t["glb_limit"])
    record["lamp_setbacks"] = lamp_setbacks(glb)
    requests = [record["create_starting"], *record["construction"], *record["edits"].values(), record["export"]]
    if record["replacement"] is None:
        record["replacement_missing"] = "this revision's interface has no replace operation; the measure is incomplete"
    else:
        requests.append(record["replacement"])
    record["all_requests_within_ceiling"] = all(r["within_ceiling"] and r["status"] == "succeeded" for r in requests)
    record["largest_request"] = max(r["operations"] for r in requests)
    text = json.dumps(record, indent=1) + "\n"
    if "/Users/" in text or "/Volumes/" in text:
        raise SystemExit("a home-directory path would be recorded")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(text, encoding="utf-8")
    print(json.dumps({"largest_request": record["largest_request"], "all_within": record["all_requests_within_ceiling"],
                      "tessellation": record["tessellation"], "lamps": record.get("lamp_setbacks")}, indent=1))
    return 0 if record["all_requests_within_ceiling"] and t["within_limits"] and record["replacement"] is not None else 1


if __name__ == "__main__":
    sys.exit(main())
