"""The host's readiness check of the prepared starting project (C279, TASK-030). It is no model session.

    .venv/bin/python -B docs/engineering/stage3-first-shell-c279/checks/assemble_shell.py --output-dir NEW_DIR

A scripted client assembles the shell from examples/authoring/compact-car-shell through the production
MCP adapter (``python -m ontokin.authoring serve``), in a scratch store that is not the judged project's.
It discovers the placeable components, adds ``RearBody``, ``Cabin`` and ``FrontBody`` with
``instantiate``, binding each component's dimension parameters to the assembly's named dimensions, and
then makes the two declared edits (wheelbase 2,600 -> 2,700 mm; overall height 1,450 -> 1,500 mm). At
the assembled revision and at each edited revision, its GLB and sidecar are delivered through the
adapter and judged by the independent shape evaluation, the deviation bound and the GLB checker. Each
tool call's elapsed time is recorded. Output: NEW_DIR/RESULTS.json and the deliveries.
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import sys
import time

ROOT = Path(__file__).resolve().parents[4]
HERE = Path(__file__).resolve().parent
for path in (ROOT, HERE):
    if str(path) not in sys.path:
        sys.path.insert(0, str(path))
import shell_declaration  # noqa: E402

PROJECT = "compact-car-shell"
BINDINGS = {
    "RearBody": ["rear_axle_station", "half_width", "ground_clearance", "hub_height", "arch_radius"],
    "Cabin": ["rear_axle_station", "front_axle_station", "half_width", "roof_height", "ground_clearance", "arch_radius"],
    "FrontBody": ["front_axle_station", "front_overhang", "half_width", "ground_clearance", "hub_height", "arch_radius"],
}
NAMES = {"RearBody": "rear_body", "Cabin": "cabin", "FrontBody": "front_body"}
EDITS = [("wheelbase", "car.wheelbase", "2700[mm]"), ("height", "car.overall_height", "1500[mm]")]
DIMENSIONS = ("wheelbase", "front_overhang", "rear_overhang", "body_width", "overall_height", "ground_clearance",
              "tire_radius", "arch_crown_clearance", "arch_minimum_clearance")


def tool(name: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / "tools" / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


class Client:
    def __init__(self, base: Path):
        from ontokin.authoring.interface import AuthoringInterface
        from ontokin.authoring.mcp_client import StdioClient
        bundle = json.loads((ROOT / "examples/authoring/compact-car-shell/bundle.json").read_text(encoding="utf-8"))
        AuthoringInterface.create_project(base / "store", PROJECT, bundle, outputs=base / "out").close()
        self.client = StdioClient.start(store=base / "store", project=PROJECT, outputs=base / "out",
                                        env={"PATH": "/usr/bin:/bin"}, cwd=ROOT)
        self.client.initialize()
        self.calls = []

    def __call__(self, name, arguments=None):
        started = time.monotonic()
        result = self.client.tool(name, arguments or {})["structured"]
        self.calls.append({"tool": name, "seconds": round(time.monotonic() - started, 3),
                           "bytes": len(json.dumps(result, separators=(",", ":")).encode())})
        return result

    def close(self):
        self.client.close()


def dims(client: Client, revision: str) -> dict:
    out = {}
    for name in DIMENSIONS:
        item = client("inspect", {"revision": revision, "selector": {"path": f"car.{name}"}, "fields": ["values"]})
        out[name] = item["items"][0]["values"][name]["value"]
    return out


def judge(client: Client, revision: str, out: Path, label: str) -> dict:
    shape, bound, verify = tool("parametric_shape_check"), tool("parametric_deviation_bound"), tool("verify_parametric_glb")
    glb = client("artifact", {"kind": "glb", "revision": revision})["handle"]
    semantic = client("artifact", {"kind": "semantic", "revision": revision})["handle"]
    record = {"label": label, "revision": revision, "glb_state": glb["state"], "semantic_state": semantic["state"]}
    if glb["state"] != "ready" or semantic["state"] != "ready":
        return record
    raw, side = Path(glb["path"]).read_bytes(), Path(semantic["path"]).read_bytes()
    target = out / label
    target.mkdir(parents=True)
    (target / "shell.glb").write_bytes(raw)
    (target / "shell.semantic.json").write_bytes(side)
    sidecar = json.loads(side)
    values = dims(client, revision)
    declaration = shell_declaration.declaration(sidecar, values)
    (target / "declaration.json").write_text(json.dumps(declaration, indent=1) + "\n", encoding="utf-8")
    document, binary = verify.read_glb(raw)
    record.update(dimensions=values, glb={"sha256": sha(raw), "bytes": len(raw)}, sidecar={"sha256": sha(side), "bytes": len(side)},
                  shape=shape.check(sidecar, declaration), deviation_bound=bound.judge(sidecar, raw),
                  verify_parametric_glb=verify.check(document, binary),
                  normals=verify.check_normals(document, binary, sidecar))
    record["passed"] = {"shape": record["shape"]["passed"], "deviation_bound": record["deviation_bound"].get("passed"),
                        "structure": record["verify_parametric_glb"].get("passed"), "normals": record["normals"].get("passed")}
    return record


def run(out: Path) -> dict:
    import tempfile
    with tempfile.TemporaryDirectory(prefix="c279-readiness-") as tmp:
        client = Client(Path(tmp))
        try:
            start = client("state")["accepted_revision"]
            found = client("discover", {"filter": "parent_frame", "limit": 20})
            steps = [{"step": "discover", "items": [i.get("name") for i in found.get("items", [])]}]
            revision = start
            for component in ("RearBody", "Cabin", "FrontBody"):
                result = client("instantiate", {
                    "request_id": "add-" + NAMES[component], "expected_revision": revision, "assembly": "car",
                    "component": component, "name": NAMES[component], "offset": [0.0, 0.0, 0.0],
                    "set": [{"param": p, "value": f"car.{p}"} for p in BINDINGS[component]]})
                steps.append({"step": "instantiate " + component, "outcome": result.get("outcome"),
                              "reason": result.get("reason"), "revision": result.get("edit_revision")})
                if result.get("outcome") != "accepted":
                    return {"start_revision": start, "steps": steps, "calls": client.calls, "judged": []}
                revision = result["edit_revision"]
            judged = [judge(client, revision, out, "assembled")]
            for label, path, value in EDITS:
                result = client("edit", {"request_id": "edit-" + label, "expected_revision": revision,
                                         "set": [{"path": path, "value": value}]})
                steps.append({"step": f"edit {path} = {value}", "outcome": result.get("outcome"), "reason": result.get("reason"),
                              "changed_parts": result.get("changed_parts"), "revision": result.get("edit_revision")})
                if result.get("outcome") != "accepted":
                    break
                revision = result["edit_revision"]
                judged.append(judge(client, revision, out, label))
            return {"start_revision": start, "steps": steps, "calls": client.calls, "judged": judged}
        finally:
            client.close()


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args(argv)
    if args.output_dir.exists() and any(args.output_dir.iterdir()):
        parser.error("the output directory must be new or empty")
    args.output_dir.mkdir(parents=True, exist_ok=True)
    started = time.monotonic()
    record = {"schema": "ontokin.c279.shell-readiness/1",
              "label": "the host's readiness check by a scripted client; no model session",
              "bundle_sha256": sha((ROOT / "examples/authoring/compact-car-shell/bundle.json").read_bytes()),
              **run(args.output_dir)}
    record["seconds"] = round(time.monotonic() - started, 1)
    (args.output_dir / "RESULTS.json").write_text(json.dumps(record, indent=1, default=str) + "\n", encoding="utf-8")
    for step in record["steps"]:
        print(step["step"], step.get("outcome", ""), step.get("items", ""))
    for j in record["judged"]:
        print(j["label"], j.get("passed"), [r["name"][:50] for r in j.get("shape", {}).get("rows", []) if not r["passed"]])
    return 0


if __name__ == "__main__":
    sys.exit(main())
