"""The readiness views of the assembled exterior at the smallest and the largest configuration (C283, TASK-022).

    .venv/bin/python -B docs/engineering/stage3-geometry-repair-c283/checks/readiness_views.py \
        --output-dir ../OntoKin-local/c283/readiness-views/run-REV \
        --record docs/engineering/stage3-geometry-repair-c283/evidence/READINESS-VIEWS.json

C283's copy of C282's ``checks/readiness_views.py``, which keeps its bytes; only the project and the names differ. A scripted client (no model session)
assembles the complete exterior from ``examples/authoring/closed-exterior`` through the concise interface in process:
the 14 ``instantiate`` actions of ``exterior_source.instantiate_plan()``, then the four ``replace`` actions of
exercise 2 (each wheel by ``WheelSetDished`` as ``<wheel>_dished``). It then sets each configuration's values by one
``edit`` of ``car`` and renders its delivered GLB with the interface's own renderers and the pinned Blender 5.2.5:

- ``low``: configuration 9 of CONFIGURATIONS.md, the lower end of each admitted range (2,550 mm, 1,420 mm, 130 mm),
  the smallest;
- ``high``: configuration 10, the upper end (2,750 mm, 1,520 mm, 160 mm), the largest.

Each gets the four fixed views (``preview`` with a fresh framing) and the four highlight-line views
(``ontokin.authoring.highlight``, a host diagnostic). Every image is bound to its revision and GLB SHA-256, and the
record keeps the bindings and the framings. Images stay outside Git. The assessment of the images is made by a
person or by the host and recorded in READINESS.md; this script checks only what can be checked.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
for path in (str(ROOT), str(HERE)):
    if path not in sys.path:
        sys.path.insert(0, path)
import exterior_source  # noqa: E402

BUNDLE = ROOT / "examples/authoring/closed-exterior/bundle.json"
CONFIGURATIONS = {"low": {"wheelbase": "2550[mm]", "overall_height": "1420[mm]", "ground_clearance": "130[mm]"},
                  "high": {"wheelbase": "2750[mm]", "overall_height": "1520[mm]", "ground_clearance": "160[mm]"}}


def blender() -> Path:
    base = ROOT.parent.parent if ROOT.parent.name == "OntoKin-worktrees" else ROOT.parent
    return base / "OntoKin-local/tools/blender-5.2.5-macos-arm64/Blender.app/Contents/MacOS/Blender"


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def main(argv=None) -> int:
    from ontokin.authoring.interface import AuthoringInterface
    from ontokin.authoring.preview import Previewer
    from ontokin.authoring.highlight import HighlightRenderer
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--record", type=Path, required=True)
    args = parser.parse_args(argv)
    out = args.output_dir.resolve()
    out.mkdir(parents=True, exist_ok=False)
    started = time.monotonic()
    ui = AuthoringInterface.create_project(out / "store", "car", json.loads(BUNDLE.read_text(encoding="utf-8")),
                                           outputs=out / "out", call_timeout=900,
                                           previewer=Previewer(blender(), render_timeout=600))
    record = {"schema": "ontokin.c283.readiness-views/1", "task": "TASK-022",
              "code_revision": subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True,
                                              text=True).stdout.strip(),
              "bundle_sha256": sha(BUNDLE.read_bytes()), "location_label": f"OntoKin-local/c283/readiness-views/{out.name}/",
              "steps": [], "configurations": {}}
    n = 0

    def act(operation, arguments, label):
        nonlocal n
        n += 1
        result = ui.call(operation, {"request_id": f"views-{n}", "expected_revision": ui.accepted(), **arguments})
        record["steps"].append({"step": label, "outcome": result.get("outcome"), "revision": ui.accepted()})
        if result.get("outcome") != "accepted":
            raise RuntimeError(f"{label}: {json.dumps(result)[:600]}")

    try:
        plan = exterior_source.instantiate_plan()
        for action in plan:
            act("instantiate", action, f"instantiate {action['name']}")
        for action in plan:
            if action["component"] == "WheelSet":
                act("replace", {"assembly": "car", "part": action["name"], "component": "WheelSetDished",
                                "name": action["name"] + "_dished", "set": []}, f"replace {action['name']}")
        for name, values in CONFIGURATIONS.items():
            act("edit", {"set": [{"path": f"car.{k}", "value": v} for k, v in values.items()]}, f"configuration {name}")
            revision = ui.accepted()
            glb = Path(ui.call("artifact", {"kind": "glb"})["handle"]["path"]).read_bytes()
            preview = ui.call("preview", {"revision": revision, "fresh_framing": True})
            if "error" in preview:
                raise RuntimeError(f"{name}: preview failed: {preview['error']}")
            views = Path(preview["large"]["path"]).read_bytes()
            compact = Path(preview["image"]["path"]).read_bytes()
            camera = json.loads((out / "out" / "previews" / "framing.json").read_text(encoding="utf-8"))
            highlight = HighlightRenderer(blender(), out / f"highlight-{name}", render_timeout=600).render(ui, revision)
            lines = Path(highlight["path"]).read_bytes()
            (out / f"{name}-views.png").write_bytes(views)
            (out / f"{name}-views-compact.png").write_bytes(compact)
            (out / f"{name}-highlight.png").write_bytes(lines)
            (out / f"{name}.glb").write_bytes(glb)
            record["configurations"][name] = {
                "values": values, "revision": revision, "glb_sha256": sha(glb), "glb_bytes": len(glb),
                "views": {"file": f"{name}-views.png", "sha256": sha(views), "compact_sha256": sha(compact),
                          "framing": preview["framing"], "binding": preview["binding"], "camera": camera,
                          "import_check": preview.get("import_check")},
                "highlight": {"file": f"{name}-highlight.png", "sha256": sha(lines), "glb_sha256": highlight["glb_sha256"],
                              "framing_state": highlight["framing_state"], "settings_sha256": highlight["settings_sha256"],
                              "camera": highlight["camera"]}}
    finally:
        ui.close()
    record["seconds"] = round(time.monotonic() - started, 1)
    checks = {name: {"views_bound_to_the_glb": c["views"]["binding"]["glb_sha256"] == "sha256:" + c["glb_sha256"],
                     "highlight_bound_to_the_glb": c["highlight"]["glb_sha256"].removeprefix("sha256:") == c["glb_sha256"],
                     "blender_import_check": bool((c["views"]["import_check"] or {}).get("passed"))}
              for name, c in record["configurations"].items()}
    record["checks"] = checks
    record["passed"] = all(all(v.values()) for v in checks.values())
    text = json.dumps(record, indent=1, default=str) + "\n"
    if "/Users/" in text or "/Volumes/" in text or "/private/" in text:
        raise SystemExit("a machine path would be recorded")
    args.record.write_text(text, encoding="utf-8")
    print(json.dumps({"checks": checks, "seconds": record["seconds"]}, indent=1))
    return 0 if record["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
