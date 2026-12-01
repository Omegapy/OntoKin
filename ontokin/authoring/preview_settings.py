"""Committed settings of the concise interface's preview: the renderer pin, the studio and the sheet.

A request cannot change any of these; it may only name a revision and ask for a fresh framing.
The settings' SHA-256 (canonical JSON) is part of every image's binding.
"""
from __future__ import annotations

import hashlib
import json

RENDERER = {
    "name": "Blender",
    "version": "5.2.5",
    "label": "../OntoKin-local/tools/blender-5.2.5-macos-arm64/Blender.app/Contents/MacOS/Blender",
    "executable_sha256": "80e4b0ef3609dfb95b3d350868523458e1e8ac9196d3b9863f9674cf6c6d595a",
    "flags": ["--background", "--factory-startup", "--offline-mode", "--disable-autoexec", "--python-exit-code", "1"],
    "record": "docs/engineering/authoring-loop-c276/evidence/BLENDER-DEPENDENCY.json",
}

SETTINGS = {
    "engine": "CYCLES",
    "device": "CPU",
    "samples": 24,
    "seed": 276,
    "denoise": True,
    "view_transform": "Standard",
    "view_pixels": [1024, 768],
    "compact_pixels": [1024, 768],
    "compact_max_bytes": 524288,
    "large_pixels": [2048, 1536],
    "png_compression": 100,
    "stamp_font_size": 22,
    "framing_margin": 1.15,
    "framing_rule": ("C277: the bounding box of the imported meshes at frame 0 is projected into each view; one "
                     "orthographic scale fits the widest projection to the image width and the tallest to the image "
                     "height, each with the margin. A stored framing is kept while the object's projection fits it "
                     "with the margin and the object stays above its ground plane; otherwise the framing is fitted "
                     "again and the result says that it changed and why."),
    "pose": "frame 0 of the delivered animation (time 0)",
    "world_rgba": [0.62, 0.64, 0.68, 1.0],
    "world_strength": 0.45,
    "ground_rgba": [0.42, 0.42, 0.44, 1.0],
    "ground_roughness": 0.85,
    "lights": [
        {"name": "key", "direction": [-0.6, -1.0, 1.1], "watts": 70.0, "size_factor": 0.5},
        {"name": "fill", "direction": [1.0, -0.4, 0.5], "watts": 25.0, "size_factor": 0.8},
        {"name": "rim", "direction": [0.2, 1.0, 0.9], "watts": 35.0, "size_factor": 0.4},
    ],
    "views": [
        {"name": "front", "label": "FRONT", "direction": [0.0, -1.0, 0.0]},
        {"name": "side", "label": "SIDE", "direction": [1.0, 0.0, 0.0]},
        {"name": "rear", "label": "REAR", "direction": [0.0, 1.0, 0.0]},
        {"name": "three-quarter", "label": "THREE-QUARTER", "direction": [1.0, -1.0, 0.7]},
    ],
    "camera": "orthographic; one scale for all four views; framing kept while the object fits it (framing_rule)",
    "import": {"importer": "io_scene_gltf2 (Blender's own)", "merge_vertices": False, "import_shading": "NORMALS"},
    "import_tolerance_m": 0.000001,
    "normal_check": {
        "method": "face and corner correspondence where the importer keeps the triangle and corner order (C277, REQ-018)",
        "tolerance_deg": 0.1,
        "enforced_for": ["ontokin.parametric-glb/0.1"],
    },
    "material_realization": (
        "The GLB's materials as Blender's glTF importer realizes them (base color, metallic, roughness), unchanged. "
        "Added: a ground plane with a grey rough material, three area lights (key, fill, rim) and a uniform grey world. "
        "No modifier, merge, normal recalculation or other mesh edit is applied to an imported object."),
    "render_timeout_s": 180,
}


# The highlight-line diagnostic (C279, DEC-014): a host view, not an operation of the interface. The same
# renderer and framing rule; every material replaced, for this view only, by one polished metal; no ground
# and no lamps; a world of regular bright and dark bands, so that a smooth surface reflects evenly running
# lines and an unintended wave or kink disturbs them.
HIGHLIGHT_SETTINGS = {
    **{k: v for k, v in SETTINGS.items() if k not in ("lights", "views", "material_realization", "normal_check")},
    "studio": "highlight",
    "samples": 32,
    "denoise": False,
    "highlight": {
        "pattern": "bands of the world's elevation: bright where sin(2 pi bands z) > threshold, z the up component of the view direction",
        "bands": 9.0,
        "threshold": 0.55,
        "bright_rgba": [1.0, 1.0, 1.0, 1.0],
        "dark_rgba": [0.02, 0.02, 0.025, 1.0],
        "strength": 1.0,
        "surface": {"base_rgba": [0.9, 0.9, 0.9, 1.0], "metallic": 1.0, "roughness": 0.02},
    },
    "views": [
        {"name": "side", "label": "HIGHLIGHT SIDE", "direction": [1.0, 0.0, 0.0]},
        {"name": "three-quarter", "label": "HIGHLIGHT THREE-QUARTER", "direction": [1.0, -1.0, 0.7]},
        {"name": "three-quarter-rear", "label": "HIGHLIGHT REAR THREE-QUARTER", "direction": [1.0, 1.0, 0.7]},
        {"name": "top-three-quarter", "label": "HIGHLIGHT TOP", "direction": [0.6, -0.8, 1.6]},
    ],
    "material_realization": ("Every imported material is replaced, for this view only, by one polished metal (the "
                             "highlight surface); no ground and no lamps; the world is the band pattern. The GLB is not "
                             "changed and no mesh edit is applied."),
    "render_timeout_s": 300,
}


def settings_sha256(settings=None) -> str:
    raw = json.dumps(SETTINGS if settings is None else settings, sort_keys=True, separators=(",", ":"),
                     ensure_ascii=False).encode("utf-8")
    return "sha256:" + hashlib.sha256(raw).hexdigest()
