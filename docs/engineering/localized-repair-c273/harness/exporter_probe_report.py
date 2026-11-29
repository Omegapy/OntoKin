"""Run the exporter probe twice and summarize what the probe GLBs hold (C273 TASK-008).

    .venv/bin/python -I -B docs/engineering/localized-repair-c273/harness/exporter_probe_report.py \
        --work ../OntoKin-local/c273/exporter-probe/NEW --out PROBE.json

This is the Director's observation of Blender's exporter on a trivial scene, for the common
data contract. It is not the route's reader: it judges nothing, and the checking worker's
reader is written independently from the contract. Standard library only.
"""
from __future__ import annotations

import argparse
import datetime
import hashlib
import json
from pathlib import Path
import struct
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import blender_env  # noqa: E402

PROBE = Path(__file__).resolve().parent / "exporter_probe.py"
COMPONENTS = {5120: ("b", 1), 5121: ("B", 1), 5122: ("h", 2), 5123: ("H", 2), 5125: ("I", 4), 5126: ("f", 4)}
WIDTH = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4, "MAT4": 16}


def split(raw: bytes) -> tuple[dict, bytes]:
    magic, version, length = struct.unpack_from("<4sII", raw, 0)
    assert magic == b"glTF" and version == 2 and length == len(raw)
    json_len, json_type = struct.unpack_from("<II", raw, 12)
    assert json_type == 0x4E4F534A
    doc = json.loads(raw[20:20 + json_len])
    offset = 20 + json_len
    binary = b""
    if offset < len(raw):
        bin_len, bin_type = struct.unpack_from("<II", raw, offset)
        assert bin_type == 0x004E4942
        binary = raw[offset + 8: offset + 8 + bin_len]
    return doc, binary


def accessor(doc: dict, binary: bytes, index: int) -> list:
    acc = doc["accessors"][index]
    view = doc["bufferViews"][acc["bufferView"]]
    fmt, size = COMPONENTS[acc["componentType"]]
    width = WIDTH[acc["type"]]
    stride = view.get("byteStride", size * width)
    start = view.get("byteOffset", 0) + acc.get("byteOffset", 0)
    rows = []
    for i in range(acc["count"]):
        values = struct.unpack_from("<" + fmt * width, binary, start + i * stride)
        rows.append(list(values) if width > 1 else values[0])
    return rows


