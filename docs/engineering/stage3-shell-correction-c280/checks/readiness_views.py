"""The fixed views and the highlight-line views of the whole shell, in comparable pairs (C280, TASK-020, TASK-023).

    .venv/bin/python -B docs/engineering/stage3-shell-correction-c280/checks/readiness_views.py \
        --output-dir NEW_DIR --record FILE.json [--label NAME]

Each project is created through the concise interface in a new store outside the checkout, with the
pinned Blender 5.2.5 beside the clone, and its delivered GLB is rendered by the interface's own renderers:
the four fixed views (``preview``) and the four highlight-line views (``ontokin.authoring.highlight``).

- ``corrected-judged``: the engineering copy at the dimensions of C279's judged shell (2,700 mm, 1,500 mm,
  60 mm), rendered first with a fresh framing;
- ``c279-judged``: C279's judged shell (``evidence/judged-bundle.json`` of C279), rendered with the
  framing of ``corrected-judged`` (the camera file of its preview and the camera of its highlight view);
  the two are the comparable pair, under one framing;
- ``corrected-start``: the engineering copy at the starting dimensions (2,600 mm, 1,450 mm, 45 mm), with a
  fresh framing.

Every image is bound to its project's revision and GLB SHA-256; the record keeps the bindings and the
framings. Images stay outside Git.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
for path in (str(ROOT), str(HERE)):
    if path not in sys.path:
        sys.path.insert(0, path)
import shell_source  # noqa: E402

C279_JUDGED = ROOT / "docs/engineering/stage3-first-shell-c279/evidence/judged-bundle.json"


def blender() -> Path:
    base = ROOT.parent.parent if ROOT.parent.name == "OntoKin-worktrees" else ROOT.parent
    return base / "OntoKin-local/tools/blender-5.2.5-macos-arm64/Blender.app/Contents/MacOS/Blender"


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def render(name: str, bundle: dict, work: Path, out: Path, framing: dict | None = None) -> dict:
    from ontokin.authoring.interface import AuthoringInterface
    from ontokin.authoring.preview import Previewer
    from ontokin.authoring.highlight import HighlightRenderer
    ui = AuthoringInterface.create_project(work / name / "store", name, bundle, outputs=work / name / "out",
                                           call_timeout=600, previewer=Previewer(blender(), render_timeout=600))
    try:
        revision = ui.accepted()
        glb = Path(ui.call("artifact", {"kind": "glb"})["handle"]["path"]).read_bytes()
        if framing is not None:
            previews = work / name / "out" / "previews"
            previews.mkdir(parents=True, exist_ok=True)
            (previews / "framing.json").write_text(json.dumps(framing["views_camera"], sort_keys=True), encoding="utf-8")
        preview = ui.call("preview", {"revision": revision, "fresh_framing": framing is None})
        if "error" in preview:
            raise RuntimeError(f"{name}: preview failed: {preview['error']}")
        views = Path(preview["large"]["path"]).read_bytes()
        camera = json.loads((work / name / "out" / "previews" / "framing.json").read_text(encoding="utf-8"))
        highlight = HighlightRenderer(blender(), work / name / "highlight", render_timeout=600).render(
            ui, revision, framing=framing["highlight_camera"] if framing else None)
        lines = Path(highlight["path"]).read_bytes()
    finally:
        ui.close()
    out.mkdir(parents=True, exist_ok=True)
    (out / f"{name}-views.png").write_bytes(views)
    (out / f"{name}-highlight.png").write_bytes(lines)
    (out / f"{name}.glb").write_bytes(glb)
    return {"revision": revision, "glb_sha256": sha(glb),
            "views": {"file": f"{name}-views.png", "sha256": sha(views), "framing": preview["framing"],
                      "binding": preview["binding"], "camera": camera,
                      "import_check": preview.get("import_check")},  # added for C280's TASK-038 (Blender's T7, T10)
            "highlight": {"file": f"{name}-highlight.png", "sha256": sha(lines), "glb_sha256": highlight["glb_sha256"],
                          "framing_state": highlight["framing_state"], "settings_sha256": highlight["settings_sha256"],
                          "camera": highlight["camera"]},
            "views_camera": camera, "highlight_camera": highlight["camera"]}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--record", type=Path, required=True)
    parser.add_argument("--label", default="first form (DEC-010)")
    args = parser.parse_args(argv)
    args.output_dir.mkdir(parents=True, exist_ok=False)
    record = {"schema": "ontokin.c280.readiness-views/1", "label": args.label,
              "code_revision": subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip(),
              "engineering_source_sha256": sha(shell_source.bundle(shell_source.engineering())[0].encode("utf-8")),
              "blender": str(blender().relative_to(ROOT.parent.parent if ROOT.parent.name == "OntoKin-worktrees" else ROOT.parent)),
              "projects": {}}
    with tempfile.TemporaryDirectory(prefix="c280-views-") as tmp:
        tmp = Path(tmp)
        judged_dims = shell_source.bundle(shell_source.engineering("2700[mm]", "1500[mm]", "60[mm]"))[1]
        first = render("corrected-judged", judged_dims, tmp, args.output_dir)
        record["projects"]["corrected-judged"] = first
        c279 = json.loads(C279_JUDGED.read_text(encoding="utf-8"))
        record["projects"]["c279-judged"] = render("c279-judged", c279, tmp, args.output_dir, framing=first)
        start = shell_source.bundle(shell_source.engineering())[1]
        record["projects"]["corrected-start"] = render("corrected-start", start, tmp, args.output_dir)
    pair = record["projects"]
    record["pair"] = {"names": ["corrected-judged", "c279-judged"],
                      "views_same_camera": pair["corrected-judged"]["views_camera"] == pair["c279-judged"]["views_camera"],
                      "highlight_same_camera": pair["corrected-judged"]["highlight_camera"] == pair["c279-judged"]["highlight_camera"]}
    for p in pair.values():
        p.pop("views_camera"), p.pop("highlight_camera")
    args.record.write_text(json.dumps(record, indent=1, default=str) + "\n", encoding="utf-8")
    print(json.dumps(record["pair"]))
    return 0 if all(record["pair"][k] for k in ("views_same_camera", "highlight_same_camera")) else 1


if __name__ == "__main__":
    sys.exit(main())
