"""Write evidence/DESTINATIONS.json for the judged exterior (C282, TASK-036, REQ-031, REQ-006, REQ-007).

    .venv/bin/python -B docs/engineering/stage3-static-exterior-c282/checks/write_destinations.py \
        --local ../OntoKin-local/c282 --judged-dir judged/checks-REV --web web/web-1 --unreal unreal/import-1 \
        --web-observed TEXT --unreal-observed TEXT

This scope's copy of C281's ``checks/write_destinations.py``, which keeps its bytes: it reads this scope's records
(``evidence/EXTERIOR-CHECKS.json``, ``evidence/VIEWS.json``) and adds, for every destination, what it shows of the
glazing and the lamps. It reads the runs; it runs nothing itself. The judged GLB is the one ``checks/judged_checks.py``
delivered for the judged revision (session 3's paint edit), in the order Blender, web, Unreal:

- **The source and the GLB.** For the glazing's and the lamps' materials: what the stored source declares (the
  sidecar's recipes) and which factors, alpha mode and extensions the GLB carries. A glass material with alpha 1,
  no ``alphaMode`` and no transmission extension is delivered **opaque**, and the record says so in that word. A
  lamp material with no ``emissiveFactor`` and no emissive extension emits no light, and no emission is claimed.
- **Blender 5.2.5.** The judged views' records (``evidence/VIEWS.json``): each view's import check of positions and
  normals (T7, T10), the renderer's identity, and the GLB each view was rendered from.
- **Web.** The Khronos validator and Three.js loader result on the same GLB (from EXTERIOR-CHECKS.json, apart),
  and the offline viewer's run (C277's ``view_material_set.mjs``, unchanged: the GLB loaded through
  ``examples/visual/viewer.html`` in headless Chromium, with a screenshot), with what the author saw in it.
- **Unreal Engine 5.8.4.** RUN-IMPORT.json, written by ``unreal/run_import.py``, and the editor script's
  ``import-exterior.json`` and ``identity-lookup.json``: the extents of the five panels under C278's declared
  conversion against the source's dimensions, the mirrored control, the identity lookup of every part, each part's
  material factors against those of the delivered GLB (within 1e-6), the glazing's and lamps' blend mode and
  emissive factor as the engine holds them, and what the author saw in the four lit captures.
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
JUDGED = "s3-paint-red-055"
GLAZING = ("windshield", "side-glass-left", "side-glass-right", "rear-window")
LAMPS = ("head-lamp", "tail-lamp")


def bare(digest: str | None) -> str | None:
    return digest.split(":")[-1] if digest else digest


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def document(glb: bytes) -> dict:
    length = struct.unpack_from("<I", glb, 12)[0]
    return json.loads(glb[20:20 + length])


def glb_factors(glb: bytes) -> dict:
    """Each mesh node's material factors in the GLB, by node name (the part's path)."""
    doc = document(glb)
    out = {}
    for node in doc["nodes"]:
        if "mesh" not in node:
            continue
        mats = [doc["materials"][p["material"]] for p in doc["meshes"][node["mesh"]]["primitives"] if "material" in p]
        out[node["name"]] = [{"name": m.get("name"), "base_color": m["pbrMetallicRoughness"].get("baseColorFactor", [1, 1, 1, 1]),
                              "metallic": m["pbrMetallicRoughness"].get("metallicFactor", 1.0),
                              "roughness": m["pbrMetallicRoughness"].get("roughnessFactor", 1.0),
                              "alpha_mode": m.get("alphaMode", "OPAQUE"), "double_sided": m.get("doubleSided", False),
                              "emissive": m.get("emissiveFactor"), "extensions": sorted(m.get("extensions", {}))} for m in mats]
    return out


def close(a, b) -> bool:
    if isinstance(a, list):
        return len(a) == len(b) and all(close(x, y) for x, y in zip(a, b))
    return abs(a - b) <= 1e-6


def class_key(obj: dict) -> str:
    return (obj.get("class") or "").rsplit("/", 1)[-1]


def recipe_material(obj: dict):
    geometry = obj.get("geometry") or {}
    recipe = geometry.get("source") if geometry.get("operation") == "mirror" else geometry
    return (recipe or {}).get("material")


def glazing_and_lamps(glb: bytes, sidecar: dict) -> dict:
    """What the source declares and what the GLB carries, for the glazing's and the lamps' materials."""
    doc, factors = document(glb), glb_factors(glb)
    out = {"glb_extensions_used": doc.get("extensionsUsed", []), "parts": {}}
    for obj in sidecar["objects"]:
        kind = class_key(obj)
        if kind not in GLAZING + LAMPS:
            continue
        carried = factors.get(obj["path"], [])
        out["parts"][obj["path"]] = {"class": kind, "source_material": recipe_material(obj), "glb_materials": carried}
    glass = [m for p in out["parts"].values() if p["class"] in GLAZING for m in p["glb_materials"]]
    lamps = [m for p in out["parts"].values() if p["class"] in LAMPS for m in p["glb_materials"]]
    out["glazing_opaque"] = bool(glass) and all(m["alpha_mode"] == "OPAQUE" and m["base_color"][3] == 1.0
                                                and not any("transmission" in e for e in m["extensions"]) for m in glass)
    out["lamps_emit"] = any(m["emissive"] and any(m["emissive"]) or any("emissive" in e for e in m["extensions"]) for m in lamps)
    out["statement"] = ("The glazing is delivered opaque: its glass material has alpha 1, alpha mode OPAQUE and no "
                        "transmission extension, as the source declares (help topic materials: the glazing is opaque)."
                        if out["glazing_opaque"] else "The glazing is not delivered opaque; see the materials.") + " " + (
                       "The lamps carry no emissive factor and no emissive extension: they are surfaces of a light colour "
                       "(lamp-clear) and a red (lamp-red), and no destination can show them emitting light."
                       if not out["lamps_emit"] else "A lamp material carries an emissive value; see the materials.")
    return out


def blender(views: dict, judged_glb: str) -> dict:
    rows = {name: {"revision": r["revision"], "glb_sha256": r["glb_sha256"],
                   "renderer": r["views"]["binding"]["renderer"], "import_check": r["views"].get("import_check")}
            for name, r in views["renders"].items()}
    return {"record": "evidence/VIEWS.json", "views": rows,
            "judged_view_glb_is_delivered_glb": bare(rows["paint"]["glb_sha256"]) == bare(judged_glb),
            "glazing_and_lamps": "rendered by the studio's fixed lighting as opaque surfaces with their factors (VISUAL-ASSESSMENT.md)",
            "passed": all((r["import_check"] or {}).get("passed") for r in rows.values())
            and bare(rows["paint"]["glb_sha256"]) == bare(judged_glb)}


def web(checks: dict, run: Path, judged_glb: str, observed: str) -> dict:
    viewer = json.loads((run / "exterior-web.json").read_text(encoding="utf-8").splitlines()[0])   # the runner's first line
    khronos = checks["revisions"][JUDGED]["delivery_checks"]["khronos"]
    return {"validator_and_loader": {"record": "evidence/EXTERIOR-CHECKS.json", **khronos,
                                     "note": "recorded apart; not counted as the viewer inspection"},
            "viewer": {"command": "ONTOKIN_TOOLS=tools node@22 docs/engineering/stage2-geometry-c277/checks/"
                                  f"view_material_set.mjs judged/.../{JUDGED}/exterior.glb web/{run.name}/exterior-web.png",
                       **{k: viewer.get(k) for k in ("glb_sha256", "screenshot", "screenshot_sha256", "load_status", "page_errors", "viewer")},
                       "materials_as_loaded": viewer.get("materials"),
                       "glb_is_delivered_glb": bare(viewer.get("glb_sha256")) == bare(judged_glb),
                       "screenshot_sha256_verified": hashlib.sha256((run / "exterior-web.png").read_bytes()).hexdigest()
                       == viewer.get("screenshot_sha256"),
                       "observed": observed},
            "passed": bare(viewer.get("glb_sha256")) == bare(judged_glb) and not viewer.get("page_errors") and khronos.get("errors") == 0}


def unreal(run: Path, checks: dict, judged_glb: str, glb: bytes, observed: str) -> dict:
    record = load(run / "RUN-IMPORT.json")
    result = load(run / "run" / "import-exterior.json")
    lookup = load(run / "run" / "identity-lookup.json")
    dims = checks["revisions"][JUDGED]["dimensions"]
    source = {"length_m": dims["wheelbase"] + dims["front_overhang"] + dims["rear_overhang"],
              "width_m": dims["body_width"], "height_m": dims["overall_height"], "lowest_m": dims["ground_clearance"]}
    extents = {k: {"engine_m": result["extents"][k], "source_m": round(v, 6), "difference_m": round(result["extents"][k] - v, 6),
                   "within_E1": abs(result["extents"][k] - v) <= E1_M} for k, v in source.items()}
    factors = glb_factors(glb)

    def same_sets(v):
        mine = [[m["base_color"], m["metallic"], m["roughness"]] for m in v["materials"]]
        theirs = [[g["base_color"], g["metallic"], g["roughness"]] for g in factors.get(v["path"], [])]
        # the engine merges primitives with equal materials into one slot, so the sets are compared
        return bool(mine) and bool(theirs) and all(any(close(a, b) for b in theirs) for a in mine) \
            and all(any(close(a, b) for a in mine) for b in theirs)
    parts = {p: {"path": v["path"], "class": v.get("class"), "location_cm": v["location_cm"],
                 "expected_location_cm": v["expected_location_cm"],
                 "base_color": [m["base_color"] for m in v["materials"]], "metallic": [m["metallic"] for m in v["materials"]],
                 "roughness": [m["roughness"] for m in v["materials"]], "blend_mode": [m.get("blend_mode") for m in v["materials"]],
                 "emissive": [m.get("emissive") for m in v["materials"]], "glb_materials": len(factors.get(v["path"], [])),
                 "factors_equal_glb": same_sets(v)}
             for p, v in result["parts"].items()}
    special = {p: {k: v[k] for k in ("path", "blend_mode", "emissive", "base_color")} for p, v in parts.items()
               if (v["class"] or "").rsplit("/", 1)[-1] in GLAZING + LAMPS}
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
           "parts": parts, "glazing_and_lamps": special, "renders": result["renders"], "observed": observed}
    out["passed"] = (record["editor_matches_c278_pin"] and record["runner_exit"] == 0 and out["glb_is_delivered_glb"]
                     and all(e["within_E1"] for e in extents.values()) and result["mirrored_control"]["fails_as_it_should"]
                     and not result["identity_problems"] and not lookup["problems"]
                     and all(v["factors_equal_glb"] for v in parts.values()))
    return out


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--local", type=Path, required=True)
    parser.add_argument("--judged-dir", required=True)
    parser.add_argument("--web", required=True)
    parser.add_argument("--unreal", required=True)
    parser.add_argument("--web-observed", required=True)
    parser.add_argument("--unreal-observed", required=True)
    args = parser.parse_args(argv)
    checks, views = load(EVIDENCE / "EXTERIOR-CHECKS.json"), load(EVIDENCE / "VIEWS.json")
    judged_glb = "sha256:" + checks["revisions"][JUDGED]["delivery"]["glb_sha256"]
    folder = args.local / args.judged_dir / JUDGED
    glb, sidecar = (folder / "exterior.glb").read_bytes(), load(folder / "exterior.semantic.json")
    if bare(judged_glb) != hashlib.sha256(glb).hexdigest():
        raise SystemExit("the judged folder's GLB is not the recorded delivery")
    record = {"schema": "ontokin.c282.destinations/1",
              "code_revision": subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip(),
              "judged_revision": checks["judged"]["revision"], "glb_sha256": judged_glb, "order": ["blender", "web", "unreal"],
              "source_and_glb": glazing_and_lamps(glb, sidecar),
              "blender": blender(views, judged_glb),
              "web": web(checks, args.local / args.web, judged_glb, args.web_observed),
              "unreal": unreal(args.local / args.unreal, checks, judged_glb, glb, args.unreal_observed),
              "physics": "none: no engine physics enters the scope"}
    record["passed"] = all(record[k]["passed"] for k in ("blender", "web", "unreal"))
    text = json.dumps(record, indent=1, default=str) + "\n"
    if "/Users/" in text:
        raise SystemExit("a home-directory path would be recorded")
    (EVIDENCE / "DESTINATIONS.json").write_text(text, encoding="utf-8")
    print(json.dumps({**{k: record[k]["passed"] for k in ("blender", "web", "unreal")},
                      "glazing_opaque": record["source_and_glb"]["glazing_opaque"], "lamps_emit": record["source_and_glb"]["lamps_emit"]}))
    return 0 if record["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
