"""Build the three specimens through the concise interface and check what was delivered (C277).

TASK-025 (deviation bounds with their control) and TASK-026 (boundaries, normals, validity,
identity and repeated builds). For each specimen, in a fresh store outside the checkout:

- the accepted revision's GLB and sidecar are fetched by handle and copied to the output;
- tools/verify_parametric_glb.py and tools/parametric_deviation_bound.py (with the sampled
  observation) judge them; the Khronos validator and the Three.js loader (verify_three.mjs, with
  Node 22 of the visual-verification profile) read the GLB;
- a preview is rendered with the pinned Blender 5.2.5 and its sheets are kept;
- a second build in another fresh store must give byte-identical GLB and sidecar files;
- named shared boundaries are compared value for value in the decoded GLB;
- the delivered normals are checked on the decoded GLB against the declared smooth regions and
  sharp edges (tools/verify_parametric_glb.py, check_normals; review 1, M1);
- where the quality is a parameter, an edit of it must change vertex counts and no identity.

The control builds the tire at 32 angular steps, whose bound must exceed 1.0 mm and fail.

    .venv/bin/python -B docs/engineering/stage2-geometry-c277/checks/build_specimens.py --output DIR [--node NODE]
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import os
import shutil
import struct
import subprocess
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT))
SPECIMENS = {"wheel-tire": {"quality_edit": ("wheel_tire.angular_steps", "128")},
             "curved-panel": {"quality_edit": ("panel.section_divisions", "24")},
             "instrument-housing": {"quality_edit": None}}


def tool(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / "tools" / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def pinned_blender() -> Path:
    base = ROOT.parent.parent if ROOT.parent.name == "OntoKin-worktrees" else ROOT.parent
    return base / "OntoKin-local/tools/blender-5.2.5-macos-arm64/Blender.app/Contents/MacOS/Blender"


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def glb_document(data: bytes):
    length = struct.unpack_from("<I", data, 12)[0]
    document = json.loads(data[20:20 + length])
    offset = 20 + length
    binary = data[offset + 8: offset + 8 + struct.unpack_from("<I", data, offset)[0]]
    return document, binary


def positions_of(document, binary, path, region):
    node = next(n for n in document["nodes"] if n["name"] == path)
    entry = next(o for o in document["extras"]["ontokin"]["objects"] if o["path"] == path)
    index = next(r["primitive"] for r in entry["regions"] if r["name"] == region)
    acc = document["accessors"][document["meshes"][node["mesh"]]["primitives"][index]["attributes"]["POSITION"]]
    view = document["bufferViews"][acc["bufferView"]]
    start = view.get("byteOffset", 0)
    return [binary[start + 12 * k: start + 12 * (k + 1)] for k in range(acc["count"])]


def shared_boundaries(data: bytes) -> list:
    """Each named shared boundary: are its two sides' binary32 positions the same set, value for value?"""
    document, binary = glb_document(data)
    out = []
    for entry in document["extras"]["ontokin"]["objects"]:
        for curve in entry["curves"]:
            if curve["kind"] != "shared_boundary":
                continue
            sides = []
            for on in curve["on"]:
                positions = positions_of(document, binary, entry["path"], on["region"])
                sides.append({positions[i] for i in on["vertices"]})
            out.append({"object": entry["path"], "boundary": curve["name"], "join": curve["join"],
                        "regions": [on["region"] for on in curve["on"]], "positions": len(sides[0]),
                        "identical": all(s == sides[0] for s in sides)})
    return out


