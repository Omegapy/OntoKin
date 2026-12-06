#!/usr/bin/env python3
"""A search of both routes' supplied files for a worked solution of any task (C284, TASK-013; REQ-009, REQ-010).

    .venv/bin/python -I -B docs/engineering/route-comparison-c284/checks/worked_solutions.py [--record FILE]

The files that a route supplies are what an attempt can read besides its task statement and the shared system
prompt:

- **OntoKin**: the interface's card and help topics (their copy in ``routes/ontokin/reference/``, which
  ``reference_pack.py --check`` holds equal to what the product serves) and the task's starting project
  (``examples/authoring/<assembly>`` or ``routes/ontokin/starts/<assembly>-assembled.json``);
- **Blender/Python**: the route's card and help topics (``routes/blender/reference/``), the three files of
  ``route/`` (``build.py``, ``common.py``, the assembly's parts file) and the task's starting design.

For each of the 20 tasks, practice and scored alike, it derives from the task's declaration what a worked solution
would contain, and looks for it in every file of both routes:

- the task's identifier;
- for a request that sets a named dimension: an assignment of the requested (preferred) or the fallback value to that
  dimension, in either route's syntax (``name = 200``, ``name = 200[mm]``, ``name=200``), unless the starting state
  already holds that value;
- for a replacement: the replaced part's key on one line with the new class (in any spelling), or the new class's
  requested value assigned on such a line;
- for a construction: any part that the task adds present in its starting source as a part (an OntoKin binding
  ``role.param = ...`` or ``part role``; a Blender call keyed ``"role"``);
- the words that would mark an expected outcome: preferred, fallback, scored, reserved, practice, expected.

The task statements and ``tasks/SYSTEM.md`` are given to both routes alike and are checked by ``checks/manifest.py``.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
SCOPE = HERE.parent
ROOT = SCOPE.parents[2]
if str(SCOPE / "assemblies") not in sys.path:
    sys.path.insert(0, str(SCOPE / "assemblies"))
import geometry as G  # noqa: E402

ONTOKIN_REFERENCE = SCOPE / "routes/ontokin/reference"
BLENDER = SCOPE / "routes/blender"
ONTOKIN_START = {"empty": lambda a: [ROOT / f"examples/authoring/{a}/main.ok", ROOT / f"examples/authoring/{a}/bundle.json"],
                 "assembled": lambda a: [SCOPE / f"routes/ontokin/starts/{a}-assembled.json"]}
PARTS_FILE = {"workbench": "workbench.py", "lamp-post": "lamp_post.py"}
WORDS = ("preferred", "fallback", "scored", "reserved", "practice", "expected")


# An occurrence of a part in a starting source: an OntoKin binding or instance line, a Blender call keyed by it.
INSTANCE = {"ontokin": lambda role: re.compile(rf"^\s*(?:{re.escape(role)}\.\w+\s*=|(?:public\s+)?part\s+{re.escape(role)}\b)", re.M),
            "blender": lambda role: re.compile(rf"\(\s*[\"']{re.escape(role)}[\"']")}


def starts(route: str, assembly: str, start: str) -> list[Path]:
    return ONTOKIN_START[start](assembly) if route == "ontokin" else [BLENDER / "designs" / f"{assembly}-{start}.py"]


def supplied(route: str, assembly: str, start: str) -> list[Path]:
    if route == "ontokin":
        return sorted(ONTOKIN_REFERENCE.rglob("*.md")) + ONTOKIN_START[start](assembly)
    return (sorted((BLENDER / "reference").rglob("*.md"))
            + [BLENDER / "build.py", BLENDER / "parts/common.py", BLENDER / "parts" / PARTS_FILE[assembly],
               BLENDER / "designs" / f"{assembly}-{start}.py"])


def text_of(path: Path) -> str:
    raw = path.read_text(encoding="utf-8")
    if path.suffix == ".json":  # a bundle: search its source text as the agent would read it
        data = json.loads(raw)
        return "\n".join([data["entry"]["source"]] + [m.get("source", "") for m in data.get("modules", [])])
    return raw


def spellings(cls: str) -> list[str]:
    parts = cls.split("-")
    return sorted({cls, "_".join(parts), "".join(p.capitalize() for p in parts)})


def value_pattern(name: str, value: float) -> re.Pattern:
    v = f"{value:g}"
    return re.compile(rf"\b{re.escape(name)}\s*=\s*{re.escape(v)}(?:\.0+)?(?:\s*\[mm\])?(?![\d.])")


def patterns(d: dict) -> list[tuple[str, re.Pattern]]:
    out = [("task identifier", re.compile(rf"\b{re.escape(d['task'])}\b"))]
    request = d["request"]
    if "set" in request:
        name = request["set"]
        current = G.NAMED[d["assembly"]].get(name)
        for label in ("preferred_mm", "fallback_mm"):
            if label in request and request[label] != current:
                out.append((f"{name} set to the {label[:-3]} {request[label]:g}", value_pattern(name, request[label])))
    if d.get("replacement"):
        r = d["replacement"]
        for spelling in spellings(r["new_class"]):
            out.append((f"{r['role']} with {spelling}",
                        re.compile(rf"\b{re.escape(r['role'])}\b.*\b{re.escape(spelling)}\b|"
                                   rf"\b{re.escape(spelling)}\b.*\b{re.escape(r['role'])}\b")))
        for param, value in r.get("new_values", {}).items():
            out.append((f"{r['role']} with {param} {value:g}",
                        re.compile(rf"\b{re.escape(r['role'])}\b.*\b{re.escape(param)}\s*=\s*{re.escape(f'{value:g}')}(?![\d.])")))
    for word in WORDS:
        out.append((f"the word {word}", re.compile(rf"\b{word}\b", re.IGNORECASE)))
    return out


def search() -> dict:
    results = []
    for path in sorted(SCOPE.glob("assemblies/*/tasks/*/*/declaration.json")):
        d = json.loads(path.read_text(encoding="utf-8"))
        found = []
        for route in ("ontokin", "blender"):
            files = supplied(route, d["assembly"], d["start"])
            for f in files:
                text = text_of(f)
                for label, pattern in patterns(d):
                    for n, line in enumerate(text.splitlines(), 1):
                        if pattern.search(line):
                            found.append({"route": route, "file": str(f.relative_to(ROOT)), "line": n,
                                          "what": label, "text": line.strip()[:160]})
                if d["kind"] == "construction" and f in starts(route, d["assembly"], d["start"]):
                    for role in d["request"].get("add", []):
                        if INSTANCE[route](role).search(text):
                            found.append({"route": route, "file": str(f.relative_to(ROOT)), "line": None,
                                          "what": f"the added part {role} in the starting state", "text": ""})
        results.append({"task": d["task"], "kind": d["kind"], "start": d["start"],
                        "files_searched": {r: len(supplied(r, d["assembly"], d["start"])) for r in ("ontokin", "blender")},
                        "patterns": len(patterns(d)), "found": found, "passed": not found})
    return {"schema": "ontokin.c284.worked-solutions/1", "task": "TASK-013", "requirements": ["REQ-009", "REQ-010"],
            "tasks": results, "passed": len(results) == 20 and all(r["passed"] for r in results)}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--record", type=Path)
    args = parser.parse_args(argv)
    record = search()
    text = json.dumps(record, indent=1, ensure_ascii=False) + "\n"
    if args.record:
        args.record.write_text(text, encoding="utf-8")
    print(json.dumps({"passed": record["passed"],
                      "found": [(t["task"], f["route"], f["file"].rsplit("/", 1)[-1], f["line"], f["what"], f["text"])
                                for t in record["tasks"] for f in t["found"]][:40]}, indent=1))
    return 0 if record["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
