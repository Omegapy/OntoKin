"""Deliver and judge the body section at the four dimension sets (C279, TASK-021, TASK-024, TASK-025).

    .venv/bin/python -B docs/engineering/stage3-first-shell-c279/checks/body_section_eval.py \
        --output-dir NEW_DIR [--bundle examples/authoring/body-section/bundle.json]

For each set (wheelbase 2,600 or 2,700 mm; overall height 1,450 or 1,500 mm) the body section is
created as a project of the concise interface ``ontokin.author/0.2`` (the base set from the bundle; the
others by one interface edit each, against the accepted revision, of the authored literals
``car.wheelbase`` and ``car.overall_height``), and its GLB and semantic sidecar are delivered through the interface's
``artifact`` operation. Each delivery is judged by the independent shape evaluation
(``tools/parametric_shape_check.py``, rows E1, E2, B1, B2, S1), the independent deviation bound
(``tools/parametric_deviation_bound.py``, T2) and the independent GLB checker
(``tools/verify_parametric_glb.py``: structure, free boundaries, normals). The declaration of each row
is computed here from the set's named dimensions. Output: NEW_DIR/RESULTS.json and the deliveries.
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import shutil
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
SETS = [("base", 2.600, 1.450), ("wheelbase", 2.700, 1.450), ("height", 2.600, 1.500), ("both", 2.700, 1.500)]
TIRE_RADIUS = (16 * 25.4 + 2 * 205 * 0.55) / 2 / 1000     # the nominal radius, 315.95 mm
ARCH_CROWN, ARCH_MIN = 0.045, 0.020


def tool(name: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / "tools" / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def declaration(wheelbase: float, height: float) -> dict:
    front_axle = 0.850 + wheelbase
    return {
        "envelope": {"body_width_m": 1.800, "overall_height_m": height, "ground_clearance_m": 0.140},
        "runs": [
            {"name": "the roof's centre line is level at the overall height", "object": "car.cabin", "kind": "level",
             "axis": "y", "value_m": height, "knot": "top-centre", "first_section": "roof-rear", "last_section": "roof-front"},
            {"name": "the cabin strip stays at or below the overall height", "object": "car.cabin", "kind": "at_most",
             "axis": "y", "value_m": height},
            {"name": "the front body stays at or below the hood's highest knot (cowl, 900 mm)", "object": "car.front",
             "kind": "at_most", "axis": "y", "value_m": 0.900},
            {"name": "the floor's edge is level at the ground clearance from the cowl to the bumper", "object": "car.front",
             "kind": "level", "axis": "y", "value_m": 0.140, "knot": "floor-centre", "first_section": "cowl",
             "last_section": "bumper"},
            {"name": "the front body stays within the half width", "object": "car.front", "kind": "at_most",
             "axis": "x", "value_m": 0.900},
            {"name": "the front body ends at the overall length", "object": "car.front", "kind": "at_most",
             "axis": "z", "value_m": 0.850 + wheelbase + 0.850},
        ],
        "shared_boundaries": [{"name": "front body and cabin at the cowl", "a": {"object": "car.front", "section": "cowl"},
                               "b": {"object": "car.cabin", "section": "cowl"}}],
        "arches": [{"name": "front arch", "object": "car.front", "opening": "front-arch", "axle_m": [front_axle, TIRE_RADIUS],
                    "tire_radius_m": TIRE_RADIUS, "crown_clearance_m": ARCH_CROWN, "minimum_clearance_m": ARCH_MIN}],
        "symmetry": {"objects": ["car.front", "car.cabin"], "plane": "yz"},
    }


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def run(bundle_path: Path, out: Path) -> dict:
    from ontokin.authoring.interface import AuthoringInterface
    shape, bound, verify = tool("parametric_shape_check"), tool("parametric_deviation_bound"), tool("verify_parametric_glb")
    bundle = json.loads(bundle_path.read_text(encoding="utf-8"))
    results = []
    with tempfile.TemporaryDirectory(prefix="c279-section-") as tmp:
        ui = AuthoringInterface.create_project(Path(tmp) / "store", "body-section", bundle, outputs=Path(tmp) / "out")
        try:
            current = {"car.wheelbase": 2.600, "car.overall_height": 1.450}
            for name, wheelbase, height in SETS:
                wanted = {"car.wheelbase": wheelbase, "car.overall_height": height}
                changes = [{"path": p, "value": f"{v * 1000:g}[mm]"} for p, v in wanted.items() if v != current[p]]
                edits = []
                revision = ui.accepted()
                if changes:
                    edit = ui.call("edit", {"request_id": f"set-{name}", "expected_revision": revision, "set": changes})
                    edits.append({"set": changes, "outcome": edit.get("outcome"), "reason": edit.get("reason")})
                    if edit.get("outcome") != "accepted":
                        results.append({"set": name, "edits": edits, "passed": None})
                        continue
                    revision = edit["edit_revision"]
                    current = wanted
                glb = ui.call("artifact", {"kind": "glb", "revision": revision})["handle"]
                semantic = ui.call("artifact", {"kind": "semantic", "revision": revision})["handle"]
                record = {"set": name, "wheelbase_m": wheelbase, "overall_height_m": height, "revision": revision, "edits": edits,
                          "glb_state": glb["state"], "semantic_state": semantic["state"]}
                if glb["state"] == "ready" and semantic["state"] == "ready":
                    target = out / name
                    target.mkdir(parents=True)
                    raw, side = Path(glb["path"]).read_bytes(), Path(semantic["path"]).read_bytes()
                    (target / "body-section.glb").write_bytes(raw)
                    (target / "body-section.semantic.json").write_bytes(side)
                    record["glb"] = {"sha256": sha(raw), "bytes": len(raw)}
                    record["sidecar"] = {"sha256": sha(side), "bytes": len(side)}
                    sidecar = json.loads(side)
                    decl = declaration(wheelbase, height)
                    (target / "declaration.json").write_text(json.dumps(decl, indent=1) + "\n", encoding="utf-8")
                    record["shape"] = shape.check(sidecar, decl)
                    record["deviation_bound"] = bound.judge(sidecar, raw)
                    document, binary = verify.read_glb(raw)
                    record["verify_parametric_glb"] = verify.check(document, binary)
                    record["normals"] = verify.check_normals(document, binary, sidecar)
                    record["passed"] = {"shape": record["shape"]["passed"],
                                        "deviation_bound": record["deviation_bound"].get("passed"),
                                        "structure": record["verify_parametric_glb"].get("passed"),
                                        "normals": record["normals"].get("passed")}
                results.append(record)
        finally:
            ui.close()
    return {"schema": "ontokin.c279.body-section-eval/1", "bundle": str(bundle_path.relative_to(ROOT)),
            "bundle_sha256": sha(bundle_path.read_bytes()), "sets": results}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--bundle", type=Path, default=ROOT / "examples/authoring/body-section/bundle.json")
    args = parser.parse_args(argv)
    if args.output_dir.exists() and any(args.output_dir.iterdir()):
        parser.error("the output directory must be new or empty")
    args.output_dir.mkdir(parents=True, exist_ok=True)
    record = run(args.bundle.resolve(), args.output_dir)
    record["revision"] = __import__("subprocess").run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True,
                                                     text=True).stdout.strip()
    (args.output_dir / "RESULTS.json").write_text(json.dumps(record, indent=1, default=str) + "\n", encoding="utf-8")
    for r in record["sets"]:
        print(r["set"], r.get("passed"), [e["outcome"] for e in r["edits"]])
        for row in (r.get("shape") or {}).get("rows", []):
            if not row["passed"]:
                print("   FAIL", row["row"], row["name"], round(row.get("departure", row.get("max_distance_m", 0)) * 1000, 3), "mm")
    return 0


if __name__ == "__main__":
    sys.exit(main())
