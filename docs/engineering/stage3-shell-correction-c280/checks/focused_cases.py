"""The focused cases delivered by the product and judged by the three independent checkers (C280, TASK-014,
TASK-016).

    .venv/bin/python -B docs/engineering/stage3-shell-correction-c280/checks/focused_cases.py \
        --work DIR --output evidence/FOCUSED-CASES.json

Each case of ``tests/parametric_section_cases.py`` is compiled and delivered by the product (GLB and
sidecar written to WORK, outside Git) and judged by ``tools/verify_parametric_glb.py`` (container and
normals, rows T8 and T9), ``tools/parametric_deviation_bound.py`` (the bound and the sampled observation
against the GLB, row T2) and ``tools/parametric_shape_check.py`` (the outline rows by one region per case,
the declared level runs, and the closure of case 4). The delivered vertices are compared with the
independent evaluation of the surface (row T6).
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path[:0] = [str(ROOT), str(ROOT / "tests")]
import parametric_section_cases as cases  # noqa: E402
import test_parametric_section_option as option  # noqa: E402  (the tests' builders, reused)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--work", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args(argv)
    args.work.mkdir(parents=True, exist_ok=True)
    out = {"schema": "ontokin.c280.focused-cases/1", "cases": {}, "passed": True}
    for item in cases.all_cases():
        name = item["name"]
        compiler, glb, side = option.deliver(option.source_of(item))
        (args.work / f"{name}.glb").write_bytes(glb)
        side_bytes = (json.dumps(side, sort_keys=True, indent=1) + "\n").encode("utf-8")
        (args.work / f"{name}.semantic.json").write_bytes(side_bytes)
        document, binary = option.glb_check.read_glb(glb)
        container = option.glb_check.check(document, binary)
        normals = option.glb_check.check_normals(document, binary, side)
        bound = option.deviation.judge(side, glb)
        obj = option.parametric(side)
        recipe = obj["geometry"].get("source", obj["geometry"])
        names = [s["name"] for s in recipe["sections"]]
        decl = {"outline": {"regions": [{"name": name, "object": obj["path"], "sections": names[1:-1]}]},
                "runs": [{"name": f"{r['knot']} level", "object": obj["path"], "kind": "level", "axis": "y",
                          "value_m": r["y"], "knot": r["knot"], "first_section": r["first"], "last_section": r["last"]}
                         for r in item["judged"].get("level_runs", [])]}
        if item["judged"].get("mirrored"):
            decl["closures"] = [{"name": "end", "object": obj["path"], "section": item["judged"]["end_section"],
                                 "half_gap_m": item["judged"]["half_gap_m"]}]
        result = option.shape.check(side, decl)
        placed = option.shape.Placed(obj)
        loft = placed.loft
        q = recipe["quality"]
        expected = []
        for seg in range(len(loft.curves[0])):
            for span in range(len(loft.sections) - 1):
                net = loft.patches[(span, seg)]
                for a in range(q["segment_divisions"] + 1):
                    column = [option.shape.bezier(tuple(net[i][j] for i in range(4)), a / q["segment_divisions"]) for j in range(4)]
                    expected += [option.shape.bezier(column, b / q["section_divisions"]) for b in range(q["section_divisions"] + 1)]
        mesh = next(iter(compiler.parametric_meshes.values()))
        reflect = [lambda p: p] + ([lambda p: option.shape.mirror_point(p, placed.mirror["plane"])] if placed.mirror else [])
        vertex = max(option.shape.norm(option.shape.sub(p, f(e))) for region, f in zip(mesh.regions, reflect)
                     for p, e in zip(region.positions, expected))
        o1 = [(f["knot"], f["axis"], f.get("section")) for r in result["rows"] if r["row"] == "O1" for f in r.get("failures", [])]
        entry = {"contract": side["contract"], "glb_sha256": hashlib.sha256(glb).hexdigest(),
                 "sidecar_sha256": hashlib.sha256(side_bytes).hexdigest(),
                 "quality": [q["segment_divisions"], q["section_divisions"]],
                 "glb_container_passed": container["passed"], "normals_passed": normals["passed"],
                 "bound_m": max(r["bound_m"] for r in bound["regions"]),
                 "observed_max_m": max(r.get("observed_max_m", 0.0) for r in bound["regions"]),
                 "deviation_passed": bound["passed"],
                 "largest_vertex_departure_m": vertex, "vertices_within_t6": vertex <= 0.00001,
                 "o1_failures": o1, "o2_passed": all(r["passed"] for r in result["rows"] if r["row"] == "O2"),
                 "level_runs_passed": all(r["passed"] for r in result["rows"] if r["row"] == "E2"),
                 "closure": {r["row"]: r["passed"] for r in result["rows"] if r["row"] in ("G1", "G2", "SI")},
                 "exclusions": len(result.get("exclusions", []))}
        expected_o1 = [("mid", "y", "s1"), ("mid", "y", "s2")] if name == "adjoining-patches" else []
        entry["as_expected"] = (entry["glb_container_passed"] and entry["normals_passed"] and entry["deviation_passed"]
                                and entry["vertices_within_t6"] and sorted(o1) == expected_o1 and entry["o2_passed"]
                                and entry["level_runs_passed"] and all(entry["closure"].values()))
        out["passed"] &= entry["as_expected"]
        out["cases"][name] = entry
        print(name, json.dumps({k: entry[k] for k in ("contract", "bound_m", "observed_max_m", "largest_vertex_departure_m",
                                                      "o1_failures", "as_expected")}))
    args.output.write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    return 0 if out["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
