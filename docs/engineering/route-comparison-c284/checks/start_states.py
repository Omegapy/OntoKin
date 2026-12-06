#!/usr/bin/env python3
"""The equivalence of both routes' starting states, for every task (C284, TASK-013; REQ-009).

    .venv/bin/python -I -B docs/engineering/route-comparison-c284/checks/start_states.py \
        --ontokin ../OntoKin-local/c284/ontokin-assembly-3 --blender ../OntoKin-local/c284/blender-route-2 \
        [--record docs/engineering/route-comparison-c284/evidence/START-STATES.json]

It depends on neither route's builder. It reads what each route delivered for each starting state (the OntoKin
route's export, ``<assembly>/states/<state>/delivery.glb``; the Blender route's build,
``starts/<assembly>-<state>-1/output/assembly.glb``) with the comparison's own GLB reader, and the starting sources
as text (the OntoKin bundle's scene object; the Blender design, through Python's ``ast``). For each starting state it
finds:

- **the same parts**: the same number of parts on both routes, each part of the specification's state present on
  both with its class;
- **the same placements**: each part's place on both routes within 0.5 mm of the specification's, and its bounds and
  base bounds within 0.05 mm of the specification's and of the other route's (the protocol's identity tolerance);
- **the same dimensions**: the named dimensions with the same values on both routes and equal to the
  specification's, and each part's parameters bound to the same named or derived values (or the same literal).

Each delivered GLB must be the one that the route's own record names for that state (``ONTOKIN-ASSEMBLY.json``,
``BLENDER-ROUTE.json``), and each task's entry records the SHA-256 of the starting source that the runner will
verify. The tolerances are the protocol's (PROTOCOL.md, section 6).
"""
from __future__ import annotations

import argparse
import ast
import hashlib
import json
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
SCOPE = HERE.parent
ROOT = SCOPE.parents[2]
for p in (str(SCOPE / "scorer"), str(SCOPE / "assemblies")):
    if p not in sys.path:
        sys.path.insert(0, p)
import geometry as G  # noqa: E402
import glb_reader  # noqa: E402

PLACE_MM = 0.5
BOUNDS_MM = 0.05
ONTOKIN_START = {"workbench": {"empty": ROOT / "examples/authoring/workbench/bundle.json",
                               "assembled": SCOPE / "routes/ontokin/starts/workbench-assembled.json"},
                 "lamp-post": {"empty": ROOT / "examples/authoring/lamp-post/bundle.json",
                               "assembled": SCOPE / "routes/ontokin/starts/lamp-post-assembled.json"}}
BLENDER_START = {a: {s: SCOPE / f"routes/blender/designs/{a}-{s}.py" for s in ("empty", "assembled")} for a in G.NAMED}
OBJECT = {"workbench": "workbench", "lamp-post": "lamp_post"}
FUNCTION_CLASS = {"top": "top", "leg": "leg", "leg_tapered": "leg-tapered", "rail_long": "rail-long",
                  "rail_short": "rail-short", "shelf": "shelf", "base": "base", "pole": "pole", "crossbar": "crossbar",
                  "lantern": "lantern", "lantern_cone": "lantern-cone"}
NUMBER = re.compile(r"^(-?[0-9.]+)(?:\[mm\])?$")


def sha256(path: Path) -> str:
    return "sha256:" + hashlib.sha256(path.read_bytes()).hexdigest()


def number(text: str):
    m = NUMBER.match(text.strip())
    return float(m.group(1)) if m else None


def ontokin_source(path: Path, assembly: str) -> dict:
    """The scene object's named dimensions and each part's parameter bindings, read from the bundle's text."""
    source = json.loads(path.read_text(encoding="utf-8"))["entry"]["source"]
    obj = OBJECT[assembly]
    start = source.index(f"object {obj} @")
    body = source[source.index("{", start) + 1:source.index("\n    }", start)]
    named, bindings = {}, {}
    for line in body.splitlines():
        line = line.strip().rstrip(";")
        if " = " not in line:
            continue
        left, right = (s.strip() for s in line.split(" = ", 1))
        if "." in left:
            role, param = left.split(".", 1)
            if param == "offset":
                continue
            value = right.split(".", 1)[1] if right.startswith(obj + ".") else number(right)
            bindings.setdefault(role, {})[param] = value
        elif left in G.NAMED[assembly]:
            named[left] = number(right)
    return {"named": named, "bindings": bindings}


