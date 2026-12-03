"""The judged line's revisions delivered fresh and checked (C280, TASK-036; REQ-009, REQ-013, REQ-014, REQ-019, REQ-029).

    .venv/bin/python -B docs/engineering/stage3-shell-correction-c280/checks/judged_checks.py \
        --session-store ../OntoKin-local/c280/sessions/session-1/car/store --output-dir NEW_DIR \
        --tools ../OntoKin-worktrees/c280-check/tools --checks-out evidence/SHELL-CHECKS.json \
        --bounds-out evidence/DEVIATION-BOUNDS.json --bundle-out evidence/judged-bundle.json [--workers 4]

The store is the one of sessions 1 and 2 (session 2 continued session 1's in place). A copy is read, so
the raw records are never changed. For each revision of the judged line that the model accepted with the
whole body in place (``REVISIONS``: the constructed shell, the shell after the model's correction from its
preview, the wheelbase edit and the height edit, the last being the judged shell), its accepted source is
exported from the copy as a bundle and judged with the functions of ``checks/configurations.py``, unchanged,
exactly as the readiness gate judged the eight configurations:

1. two fresh deliveries through the concise interface in new stores, byte-identical, the sidecar naming
   its GLB and the revision; the fresh GLB is compared with the GLB the session store holds for that
   revision, where it holds one;
2. C279's ``check_delivery.check_dir`` (the independent GLB checker with normals T8 and T9, the deviation
   bound against 1.0 mm, the Khronos validator with the Three.js loader);
3. the shape rows of ``tools/parametric_shape_check.py`` with ``checks/shell_declaration.py`` computed
   from the revision's own named dimensions (E1, E2, B1, B2, S1, O1, O2, G1, G2, the closing span's
   self-intersection);
4. units and frames, identity under a changed quality, the budget and the triangles of each primitive.

The judged shell's bundle is written to ``--bundle-out``. Deliveries go to NEW_DIR/<name>/ (outside Git).
"""
from __future__ import annotations

import argparse
import concurrent.futures
import hashlib
import json
from pathlib import Path
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
for path in (str(ROOT), str(HERE)):
    if path not in sys.path:
        sys.path.insert(0, path)
import configurations  # noqa: E402  (this scope's, unchanged)
import shell_declaration  # noqa: E402

REVISIONS = {
    "constructed": "sha256:65d3e06a32e7b12fed32437f49083970ac5318eb643c7bdb96cef68b7703075c",
    "corrected": "sha256:56ba7910bf3af033b82c6044c21e07abbe84d00f3078f0a76871392da929af69",
    "wheelbase": "sha256:61d7c8e6b32006c30a31c51dd26242d0eb95bc52cf0bd57c74d05f1a038766e9",
    "height": "sha256:81923f5931e1b79e6f19445dbfb9839da212a9cf2406c32cfbb94c376b7a33f7",
}
JUDGED = "height"
STATIONS = ("rear-joint", "cowl")


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def stored(store_db: Path, revision: str) -> tuple:
    db = sqlite3.connect(f"file:{store_db}?mode=ro", uri=True)
    try:
        raw = db.execute("SELECT raw FROM sources WHERE revision=?", (revision,)).fetchone()[0]
        glbs = [bytes(r[0]) for r in db.execute("SELECT data FROM artifacts WHERE source_revision=?", (revision,))]
    finally:
        db.close()
    glbs = [g for g in glbs if g[:4] == b"glTF"]
    return json.loads(raw), glbs


def stations(sidecar: dict) -> dict:
    out = {}
    for obj in sidecar["objects"]:
        loft = (obj.get("geometry") or {}).get("source", obj.get("geometry") or {})
        for section in loft.get("sections", []) if isinstance(loft, dict) else []:
            if section["name"] in STATIONS:
                out[f'{obj["path"]}:{section["name"]}'] = round(section["station_m"], 6)
    return out


