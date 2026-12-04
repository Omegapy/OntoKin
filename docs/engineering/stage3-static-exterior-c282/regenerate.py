#!/usr/bin/env python3
"""Regenerate C282's judged outputs from accepted source and compare them with the manifest (C282, TASK-038, REQ-039).

Run in a fresh checkout of the candidate, with its own environment and the pinned Blender 5.2.5 beside the clone:

    TMPDIR="$(cd "$TMPDIR" && pwd -P)/" .venv/bin/python -B docs/engineering/stage3-static-exterior-c282/regenerate.py \
        --output DIR [--no-views]

This scope's copy of C281's ``regenerate.py``, which keeps its bytes. It handles five projects:

- the four prepared projects the scope adds under ``examples/authoring/``: the starting exterior
  (``static-exterior``), its engineering copy (``static-exterior-engineering``), the material swatches
  (``exterior-material-set``) and the non-car enclosure (``instrument-enclosure``);
- the judged exterior, from ``evidence/judged-bundle.json``: the accepted source of session 3's last revision (the
  paint edit), exported from the sessions' store by ``checks/judged_checks.py``. It is the product of the model's
  sessions and cannot be built from a prepared project alone.

For each, a new project is created through the concise interface. The GLB and the semantic sidecar are fetched by
handle and compared byte for byte with the entries of ``evidence/OUTPUTS.json``. For the judged exterior, the fixed
views and the highlight-line views are rendered under the judged views' framing (``evidence/VIEWS.json``,
``framing_cameras``). They are compared by their binding (GLB hash and settings) and reported by their bytes, since a
render need not be byte-identical between runs. Every digest is compared without its ``sha256:`` prefix (C280's
review finding N1). It writes REGENERATE.json into DIR, outside the checkout, and exits 0 when every revision, GLB and
sidecar matches and every view's binding matches.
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
EXAMPLES = ROOT / "examples/authoring"
PROJECTS = {"starting": EXAMPLES / "static-exterior/bundle.json",
            "engineering": EXAMPLES / "static-exterior-engineering/bundle.json",
            "material-set": EXAMPLES / "exterior-material-set/bundle.json",
            "enclosure": EXAMPLES / "instrument-enclosure/bundle.json",
            "judged": HERE / "evidence/judged-bundle.json"}
WITH_VIEWS = {"judged"}


def pinned_blender() -> Path:
    base = ROOT.parent.parent if ROOT.parent.name == "OntoKin-worktrees" else ROOT.parent
    return base / "OntoKin-local/tools/blender-5.2.5-macos-arm64/Blender.app/Contents/MacOS/Blender"


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def digest(value: str) -> str:
    """A SHA-256 hex digest with or without the ``sha256:`` prefix."""
    return (value or "").split(":")[-1]


def framing() -> dict:
    return json.loads((HERE / "evidence/VIEWS.json").read_text(encoding="utf-8"))["framing_cameras"]


def regenerate(name: str, work: Path, blender: Path | None) -> dict:
    from ontokin.authoring.interface import AuthoringInterface
    from ontokin.authoring.preview import Previewer
    from ontokin.authoring.highlight import HighlightRenderer
    bundle = json.loads(PROJECTS[name].read_text(encoding="utf-8"))
    views = blender is not None and name in WITH_VIEWS
    previewer = Previewer(blender, render_timeout=900) if views else None
    ui = AuthoringInterface.create_project(work / name / "store", name, bundle, outputs=work / name / "out",
                                           call_timeout=900, previewer=previewer)
    try:
        revision = ui.accepted()
        produced = {"revision": revision}
        for kind in ("glb", "semantic"):
            handle = ui.call("artifact", {"kind": kind})["handle"]
            produced[kind] = sha(Path(handle["path"]).read_bytes())
        if views:
            cameras = framing()
            previews = work / name / "out" / "previews"
            previews.mkdir(parents=True, exist_ok=True)
            (previews / "framing.json").write_text(json.dumps(cameras["views_camera"], sort_keys=True), encoding="utf-8")
            preview = ui.call("preview", {"revision": revision, "fresh_framing": False})
            if "error" in preview:
                raise RuntimeError(f"{name}: preview failed: {preview['error']}")
            produced["views"] = {"glb_sha256": preview["binding"]["glb_sha256"],
                                 "settings_sha256": preview["binding"]["settings_sha256"],
                                 "image_sha256": sha(Path(preview["large"]["path"]).read_bytes()),
                                 "framing": preview["framing"]}
            entry = HighlightRenderer(blender, work / name / "highlight", render_timeout=900).render(
                ui, revision, framing=cameras["highlight_camera"])
            produced["highlight"] = {"glb_sha256": entry["glb_sha256"], "settings_sha256": entry["settings_sha256"],
                                     "image_sha256": entry["image_sha256"]}
    finally:
        ui.close()
    return produced


def compare(expected: dict, produced: dict) -> list:
    problems = []
    for key in ("revision", "glb", "semantic"):
        if digest(expected.get(key)) != digest(produced.get(key)):
            problems.append(f"{key}: expected {expected.get(key)}, produced {produced.get(key)}")
    for view in ("views", "highlight"):
        if view in expected and view not in produced and "skipped" not in produced:
            problems.append(f"{view}: not rendered")
        if view in produced and view in expected:
            for key in ("glb_sha256", "settings_sha256"):
                if digest(expected[view].get(key)) != digest(produced[view].get(key)):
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
    with tempfile.TemporaryDirectory(prefix="c282-regenerate-") as tmp:
        for name in PROJECTS:
            produced = regenerate(name, Path(tmp), blender)
            if args.no_views and name in WITH_VIEWS:
                produced["skipped"] = "views (--no-views)"
            expected = manifest["regeneration"][name]
            results[name] = {"produced": produced, "problems": compare(expected, produced),
                             "views_byte_identical": {v: digest(produced[v]["image_sha256"]) == digest(expected[v]["image_sha256"])
                                                      for v in ("views", "highlight") if v in produced and v in expected}}
            print(name, results[name]["problems"], results[name]["views_byte_identical"], flush=True)
    record = {"schema": "ontokin.c282.regenerate/1", "views": not args.no_views, "results": results,
              "passed": all(not r["problems"] for r in results.values())}
    (args.output / "REGENERATE.json").write_text(json.dumps(record, indent=1) + "\n", encoding="utf-8")
    print(json.dumps({k: v["problems"] for k, v in results.items()} | {"passed": record["passed"]}))
    return 0 if record["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
