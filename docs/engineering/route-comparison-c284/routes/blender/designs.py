#!/usr/bin/env python3
"""The Blender/Python route's editable designs and starting closures (C284, TASK-012; REQ-009, REQ-018, REQ-024).

    .venv/bin/python -I -B docs/engineering/route-comparison-c284/routes/blender/designs.py [--check]

Writes, from the specifications (through ``assemblies/geometry.py``), ``designs/<assembly>-empty.py`` and
``designs/<assembly>-assembled.py``: an ordinary Python design with the assembly's named dimensions and derived values
as variables and its parts in ``PARTS``, each a call of a supplied part function with a key and the values bound to the
assembly's (the specification's "values bound to" column). The empty design lists no part.

``closure(assembly, design)`` is a starting closure as the route builds it: ``assembly.py`` (the design, which the
agent edits), ``route/build.py``, ``route/common.py`` and ``route/parts.py`` (the assembly's parts file), which the
agent may read. ``--check`` reports any design file that differs from what this writes.
"""
from __future__ import annotations

import argparse
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
SCOPE = HERE.parents[1]
ROOT = SCOPE.parents[2]
if str(SCOPE / "assemblies") not in sys.path:
    sys.path.insert(0, str(SCOPE / "assemblies"))
import geometry as G  # noqa: E402

DESIGNS = HERE / "designs"
PARTS_FILE = {"workbench": HERE / "parts/workbench.py", "lamp-post": HERE / "parts/lamp_post.py"}
FUNCTION = {"top": "top", "leg": "leg", "leg-tapered": "leg_tapered", "rail-long": "rail_long", "rail-short": "rail_short",
            "shelf": "shelf", "base": "base", "pole": "pole", "crossbar": "crossbar", "lantern": "lantern",
            "lantern-cone": "lantern_cone"}
IMPORTS = {"workbench": ("leg", "leg_tapered", "rail_long", "rail_short", "shelf", "top"),
           "lamp-post": ("base", "crossbar", "lantern", "lantern_cone", "pole")}
DERIVED = {
    "workbench": (("leg_length", "height - top_thickness"), ("span_x", "length - 2 * inset - leg_size"),
                  ("span_z", "depth - 2 * inset - leg_size"), ("inner_x", "span_x - leg_size"),
                  ("inner_z", "span_z - leg_size")),
    "lamp-post": (("crossbar_elevation", "base_height + pole_height"), ("mount", "crossbar_elevation + crossbar_size"),
                  ("station", "crossbar_length / 2 - lantern_margin")),
}
HEAD = {
    "workbench": ('"""The workbench design: its named dimensions, the values derived from them, and its parts.\n\n'
                  "Lengths are in millimetres. Y is up, X runs along the workbench's length, Z along its depth; the origin\n"
                  "is on the floor at the workbench's centre, and the front is the +Z side. The build makes one part for\n"
                  "each entry of PARTS; the part functions and their parameters are in route/parts.py.\n\"\"\"\n"),
    "lamp-post": ('"""The lamp post design: its named dimensions, the values derived from them, and its parts.\n\n'
                  "Lengths are in millimetres. Y is up, the pole stands on the Y axis, the crossbar runs along Z, and the\n"
                  "origin is on the floor at the pole's axis. The build makes one part for each entry of PARTS; the part\n"
                  "functions and their parameters are in route/parts.py.\n\"\"\"\n"),
}


def number(value: float) -> str:
    return f"{value:g}"


def call(assembly: str, role: str, cls: str | None = None, extra: dict | None = None) -> str:
    """One entry of PARTS: the part's function with its key and its values bound to the assembly's."""
    base_cls, fixed = G.ROLES[assembly][role]
    cls = cls or base_cls
    args = [f'"{role}"'] + [f"{p}={a}" for p, a in G.BINDINGS[assembly][cls]]
    args += [f"{k}={number(v)}" for k, v in fixed.items()] + [f"{k}={number(v)}" for k, v in (extra or {}).items()]
    return f"    {FUNCTION[cls]}({', '.join(args)}),\n"


def design(assembly: str, roles: list) -> str:
    text = HEAD[assembly] + f"from parts import {', '.join(IMPORTS[assembly])}\n\n# Named dimensions\n"
    for name, value in G.NAMED[assembly].items():
        text += f"{name} = {number(value)}\n"
    text += "\n# Derived values\n"
    for name, expr in DERIVED[assembly]:
        text += f"{name} = {expr}\n"
    text += "\n# The parts: one call of a part function for each part, with its key and its values\nPARTS = [\n"
    for role in roles:
        text += call(assembly, role)
    return text + "]\n"


def files() -> dict:
    out = {}
    for assembly in G.NAMED:
        out[DESIGNS / f"{assembly}-empty.py"] = design(assembly, [])
        out[DESIGNS / f"{assembly}-assembled.py"] = design(assembly, list(G.ROLES[assembly]))
    return out


def closure(assembly: str, design_text: str) -> dict[str, bytes]:
    return {"assembly.py": design_text.encode("utf-8"), "route/build.py": (HERE / "build.py").read_bytes(),
            "route/common.py": (HERE / "parts/common.py").read_bytes(), "route/parts.py": PARTS_FILE[assembly].read_bytes()}


def start(assembly: str, state: str) -> dict[str, bytes]:
    return closure(assembly, (DESIGNS / f"{assembly}-{state}.py").read_text(encoding="utf-8"))


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args(argv)
    stale = []
    for path, content in files().items():
        if (path.read_text(encoding="utf-8") if path.exists() else None) != content:
            stale.append(str(path.relative_to(ROOT)))
            if not args.check:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(content, encoding="utf-8")
    for path in stale:
        print(("stale: " if args.check else "wrote: ") + path)
    return 1 if args.check and stale else 0


if __name__ == "__main__":
    sys.exit(main())
