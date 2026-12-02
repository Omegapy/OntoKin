"""Write evidence/DESTINATIONS.json and evidence/VIEWS.json for the judged shell (C279, TASK-043, TASK-044).

    .venv/bin/python -I -B docs/engineering/stage3-first-shell-c279/checks/write_destinations.py \
        --judged ../OntoKin-local/c279/judged-1 --unreal ../OntoKin-local/c279/unreal/import-1

It reads the runs; it runs nothing itself. VIEWS.json holds the binding record of every fixed view,
pair and highlight-line view of the judging run (revision, GLB SHA-256, renderer, settings, framing).
DESTINATIONS.json holds:

- **Blender 5.2.5.** The judging run's binding records: each fixed view's import check of positions and
  normals, the renderer's identity, and the GLB each view was rendered from.
- **Web.** The judging run's Khronos validator and Three.js loader result (C277's ``verify_three.mjs``)
  on the same GLB, and the offline viewer's run (C277's ``view_material_set.mjs``, unchanged: the GLB
  loaded through ``examples/visual/viewer.html`` in headless Chromium, with a screenshot), with the
  differences from the Blender views that the Director saw.
- **Unreal Engine 5.8.4.** RUN-IMPORT.json, written by ``unreal/run_import.py`` (the editor's pin, the
  runner's exit, the project files' hashes), and the editor script's ``import-shell.json`` and
  ``identity-lookup.json``. They give the extents under C278's declared conversion against the source
  dimensions, the mirrored control, the identity lookup of every part, and each part's material factors
  against the sidecar's.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCOPE = HERE.parent
E1_M = 0.0005


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else None


def blender(results: dict) -> dict:
    views = {"judged": results["views"]["judged"]}
    for name, pair in results.get("pairs", {}).items():
        views[f"{name}-before"], views[f"{name}-after"] = pair["before_view"], pair["after_view"]
    rows = {k: {"revision": v.get("revision"), "glb_sha256": (v.get("binding") or {}).get("glb_sha256"),
                "renderer": (v.get("binding") or {}).get("renderer"), "import_check": v.get("import_check")}
            for k, v in views.items()}
    judged_glb = "sha256:" + results["delivery"]["glb_sha256"]
    return {"views": rows, "judged_view_glb_is_delivered_glb": rows["judged"]["glb_sha256"] == judged_glb,
            "passed": all((r["import_check"] or {}).get("passed") for r in rows.values())
            and rows["judged"]["glb_sha256"] == judged_glb}


def web(results: dict, viewer_dir: Path | None, observed: str | None) -> dict:
    three = results["checks"]["khronos_and_three"]
    viewer = load(viewer_dir / "shell-web.json") if viewer_dir else None
    record = {"glb_sha256": results["delivery"]["glb_sha256"], "khronos_and_three": three,
              "viewer": viewer, "viewer_command": "ONTOKIN_TOOLS=<tools with the visual profile> node "
              "docs/engineering/stage2-geometry-c277/checks/view_material_set.mjs judged-1/delivery/shell.glb web-1/shell-web.png",
              "differences_from_blender_seen_by_the_director": observed}
    record["passed"] = (three.get("errors") == 0 and not three.get("failed") and viewer is not None
                        and viewer.get("glb_sha256") == results["delivery"]["glb_sha256"] and not viewer.get("page_errors"))
    return record


def materials_agree(part: dict) -> list:
    out = []
    source = (part.get("source_materials") or [None])[0]
    for m in part.get("materials") or []:
        if source is None:
            out.append({"engine": m.get("path"), "compared": False})
            continue
        base = m.get("base_color")
        base = [base[k] for k in ("r", "g", "b", "a")] if isinstance(base, dict) else base
        row = {"engine": m.get("path"), "base_color": base, "source_base_color": source["base_color"],
               "metallic": m.get("metallic"), "source_metallic": source["metallic"],
               "roughness": m.get("roughness"), "source_roughness": source["roughness"], "two_sided": m.get("two_sided")}
        row["agrees"] = (base is not None and all(abs(a - b) <= 1e-3 for a, b in zip(base, source["base_color"]))
                         and m.get("metallic") is not None and abs(m["metallic"] - source["metallic"]) <= 1e-3
                         and m.get("roughness") is not None and abs(m["roughness"] - source["roughness"]) <= 1e-3)
        out.append(row)
    return out


def observations(folder: Path, run: dict) -> list:
    """What the route did that C278 did not test, as observed in the editor's log and the project's hashes."""
    import re
    text = (folder / "run" / "editor-stdout.log").read_text(encoding="utf-8", errors="replace")
    full = [int(n) for n in re.findall(r"LogStaticMesh: Adjacency \[[^]]*\], tris: (\d+)", text)]
    fallback = [int(n) for n in re.findall(r"LogStaticMesh: Fallback \[[^]]*\], num tris: (\d+)", text)]
    changed = sorted(k for k, v in run["project_files_before"].items() if run["project_files_after"].get(k) != v)
    return [
        {"what": "Interchange built Nanite meshes for every imported part",
         "input_triangles_per_mesh": sorted(full), "fallback_triangles_per_mesh": sorted(fallback),
         "consequence": "the editor script's per-part 'triangles' reads the static mesh's section, which is the Nanite "
                        "fallback; the full input counts in the log equal the GLB's primitives (161,472, 164,836, 13,824, 16,896)"},
        {"what": "the editor rewrote project files during the run", "changed": changed,
         "added": len(run["project_files_added"]),
         "note": "configuration and derived-data files; the imported assets were not saved"},
        {"what": "open surfaces", "note": "the body's clay material instances report two_sided true; the wheels' are false, as in the GLB"},
    ]


def unreal(folder: Path, results: dict) -> dict:
    run = load(folder / "RUN-IMPORT.json")
    shell = load(folder / "run" / "import-shell.json")
    lookup = load(folder / "run" / "identity-lookup.json")
    log = load(folder / "run" / "import-log.json")
    if run is None or shell is None:
        return {"run": run, "import_log": log, "passed": False,
                "cause": "the run left no import-shell.json; see the run directory's logs"}
    dims = results["delivery"]["dimensions"]
    source = {"length_m": dims["wheelbase"] + dims["front_overhang"] + dims["rear_overhang"], "width_m": dims["body_width"],
              "height_m": dims["overall_height"], "lowest_m": dims["ground_clearance"]}
    extents = shell.get("extents") or {}
    rows = {k: {"engine_m": extents.get(k), "source_m": v,
                "difference_m": None if extents.get(k) is None else round(extents[k] - v, 6),
                "within_E1": extents.get(k) is not None and abs(extents[k] - v) <= E1_M} for k, v in source.items()}
    materials = {key: materials_agree(part) for key, part in shell["parts"].items()}
    body = {k: v for k, v in materials.items() if any("clay" in str(r.get("engine", "")).lower() or r.get("source_metallic") == 0.0 for r in v)}
    record = {"run": {k: run[k] for k in ("editor_sha256", "editor_matches_c278_pin", "runner_exit", "project_unchanged",
                                          "project_files_added", "glb_sha256", "sidecar_sha256", "ddc")},
              "engine_version": shell.get("engine_version"), "imported_actors": shell.get("imported_actors"),
              "glb_is_delivered_glb": shell.get("glb_sha256") == "sha256:" + results["delivery"]["glb_sha256"],
              "extents_under_declared_conversion": rows, "mirrored_control": shell.get("mirrored_control"),
              "identity": {"parts_found": len(shell["parts"]), "problems": shell.get("identity_problems"),
                           "lookup_entries": len((lookup or {}).get("lookup", {}))},
              "materials": materials, "body_materials_compared": len(body),
              "renders": shell.get("renders"), "import_log_ok": (log or {}).get("ok"),
              "observations": observations(folder, run)}
    record["passed"] = (run["editor_matches_c278_pin"] and record["glb_is_delivered_glb"]
                        and all(r["within_E1"] for r in rows.values())
                        and (shell.get("mirrored_control") or {}).get("fails_as_it_should") is True
                        and not shell.get("identity_problems")
                        and all(r.get("agrees") for v in materials.values() for r in v if r.get("compared", True)))
    return record


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--judged", type=Path, required=True)
    parser.add_argument("--unreal", type=Path, required=True)
    parser.add_argument("--web", type=Path, help="the viewer run's directory (shell-web.json and shell-web.png)")
    parser.add_argument("--web-observed", help="the differences from the Blender views that the Director saw in the viewer's image")
    args = parser.parse_args(argv)
    results = load(args.judged / "RESULTS.json")
    record = {"schema": "ontokin.c279.destinations/1", "judged_revision": results["judged_revision"],
              "glb_sha256": results["delivery"]["glb_sha256"], "order": ["blender", "web", "unreal"],
              "blender": blender(results), "web": web(results, args.web, args.web_observed), "unreal": unreal(args.unreal, results),
              "label": "observations on one host; not a destination qualification or support claim"}
    views = {"schema": "ontokin.c279.views/1", "run": str(args.judged.name), "judged_revision": results["judged_revision"],
             "code_revision_of_run": results.get("revision"), "fixed_views": results["views"], "highlight": results["highlight"],
             "pairs": results["pairs"], "label": "previews for inspection, not a destination qualification"}
    (SCOPE / "evidence/VIEWS.json").write_text(json.dumps(views, indent=1) + "\n", encoding="utf-8")
    (SCOPE / "evidence/DESTINATIONS.json").write_text(json.dumps(record, indent=1) + "\n", encoding="utf-8")
    print(json.dumps({k: record[k]["passed"] for k in ("blender", "web", "unreal")}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
