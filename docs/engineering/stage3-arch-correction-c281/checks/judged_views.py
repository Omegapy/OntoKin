"""The judged line's fixed views and highlight-line views, every pair under one framing (C281, TASK-015, REQ-015).

    .venv/bin/python -B docs/engineering/stage3-arch-correction-c281/checks/judged_views.py \
        --session-store ../OntoKin-local/c281/sessions/session-1/car/store --output-dir NEW_DIR \
        --record evidence/VIEWS.json

This scope's own copy of C280's ``checks/judged_views.py``, which keeps its bytes. Each revision's
accepted source is exported from a copy of the store of sessions 1 and 2 (the raw records are never
changed) and rendered by ``checks/readiness_views.py``'s ``render``, unchanged: a new project through the
concise interface, the four fixed views (``preview``) and the four highlight-line views
(``ontokin.authoring.highlight``) with the pinned Blender 5.2.5.

The judged shell (``height``, the largest envelope of the line) is rendered first with a fresh framing.
Every other image is rendered under that framing (its preview camera and its highlight camera), so that
every pair shares one framing:

- ``c280`` and ``height``: C280's judged shell (2,700 mm, 1,500 mm, crown clearance 30 mm, the legs at
  13.07 mm from the tire) beside this scope's judged shell (the same wheelbase and height, 60 mm);
- ``constructed`` and ``corrected``: the model's correction from its preview;
- ``corrected`` and ``wheelbase``: the wheelbase edit;
- ``wheelbase`` and ``height``: the height edit.

A preview that does not keep the stored framing reports it, and the record says so. Images stay outside Git.
"""
from __future__ import annotations

import argparse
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
import judged_checks  # noqa: E402
import readiness_views  # noqa: E402

C280_JUDGED = ROOT / "docs/engineering/stage3-shell-correction-c280/evidence/judged-bundle.json"
ORDER = ("height", "c280", "wheelbase", "corrected", "constructed")
PAIRS = {"c280-and-arch-corrected-judged": ("c280", "height"), "correction-from-preview": ("constructed", "corrected"),
         "wheelbase-edit": ("corrected", "wheelbase"), "height-edit": ("wheelbase", "height")}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--session-store", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--record", type=Path, required=True)
    args = parser.parse_args(argv)
    args.output_dir.mkdir(parents=True, exist_ok=False)
    renders, framing = {}, None
    with tempfile.TemporaryDirectory(prefix="c281-judged-views-") as tmp:
        tmp = Path(tmp)
        shutil.copytree(args.session_store, tmp / "sessions-store")
        bundles = {name: judged_checks.stored(tmp / "sessions-store" / "program-agent.sqlite3", rev)[0]
                   for name, rev in judged_checks.REVISIONS.items() if name in ORDER}
        bundles["c280"] = json.loads(C280_JUDGED.read_text(encoding="utf-8"))
        for name in ORDER:
            result = readiness_views.render(name, bundles[name], tmp, args.output_dir, framing)
            if framing is None:
                framing = {"views_camera": result["views_camera"], "highlight_camera": result["highlight_camera"]}
            result["same_views_camera_as_judged"] = result["views_camera"] == framing["views_camera"]
            result["same_highlight_camera_as_judged"] = result["highlight_camera"] == framing["highlight_camera"]
            renders[name] = result
            print(name, result["revision"][:19], result["views"]["framing"], result["same_views_camera_as_judged"],
                  result["same_highlight_camera_as_judged"], flush=True)
    expected = {k: v for k, v in judged_checks.REVISIONS.items() if k in ORDER}
    record = {"schema": "ontokin.c281.views/1",
              "code_revision": subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip(),
              "renderer": "Blender 5.2.5, the pinned executable beside the clone (each binding names its SHA-256)",
              "images_directory": "OntoKin-local/c281/judged/" + args.output_dir.name,
              "framing": "fitted once on the judged shell (height); every other image under it",
              "renders": {k: {kk: vv for kk, vv in v.items() if kk not in ("views_camera", "highlight_camera")} for k, v in renders.items()},
              "revisions_equal_session_line": {k: renders[k]["revision"] == expected[k] for k in expected},
              "pairs": {}}
    for pair, (before, after) in PAIRS.items():
        record["pairs"][pair] = {"before": before, "after": after,
                                 "views_same_camera": renders[before]["views_camera"] == renders[after]["views_camera"],
                                 "highlight_same_camera": renders[before]["highlight_camera"] == renders[after]["highlight_camera"]}
    record["blender_import_check"] = {k: v["views"].get("import_check") for k, v in renders.items()}
    record["every_pair_shares_one_framing"] = all(p["views_same_camera"] and p["highlight_same_camera"] for p in record["pairs"].values())
    args.record.write_text(json.dumps(record, indent=1, default=str) + "\n", encoding="utf-8")
    print(json.dumps({"pairs": record["pairs"], "revisions_equal_session_line": record["revisions_equal_session_line"]}))
    return 0 if record["every_pair_shares_one_framing"] and all(record["revisions_equal_session_line"].values()) else 1


if __name__ == "__main__":
    sys.exit(main())
