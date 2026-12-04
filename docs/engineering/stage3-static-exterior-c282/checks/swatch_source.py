"""The swatch set of the exterior's materials (C282, TASK-015, REQ-007).

    .venv/bin/python -B docs/engineering/stage3-static-exterior-c282/checks/swatch_source.py [--check]

Writes ``examples/authoring/exterior-material-set/main.ok`` and its ``bundle.json``: one swatch for each material of
the documented subset (``SUBSET``; the parametric specification's section 11 and the help topic ``materials``), in
the order of that list, as rings of revolution standing on the floor 0.3 m apart. The ring is the ``Swatch`` class of
C277's ``examples/authoring/material-set``, which keeps its bytes; each factor is authored on its object. The paint
swatch carries the car's default paint.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[4]
PROJECT = ROOT / "examples/authoring/exterior-material-set"
C277 = ROOT / "examples/authoring/material-set/main.ok"

# name: (base color, metallic, roughness); the order of the help topic `materials`.
SUBSET = {
    "paint": ("rgba(0.1, 0.22, 0.42, 1)", "0.0", "0.35"),
    "glass": ("rgba(0.04, 0.06, 0.08, 1)", "0.0", "0.05"),
    "lamp-clear": ("rgba(0.92, 0.92, 0.86, 1)", "0.0", "0.1"),
    "lamp-red": ("rgba(0.7, 0.05, 0.04, 1)", "0.0", "0.15"),
    "rubber": ("rgba(0.05, 0.05, 0.05, 1)", "0.0", "0.9"),
    "chrome": ("rgba(0.9, 0.9, 0.92, 1)", "1.0", "0.15"),
}

HEADER = """ontokin "0.2";
module ExteriorMaterialSet @ "exterior-material-set";
profile "parametric-0.1";

// C282 TASK-015 (REQ-007): the swatch set of the static exterior's materials, one ring for each material of the
// documented subset (the parametric specification's section 11; the help topic `materials`): paint (the car's default
// paint), glass, lamp-clear, lamp-red, rubber and chrome. Every material is opaque with three factors; the glazing's
// glass is opaque. The ring is the Swatch class of C277's material set. Written by
// docs/engineering/stage3-static-exterior-c282/checks/swatch_source.py.

"""


def swatch_class() -> str:
    text = C277.read_text(encoding="utf-8")
    match = re.search(r"^public class Swatch @ \"swatch\" \{\n.*?^\}\n", text, re.M | re.S)
    if not match:
        raise SystemExit("C277's Swatch class was not found")
    return match.group(0)


def source() -> str:
    objects = []
    for i, (name, (color, metallic, roughness)) in enumerate(SUBSET.items()):
        x = round(0.3 * (i - (len(SUBSET) - 1) / 2), 3)
        objects.append(f'    object {name.replace("-", "_")} @ "{name}": Swatch {{\n'
                       f"        placement = pose(world, vec3({x}[m], 0[m], 0[m]), quat(1, 0, 0, 0));\n"
                       f'        material_name = "{name}";\n'
                       f"        color = {color};\n"
                       f"        metallic = {metallic};\n"
                       f"        roughness = {roughness};\n"
                       "    }\n")
    return (HEADER + swatch_class() + "\nscene ExteriorMaterialSet @ \"exterior-material-set\" {\n    duration = 1[s];\n"
            "    gravity = vector(world, 0[m/s^2], -9.81[m/s^2], 0[m/s^2]);\n" + "".join(objects) + "}\n")


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--check", action="store_true", help="report files that differ from the generator's output")
    args = parser.parse_args(argv)
    text = source()
    bundle = {"schema_version": "ontokin.bundle/0.1", "entry": {"filename": "main.ok", "source": text}, "modules": []}
    files = {PROJECT / "main.ok": text, PROJECT / "bundle.json": json.dumps(bundle, indent=1, ensure_ascii=False) + "\n"}
    stale = []
    for path, content in files.items():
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
