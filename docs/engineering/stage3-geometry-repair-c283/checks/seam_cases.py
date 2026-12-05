"""Evidence of the seam repair (C283, TASK-010 and TASK-011; REQ-012, REQ-031).

    TMPDIR="$(cd "$TMPDIR" && pwd -P)/" .venv/bin/python -B docs/engineering/stage3-geometry-repair-c283/checks/seam_cases.py \
        --work NEW_DIR --output docs/engineering/stage3-geometry-repair-c283/evidence/SEAM-CASES.json

1. Every cyclic order of the regression case's closed profile (``tests/test_parametric_seam_opening.py``): its
   acceptance, the largest distance between its delivered surface and the reference order's, the distance of each of
   the opening's four curves, and the independent GLB checker's result with the sidecar.
2. C282's enclosure, unchanged but for its case profile written from ``front-low`` (the opening's first knot),
   assembled through the public interface in a new store under NEW_DIR by C282's own scripted assembly
   (``docs/engineering/stage3-static-exterior-c282/checks/enclosure_source.py``, which keeps its bytes): the
   instantiations, the width edit and the replacement, each revision's GLB checked by ``tools/verify_parametric_glb.py``
   with its sidecar. At planning this placement failed with ``OKA-E-INTERNAL``.
"""
from __future__ import annotations

import argparse
import importlib.util
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[4]
sys.path[:0] = [str(ROOT), str(ROOT / "tests")]


def load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--work", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args(argv)
    cases = load("test_parametric_seam_opening", ROOT / "tests/test_parametric_seam_opening.py")
    orders = cases.compare_orders()
    tolerance = orders["tolerance_m"]
    orders_passed = all(
        e["accepted"] == e["admitted_by_rule"] and e.get("code") != "INTERNAL"
        and (not e["accepted"] or e["checker_passed"])
        and ("compared_with" not in e or (e["largest_surface_distance_m"] <= tolerance
                                          and all(d <= tolerance for d in e["opening_curve_distance_m"].values())))
        for e in orders["orders"])
    enclosure = load("c282_enclosure_source", ROOT / "docs/engineering/stage3-static-exterior-c282/checks/enclosure_source.py")
    names = [k[0] for k in enclosure.KNOTS]
    start = names.index("front-low")
    enclosure.KNOTS = enclosure.KNOTS[start:] + enclosure.KNOTS[:start]
    written_from = enclosure.KNOTS[0][0]
    try:
        assembly = enclosure.assemble(args.work / "enclosure-front-low")
        assembly.pop("bundle_sha256", None)          # C282's prepared bundle, not this variant
        assembly["schema"] = "ontokin.c283.seam-enclosure-assembly/1"
        assembly["task"] = "TASK-010"
        assembly["requirement"] = ["REQ-012"]
    except Exception as error:                       # the defect: recorded, not raised
        assembly = {"passed": False, "error": repr(error)[:2000]}
    record = {"schema": "ontokin.c283.seam-cases/1", "task": ["TASK-010", "TASK-011"], "requirement": ["REQ-012", "REQ-031"],
              "code_revision": subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True,
                                              text=True).stdout.strip(),
              "command": "TMPDIR=... .venv/bin/python -B docs/engineering/stage3-geometry-repair-c283/checks/seam_cases.py "
                         "--work NEW_DIR --output docs/engineering/stage3-geometry-repair-c283/evidence/SEAM-CASES.json",
              "regression_case": orders | {"passed": orders_passed},
              "c282_enclosure_written_from": written_from,
              "c282_enclosure_knot_order": [k[0] for k in enclosure.KNOTS],
              "c282_enclosure_front_low": assembly,
              "passed": orders_passed and assembly.get("passed") is True}
    text = json.dumps(record, indent=1, ensure_ascii=False) + "\n"
    if "/Users/" in text or "/Volumes/" in text:
        raise SystemExit("a machine path would be recorded")
    args.output.write_text(text, encoding="utf-8")
    print(json.dumps({"regression_case_passed": orders_passed, "orders": [
        {k: e.get(k) for k in ("first_knot_written", "accepted", "code", "largest_surface_distance_m", "checker_passed")}
        for e in orders["orders"]], "enclosure_front_low_passed": assembly.get("passed"),
        "enclosure_error": assembly.get("error")}, indent=1))
    return 0 if record["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
