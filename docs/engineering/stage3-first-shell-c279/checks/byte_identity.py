"""The delivered bytes of the existing parametric sources, built in one checkout (C279, TASK-023, REQ-012).

    .venv/bin/python -B docs/engineering/stage3-first-shell-c279/checks/byte_identity.py --checkout DIR --output FILE
    .venv/bin/python -B docs/engineering/stage3-first-shell-c279/checks/byte_identity.py --compare BASE.json CANDIDATE.json

Run once in a checkout of the base revision and once in the candidate (each with its own interpreter, from
that checkout's root). It compiles every existing parametric example under examples/authoring/ (the
bundles that name parametric-0.1 and exist at the base) with the checkout's product and builds its GLB and
sidecar, recording their SHA-256. ``--compare`` lists, for each example, whether both are byte-identical.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys

EXAMPLES = ("curved-panel", "design-targets", "instrument-housing", "material-set", "static-assembly", "wheel-tire")


def build(checkout: Path) -> dict:
    sys.path.insert(0, str(checkout))
    from ontokin.bundle import load_bundle
    from ontokin import program_runtime
    from ontokin.parametric.delivery import build_glb, build_sidecar
    out = {}
    for name in EXAMPLES:
        program = load_bundle(json.loads((checkout / "examples/authoring" / name / "bundle.json").read_text(encoding="utf-8")))
        compiler = program_runtime.compile_program(program, profile="parametric-0.1")
        glb, _ = build_glb(compiler, program_revision=program.program_revision, entry_sha256=program.entry.revision)
        sidecar = build_sidecar(compiler, program_revision=program.program_revision, glb_sha256=hashlib.sha256(glb).hexdigest())
        out[name] = {"program_revision": program.program_revision, "glb_sha256": hashlib.sha256(glb).hexdigest(),
                     "glb_bytes": len(glb), "sidecar_sha256": hashlib.sha256(sidecar).hexdigest(),
                     "sidecar_contract": json.loads(sidecar)["contract"]}
    revision = subprocess.run(["git", "rev-parse", "HEAD"], cwd=checkout, capture_output=True, text=True).stdout.strip()
    dirty = subprocess.run(["git", "status", "--porcelain", "--", "ontokin"], cwd=checkout, capture_output=True,
                           text=True).stdout.strip()
    return {"revision": revision, "product_tree_clean": dirty == "", "examples": out}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--checkout", type=Path)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--compare", nargs=2, type=Path)
    args = parser.parse_args(argv)
    if args.compare:
        base, candidate = (json.loads(p.read_text(encoding="utf-8")) for p in args.compare)
        rows = {name: {"glb_identical": base["examples"][name]["glb_sha256"] == candidate["examples"][name]["glb_sha256"],
                       "sidecar_identical": base["examples"][name]["sidecar_sha256"] == candidate["examples"][name]["sidecar_sha256"]}
                for name in EXAMPLES}
        print(json.dumps({"base": base["revision"], "candidate": candidate["revision"], "examples": rows,
                          "all_identical": all(all(r.values()) for r in rows.values())}, indent=1))
        return 0 if all(all(r.values()) for r in rows.values()) else 1
    record = build(args.checkout.resolve())
    args.output.write_text(json.dumps(record, indent=1) + "\n", encoding="utf-8")
    print(json.dumps({k: v["glb_sha256"][:12] for k, v in record["examples"].items()}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
