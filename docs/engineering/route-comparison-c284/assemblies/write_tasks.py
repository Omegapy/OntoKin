#!/usr/bin/env python3
"""Write C284's task statements, declarations and manifest from the specifications (TASK-010; REQ-006 to REQ-008).

    .venv/bin/python -I -B docs/engineering/route-comparison-c284/assemblies/write_tasks.py [--check]

Each task is one starting state of an assembly ("empty": the named dimensions and derived values, no placed part;
"assembled": every part of the specification's assembled table), one request and its expected result. The
statement is one text for both routes (``statement.md``); the declaration (``declaration.json``) states the expected
result in terms of the specification only, computed by ``geometry.py``. Practice cases go to
``<assembly>/tasks/practice/<ID>/``, scored variants to ``<assembly>/tasks/reserved/<ID>/``, which no attempt's
workspace includes (DEC-008). ``--check`` reports any file that differs from what the generator writes; the manifest
(``MANIFEST.json``) is written only without ``--check`` and only for tasks whose files changed, keeping each task's
first fixing time.
"""
from __future__ import annotations

import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCOPE = HERE.parent
sys.path.insert(0, str(HERE))
import geometry as G  # noqa: E402

TOLERANCE = {"place_mm": 0.5, "bounds_mm": 0.5, "unchanged_bounds_mm": 0.05}
FRAME = {
    "workbench": "The workbench's frame: Y is up, X runs along its length, Z along its depth, and the origin is on the "
                 "floor at its centre. Its front is the +Z side; seen from the front, left is -X.",
    "lamp-post": "The lamp post's frame: Y is up, the pole stands on the Y axis, the crossbar runs along Z, and the "
                 "origin is on the floor at the pole's axis.",
}
EMPTY_NOTE = {
    "workbench": "The workbench design holds the workbench's named dimensions and derived values, but none of its parts yet.",
    "lamp-post": "The lamp post design holds the lamp post's named dimensions and derived values, but none of its parts yet.",
}
FOLLOW = "Size and place every part from the {a}'s named dimensions and derived values, so that the parts follow them. Name the parts as you like."
DEPENDENT = "The parts that depend on it must follow; change nothing else."
LOCAL = "Change nothing else."


def roles_of(assembly, names):
    return {r: (G.ROLES[assembly][r][0], G.ROLES[assembly][r][1], {}) for r in names}


