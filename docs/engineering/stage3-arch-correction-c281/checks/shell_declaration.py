"""The shape rows of the corrected shell, computed from its named dimensions (C280, TASK-022; C281 uses this copy unchanged but for this line).

``declaration(sidecar, dims)`` returns what ``tools/parametric_shape_check.py`` judges on the whole shell:

- rows E1, E2, B1, B2 and S1 exactly as C279 judged them, from C279's unchanged
  ``docs/engineering/stage3-first-shell-c279/checks/shell_declaration.py`` (loaded by path);
- the outline rows O1 and O2 by the named physical regions of the task's requirements (nose, hood,
  windshield, roof, rear window, deck and tail), which together cover every interior section of the
  three lofts once;
- the closure rows G1, G2 and the closing span's self-intersection row at the nose's and the tail's
  closing ends, whose names come from the source (``nose-closure``, ``tail-closure``) and whose declared
  half gap is half of each component's ``closure_gap``.

``dims`` holds the evaluated named dimensions in metres, as C279's declaration reads them, and
``closure_gap`` (the components' declared slot). Every value judged is a declared source value, never a
measured one.

The form of DEC-010 is read from the cabin's sections in the sidecar. In the second form, where the
greenhouse is carried over the rear body, three of C279's rows follow the source (SHELL-CORRECTION.md
gives the reasons): the regions of the cabin and the rear body (``REGIONS_SECOND``); the roof's level run,
which starts at the rear joint in the cabin and has a second part over the rear body from ``rear-arch-4``
to the rear joint; and the rear body's at-most row, whose highest knots are now at the roof, so the
overall height replaces C279's 960 mm.
"""
from __future__ import annotations

import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
C279 = ROOT / "docs/engineering/stage3-first-shell-c279/checks/shell_declaration.py"

REGIONS = (
    ("nose", "front", ("bumper", "nose")),
    ("hood", "front", ("front-arch-0", "front-arch-1", "front-arch-2", "front-arch-3", "front-arch-4")),
    ("windshield", "cabin", ("windshield-high", "windshield-low")),
    ("roof", "cabin", ("roof-rear", "roof-front")),
    ("rear window", "cabin", ("rear-window-low", "rear-window-high")),
    ("deck", "rear", ("rear-arch-0", "rear-arch-1", "rear-arch-2", "rear-arch-3", "rear-arch-4")),
    ("tail", "rear", ("tail", "rear-bumper")),
)
REGIONS_SECOND = (
    ("nose", "front", ("bumper", "nose")),
    ("hood", "front", ("front-arch-0", "front-arch-1", "front-arch-2", "front-arch-3", "front-arch-4")),
    ("windshield", "cabin", ("windshield-high", "windshield-low")),
    ("roof", "cabin", ("roof-rear", "roof-front")),
    ("rear window", "rear", ("rear-arch-2", "rear-arch-3", "rear-arch-4")),
    ("deck", "rear", ("rear-arch-0", "rear-arch-1")),
    ("tail", "rear", ("tail", "rear-bumper")),
)
CLOSURES = (("nose closure", "front", "nose-closure"), ("tail closure", "rear", "tail-closure"))


def form(sidecar: dict, cabin_path: str) -> str:
    """first when the cabin holds the rear-window sections (DEC-010's first form), else second."""
    for obj in sidecar["objects"]:
        if obj.get("path") == cabin_path:
            names = [s["name"] for s in obj["geometry"]["source"]["sections"]]
            return "first" if "rear-window-low" in names else "second"
    raise ValueError(f"no cabin {cabin_path} in the sidecar")


def _c279():
    spec = importlib.util.spec_from_file_location("c279_shell_declaration", C279)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def declaration(sidecar: dict, dims: dict) -> dict:
    c279 = _c279()
    decl = c279.declaration(sidecar, dims)
    found = c279.components(sidecar)
    paths = {role: found[role][0] for role in ("front", "cabin", "rear")}
    shape = form(sidecar, paths["cabin"])
    decl["form"] = shape
    if shape == "second":
        runs = decl["runs"]
        roof = next(r for r in runs if r["name"].startswith("the roof's centre line"))
        roof["first_section"] = "rear-joint"
        runs.insert(runs.index(roof) + 1, dict(roof, name="the roof's centre line is level at the overall height over the rear body",
                                                 object=paths["rear"], first_section="rear-arch-4", last_section="rear-joint"))
        at_most = next(i for i, r in enumerate(runs) if r["name"].startswith("the rear body stays at or below its highest knot"))
        runs[at_most] = dict(runs[at_most], name="the rear body stays at or below the overall height (second form: its highest knots are at the roof)",
                             value_m=dims["overall_height"])
    regions = REGIONS_SECOND if shape == "second" else REGIONS
    decl["outline"] = {"regions": [{"name": name, "object": paths[role], "sections": list(sections)}
                                   for name, role, sections in regions]}
    decl["closures"] = [{"name": name, "object": paths[role], "section": section, "half_gap_m": dims["closure_gap"] / 2}
                        for name, role, section in CLOSURES]
    return decl
