"""The geometry and delivery checks of the shell at its three revisions (C279, TASK-042).

    .venv/bin/python -I -B docs/engineering/stage3-first-shell-c279/checks/shell_checks.py \
        --session-store DIR --revision NAME=REVISION [...] --output-dir NEW_DIR \
        --checks-out SHELL-CHECKS.json --bounds-out DEVIATION-BOUNDS.json

DIR is the store of sessions 1 and 2. A copy is used. For each named revision:

1. Its accepted source is read from the store and a new project is created from it twice, in two new
   stores. The GLB and the sidecar are fetched by handle from each, and the two deliveries are compared
   byte for byte. The sidecar must name the GLB's SHA-256 and the revision.
2. The delivery is checked by ``check_delivery.check_dir``: the independent GLB checker (structure,
   winding, free edges on declared boundaries, normals), the deviation bound against 1.0 mm, and the
   Khronos validator with Three.js. The shape rows E1, E2, B1, B2 and S1 are judged by
   ``tools/parametric_shape_check.py`` with the declaration computed from the revision's own named
   dimensions.
3. Units and frames: the overall length, the body width, the overall height and the ground clearance
   are measured on the delivered body positions in metres against the source's values (E1, 0.5 mm). The
   wheelbase, the two tracks and the hub height are measured on the delivered wheel nodes against the
   source's values (T3, 0.001 m).
4. Identity: every node carries its source identity (``extras.ontokin`` with class and element id).
   The quality of every section loft is then changed from 29 by 29 to 23 by 23 divisions in a scratch
   copy of the source, and the node identities and the sidecar's objects, with their quality fields set
   aside, are compared with the original delivery's.

Outputs: NEW_DIR/NAME/ holds each delivery (outside Git). SHELL-CHECKS.json and DEVIATION-BOUNDS.json
are the committed records.
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[4]
HERE = Path(__file__).resolve().parent
for path in (ROOT, HERE):
    if str(path) not in sys.path:
        sys.path.insert(0, str(path))
import check_delivery  # noqa: E402
import judge_delivery  # noqa: E402
import shell_declaration  # noqa: E402

E1_M = 0.0005
T3_M = 0.001
EXTRA = ("front_track", "rear_track", "hub_height", "front_axle_station", "rear_axle_station")
BODY = ("front-body", "cabin", "rear-body")


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def deliver(bundle: dict, store: Path) -> tuple:
    from ontokin.authoring.interface import AuthoringInterface
    ui = AuthoringInterface.create_project(store, judge_delivery.PROJECT, bundle, outputs=store.parent / (store.name + "-out"),
                                           call_timeout=600)
    try:
        revision = ui.accepted()
        glb = Path(ui.call("artifact", {"kind": "glb"})["handle"]["path"]).read_bytes()
        side = Path(ui.call("artifact", {"kind": "semantic"})["handle"]["path"]).read_bytes()
        values = judge_delivery.dims(ui, revision)
        for name in EXTRA:
            item = ui.call("inspect", {"revision": revision, "selector": {"path": f"car.{name}"}, "fields": ["values"]})
            values[name] = item["items"][0]["values"][name]["value"]
    finally:
        ui.close()
    return revision, glb, side, values


def node_identities(glb: bytes) -> dict:
    verify = judge_delivery.tool("verify_parametric_glb")
    document, _ = verify.read_glb(glb)
    return {n.get("name"): (n.get("extras") or {}).get("ontokin") for n in document["nodes"]}


def without_quality(value):
    if isinstance(value, dict):
        return {k: without_quality(v) for k, v in value.items() if k != "quality"}
    if isinstance(value, list):
        return [without_quality(v) for v in value]
    return value


def units_and_frames(glb: bytes, values: dict) -> dict:
    verify = judge_delivery.tool("verify_parametric_glb")
    document, binary = verify.read_glb(glb)
    xs, ys, zs, wheels = [], [], [], {}
    for node in document["nodes"]:
        ident = (node.get("extras") or {}).get("ontokin") or {}
        cls = ident.get("class", "").rsplit("/", 1)[-1]
        if cls in BODY and "mesh" in node:
            t = node.get("translation", [0.0, 0.0, 0.0])
            for prim in document["meshes"][node["mesh"]]["primitives"]:   # one primitive per mirrored half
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
    wheel_rows = {}
    if all((fl, fr, rl, rr)):
        got = {"wheelbase": fl[2] - rl[2], "front_track": fl[0] - fr[0], "rear_track": rl[0] - rr[0],
               "hub_height": fl[1], "front_axle_station": fl[2], "rear_axle_station": rl[2]}
        want = {"wheelbase": values["wheelbase"], "front_track": values["front_track"], "rear_track": values["rear_track"],
                "hub_height": values["hub_height"], "front_axle_station": values["front_axle_station"],
                "rear_axle_station": values["rear_axle_station"]}
        wheel_rows = {k: {"measured_m": round(got[k], 6), "source_m": round(want[k], 6),
                          "difference_m": round(got[k] - want[k], 6), "passed": abs(got[k] - want[k]) <= T3_M} for k in got}
    else:
        wheel_rows = {"missing": sorted(wheels)}
    return {"envelope_E1": rows, "wheels_T3": wheel_rows,
            "passed": all(r["passed"] for r in rows.values()) and bool(wheel_rows) and
            all(isinstance(r, dict) and r.get("passed") for r in wheel_rows.values())}


def check_revision(name: str, revision: str, store_db: Path, work: Path, out: Path, node: Path, tools_dir: Path) -> dict:
    shape = judge_delivery.tool("parametric_shape_check")
    bundle, session_glb = judge_delivery.stored_bundle(store_db, revision)
    first = deliver(bundle, work / f"{name}-1")
    second = deliver(bundle, work / f"{name}-2")
    rev, glb, side, values = first
    target = out / name
    target.mkdir(parents=True)
    (target / "shell.glb").write_bytes(glb)
    (target / "shell.semantic.json").write_bytes(side)
    sidecar = json.loads(side)
    delivery = check_delivery.check_dir(target, node, tools_dir)
    declaration = shell_declaration.declaration(sidecar, values)
    shape_result = shape.check(sidecar, declaration)
    # Identity under a change of tessellation quality.
    text = json.dumps(bundle)
    changed = json.loads(text.replace(", 29, 29,", ", 23, 23,"))
    q_rev, q_glb, q_side, _ = deliver(changed, work / f"{name}-q")
    q_sidecar = json.loads(q_side)
    identity = {"every_node_has_source_identity": all(v for k, v in node_identities(glb).items()),
                "quality_changed_loft_count": text.count(", 29, 29,"),
                "quality_variant_revision": q_rev, "quality_variant_glb_sha256": sha(q_glb),
                "node_identities_equal": node_identities(glb) == node_identities(q_glb),
                "sidecar_objects_equal_apart_from_quality": without_quality(sidecar["objects"]) == without_quality(q_sidecar["objects"])}
    identity["passed"] = (identity["every_node_has_source_identity"] and identity["node_identities_equal"]
                          and identity["sidecar_objects_equal_apart_from_quality"] and identity["quality_changed_loft_count"] > 0)
    frames = units_and_frames(glb, values)
    record = {"revision": revision, "fresh_revision_equals": rev == revision, "dimensions": values,
              "delivery": {"glb_sha256": sha(glb), "glb_bytes": len(glb), "sidecar_sha256": sha(side),
                           "sidecar_contract": sidecar["contract"],
                           "sidecar_names_revision": sidecar["program_revision"] == revision,
                           "second_delivery_identical": second[1] == glb and second[2] == side,
                           "session_store_glb_identical": session_glb is not None and sha(session_glb) == sha(glb)},
              "checks": {k: delivery[k] for k in ("verdicts", "verify_parametric_glb", "normals", "khronos_and_three")},
              "shape": shape_result, "units_and_frames": frames, "identity": identity}
    record["passed"] = {"fresh_and_repeatable": record["fresh_revision_equals"] and record["delivery"]["sidecar_names_revision"]
                        and record["delivery"]["second_delivery_identical"],
                        **delivery["verdicts"], "shape": bool(shape_result.get("passed")),
                        "units_and_frames": frames["passed"], "identity": identity["passed"]}
    return record, delivery["deviation_bound"]


def recompute_units(args) -> int:
    """Recompute the units-and-frames rows from the kept deliveries, recording that this was done."""
    record = json.loads(args.checks_out.read_text(encoding="utf-8"))
    for name, rev in record["revisions"].items():
        glb = (args.output_dir / name / "shell.glb").read_bytes()
        if sha(glb) != rev["delivery"]["glb_sha256"]:
            raise SystemExit(f"{name}: the kept GLB is not the checked delivery")
        rev["units_and_frames"] = units_and_frames(glb, rev["dimensions"])
        rev["passed"]["units_and_frames"] = rev["units_and_frames"]["passed"]
    head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    record.setdefault("amendments", []).append(
        {"code_revision": head, "what": "units and frames recomputed from the kept deliveries: the first run read only the "
         "first primitive of each body mesh, one mirrored half, and measured the body width as 0.9 m"})
    record["passed"] = all(all(r["passed"].values()) for r in record["revisions"].values())
    args.checks_out.write_text(json.dumps(record, indent=1, default=str) + "\n", encoding="utf-8")
    print(json.dumps({k: v["passed"] for k, v in record["revisions"].items()}))
    return 0


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--session-store", type=Path, required=True)
    parser.add_argument("--revision", action="append", required=True, help="NAME=REVISION")
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--checks-out", type=Path, required=True)
    parser.add_argument("--bounds-out", type=Path, required=True)
    parser.add_argument("--node", type=Path, default=Path(judge_delivery.node22()))
    parser.add_argument("--recompute-units", action="store_true",
                        help="recompute only the units-and-frames rows from the deliveries kept in --output-dir")
    args = parser.parse_args(argv)
    if args.recompute_units:
        return recompute_units(args)
    args.output_dir.mkdir(parents=True, exist_ok=False)
    checks, bounds = {}, {}
    with tempfile.TemporaryDirectory(prefix="c279-shell-checks-") as tmp:
        tmp = Path(tmp)
        copy = tmp / "sessions-store"
        shutil.copytree(args.session_store, copy)
        for spec in args.revision:
            name, revision = spec.split("=", 1)
            checks[name], bounds[name] = check_revision(name, revision, copy / "program-agent.sqlite3", tmp, args.output_dir,
                                                        args.node, ROOT / "tools")
    head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    common = {"code_revision": head, "tolerances": {"E1_m": E1_M, "T3_m": T3_M, "T2_mm": check_delivery.TARGET_MM}}
    args.checks_out.write_text(json.dumps({"schema": "ontokin.c279.shell-checks/1", **common, "revisions": checks,
                                           "passed": all(all(r["passed"].values()) for r in checks.values())},
                                          indent=1, default=str) + "\n", encoding="utf-8")
    args.bounds_out.write_text(json.dumps({"schema": "ontokin.c279.deviation-bounds/1", **common,
                                           "revisions": {k: {"revision": checks[k]["revision"], "glb_sha256": checks[k]["delivery"]["glb_sha256"],
                                                             "bound": v} for k, v in bounds.items()}},
                                          indent=1, default=str) + "\n", encoding="utf-8")
    print(json.dumps({k: v["passed"] for k, v in checks.items()}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
