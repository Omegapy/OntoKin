#!/usr/bin/env python3
"""The routine one-part edit of each specimen: its result's size and what it holds (C277, REQ-019).

    .venv/bin/python -B docs/engineering/stage2-geometry-c277/checks/edit_sizes.py [--output FILE]

For each specimen a fresh project is created from the committed bundle in a temporary store, one
dimension of one part is edited through the concise interface (in process, as C276 measured the
rack), and the result is measured with the interface's own compact encoding. The check fails when
the result lists more than the edited part, holds a mesh array or artifact bytes, or exceeds the
16,384-byte result bound. The handle's path depends on where the store lies, so the size is also
given with the path left out; C276's values for the rack are quoted beside them.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT))

EDITS = {"wheel-tire": ("wheel_tire.rim_width", "170[mm]", "wheel_tire.wheel"),
         "curved-panel": ("panel.window_rear", "1250[mm]", "panel"),
         "instrument-housing": ("housing.window_front", "100[mm]", "housing.shell")}
FORBIDDEN_KEYS = {"values", "positions", "normals", "indices", "vertices", "triangles", "data", "bytes_base64"}
C276 = {"keyed rack, 18 objects": 1495, "examples/authoring/rack-100": 1154,
        "source": "docs/engineering/authoring-loop-c276/MEASURES.md, 'The same one-part edit at 18 and at 100 parts'"}


def keys(value, out=None):
    out = set() if out is None else out
    if isinstance(value, dict):
        for key, item in value.items():
            out.add(key)
            keys(item, out)
    elif isinstance(value, list):
        for item in value:
            keys(item, out)
    return out


def measure(name: str, work: Path) -> dict:
    from ontokin.authoring.interface import AuthoringInterface, compact
    path, value, part = EDITS[name]
    bundle = json.loads((ROOT / "examples/authoring" / name / "bundle.json").read_text(encoding="utf-8"))
    ui = AuthoringInterface.create_project(work / "store", name, bundle, outputs=work / "out")
    try:
        result = ui.call("edit", {"request_id": f"size-{name}", "expected_revision": ui.accepted(),
                                  "set": [{"path": path, "value": value}]})
    finally:
        ui.close()
    raw = compact(result)
    handle_path = (result.get("handles") or {}).get("glb", {}).get("path", "")
    listed = [item["part"] for item in result.get("changed_parts", {}).get("items", [])]
    found = sorted(keys(result) & FORBIDDEN_KEYS)
    return {"edit": {"path": path, "value": value}, "outcome": result.get("outcome"),
            "result_bytes": len(raw), "handle_path_bytes": len(handle_path.encode()),
            "result_bytes_without_handle_path": len(raw) - len(handle_path.encode()),
            "changed_parts_listed": listed, "glb_handle_state": (result.get("handles") or {}).get("glb", {}).get("state"),
            "forbidden_keys_found": found,
            "passed": (result.get("outcome") == "accepted" and listed == [part] and not found and len(raw) <= 16384)}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--output", type=Path)
    args = parser.parse_args(argv)
    report = {"schema": "ontokin.c277.edit-sizes/1", "bound_bytes": 16384, "c276_rack_values": C276,
              "forbidden_keys": sorted(FORBIDDEN_KEYS), "specimens": {}}
    for name in EDITS:
        with tempfile.TemporaryDirectory(prefix="c277-size-") as work:
            report["specimens"][name] = measure(name, Path(work))
    report["passed"] = all(s["passed"] for s in report["specimens"].values())
    text = json.dumps(report, indent=1) + "\n"
    if args.output:
        args.output.write_text(text, encoding="utf-8")
    print(text)
    return 0 if report["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
