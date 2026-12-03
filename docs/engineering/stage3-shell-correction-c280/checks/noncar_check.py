"""The non-car check of the shared authoring tools on the instrument housing (C280, TASK-034, REQ-015; C279's copy).

    .venv/bin/python -B docs/engineering/stage3-shell-correction-c280/checks/noncar_check.py --output-dir NEW_DIR \
        --record docs/engineering/stage3-shell-correction-c280/evidence/NONCAR-CHECK.json

Driven by a scripted client through the production MCP adapter, not by a model. It is a regression and
generalization check of the shared tools, not the non-car task of the direction's resume condition. On
examples/authoring/instrument-housing, unchanged, in a new store outside the checkout:

- the GLB and sidecar delivered for the unchanged source, compared byte for byte with the base revision's
  delivery of the same source that evidence/BYTE-IDENTITY.json records (``deliver --checkout`` at the base);
- discover, inspect and one accepted edit of a dimension;
- a fresh GLB and sidecar, judged by the independent GLB checker, the deviation bound and the normals;
- a preview with the pinned Blender;
- the shared operations the corrected shell relies on, where they apply:
  - instantiate with a value that names the assembly's own parameter;
  - the highlight-line host command;
  - this scope's section joints (``knotwise``, ``square``) do not apply, because the housing's source names
    no section joint; its sidecar stays ontokin.semantic-export/0.2.

It also searches ontokin/ for the names of the car's classes, components and parameters.
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[4]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
BUNDLE = ROOT / "examples/authoring/instrument-housing/bundle.json"
BYTE_IDENTITY = ROOT / "docs/engineering/stage3-shell-correction-c280/evidence/BYTE-IDENTITY.json"
CAR_NAMES = ("FrontBody", "RearBody", "Cabin", "CabinStrip", "CarShell", "front_body", "rear_body", "compact-car-shell",
             "corrected-shell", "CompactCarDimensions", "front_axle_station", "rear_axle_station", "arch_radius",
             "hub_height", "closure_gap", "roof_height", "body-section", "BodySection")


def tool(name: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / "tools" / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def blender() -> Path:
    base = ROOT.parent.parent if ROOT.parent.name == "OntoKin-worktrees" else ROOT.parent
    return base / "OntoKin-local/tools/blender-5.2.5-macos-arm64/Blender.app/Contents/MacOS/Blender"


def search_product() -> dict:
    found = {}
    for path in sorted((ROOT / "ontokin").rglob("*.py")):
        text = path.read_text(encoding="utf-8")
        hits = [n for n in CAR_NAMES if re.search(r"\b" + re.escape(n) + r"\b", text)]
        if hits:
            found[str(path.relative_to(ROOT))] = hits
    return found


def run(out: Path) -> dict:
    from ontokin.authoring.interface import AuthoringInterface
    from ontokin.authoring.mcp_client import StdioClient
    record = {"driver": "a scripted client through python -m ontokin.authoring serve; no model",
              "statement": "a regression and generalization check of the shared tools; not the non-car task of the direction's resume condition"}
    with tempfile.TemporaryDirectory(prefix="c280-noncar-") as tmp:
        base = Path(tmp)
        bundle = json.loads(BUNDLE.read_text(encoding="utf-8"))
        AuthoringInterface.create_project(base / "store", "housing", bundle, outputs=base / "out").close()
        client = StdioClient.start(store=base / "store", project="housing", outputs=base / "out",
                                   extra=["--blender", str(blender())], env={"PATH": "/usr/bin:/bin"}, cwd=ROOT)
        try:
            client.initialize()
            call = lambda name, args=None: client.tool(name, args or {})["structured"]  # noqa: E731
            start = call("state")["accepted_revision"]
            identity = json.loads(BYTE_IDENTITY.read_text(encoding="utf-8"))
            recorded = identity["projects"]["instrument-housing"]
            unchanged = {kind: Path(call("artifact", {"kind": kind, "revision": start})["handle"]["path"]).read_bytes()
                         for kind in ("glb", "semantic")}
            (out / "housing-unchanged.glb").write_bytes(unchanged["glb"])
            (out / "housing-unchanged.semantic.json").write_bytes(unchanged["semantic"])
            record["unchanged_source_delivery"] = {
                "revision": start, "base_checkout_revision": identity["base"]["checkout_revision"],
                "glb_sha256": hashlib.sha256(unchanged["glb"]).hexdigest(),
                "sidecar_sha256": hashlib.sha256(unchanged["semantic"]).hexdigest(),
                "base_glb_sha256": recorded["glb_sha256"], "base_sidecar_sha256": recorded["sidecar_sha256"]}
            record["unchanged_source_delivery"]["equal_to_base"] = (
                record["unchanged_source_delivery"]["glb_sha256"] == recorded["glb_sha256"]
                and record["unchanged_source_delivery"]["sidecar_sha256"] == recorded["sidecar_sha256"])
            found = call("discover", {"filter": "parent_frame", "limit": 10})
            record["discover"] = [i.get("name") for i in found.get("items", [])]
            parts = call("inspect", {"selector": {"kind": "object"}, "fields": ["identity"], "limit": 10})
            record["parts"] = [i["path"] for i in parts["items"]]
            body = call("inspect", {"selector": {"path": "housing.half_width"}, "fields": ["values"]})
            record["half_width_before"] = body["items"][0]["values"]["half_width"]["value"] if body.get("items") else None
            edit = call("edit", {"request_id": "noncar-width", "expected_revision": start,
                                 "set": [{"path": "housing.half_width", "value": "65[mm]"}]})
            record["edit"] = {k: edit.get(k) for k in ("outcome", "reason", "edit_revision")}
            revision = edit.get("edit_revision") or start
            # instantiate with a value that names the assembly's own parameter (the binding of DEC-012).
            added = call("instantiate", {"request_id": "noncar-bound", "expected_revision": revision,
                                         "assembly": "housing", "component": "Bezel", "name": "c280_probe",
                                         "offset": [0.03, 0.0, 0.15],
                                         "set": [{"param": "outer_radius", "value": "housing.bezel_radius"},
                                                 {"param": "inner_radius", "value": "housing.bezel_radius - 8[mm]"}]})
            record["instantiate"] = {"component": "Bezel", **{k: added.get(k) for k in ("outcome", "reason", "edit_revision")}}
            if added.get("outcome") == "accepted":
                revision = added["edit_revision"]
                follow = call("edit", {"request_id": "noncar-bezel", "expected_revision": revision,
                                       "set": [{"path": "housing.bezel_radius", "value": "24[mm]"}]})
                record["bound_part_follows"] = {"edit": follow.get("outcome"),
                                                "changed_parts": [c.get("part") for c in (follow.get("changed_parts") or {}).get("items", [])]}
                revision = follow.get("edit_revision") or revision
            glb = call("artifact", {"kind": "glb", "revision": revision})["handle"]
            semantic = call("artifact", {"kind": "semantic", "revision": revision})["handle"]
            raw, side = Path(glb["path"]).read_bytes(), Path(semantic["path"]).read_bytes()
            (out / "housing.glb").write_bytes(raw)
            (out / "housing.semantic.json").write_bytes(side)
            verify, bound = tool("verify_parametric_glb"), tool("parametric_deviation_bound")
            document, binary = verify.read_glb(raw)
            record["delivery"] = {"glb_sha256": hashlib.sha256(raw).hexdigest(), "sidecar_sha256": hashlib.sha256(side).hexdigest(),
                                  "structure": verify.check(document, binary)["passed"],
                                  "normals": verify.check_normals(document, binary, json.loads(side))["passed"],
                                  "deviation_bound": bound.judge(json.loads(side), raw).get("passed"),
                                  "sidecar_contract": json.loads(side)["contract"]}
            preview = call("preview", {"revision": revision})
            record["preview"] = {k: preview.get(k) for k in ("state", "framing")} if "error" not in preview else preview["error"]
            if preview.get("image"):
                (out / "housing-preview.png").write_bytes(Path(preview["image"]["path"]).read_bytes())
        finally:
            client.close()
        highlight = subprocess.run([sys.executable, "-B", "-m", "ontokin.authoring", "highlight", "--store", str(base / "store"),
                                    "--project", "housing", "--outputs", str(base / "out"), "--blender", str(blender()),
                                    "--directory", str(out / "highlight")], cwd=ROOT, capture_output=True, text=True)
        record["highlight"] = json.loads(highlight.stdout.strip().splitlines()[-1]) if highlight.stdout.strip() else {
            "failed": highlight.stderr[-500:]}
    record["section_joints"] = "not applicable: the housing's source names no section joint, and its sidecar stays ontokin.semantic-export/0.2"
    record["car_names_in_ontokin"] = search_product()
    record["passed"] = (record["edit"]["outcome"] == "accepted" and record["unchanged_source_delivery"]["equal_to_base"] and all(record["delivery"][k] for k in ("structure", "normals", "deviation_bound"))
                        and record.get("highlight", {}).get("outcome") == "rendered" and not record["car_names_in_ontokin"])
    return record


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--record", type=Path, help="also write the record here (the scope's evidence)")
    args = parser.parse_args(argv)
    args.output_dir.mkdir(parents=True, exist_ok=False)
    record = run(args.output_dir)
    record["revision"] = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    record["tree_clean"] = not subprocess.run(["git", "status", "--porcelain"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    for path in [args.output_dir / "NONCAR.json"] + ([args.record] if args.record else []):
        path.write_text(json.dumps(record, indent=1, default=str) + "\n", encoding="utf-8")
    print(json.dumps({k: record[k] for k in ("unchanged_source_delivery", "edit", "delivery", "preview", "car_names_in_ontokin", "passed")}, default=str)[:1500])
    return 0 if record["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