def task(tid, assembly, kind, statement, *, start="assembled", built=None, set_dim=None, replace=None):
    """One task. ``built``: the roles that a construction must add. ``set_dim``: (name, preferred, fallback, valid).
    ``replace``: (role, new class, extra values for the new part or {}, request text of a value or None)."""
    named = dict(G.NAMED[assembly])
    full = list(G.ROLES[assembly])
    if start == "empty":
        before = {}
        after_roles = roles_of(assembly, built)
        absent = [r for r in full if r not in built]
    else:
        before = G.state(assembly, named, G.assembled_roles(assembly))
        after_roles = G.assembled_roles(assembly)
        absent = []
    after_dims = dict(named)
    recovery = None
    request = {"kind": kind, **({"add": list(built)} if start == "empty" else {})}
    if set_dim:
        name, preferred, fallback, valid = set_dim
        request.update({"set": name, "preferred_mm": preferred, "fallback_mm": fallback})
        trial = dict(named, **{name: preferred})
        bad = G.violations(assembly, trial, after_roles)
        if valid:
            assert not bad, (tid, bad)
            after_dims[name] = preferred
        else:
            assert bad, (tid, "the preferred value must be rejected")
            assert not G.violations(assembly, dict(named, **{name: fallback}), after_roles)
            after_dims[name] = fallback
            recovery = {"preferred_mm": preferred, "fallback_mm": fallback, "violations_of_preferred": bad,
                        "arises": f"the request's preferred value for '{name}' gives a part an extent or radius that "
                                  "the specification's validity rule rejects, on both routes alike",
                        "expected_rejection": "the route's own check: on the OntoKin route the edit is refused with an "
                                              "OKL-E-PARAMETRIC diagnostic and the accepted revision stays; on the "
                                              "Blender/Python route the build and the submit are refused with the "
                                              "part's validity diagnostic and the accepted design stays. The agent may "
                                              "also decline the value by its own judgment before any call; the "
                                              "scorer reports which",
                        "corrected": {name: fallback}}
    replaced = None
    if replace:
        role, new_cls, extra, _ = replace
        fixed = G.ROLES[assembly][role][1]
        after_roles = dict(after_roles)
        after_roles[role] = (new_cls, fixed, extra)
        replaced = {"role": role, "old_class": G.ROLES[assembly][role][0], "new_class": new_cls, "new_values": extra,
                    "siblings": [r for r in full if r != role and G.ROLES[assembly][r][0] == G.ROLES[assembly][role][0]],
                    "named_by": NAMED_BY[assembly]}
        request.update({"replace": role, "with": new_cls, **({"values": extra} if extra else {})})
    after = G.state(assembly, after_dims, after_roles)
    assert not G.violations(assembly, after_dims, after_roles), tid
    must_stay, must_change = [], []
    for role, exp in after.items():
        if role not in before:
            must_change.append(role)
        elif replaced and role == replaced["role"]:
            must_change.append(role)
        elif exp["values"] == before[role]["values"] and exp["bounds"] == before[role]["bounds"]:
            must_stay.append(role)
        else:
            must_change.append(role)
    declaration = {
        "schema": "ontokin.c284.declaration/1", "task": tid, "assembly": assembly, "kind": kind, "start": start,
        "request": request, "named_dimensions_after": after_dims,
        "derived_after": G.derived(assembly, after_dims),
        "expected_parts": {r: {k: p[k] for k in ("class", "place", "bounds", "base_bounds", "values")}
                           for r, p in after.items()},
        "must_exist": list(after), "must_be_absent": absent,
        "must_change": must_change, "must_stay": must_stay,
        "must_keep_identity": [r for r in before if not (replaced and r == replaced["role"])],
        "replacement": replaced, "recovery": recovery, "tolerance": TOLERANCE,
        "parts_identified_by": "component class and place (the centre of the delivered bounds), never by name",
    }
    return {"id": tid, "assembly": assembly, "kind": kind, "statement": statement, "declaration": declaration}


A = {"workbench": "workbench", "lamp-post": "lamp post"}
NAMED_BY = {
    "workbench": "its place: the corner of the workbench, as the signs of the X and Z coordinates of the centre of its "
                 "delivered bounds, which both routes expose in the delivered GLB",
    "lamp-post": "its place: the position along the crossbar, as the sign of the Z coordinate of the centre of its "
                 "delivered bounds (zero for the middle), which both routes expose in the delivered GLB",
}


def construction(tid, assembly, words, built):
    text = f"{EMPTY_NOTE[assembly]} {words} {FOLLOW.format(a=A[assembly])}"
    return task(tid, assembly, "construction", text, start="empty", built=built)


def setting(tid, assembly, kind, label, name, preferred, fallback, valid, tail):
    text = f"Set the {A[assembly]}'s {label} to {preferred:g} mm (fallback {fallback:g} mm). {tail}"
    return task(tid, assembly, kind, text, set_dim=(name, preferred, fallback, valid))


