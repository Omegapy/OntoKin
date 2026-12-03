"""The small non-car example of the section option, delivered through the public interface (C280, TASK-017,
REQ-015).

    .venv/bin/python -B docs/engineering/stage3-shell-correction-c280/checks/section_option_cover.py \
        --output-dir NEW_DIR --evidence docs/engineering/stage3-shell-correction-c280/evidence/SECTION-OPTION-COVER.json

Driven by a scripted client through the production MCP adapter (``python -m ontokin.authoring serve``),
not by a model. On ``examples/authoring/section-option-cover``, unchanged, in a new store outside the
checkout, it reads the accepted revision, inspects the cover, and fetches a fresh GLB and sidecar. It then
judges them with the three independent checkers, none of which imports ``ontokin``:

- ``tools/verify_parametric_glb.py``: container and normals (rows T8, T9);
- ``tools/parametric_deviation_bound.py``: the bound and the sampled observation (row T2);
- ``tools/parametric_shape_check.py``: O1 and O2 over the interior sections, and the shoulders' declared
  level run (E2).

It reads the sidecar's contract and the recipe's section joints, and repeats the shape check on a copy of
the sidecar whose interior sections name ``bounded``: the control, which must fail O1 at the crown where
the shoulders' level run ends. It also searches the example for the names of the car's classes,
components and parameters. The GLB and sidecar go to NEW_DIR, outside Git.
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import importlib.util
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
EXAMPLE = ROOT / "examples/authoring/section-option-cover"
CAR_NAMES = ("FrontBody", "RearBody", "CabinStrip", "CarShell", "front_body", "rear_body", "compact-car-shell",
             "compact-car-targets", "CompactCarTargets", "CompactCarDimensions", "front_axle_station",
             "rear_axle_station", "arch_radius", "hub_height", "wheelbase", "windshield_low", "BodySection",
             "body-section", "targets")


def tool(name: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / "tools" / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def declaration(path: str, sections: list[str]) -> dict:
    return {"outline": {"regions": [{"name": "cover", "object": path, "sections": sections[1:-1]}]},
            "runs": [{"name": f"{side} shoulder level", "object": path, "kind": "level", "axis": "y", "value_m": 0.05,
                      "knot": f"{side}-shoulder", "first_section": "s0", "last_section": "s2"} for side in ("left", "right")]}


def o1_failures(result: dict) -> list:
    return sorted((f["knot"], f["axis"], f.get("section")) for r in result["rows"] if r["row"] == "O1"
                  for f in r.get("failures", []))


def run(out: Path) -> dict:
    from ontokin.authoring.interface import AuthoringInterface
    from ontokin.authoring.mcp_client import StdioClient
    record = {"driver": "a scripted client through python -m ontokin.authoring serve; no model",
              "example": "examples/authoring/section-option-cover"}
    bundle_bytes = (EXAMPLE / "bundle.json").read_bytes()
    bundle = json.loads(bundle_bytes)
    record["bundle_sha256"] = hashlib.sha256(bundle_bytes).hexdigest()
    record["bundle_equals_main_ok"] = bundle["entry"]["source"] == (EXAMPLE / "main.ok").read_text(encoding="utf-8")
    with tempfile.TemporaryDirectory(prefix="c280-cover-") as tmp:
        base = Path(tmp)
        AuthoringInterface.create_project(base / "store", "cover", bundle, outputs=base / "out").close()
        client = StdioClient.start(store=base / "store", project="cover", outputs=base / "out",
                                   env={"PATH": "/usr/bin:/bin"}, cwd=ROOT)
        try:
            client.initialize()
            call = lambda name, args=None: client.tool(name, args or {})["structured"]  # noqa: E731
            revision = call("state")["accepted_revision"]
            parts = call("inspect", {"selector": {"kind": "object"}, "fields": ["identity"], "limit": 10})
            record["parts"] = [i["path"] for i in parts["items"]]
            glb = call("artifact", {"kind": "glb", "revision": revision})["handle"]
            semantic = call("artifact", {"kind": "semantic", "revision": revision})["handle"]
            raw, side_bytes = Path(glb["path"]).read_bytes(), Path(semantic["path"]).read_bytes()
        finally:
            client.close()
    (out / "cover.glb").write_bytes(raw)
    (out / "cover.semantic.json").write_bytes(side_bytes)
    side = json.loads(side_bytes)
    obj = next(o for o in side["objects"] if o["geometry"].get("kind") == "parametric")
    recipe = obj["geometry"]
    sections = [s["name"] for s in recipe["sections"]]
    verify, bound, shape = tool("verify_parametric_glb"), tool("parametric_deviation_bound"), tool("parametric_shape_check")
    document, binary = verify.read_glb(raw)
    deviation = bound.judge(side, raw)
    result = shape.check(side, declaration(obj["path"], sections))
    control = copy.deepcopy(side)
    for s in next(o for o in control["objects"] if o["path"] == obj["path"])["geometry"]["sections"]:
        if s.get("joint") == "knotwise":
            s["joint"] = "bounded"
    control["contract"] = "ontokin.semantic-export/0.3"
    control_result = shape.check(control, declaration(obj["path"], sections))
    record["delivery"] = {
        "revision": revision, "glb_sha256": hashlib.sha256(raw).hexdigest(),
        "sidecar_sha256": hashlib.sha256(side_bytes).hexdigest(),
        "sidecar_contract": side["contract"],
        "section_joints": {s["name"]: s.get("joint") for s in recipe["sections"]},
        "quality": recipe["quality"],
        "glb_container_passed": verify.check(document, binary)["passed"],
        "normals_passed": verify.check_normals(document, binary, side)["passed"],
        "deviation_passed": deviation["passed"],
        "bound_m": max(r["bound_m"] for r in deviation["regions"]),
        "observed_max_m": max(r.get("observed_max_m", 0.0) for r in deviation["regions"]),
        "o1_failures": o1_failures(result),
        "o1_smallest_ratio": min((r.get("smallest_ratio") for r in result["rows"] if r["row"] == "O1"
                                  and r.get("smallest_ratio") is not None), default=None),
        "o2_passed": all(r["passed"] for r in result["rows"] if r["row"] == "O2"),
        "level_runs_passed": all(r["passed"] for r in result["rows"] if r["row"] == "E2"),
        "shape_rows_passed": all(r["passed"] for r in result["rows"]),
    }
    record["bounded_control"] = {
        "statement": "the same sidecar with its interior sections naming bounded, judged by the shape check alone; not delivered",
        "o1_failures": o1_failures(control_result),
        "crown_flattened": any(k == "crown" for k, _, _ in o1_failures(control_result))}
    text = (EXAMPLE / "main.ok").read_text(encoding="utf-8")
    record["car_names_in_example"] = [n for n in CAR_NAMES if re.search(r"\b" + re.escape(n) + r"\b", text)]
    d = record["delivery"]
    record["passed"] = (record["bundle_equals_main_ok"] and d["sidecar_contract"] == "ontokin.semantic-export/0.4"
                        and list(d["section_joints"].values()).count("knotwise") >= 1
                        and d["glb_container_passed"] and d["normals_passed"] and d["deviation_passed"]
                        and not d["o1_failures"] and d["o2_passed"] and d["level_runs_passed"] and d["shape_rows_passed"]
                        and record["bounded_control"]["crown_flattened"] and not record["car_names_in_example"])
    return record


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--evidence", type=Path, required=True)
    args = parser.parse_args(argv)
    args.output_dir.mkdir(parents=True, exist_ok=False)
    record = run(args.output_dir)
    record["source_revision"] = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True,
                                               text=True).stdout.strip()
    record["source_tree_clean_for_example"] = subprocess.run(
        ["git", "status", "--porcelain", "--", "examples/authoring/section-option-cover"], cwd=ROOT,
        capture_output=True, text=True).stdout.strip() == ""
    text = json.dumps(record, indent=1, default=str) + "\n"
    (args.output_dir / "SECTION-OPTION-COVER.json").write_text(text, encoding="utf-8")
    args.evidence.write_text(text, encoding="utf-8")
    print(json.dumps({k: record[k] for k in ("delivery", "bounded_control", "car_names_in_example", "passed")},
                     default=str)[:2000])
    return 0 if record["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
