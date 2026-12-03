"""Write evidence/DESTINATIONS.json for the judged shell (C280, TASK-038, REQ-030, REQ-031; the form of C279's).

    .venv/bin/python -B docs/engineering/stage3-shell-correction-c280/checks/write_destinations.py \
        --local ../OntoKin-local/c280 --web web/web-1 --unreal unreal/import-1 --web-observed TEXT

It reads the runs; it runs nothing itself. The judged GLB is the one ``checks/judged_checks.py`` delivered
for the judged revision (``evidence/SHELL-CHECKS.json``), in the order Blender, web, Unreal:

- **Blender 5.2.5.** The judged views' records (``evidence/VIEWS.json``): each fixed view's import check of
  positions and normals (T7, T10), the renderer's identity, and the GLB each view was rendered from.
- **Web.** The Khronos validator and Three.js loader result on the same GLB (from SHELL-CHECKS.json, apart),
  and the offline viewer's run (C277's ``view_material_set.mjs``, unchanged: the GLB loaded through
  ``examples/visual/viewer.html`` in headless Chromium, with a screenshot), with the differences from the
  Blender views that the Director saw in the screenshot.
- **Unreal Engine 5.8.4.** RUN-IMPORT.json, written by ``unreal/run_import.py`` (the editor's pin, the
  runner's exit, the project files' hashes), and the editor script's ``import-shell.json`` and
  ``identity-lookup.json``: the extents under C278's declared conversion against the source's dimensions, the
  mirrored control, the identity lookup of every part, and each part's material factors against those of the
  delivered GLB's own materials (the sidecar carries no material factors), within 1e-6.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import struct
import subprocess

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
EVIDENCE = HERE.parent / "evidence"
E1_M = 0.0005


def bare(digest: str | None) -> str | None:
    return digest.split(":")[-1] if digest else digest


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def glb_factors(glb: bytes) -> dict:
    """Each mesh node's material factors in the GLB, by node name (the part's path)."""
    length = struct.unpack_from("<I", glb, 12)[0]
    document = json.loads(glb[20:20 + length])
    out = {}
    for node in document["nodes"]:
        if "mesh" not in node:
            continue
        mats = [document["materials"][p["material"]] for p in document["meshes"][node["mesh"]]["primitives"] if "material" in p]
        out[node["name"]] = [{"base_color": m["pbrMetallicRoughness"].get("baseColorFactor", [1, 1, 1, 1]),
                              "metallic": m["pbrMetallicRoughness"].get("metallicFactor", 1.0),
                              "roughness": m["pbrMetallicRoughness"].get("roughnessFactor", 1.0)} for m in mats]
    return out


def close(a, b) -> bool:
    if isinstance(a, list):
        return len(a) == len(b) and all(close(x, y) for x, y in zip(a, b))
    return abs(a - b) <= 1e-6


def blender(views: dict, judged_glb: str) -> dict:
    rows = {name: {"revision": r["revision"], "glb_sha256": r["glb_sha256"],
                   "renderer": r["views"]["binding"]["renderer"], "import_check": r["views"].get("import_check")}
            for name, r in views["renders"].items()}
    return {"record": "evidence/VIEWS.json", "views": rows,
            "judged_view_glb_is_delivered_glb": bare(rows["height"]["glb_sha256"]) == bare(judged_glb),
            "passed": all((r["import_check"] or {}).get("passed") for r in rows.values())
            and bare(rows["height"]["glb_sha256"]) == bare(judged_glb)}


def web(checks: dict, run: Path, judged_glb: str, observed: str) -> dict:
    viewer = json.loads((run / "shell-web.json").read_text(encoding="utf-8").splitlines()[0])   # the runner's first line
    khronos = checks["revisions"]["height"]["delivery_checks"]["khronos"]
    return {"validator_and_loader": {"record": "evidence/SHELL-CHECKS.json", **khronos,
                                     "note": "recorded apart; not counted as the viewer inspection"},
            "viewer": {"command": "ONTOKIN_TOOLS=<c280-check>/tools node@22 docs/engineering/stage2-geometry-c277/checks/"
                                  "view_material_set.mjs judged/checks-1/height/shell.glb web/web-1/shell-web.png",
                       **{k: viewer.get(k) for k in ("glb_sha256", "screenshot", "screenshot_sha256", "load_status", "page_errors", "viewer")},
                       "glb_is_delivered_glb": bare(viewer.get("glb_sha256")) == bare(judged_glb),
                       "screenshot_sha256_verified": hashlib.sha256((run / "shell-web.png").read_bytes()).hexdigest()
                       == viewer.get("screenshot_sha256"),
                       "differences_from_blender_seen": observed},
            "passed": bare(viewer.get("glb_sha256")) == bare(judged_glb) and not viewer.get("page_errors") and khronos.get("errors") == 0}


def unreal(run: Path, checks: dict, judged_glb: str, glb: bytes) -> dict:
    record = load(run / "RUN-IMPORT.json")
    result = load(run / "run" / "import-shell.json")
    lookup = load(run / "run" / "identity-lookup.json")
    dims = checks["revisions"]["height"]["dimensions"]
    source = {"length_m": dims["wheelbase"] + dims["front_overhang"] + dims["rear_overhang"],
              "width_m": dims["body_width"], "height_m": dims["overall_height"], "lowest_m": dims["ground_clearance"]}
    extents = {k: {"engine_m": result["extents"][k], "source_m": round(v, 6), "difference_m": round(result["extents"][k] - v, 6),
                   "within_E1": abs(result["extents"][k] - v) <= E1_M} for k, v in source.items()}
    factors = glb_factors(glb)
    out = {"run": {k: record[k] for k in ("editor_sha256", "editor_matches_c278_pin", "runner_exit", "project_unchanged",
                                          "project_files_added", "glb_sha256", "sidecar_sha256", "ddc")},
           "project_files_changed": sorted(k for k, v in record["project_files_before"].items()
                                           if record["project_files_after"].get(k) != v),
           "engine_version": result["engine_version"], "imported_actors": result["imported_actors"],
           "glb_is_delivered_glb": bare(result["glb_sha256"]) == bare(judged_glb) and bare(record["glb_sha256"]) == bare(judged_glb),
           "program_revision": result["program_revision"],
           "extents_under_declared_conversion": extents, "mirrored_control": result["mirrored_control"],
           "identity_problems": result["identity_problems"], "identity_lookup": {"parts": len(lookup["lookup"]),
                                                                                  "problems": lookup["problems"]},
           "parts": {p: {"location_cm": v["location_cm"], "expected_location_cm": v["expected_location_cm"],
                         "base_color": [m["base_color"] for m in v["materials"]],
                         "metallic": [m["metallic"] for m in v["materials"]],
                         "roughness": [m["roughness"] for m in v["materials"]],
                         "glb_materials": len(factors.get(v["path"], [])),
                         # the engine merges primitives with equal materials into one slot, so the sets are compared
                         "factors_equal_glb": bool(v["materials"]) and bool(factors.get(v["path"]))
                         and all(any(close([m["base_color"], m["metallic"], m["roughness"]],
                                           [g["base_color"], g["metallic"], g["roughness"]]) for g in factors[v["path"]])
                                 for m in v["materials"])
                         and all(any(close([m["base_color"], m["metallic"], m["roughness"]],
                                           [g["base_color"], g["metallic"], g["roughness"]]) for m in v["materials"])
                                 for g in factors[v["path"]])}
                     for p, v in result["parts"].items()},
           "renders": result["renders"]}
    out["passed"] = (record["editor_matches_c278_pin"] and record["runner_exit"] == 0 and out["glb_is_delivered_glb"]
                     and all(e["within_E1"] for e in extents.values()) and result["mirrored_control"]["fails_as_it_should"]
                     and not result["identity_problems"] and not lookup["problems"]
                     and all(v["factors_equal_glb"] for v in out["parts"].values()))
    return out


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--local", type=Path, required=True)
    parser.add_argument("--web", required=True)
    parser.add_argument("--unreal", required=True)
    parser.add_argument("--web-observed", required=True)
    args = parser.parse_args(argv)
    checks, views = load(EVIDENCE / "SHELL-CHECKS.json"), load(EVIDENCE / "VIEWS.json")
    judged_glb = "sha256:" + checks["revisions"]["height"]["delivery"]["glb_sha256"]
    record = {"schema": "ontokin.c280.destinations/1",
              "code_revision": subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip(),
              "judged_revision": checks["judged"]["revision"], "glb_sha256": judged_glb, "order": ["blender", "web", "unreal"],
              "blender": blender(views, judged_glb),
              "web": web(checks, args.local / args.web, judged_glb, args.web_observed),
              "unreal": unreal(args.local / args.unreal, checks, judged_glb,
                               (args.local / "judged/checks-1/height/shell.glb").read_bytes())}
    record["passed"] = all(record[k]["passed"] for k in ("blender", "web", "unreal"))
    text = json.dumps(record, indent=1, default=str) + "\n"
    if "/Users/" in text:
        raise SystemExit("a home-directory path would be recorded")
    (EVIDENCE / "DESTINATIONS.json").write_text(text, encoding="utf-8")
    print(json.dumps({k: record[k]["passed"] for k in ("blender", "web", "unreal")}))
    return 0 if record["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