def build(name: str, workdir: Path, blender: Path | None):
    from ontokin.authoring.interface import AuthoringInterface
    from ontokin.authoring.preview import Previewer
    bundle = json.loads((ROOT / "examples/authoring" / name / "bundle.json").read_text(encoding="utf-8"))
    previewer = Previewer(blender) if blender else None
    ui = AuthoringInterface.create_project(workdir / "store.sqlite3", name, bundle, outputs=workdir / "out",
                                           previewer=previewer)
    return ui


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Build and check the three C277 specimens.")
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--node", type=Path, default=Path("/opt/homebrew/opt/node@22/bin/node"))
    parser.add_argument("--no-preview", action="store_true")
    args = parser.parse_args(argv)
    out = args.output.resolve()
    if out.is_relative_to(ROOT):
        print("The output must lie outside the checkout.", file=sys.stderr)
        return 2
    out.mkdir(parents=True, exist_ok=False)
    blender = None if args.no_preview else pinned_blender()
    verify, bound = tool("verify_parametric_glb"), tool("parametric_deviation_bound")
    revision = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    report = {"schema": "ontokin.c277.specimen-checks/1", "revision": revision, "specimens": {}}
    for name, options in SPECIMENS.items():
        started = time.monotonic()
        target = out / name
        target.mkdir()
        with tempfile.TemporaryDirectory(dir=out) as first, tempfile.TemporaryDirectory(dir=out) as second:
            ui = build(name, Path(first), blender)
            try:
                glb_handle = ui.call("artifact", {"kind": "glb"})["handle"]
                sidecar_handle = ui.call("artifact", {"kind": "semantic"})["handle"]
                glb = Path(glb_handle["path"]).read_bytes()
                sidecar_bytes = Path(sidecar_handle["path"]).read_bytes()
                (target / f"{name}.glb").write_bytes(glb)
                (target / f"{name}.semantic.json").write_bytes(sidecar_bytes)
                record = {"accepted_revision": ui.accepted(), "glb": {"sha256": sha(glb), "bytes": len(glb)},
                          "sidecar": {"sha256": sha(sidecar_bytes), "bytes": len(sidecar_bytes)}}
                document, binary = verify.read_glb(glb)
                record["verify_parametric_glb"] = verify.check(document, binary)
                record["deviation_bound"] = bound.judge(json.loads(sidecar_bytes), glb)
                three = subprocess.run([str(args.node), str(Path(__file__).with_name("verify_three.mjs")),
                                        str(target / f"{name}.glb")], cwd=ROOT / "tools", capture_output=True, text=True)
                record["khronos_and_three"] = (json.loads(three.stdout) if three.returncode == 0 else
                                               {"failed": three.stderr[-2000:]})
                record["shared_boundaries"] = shared_boundaries(glb)
                # The independent check of the delivered normals on the decoded GLB (review 1, M1).
                record["normals"] = verify.check_normals(document, binary, json.loads(sidecar_bytes))
                # The product's own check before encoding, as the GLB's metadata reports it: a
                # self-report, kept for comparison and not cited as an independent result.
                record["product_self_check"] = [{"object": o["path"], "declared_kind": o["declared_kind"], **o["validity"]}
                                                for o in glb_document(glb)[0]["extras"]["ontokin"]["objects"]]
                if blender is not None:
                    preview = ui.call("preview", {})
                    if "error" in preview:
                        record["preview"] = {"error": preview["error"]}
                    else:
                        shutil.copyfile(preview["image"]["path"], target / f"{name}-preview.png")
                        shutil.copyfile(preview["large"]["path"], target / f"{name}-preview-large.png")
                        binding = json.loads((ui.outputs / "previews" /
                                              f"{preview['image']['sha256'].split(':')[1]}.binding.json").read_text())
                        record["preview"] = {"image_sha256": preview["image"]["sha256"],
                                             "large_sha256": preview["large"]["sha256"], "framing": preview["framing"],
                                             "frame_report": binding["frame_report"],
                                             "import_check": preview["import_check"], "binding": preview["binding"]}
                quality = options["quality_edit"]
                if quality is not None:
                    before = {o["path"]: (o["element_id"], [c["name"] for c in o.get("named_curves", [])])
                              for o in json.loads(sidecar_bytes)["objects"]}
                    counts_before = {o["path"]: sum(r["vertices"] for r in o["regions"])
                                     for o in document["extras"]["ontokin"]["objects"]}
                    edited = ui.call("edit", {"request_id": "quality", "expected_revision": ui.accepted(),
                                              "set": [{"path": quality[0], "value": quality[1]}]})
                    after_glb = Path(ui.call("artifact", {"kind": "glb"})["handle"]["path"]).read_bytes()
                    after_sidecar = json.loads(Path(ui.call("artifact", {"kind": "semantic"})["handle"]["path"]).read_text())
                    after = {o["path"]: (o["element_id"], [c["name"] for c in o.get("named_curves", [])])
                             for o in after_sidecar["objects"]}
                    counts_after = {o["path"]: sum(r["vertices"] for r in o["regions"])
                                    for o in glb_document(after_glb)[0]["extras"]["ontokin"]["objects"]}
                    record["quality_change"] = {"edit": quality, "outcome": edited.get("outcome"),
                                                "identities_and_names_unchanged": before == after,
                                                "vertex_counts_before": counts_before, "vertex_counts_after": counts_after}
            finally:
                ui.close()
            again = build(name, Path(second), None)
            try:
                glb2 = Path(again.call("artifact", {"kind": "glb"})["handle"]["path"]).read_bytes()
                sidecar2 = Path(again.call("artifact", {"kind": "semantic"})["handle"]["path"]).read_bytes()
            finally:
                again.close()
            record["repeated_build"] = {"glb_identical": glb2 == glb, "sidecar_identical": sidecar2 == sidecar_bytes}
        record["seconds"] = round(time.monotonic() - started, 2)
        report["specimens"][name] = record
        print(name, json.dumps({k: record[k] for k in ("glb", "repeated_build")}), flush=True)
    # The control: the tire at 32 angular steps must fail the 1.0 mm tolerance.
    with tempfile.TemporaryDirectory(dir=out) as work:
        bundle = json.loads((ROOT / "examples/authoring/wheel-tire/bundle.json").read_text(encoding="utf-8"))
        bundle["entry"]["source"] = bundle["entry"]["source"].replace("        angular_steps = 96;", "        angular_steps = 32;")
        from ontokin.authoring.interface import AuthoringInterface
        ui = AuthoringInterface.create_project(Path(work) / "store.sqlite3", "control", bundle, outputs=Path(work) / "out")
        try:
            glb = Path(ui.call("artifact", {"kind": "glb"})["handle"]["path"]).read_bytes()
            sidecar = json.loads(Path(ui.call("artifact", {"kind": "semantic"})["handle"]["path"]).read_text())
        finally:
            ui.close()
        judged = bound.judge(sidecar, glb)
        report["control"] = {"case": "the tire and wheel at 32 angular steps", "passed": judged["passed"],
                             "regions": judged["regions"], "expected": "fails: a bound above 1.0 mm"}
    (out / "specimen-checks.json").write_text(json.dumps(report, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    print("control passed (must be false):", report["control"]["passed"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
