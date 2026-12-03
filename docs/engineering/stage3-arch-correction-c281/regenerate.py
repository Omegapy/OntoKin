#!/usr/bin/env python3
"""Regenerate C281's judged outputs from accepted source and compare them with the manifest (C281, TASK-017, REQ-018; C280's copy).

Run in a fresh checkout of the final revision, with its own environment and the pinned Blender 5.2.5
beside the clone:

    .venv/bin/python -B docs/engineering/stage3-arch-correction-c281/regenerate.py --output DIR [--no-views]

It handles two projects:

- the starting project, from `examples/authoring/arch-corrected-shell/bundle.json` (no body placed);
- the judged shell, from `evidence/judged-bundle.json`. This is the accepted source of the revision of the
  model's height edit in session 2, exported from the sessions' store (`checks/judged_checks.py`), because
  that revision is the product of the model's sessions and cannot be built from the prepared project alone.

For each, a new project is created through the concise interface. The GLB and the semantic sidecar are
fetched by handle and compared byte for byte with the entries of evidence/OUTPUTS.json. For the shell,
the fixed views and the highlight-line view are rendered and compared by their binding (GLB hash,
renderer, settings) and, where they agree, by their bytes, since a render need not be byte-identical
between runs. Every digest is compared without its ``sha256:`` prefix, which some writers add and others
do not: C280's first run misreported the highlight-line image on the prefix alone (its review finding N1).
It writes REGENERATE.json into DIR, outside the checkout, and exits 0 when every GLB and sidecar matches and
every view's binding matches.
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
PROJECTS = {"starting": ROOT / "examples/authoring/arch-corrected-shell/bundle.json",
            "shell": HERE / "evidence/judged-bundle.json"}


def pinned_blender() -> Path:
    base = ROOT.parent.parent if ROOT.parent.name == "OntoKin-worktrees" else ROOT.parent
    return base / "OntoKin-local/tools/blender-5.2.5-macos-arm64/Blender.app/Contents/MacOS/Blender"


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def digest(value: str) -> str:
    """A SHA-256 hex digest with or without the ``sha256:`` prefix that the highlight renderer writes."""
    return value.split(":")[-1]


def regenerate(name: str, work: Path, blender: Path | None) -> dict:
    from ontokin.authoring.interface import AuthoringInterface
    from ontokin.authoring.preview import Previewer
    from ontokin.authoring.highlight import HighlightRenderer
    bundle = json.loads(PROJECTS[name].read_text(encoding="utf-8"))
    previewer = Previewer(blender, render_timeout=600) if blender else None
    ui = AuthoringInterface.create_project(work / name / "store", name, bundle, outputs=work / name / "out",
                                           call_timeout=600, previewer=previewer)
    try:
        produced = {"revision": ui.accepted()}
        for kind in ("glb", "semantic"):
            handle = ui.call("artifact", {"kind": kind})["handle"]
            produced[kind] = sha(Path(handle["path"]).read_bytes())
        if blender and name == "shell":
            preview = ui.call("preview", {"fresh_framing": True})
            produced["views"] = {"glb_sha256": preview["binding"]["glb_sha256"], "settings_sha256": preview["binding"]["settings_sha256"],
                                 "image_sha256": sha(Path(preview["large"]["path"]).read_bytes())}
            entry = HighlightRenderer(blender, work / name / "highlight", render_timeout=600).render(ui, ui.accepted())
            produced["highlight"] = {"glb_sha256": entry["glb_sha256"], "settings_sha256": entry["settings_sha256"],
                                     "image_sha256": entry["image_sha256"]}
    finally:
        ui.close()
    return produced


def compare(expected: dict, produced: dict) -> list:
    problems = []
    for key in ("revision", "glb", "semantic"):
        if digest(expected.get(key) or "") != digest(produced.get(key) or ""):
            problems.append(f"{key}: expected {expected.get(key)}, produced {produced.get(key)}")
    for view in ("views", "highlight"):
        if view in produced and view in expected:
            for key in ("glb_sha256", "settings_sha256"):
                if digest(expected[view].get(key) or "") != digest(produced[view].get(key) or ""):
                    problems.append(f"{view}.{key} differs")
    return problems


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--no-views", action="store_true")
    args = parser.parse_args(argv)
    args.output.mkdir(parents=True, exist_ok=False)
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    blender = None if args.no_views else pinned_blender()
    results = {}
    with tempfile.TemporaryDirectory(prefix="c281-regenerate-") as tmp:
        for name in PROJECTS:
            produced = regenerate(name, Path(tmp), blender)
            expected = manifest["regeneration"][name]
            results[name] = {"produced": produced, "problems": compare(expected, produced),
                             "views_byte_identical": {v: digest(produced[v]["image_sha256"]) == digest(expected[v]["image_sha256"])
                                                      for v in ("views", "highlight") if v in produced and v in expected}}
    record = {"schema": "ontokin.c281.regenerate/1", "results": results,
              "passed": all(not r["problems"] for r in results.values())}
    (args.output / "REGENERATE.json").write_text(json.dumps(record, indent=1) + "\n", encoding="utf-8")
    print(json.dumps({k: v["problems"] for k, v in results.items()}))
    return 0 if record["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
