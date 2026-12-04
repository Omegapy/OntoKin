"""The judged revision's fixed views and highlight-line views, and each exercise's pair under one framing (C282, TASK-035).

    TMPDIR="$(cd "$TMPDIR" && pwd -P)/" .venv/bin/python -B docs/engineering/stage3-static-exterior-c282/checks/judged_views.py \
        --bundles ../OntoKin-local/c282/judged/checks-REV/bundles --output-dir NEW_DIR \
        --record docs/engineering/stage3-static-exterior-c282/evidence/VIEWS.json

Adapted from C281's ``checks/judged_views.py`` and the ``render`` of C281's ``checks/readiness_views.py``, which keep
their bytes. Each revision's accepted source is the bundle that ``checks/judged_checks.py`` exported from a copy of the
store of sessions 1 to 4 (the raw records are never changed). Each is rendered in a new project through the concise
interface: the four fixed views (``preview``) and the four highlight-line views (``ontokin.authoring.highlight``, a
host diagnostic) with the pinned Blender 5.2.5.

The last revision of the line (``clearance``, session 4's last: 2,700 mm, 1,500 mm, 150 mm) is rendered first with a
fresh framing, because its envelope is the line's largest (the height edit's, with the same length, width and height),
as C281 fitted its framing on its largest envelope. Every other revision, the judged revision ``paint`` (session 3's
last) among them, is rendered under that framing (its preview camera and its highlight camera), so that each
exercise's pair shares it. (The first run, at ``4f65c266``, fitted the framing on the judged revision; the preview
refitted it for the taller ``height`` and ``clearance``, so exercise 4's pair did not share one framing. That record is
kept as ``evidence/VIEWS-RUN-1.json``.)

- ``complete`` and ``wheelbase``: exercise 1, the wheelbase edit;
- ``wheelbase`` and ``replaced``: exercise 2, the four replacements;
- ``replaced`` and ``paint``: exercise 3, the paint edit (``paint`` is the judged revision);
- ``paint`` and ``height``: exercise 4's recovery, the valid height edit;
- ``height`` and ``clearance``: exercise 5's recovery, the valid clearance edit.

A preview that does not keep the stored framing reports it, and the record says so. Images stay outside Git.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
for path in (str(ROOT), str(HERE)):
    if path not in sys.path:
        sys.path.insert(0, path)
import readiness_views  # noqa: E402

REVISIONS = {  # the first is the one the framing is fitted on
    "clearance": "sha256:dd3e1ff93d5e35f29277c7b75b815908c2dd96b4063612f8753c3d74aabf7922",
    "paint": "sha256:3dc401e06daad27c941ed0d0a5a6c651a0df0292ef3a8e72e7841d6670bccfaa",
    "complete": "sha256:3afc59c65073623ae74a6491284f652d2977240d05468b4058c1afda770773ed",
    "wheelbase": "sha256:f47e99b7317c0402e074335717d0dae9bd8fedc968b768aa4dafa21567f2a089",
    "replaced": "sha256:331906fb1dc39516cc17f0c38dfd866a7dea1b54df045082e0b0ae77938c7f5f",
    "height": "sha256:b6669f753a9277ec3a57c19219dba8716d314086a658295fc7740270cb078153",
}
PAIRS = {"exercise-1-wheelbase": ("complete", "wheelbase"), "exercise-2-replacement": ("wheelbase", "replaced"),
         "exercise-3-paint": ("replaced", "paint"), "exercise-4-height": ("paint", "height"),
         "exercise-5-clearance": ("height", "clearance")}


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def render(name: str, bundle: dict, work: Path, out: Path, framing: dict | None = None) -> dict:
    from ontokin.authoring.interface import AuthoringInterface
    from ontokin.authoring.preview import Previewer
    from ontokin.authoring.highlight import HighlightRenderer
    blender = readiness_views.blender()
    ui = AuthoringInterface.create_project(work / name / "store", "car", bundle, outputs=work / name / "out",
                                           call_timeout=900, previewer=Previewer(blender, render_timeout=900))
    try:
        revision = ui.accepted()
        glb, _ = ui.glb_bytes(revision, timeout=900)
        if framing is not None:
            previews = work / name / "out" / "previews"
            previews.mkdir(parents=True, exist_ok=True)
            (previews / "framing.json").write_text(json.dumps(framing["views_camera"], sort_keys=True), encoding="utf-8")
        preview = ui.call("preview", {"revision": revision, "fresh_framing": framing is None})
        if "error" in preview:
            raise RuntimeError(f"{name}: preview failed: {preview['error']}")
        views = Path(preview["large"]["path"]).read_bytes()
        camera = json.loads((work / name / "out" / "previews" / "framing.json").read_text(encoding="utf-8"))
        highlight = HighlightRenderer(blender, work / name / "highlight", render_timeout=900).render(
            ui, revision, framing=framing["highlight_camera"] if framing else None)
        lines = Path(highlight["path"]).read_bytes()
    finally:
        ui.close()
    out.mkdir(parents=True, exist_ok=True)
    (out / f"{name}-views.png").write_bytes(views)
    (out / f"{name}-highlight.png").write_bytes(lines)
    (out / f"{name}.glb").write_bytes(glb)
    return {"revision": revision, "glb_sha256": sha(glb), "glb_bytes": len(glb),
            "views": {"file": f"{name}-views.png", "sha256": sha(views), "framing": preview["framing"],
                      "binding": preview["binding"], "camera": camera, "import_check": preview.get("import_check")},
            "highlight": {"file": f"{name}-highlight.png", "sha256": sha(lines), "glb_sha256": highlight["glb_sha256"],
                          "framing_state": highlight["framing_state"], "settings_sha256": highlight["settings_sha256"],
                          "camera": highlight["camera"]},
            "views_camera": camera, "highlight_camera": highlight["camera"]}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--bundles", type=Path, required=True, help="judged_checks.py's bundles directory")
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--record", type=Path, required=True)
    args = parser.parse_args(argv)
    out = args.output_dir.resolve()
    out.mkdir(parents=True, exist_ok=False)
    renders, framing = {}, None
    with tempfile.TemporaryDirectory(prefix="c282-judged-views-") as tmp:
        for name, revision in REVISIONS.items():
            bundle = json.loads((args.bundles / f"{revision.split(':')[1][:16]}.json").read_text(encoding="utf-8"))
            result = render(name, bundle, Path(tmp), out, framing)
            if framing is None:
                framing = {"views_camera": result["views_camera"], "highlight_camera": result["highlight_camera"]}
            result["same_views_camera_as_fitted"] = result["views_camera"] == framing["views_camera"]
            result["same_highlight_camera_as_fitted"] = result["highlight_camera"] == framing["highlight_camera"]
            renders[name] = result
            print(name, result["revision"][:19], result["views"]["framing"], result["same_views_camera_as_fitted"],
                  result["same_highlight_camera_as_fitted"], flush=True)
    record = {"schema": "ontokin.c282.views/1", "task": "TASK-035",
              "code_revision": subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip(),
              "renderer": "Blender 5.2.5, the pinned executable beside the clone (each binding names its SHA-256)",
              "images_directory": "OntoKin-local/c282/judged/" + out.name,
              "framing": "fitted once on the line's largest envelope (clearance); every other image, the judged revision's among them, under it",
              "renders": {k: {kk: vv for kk, vv in v.items() if kk not in ("views_camera", "highlight_camera")} for k, v in renders.items()},
              "framing_cameras": framing,
              "revisions_equal_session_line": {k: renders[k]["revision"] == REVISIONS[k] for k in REVISIONS},
              "pairs": {}}
    for pair, (before, after) in PAIRS.items():
        record["pairs"][pair] = {"before": before, "after": after,
                                 "views_same_camera": renders[before]["views_camera"] == renders[after]["views_camera"],
                                 "highlight_same_camera": renders[before]["highlight_camera"] == renders[after]["highlight_camera"]}
    record["bound"] = {k: {"views_bound_to_the_glb": v["views"]["binding"]["glb_sha256"] == "sha256:" + v["glb_sha256"],
                           "highlight_bound_to_the_glb": v["highlight"]["glb_sha256"].removeprefix("sha256:") == v["glb_sha256"]}
                       for k, v in renders.items()}
    record["blender_import_check"] = {k: v["views"].get("import_check") for k, v in renders.items()}
    record["every_pair_shares_one_framing"] = all(p["views_same_camera"] and p["highlight_same_camera"] for p in record["pairs"].values())
    record["passed"] = (record["every_pair_shares_one_framing"] and all(record["revisions_equal_session_line"].values())
                        and all(all(b.values()) for b in record["bound"].values())
                        and all(bool((c or {}).get("passed")) for c in record["blender_import_check"].values()))
    text = json.dumps(record, indent=1, default=str) + "\n"
    if "/Users/" in text:
        raise SystemExit("a home-directory path would be recorded")
    args.record.write_text(text, encoding="utf-8")
    print(json.dumps({"pairs": record["pairs"], "revisions_equal_session_line": record["revisions_equal_session_line"],
                      "passed": record["passed"]}))
    return 0 if record["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
