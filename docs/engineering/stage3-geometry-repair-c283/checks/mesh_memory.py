"""Row RS's mesh memory of the construction's partial revisions, measured again from a readiness run's kept outputs
(C283, TASK-022; REQ-025; the readiness review's finding M2 and the owner's decision of 2026-12-05).

    TMPDIR="$(cd "$TMPDIR" && pwd -P)/" .venv/bin/python -B docs/engineering/stage3-geometry-repair-c283/checks/mesh_memory.py \
        --run-dir NEW_DIR --sequence docs/engineering/stage3-geometry-repair-c283/evidence/READINESS-SEQUENCE.json \
        --record docs/engineering/stage3-geometry-repair-c283/evidence/READINESS-MESH-MEMORY.json

The scripted sequence's RS row ran ``configurations.resources`` on every revision, and its ``within_limits`` includes
the mesh memory, but the rows of the partial revisions kept only the other values. For each partial revision this
script reads the kept bundle (``NEW_DIR/bundles/build-NN-<part>.json``) and the kept delivery
(``NEW_DIR/construction/NN-<part>/delivery.glb``), checks that the delivery is the GLB that the record judged, and runs
``configurations.resources`` on them again. It writes each revision's tessellation units, triangles, mesh memory and GLB
size beside their limits, and the configurations' values as the record gives them. It changes nothing else.
"""
from __future__ import annotations

import argparse
import concurrent.futures
import hashlib
import json
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
for path in (str(ROOT), str(HERE)):
    if path not in sys.path:
        sys.path.insert(0, path)

KEYS = ("tessellation_units", "units_limit", "triangles_scene", "triangles_scene_limit", "largest_geometry",
        "largest_geometry_triangles", "triangles_per_geometry_limit", "mesh_memory_bytes", "memory_limit", "glb_bytes",
        "glb_limit", "within_limits")


def measure(index: int, part: str, run_dir: str) -> dict:
    import configurations
    run = Path(run_dir)
    bundle = json.loads((run / "bundles" / f"build-{index:02d}-{part}.json").read_text(encoding="utf-8"))
    glb = (run / "construction" / f"{index:02d}-{part}" / "delivery.glb").read_bytes()
    out = configurations.resources(bundle, glb)
    return {"glb_sha256": hashlib.sha256(glb).hexdigest(), **{k: out[k] for k in KEYS}}


def main(argv=None) -> int:
    import readiness_sequence as R
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--run-dir", type=Path, required=True)
    parser.add_argument("--sequence", type=Path, required=True)
    parser.add_argument("--record", type=Path, required=True)
    parser.add_argument("--workers", type=int, default=6)
    args = parser.parse_args(argv)
    seq = json.loads(args.sequence.read_text(encoding="utf-8"))
    with concurrent.futures.ProcessPoolExecutor(max_workers=max(1, min(args.workers, 6))) as pool:
        futures = {part: pool.submit(measure, i, part, str(args.run_dir.resolve())) for i, part in enumerate(R.CONSTRUCTION)}
        partial = {part: f.result() for part, f in futures.items()}
    for part, m in partial.items():
        judged = seq["construction"][part]["glb_sha256"]
        m["is_the_judged_glb"] = R.bare(judged) == m["glb_sha256"]
    configurations = {name: {k: c["rows"]["RS"].get(k) for k in ("tessellation_units", "triangles_scene",
                                                                   "largest_geometry_triangles", "mesh_memory_bytes",
                                                                   "memory_limit", "glb_bytes", "within_limits")}
                      for name, c in seq["configurations"].items()}
    rows = list(partial.values()) + list(configurations.values())
    record = {"schema": "ontokin.c283.readiness-mesh-memory/1", "task": "TASK-022", "requirement": ["REQ-025"],
              "code_revision": subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True,
                                              text=True).stdout.strip(),
              "sequence_record_sha256": hashlib.sha256(args.sequence.read_bytes()).hexdigest(),
              "run": "readiness run 2 (NEW_DIR outside Git: OntoKin-local/c283/readiness-2/)",
              "construction": partial, "configurations": configurations,
              "largest_mesh_memory_bytes": max(r["mesh_memory_bytes"] for r in rows if r.get("mesh_memory_bytes") is not None),
              "every_partial_is_the_judged_glb": all(m["is_the_judged_glb"] for m in partial.values()),
              "every_revision_within_limits": all(r["within_limits"] for r in rows),
              "every_revision_has_its_memory": all(r.get("mesh_memory_bytes") is not None for r in rows)}
    record["passed"] = (record["every_partial_is_the_judged_glb"] and record["every_revision_within_limits"]
                        and record["every_revision_has_its_memory"])
    text = json.dumps(record, indent=1) + "\n"
    if "/Users/" in text or "/Volumes/" in text or "/private/" in text:
        raise SystemExit("a machine path would be recorded")
    args.record.write_text(text, encoding="utf-8")
    print(json.dumps({p: (m["mesh_memory_bytes"], m["is_the_judged_glb"]) for p, m in partial.items()}, indent=1))
    print(json.dumps({k: record[k] for k in ("largest_mesh_memory_bytes", "passed")}))
    return 0 if record["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
