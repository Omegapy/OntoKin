"""Write evidence/OUTPUTS.json, the manifest of the scope's kept outputs (C281, TASK-017, REQ-018; a copy of C280's).

    .venv/bin/python -B docs/engineering/stage3-arch-correction-c281/checks/write_outputs.py --local DIR

DIR is ``OntoKin-local/c281`` beside the clone. Every file under the listed output directories, and every
log at DIR's top level, is recorded with its path relative to DIR, its size and its SHA-256, grouped by the
run that made it, with that run's command and the source revision its evidence record names. Nothing under
DIR is tracked by Git. Unreal's derived-data cache (``ddc``) is a cache of the engine, not an output, and is
listed by size only. The routine driver's directory (``checks``) holds tens of thousands of files (its
workspace and reports): it is recorded by its file count, its size and the SHA-256 of its full listing, with
the files at the top of each driver run listed one by one.

The manifest's ``regeneration`` section holds what ``regenerate.py`` compares:

- the starting project's fresh delivery, made by this script in a temporary store, with no views;
- the judged shell's fresh delivery (``evidence/SHELL-CHECKS.json``) and the bindings of its fixed views and
  its highlight-line view (``evidence/VIEWS.json``, the render named ``height``).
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
C = "docs/engineering/stage3-arch-correction-c281"
EVIDENCE = SCOPE / "evidence"

# directory, what, command, the evidence record whose code revision it names (or a stated revision)
RUNS = [
    ("baseline", "C279's and C280's outputs checked, C280's judged shell delivered again, the npm packages (BASELINE.json)",
     f"{C}/checks/baseline.py", "BASELINE.json"),
    ("design-probe", "the design probes of the arch through the product (ARCH-CONSTRUCTION.md)", "probe.py, kept beside its outputs",
     "ae152ca7 (the construction commit)"),
    ("readiness", "the 18 configurations (configurations-1), the readiness views (views-1) and their crops (READINESS-CHECKS.json, READINESS-VIEWS.json)",
     f"{C}/checks/configurations.py --output-dir readiness/configurations-1; {C}/checks/readiness_views.py --output-dir readiness/views-1",
     "READINESS-CHECKS.json"),
    ("sessions", "the two model sessions' raw records, the dry run and the two entries (ACCOUNT.md)",
     f"{C}/sessions/launch_session.py; {C}/sessions/session_entry.py", "bd483b7f for the two sessions"),
    ("archive", "the archive of the sessions' raw records and its inventory (ACCOUNT.md)", "tar and the inventory of TASK-013",
     "a205bc5e (records); the archive holds the sessions' bytes"),
    ("judged", "every accepted revision's fresh deliveries (checks-1), the views under one framing (views-1), the slot renders (slot-1) and the crops",
     f"{C}/checks/judged_checks.py --output-dir judged/checks-1; {C}/checks/judged_views.py --output-dir judged/views-1; "
     f"{C}/checks/slot_visibility.py --output-dir judged/slot-1", "SHELL-CHECKS.json"),
    ("web", "the judged shell in the offline web viewer, headless Chromium (DESTINATIONS.json, web)",
     "docs/engineering/stage2-geometry-c277/checks/view_material_set.mjs judged/checks-1/height/shell.glb web/web-1/shell-web.png",
     "DESTINATIONS.json"),
    ("unreal", "the Unreal Engine 5.8.4 import of the judged shell (DESTINATIONS.json, unreal)",
     f"{C}/unreal/run_import.py --glb judged/checks-1/height/shell.glb --sidecar ... --out unreal/import-1", "DESTINATIONS.json"),
    ("checks", "the routine driver's run at the candidate (CHECKS.json)",
     "tools/check_local.py --full --output-dir checks/driver-REV", "CHECKS.json"),
    ("c280-at-candidate", "C280's judged shell delivered again at the candidate by C280's unchanged regenerate.py --no-views (REGENERATE.json)",
     "docs/engineering/stage3-shell-correction-c280/regenerate.py --output c280-at-candidate --no-views", "c8c42837"),
    ("regenerate", "regenerate.py in a fresh detached checkout (REGENERATE.json)", f"{C}/regenerate.py --output regenerate/regenerate-1",
     "REGENERATE.json"),
]
SUMMARIZED = {"checks"}


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def listing(paths, base: Path) -> list:
    return [{"path": str(p.relative_to(base)), "bytes": p.stat().st_size, "sha256": sha(p.read_bytes())}
            for p in sorted(paths) if p.is_file() and not p.is_symlink()]


def revision_of(record: str) -> str:
    path = EVIDENCE / record
    if not record.endswith(".json") or not path.exists():
        return record
    data = json.loads(path.read_text(encoding="utf-8"))
    found = (data.get("code_revision") or data.get("revision") or (data.get("candidate") or {}).get("checkout_revision")
             or data.get("checkout_revision") or (data.get("routine_driver") or {}).get("revision")
             or data.get("base_revision"))
    if found:
        return f"{found} (from evidence/{record})"
    added = subprocess.run(["git", "log", "--diff-filter=A", "--format=%h", "-1", "--", str(path)], cwd=ROOT,
                           capture_output=True, text=True).stdout.strip()
    return f"the record names no run revision; it was committed in {added}" if added else f"see evidence/{record}"


def starting_expected() -> dict:
    spec = importlib.util.spec_from_file_location("c281_regenerate", SCOPE / "regenerate.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    with tempfile.TemporaryDirectory(prefix="c281-outputs-") as tmp:
        return module.regenerate("starting", Path(tmp), None)


def shell_expected() -> dict:
    checks = json.loads((EVIDENCE / "SHELL-CHECKS.json").read_text(encoding="utf-8"))
    views = json.loads((EVIDENCE / "VIEWS.json").read_text(encoding="utf-8"))["renders"]["height"]
    delivered = checks["revisions"]["height"]["delivery"]
    return {"revision": checks["judged"]["revision"], "glb": delivered["glb_sha256"], "semantic": delivered["sidecar_sha256"],
            "views": {"glb_sha256": views["views"]["binding"]["glb_sha256"],
                      "settings_sha256": views["views"]["binding"]["settings_sha256"], "image_sha256": views["views"]["sha256"]},
            "highlight": {"glb_sha256": views["highlight"]["glb_sha256"], "settings_sha256": views["highlight"]["settings_sha256"],
                          "image_sha256": views["highlight"]["sha256"]}}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--local", type=Path, required=True)
    args = parser.parse_args(argv)
    base = args.local.resolve()
    head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    runs = []
    for folder, what, command, record in RUNS:
        listed = listing((base / folder).rglob("*"), base) if (base / folder).exists() else []
        run = {"directory": folder, "what": what, "command": command, "code_revision": revision_of(record),
               "files": len(listed), "bytes": sum(f["bytes"] for f in listed), "entries": listed}
        if folder in SUMMARIZED:
            run["listing_sha256"] = sha(json.dumps(listed, sort_keys=True).encode())
            run["entries"] = [f for f in listed if f["path"].count("/") <= 2]
            run["entries_note"] = "only the files at the top of each run; listing_sha256 covers every file"
        runs.append(run)
    logs = listing(base.glob("*.log"), base)
    runs.append({"directory": ".", "what": "the logs of the runs above, at the top level", "command": "shell redirection of each run",
                 "code_revision": "as each run", "files": len(logs), "bytes": sum(f["bytes"] for f in logs), "entries": logs})
    ddc = [p for p in (base / "ddc").rglob("*") if p.is_file()] if (base / "ddc").exists() else []
    tracked = subprocess.run(["git", "ls-files", "*.glb", "*.png", "*.jpg", "*.uasset", "*.umap", "*.sqlite3", "*.tar.gz"],
                             cwd=ROOT, capture_output=True, text=True).stdout.split()
    record = {"schema": "ontokin.c281.outputs/1", "written_at_code_revision": head,
              "location": "OntoKin-local/c281 beside the clone; nothing listed here is tracked by Git",
              "tracked_binary_files_in_scope": [t for t in tracked if t.startswith(C)],
              "unlisted_cache": {"directory": "ddc", "what": "Unreal's derived-data cache of the import run", "files": len(ddc),
                                 "bytes": sum(p.stat().st_size for p in ddc)},
              "second_copy": {"label": "Mac internal disk (a new directory of its own)", "holds": "archive/c281-sessions.tar.gz and its inventory",
                              "sha256": "a5ae236a765b0d47833903779e516aa87c483435542501a7fdd45893f4707888"},
              "runs": runs,
              "regeneration": {"starting": starting_expected(), "shell": shell_expected()}}
    text = json.dumps(record, indent=1) + "\n"
    if "/Users/" in text:
        raise SystemExit("a home-directory path would be recorded")
    (EVIDENCE / "OUTPUTS.json").write_text(text, encoding="utf-8")
    print(json.dumps({r["directory"]: [r["files"], r["bytes"]] for r in runs} | {"tracked_in_scope": record["tracked_binary_files_in_scope"]}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
