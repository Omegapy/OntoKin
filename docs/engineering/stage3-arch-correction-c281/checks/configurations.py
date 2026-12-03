"""The whole arch-corrected shell at the configurations of CONFIGURATIONS.md (C281, TASK-007, REQ-006, REQ-007).

    .venv/bin/python -B docs/engineering/stage3-arch-correction-c281/checks/configurations.py \
        --output-dir NEW_DIR --tools tools --record evidence/READINESS-CHECKS.json [--workers 4]

This scope's own copy of C280's ``docs/engineering/stage3-shell-correction-c280/checks/configurations.py``,
which keeps its bytes. Each configuration is the engineering copy that this scope's ``checks/shell_source.py``
writes, with its wheelbase, overall height, arch crown clearance and tire set: C280's four dimension sets
(2,600 or 2,700 mm; 1,450 or 1,500 mm) at crown clearances of 20, 30, 45 and 60 mm, and one further set
with a changed tire (EXTRA). C281 adds, at every configuration, the arch's predicted smallest clearance
(ARCH-CONSTRUCTION.md) against row B2's measured one, and a probe of the delivered mesh beside each tire
(``arch_mesh_probe``); and, at ``wb2600-h1450-c30``, the control of REQ-006: the same source with the
legs reverted to C280's ``0.951 arch_radius`` fails B2. For each configuration, through the concise
interface in new stores outside the checkout:

1. The source is delivered twice; the two deliveries must be byte-identical, and the sidecar must name
   the GLB and the revision. The named dimensions and each closing component's ``closure_gap`` are read
   back with ``inspect``.
2. The delivery is judged by C279's ``check_delivery.check_dir`` (unchanged): the independent GLB checker
   (structure, winding, free edges on declared boundaries and openings, normals T8 and T9), the deviation
   bound against 1.0 mm, and the Khronos validator with the Three.js loader (Node 22 and the pinned
   packages of TOOLS).
3. The shape rows are judged by ``tools/parametric_shape_check.py`` on an evaluation of the
   source-defined surface that uses none of the product's tessellation, with ``checks/shell_declaration.py``
   computed from the configuration's own named dimensions: E1, E2, B1, B2 and S1 as C279 judged them; O1
   and O2 by region; G1, G2 and the self-intersection row at both closing ends.
4. Units and frames: the envelope measured on every delivered body position (every primitive of each
   mirrored mesh) against the source's values (E1), and the wheel nodes against the source (T3).
5. Identity: every node carries its source identity, and a copy with every loft's quality changed from
   29 by 29 to 23 by 23 keeps the node identities and the sidecar's objects apart from their quality.
6. Budget: the product's own tessellation counter (units and triangles of the scene) against its limits,
   and the triangles of each delivered primitive, read from the GLB.

At ``CONTROLS_AT`` (C280: the first configuration), the controls: an arch axle declared 1 mm away from its place fails B2, the
cabin's cowl section displaced by 0.05 mm fails B1, and a closure declared at a half gap of 0.30 mm
fails G1. Outputs go to NEW_DIR/<configuration>/ (outside Git); the committed record keeps each row's
verdict and figures.
"""
from __future__ import annotations

import argparse
import concurrent.futures
import copy
import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
C279_CHECKS = ROOT / "docs/engineering/stage3-first-shell-c279/checks"
for path in (str(ROOT), str(HERE)):
    if path not in sys.path:
        sys.path.insert(0, path)
import shell_declaration  # noqa: E402  (this scope's)
import shell_source  # noqa: E402

TIRE = shell_source.TIRE
# The further dimension set of REQ-007, recorded in CONFIGURATIONS.md before the run: 195/60 R15 (tire radius
# 307.5 mm against RH4's 315.95 mm), at the declared minimum and above 60 mm.
EXTRA_TIRE = ("195[mm]", "0.6", "15")
CONFIGURATIONS = ([(wb, h, c, TIRE) for wb in (2600, 2700) for h in (1450, 1500) for c in (20, 30, 45, 60)]
                  + [(2650, 1480, c, EXTRA_TIRE) for c in (20, 80)])
