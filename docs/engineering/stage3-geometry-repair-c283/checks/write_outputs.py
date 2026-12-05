"""Write evidence/OUTPUTS.json, the manifest of the scope's kept outputs (C283, TASK-037, REQ-033).

    .venv/bin/python -B docs/engineering/stage3-geometry-repair-c283/checks/write_outputs.py --local DIR

This scope's adaptation of C282's ``checks/write_outputs.py``, which keeps its bytes; the runs, the prepared projects
and the judged revision differ. DIR is ``OntoKin-local/c283`` beside the clone. Every file under the listed output
directories, and every log and record at DIR's top level, is recorded with its path relative to DIR, its size and its
SHA-256, grouped by the run that made it, with that run's command and the code revision its evidence record names.
Nothing under DIR is tracked by Git.

- Unreal's derived-data cache (``ddc``), if present, is a cache of the engine, not an output. It is listed by size only.
- Directories of tens of thousands of files (``SUMMARIZED``) are recorded by their file count, their size and the
  SHA-256 of their full listing, with the files at the top of each run listed one by one.
- A development run whose script was a scratch file and is not kept says so in its command; its outputs are listed
  all the same. No evidence record rests on such a run alone.
- A directory that does not exist yet is recorded with no files. A directory of DIR that no run names is reported in
  ``unlisted_directories``. The manifest is written again after the last run.

The manifest's ``regeneration`` section holds what ``regenerate.py`` compares:

- the three prepared projects' fresh deliveries, made by this script in a temporary store, with no views (the fine
  enclosure's revision is also compared with ENCLOSURE-ASSEMBLY.json's starting revision);
- the judged exterior's delivery (``evidence/RESULT-CHECKS.json``, the revision named ``paint`` in
  ``evidence/REVISIONS.json``) and the bindings of its fixed views and its highlight-line views (``evidence/VIEWS.json``,
  the render named ``paint``).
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
C = "docs/engineering/stage3-geometry-repair-c283"
C282 = "docs/engineering/stage3-static-exterior-c282"
EVIDENCE = SCOPE / "evidence"
SCRATCH = "a development script kept only as a scratch file (not committed)"

# directory, what, command, the evidence record whose code revision it names (or a stated revision)
RUNS = [
    ("baseline-regenerate", "C282's judged revision and prepared projects delivered again at the base (BASELINE.json)",
     f"{C282}/regenerate.py --output baseline-regenerate --no-views", "BASELINE.json"),
    ("seam-regenerate-c282", "C282's regenerate.py --no-views run again after the product repair (SEAM-REPAIR.md)",
     f"{C282}/regenerate.py --output seam-regenerate-c282 --no-views", "SEAM-CASES.json"),
    ("seam-cases", "the cases of the product repair (SEAM-CASES.json)", f"{C}/checks/seam_cases.py", "SEAM-CASES.json"),
    ("probe", "the design probes of the closing construction (CLOSING-REPAIR.md)",
     f"{SCRATCH}: export of each probe bundle through the concise interface; {C}/checks/closing_views.py", "CLOSING-PROBES.json"),
    ("closing-probes", "the closing probes and their views (CLOSING-PROBES.json)",
     f"{C}/checks/closing_probes.py; {C}/checks/closing_views.py", "CLOSING-PROBES.json"),
    ("c282-judged-views", "C282's judged GLB rendered as a candidate under the closing views (CLOSING-REPAIR.md)",
     f"{C}/checks/closing_views.py --set c282-judged", "CLOSING-PROBES.json"),
    ("qualify-occlusion", "the qualification of the visual check's measure (CLOSING-REPAIR.md)",
     f"{C}/checks/closing_views.py", "CLOSING-REQUALIFY-TWOSIDED.json"),
    ("requalify-twosided", "the qualification measured again under the two-sided contrast (CLOSING-REQUALIFY-TWOSIDED.json)",
     f"{C}/checks/closing_views.py --measure-only", "CLOSING-REQUALIFY-TWOSIDED.json"),
    ("enclosure-try1", "a first scripted assembly of the fine enclosure, before the action format was corrected",
     f"{C}/checks/enclosure_source.py --assemble", "the record names no run; superseded by enclosure-assembly"),
    ("enclosure-try2", "a second scripted assembly of the fine enclosure, before the record was written",
     f"{C}/checks/enclosure_source.py --assemble", "the record names no run; superseded by enclosure-assembly"),
    ("enclosure-assembly", "the scripted assembly of the non-car project (ENCLOSURE-ASSEMBLY.json)",
     f"{C}/checks/enclosure_source.py --assemble", "ENCLOSURE-ASSEMBLY.json"),
    ("enclosure-readiness-1", "the scripted assembly of the non-car project at readiness run 1 (ENCLOSURE-ASSEMBLY.json)",
     f"{C}/checks/enclosure_source.py --assemble", "ENCLOSURE-ASSEMBLY.json"),
    ("smoke-seq-1", "a smoke run of the scripted sequence's pieces before readiness",
     f"{SCRATCH}, calling {C}/checks/readiness_sequence.py's functions", "development; no record"),
    ("diag-b2", "a diagnosis of rows LP and B2 at two partial revisions of the smoke run",
     f"{SCRATCH}, calling {C}/checks/readiness_sequence.py's functions", "development; no record"),
    ("verify-fix-2", "a check of three fixes of the sequence on the smoke run's bundles",
     f"{SCRATCH}, calling {C}/checks/readiness_sequence.py's functions", "development; no record"),
    ("result-checks-test-1", "a test of checks/result_checks.py on a synthetic session, before the sessions",
     f"{C}/checks/result_checks.py through {SCRATCH}", "development; no record"),
    ("readiness-1", "readiness run 1, stopped (READINESS.md)",
     f"{C}/checks/readiness_sequence.py --output-dir readiness-1", "1bda6f03 (READINESS.md, run 1)"),
    ("readiness-2", "readiness run 2 and its re-measured views (READINESS-SEQUENCE.json, READINESS-MESH-MEMORY.json)",
     f"{C}/checks/readiness_sequence.py --output-dir readiness-2; --from-raw --remeasure-views; {C}/checks/mesh_memory.py",
     "READINESS-SEQUENCE.json"),
    ("readiness-views", "the readiness views (READINESS-VIEWS.json)", f"{C}/checks/readiness_views.py", "READINESS-VIEWS.json"),
    ("controls-1", "the controls of the decisive rows at readiness (CONTROLS-READINESS.json)",
     f"{C}/checks/controls.py --output-dir controls-1 --set ex3", "CONTROLS-READINESS.json"),
    ("readiness-review", "the independent readiness reviewer's reruns (evidence/readiness-review/)",
     "the reviewer's own scripts and the scope's checks, as REVIEW.md and REVIEW-2.md list them",
     "a14fc9b7 and 5392177a (the inspected commits)"),
    ("dry-runs", "the two dry runs of the launcher before the sessions (MODEL-SESSIONS.md)",
     f"{C}/sessions/launch_session.py --dry-run", "f2209a01"),
    ("sessions", "the five judged sessions' raw records (ACCOUNT.md, SESSIONS.json)",
     f"{C}/sessions/launch_session.py; {C}/sessions/verify_session.py; {C}/sessions/write_sessions.py",
     "97741598 (the freeze, ACCOUNT.md)"),
    ("archive", "the archive of the sessions' raw records and its inventory (ACCOUNT.md)", "tar and the inventory",
     "the archive holds the sessions' bytes"),
    ("result-1", "the result checks' first run at the freeze's scripts (RESULT-CHECKS-RUN-1.json)",
     f"{C}/checks/result_checks.py --output-dir result-1", "RESULT-CHECKS-RUN-1.json"),
    ("result-2", "every accepted revision delivered fresh and judged by every applicable row, after the owner's "
     "decision on the judge's two defects (RESULT-CHECKS.json)",
     f"{C}/checks/result_checks.py --output-dir result-2", "RESULT-CHECKS.json"),
    ("controls-judged", "the controls of the decisive rows at the judged revision (CONTROLS.json)",
     f"{C}/checks/controls.py --bundle", "CONTROLS.json"),
    ("views-judged", "the judged views and each exercise's pair under one framing (VIEWS.json)",
     f"{C}/checks/judged_views.py", "VIEWS.json"),
    ("closing-judged", "the closing-end views at the accepted revisions (CLOSING-VIEWS-JUDGED.json)",
     f"{C}/checks/closing_views.py", "CLOSING-VIEWS-JUDGED.json"),
    ("destinations", "the judged exterior in Blender 5.2.5, the offline web viewer and Unreal Engine 5.8.4 (DESTINATIONS.json)",
     f"{C}/checks/blender_reading.py; {C}/checks/web_reading.mjs; {C}/unreal/run_import.py; {C}/checks/write_destinations.py",
     "DESTINATIONS.json"),
    ("unreal", "the one import of the judged exterior into Unreal Engine 5.8.4 through C278's route (DESTINATIONS.json)",
     f"{C}/unreal/run_import.py --output unreal/import-1", "DESTINATIONS.json"),
    ("c282-at-candidate", "C282's judged revision and prepared projects delivered again at the candidate (PRESERVATION.json)",
     f"{C282}/regenerate.py --output c282-at-candidate --no-views", "PRESERVATION.json"),
    ("regenerate", "regenerate.py in a fresh detached checkout (REGENERATE.json)", f"{C}/regenerate.py --output regenerate/regenerate-1",
     "REGENERATE.json"),
    ("checks", "the routine driver's run at the candidate and the other checks' logs (CHECKS.json)",
     "tools/check_local.py --full --output-dir checks/driver-REV; the commands in CHECKS.json", "CHECKS.json"),
    ("review", "the independent reviewer's rebuild and reruns of the result (evidence/review/REVIEW.md)",
     "the reviewer's own scripts and the scope's checks, as REVIEW.md lists them", "see evidence/review/REVIEW.md"),
]
SUMMARIZED = {"checks", "review", "readiness-2", "result-1", "result-2", "readiness-review", "closing-probes"}
TEMPORARY = {"tmp6wtpnqf4": "a temporary project (a store and its outputs) that a probe of the closing construction "
                            "left on 2026-12-05 at about 05:36Z; nothing reads it"}


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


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
    found = (data.get("code_revision") or data.get("written_at_code_revision") or data.get("checkout_revision")
             or data.get("base_revision") or (data.get("routine_driver") or {}).get("revision"))
    if found:
        return f"{found} (from evidence/{record})"
    added = subprocess.run(["git", "log", "--diff-filter=A", "--format=%h", "-1", "--", str(path)], cwd=ROOT,
                           capture_output=True, text=True).stdout.strip()
    return f"the record names no run revision; it was committed in {added}" if added else f"see evidence/{record}"


def prepared_expected() -> dict:
    spec = importlib.util.spec_from_file_location("c283_regenerate", SCOPE / "regenerate.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    out = {}
    with tempfile.TemporaryDirectory(prefix="c283-outputs-") as tmp:
        for name in module.PROJECTS:
            if name not in module.WITH_VIEWS:
                out[name] = module.regenerate(name, Path(tmp), None)
    starting = json.loads((EVIDENCE / "ENCLOSURE-ASSEMBLY.json").read_text(encoding="utf-8"))["revisions"]["starting"]
    out["instrument-enclosure-fine"]["equal_to_enclosure_assembly_record"] = (
        out["instrument-enclosure-fine"]["revision"].split(":")[-1] == starting.split(":")[-1])
    return out


def judged_expected(local: Path) -> dict:
    checks = json.loads((EVIDENCE / "RESULT-CHECKS.json").read_text(encoding="utf-8"))
    revisions = json.loads((EVIDENCE / "REVISIONS.json").read_text(encoding="utf-8"))
    views = json.loads((EVIDENCE / "VIEWS.json").read_text(encoding="utf-8"))["renders"]["paint"]
    revision = revisions["paint"]
    entry = checks["revisions"][revision]
    glb = entry["judged"]["glb_sha256"]
    label = next(p for p in (local / "result-2" / "configurations").iterdir()
                 if (p / "exterior.glb").exists() and file_sha(p / "exterior.glb") == glb.split(":")[-1])
    sidecar = file_sha(label / "exterior.semantic.json")
    return {"revision": revision, "glb": glb, "semantic": sidecar,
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
    top = listing([p for p in base.iterdir() if p.is_file()], base)
    runs.append({"directory": ".", "what": "the logs and records at the top level", "command": "shell redirection of each run",
                 "code_revision": "as each run", "files": len(top), "bytes": sum(f["bytes"] for f in top), "entries": top})
    temporary = []
    for name, what in TEMPORARY.items():
        if (base / name).exists():
            listed = listing((base / name).rglob("*"), base)
            temporary.append({"directory": name, "what": what, "files": len(listed),
                              "bytes": sum(f["bytes"] for f in listed), "entries": listed})
    listed_dirs = {r[0] for r in RUNS} | {"ddc"} | set(TEMPORARY)
    unlisted = sorted(p.name for p in base.iterdir() if p.is_dir() and p.name not in listed_dirs)
    ddc = [p for p in (base / "ddc").rglob("*") if p.is_file()] if (base / "ddc").exists() else []
    tracked = subprocess.run(["git", "ls-files", "*.glb", "*.png", "*.jpg", "*.uasset", "*.umap", "*.sqlite3", "*.tar.gz"],
                             cwd=ROOT, capture_output=True, text=True).stdout.split()
    sessions = json.loads((EVIDENCE / "SESSIONS.json").read_text(encoding="utf-8"))["archive"]
    tar = base / "archive" / sessions["name"]
    record = {"schema": "ontokin.c283.outputs/1", "written_at_code_revision": head,
              "location": "OntoKin-local/c283 beside the clone; nothing listed here is tracked by Git",
              "tracked_binary_files_in_scope": [t for t in tracked if t.startswith(C) or t.startswith(
                  ("examples/authoring/closed-exterior", "examples/authoring/instrument-enclosure-fine"))],
              "unlisted_directories": unlisted,
              "temporary_directories": temporary,
              "unlisted_cache": {"directory": "ddc", "what": "Unreal's derived-data cache of the import run", "files": len(ddc),
                                 "bytes": sum(p.stat().st_size for p in ddc)},
              "archive": {"file": f"archive/{sessions['name']}", "sha256": file_sha(tar) if tar.exists() else None,
                          "recorded_sha256": sessions["sha256"], "inventory_files": sessions["files"]},
              "second_copy": {"label": "Mac internal disk (a new directory of its own; ACCOUNT.md)",
                              "holds": f"archive/{sessions['name']} and its inventory, with the same SHA-256"},
              "runs": runs,
              "regeneration": {**prepared_expected(), "judged": judged_expected(base)}}
    text = json.dumps(record, indent=1) + "\n"
    if "/Users/" in text or "/Volumes/" in text:
        raise SystemExit("a machine path would be recorded")
    (EVIDENCE / "OUTPUTS.json").write_text(text, encoding="utf-8")
    print(json.dumps({"tracked_in_scope": record["tracked_binary_files_in_scope"], "unlisted": unlisted,
                      "archive_equal": record["archive"]["sha256"] == record["archive"]["recorded_sha256"],
                      "enclosure_equal": record["regeneration"]["instrument-enclosure-fine"]["equal_to_enclosure_assembly_record"]}))
    return 0 if not unlisted and record["archive"]["sha256"] == record["archive"]["recorded_sha256"] else 1


if __name__ == "__main__":
    sys.exit(main())
