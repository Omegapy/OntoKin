"""Discovery catalog of ``parametric-0.1``: construction-0.1's catalog plus the eight constructors."""
from __future__ import annotations

import copy
import hashlib
import json

from . import DESTINATION, PROFILE

SPEC = "docs/engineering/parametric-geometry/SPECIFICATION.md"
CONSTRUCTORS = (
    ("knot", "knot(String, Vec3<Length>, String) -> Knot",
     ["name: a-z, 0-9, '-'", "position in the profile plane (z = 0), |x|, |y| <= 8 m",
      "joint 'smooth', 'sharp' or 'bounded' (bounded: the smooth tangent limited so a segment between bounded ends stays within its end knots' range)"],
     'knot("crown", vec3(316[mm], 0[m], 0[m]), "smooth")'),
    ("cubic_profile", "cubic_profile(String, Knot, Knot, ...) -> CubicProfile",
     ["closure 'open' (2 to 64 knots) or 'closed' (3 to 64)", "unique knot names", "knots at least 0.1 mm apart"],
     'cubic_profile("closed", knot(...), knot(...), knot(...))'),
    ("section", "section(String, Length, CubicProfile[, String]) -> Section",
     ["|station| <= 8 m", "the profile in the plane z = station",
      "optional joint 'smooth' (default) or 'bounded' (the across-section tangent limited the same way), "
      "'knotwise' (inner section: each knot limited by its own handles only, so a sloping line keeps its tangent "
      "beside an unrelated level run) or 'square' (first or last section: reaches the end square to the station "
      "axis, so a mirrored loft closes smoothly on its plane)"],
     'section("front", 0[m], cubic_profile("open", ...), "bounded")'),
    ("opening", "opening(String, String, String, String, String) -> Opening",
     ["name, first and last section, first and last knot", "between inner sections and knots, in order"],
     'opening("window", "mid-front", "mid-back", "inner-left", "inner-right")'),
    ("material", "material(String, Color, Real, Real) -> Material",
     ["opaque base color", "metallic and roughness in [0, 1]"], 'material("rubber", rgba(0.05, 0.05, 0.05, 1), 0.0, 0.9)'),
    ("revolve", "revolve(String, String, CubicProfile, Int, Int, Material) -> Geometry",
     ["kind 'closed_solid' (closed profile) or 'open_surface' (open profile)", "about the part's +Y axis",
      "every knot x >= 1 mm", "angular_steps 8 to 512", "segment_divisions 1 to 64"],
     'revolve("tire", "closed_solid", cubic_profile("closed", ...), 96, 8, material(...))'),
    ("section_loft", "section_loft(String, String, String, Int, Int, Material, Section, Section, ..., Opening, ...) -> Geometry",
     ["kind 'closed_solid' or 'open_surface'", "caps 'none', 'first', 'last' or 'both'", "2 to 32 sections, stations increasing",
      "0 to 8 openings", "divisions 1 to 64"],
     'section_loft("panel", "open_surface", "none", 8, 8, material(...), section(...), section(...))'),
    ("mirror", "mirror(String, Geometry, String, String, String) -> Geometry",
     ["an open_surface section_loft", "plane 'yz', 'xz' or 'xy'", "a boundary in the plane", "join 'smooth' or 'sharp'"],
     'mirror("roof", section_loft(...), "yz", "centre", "smooth")'),
)


def catalog(linked_program=None, check=None) -> dict:
    from ..construction_catalog import catalog as construction_catalog
    result = copy.deepcopy(construction_catalog(linked_program=linked_program, check=check, profile="construction-0.1"))
    for item in result["items"]:
        item["inherited_from"] = item.get("id")
        item["profile"] = PROFILE
    for name, signature, domains, example in CONSTRUCTORS:
        result["items"].append({
            "id": f"{PROFILE}/builtin/{name}", "kind": "builtin", "name": name, "capability": "parametric_geometry",
            "signature": signature, "description": "Constructor of the experimental parametric representation; positional.",
            "domains": domains, "defaults": {}, "effects": ["pure value construction"], "examples": [example],
            "available_levels": ["represented", "constructed", "evaluated", "delivered"],
            "availability": "experimental", "specification": SPEC, "result_type": signature.rsplit(" ", 1)[1],
            "profile": PROFILE})
    result["profile"] = PROFILE
    result["delivery_targets"] = [DESTINATION]
    result.pop("revision", None)
    result["revision"] = "sha256:" + hashlib.sha256(
        json.dumps(result, sort_keys=True, separators=(",", ":"), default=str).encode("utf-8")).hexdigest()
    return result
