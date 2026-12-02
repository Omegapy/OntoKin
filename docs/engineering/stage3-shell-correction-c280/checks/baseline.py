"""The baseline of C280 (TASK-006, TASK-007, REQ-004, REQ-038): what the correction is compared with.

    .venv/bin/python -B docs/engineering/stage3-shell-correction-c280/checks/baseline.py \
        --c279-local DIR --work DIR --output evidence/BASELINE.json

Run in the scope's worktree at the base revision, before any change of geometry code. It gathers, with
their SHA-256:

- the check of C279's external outputs against C279's manifest (``c279-outputs-check.json`` in WORK,
  written by ``hash_c279.py`` beside it);
- C279's judged shell: its revision, GLB and sidecar as ``regenerate.py`` of C279 delivered them again
  at the base revision (``regenerate/REGENERATE.json`` in WORK), compared with C279's manifest;
- the five flattening sections and the centre-line ridge of the nose and the tail as C279's diagnostic
  ``checks/view_measures.py`` reports them on that delivery (``view-measures.json`` in WORK), labelled
  as diagnostics;
- the earlier overshoot case, C277's curved panel, measured by the independent shape evaluation
  (``tools/parametric_shape_check.py``) as the height of its surface above its highest knot;
- the six existing parametric examples as C279's ``checks/byte_identity.py`` built them at the base
  revision (``byte-identity-base.json`` in WORK), compared with C279's BYTE-IDENTITY.json;
- the C279 sources that name ``bounded``.

It changes nothing of C279's records or scripts.
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
C279 = ROOT / "docs/engineering/stage3-first-shell-c279"
BOUNDED_SOURCES = ("examples/authoring/body-section/main.ok", "examples/authoring/body-section/bundle.json",
                   "examples/authoring/compact-car-shell/main.ok", "examples/authoring/compact-car-shell/bundle.json",
                   "docs/engineering/stage3-first-shell-c279/evidence/judged-bundle.json")


def sha_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_tool(name: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / "tools" / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def overshoot() -> dict:
    sys.path.insert(0, str(ROOT))
    from ontokin.bundle import load_bundle
    from ontokin import program_runtime
    from ontokin.parametric.delivery import build_sidecar
    shape = load_tool("parametric_shape_check")
    path = ROOT / "examples/authoring/curved-panel/bundle.json"
    program = load_bundle(json.loads(path.read_text(encoding="utf-8")))
    compiler = program_runtime.compile_program(program, profile="parametric-0.1")
    data = json.loads(build_sidecar(compiler, program_revision=program.program_revision, glb_sha256="0" * 64))
    panel = next(o for o in data["objects"] if (o.get("geometry") or {}).get("kind") == "parametric")
    recipe = panel["geometry"].get("source", panel["geometry"])
    highest = max(k["position_m"][1] for s in recipe["sections"] for k in s["profile"]["knots"])
    top = highest + panel["placement"]["position_m"][1]
    result = shape.check(data, {"runs": [{"name": "the panel at or below its highest knot", "object": panel["path"],
                                          "kind": "at_most", "axis": "y", "value_m": top}]})
    row = result["rows"][0]
    return {"example": "examples/authoring/curved-panel/bundle.json", "bundle_sha256": sha_file(path),
            "program_revision": program.program_revision, "object": panel["path"],
            "highest_knot_world_y_m": top, "surface_highest_y_m": row["measured_max"],
            "departure_m": row["departure"], "measured_by": "tools/parametric_shape_check.py (run at_most, axis y)",
            "note": "the overshoot of the smooth rule next to a smooth knot or section whose neighbours lie at one "
                    "height (parametric specification, section 11); C277 recorded about 14 mm"}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--work", type=Path, required=True, help="the baseline's output directory outside Git")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args(argv)
    work = args.work
    manifest = json.loads((C279 / "evidence/OUTPUTS.json").read_text(encoding="utf-8"))
    outputs_check = json.loads((work / "c279-outputs-check.json").read_text(encoding="utf-8"))
    regen = json.loads((work / "regenerate/REGENERATE.json").read_text(encoding="utf-8"))
    recorded = manifest["regeneration"]["shell"]
    produced = regen["results"]["shell"]["produced"]
    measures = json.loads((work / "view-measures.json").read_text(encoding="utf-8"))
    recorded_measures = json.loads((C279 / "evidence/VIEW-MEASURES.json").read_text(encoding="utf-8"))
    built = json.loads((work / "byte-identity-base.json").read_text(encoding="utf-8"))
    reference = json.loads((C279 / "evidence/BYTE-IDENTITY.json").read_text(encoding="utf-8"))["examples"]
    examples = {name: {**value, "c279_glb_sha256": reference[name]["glb_sha256"],
                       "c279_sidecar_sha256": reference[name]["sidecar_sha256"],
                       "identical": value["glb_sha256"] == reference[name]["glb_sha256"]
                       and value["sidecar_sha256"] == reference[name]["sidecar_sha256"]}
                for name, value in built["examples"].items()}
    revision = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    out = {
        "schema": "ontokin.c280.baseline/1",
        "base_revision": revision,
        "c279_outputs": {"manifest": "docs/engineering/stage3-first-shell-c279/evidence/OUTPUTS.json",
                         "manifest_sha256": sha_file(C279 / "evidence/OUTPUTS.json"), **outputs_check},
        "judged_shell": {
            "program_revision": produced["revision"],
            "glb_sha256": produced["glb"], "sidecar_sha256": produced["semantic"],
            "views_image_sha256": produced["views"]["image_sha256"],
            "highlight_image_sha256": produced["highlight"]["image_sha256"],
            "bundle": "docs/engineering/stage3-first-shell-c279/evidence/judged-bundle.json",
            "bundle_sha256": sha_file(C279 / "evidence/judged-bundle.json"),
            "delivered_again_by": "docs/engineering/stage3-first-shell-c279/regenerate.py at the base revision",
            "matches_c279_manifest": regen["passed"] and produced["revision"] == recorded["revision"]
            and produced["glb"] == recorded["glb"] and produced["semantic"] == recorded["semantic"],
            "views_byte_identical": regen["results"]["shell"]["views_byte_identical"],
            "dimensions": {"wheelbase_m": 2.7, "overall_height_m": 1.5, "arch_crown_clearance_m": 0.06},
        },
        "diagnostics": {
            "label": "diagnostics of C279's checks/view_measures.py on the judged delivery; no tolerance row, no verdict",
            "script": "docs/engineering/stage3-first-shell-c279/checks/view_measures.py",
            "script_sha256": sha_file(C279 / "checks/view_measures.py"),
            "identical_to_c279_record": measures == recorded_measures,
            "sections_with_vertical_tangent_forced_zero_on_a_slope":
                measures["sections_with_vertical_tangent_forced_zero_on_a_slope"],
            "centre_line_ridge": measures["centre_line_ridge"],
            "terraces": [s for s in measures["silhouette"].get("terraces", [])] if isinstance(measures["silhouette"], dict) else None,
        },
        "overshoot_case": overshoot(),
        "existing_examples": {"built_by": "docs/engineering/stage3-first-shell-c279/checks/byte_identity.py --checkout .",
                              "all_identical_to_c279": all(v["identical"] for v in examples.values()),
                              "examples": examples},
        "sources_naming_bounded": {p: sha_file(ROOT / p) for p in BOUNDED_SOURCES},
        "sources_not_naming_bounded": {"examples/authoring/instrument-housing/main.ok":
                                       sha_file(ROOT / "examples/authoring/instrument-housing/main.ok")},
    }
    args.output.write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    print(json.dumps({"outputs": f"{outputs_check['matched']}/{outputs_check['checked']}",
                      "judged_shell_matches": out["judged_shell"]["matches_c279_manifest"],
                      "diagnostics_identical": out["diagnostics"]["identical_to_c279_record"],
                      "overshoot_mm": round(out["overshoot_case"]["departure_m"] * 1000, 3),
                      "examples_identical": out["existing_examples"]["all_identical_to_c279"]}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
