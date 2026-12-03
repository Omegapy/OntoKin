"""The shape rows of the corrected shell, computed from its named dimensions (C280, TASK-022).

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
CLOSURES = (("nose closure", "front", "nose-closure"), ("tail closure", "rear", "tail-closure"))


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
    decl["outline"] = {"regions": [{"name": name, "object": paths[role], "sections": list(sections)}
                                   for name, role, sections in REGIONS]}
    decl["closures"] = [{"name": name, "object": paths[role], "section": section, "half_gap_m": dims["closure_gap"] / 2}
                        for name, role, section in CLOSURES]
    return decl
