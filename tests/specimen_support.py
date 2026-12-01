"""Helpers of the C277 specimen tests: a project through the concise interface and GLB decoding."""
from __future__ import annotations

import importlib.util
import json
import math
import shutil
import struct
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXAMPLES = ROOT / "examples/authoring"


def load_tool(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / "tools" / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class SpecimenProject:
    """One specimen in a fresh store, reached only through ontokin.author/0.2."""

    def __init__(self, name: str):
        from ontokin.authoring.interface import AuthoringInterface
        self.dir = Path(tempfile.mkdtemp(prefix=f"c277-{name}-"))
        self.bundle = json.loads((EXAMPLES / name / "bundle.json").read_text(encoding="utf-8"))
        self.ui = AuthoringInterface.create_project(self.dir / "store.sqlite3", name, self.bundle,
                                                    outputs=self.dir / "out")

    def close(self):
        self.ui.close()
        shutil.rmtree(self.dir, ignore_errors=True)

    def value(self, path: str):
        """One property's evaluated value, by its inspection path (a whole part's values pass 16 KB)."""
        result = self.ui.call("inspect", {"selector": {"path": path}, "fields": ["values"], "limit": 1})
        assert "items" in result, result
        values = result["items"][0]["values"]
        assert len(values) == 1, values
        return next(iter(values.values())).get("value")

    def objects(self) -> dict:
        """Each object's identity and evaluated recipe, from the sidecar of the accepted revision."""
        return {o["path"]: (o["element_id"], o["geometry"]) for o in self.sidecar()["objects"]}

    def identity(self, path: str) -> dict:
        result = self.ui.call("inspect", {"selector": {"path": path}, "fields": ["identity"], "limit": 1})
        return result["items"][0]

    def edit(self, request_id: str, path: str, value: str) -> dict:
        return self.ui.call("edit", {"request_id": request_id, "expected_revision": self.ui.accepted(),
                                     "set": [{"path": path, "value": value}]})

    def glb(self) -> bytes:
        handle = self.ui.call("artifact", {"kind": "glb"})["handle"]
        assert handle["state"] == "ready", handle
        return Path(handle["path"]).read_bytes()

    def sidecar(self) -> dict:
        handle = self.ui.call("artifact", {"kind": "semantic"})["handle"]
        return json.loads(Path(handle["path"]).read_text(encoding="utf-8"))


def decode(data: bytes):
    """GLB JSON, binary and a reader of one primitive's positions and triangles (test's own code)."""
    length = struct.unpack_from("<I", data, 12)[0]
    document = json.loads(data[20:20 + length])
    offset = 20 + length
    blen = struct.unpack_from("<I", data, offset)[0]
    binary = data[offset + 8: offset + 8 + blen]

    def accessor(index):
        acc = document["accessors"][index]
        view = document["bufferViews"][acc["bufferView"]]
        start = view.get("byteOffset", 0) + acc.get("byteOffset", 0)
        width = 3 if acc["type"] == "VEC3" else 1
        fmt = "f" if acc["componentType"] == 5126 else "I"
        return [struct.unpack_from("<" + fmt * width, binary, start + 4 * width * k) for k in range(acc["count"])]

    def primitive(path, region):
        entry = next(o for o in document["extras"]["ontokin"]["objects"] if o["path"] == path)
        node = next(n for n in document["nodes"] if n["name"] == path)
        index = next(r["primitive"] for r in entry["regions"] if r["name"] == region)
        prim = document["meshes"][node["mesh"]]["primitives"][index]
        positions = accessor(prim["attributes"]["POSITION"])
        flat = [i[0] for i in accessor(prim["indices"])]
        return positions, [tuple(flat[k:k + 3]) for k in range(0, len(flat), 3)]

    return document, primitive


def radial(p):
    return math.hypot(p[0], p[2])