TASKS = {
    "practice": [
        construction("WB-P1", "workbench",
                     "Add the top and the four legs. The top covers the workbench's full length and depth, with its "
                     "upper face at the workbench's height. One leg stands at each corner under the top, inset from the "
                     "top's edges by the workbench's inset.",
                     ["top", "leg_front_left", "leg_front_right", "leg_back_left", "leg_back_right"]),
        setting("WB-P2", "workbench", "local-edit", "shelf height (the height of the shelf's underside above the floor)",
                "shelf_height", 200.0, 180.0, True, LOCAL),
        setting("WB-P3", "workbench", "dependent-change", "height", "height", 1000.0, 950.0, True, DEPENDENT),
        task("WB-P4", "workbench", "replacement",
             "Replace the front-left leg (the leg at the corner toward -X and +Z) by a tapered leg at the same place, "
             "and set the tapered leg's foot to 40 mm (fallback 45 mm). Keep the other three legs and every other part "
             "as they are.", replace=("leg_front_left", "leg-tapered", {"foot": 40.0}, "foot")),
        setting("WB-P5", "workbench", "recovery", "shelf thickness", "shelf_thickness", 0.0, 25.0, False, LOCAL),
        construction("LP-P1", "lamp-post",
                     "Add the base, the pole, the crossbar and the middle lantern. The base stands on the floor, the "
                     "pole stands on the base, the crossbar lies on the pole's top, running along Z and centred on the "
                     "pole, and the middle lantern stands on the crossbar above the pole.",
                     ["base", "pole", "crossbar", "lantern_middle"]),
        setting("LP-P2", "lamp-post", "local-edit", "base radius", "base_radius", 220.0, 200.0, True, LOCAL),
        setting("LP-P3", "lamp-post", "dependent-change", "crossbar length", "crossbar_length", 1400.0, 1360.0, True,
                DEPENDENT),
        task("LP-P4", "lamp-post", "replacement",
             "Replace the lantern at the -Z end of the crossbar by a conical lantern at the same place. Keep the other "
             "two lanterns and every other part as they are.", replace=("lantern_minus_z", "lantern-cone", {}, None)),
        setting("LP-P5", "lamp-post", "recovery", "lantern radius", "lantern_radius", 0.0, 70.0, False, DEPENDENT),
    ],
    "reserved": [
        construction("WB-S1", "workbench",
                     "Add the four legs and the two long rails. One leg stands at each corner, inset from the edges of "
                     "the workbench's top by the workbench's inset, reaching from the floor to the top's underside. The "
                     "front rail and the back rail run along the workbench's length between the legs' inner faces, "
                     "with their upper faces at the top's underside, centred on the line of the front legs (+Z) and of "
                     "the back legs (-Z).",
                     ["leg_front_left", "leg_front_right", "leg_back_left", "leg_back_right", "rail_front", "rail_back"]),
        setting("WB-S2", "workbench", "local-edit", "rail height", "rail_height", 100.0, 90.0, True, LOCAL),
        setting("WB-S3", "workbench", "dependent-change", "leg size", "leg_size", 70.0, 65.0, True, DEPENDENT),
        task("WB-S4", "workbench", "replacement",
             "Replace the back-right leg (the leg at the corner toward +X and -Z) by a tapered leg at the same place, "
             "and set the tapered leg's foot to 35 mm (fallback 40 mm). Keep the other three legs and every other part "
             "as they are.", replace=("leg_back_right", "leg-tapered", {"foot": 35.0}, "foot")),
        setting("WB-S5", "workbench", "recovery", "top thickness", "top_thickness", 0.0, 30.0, False, DEPENDENT),
        construction("LP-S1", "lamp-post",
                     "Add the pole, the crossbar and the three lanterns. The pole stands on the lamp post's base height "
                     "(the base itself is not added), the crossbar lies on the pole's top, running along Z and centred "
                     "on the pole, and the lanterns stand on the crossbar: one in the middle, and one at each end with "
                     "its axis the lantern margin in from the end.",
                     ["pole", "crossbar", "lantern_minus_z", "lantern_middle", "lantern_plus_z"]),
        setting("LP-S2", "lamp-post", "local-edit", "lantern height", "lantern_height", 260.0, 250.0, True, LOCAL),
        setting("LP-S3", "lamp-post", "dependent-change", "pole height", "pole_height", 3400.0, 3300.0, True, DEPENDENT),
        task("LP-S4", "lamp-post", "replacement",
             "Replace the middle lantern by a conical lantern at the same place. Keep the other two lanterns and every "
             "other part as they are.", replace=("lantern_middle", "lantern-cone", {}, None)),
        setting("LP-S5", "lamp-post", "recovery", "pole radius", "pole_radius", 0.0, 40.0, False, DEPENDENT),
    ],
}

