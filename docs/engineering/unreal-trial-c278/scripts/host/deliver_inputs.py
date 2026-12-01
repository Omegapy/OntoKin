"""Deliver the three C278 trial objects through OntoKin's own route (REQ-010, TASK-010).

Runs in OntoKin's environment, never in the Unreal editor (REQ-009):

    .venv/bin/python -B docs/engineering/unreal-trial-c278/scripts/host/deliver_inputs.py \
        --out ../OntoKin-local/c278/inputs/NAME [--record docs/engineering/unreal-trial-c278/evidence/INPUTS.json]
    .venv/bin/python -B docs/engineering/unreal-trial-c278/scripts/host/deliver_inputs.py \
        --out ../OntoKin-local/c278/inputs/NAME --check docs/engineering/unreal-trial-c278/evidence/INPUTS.json

For each object it checks that bundle.json carries main.ok unchanged, creates a project in a
fresh program store with the concise interface's host command (ontokin.author/0.1), asks the
interface for the GLB and the semantic sidecar of the accepted revision, copies both under
OUT/OBJECT/, and verifies the sidecar's binding: the source revision is the SHA-256 of main.ok,
the artifact SHA-256 and size are those of the delivered GLB, and the accepted revision is the
handle's. Nothing is edited by hand. With --check it compares a fresh delivery with the
committed record and exits 1 on any difference.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import struct
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(ROOT))

OBJECTS = ("calibration", "falling-box", "pendulum")
EXAMPLES = ROOT / "examples" / "unreal-trial"


def sha256(data: bytes) -> str:
    return "sha256:" + hashlib.sha256(data).hexdigest()


def glb_json(data: bytes) -> dict:
    magic, version, _length = struct.unpack("<4sII", data[:12])
    if magic != b"glTF" or version != 2:
        raise ValueError("not a glTF 2.0 binary")
    chunk_length, chunk_type = struct.unpack("<I4s", data[12:20])
    if chunk_type != b"JSON":
        raise ValueError("first chunk is not JSON")
    return json.loads(data[20:20 + chunk_length])


def animation_summary(gltf: dict, data: bytes) -> dict:
    """Which node channels the GLB carries and whether any of them changes over time."""
    chunk_length = struct.unpack("<I", data[12:16])[0]
    bin_offset = 20 + chunk_length + 8
    out = []
    for a_index, animation in enumerate(gltf.get("animations", [])):
        for channel in animation["channels"]:
            sampler = animation["samplers"][channel["sampler"]]
            accessor = gltf["accessors"][sampler["output"]]
            view = gltf["bufferViews"][accessor["bufferView"]]
            width = {"VEC3": 3, "VEC4": 4, "SCALAR": 1}[accessor["type"]]
            start = bin_offset + view.get("byteOffset", 0) + accessor.get("byteOffset", 0)
            values = struct.unpack_from(f"<{accessor['count'] * width}f", data, start)
            rows = [values[i:i + width] for i in range(0, len(values), width)]
            constant = all(row == rows[0] for row in rows)
            out.append({"animation": a_index, "node": channel["target"]["node"],
                        "node_name": gltf["nodes"][channel["target"]["node"]].get("name"),
                        "path": channel["target"]["path"], "keys": accessor["count"], "constant": constant})
    return {"channels": out, "any_varying": any(not c["constant"] for c in out)}


def deliver(name: str, out: Path) -> dict:
    from ontokin.authoring.interface import AuthoringInterface

    folder = EXAMPLES / name
    source = (folder / "main.ok").read_bytes()
    bundle = json.loads((folder / "bundle.json").read_text(encoding="utf-8"))
    if bundle.get("entry", {}).get("source") != source.decode("utf-8") or bundle.get("modules") != []:
        raise SystemExit(f"{name}: bundle.json does not carry main.ok unchanged")
    target = out / name
    if target.exists():
        raise SystemExit(f"{target} exists; delivery writes only into a new directory")
    target.mkdir(parents=True)
    with AuthoringInterface.create_project(target / "store", name, bundle, outputs=target / "author-outputs") as it:
        revision = it.accepted()
        glb_handle = it.call("artifact", {"kind": "glb"})["handle"]
        sidecar_handle = it.call("artifact", {"kind": "semantic"})["handle"]
    for handle in (glb_handle, sidecar_handle):
        if handle["state"] != "ready" or handle["revision"] != revision:
            raise SystemExit(f"{name}: handle not ready for the accepted revision: {handle}")
    glb_path = target / f"{name}.glb"
    sidecar_path = target / f"{name}.semantic.json"
    shutil.copyfile(glb_handle["path"], glb_path)
    shutil.copyfile(sidecar_handle["path"], sidecar_path)
    glb = glb_path.read_bytes()
    sidecar_bytes = sidecar_path.read_bytes()
    sidecar = json.loads(sidecar_bytes)
    binding = sidecar["binding"]
    checks = {
        "glb_sha256_equals_handle": sha256(glb) == glb_handle["sha256"],
        "sidecar_sha256_equals_handle": sha256(sidecar_bytes) == sidecar_handle["sha256"],
        "binding_artifact_sha256_equals_glb": binding["artifact"]["sha256"] == sha256(glb),
        "binding_artifact_bytes_equals_glb": binding["artifact"]["bytes"] == len(glb),
        "binding_revision_equals_accepted": binding["accepted_program_revision"] == revision,
        "binding_source_revision_equals_main_ok": binding["source_provenance"]["entry"]["source_revision"] == sha256(source),
        "sidecar_schema": sidecar["schema_version"] == "ontokin.semantic-export/0.1",
        "sidecar_profile": sidecar["profile"] == "construction-primitives/0.1",
        "destination_execution_false": sidecar["validation"]["destination_execution"] is False,
    }
    if not all(checks.values()):
        raise SystemExit(f"{name}: binding check failed: {checks}")
    gltf = glb_json(glb)
    parts = []
    for obj in sidecar["objects"]:
        node = obj["geometry_binding"]["node"] if obj.get("geometry_binding") else None
        parts.append({"path": obj["path"], "element_id": "/".join(obj["element_id"]),
                      "glb_node": node, "glb_node_name": gltf["nodes"][node]["name"] if node is not None else None,
                      "geometry": obj["geometry"], "physical": obj["physical"]["kind"], "collision": obj["collision"],
                      "motion": obj["motion"]["declared"]})
    return {
        "object": name,
        "source": {"path": f"examples/unreal-trial/{name}/main.ok", "sha256": sha256(source), "bytes": len(source)},
        "bundle": {"path": f"examples/unreal-trial/{name}/bundle.json",
                   "sha256": sha256((folder / "bundle.json").read_bytes())},
        "accepted_revision": revision,
        "glb": {"file": f"{name}.glb", "sha256": sha256(glb), "bytes": len(glb),
                "target_contract": binding["artifact"]["target_contract"],
                "generator": gltf["asset"].get("generator")},
        "sidecar": {"file": f"{name}.semantic.json", "sha256": sha256(sidecar_bytes), "bytes": len(sidecar_bytes),
                    "schema_version": sidecar["schema_version"], "profile": sidecar["profile"]},
        "binding_checks": checks,
        "parts": parts,
        "glb_animation": animation_summary(gltf, glb),
        "scene": {k: sidecar["scene"][k] for k in ("name", "duration_seconds", "gravity_m_per_s2", "motion_authority")},
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--out", type=Path, required=True, help="a new directory outside every checkout")
    parser.add_argument("--record", type=Path, help="write the delivery record here")
    parser.add_argument("--check", type=Path, help="compare a fresh delivery with this committed record")
    args = parser.parse_args()
    out = args.out.resolve()
    if out.is_relative_to(ROOT):
        raise SystemExit("--out must lie outside the checkout")
    deliveries = [deliver(name, out) for name in OBJECTS]
    record = {"schema": "ontokin.c278.inputs/1", "route": "ontokin.author/0.1 create (host command), then artifact glb and artifact semantic",
              "interpreter": "OntoKin's .venv; the Unreal editor's interpreter is not used (REQ-009)",
              "objects": deliveries}
    if args.check:
        committed = json.loads(args.check.read_text(encoding="utf-8"))
        same = committed["objects"] == deliveries
        print(json.dumps({"reproduced": same}))
        if not same:
            for a, b in zip(committed["objects"], deliveries):
                if a != b:
                    print(f"differs: {a['object']}")
        return 0 if same else 1
    text = json.dumps(record, indent=2) + "\n"
    if args.record:
        args.record.write_text(text, encoding="utf-8")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
