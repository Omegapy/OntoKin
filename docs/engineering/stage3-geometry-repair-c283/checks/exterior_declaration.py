"""The shape rows of the complete exterior, computed from its named dimensions (C283's copy of C282's, which keeps its bytes; C282, TASK-017; REQ-005, REQ-008).

``declaration(sidecar, dims)`` returns what ``tools/parametric_shape_check.py`` judges on the complete exterior. It is
this scope's adaptation of C281's ``checks/shell_declaration.py`` (and of C279's, which it loads), both of which
keep their bytes: C281 judged three bodies, the exterior has five panels (EXTERIOR-DESIGN.md, "The division").

``dims`` holds the evaluated named dimensions of the object ``car`` in metres, read back through ``inspect``
(``configurations.DIMENSIONS``), and ``closure_gap``, the closing components' declared slot. Every value judged is a
declared source value or a named dimension, never a measured one. The components are found in the sidecar by their
class keys (``front-bumper``, ``hood``, ``cabin``, ``rear-quarter``, ``rear-bumper``), whatever the parts are named.

- **E1**: the five panels' overall length, width, height and lowest point against ``wheelbase + front_overhang +
  rear_overhang``, ``body_width``, ``overall_height`` and ``ground_clearance``. The glazing is not in the envelope: it
  lies ``OUTSET`` above the roof by design (``mesh_rows.envelope_rows`` reports its top).
- **E2**: the roof's centre line level at the overall height over the cabin's prism (rear joint to roof-front) and over
  the rear greenhouse (rear-arch-4 to the rear joint); the cabin and the rear quarter at most the overall height; the
  hood, the front bumper and the rear bumper at most their highest knots (the cowl's 900 mm, the bumper section's
  820 mm, the rear-bumper section's 940 mm: literal heights of the shell); the floor's centre edge level at the
  ground clearance where every section of the run puts it there (the hood, the cabin and the rear quarter whole; the
  front bumper from the bumper to the nose; the rear bumper from the tail to the rear-bumper section); every panel
  within the half width; the front bumper ending at the overall length and the rear bumper starting at 0.
- **B1** (C279's paired form): the two boundaries whose neighbours have equal segment counts, the front end
  (``bumper``) and the rear joint (``rear-joint``). The cowl and the rear end are judged by SB's distance form
  (``mesh_rows``), as CRITERIA.md declares. B1 and S1 of each mirror are judged by the tool on every mirrored object.
- **B2**: the hood's ``front-arch`` at the front axle and the rear quarter's ``rear-arch`` at the rear axle, each
  centred at the hub height (``tire_radius``), with the crown clearance and the minimum clearance.
- **S1**: the extents of the five panels and the two closure strips about the centre plane.
- **O1, O2** by region, covering every interior section of the five panels once: the nose with its rounding section
  (front bumper), the hood (the front arch's five sections), the roof and the windshield (cabin), the rear window and
  the deck (rear quarter), the tail with its rounding section (rear bumper).
- **G1, G2** and the closing span's self-intersection at the nose's and the tail's closing ends, with the declared
  half gap ``closure_gap / 2``.
"""
from __future__ import annotations

PANELS = {"front": "front-bumper", "hood": "hood", "cabin": "cabin", "quarter": "rear-quarter", "rear": "rear-bumper"}
STRIP = "closure-strip"
HOOD_TOP_M = 0.900          # the cowl section's top (exterior_source.stations: lower(0.90, ...)), the hood's highest knot
FRONT_BUMPER_TOP_M = 0.820  # the bumper section's top, the front bumper's highest knot
REAR_BUMPER_TOP_M = 0.940   # the rear-bumper section's top, the rear bumper's highest knot
REGIONS = (
    ("nose", "front", ("nose", "nose-round")),
    ("hood", "hood", ("front-arch-0", "front-arch-1", "front-arch-2", "front-arch-3", "front-arch-4")),
    ("roof", "cabin", ("side-glass-rear", "side-glass-front", "roof-front")),
    ("windshield", "cabin", ("windshield-high", "windshield-low")),
    ("rear window", "quarter", ("rear-arch-2", "rear-arch-3", "rear-arch-4")),
    ("deck", "quarter", ("rear-arch-0", "rear-arch-1")),
    ("tail", "rear", ("tail-round", "tail")),
)
CLOSURES = (("nose closure", "front", "nose-closure"), ("tail closure", "rear", "tail-closure"))
PAIRED = (("front end: front bumper and hood at the bumper section", ("front", "bumper"), ("hood", "bumper")),
          ("rear joint: cabin and rear quarter at the rear joint", ("cabin", "rear-joint"), ("quarter", "rear-joint")))