def blender_source(path: Path) -> dict:
    """The design's named dimensions and each part call's bindings, read with ``ast`` (nothing is executed)."""
    tree = ast.parse(path.read_text(encoding="utf-8"))
    named, bindings, functions = {}, {}, {}
    for node in tree.body:
        if not (isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name)):
            continue
        name = node.targets[0].id
        if isinstance(node.value, ast.Constant) and isinstance(node.value.value, (int, float)):
            named[name] = float(node.value.value)
        elif name == "PARTS" and isinstance(node.value, ast.List):
            for call in node.value.elts:
                key = call.args[0].value
                functions[key] = call.func.id
                b = {}
                for kw in call.keywords:
                    v = kw.value
                    if isinstance(v, ast.Name):
                        b[kw.arg] = v.id
                    elif isinstance(v, ast.UnaryOp) and isinstance(v.op, ast.USub):
                        b[kw.arg] = -float(v.operand.value)
                    else:
                        b[kw.arg] = float(v.value)
                bindings[key] = b
    return {"named": named, "bindings": bindings, "functions": functions}


def max_diff(a, b) -> float:
    return max(abs(x - y) for u, v in zip(a, b) for x, y in zip(u, v))


def match(expected: dict, parts: list) -> dict:
    """Each expected role to the nearest delivered part of its class, each part used once."""
    pairs = sorted((sum((x - y) ** 2 for x, y in zip(e["place"], p["place"])), role, i)
                   for role, e in expected.items() for i, p in enumerate(parts) if p["class"] == e["class"])
    taken, used = {}, set()
    for _, role, i in pairs:
        if role not in taken and i not in used:
            taken[role] = parts[i]
            used.add(i)
    return taken


def delivered(path: Path) -> tuple[list, str]:
    raw = path.read_bytes()
    parts = []
    for p in glb_reader.read(raw)["parts"]:
        ident = glb_reader.identity(p)
        parts.append({**p, "class": ident["class"], "key": ident["key"], "carrier": ident["route"]})
    return parts, "sha256:" + hashlib.sha256(raw).hexdigest()


def compare_state(assembly: str, state: str, ontokin_dir: Path, blender_dir: Path, ok_record: dict,
                  bl_record: dict) -> dict:
    findings = []
    expected = G.state(assembly, G.NAMED[assembly], G.assembled_roles(assembly)) if state == "assembled" else {}
    routes = {"ontokin": ontokin_dir / assembly / "states" / state / "delivery.glb",
              "blender": blender_dir / "starts" / f"{assembly}-{state}-1" / "output" / "assembly.glb"}
    recorded = {"ontokin": ok_record["assemblies"][assembly]["states"][state]["glb_sha256"],
                "blender": bl_record["starts"][f"{assembly}-{state}"]["builds"][0]["glb_sha256"]}
    read, glb = {}, {}
    for route, path in routes.items():
        read[route], glb[route] = delivered(path)
        if glb[route].split(":")[-1] != str(recorded[route]).split(":")[-1]:
            findings.append(f"{route}: the GLB read is not the one its route's record names")
        if len(read[route]) != len(expected):
            findings.append(f"{route}: {len(read[route])} parts where the specification has {len(expected)}")
    taken = {route: match(expected, read[route]) for route in routes}
    worst = {"place_vs_specification": 0.0, "bounds_vs_specification": 0.0, "bounds_between_routes": 0.0}
    for role, e in expected.items():
        got = {route: taken[route].get(role) for route in routes}
        for route, p in got.items():
            if p is None:
                findings.append(f"{route}: {role} ({e['class']}) is missing")
                continue
            dp = max(abs(a - b) for a, b in zip(p["place"], e["place"]))
            db = max(max_diff(p["bounds"], e["bounds"]), max_diff(p["base_bounds"], e["base_bounds"]))
            worst["place_vs_specification"] = max(worst["place_vs_specification"], dp)
            worst["bounds_vs_specification"] = max(worst["bounds_vs_specification"], db)
            if dp > PLACE_MM:
                findings.append(f"{route}: {role} is {dp:.4f} mm from its place")
            if db > BOUNDS_MM:
                findings.append(f"{route}: {role}'s bounds differ by {db:.4f} mm from the specification's")
        if got["ontokin"] is not None and got["blender"] is not None:
            d = max(max_diff(got["ontokin"]["bounds"], got["blender"]["bounds"]),
                    max_diff(got["ontokin"]["base_bounds"], got["blender"]["base_bounds"]))
            worst["bounds_between_routes"] = max(worst["bounds_between_routes"], d)
            if d > BOUNDS_MM:
                findings.append(f"{role}: the routes' bounds differ by {d:.4f} mm")
    sources = {"ontokin": ontokin_source(ONTOKIN_START[assembly][state], assembly),
               "blender": blender_source(BLENDER_START[assembly][state])}
    for route, s in sources.items():
        if s["named"] != {k: float(v) for k, v in G.NAMED[assembly].items()}:
            findings.append(f"{route}: the named dimensions differ from the specification's")
    if set(sources["ontokin"]["bindings"]) != set(expected) or set(sources["blender"]["bindings"]) != set(expected):
        findings.append("the starting sources do not hold exactly the specification's parts")
    for role in expected:
        a, b = sources["ontokin"]["bindings"].get(role), sources["blender"]["bindings"].get(role)
        if a != b:
            findings.append(f"{role}: the parameters are bound differently ({a} against {b})")
        fn = sources["blender"]["functions"].get(role)
        if fn is not None and FUNCTION_CLASS.get(fn) != expected[role]["class"]:
            findings.append(f"{role}: the Blender design calls {fn} for class {expected[role]['class']}")
    return {"assembly": assembly, "state": state, "parts": len(expected),
            "glb_sha256": glb, "worst_mm": {k: round(v, 6) for k, v in worst.items()},
            "named_dimensions_equal": sources["ontokin"]["named"] == sources["blender"]["named"],
            "bindings_equal": sources["ontokin"]["bindings"] == sources["blender"]["bindings"],
            "findings": findings, "passed": not findings}


