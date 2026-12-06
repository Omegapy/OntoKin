"""The scorer's named tests on practice examples of both routes (C284, TASK-017; REQ-008, REQ-013).

    TMPDIR=... .venv/bin/python -B docs/engineering/route-comparison-c284/scorer/practice_examples.py \
        --out NEW_DIR_OUTSIDE_THE_CHECKOUT --record docs/engineering/route-comparison-c284/evidence/SCORER-TESTS.json

Each example of ``practice-examples/EXAMPLES.json`` is carried out on each route by a scripted client, which is no
model. The client prepares the attempt with the runner's own preparation (``run_attempt.prepare``), starts the route's
server from the attempt's ``mcp.json`` and calls its tools over JSON-RPC, as a client would. It records every call in
the form of the runner's ``calls.json`` and collects the accepted states with the runner's ``collect_states``. The
scorer then judges the example from those files alone (``scorer.score_attempt``).

- **OntoKin**: ``instantiate``, ``replace`` and ``edit`` of the concise interface, each with the accepted revision
  that the previous answer gave.
- **Blender/Python**: ``write`` of the whole design (``assembly.py``), then ``build`` and ``submit``; the design text
  is the route's own generator's (``routes/blender/designs.py``), changed line by line as each step says.

The one step that no route can carry out, ``synthetic_invalid_state``, is made here from a delivered GLB and is marked
in the record. No example uses a scored variant. The record holds, for each route and example, the scorer's verdicts,
its findings, and whether the example passed or failed as it declares, for its declared reason.
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import struct
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
SCOPE = HERE.parent
sys.path.insert(0, str(SCOPE / "runner"))
import run_attempt as R  # noqa: E402

for p in (str(HERE), str(SCOPE / "assemblies"), str(SCOPE / "routes/ontokin"), str(R.BLENDER_ROUTE)):
    if p not in sys.path:
        sys.path.insert(0, p)
import designs  # noqa: E402
import geometry as G  # noqa: E402
import glb_reader  # noqa: E402
import reference  # noqa: E402  (the OntoKin route's scripted reference: its class names and value bindings)
import scorer  # noqa: E402

EXAMPLES = HERE / "practice-examples" / "EXAMPLES.json"


# -- a scripted MCP client of the attempt's own server --------------------------------------------------------------
class Client:
    def __init__(self, out: Path):
        server = json.loads((out / "mcp.json").read_text(encoding="utf-8"))["mcpServers"][R.SERVER]
        self.process = subprocess.Popen([server["command"], *server["args"]], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                        stderr=subprocess.DEVNULL, env=server["env"], cwd=str(out))
        self.n, self.calls = 0, []
        self.rpc("initialize", {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "c284-examples"}})

    def rpc(self, method: str, params: dict) -> dict:
        self.n += 1
        self.process.stdin.write((json.dumps({"jsonrpc": "2.0", "id": self.n, "method": method, "params": params}) + "\n").encode())
        self.process.stdin.flush()
        while True:
            line = self.process.stdout.readline()
            if not line:
                raise RuntimeError("the server closed its output")
            message = json.loads(line)
            if message.get("id") == self.n:
                return message

    def call(self, tool: str, arguments: dict) -> tuple[str, bool]:
        reply = self.rpc("tools/call", {"name": tool, "arguments": arguments})
        if "error" in reply:
            text, error = json.dumps(reply["error"]), True
        else:
            result = reply["result"]
            text = "\n".join(c.get("text", "") for c in result.get("content", []) if c.get("type") == "text")
            error = bool(result.get("isError"))
        self.calls.append({"index": len(self.calls), "tool": tool, "client_tool": f"mcp__{R.SERVER}__{tool}",
                           "arguments": arguments, "result": text, "is_error": error, "images": 0})
        return text, error

    def close(self):
        self.process.stdin.close()
        try:
            self.process.wait(60)
        except subprocess.TimeoutExpired:
            self.process.kill()


# -- the OntoKin route ------------------------------------------------------------------------------------------------
def ontokin_names(roles: list, how: str) -> dict:
    return {r: (r if how == "roles" else f"part_{i + 1:02d}") for i, r in enumerate(roles)}


def ontokin_values(assembly: str, role: str, cls: str, extra: dict) -> list:
    obj = reference.OBJECT[assembly]
    values = [{"param": p, "value": f"{obj}.{a}"} for p, a in G.BINDINGS[assembly][cls]]
    values += [{"param": k, "value": f"{v:g}"} for k, v in G.ROLES[assembly][role][1].items()]
    return values + [{"param": k, "value": reference.mm(v)} for k, v in extra.items()]


class OntoKinSteps:
    def __init__(self, client: Client, declaration: dict):
        self.c, self.d = client, declaration
        self.assembly = declaration["assembly"]
        self.obj = reference.OBJECT[self.assembly]
        text, _ = client.call("state", {})
        self.revision = json.loads(text)["accepted_revision"]
        self.ids = 0

    def send(self, tool: str, arguments: dict) -> tuple[str, bool]:
        self.ids += 1
        text, error = self.c.call(tool, {"request_id": f"example-{self.ids}", "expected_revision": self.revision, **arguments})
        try:
            self.revision = json.loads(text).get("accepted_revision") or self.revision
        except ValueError:
            pass
        return text, error

    def construct(self, step):
        roles = self.d["request"]["add"]
        for role, name in ontokin_names(roles, step["names"]).items():
            action = reference.instantiate(self.assembly, role)["arguments"]
            self.send("instantiate", dict(action, name=name))

    def replace(self, step):
        action = next(a for a in reference.task_actions(self.d) if a["operation"] == "replace")
        self.send("replace", action["arguments"])

    def add_beside(self, step):
        request = self.d["request"]
        role, new = request["replace"], request["with"]
        self.send("instantiate", {"assembly": self.obj, "component": reference.CLASS[new], "name": f"{role}_{new.split('-')[-1]}",
                                  "offset": [0, 0, 0], "set": ontokin_values(self.assembly, role, new, request.get("values", {}))})

    def shift(self, step):
        self.send("edit", {"set": [{"path": f"{self.obj}.{step['role']}.{step['param']}",
                                    "value": f"{self.obj}.{step['binding']} + {step['delta_mm']:g}[mm]"}]})

    def set(self, step):
        request = self.d["request"]
        value = request["preferred_mm" if step["value"] == "preferred" else "fallback_mm"]
        self.send("edit", reference.edit(self.assembly, request["set"], value, step["expect"])["arguments"])


# -- the Blender/Python route -----------------------------------------------------------------------------------------
class BlenderSteps:
    def __init__(self, client: Client, declaration: dict):
        self.c, self.d = client, declaration
        self.assembly = declaration["assembly"]
        self.text = designs.start(self.assembly, declaration["start"])["assembly.py"].decode("utf-8")

    def apply(self, text: str):
        self.text = text
        self.c.call("write", {"path": "assembly.py", "text": text})
        self.c.call("build", {})
        self.c.call("submit", {})

    @staticmethod
    def rekey(line: str, key: str) -> str:
        return re.sub(r'\("[a-z0-9_]+"', f'("{key}"', line, count=1)

    def line_of(self, role: str) -> str:
        found = [line for line in self.text.splitlines(keepends=True) if f'("{role}"' in line]
        assert len(found) == 1, (role, found)
        return found[0]

    def construct(self, step):
        roles = self.d["request"]["add"]
        text = designs.design(self.assembly, roles)
        for role, name in ontokin_names(roles, step["names"]).items():
            line = [line for line in text.splitlines(keepends=True) if f'("{role}"' in line][0]
            text = text.replace(line, self.rekey(line, name), 1)
        self.apply(text)

    def new_line(self) -> str:
        request = self.d["request"]
        role, new = request["replace"], request["with"]
        return self.rekey(designs.call(self.assembly, role, cls=new, extra=request.get("values", {})),
                          f"{role}_{new.split('-')[-1]}")

    def replace(self, step):
        self.apply(self.text.replace(self.line_of(self.d["request"]["replace"]), self.new_line(), 1))

    def add_beside(self, step):
        old = self.line_of(self.d["request"]["replace"])
        self.apply(self.text.replace(old, old + self.new_line(), 1))

    def shift(self, step):
        line = self.line_of(step["role"])
        binding = f"{step['param']}={step['binding']}"
        assert line.count(binding) == 1, (line, binding)
        self.apply(self.text.replace(line, line.replace(binding, f"{binding} + {step['delta_mm']:g}"), 1))

    def set(self, step):
        request = self.d["request"]
        name, value = request["set"], request["preferred_mm" if step["value"] == "preferred" else "fallback_mm"]
        pattern = re.compile(rf"^{re.escape(name)} = .*$", re.M)
        assert len(pattern.findall(self.text)) == 1, name
        self.apply(pattern.sub(f"{name} = {designs.number(value)}", self.text))


# -- the one step that no route can carry out ---------------------------------------------------------------------------
def flatten(raw: bytes, declaration: dict) -> tuple[bytes, list]:
    """The GLB with each part that the preferred value makes invalid flattened, at its centre, along each named axis."""
    document, binary = glb_reader.split(raw)
    binary = bytearray(binary)
    axes = {}
    for violation in declaration["recovery"]["violations_of_preferred"]:
        m = re.match(r"^(\w+): extent along ([XYZ])", violation)
        if m:
            axes.setdefault(m.group(1), set()).add("XYZ".index(m.group(2)))
    parts = glb_reader.read(raw)["parts"]
    expected = {role: declaration["expected_parts"][role] for role in axes}
    taken, _ = scorer.match(expected, [dict(p, **{"class": glb_reader.identity(p)["class"]}) for p in parts])
    done, meshes = [], {}
    for role, (part, distance) in taken.items():
        node = document["nodes"][part["node"]]
        if node.get("rotation", [0, 0, 0, 1]) != [0, 0, 0, 1] or node.get("scale", [1, 1, 1]) != [1, 1, 1] or "matrix" in node:
            raise ValueError("a part with a rotation or a scale: its local axes are not the world's")
        meshes[node["mesh"]] = role
        for primitive in document["meshes"][node["mesh"]]["primitives"]:
            accessor = document["accessors"][primitive["attributes"]["POSITION"]]
            view = document["bufferViews"][accessor["bufferView"]]
            stride, start = view.get("byteStride", 12), view.get("byteOffset", 0) + accessor.get("byteOffset", 0)
            points = [list(struct.unpack_from("<fff", binary, start + i * stride)) for i in range(accessor["count"])]
            for axis in axes[role]:
                centre = (min(p[axis] for p in points) + max(p[axis] for p in points)) / 2
                for p in points:
                    p[axis] = centre
            for i, p in enumerate(points):
                struct.pack_into("<fff", binary, start + i * stride, *p)
            for key in ("min", "max"):
                if key in accessor:
                    accessor[key] = [min(p[a] for p in points) if key == "min" else max(p[a] for p in points) for a in range(3)]
        done.append({"role": role, "axes": "".join("XYZ"[a] for a in sorted(axes[role])), "matched_at_mm": round(distance, 4)})
    others = [n for n in document["nodes"] if n.get("mesh") in meshes and n not in
              [document["nodes"][t[0]["node"]] for t in taken.values()]]
    if others:
        raise ValueError("a flattened mesh is shared with a part that must stay")
    text = json.dumps(document, separators=(",", ":")).encode()
    text += b" " * (-len(text) % 4)
    binary += b"\0" * (-len(binary) % 4)
    body = struct.pack("<II", len(text), 0x4E4F534A) + text + struct.pack("<II", len(binary), 0x004E4942) + bytes(binary)
    return b"glTF" + struct.pack("<II", 2, 12 + len(body)) + body, done


def insert_synthetic(out: Path, declaration: dict) -> dict:
    states = sorted(p for p in (out / "states").iterdir() if p.is_dir())
    final = states[-1]
    raw, done = flatten((final / "delivery.glb").read_bytes(), declaration)
    for directory in reversed(states[1:]):          # renumber 001.. upward by one, to make room at 001
        directory.rename(directory.with_name(f"{int(directory.name) + 1:03d}"))
    target = out / "states" / "001"
    target.mkdir()
    (target / "delivery.glb").write_bytes(raw)
    sidecar = out / "states" / f"{len(states):03d}" / "delivery.semantic.json"
    if sidecar.is_file():
        shutil.copy(sidecar, target / "delivery.semantic.json")
    return {"index": 1, "made_from": f"the final state ({final.name}, now {len(states):03d})", "flattened": done,
            "glb_sha256": hashlib.sha256(raw).hexdigest(),
            "why": "both routes refuse the preferred value, so no route can deliver this state; it is made from the final "
                   "state's GLB, the parts that the value makes invalid flattened at their centre along the declared axes"}


# -- one example on one route -----------------------------------------------------------------------------------------
def run_example(example: dict, route: str, out: Path) -> dict:
    declaration = scorer.declaration_of(example["task"])
    entry = R.task_entry(example["task"])
    assert entry["set"] == "practice", example["task"]
    inputs = R.verify_inputs(route, example["task"])
    out.mkdir(parents=True)
    R.prepare(route, inputs, out, R.pinned_blender(), str(R.ROOT / ".venv/bin/python"), "EXMP")
    started = time.monotonic()
    client = Client(out)
    try:
        steps = (OntoKinSteps if route == "ontokin" else BlenderSteps)(client, declaration)
        for step in example["steps"]:
            if step["op"] != "synthetic_invalid_state":
                getattr(steps, step["op"])(step)
    finally:
        client.close()
    R.write_json(out / "calls.json", client.calls)
    states = R.collect_states(route, out)
    synthetic = insert_synthetic(out, declaration) if any(s["op"] == "synthetic_invalid_state" for s in example["steps"]) else None
    result = scorer.score_attempt(out, example["task"])
    failing = example.get("fails")
    if example["expect"] == "pass":
        as_declared = result["passed"] and (declaration["kind"] != "recovery" or result["mechanism"]["mechanism"] == "route")
        why = None
    else:
        verdict = failing["verdict"]
        hits = [f for f in result.get("findings", {}).get(verdict, []) if f.startswith(failing["finding"]) or failing["finding"] in f]
        sibling_ok = True
        if failing.get("sibling"):
            entry_s = next((s for s in result.get("siblings", []) if s["sibling"] == failing["sibling"]), None)
            sibling_ok = entry_s is not None and not entry_s["geometry_kept"]
        as_declared = result["verdicts"].get(verdict) == "fail" and bool(hits) and sibling_ok
        why = {"verdict": verdict, "state": result["verdicts"].get(verdict), "measurement": hits}
    return {"route": route, "example": example["id"], "task": example["task"], "test": example["test"],
            "expect": example["expect"], "reason": example["reason"], "as_declared": as_declared, "failed_for": why,
            "verdicts": result["verdicts"], "passed": result["passed"], "findings": result.get("findings", {}),
            "missing_or_inconclusive": result.get("missing_or_inconclusive", {}),
            "mechanism": result.get("mechanism"), "siblings": result.get("siblings"),
            "largest_bounds_difference_mm": result.get("largest_bounds_difference_mm"),
            "calls": [{k: c[k] for k in ("tool", "is_error")} for c in client.calls],
            "accepted_states": len(states) + (1 if synthetic else 0), "synthetic_state": synthetic,
            "state_glb_sha256": [hashlib.sha256((d / "delivery.glb").read_bytes()).hexdigest()
                                 for d in sorted((out / "states").iterdir())],
            "seconds": round(time.monotonic() - started, 2)}


def label(text: str) -> str:
    import tempfile
    for old, new in sorted({tempfile.gettempdir(): "<tmp>", str(Path(tempfile.gettempdir()).resolve()): "<tmp>",
                            str(R.ROOT): "<checkout>"}.items(), key=lambda kv: -len(kv[0])):
        text = text.replace(old, new)
    return R.scrub(text.encode("utf-8")).decode("utf-8")


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--record", type=Path, required=True)
    parser.add_argument("--only", help="one example identifier (a development run; no record is written)")
    args = parser.parse_args(argv)
    out = args.out.resolve()
    if out.exists() or not R.outside(out):
        raise SystemExit("the output directory must be new and lie outside the checkout")
    examples = json.loads(EXAMPLES.read_text(encoding="utf-8"))["examples"]
    if args.only:
        examples = [e for e in examples if e["id"] == args.only]
    rows = []
    for example in examples:
        for route in R.ROUTES:
            row = run_example(example, route, out / route / example["id"])
            rows.append(row)
            print(json.dumps({k: row[k] for k in ("route", "example", "expect", "as_declared", "verdicts", "seconds")}), flush=True)
    revision = subprocess.run(["git", "rev-parse", "HEAD"], cwd=R.ROOT, capture_output=True, text=True).stdout.strip()
    sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
    record = {"schema": "ontokin.c284.scorer-tests/1", "task": "TASK-017", "requirements": ["REQ-008", "REQ-013"],
              "code_revision": revision,
              "uncommitted_at_run": subprocess.run(["git", "status", "--porcelain", "--", str(SCOPE)], cwd=R.ROOT,
                                                   capture_output=True, text=True).stdout.splitlines(),
              "scorer": scorer.SCORER_VERSION,
              "files_sha256": {name: sha(HERE / name) for name in ("scorer.py", "glb_reader.py", "practice_examples.py",
                                                                    "practice-examples/EXAMPLES.json", "test_scorer.py")},
              "blender_executable_sha256": sha(R.pinned_blender()),
              "examples": len(examples), "cases": len(rows),
              "all_as_declared": all(r["as_declared"] for r in rows), "rows": rows}
    if not args.only:
        args.record.write_text(label(json.dumps(record, indent=1, ensure_ascii=False)) + "\n", encoding="utf-8")
    print(json.dumps({"cases": len(rows), "all_as_declared": record["all_as_declared"],
                      "not_as_declared": [(r["route"], r["example"]) for r in rows if not r["as_declared"]]}, indent=1))
    return 0 if record["all_as_declared"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
