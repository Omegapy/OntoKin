"""The controls of the rows O1, O2, G1 and G2 and C279's judged shell under them (C280, TASK-012).

    .venv/bin/python -I -B docs/engineering/stage3-shell-correction-c280/checks/check_controls.py \
        --c279-sidecar FILE --work DIR --output evidence/CHECK-CONTROLS.json

It runs ``tools/parametric_shape_check.py`` (which imports nothing of ``ontokin``) on the controls of
``tests/parametric_check_controls.py`` and on C279's judged sidecar, read from C279's kept delivery after
its SHA-256 is compared with the delivery that TASK-007 made at the base revision (BASELINE.json). The full
results go to WORK, outside Git; the record keeps each row's verdict and its figures. It also compares
C279's diagnostic ``checks/view_measures.py`` with the base revision: it must be unchanged, and it is
not run here.
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(ROOT / "tests"))
import parametric_check_controls as controls  # noqa: E402  (pure data)

BASE = "423be7ac514e93895dd998da3a613ba107432b7e"
C279_SECTIONS = ("windshield-low", "bumper", "nose", "tail", "rear-bumper")


def tool():
    spec = importlib.util.spec_from_file_location("parametric_shape_check", ROOT / "tools/parametric_shape_check.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def compact(row):
    keep = ("row", "name", "passed", "smallest_ratio", "largest_angle_deg", "at", "by_segment", "largest_departure_m",
            "half_gap_m", "reason", "sections_not_covered_once", "columns_not_monotone", "outward_signs",
            "zero_outward_components", "undefined_normals", "measured_min", "measured_max", "departure")
    out = {k: row[k] for k in keep if k in row}
    if "failures" in row:
        out["failures"] = [{k: f[k] for k in ("knot", "axis", "section", "span", "ratio", "reason") if k in f}
                           for f in row["failures"]]
    return out


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--c279-sidecar", type=Path, required=True)
    parser.add_argument("--work", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args(argv)
    shape = tool()
    args.work.mkdir(parents=True, exist_ok=True)
    record = {"schema": "ontokin.c280.check-controls/1",
              "checker": "tools/parametric_shape_check.py",
              "checker_sha256": hashlib.sha256((ROOT / "tools/parametric_shape_check.py").read_bytes()).hexdigest(),
              "controls_module": "tests/parametric_check_controls.py",
              "controls": {}, "all_as_declared": True}
    for name, (build, must_pass, must_fail) in controls.CONTROLS.items():
        result = shape.check(*build())
        (args.work / f"control-{name.replace(' ', '-')}.json").write_text(json.dumps(result, indent=1) + "\n")
        verdicts = {}
        for r in result["rows"]:
            verdicts[r["row"]] = verdicts.get(r["row"], True) and r["passed"]
        as_declared = all(verdicts.get(row) is True for row in must_pass) and \
            all(verdicts.get(row) is False for row in must_fail)
        record["all_as_declared"] &= as_declared
        record["controls"][name] = {"must_pass": list(must_pass), "must_fail": list(must_fail), "verdicts": verdicts,
                                    "as_declared": as_declared,
                                    "rows": [compact(r) for r in result["rows"] if r["row"] in ("O1", "O2", "G1", "G2", "SI", "E2")],
                                    "exclusions": result.get("exclusions", [])}
    baseline = json.loads((HERE.parent / "evidence/BASELINE.json").read_text(encoding="utf-8"))
    expected = baseline["judged_shell"]["sidecar_sha256"]
    raw = args.c279_sidecar.read_bytes()
    measured = hashlib.sha256(raw).hexdigest()
    declaration = HERE / "declarations/c279-shell.json"
    result = shape.check(json.loads(raw), json.loads(declaration.read_text(encoding="utf-8")))
    (args.work / "c279-shell.json").write_text(json.dumps(result, indent=1) + "\n")
    failed_sections = sorted({f["section"] for r in result["rows"] if r["row"] == "O1" for f in r.get("failures", [])
                              if f.get("section")})
    g2 = [r for r in result["rows"] if r["row"] == "G2"]
    c279_as_declared = measured == expected and set(C279_SECTIONS) <= set(failed_sections) and len(g2) == 2 \
        and not any(r["passed"] for r in g2)
    record["all_as_declared"] &= c279_as_declared
    record["c279_judged_shell"] = {
        "sidecar_sha256": measured, "same_as_task_007_delivery": measured == expected,
        "declaration": "docs/engineering/stage3-shell-correction-c280/checks/declarations/c279-shell.json",
        "must_fail": ["O1 at the five sections " + ", ".join(C279_SECTIONS), "G2 at both ends"],
        "o1_failing_sections": failed_sections,
        "five_sections_named": all(s in failed_sections for s in C279_SECTIONS),
        "o1_failing_sections_beyond_the_five": [s for s in failed_sections if s not in C279_SECTIONS],
        "as_declared": c279_as_declared,
        "rows": [compact(r) for r in result["rows"] if r["row"] in ("O1", "O2", "G1", "G2", "SI")]}
    diff = subprocess.run(["git", "diff", "--quiet", BASE, "--", "docs/engineering/stage3-first-shell-c279/checks/view_measures.py"],
                          cwd=ROOT).returncode
    record["c279_view_measures_unchanged_since_base"] = diff == 0
    record["all_as_declared"] &= diff == 0
    args.output.write_text(json.dumps(record, indent=1) + "\n", encoding="utf-8")
    print(json.dumps({"all_as_declared": record["all_as_declared"],
                      "controls": {k: v["as_declared"] for k, v in record["controls"].items()},
                      "c279": {k: record["c279_judged_shell"][k] for k in ("same_as_task_007_delivery", "o1_failing_sections",
                                                                          "five_sections_named", "as_declared")},
                      "view_measures_unchanged": record["c279_view_measures_unchanged_since_base"]}, indent=1))
    return 0 if record["all_as_declared"] else 1


if __name__ == "__main__":
    sys.exit(main())
