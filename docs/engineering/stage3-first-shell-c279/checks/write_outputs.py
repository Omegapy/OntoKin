"""Write evidence/OUTPUTS.json, the manifest of the scope's kept outputs (C279, TASK-045, REQ-040).

    .venv/bin/python -I -B docs/engineering/stage3-first-shell-c279/checks/write_outputs.py --local DIR

DIR is ``OntoKin-local/c279`` beside the clone. Every file under the listed output directories is
recorded with its path relative to DIR, its size and its SHA-256, grouped by the run that made it,
with that run's command and source revision. Nothing under DIR is tracked by Git.

The manifest's ``regeneration`` section holds what ``regenerate.py`` compares:

- for the body section, the revision, GLB and sidecar of a fresh delivery made by this script in a
  temporary store, with no views;
- for the shell, the judged revision's fresh delivery and the bindings of its fixed views and its
  highlight-line view, from the judging run's ``RESULTS.json``.
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
SCOPE = HERE.parent
ROOT = SCOPE.parents[2]
sys.path.insert(0, str(ROOT))
C = "docs/engineering/stage3-first-shell-c279"

RUNS = [
    ("sessions", "the three model sessions' raw records (adapter logs, event streams, stores, previews)",
     f"{C}/sessions/launch_session.py (MODEL-SESSIONS.md)", "301d5359 for session 1; 7a807f9d (records only since 301d5359) for sessions 2 and 3"),
    ("archive", "the archive of the sessions' raw records and its inventory (ACCOUNT.md)", "tar and the inventory of TASK-039", "ae5105fd"),
    ("judged-1", "the judged revision's fresh delivery, fixed views, pairs and highlight-line views",
     f"{C}/checks/judge_delivery.py --session-store sessions/s1-construction/car/store --judged REV --pair ... --output-dir judged-1", None),
    ("shell", "fresh deliveries of the starting, wheelbase and judged revisions (SHELL-CHECKS.json)",
     f"{C}/checks/shell_checks.py --revision starting=... --revision wheelbase=... --revision judged=...",
     "ae5105fd, with the scope's check scripts not yet committed (committed in 04bfdbf8; product code unchanged since)"),
    ("unreal", "the Unreal Engine 5.8.4 import of the judged shell (DESTINATIONS.json)",
     f"{C}/unreal/run_import.py --glb judged-1/delivery/shell.glb --sidecar judged-1/delivery/shell.semantic.json --out unreal/import-1",
     "04bfdbf8"),
    ("web-1", "the judged shell in the offline web viewer, headless Chromium (DESTINATIONS.json, web)",
     "docs/engineering/stage2-geometry-c277/checks/view_material_set.mjs judged-1/delivery/shell.glb web-1/shell-web.png", "180748f4"),
    ("regenerate-1", "regenerate.py in a fresh detached checkout (REGENERATE.json)", f"{C}/regenerate.py --output regenerate-1", "09aefcc7"),
    ("noncar-2", "the non-car check on the instrument housing at the candidate (NONCAR-CHECK.json)",
     f"{C}/checks/noncar_check.py --output-dir noncar-2", "04bfdbf8"),
    ("body-section", "the body section's deliveries and views (BODY-SECTION.md)", f"{C}/checks/body_section_eval.py",
     "not recorded per run; the trials ran between e499cdef and a47d5e99 (BODY-SECTION.md and BODY-SECTION-SHAPE.json name each form)"),
    ("readiness-2", "the prepared project's readiness run (SHELL-READINESS.json)", f"{C}/checks/assemble_shell.py", "301d5359"),
    ("highlight-control-a47d5e99", "the highlight-line control of the body section and C277's panel (HIGHLIGHT-CONTROL.json)",
     f"{C}/checks/test_highlight_view.py", "a47d5e99"),
]


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def files(base: Path, folder: str) -> list:
    root = base / folder
    if not root.exists():
        return []
    out = []
    for p in sorted(root.rglob("*")):
        if p.is_file() and not p.is_symlink():
            out.append({"path": str(p.relative_to(base)), "bytes": p.stat().st_size, "sha256": sha(p.read_bytes())})
    return out


def body_section_expected() -> dict:
    spec = importlib.util.spec_from_file_location("c279_regenerate", SCOPE / "regenerate.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    with tempfile.TemporaryDirectory(prefix="c279-outputs-") as tmp:
        return module.regenerate("body-section", Path(tmp), None)


def shell_expected(base: Path) -> dict:
    results = json.loads((base / "judged-1/RESULTS.json").read_text(encoding="utf-8"))
    view = results["views"]["judged"]
    highlight = results["highlight"]["judged"]
    return {"revision": results["judged_revision"], "glb": results["delivery"]["glb_sha256"],
            "semantic": results["delivery"]["sidecar_sha256"],
            "views": {"glb_sha256": view["binding"]["glb_sha256"], "settings_sha256": view["binding"]["settings_sha256"],
                      "image_sha256": view["sha256"]},
            "highlight": {"glb_sha256": highlight["glb_sha256"], "settings_sha256": highlight["settings_sha256"],
                          "image_sha256": highlight["sha256"]}}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--local", type=Path, required=True)
    args = parser.parse_args(argv)
    base = args.local.resolve()
    head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    runs = []
    for folder, what, command, revision in RUNS:
        listed = files(base, folder)
        results = base / folder / "RESULTS.json"
        made_at = revision
        if made_at is None and results.exists():
            made_at = json.loads(results.read_text(encoding="utf-8")).get("revision")
            if folder == "judged-1":
                made_at += ", with checks/judge_delivery.py not yet committed (committed unchanged in 04bfdbf8)"
        runs.append({"directory": folder, "what": what, "command": command, "code_revision": made_at,
                     "files": len(listed), "bytes": sum(f["bytes"] for f in listed), "entries": listed})
    tracked = subprocess.run(["git", "ls-files", "*.glb", "*.png", "*.jpg", "*.uasset", "*.umap", "*.sqlite3"],
                             cwd=ROOT, capture_output=True, text=True).stdout.split()
    scope_tracked = [t for t in tracked if t.startswith(C)]
    record = {"schema": "ontokin.c279.outputs/1", "written_at_code_revision": head,
              "location": "OntoKin-local/c279 beside the clone; nothing listed here is tracked by Git",
              "tracked_binary_files_in_scope": scope_tracked,
              "runs": runs,
              "regeneration": {"body-section": body_section_expected(), "shell": shell_expected(base)}}
    (SCOPE / "evidence/OUTPUTS.json").write_text(json.dumps(record, indent=1) + "\n", encoding="utf-8")
    print(json.dumps({r["directory"]: [r["files"], r["bytes"]] for r in runs} | {"tracked_in_scope": scope_tracked}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