def tasks() -> list:
    out = []
    for path in sorted(SCOPE.glob("assemblies/*/tasks/*/*/declaration.json")):
        d = json.loads(path.read_text(encoding="utf-8"))
        out.append({"task": d["task"], "assembly": d["assembly"], "kind": d["kind"], "start": d["start"]})
    return out


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--ontokin", type=Path, required=True)
    parser.add_argument("--blender", type=Path, required=True)
    parser.add_argument("--record", type=Path)
    args = parser.parse_args(argv)
    ok_record = json.loads((SCOPE / "evidence/ONTOKIN-ASSEMBLY.json").read_text(encoding="utf-8"))
    bl_record = json.loads((SCOPE / "evidence/BLENDER-ROUTE.json").read_text(encoding="utf-8"))
    states = {f"{a}-{s}": compare_state(a, s, args.ontokin.resolve(), args.blender.resolve(), ok_record, bl_record)
              for a in G.NAMED for s in ("empty", "assembled")}
    per_task = []
    for t in tasks():
        key = f"{t['assembly']}-{t['start']}"
        per_task.append({**t, "state": key,
                         "ontokin_start": {"file": str(ONTOKIN_START[t["assembly"]][t["start"]].relative_to(ROOT)),
                                           "sha256": sha256(ONTOKIN_START[t["assembly"]][t["start"]])},
                         "blender_start": {"file": str(BLENDER_START[t["assembly"]][t["start"]].relative_to(ROOT)),
                                           "sha256": sha256(BLENDER_START[t["assembly"]][t["start"]]),
                                           "closure_source_revision": bl_record["starts"][key]["source_revision"]},
                         "passed": states[key]["passed"]})
    record = {"schema": "ontokin.c284.start-states/1", "task": "TASK-013", "requirements": ["REQ-009"],
              "tolerance_mm": {"place": PLACE_MM, "bounds": BOUNDS_MM},
              "inputs": {"ontokin": "<ontokin-assembly-3>", "blender": "<blender-route-2>",
                         "ontokin_record": "evidence/ONTOKIN-ASSEMBLY.json", "blender_record": "evidence/BLENDER-ROUTE.json"},
              "states": states, "tasks": per_task,
              "passed": all(s["passed"] for s in states.values()) and len(per_task) == 20}
    text = json.dumps(record, indent=1, ensure_ascii=False) + "\n"
    if args.record:
        args.record.write_text(text, encoding="utf-8")
    print(json.dumps({"passed": record["passed"], "states": {k: (v["passed"], v["worst_mm"], v["findings"][:3])
                                                             for k, v in states.items()}}, indent=1))
    return 0 if record["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
