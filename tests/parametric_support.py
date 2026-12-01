"""Shared helpers of the parametric-0.1 tests (C277)."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROFILE = "parametric-0.1"

HEADER = 'ontokin "0.2";\nmodule Probe @ "probe";\nprofile "parametric-0.1";\n'
SCENE = '''
scene Probe @ "probe" {{
    duration = 1[s];
    gravity = vector(world, 0[m/s^2], 0[m/s^2], 0[m/s^2]);
    object item @ "item": Item {{
        placement = pose(world, vec3(0[m], {y}[m], 0[m]), quat(1, 0, 0, 0));
    }}
}}
'''
RUBBER = 'material("rubber", rgba(0.05, 0.05, 0.05, 1), 0.0, 0.9)'
PAINT = 'material("paint", rgba(0.6, 0.1, 0.1, 1), 0.0, 0.45)'


def source(geometry: str, params: str = "", y: float = 0.5) -> str:
    return (HEADER + "\npublic class Item @ \"item\" {\n" + params + "    geometry = " + geometry + ";\n"
            "    appearance = rgba(0.5, 0.5, 0.5, 1);\n}\n" + SCENE.format(y=y))


def ring_geometry(steps=64, divisions=6, inner="203.2[mm]", outer="315.95[mm]", width="205[mm]",
                  kind="closed_solid", closure="closed", material=RUBBER, name="ring"):
    return (f'revolve("{name}", "{kind}", cubic_profile("{closure}",\n'
            f'        knot("bead-a", vec3({inner}, -{width} / 2, 0[m]), "sharp"),\n'
            f'        knot("shoulder-a", vec3({outer}, -{width} / 2 + 20[mm], 0[m]), "smooth"),\n'
            f'        knot("crown", vec3({outer} + 2[mm], 0[m], 0[m]), "smooth"),\n'
            f'        knot("shoulder-b", vec3({outer}, {width} / 2 - 20[mm], 0[m]), "smooth"),\n'
            f'        knot("bead-b", vec3({inner}, {width} / 2, 0[m]), "sharp")),\n'
            f'        {steps}, {divisions}, {material})')


def panel_geometry(openings: str = "", seg_div=6, sec_div=6, caps="none", kind="open_surface", name="panel"):
    def section(name_, z, bulge):
        return (f'section("{name_}", {z}[m], cubic_profile("open",\n'
                f'            knot("left", vec3(-0.3[m], 0[m], 0[m]), "smooth"),\n'
                f'            knot("inner-left", vec3(-0.1[m], {bulge}[m], 0[m]), "smooth"),\n'
                f'            knot("inner-right", vec3(0.1[m], {bulge}[m], 0[m]), "smooth"),\n'
                f'            knot("right", vec3(0.3[m], 0[m], 0[m]), "smooth")))')
    sections = ",\n        ".join(section(n, z, b) for n, z, b in (
        ("front", "0", "0.02"), ("mid-front", "0.2", "0.06"), ("mid-back", "0.4", "0.06"), ("back", "0.6", "0.02")))
    tail = (",\n        " + openings) if openings else ""
    return (f'section_loft("{name}", "{kind}", "{caps}", {seg_div}, {sec_div}, {PAINT},\n        {sections}{tail})')


def bundle(text: str, modules=()) -> dict:
    return {"schema_version": "ontokin.bundle/0.1", "entry": {"filename": "main.ok", "source": text},
            "modules": list(modules)}


def compile_source(text: str):
    from ontokin.bundle import load_bundle
    from ontokin import program_runtime
    return program_runtime.compile_program(load_bundle(bundle(text)), profile=PROFILE)


def validate(text: str, level="constructed", profile=PROFILE) -> dict:
    from ontokin.bundle import load_bundle
    from ontokin import program_runtime
    return program_runtime.validate_revision(load_bundle(bundle(text)), level=level, profile=profile)


def diagnostic_codes(result: dict) -> list:
    return [d["code"] for d in result["diagnostics"]]


def load_json(path) -> dict:
    return json.loads(Path(path).read_text(encoding="utf-8"))