SYSTEM = """You are working on one 3D design of an assembly through the tools of this session. The tools are your only means of action. Start with the card tool, which lists the tools and their help topics.

Working rules:
- Do what the request asks and nothing more. Keep every part that the request does not name exactly as it is: its name, its values and its place.
- A request that sets a value names a preferred value and a fallback value, in the form "set X to P (fallback F)". Apply the preferred value. If the tools reject it, keep the accepted design as it is and apply the fallback value instead.
- Your result is the design that is accepted when you stop. Make sure that the requested change is accepted before you stop.
- Lengths are in millimetres unless a value says otherwise.
"""


def statement_text(t) -> str:
    return f"{t['statement']}\n\n{FRAME[t['assembly']]}\n"


def files() -> dict:
    out = {SCOPE / "tasks/SYSTEM.md": SYSTEM}
    for group, tasks in TASKS.items():
        for t in tasks:
            base = HERE / t["assembly"] / "tasks" / group / t["id"]
            out[base / "statement.md"] = statement_text(t)
            out[base / "declaration.json"] = json.dumps(t["declaration"], indent=1, ensure_ascii=False) + "\n"
    return out


def sha(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def manifest(written: dict, previous: dict) -> dict:
    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    old = {e["id"]: e for e in previous.get("tasks", [])}
    entries = []
    for group, tasks in TASKS.items():
        for t in tasks:
            base = HERE / t["assembly"] / "tasks" / group / t["id"]
            st, de = written[base / "statement.md"], written[base / "declaration.json"]
            entry = {"id": t["id"], "assembly": t["assembly"], "set": "practice" if group == "practice" else "scored",
                     "kind": t["kind"], "start": t["declaration"]["start"],
                     "path": str(base.relative_to(SCOPE)), "statement_sha256": sha(st), "declaration_sha256": sha(de),
                     "sha256": sha(sha(st) + sha(de)), "fixed_at": now,
                     "sibling_case": bool(t["declaration"]["replacement"])}
            prior = old.get(t["id"])
            if prior and prior["sha256"] == entry["sha256"]:
                entry["fixed_at"] = prior["fixed_at"]
            entries.append(entry)
    kinds = sorted({e["kind"] for e in entries})
    table = {a: {k: {s: sum(1 for e in entries if e["assembly"] == a and e["kind"] == k and e["set"] == s)
                     for s in ("practice", "scored")} for k in kinds} for a in G.NAMED}
    return {"schema": "ontokin.c284.manifest/1", "protocol": "C284-CMP-PROTOCOL-1",
            "system_sha256": sha(written[SCOPE / "tasks/SYSTEM.md"]),
            "note": "sha256 is the SHA-256 of the statement's and the declaration's SHA-256 hex digests joined; "
                    "fixed_at is the UTC time at which the task's present bytes were first written",
            "tasks": entries, "kinds_table": table}


def main() -> int:
    check = "--check" in sys.argv
    written = files()
    stale = []
    for path, content in written.items():
        if (path.read_text(encoding="utf-8") if path.exists() else None) != content:
            stale.append(str(path.relative_to(SCOPE)))
            if not check:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(content, encoding="utf-8")
    mpath = SCOPE / "MANIFEST.json"
    previous = json.loads(mpath.read_text()) if mpath.exists() else {}
    m = manifest(written, previous)
    if check:
        same = {k: v for k, v in previous.items()} == m
        print(json.dumps({"stale": stale, "manifest_current": same}, indent=1))
        return 1 if stale or not same else 0
    mpath.write_text(json.dumps(m, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"written": stale, "tasks": len(m["tasks"])}, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