def run_revision(name: str, bundle: dict, store_glbs: list, output_dir: str, tools_dir: str, with_controls: bool) -> dict:
    started = time.time()
    target = Path(output_dir) / name
    target.mkdir(parents=True)
    with tempfile.TemporaryDirectory(prefix=f"c280-judged-{name}-") as tmp:
        tmp = Path(tmp)
        rev, glb, side, values, gaps = configurations.deliver(bundle, tmp / "first")
        rev2, glb2, side2, _, _ = configurations.deliver(bundle, tmp / "second")
        changed = json.loads(json.dumps(bundle).replace(", 29, 29,", ", 23, 23,"))
        _, q_glb, q_side, _, _ = configurations.deliver(changed, tmp / "quality")
    (target / "shell.glb").write_bytes(glb)
    (target / "shell.semantic.json").write_bytes(side)
    (target / "bundle.json").write_text(json.dumps(bundle, indent=1) + "\n", encoding="utf-8")
    sidecar = json.loads(side)
    values["closure_gap"] = gaps["front_body"]
    declaration = shell_declaration.declaration(sidecar, values)
    (target / "declaration.json").write_text(json.dumps(declaration, indent=1) + "\n", encoding="utf-8")
    check_delivery = configurations.load(configurations.C279_CHECKS / "check_delivery.py", "c279_check_delivery")
    delivery = check_delivery.check_dir(target, Path(configurations.NODE), Path(tools_dir).resolve())
    shape = configurations.tool("parametric_shape_check").check(sidecar, declaration)
    (target / "delivery-checks.json").write_text(json.dumps(delivery, indent=1, default=str) + "\n", encoding="utf-8")
    (target / "shape.json").write_text(json.dumps(shape, indent=1) + "\n", encoding="utf-8")
    frames = configurations.units_and_frames(glb, values)
    ids = configurations.node_identities
    identity = {"every_node_has_source_identity": all(v for v in ids(glb).values()),
                "quality_changed_loft_count": json.dumps(bundle).count(", 29, 29,"),
                "node_identities_equal": ids(glb) == ids(q_glb),
                "sidecar_objects_equal_apart_from_quality":
                    configurations.without_quality(sidecar["objects"]) == configurations.without_quality(json.loads(q_side)["objects"])}
    identity["passed"] = (identity["every_node_has_source_identity"] and identity["node_identities_equal"]
                          and identity["sidecar_objects_equal_apart_from_quality"] and identity["quality_changed_loft_count"] == 3)
    regions = delivery["deviation_bound"].get("regions", [])
    store_shas = sorted({sha(g) for g in store_glbs})
    record = {
        "revision": rev, "dimensions": values, "closure_gaps_m": gaps, "component_stations_m": stations(sidecar),
        "delivery": {"glb_sha256": sha(glb), "glb_bytes": len(glb), "sidecar_sha256": sha(side),
                     "sidecar_contract": sidecar["contract"], "sidecar_names_revision": sidecar["program_revision"] == rev,
                     "sidecar_names_glb": sidecar["glb"]["sha256"].split(":")[-1] == sha(glb),
                     "second_delivery_identical": rev2 == rev and glb2 == glb and side2 == side,
                     "session_store_glb_sha256": store_shas,
                     "identical_to_session_store_glb": bool(store_shas) and store_shas == [sha(glb)]},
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
        "shape": {"passed": shape["passed"], "rows": [configurations.compact_row(r) for r in shape["rows"]],
                  "failed_rows": [configurations.compact_row(r) for r in shape["rows"] if not r["passed"]],
                  "exclusions": len(shape.get("exclusions", []))},
        "units_and_frames": frames, "identity": identity,
        "budget": configurations.budget(bundle), "triangles_by_primitive": configurations.triangles_by_primitive(glb),
    }
    if with_controls:
        record["controls"] = configurations.controls(sidecar, declaration)
    record["passed"] = {"fresh_and_repeatable": record["delivery"]["sidecar_names_revision"]
                        and record["delivery"]["second_delivery_identical"] and record["delivery"]["sidecar_names_glb"],
                        **delivery["verdicts"], "shape": shape["passed"], "units_and_frames": frames["passed"],
                        "identity": identity["passed"], "budget": record["budget"]["within_limits"]}
    if store_shas:
        record["passed"]["identical_to_session_store_glb"] = record["delivery"]["identical_to_session_store_glb"]
    if with_controls:
        record["passed"]["controls_fail_as_declared"] = all(v["failed"] for v in record["controls"].values())
    record["seconds"] = round(time.time() - started, 1)
    return record


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--session-store", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--tools", type=Path, required=True)
    parser.add_argument("--checks-out", type=Path, required=True)
    parser.add_argument("--bounds-out", type=Path, required=True)
    parser.add_argument("--bundle-out", type=Path, required=True)
    parser.add_argument("--workers", type=int, default=4)
    args = parser.parse_args(argv)
    args.output_dir.mkdir(parents=True, exist_ok=False)
    started = time.time()
    bundles = {}
    with tempfile.TemporaryDirectory(prefix="c280-judged-store-") as tmp:
        copy = Path(tmp) / "store"
        shutil.copytree(args.session_store, copy)
        for name, revision in REVISIONS.items():
            bundles[name] = stored(copy / "program-agent.sqlite3", revision)
    text = json.dumps(bundles[JUDGED][0], indent=1, ensure_ascii=False) + "\n"
    args.bundle_out.write_text(text, encoding="utf-8")
    results = {}
    with concurrent.futures.ProcessPoolExecutor(max_workers=args.workers) as pool:
        futures = {pool.submit(run_revision, name, bundle, glbs, str(args.output_dir), str(args.tools), name == JUDGED): name
                   for name, (bundle, glbs) in bundles.items()}
        for future in concurrent.futures.as_completed(futures):
            name = futures[future]
            try:
                results[name] = future.result()
            except Exception as exc:  # noqa: BLE001  (kept and reported, never dropped)
                results[name] = {"failed_to_run": f"{type(exc).__name__}: {exc}"[:2000]}
            print(name, results[name].get("passed", results[name].get("failed_to_run")), results[name].get("seconds"), flush=True)
    head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    dirty = subprocess.run(["git", "status", "--porcelain", "--", "ontokin", "tools", "docs/engineering/stage3-shell-correction-c280/checks"],
                           cwd=ROOT, capture_output=True, text=True).stdout.strip()
    revisions = {name: results[name] for name in REVISIONS}
    for name, result in revisions.items():
        if result.get("revision") and result["revision"] != REVISIONS[name]:
            result.setdefault("passed", {})["fresh_revision_equals_stored"] = False
    checks = {"schema": "ontokin.c280.shell-checks/1", "code_revision": head, "tree_clean": dirty == "",
              "store": "the store of sessions 1 and 2 (OntoKin-local/c280/sessions/session-1/car/store), read from a copy",
              "judged": {"name": JUDGED, "revision": REVISIONS[JUDGED], "bundle": "evidence/judged-bundle.json",
                         "bundle_sha256": sha(text.encode("utf-8"))},
              "tolerances": {"E1_m": configurations.E1_M, "T3_m": configurations.T3_M, "T2_mm": 1.0},
              "wall_seconds": round(time.time() - started, 1),
              "revisions": {name: {k: v for k, v in r.items() if k != "deviation_bound"} for name, r in revisions.items()}}
    checks["passed"] = all(isinstance(r.get("passed"), dict) and all(r["passed"].values()) for r in revisions.values())
    bounds = {"schema": "ontokin.c280.deviation-bounds/1", "code_revision": head, "target_m": 0.001,
              "revisions": {name: {"revision": r.get("revision"), "largest_bound_m": r.get("largest_bound_m"),
                                   "regions": r.get("deviation_bound")} for name, r in revisions.items()}}
    args.checks_out.write_text(json.dumps(checks, indent=1, default=str) + "\n", encoding="utf-8")
    args.bounds_out.write_text(json.dumps(bounds, indent=1, default=str) + "\n", encoding="utf-8")
    print(json.dumps({"passed": checks["passed"], "wall_seconds": checks["wall_seconds"]}))
    return 0 if checks["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
