"""Independent checks of delivered parametric GLBs and sidecars (C279, TASK-013; later TASK-042).

    .venv/bin/python -B docs/engineering/stage3-first-shell-c279/checks/check_delivery.py DIR [DIR ...] \
        --node NODE --tools TOOLS_DIR --output FILE.json

Each DIR holds one ``*.glb`` with its ``*.semantic.json``. For each it runs, as C277's static gate
applied them: the independent GLB checker (``tools/verify_parametric_glb.py``, structure and normals),
the independent deviation bound (``tools/parametric_deviation_bound.py``, against the 1.0 mm target),
and the Khronos glTF validator with the Three.js loader (C277's ``checks/verify_three.mjs``, executed
unchanged with the visual-verification profile's Node 22 and the packages in TOOLS_DIR). The record
names every input's SHA-256 and each check's verdict; nothing is written beside the inputs.
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
THREE = ROOT / "docs/engineering/stage2-geometry-c277/checks/verify_three.mjs"
TARGET_MM = 1.0


def tool(name: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / "tools" / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def check_dir(directory: Path, node: Path, tools_dir: Path) -> dict:
    verify, bound = tool("verify_parametric_glb"), tool("parametric_deviation_bound")
    glbs = sorted(directory.glob("*.glb"))
    if len(glbs) != 1:
        raise SystemExit(f"{directory}: expected exactly one GLB")
    glb_path = glbs[0].resolve()
    sidecar_path = glb_path.with_name(glb_path.name[:-4] + ".semantic.json")
    glb, sidecar = glb_path.read_bytes(), sidecar_path.read_bytes()
    document, binary = verify.read_glb(glb)
    structure = verify.check(document, binary)
    normals = verify.check_normals(document, binary, json.loads(sidecar))
    deviation = bound.judge(json.loads(sidecar), glb)
    three = subprocess.run([str(node), str(THREE), str(glb_path)], cwd=tools_dir, capture_output=True, text=True)
    khronos = json.loads(three.stdout.splitlines()[0]) if three.returncode == 0 else {"failed": three.stderr[-2000:]}
    sidecar_glb = json.loads(sidecar).get("glb", {}).get("sha256")
    worst = max((v for v in _numbers(deviation, "bound_mm")), default=None)
    verdicts = {
        "structure": bool(structure.get("passed")),
        "normals": bool(normals.get("passed")),
        "deviation": bool(deviation.get("passed", worst is not None and worst <= TARGET_MM)),
        "khronos": three.returncode == 0 and not khronos.get("failed") and _khronos_clean(khronos),
        "sidecar_names_glb": sidecar_glb == sha(glb),
    }
    return {"directory": directory.name, "glb": {"file": glb_path.name, "sha256": sha(glb), "bytes": len(glb)},
            "sidecar": {"file": sidecar_path.name, "sha256": sha(sidecar), "bytes": len(sidecar)},
            "verdicts": verdicts, "passed": all(verdicts.values()),
            "verify_parametric_glb": structure, "normals": normals, "deviation_bound": deviation,
            "khronos_and_three": khronos}


def _numbers(value, key):
    if isinstance(value, dict):
        for k, v in value.items():
            if k == key and isinstance(v, (int, float)):
                yield v
            else:
                yield from _numbers(v, key)
    elif isinstance(value, list):
        for v in value:
            yield from _numbers(v, key)


def _khronos_clean(report: dict) -> bool:
    # verify_three.mjs prints the validator's counts at the top level of its line.
    return report.get("errors") == 0 and isinstance(report.get("validator_version"), str)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("directories", nargs="+", type=Path)
    parser.add_argument("--node", type=Path, required=True)
    parser.add_argument("--tools", type=Path, required=True, help="a tools/ directory with the pinned node_modules")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args(argv)
    if args.output.exists():
        parser.error("the output file must be new")
    version = subprocess.run([str(args.node), "--version"], capture_output=True, text=True).stdout.strip()
    revision = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    results = [check_dir(d, args.node, args.tools.resolve()) for d in args.directories]
    record = {"schema": "ontokin.c279.delivery-checks/1", "revision": revision, "node": version,
              "deviation_target_mm": TARGET_MM, "results": results, "passed": all(r["passed"] for r in results)}
    args.output.write_text(json.dumps(record, indent=1, default=str) + "\n", encoding="utf-8")
    for r in results:
        print(r["directory"], r["passed"], r["verdicts"])
    return 0 if record["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
