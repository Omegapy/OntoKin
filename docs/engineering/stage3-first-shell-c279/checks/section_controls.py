"""Controls of the body section's boundary, arch and symmetry rows, and the cowl's normals (C279, TASK-024, TASK-025).

    .venv/bin/python -B docs/engineering/stage3-first-shell-c279/checks/section_controls.py RESULTS_DIR --output FILE

RESULTS_DIR is an output directory of ``body_section_eval.py``. For each delivered set it shows that the
checks can fail. Each control changes a copy of the declaration or the sidecar, never the delivery:

- B2: the axle declared 2 mm forward of its source position;
- B1: the cabin strip's placement moved 0.1 mm up;
- S1 and B1: one control point of the mirror boundary moved 0.1 mm off the centre plane.

It also measures, on the delivered GLB, the angle between the two components' corner normals at their
shared positions along the cowl. That is the boundary between two components, which each loft ends
with its own one-sided tangent.
"""
from __future__ import annotations

import argparse
import copy
import importlib.util
import json
import math
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[4]


def tool(name: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / "tools" / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def failed(result, row, contains):
    rows = [r for r in result["rows"] if r["row"] == row and contains in r["name"]]
    return bool(rows) and not all(r["passed"] for r in rows), rows


def cowl_normals(glb: bytes) -> dict:
    verify = tool("verify_parametric_glb")
    document, binary = verify.read_glb(glb)
    by_node = {}
    for node in document["nodes"]:
        if "mesh" not in node or node["name"] not in ("car.front", "car.cabin"):
            continue
        t = node.get("translation", [0, 0, 0])
        for primitive in document["meshes"][node["mesh"]]["primitives"]:
            positions = verify.read_accessor(document, binary, primitive["attributes"]["POSITION"], [])
            normals = verify.read_accessor(document, binary, primitive["attributes"]["NORMAL"], [])
            for p, n in zip(positions, normals):
                key = tuple(round(p[k] + t[k], 6) for k in range(3))
                by_node.setdefault(node["name"], {}).setdefault(key, []).append(n)
    front, cabin = by_node.get("car.front", {}), by_node.get("car.cabin", {})
    shared = set(front) & set(cabin)
    worst = 0.0
    for key in shared:
        for a in front[key]:
            for b in cabin[key]:
                dot = sum(x * y for x, y in zip(a, b)) / (math.sqrt(sum(x * x for x in a)) * math.sqrt(sum(x * x for x in b)))
                worst = max(worst, math.degrees(math.acos(max(-1.0, min(1.0, dot)))))
    return {"shared_positions": len(shared), "max_angle_deg": round(worst, 4)}


def run(directory: Path) -> dict:
    shape = tool("parametric_shape_check")
    out = []
    for target in sorted(p for p in directory.iterdir() if (p / "declaration.json").is_file()):
        sidecar = json.loads((target / "body-section.semantic.json").read_text(encoding="utf-8"))
        decl = json.loads((target / "declaration.json").read_text(encoding="utf-8"))
        record = {"set": target.name, "controls": {}}
        moved = copy.deepcopy(decl)
        moved["arches"][0]["axle_m"][0] += 0.002
        ok, rows = failed(shape.check(sidecar, moved), "B2", "centre")
        record["controls"]["B2 axle displaced 2 mm"] = {"failed_as_it_should": ok, "rows": rows}
        shifted = copy.deepcopy(sidecar)
        next(o for o in shifted["objects"] if o["path"] == "car.cabin")["placement"]["position_m"][1] += 0.0001
        ok, rows = failed(shape.check(shifted, {"shared_boundaries": decl["shared_boundaries"]}), "B1", "cowl")
        record["controls"]["B1 cabin placement moved 0.1 mm"] = {"failed_as_it_should": ok, "rows": rows}
        bent = copy.deepcopy(sidecar)
        source = next(o for o in bent["objects"] if o["path"] == "car.front")["geometry"]["source"]
        source["sections"][2]["profile"]["knots"][0]["position_m"][0] = 0.0001
        ok, rows = failed(shape.check(bent, {}), "B1", "mirror boundary")
        record["controls"]["mirror boundary moved 0.1 mm off the plane"] = {"failed_as_it_should": ok, "rows": rows}
        record["cowl_normals"] = cowl_normals((target / "body-section.glb").read_bytes())
        out.append(record)
    return {"schema": "ontokin.c279.section-controls/1", "results": directory.name, "sets": out,
            "all_controls_failed_as_they_should": all(c["failed_as_it_should"] for s in out for c in s["controls"].values())}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("results", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args(argv)
    record = run(args.results)
    args.output.write_text(json.dumps(record, indent=1, default=str) + "\n", encoding="utf-8")
    for s in record["sets"]:
        print(s["set"], {k: v["failed_as_it_should"] for k, v in s["controls"].items()}, s["cowl_normals"])
    return 0 if record["all_controls_failed_as_they_should"] else 1


if __name__ == "__main__":
    sys.exit(main())