def summarize(raw: bytes) -> dict:
    doc, binary = split(raw)
    nodes = []
    for i, node in enumerate(doc.get("nodes", [])):
        row = {"index": i, "name": node.get("name"), "children": node.get("children", []),
               "mesh": node.get("mesh"), "translation": node.get("translation"), "rotation_xyzw": node.get("rotation"),
               "scale": node.get("scale"), "matrix": node.get("matrix"), "extras": node.get("extras")}
        if node.get("mesh") is not None:
            mesh = doc["meshes"][node["mesh"]]
            prims = []
            for prim in mesh["primitives"]:
                positions = accessor(doc, binary, prim["attributes"]["POSITION"])
                indices = accessor(doc, binary, prim["indices"]) if "indices" in prim else None
                distinct = {tuple(round(c, 12) for c in p) for p in positions}
                prims.append({"attributes": sorted(prim["attributes"]), "mode": prim.get("mode", 4),
                              "vertices": len(positions), "distinct_positions": len(distinct),
                              "triangles": (len(indices) // 3) if indices is not None else None,
                              "min": doc["accessors"][prim["attributes"]["POSITION"]].get("min"),
                              "max": doc["accessors"][prim["attributes"]["POSITION"]].get("max"),
                              "material": prim.get("material"), "first_positions": positions[:3]})
            row["mesh_detail"] = {"name": mesh.get("name"), "extras": mesh.get("extras"), "primitives": prims}
        nodes.append(row)
    animations = []
    for anim in doc.get("animations", []):
        channels = []
        for ch in anim["channels"]:
            sampler = anim["samplers"][ch["sampler"]]
            times = accessor(doc, binary, sampler["input"])
            values = accessor(doc, binary, sampler["output"])
            picks = {}
            for t in (0.0, 0.25, 0.5, 0.75, 1.0, 1.5, 2.0):
                hits = [i for i, x in enumerate(times) if abs(x - t) <= 1e-6]
                picks[str(t)] = {"stored_time": times[hits[0]], "value": values[hits[0]]} if hits else None
            channels.append({"node": ch["target"].get("node"), "node_name": doc["nodes"][ch["target"]["node"]].get("name"),
                             "path": ch["target"]["path"], "interpolation": sampler.get("interpolation", "LINEAR"),
                             "keyframes": len(times), "first_time": times[0], "last_time": times[-1],
                             "values_at_required_times": picks})
        animations.append({"name": anim.get("name"), "channels": channels, "extras": anim.get("extras")})
    return {
        "bytes": len(raw), "sha256": hashlib.sha256(raw).hexdigest(),
        "asset": doc.get("asset"), "extensionsUsed": doc.get("extensionsUsed"), "scene": doc.get("scene"),
        "scenes": [{"name": s.get("name"), "nodes": s.get("nodes"), "extras": s.get("extras")} for s in doc.get("scenes", [])],
        "nodes": nodes,
        "materials": [{"name": m.get("name"), "baseColorFactor": m.get("pbrMetallicRoughness", {}).get("baseColorFactor"),
                       "extras": m.get("extras")} for m in doc.get("materials", [])],
        "animations": animations,
        "top_level_keys": sorted(doc),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--blender", type=Path, default=blender_env.default_blender())
    parser.add_argument("--work", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    work = args.work.resolve()
    work.mkdir(parents=True, exist_ok=True)
    if any(work.iterdir()):
        raise SystemExit("--work must be new or empty")
    runs = []
    for variant, flags in (("lists", []), ("bmesh", ["bmesh"])):
        for index in (1, 2):
            out_dir = work / f"{variant}-{index}" / "output"
            proc = blender_env.run(args.blender.resolve(), PROBE, [out_dir, *flags],
                                   work / f"{variant}-{index}" / "isolation", cwd=work)
            line = [x for x in proc.stdout.splitlines() if x.startswith("C273-PROBE ")]
            runs.append({"variant": variant, "index": index, "exit_status": proc.returncode,
                         "log": json.loads(line[0][len("C273-PROBE "):]) if line else None,
                         "files": {p.name: {"bytes": p.stat().st_size, "sha256": blender_env.sha256_file(p)}
                                   for p in sorted(out_dir.glob("*.glb"))},
                         "stderr_tail": proc.stderr.strip().splitlines()[-5:]})
    first_dir = work / "lists-1" / "output"
    record = {
        "schema": "ontokin.c273.exporter-probe/1",
        "recorded_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "blender": {"label": blender_env.EXECUTABLE_LABEL, "sha256": blender_env.sha256_file(args.blender.resolve())},
        "probe_script": "docs/engineering/localized-repair-c273/harness/exporter_probe.py",
        "note": "A trivial probe scene; it is not the C273 assembly and contains no part of the Blender design.",
        "runs": runs,
        "repeatable": {"lists": runs[0]["files"] == runs[1]["files"], "bmesh": runs[2]["files"] == runs[3]["files"]},
        "summaries": {p.name: summarize(p.read_bytes()) for p in sorted(first_dir.glob("*.glb"))},
    }
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(record, indent=1, default=str) + "\n", encoding="utf-8")
    print(json.dumps({"exit": [r["exit_status"] for r in runs], "repeatable": record["repeatable"],
                      "files": list(runs[0]["files"])}))
    return 0 if all(r["exit_status"] == 0 for r in runs) else 1


if __name__ == "__main__":
    sys.exit(main())
