#!/usr/bin/env python3
"""Regenerate C277's specimen outputs from accepted source and compare them with the manifest.

Run in a fresh checkout of the final revision, with its own environment and the pinned Blender
5.2.5 beside the clone (DEC-019, TASK-030):

    .venv/bin/python -B docs/engineering/stage2-geometry-c277/regenerate.py --output DIR [--no-preview]

For each specimen it creates a new project from the committed bundle through the concise
interface, fetches the GLB and the semantic sidecar by handle, renders the preview, and compares
each with the entry of evidence/OUTPUTS.json: GLB and sidecar byte for byte; a preview by its
binding (the GLB's hash, the renderer, the settings and the camera) and, where they agree, by its
bytes, since a render need not be byte-identical between runs. Writes REGENERATE.json into DIR
(outside the checkout) and exits 0 when every GLB and sidecar matches and every preview binding
matches.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import sys
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT))
MANIFEST = HERE / "evidence/OUTPUTS.json"
SPECIMENS = ("wheel-tire", "curved-panel", "instrument-housing")


def pinned_blender() -> Path:
    base = ROOT.parent.parent if ROOT.parent.name == "OntoKin-worktrees" else ROOT.parent
    return base / "OntoKin-local/tools/blender-5.2.5-macos-arm64/Blender.app/Contents/MacOS/Blender"


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def expected_entries(manifest: dict, name: str) -> dict:
    """The manifest's entries of one specimen: those marked current where any are (the completion's)."""
    entries = [entry for entry in manifest["outputs"] if entry.get("specimen") == name]
    current = [entry for entry in entries if entry.get("current")]
    return {Path(entry["label"]).name: entry for entry in (current or entries)}


def regenerate(name: str, work: Path, blender: Path | None) -> dict:
    from ontokin.authoring.interface import AuthoringInterface
    from ontokin.authoring.preview import Previewer
    bundle = json.loads((ROOT / "examples/authoring" / name / "bundle.json").read_text(encoding="utf-8"))
    ui = AuthoringInterface.create_project(work / "store", name, bundle, outputs=work / "out",
                                           previewer=Previewer(blender) if blender else None)
    try:
        glb = Path(ui.call("artifact", {"kind": "glb"})["handle"]["path"]).read_bytes()
        sidecar = Path(ui.call("artifact", {"kind": "semantic"})["handle"]["path"]).read_bytes()
        result = {f"{name}.glb": {"sha256": sha(glb), "bytes": len(glb)},
                  f"{name}.semantic.json": {"sha256": sha(sidecar), "bytes": len(sidecar)}}
        if blender is not None:
            preview = ui.call("preview", {})
            if "error" in preview:
                result["preview_error"] = preview["error"]
            else:
                compact = Path(preview["image"]["path"]).read_bytes()
                large = Path(preview["large"]["path"]).read_bytes()
                binding = {k: preview["binding"][k] for k in ("glb_sha256", "renderer", "settings_sha256", "camera_sha256")}
                result[f"{name}-preview.png"] = {"sha256": sha(compact), "bytes": len(compact), "binding": binding}
                result[f"{name}-preview-large.png"] = {"sha256": sha(large), "bytes": len(large), "binding": binding}
        return result
    finally:
        ui.close()


def compare(expected: dict, produced: dict) -> list:
    rows = []
    for label, made in produced.items():
        if label == "preview_error":
            rows.append({"output": label, "match": "failed", "detail": made})
            continue
        want = expected.get(label)
        if want is None:
            rows.append({"output": label, "match": "not in manifest"})
            continue
        if made["sha256"] == want["sha256"]:
            rows.append({"output": label, "match": "bytes"})
        elif "binding" in made and made["binding"] == want.get("binding"):
            rows.append({"output": label, "match": "binding only", "sha256": made["sha256"]})
        else:
            rows.append({"output": label, "match": "differs", "sha256": made["sha256"], "expected": want["sha256"]})
    return rows


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--no-preview", action="store_true")
    parser.add_argument("--manifest", type=Path, default=MANIFEST)
    args = parser.parse_args(argv)
    out = args.output.resolve()
    if out == ROOT or ROOT in out.parents:
        print("The output must lie outside the checkout.", file=sys.stderr)
        return 2
    out.mkdir(parents=True, exist_ok=False)
    manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
    blender = None if args.no_preview else pinned_blender()
    report = {"schema": "ontokin.c277.regenerate/1", "manifest_revision": manifest.get("revision"), "specimens": {}}
    ok = True
    for name in SPECIMENS:
        with tempfile.TemporaryDirectory(dir=out) as work:
            produced = regenerate(name, Path(work), blender)
        rows = compare(expected_entries(manifest, name), produced)
        report["specimens"][name] = rows
        for row in rows:
            if row["match"] in ("differs", "failed", "not in manifest"):
                ok = False
    report["passed"] = ok
    (out / "REGENERATE.json").write_text(json.dumps(report, indent=1) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=1))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