def class_key(cls: str | None) -> str:
    return (cls or "").rsplit("/", 1)[-1]


def components(sidecar: dict) -> dict:
    """Each panel role's parametric object paths, and the closure strips', by class key."""
    found = {}
    for obj in sidecar["objects"]:
        if (obj.get("geometry") or {}).get("kind") != "parametric":
            continue
        key = class_key(obj.get("class"))
        for role, cls in PANELS.items():
            if key == cls:
                found.setdefault(role, []).append(obj["path"])
        if key == STRIP:
            found.setdefault("strips", []).append(obj["path"])
    return found


def declaration(sidecar: dict, dims: dict) -> dict:
    found = components(sidecar)
    missing = [role for role in PANELS if len(found.get(role, [])) != 1]
    if missing:
        raise ValueError(f"the exterior needs exactly one panel of each class; not so for {missing}: {found}")
    p = {role: found[role][0] for role in PANELS}
    length = dims["wheelbase"] + dims["front_overhang"] + dims["rear_overhang"]
    rear_axle, front_axle = dims["rear_overhang"], dims["rear_overhang"] + dims["wheelbase"]
    radius = dims["tire_radius"]
    half = dims["body_width"] / 2
    height, floor = dims["overall_height"], dims["ground_clearance"]
    arch = {"tire_radius_m": radius, "crown_clearance_m": dims["arch_crown_clearance"],
            "minimum_clearance_m": dims["arch_minimum_clearance"]}

    def level(name, role, value, knot, first=None, last=None):
        run = {"name": name, "object": p[role], "kind": "level", "axis": "y", "value_m": value, "knot": knot}
        if first:
            run.update(first_section=first, last_section=last)
        return run

    def bound(name, role, axis, value, kind="at_most"):
        return {"name": name, "object": p[role], "kind": kind, "axis": axis, "value_m": value}

    runs = [
        level("the roof's centre line is level at the overall height over the cabin's prism", "cabin", height,
              "top-centre", "rear-joint", "roof-front"),
        level("the roof's centre line is level at the overall height over the rear greenhouse", "quarter", height,
              "top-centre", "rear-arch-4", "rear-joint"),
        bound("the cabin stays at or below the overall height", "cabin", "y", height),
        bound("the rear quarter stays at or below the overall height", "quarter", "y", height),
        bound("the hood stays at or below its highest knot (the cowl, 900 mm)", "hood", "y", HOOD_TOP_M),
        bound("the front bumper stays at or below its highest knot (the bumper section, 820 mm)", "front", "y",
              FRONT_BUMPER_TOP_M),
        bound("the rear bumper stays at or below its highest knot (the rear-bumper section, 940 mm)", "rear", "y",
              REAR_BUMPER_TOP_M),
        level("the hood's floor edge is level at the ground clearance", "hood", floor, "floor-centre"),
        level("the cabin's floor edge is level at the ground clearance", "cabin", floor, "floor-centre"),
        level("the rear quarter's floor edge is level at the ground clearance", "quarter", floor, "floor-centre"),
        level("the front bumper's floor edge is level at the ground clearance to the nose", "front", floor,
              "floor-centre", "bumper", "nose"),
        level("the rear bumper's floor edge is level at the ground clearance from the tail", "rear", floor,
              "floor-centre", "tail", "rear-bumper"),
        *[bound(f"the {PANELS[role].replace('-', ' ')} stays within the half width", role, "x", half) for role in PANELS],
        bound("the front bumper ends at the overall length", "front", "z", length),
        bound("the rear bumper starts at the tail (0 m)", "rear", "z", 0.0, kind="at_least"),
    ]
    body = [p[role] for role in PANELS]
    return {
        "envelope": {"objects": body, "overall_length_m": length, "body_width_m": dims["body_width"],
                     "overall_height_m": height, "ground_clearance_m": floor},
        "runs": runs,
        "shared_boundaries": [{"name": name, "a": {"object": p[a[0]], "section": a[1]},
                               "b": {"object": p[b[0]], "section": b[1]}} for name, a, b in PAIRED],
        "arches": [
            {"name": "front arch", "object": p["hood"], "opening": "front-arch", "axle_m": [front_axle, radius], **arch},
            {"name": "rear arch", "object": p["quarter"], "opening": "rear-arch", "axle_m": [rear_axle, radius], **arch},
        ],
        "symmetry": {"objects": body + found.get("strips", []), "plane": "yz"},
        "outline": {"regions": [{"name": name, "object": p[role], "sections": list(sections)}
                                for name, role, sections in REGIONS]},
        "closures": [{"name": name, "object": p[role], "section": section, "half_gap_m": dims["closure_gap"] / 2}
                     for name, role, section in CLOSURES],
    }
