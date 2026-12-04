"""Write evidence/OUTPUTS.json, the manifest of the scope's kept outputs (C282, TASK-038, REQ-039).

    .venv/bin/python -B docs/engineering/stage3-static-exterior-c282/checks/write_outputs.py --local DIR

This scope's copy of C281's ``checks/write_outputs.py``, which keeps its bytes. DIR is ``OntoKin-local/c282``
beside the clone. Every file under the listed output directories, and every log at DIR's top level, is recorded with
its path relative to DIR, its size and its SHA-256, grouped by the run that made it, with that run's command and the
code revision its evidence record names. Where a directory holds several runs, each run's revision is the suffix of
its name (``run-cd5175d7``, ``checks-1897e85a``). Nothing under DIR is tracked by Git.

- Unreal's derived-data cache (``ddc``) is a cache of the engine, not an output. It is listed by size only.
- Directories of tens of thousands of files (``SUMMARIZED``: the interface worker's runs and the routine driver's
  runs, each a workspace with reports) are recorded by their file count, their size and the SHA-256 of their full
  listing, with the files at the top of each run listed one by one.
- A directory that does not exist yet is recorded with no files. The manifest is written again after the last run.

The manifest's ``regeneration`` section holds what ``regenerate.py`` compares:

- the four prepared projects' fresh deliveries, made by this script in a temporary store, with no views (the
  enclosure's starting GLB is also compared with ENCLOSURE-ASSEMBLY.json's, which the preparation recorded);
- the judged exterior's delivery (``evidence/EXTERIOR-CHECKS.json``, ``s3-paint-red-055``) and the bindings of its
  fixed views and its highlight-line views (``evidence/VIEWS.json``, the render named ``paint``).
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
C = "docs/engineering/stage3-static-exterior-c282"
EVIDENCE = SCOPE / "evidence"
JUDGED = "s3-paint-red-055"

# directory, what, command, the evidence record whose code revision it names (or a stated revision)
RUNS = [
    ("baseline", "C281's judged shell and starting project delivered again at the base (BASELINE.json)",
     "docs/engineering/stage3-arch-correction-c281/regenerate.py --output baseline/c281-regenerate --no-views", "BASELINE.json"),
    ("probe", "the design probes and the early measurement of the exterior (EXTERIOR-DESIGN.md; EARLY-MEASURES.json)",
     f"{C}/checks/slot_probes.py and the probe scripts kept beside their outputs", "EARLY-MEASURES.json"),
    ("interface", "the interface worker's runs of PHASE-003 (the worker's records, INTERFACE-ADDITIONS.md)",
     "tools/check_authoring.py and the focused tests, run by the worker", "0ad602aa (the merge of PHASE-003)"),
    ("freeze", "tools/check_authoring.py at the freeze commit (INTERFACE-ADDITIONS.md, the freeze)",
     "tools/check_authoring.py", "50c92412 (the freeze commit)"),
    ("checks-dev", "the checks worker's development runs of TASK-017 (configurations, controls, the slot inspection)",
     f"{C}/checks/configurations.py, controls.py, slot_visibility.py, run by the worker", "49a3bc8e (the merge of TASK-017)"),
    ("swatches", "the material swatches (SWATCHES.json)", f"{C}/checks/test_swatches.py", "SWATCHES.json"),
    ("slot-probes-1", "the slot probe of the closing construction (SLOT-PROBES.json)", f"{C}/checks/slot_probes.py",
     "SLOT-PROBES.json"),
    ("enclosure-assemble-0208", "the scripted assembly of the non-car project (ENCLOSURE-ASSEMBLY.json)",
     f"{C}/checks/enclosure_source.py --assemble", "ENCLOSURE-ASSEMBLY.json"),
    ("interface-cases", "the interface cases, one run per readiness revision (INTERFACE-CASES*.json)",
     f"{C}/checks/interface_cases.py --output-dir interface-cases/run-REV", "INTERFACE-CASES.json"),
    ("readiness", "the ten configurations and the controls, one run per readiness revision (READINESS-RUN-*.json, CONTROLS-RUN-3.json)",
     f"{C}/checks/configurations.py --output-dir readiness/configurations-REV; {C}/checks/controls.py", "READINESS-RUN-3.json"),
    ("readiness-views", "the readiness views, one run per readiness revision (READINESS-VIEWS*.json)",
     f"{C}/checks/readiness_views.py --output-dir readiness-views/run-REV", "READINESS-VIEWS.json"),
    ("sessions", "the dry runs and the five judged sessions' raw records (ACCOUNT.md, SESSIONS.json)",
     f"{C}/sessions/launch_session.py; {C}/sessions/session_counts.py", "3eb0f35c (the judged sessions' revision, ACCOUNT.md)"),
    ("archive", "the archive of the sessions' raw records and its inventory (ACCOUNT.md)", "tar and the inventory",
     "the archive holds the sessions' bytes"),
    ("runs", "the parametric tests' log", "the unit tests of the parametric package", "see the log"),
    ("exercises", "the exercises' runs (EXERCISES.json)", f"{C}/checks/exercises.py", "EXERCISES.json"),
    ("judged", "every accepted revision's fresh deliveries and checks (checks-1897e85a), the controls, the slot renders, "
     "the views (views-4f65c266, the first run; views-8140bcbb, the judged), the crops and the delivered GLB of the destinations",
     f"{C}/checks/judged_checks.py; {C}/checks/controls.py; {C}/checks/slot_visibility.py; {C}/checks/judged_views.py",
     "EXTERIOR-CHECKS.json"),
    ("web", "the judged exterior in the offline web viewer, headless Chromium (DESTINATIONS.json, web)",
     "docs/engineering/stage2-geometry-c277/checks/view_material_set.mjs", "DESTINATIONS.json"),
    ("unreal", "the Unreal Engine 5.8.4 import of the judged exterior (DESTINATIONS.json, unreal)",
     f"{C}/unreal/run_import.py --out unreal/import-1", "DESTINATIONS.json"),
    ("c281-at-candidate", "C281's judged shell and starting project delivered again at the candidate by C281's unchanged "
     "regenerate.py --no-views", "docs/engineering/stage3-arch-correction-c281/regenerate.py --output c281-at-candidate --no-views",
     "deef0c5d"),
    ("regenerate", "regenerate.py in a fresh detached checkout (REGENERATE.json)", f"{C}/regenerate.py --output regenerate/regenerate-1",
     "REGENERATE.json"),
    ("checks", "the routine driver's runs at the candidate and after the fix, and the other checks' logs (CHECKS.json)",
     "tools/check_local.py --full --output-dir checks/driver-REV; tools/check_local.py --output-dir checks/driver-REV-b; "
     "the commands in CHECKS.json other_checks_at_the_candidate", "CHECKS.json"),
    ("review", "the independent reviewer's rebuild and reruns (evidence/review/REVIEW.md)",
     "the reviewer's own scripts and the scope's checks, as REVIEW.md lists them", "ee2e32b3 (the inspected commit)"),
]
SUMMARIZED = {"interface", "checks", "review"}


def sha(data: bytes) -> str:
    h = hashlib.sha256()
    h.update(data)
    return h.hexdigest()


def file_sha(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def listing(paths, base: Path) -> list:
    return [{"path": str(p.relative_to(base)), "bytes": p.stat().st_size, "sha256": file_sha(p)}
            for p in sorted(paths) if p.is_file() and not p.is_symlink()]


def revision_of(record: str) -> str:
    path = EVIDENCE / record
    if not record.endswith(".json") or not path.exists():
        return record
    data = json.loads(path.read_text(encoding="utf-8"))
    found = (data.get("code_revision") or data.get("checkout_revision") or data.get("base_revision")
             or (data.get("routine_driver") or {}).get("revision"))
    if found:
        return f"{found} (from evidence/{record})"
    added = subprocess.run(["git", "log", "--diff-filter=A", "--format=%h", "-1", "--", str(path)], cwd=ROOT,
                           capture_output=True, text=True).stdout.strip()
    return f"the record names no run revision; it was committed in {added}" if added else f"see evidence/{record}"


def prepared_expected() -> dict:
    spec = importlib.util.spec_from_file_location("c282_regenerate", SCOPE / "regenerate.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    out = {}
    with tempfile.TemporaryDirectory(prefix="c282-outputs-") as tmp:
        for name in module.PROJECTS:
            if name not in module.WITH_VIEWS:
                out[name] = module.regenerate(name, Path(tmp), None)
    assembly = json.loads((EVIDENCE / "ENCLOSURE-ASSEMBLY.json").read_text(encoding="utf-8"))["deliveries"]["starting"]
    out["enclosure"]["equal_to_enclosure_assembly_record"] = (
        out["enclosure"]["revision"] == assembly["revision"]
        and out["enclosure"]["glb"] == assembly["glb_sha256"].split(":")[-1])
    return out


def judged_expected() -> dict:
    checks = json.loads((EVIDENCE / "EXTERIOR-CHECKS.json").read_text(encoding="utf-8"))
    views = json.loads((EVIDENCE / "VIEWS.json").read_text(encoding="utf-8"))["renders"]["paint"]
    revision = checks["revisions"][JUDGED]
    delivered = revision["delivery"]
    return {"revision": revision["revision"], "glb": delivered["glb_sha256"], "semantic": delivered["sidecar_sha256"],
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
        print(folder, run["files"], run["bytes"], flush=True)
    logs = listing(base.glob("*.log"), base)
    runs.append({"directory": ".", "what": "the logs at the top level", "command": "shell redirection of each run",
                 "code_revision": "as each run", "files": len(logs), "bytes": sum(f["bytes"] for f in logs), "entries": logs})
    listed_dirs = {r[0] for r in RUNS} | {"ddc"}
    unlisted = sorted(p.name for p in base.iterdir() if p.is_dir() and p.name not in listed_dirs)
    ddc = [p for p in (base / "ddc").rglob("*") if p.is_file()] if (base / "ddc").exists() else []
    tracked = subprocess.run(["git", "ls-files", "*.glb", "*.png", "*.jpg", "*.uasset", "*.umap", "*.sqlite3", "*.tar.gz"],
                             cwd=ROOT, capture_output=True, text=True).stdout.split()
    archive = json.loads((base / "archive/INVENTORY.json").read_text(encoding="utf-8")) if (base / "archive/INVENTORY.json").exists() else {}
    record = {"schema": "ontokin.c282.outputs/1", "written_at_code_revision": head,
              "location": "OntoKin-local/c282 beside the clone; nothing listed here is tracked by Git",
              "tracked_binary_files_in_scope": [t for t in tracked if t.startswith(C)
                                                or t.startswith(("examples/authoring/static-exterior", "examples/authoring/exterior-material-set",
                                                                 "examples/authoring/instrument-enclosure"))],
              "unlisted_directories": unlisted,
              "unlisted_cache": {"directory": "ddc", "what": "Unreal's derived-data cache of the import run", "files": len(ddc),
                                 "bytes": sum(p.stat().st_size for p in ddc)},
              "archive": {"file": "archive/c282-sessions.tar.gz",
                          "sha256": file_sha(base / "archive/c282-sessions.tar.gz") if (base / "archive/c282-sessions.tar.gz").exists() else None,
                          "inventory_files": len(archive.get("files", [])),
                          "recorded_sha256": json.loads((EVIDENCE / "SESSIONS.json").read_text(encoding="utf-8"))["archive"].get("sha256")},
              "second_copy": {"label": "Mac internal disk (a new directory of its own; ACCOUNT.md)",
                              "holds": "archive/c282-sessions.tar.gz and its inventory, with the same SHA-256"},
              "runs": runs,
              "regeneration": {**prepared_expected(), "judged": judged_expected()}}
    text = json.dumps(record, indent=1) + "\n"
    if "/Users/" in text:
        raise SystemExit("a home-directory path would be recorded")
    (EVIDENCE / "OUTPUTS.json").write_text(text, encoding="utf-8")
    print(json.dumps({"tracked_in_scope": record["tracked_binary_files_in_scope"], "unlisted": unlisted,
                      "archive": record["archive"],
                      "enclosure_equal": record["regeneration"]["enclosure"]["equal_to_enclosure_assembly_record"]}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
