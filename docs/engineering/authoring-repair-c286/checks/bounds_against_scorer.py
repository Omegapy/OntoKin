#!/usr/bin/env python3
"""C286 TASK-005: the interface's part bounds against C284's scorer on the same delivered GLBs (REQ-004).

    TMPDIR=... .venv/bin/python -B docs/engineering/authoring-repair-c286/checks/bounds_against_scorer.py \
        NEW_DIR docs/engineering/authoring-repair-c286/evidence/BOUNDS.json

For the assembled workbench and lamp post of C284 (``routes/ontokin/starts/*-assembled.json``) it creates the
project in a new store under NEW_DIR through the concise interface, exports the accepted revision's GLB through the
service, reads each part's bounds with ``ontokin/authoring/bounds.py`` (rounded to 0.1 mm) and with C284's scorer
reader (``scorer/glb_reader.py``, unrounded), and records both with their largest difference against the
tolerance of 0.5 mm. It writes the record and exits 1 if any part differs by more, or if the two readers do not
find the same parts.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import platform
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[4]
C284 = ROOT / "docs/engineering/route-comparison-c284"
for p in (str(ROOT), str(C284 / "scorer")):
    if p not in sys.path:
        sys.path.insert(0, p)
import glb_reader  # noqa: E402
from ontokin.authoring import bounds, interface_code_sha256  # noqa: E402
from ontokin.authoring.interface import AuthoringInterface  # noqa: E402

TOLERANCE_MM = 0.5
ASSEMBLIES = ("workbench", "lamp-post")


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main(argv: list[str]) -> int:
    new_dir, output = Path(argv[1]), Path(argv[2])
    new_dir.mkdir(parents=True, exist_ok=False)
    rows, failures = [], []
    for name in ASSEMBLIES:
        start = C284 / f"routes/ontokin/starts/{name}-assembled.json"
        bundle = json.loads(start.read_text(encoding="utf-8"))
        began = time.monotonic()
        with AuthoringInterface.create_project(new_dir / name / "store", name, bundle,
                                               outputs=new_dir / name / "out") as interface:
            revision = interface.accepted()
            state, nodes = interface._bounds_nodes(revision)
            raw, handle = interface.glb_bytes(revision)
        scored = glb_reader.read(raw)["parts"]
        ours_names = sorted(n["name"] for n in nodes)
        theirs_names = sorted(p["name"] for p in scored)
        if state != "ready" or ours_names != theirs_names:
            failures.append(f"{name}: state {state}, parts {ours_names} against {theirs_names}")
        parts = []
        for part in scored:
            ours = bounds.part_bounds(nodes, part["name"])
            theirs = [round(v, 3) for v in part["bounds"][0] + part["bounds"][1]]
            difference = max(abs(a - b) for a, b in zip(ours, part["bounds"][0] + part["bounds"][1]))
            if difference > TOLERANCE_MM:
                failures.append(f"{name}: {part['name']} differs by {difference:.3f} mm")
            parts.append({"path": part["name"], "interface_mm": ours, "scorer_mm": theirs,
                          "largest_difference_mm": round(difference, 4), "within_tolerance": difference <= TOLERANCE_MM})
        rows.append({"assembly": name, "start_state": str(start.relative_to(ROOT)), "start_state_sha256": sha256(start),
                     "revision": revision, "glb_sha256": handle["sha256"], "glb_bytes": len(raw),
                     "seconds": round(time.monotonic() - began, 2), "parts": parts})
    head = subprocess.run(["git", "-C", str(ROOT), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    dirty = subprocess.run(["git", "-C", str(ROOT), "status", "--porcelain", "--", "ontokin"],
                           capture_output=True, text=True).stdout.strip()
    record = {"record": "C286 TASK-005: the interface's part bounds against C284's scorer reader (REQ-004)",
              "source_revision": head, "ontokin_tree_clean": not dirty,
              "interface_code_sha256": interface_code_sha256(),
              "bounds_reader_sha256": sha256(ROOT / "ontokin/authoring/bounds.py"),
              "scorer_reader": "docs/engineering/route-comparison-c284/scorer/glb_reader.py",
              "scorer_reader_sha256": sha256(C284 / "scorer/glb_reader.py"),
              "check_sha256": sha256(Path(__file__)),
              "python": platform.python_version(), "platform": platform.platform(),
              "unit": bounds.UNIT, "frame": bounds.FRAME, "precision_mm": bounds.PRECISION_MM,
              "tolerance_mm": TOLERANCE_MM,
              "command": "TMPDIR=... .venv/bin/python -B docs/engineering/authoring-repair-c286/checks/"
                         "bounds_against_scorer.py NEW_DIR docs/engineering/authoring-repair-c286/evidence/BOUNDS.json",
              "assemblies": rows,
              "largest_difference_mm": max(p["largest_difference_mm"] for r in rows for p in r["parts"]),
              "parts_compared": sum(len(r["parts"]) for r in rows),
              "failures": failures, "passed": not failures}
    output.write_text(json.dumps(record, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"passed": record["passed"], "parts_compared": record["parts_compared"],
                      "largest_difference_mm": record["largest_difference_mm"], "failures": failures}))
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