CONTROLS_AT = "wb2600-h1450-c30"
LEG_SINE = shell_source.LEG_SINE
B2_TOLERANCE_M = 0.0005
PREDICTION_M = 0.00005
DIMENSIONS = ("wheelbase", "front_overhang", "rear_overhang", "body_width", "overall_height", "ground_clearance",
              "tire_radius", "arch_crown_clearance", "arch_minimum_clearance", "front_track", "rear_track",
              "hub_height", "front_axle_station", "rear_axle_station", "tire_section_width")
BODY = ("front-body", "cabin", "rear-body")
E1_M = 0.0005
T3_M = 0.001
NODE = "/opt/homebrew/opt/node@22/bin/node"


def load(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def tool(name: str):
    return load(ROOT / "tools" / f"{name}.py", name)


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def name_of(config) -> str:
    wb, h, c, tire = config
    name = f"wb{wb}-h{h}-c{c}"
    if tire != TIRE:
        name += f"-t{tire[0].split('[')[0]}-{round(float(tire[1]) * 100)}r{tire[2]}"
    return name


def predicted_clearance(values: dict) -> float:
    """ARCH-CONSTRUCTION.md: the smallest clearance between the arch and the nominal tire, d - R, with the
    legs at d = max(LEG_SINE * (R + c), R + m) from the axle; the top curve stays at least as far out."""
    r, c, m = values["tire_radius"], values["arch_crown_clearance"], values["arch_minimum_clearance"]
    return max(LEG_SINE * (r + c), r + m) - r


def arch_mesh_probe(glb: bytes, values: dict) -> dict:
    """The delivered mesh beside each tire: every vertex of the front and rear bodies' primitives that stands
    outboard of the tire's inner face (|x| at least the track's half less half the section width, so that the
    arch's edges outboard of the tire count, as row B2's side projection counts them) and whose station lies
    within the arch radius plus 300 mm of the axle, measured from the axle in the side plane (z, y) less the
    tire radius. Vertices only: the surface between them is judged by row B2 on the source-defined boundary."""
    verify = tool("verify_parametric_glb")
    document, binary = verify.read_glb(glb)
    r = values["tire_radius"]
    reach = r + values["arch_crown_clearance"] + 0.3
    out = {}
    for axle, track, body in (("front_axle_station", "front_track", "front-body"), ("rear_axle_station", "rear_track", "rear-body")):
        az, ay = values[axle], values["hub_height"]
        inner = values[track] / 2 - values["tire_section_width"] / 2
        best, count = None, 0
        for node in document["nodes"]:
            ident = (node.get("extras") or {}).get("ontokin") or {}
            if ident.get("class", "").rsplit("/", 1)[-1] != body or "mesh" not in node:
                continue
            t = node.get("translation", [0.0, 0.0, 0.0])
            for prim in document["meshes"][node["mesh"]]["primitives"]:
                for p in verify.read_accessor(document, binary, prim["attributes"]["POSITION"], []):
                    x, y, z = p[0] + t[0], p[1] + t[1], p[2] + t[2]
                    if abs(x) >= inner and abs(z - az) <= reach:
                        count += 1
                        d = ((z - az) ** 2 + (y - ay) ** 2) ** 0.5 - r
                        if best is None or d < best[0]:
                            best = (d, [round(x, 6), round(y, 6), round(z, 6)])
        out[body] = {"vertices": count, "smallest_clearance_m": round(best[0], 7) if best else None,
                     "at_m": best[1] if best else None,
                     "passed": best is not None and best[0] >= values["arch_minimum_clearance"] - B2_TOLERANCE_M}
    out["passed"] = all(v["passed"] for k, v in out.items() if k != "passed")
    return out


def deliver(bundle: dict, work: Path) -> tuple:
    from ontokin.authoring.interface import AuthoringInterface
    ui = AuthoringInterface.create_project(work / "store", "car", bundle, outputs=work / "out", call_timeout=600)
    try:
        revision = ui.accepted()
        glb = Path(ui.call("artifact", {"kind": "glb"})["handle"]["path"]).read_bytes()
        side = Path(ui.call("artifact", {"kind": "semantic"})["handle"]["path"]).read_bytes()
        values = {}
        for name in DIMENSIONS:
            item = ui.call("inspect", {"revision": revision, "selector": {"path": f"car.{name}"}, "fields": ["values"]})
            values[name] = item["items"][0]["values"][name]["value"]
        gaps = {}
        for part in ("front_body", "rear_body"):
            item = ui.call("inspect", {"revision": revision, "selector": {"path": f"car.{part}.closure_gap"},
                                       "fields": ["values"]})
            gaps[part] = next(iter(item["items"][0]["values"].values()))["value"]
    finally:
        ui.close()
    return revision, glb, side, values, gaps


def budget(bundle: dict) -> dict:
    """The product's own tessellation counter for the scene (units and triangles against its limits)."""
    from ontokin.bundle import load_bundle
    from ontokin import program_runtime
    from ontokin.parametric import MAX_TESSELLATION_UNITS, MAX_TRIANGLES_PER_SCENE
    from ontokin.parametric.delivery import build_glb
    program = load_bundle(bundle)
    compiler = program_runtime.compile_program(program, profile="parametric-0.1")
    build_glb(compiler, program_revision=program.program_revision, entry_sha256=program.entry.revision)
    counter = compiler.tessellation_budget
    return {"tessellation_units": counter.units, "units_limit": MAX_TESSELLATION_UNITS,
            "triangles": counter.triangles, "triangles_limit": MAX_TRIANGLES_PER_SCENE,
            "within_limits": counter.units <= MAX_TESSELLATION_UNITS and counter.triangles <= MAX_TRIANGLES_PER_SCENE}


def triangles_by_primitive(glb: bytes) -> dict:
    verify = tool("verify_parametric_glb")
    document, _ = verify.read_glb(glb)
    out = {}
    for node in document["nodes"]:
        if "mesh" not in node:
            continue
        counts = [document["accessors"][p["indices"]]["count"] // 3 for p in document["meshes"][node["mesh"]]["primitives"]]
        out[node.get("name")] = counts
    return out


def units_and_frames(glb: bytes, values: dict) -> dict:
    """C279's measure (shell_checks.units_and_frames, as amended), reading every primitive of each body mesh."""
    verify = tool("verify_parametric_glb")
    document, binary = verify.read_glb(glb)
    xs, ys, zs, wheels = [], [], [], {}
    for node in document["nodes"]:
        ident = (node.get("extras") or {}).get("ontokin") or {}
        cls = ident.get("class", "").rsplit("/", 1)[-1]
        if cls in BODY and "mesh" in node:
            t = node.get("translation", [0.0, 0.0, 0.0])
            for prim in document["meshes"][node["mesh"]]["primitives"]:
                for p in verify.read_accessor(document, binary, prim["attributes"]["POSITION"], []):
                    xs.append(p[0] + t[0]); ys.append(p[1] + t[1]); zs.append(p[2] + t[2])
        name = node.get("name", "")
        if name.count(".") == 1 and "wheel_" in name:
            wheels[name.split(".", 1)[1]] = node.get("translation")
    length = values["wheelbase"] + values["front_overhang"] + values["rear_overhang"]
    measured = {"overall_length": max(zs) - min(zs), "body_width": max(xs) - min(xs),
                "overall_height": max(ys), "ground_clearance": min(ys)}
    source = {"overall_length": length, "body_width": values["body_width"],
              "overall_height": values["overall_height"], "ground_clearance": values["ground_clearance"]}
    rows = {k: {"measured_m": round(measured[k], 6), "source_m": round(source[k], 6),
                "difference_m": round(measured[k] - source[k], 6), "passed": abs(measured[k] - source[k]) <= E1_M}
            for k in measured}
    fl, fr, rl, rr = (wheels.get(k) for k in ("wheel_front_left", "wheel_front_right", "wheel_rear_left", "wheel_rear_right"))
    if all((fl, fr, rl, rr)):
        got = {"wheelbase": fl[2] - rl[2], "front_track": fl[0] - fr[0], "rear_track": rl[0] - rr[0],
               "hub_height": fl[1], "front_axle_station": fl[2], "rear_axle_station": rl[2]}
        wheel_rows = {k: {"measured_m": round(got[k], 6), "source_m": round(values[k], 6),
                          "difference_m": round(got[k] - values[k], 6), "passed": abs(got[k] - values[k]) <= T3_M}
                      for k in got}
    else:
        wheel_rows = {"missing": {"passed": False, "found": sorted(wheels)}}
    return {"envelope_E1": rows, "wheels_T3": wheel_rows,
            "passed": all(r["passed"] for r in rows.values()) and all(r["passed"] for r in wheel_rows.values())}


def without_quality(value):
    if isinstance(value, dict):
        return {k: without_quality(v) for k, v in value.items() if k != "quality"}
    if isinstance(value, list):
        return [without_quality(v) for v in value]
    return value


def node_identities(glb: bytes) -> dict:
    document, _ = tool("verify_parametric_glb").read_glb(glb)
    return {n.get("name"): (n.get("extras") or {}).get("ontokin") for n in document["nodes"]}


def compact_row(row: dict) -> dict:
    keep = ("row", "name", "passed", "measured", "expected", "measured_m", "expected_m", "departure_m", "tolerance",
            "smallest_ratio", "largest_angle_deg", "largest_departure_m", "half_gap_m", "gap_m", "columns_not_monotone",
            "outward_signs", "zero_outward_components", "undefined_normals", "sections_not_covered_once", "reason")
    out = {k: row[k] for k in keep if k in row}
    if row.get("failures"):
        out["failures"] = row["failures"][:20]
    return out


def controls(sidecar: dict, declaration: dict) -> dict:
    shape = tool("parametric_shape_check")
    out = {}
    decl = copy.deepcopy(declaration)
    arch = decl["arches"][0]
    arch["axle_m"] = [arch["axle_m"][0] + 0.001, arch["axle_m"][1]]
    rows = [r for r in shape.check(sidecar, {"arches": [arch]})["rows"] if r["row"] == "B2"]
    out["axle declared 1 mm away fails B2"] = {"failed": not all(r["passed"] for r in rows)}
    moved = copy.deepcopy(sidecar)
    cabin = next(o for o in moved["objects"] if o["path"] == declaration["shared_boundaries"][1]["a"]["object"])
    loft = cabin["geometry"].get("source", cabin["geometry"])
    section = next(s for s in loft["sections"] if s["name"] == "cowl")
    section["station_m"] += 0.00005
    rows = [r for r in shape.check(moved, {"shared_boundaries": declaration["shared_boundaries"]})["rows"]]
    out["cowl displaced 0.05 mm fails B1"] = {"failed": not all(r["passed"] for r in rows)}
    decl = {"closures": [dict(declaration["closures"][0], half_gap_m=0.0003)]}
    rows = [r for r in shape.check(sidecar, decl)["rows"] if r["row"] == "G1"]
    out["closure declared at 0.30 mm fails G1"] = {"failed": not all(r["passed"] for r in rows)}
    return out


def leg_control(config, work: Path) -> dict:
    """REQ-006: the configuration's source with the legs reverted to C280's LEG_SINE * arch_radius fails B2."""
    wb, h, c, tire = config
    shell_source.LEGS = "c280"
    try:
        text = shell_source.engineering(f"{wb}[mm]", f"{h}[mm]", f"{c}[mm]", tire)
    finally:
        shell_source.LEGS = "corrected"
    entry, bundle = shell_source.bundle(text)
    _, _, side, values, gaps = deliver(bundle, work)
    sidecar = json.loads(side)
    values["closure_gap"] = gaps["front_body"]
    declaration = shell_declaration.declaration(sidecar, values)
    rows = [r for r in tool("parametric_shape_check").check(sidecar, {"arches": declaration["arches"]})["rows"]
            if r["row"] == "B2"]
    return {"entry_sha256": sha(entry.encode("utf-8")), "failed": not all(r["passed"] for r in rows),
            "rows": [compact_row(r) for r in rows],
            "predicted_smallest_clearance_m": round(LEG_SINE * (values["tire_radius"] + values["arch_crown_clearance"])
                                                    - values["tire_radius"], 7)}


def run_config(config, output_dir: str, tools_dir: str, with_controls: bool) -> dict:
    started = time.time()
    name = name_of(config)
    wb, h, c, tire = config
    text = shell_source.engineering(f"{wb}[mm]", f"{h}[mm]", f"{c}[mm]", tire)
    entry, bundle = shell_source.bundle(text)
    target = Path(output_dir) / name
    target.mkdir(parents=True)
    with tempfile.TemporaryDirectory(prefix=f"c281-{name}-") as tmp:
        tmp = Path(tmp)
        rev, glb, side, values, gaps = deliver(bundle, tmp / "first")
        rev2, glb2, side2, _, _ = deliver(bundle, tmp / "second")
        changed = json.loads(json.dumps(bundle).replace(", 29, 29,", ", 23, 23,"))
        q_rev, q_glb, q_side, _, _ = deliver(changed, tmp / "quality")
        leg = leg_control(config, tmp / "leg-control") if with_controls else None
    (target / "shell.glb").write_bytes(glb)
    (target / "shell.semantic.json").write_bytes(side)
    (target / "bundle.json").write_text(json.dumps(bundle, indent=1) + "\n", encoding="utf-8")
    sidecar = json.loads(side)
    values["closure_gap"] = gaps["front_body"]
    declaration = shell_declaration.declaration(sidecar, values)
    (target / "declaration.json").write_text(json.dumps(declaration, indent=1) + "\n", encoding="utf-8")
    check_delivery = load(C279_CHECKS / "check_delivery.py", "c279_check_delivery")
    delivery = check_delivery.check_dir(target, Path(NODE), Path(tools_dir).resolve())
    shape = tool("parametric_shape_check").check(sidecar, declaration)
    (target / "delivery-checks.json").write_text(json.dumps(delivery, indent=1, default=str) + "\n", encoding="utf-8")
    (target / "shape.json").write_text(json.dumps(shape, indent=1) + "\n", encoding="utf-8")
    frames = units_and_frames(glb, values)
    identity = {"every_node_has_source_identity": all(v for v in node_identities(glb).values()),
                "quality_changed_loft_count": json.dumps(bundle).count(", 29, 29,"),
                "node_identities_equal": node_identities(glb) == node_identities(q_glb),
                "sidecar_objects_equal_apart_from_quality":
                    without_quality(sidecar["objects"]) == without_quality(json.loads(q_side)["objects"])}
    identity["passed"] = (identity["every_node_has_source_identity"] and identity["node_identities_equal"]
                          and identity["sidecar_objects_equal_apart_from_quality"] and identity["quality_changed_loft_count"] == 3)
    regions = delivery["deviation_bound"].get("regions", [])
    record = {
        "configuration": {"wheelbase_mm": wb, "overall_height_mm": h, "arch_crown_clearance_mm": c,
                          "tire": {"section_width": tire[0], "aspect_ratio": tire[1], "rim_diameter_inches": tire[2]}},
        "revision": rev, "dimensions": values, "closure_gaps_m": gaps,
        "delivery": {"glb_sha256": sha(glb), "glb_bytes": len(glb), "sidecar_sha256": sha(side),
                     "sidecar_contract": sidecar["contract"], "sidecar_names_revision": sidecar["program_revision"] == rev,
                     "second_delivery_identical": rev2 == rev and glb2 == glb and side2 == side},
        "delivery_checks": {"verdicts": delivery["verdicts"],
                            "normals": {o["object"]: {k: o.get(k) for k in ("smooth_max_deg", "sharp_min_deg",
                                                                             "back_facing_triangles", "problems")}
                                        for o in delivery["normals"]["objects"]},
                            "structure_problems": delivery["verify_parametric_glb"].get("problems", [])[:20],
                            "khronos": {k: delivery["khronos_and_three"].get(k) for k in
                                        ("validator_version", "errors", "warnings", "three_version", "failed")
                                        if k in delivery["khronos_and_three"]}},
        "deviation_bound": [{"object": r.get("object"), "region": r.get("region"), "bound_m": r.get("bound_m"),
                             "sampled_observation_m": r.get("observed_max_m"), "passed": r.get("passed")} for r in regions],
        "largest_bound_m": max((r.get("bound_m") or 0.0 for r in regions), default=None),
        "shape": {"passed": shape["passed"], "rows": [compact_row(r) for r in shape["rows"]],
                  "exclusions": len(shape.get("exclusions", []))},
        "units_and_frames": frames, "identity": identity,
        "budget": budget(bundle), "triangles_by_primitive": triangles_by_primitive(glb),
    }
    minimum = [r for r in shape["rows"] if r["row"] == "B2" and r["name"].endswith("clearance everywhere at least its minimum")]
    predicted = predicted_clearance(values)
    record["arch_prediction"] = {
        "sampling": "tools/parametric_shape_check.py row B2: the opening's top iso-curve and both legs on the source-defined "
                    "surface, CURVE_SAMPLES = 256 points per cubic piece (the top curve has four pieces between the five "
                    "arch sections, so 255 points between each pair of stations)",
        "predicted_smallest_clearance_m": round(predicted, 7),
        "measured": {r["name"].split(":")[0]: round(r["measured"], 7) for r in minimum},
        "largest_difference_m": round(max(abs(r["measured"] - predicted) for r in minimum), 7),
        "within_m": PREDICTION_M}
    record["arch_prediction"]["passed"] = (len(minimum) == 2 and record["arch_prediction"]["largest_difference_m"] <= PREDICTION_M)
    record["arch_mesh_probe"] = arch_mesh_probe(glb, values)
    if with_controls:
        record["controls"] = controls(sidecar, declaration)
        record["controls"]["legs reverted to 0.951 arch_radius fail B2"] = leg
    record["passed"] = {"fresh_and_repeatable": record["delivery"]["sidecar_names_revision"]
                        and record["delivery"]["second_delivery_identical"],
                        **delivery["verdicts"], "shape": shape["passed"], "units_and_frames": frames["passed"],
                        "identity": identity["passed"], "budget": record["budget"]["within_limits"],
                        "arch_prediction": record["arch_prediction"]["passed"], "arch_mesh_probe": record["arch_mesh_probe"]["passed"]}
    if with_controls:
        record["passed"]["controls_fail_as_declared"] = all(v["failed"] for v in record["controls"].values())
    record["seconds"] = round(time.time() - started, 1)
    return record


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--tools", type=Path, required=True, help="a tools/ directory with the pinned node_modules")
    parser.add_argument("--record", type=Path, required=True)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--only", action="append", help="a configuration name, e.g. wb2600-h1450-c45")
    args = parser.parse_args(argv)
    args.output_dir.mkdir(parents=True, exist_ok=False)
    chosen = [c for c in CONFIGURATIONS if not args.only or name_of(c) in args.only]
    started = time.time()
    results = {}
    with concurrent.futures.ProcessPoolExecutor(max_workers=args.workers) as pool:
        futures = {pool.submit(run_config, c, str(args.output_dir), str(args.tools), name_of(c) == CONTROLS_AT): c for c in chosen}
        for future in concurrent.futures.as_completed(futures):
            config = futures[future]
            try:
                results[name_of(config)] = future.result()
            except Exception as exc:  # noqa: BLE001  (kept and reported, never dropped)
                results[name_of(config)] = {"failed_to_run": f"{type(exc).__name__}: {exc}"[:2000]}
            r = results[name_of(config)]
            print(name_of(config), r.get("passed", r.get("failed_to_run")), r.get("seconds"), flush=True)
    head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    dirty = subprocess.run(["git", "status", "--porcelain", "--", "ontokin", "tools", "examples/authoring/arch-corrected-shell-engineering",
                            "examples/authoring/arch-corrected-shell", "docs/engineering/stage3-arch-correction-c281/checks"],
                           cwd=ROOT, capture_output=True,
                           text=True).stdout.strip()
    node = subprocess.run([NODE, "--version"], capture_output=True, text=True).stdout.strip()
    record = {"schema": "ontokin.c281.shell-configurations/1", "code_revision": head, "tree_clean": dirty == "",
              "form": shell_source.FORM,
              "engineering_source_sha256": sha((ROOT / "examples/authoring/arch-corrected-shell-engineering/main.ok").read_bytes()),
              "starting_source_sha256": sha((ROOT / "examples/authoring/arch-corrected-shell/main.ok").read_bytes()),
              "node": node, "tolerances": {"E1_m": E1_M, "T3_m": T3_M, "T2_mm": 1.0},
              "executed": [name_of(c) for c in chosen], "not_executed": [name_of(c) for c in CONFIGURATIONS if c not in chosen],
              "wall_seconds": round(time.time() - started, 1),
              "configurations": {name_of(c): results[name_of(c)] for c in chosen}}
    record["passed"] = all(isinstance(r.get("passed"), dict) and all(r["passed"].values()) for r in record["configurations"].values())
    args.record.write_text(json.dumps(record, indent=1, default=str) + "\n", encoding="utf-8")
    print(json.dumps({"passed": record["passed"], "wall_seconds": record["wall_seconds"]}))
    return 0 if record["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
