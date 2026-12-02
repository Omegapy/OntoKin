"""The judged shell's fresh delivery, its checks and its views (C279, TASK-042, TASK-043, TASK-045).

    .venv/bin/python -B docs/engineering/stage3-first-shell-c279/checks/judge_delivery.py \
        --session-store DIR --judged REVISION --pair NAME=BEFORE,AFTER [...] --output-dir NEW_DIR [--bundle-out FILE]

DIR is the store of the shell's sessions 1 and 2. A copy is used, so the raw records are never changed.

1. The judged revision's accepted source is exported from the store as a bundle (``--bundle-out``,
   committed as evidence/judged-bundle.json).
2. A new project is created from that bundle in a new store, and its GLB and sidecar are delivered
   fresh. The GLB is compared with the one the session store holds for the judged revision.
3. The delivery is judged:
   - by the independent shape evaluation, with the declaration computed from the revision's own named
     dimensions (checks/shell_declaration.py);
   - by the deviation bound, the GLB checker and the normals;
   - by the Khronos validator with Three.js (C277's verify_three.mjs).
4. On the store's copy, the four fixed views of the judged revision are rendered with the pinned
   Blender. Each named before-and-after pair is rendered under one framing: the later revision first,
   with a fresh framing, then the earlier one under that stored framing. A changed framing is reported.
5. The highlight-line view of the judged revision is rendered, and of each pair under one framing.

Output: NEW_DIR/RESULTS.json, the delivery, the views and the highlight views.
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import shutil
import sqlite3
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[4]
HERE = Path(__file__).resolve().parent
for path in (ROOT, HERE):
    if str(path) not in sys.path:
        sys.path.insert(0, str(path))
import shell_declaration  # noqa: E402

PROJECT = "car"
DIMENSIONS = ("wheelbase", "front_overhang", "rear_overhang", "body_width", "overall_height", "ground_clearance",
              "tire_radius", "arch_crown_clearance", "arch_minimum_clearance")


def tool(name: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / "tools" / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def blender() -> Path:
    base = ROOT.parent.parent if ROOT.parent.name == "OntoKin-worktrees" else ROOT.parent
    return base / "OntoKin-local/tools/blender-5.2.5-macos-arm64/Blender.app/Contents/MacOS/Blender"


def node22() -> str:
    return "/opt/homebrew/opt/node@22/bin/node"


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def stored_bundle(store_db: Path, revision: str) -> dict:
    db = sqlite3.connect(f"file:{store_db}?mode=ro", uri=True)
    try:
        raw = db.execute("SELECT raw FROM sources WHERE revision=?", (revision,)).fetchone()[0]
        glb = db.execute("SELECT data FROM artifacts WHERE source_revision=?", (revision,)).fetchone()
    finally:
        db.close()
    return json.loads(raw), (bytes(glb[0]) if glb else None)


def dims(ui, revision) -> dict:
    out = {}
    for name in DIMENSIONS:
        item = ui.call("inspect", {"revision": revision, "selector": {"path": f"car.{name}"}, "fields": ["values"]})
        out[name] = item["items"][0]["values"][name]["value"]
    return out


def run(args) -> dict:
    from ontokin.authoring.interface import AuthoringInterface
    from ontokin.authoring.preview import Previewer
    from ontokin.authoring.highlight import HighlightRenderer
    out = args.output_dir
    record = {"judged_revision": args.judged}
    with tempfile.TemporaryDirectory(prefix="c279-judge-") as tmp:
        tmp = Path(tmp)
        copy = tmp / "sessions-store"
        shutil.copytree(args.session_store, copy)
        bundle, session_glb = stored_bundle(copy / "program-agent.sqlite3", args.judged)
        bundle_text = json.dumps(bundle, indent=1, ensure_ascii=False) + "\n"
        if args.bundle_out:
            args.bundle_out.write_text(bundle_text, encoding="utf-8")
        record["judged_bundle_sha256"] = sha(bundle_text.encode("utf-8"))
        # 2. A fresh delivery from the exported source, in a new store.
        fresh = AuthoringInterface.create_project(tmp / "fresh-store", PROJECT, bundle, outputs=tmp / "fresh-out", call_timeout=600)
        try:
            revision = fresh.accepted()
            record["fresh_revision"] = revision
            record["fresh_revision_equals_judged"] = revision == args.judged
            glb = fresh.call("artifact", {"kind": "glb"})["handle"]
            semantic = fresh.call("artifact", {"kind": "semantic"})["handle"]
            raw, side = Path(glb["path"]).read_bytes(), Path(semantic["path"]).read_bytes()
            target = out / "delivery"
            target.mkdir(parents=True)
            (target / "shell.glb").write_bytes(raw)
            (target / "shell.semantic.json").write_bytes(side)
            values = dims(fresh, revision)
        finally:
            fresh.close()
        sidecar = json.loads(side)
        record["delivery"] = {"glb_sha256": sha(raw), "glb_bytes": len(raw), "sidecar_sha256": sha(side),
                              "sidecar_contract": sidecar["contract"], "sidecar_program_revision": sidecar["program_revision"],
                              "sidecar_names_glb": sidecar["glb"]["sha256"].split(":")[-1] == sha(raw),
                              "session_store_glb_sha256": sha(session_glb) if session_glb else None,
                              "identical_to_session_store_glb": session_glb is not None and sha(session_glb) == sha(raw),
                              "dimensions": values}
        # 3. The checks.
        shape, bound, verify = tool("parametric_shape_check"), tool("parametric_deviation_bound"), tool("verify_parametric_glb")
        declaration = shell_declaration.declaration(sidecar, values)
        (target / "declaration.json").write_text(json.dumps(declaration, indent=1) + "\n", encoding="utf-8")
        document, binary = verify.read_glb(raw)
        three = subprocess.run([node22(), str(ROOT / "docs/engineering/stage2-geometry-c277/checks/verify_three.mjs"),
                                str((target / "shell.glb").resolve())], cwd=ROOT / "tools", capture_output=True, text=True)
        record["checks"] = {"shape": shape.check(sidecar, declaration), "deviation_bound": bound.judge(sidecar, raw),
                            "verify_parametric_glb": verify.check(document, binary),
                            "normals": verify.check_normals(document, binary, sidecar),
                            "khronos_and_three": json.loads(three.stdout.splitlines()[0]) if three.returncode == 0
                            else {"failed": three.stderr[-1500:]}}
        record["passed"] = {"shape": record["checks"]["shape"]["passed"],
                            "deviation_bound": record["checks"]["deviation_bound"].get("passed"),
                            "structure": record["checks"]["verify_parametric_glb"].get("passed"),
                            "normals": record["checks"]["normals"].get("passed"),
                            "khronos": record["checks"]["khronos_and_three"].get("errors") == 0,
                            "sidecar_names_glb": record["delivery"]["sidecar_names_glb"],
                            "fresh_equals_session": record["delivery"]["identical_to_session_store_glb"]}
        # 4 and 5. The views, on the store's copy.
        views_ui = AuthoringInterface(copy, PROJECT, tmp / "views-out", call_timeout=600,
                                      previewer=Previewer(blender(), render_timeout=600))
        highlight = HighlightRenderer(blender(), out / "highlight", render_timeout=600)
        try:
            preview = views_ui.call("preview", {"revision": args.judged, "fresh_framing": True})
            record["views"] = {"judged": keep(preview, out / "views", "judged")}
            record["highlight"] = {"judged": keep_highlight(highlight.render(views_ui, args.judged))}
            record["pairs"] = {}
            for spec in args.pair:
                name, revisions = spec.split("=", 1)
                before, after = revisions.split(",", 1)
                later = views_ui.call("preview", {"revision": after, "fresh_framing": True})
                earlier = views_ui.call("preview", {"revision": before, "fresh_framing": False})
                h_after = highlight.render(views_ui, after)
                h_before = highlight.render(views_ui, before, framing=h_after["camera"])
                record["pairs"][name] = {"before": before, "after": after,
                                         "after_view": keep(later, out / "views", f"{name}-after"),
                                         "before_view": keep(earlier, out / "views", f"{name}-before"),
                                         "after_highlight": keep_highlight(h_after),
                                         "before_highlight": keep_highlight(h_before)}
        finally:
            views_ui.close()
    return record


def keep(preview: dict, folder: Path, name: str) -> dict:
    if "error" in preview:
        return {"error": preview["error"]}
    folder.mkdir(parents=True, exist_ok=True)
    raw = Path(preview["large"]["path"]).read_bytes()
    (folder / f"{name}.png").write_bytes(raw)
    return {"file": f"{name}.png", "sha256": sha(raw), "revision": preview["revision"], "framing": preview["framing"],
            "framing_reason": preview.get("framing_reason"), "binding": preview["binding"],
            "import_check": preview["import_check"]}


def keep_highlight(entry: dict) -> dict:
    return {"file": entry["image"], "sha256": entry["image_sha256"], "revision": entry["revision"],
            "glb_sha256": entry["glb_sha256"], "framing_state": entry["framing_state"],
            "settings_sha256": entry["settings_sha256"]}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--session-store", type=Path, required=True)
    parser.add_argument("--judged", required=True)
    parser.add_argument("--pair", action="append", default=[])
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--bundle-out", type=Path)
    args = parser.parse_args(argv)
    args.output_dir.mkdir(parents=True, exist_ok=False)
    record = run(args)
    record["revision"] = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    (args.output_dir / "RESULTS.json").write_text(json.dumps(record, indent=1, default=str) + "\n", encoding="utf-8")
    print(json.dumps({"passed": record["passed"], "delivery": {k: record["delivery"][k] for k in ("glb_sha256", "identical_to_session_store_glb")},
                      "pairs": {k: [v["after_view"].get("framing"), v["before_view"].get("framing")] for k, v in record.get("pairs", {}).items()}},
                     default=str))
    return 0


if __name__ == "__main__":
    sys.exit(main())
