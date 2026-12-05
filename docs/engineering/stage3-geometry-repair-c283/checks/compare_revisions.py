"""Row PR: the comparison of two revisions against an exercise's declaration (C283's copy of C282's, which keeps its bytes; C282, TASK-017; REQ-014, REQ-029).

    .venv/bin/python -B docs/engineering/stage3-geometry-repair-c283/checks/compare_revisions.py \
        --store STORE --project car --before REV --after REV \
        --declaration docs/engineering/stage3-geometry-repair-c283/evidence/EXERCISE-DECLARATIONS.json --exercise N \
        [--output FILE]

Two revisions are read directly, never from a model's report (CRITERIA.md, section 5):

- **by store read**, through the concise interface's public ``inspect`` on the store: every object's path, element
  identity and class (``selector {"kind": "object"}``, field ``identity``, paged), and for each top-level part of the
  assembly ``car`` and for ``car`` itself its authored and evaluated parameter values (field group ``parameters``);
- **by delivered mesh**, the GLB of each revision exported through the same interface: each node's vertex positions
  (world frame) and each primitive's material factors (base color, metallic, roughness).

The declaration is one exercise of ``evidence/EXERCISE-DECLARATIONS.json``: ``car_changed`` (the car's values before
and after), ``expected_to_change`` (part: {parameter: [before, after]}, lengths in millimetres, colours as
``rgba(...)``), ``must_stay`` (parts) and, for the replacement, ``expected_to_change_by_structure`` (old part: its
class and name before and after). ``judge(before, after, declaration)`` returns, for every top-level part, whether
it changed (store or mesh) and whether that matches the declaration:

- an expected change must be present: each declared parameter has its declared value after (within ``VALUE_REL``),
  and the part's delivered mesh changed (positions beyond ``T6_M``, or for the paint the material's base color equals
  the declared colour while every position stays within ``T6_M``);
- a part that must stay keeps its class, element identity and every parameter value exactly, its node set, every
  vertex position within ``T6_M`` and every material factor exactly;
- a structural replacement: the old part's path and identity end, the new part exists with the declared class and a
  new identity, every bound value carried; its tire's delivered mesh stays within ``T6_M`` and its wheel's changes;
- a part neither declared nor named that changed is a finding and fails the exercise's preservation (CRITERIA.md:
  it passes only if the stored source shows it follows from the edited value through a binding, which is judged
  by reading the record, not here).
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
for path in (str(ROOT), str(HERE)):
    if path not in sys.path:
        sys.path.insert(0, path)
import mesh_rows  # noqa: E402

T6_M = 0.00001          # CRITERIA.md PR: positions within T6
VALUE_REL = 1e-9        # an expected value is met within this relative difference (the store's evaluated floats)
ASSEMBLY = "car"


def class_key(cls) -> str:
    return (cls or "").rsplit("/", 1)[-1]


def parse_value(value):
    """A declaration's value in the store's units: millimetres to metres, rgba(...) to a list."""
    if isinstance(value, str) and value.startswith("rgba("):
        return [float(v) for v in value[5:-1].split(",")]
    if isinstance(value, (int, float)):
        return float(value) / 1000.0
    return value


def same(a, b, rel=VALUE_REL) -> bool:
    if isinstance(a, list) and isinstance(b, list):
        return len(a) == len(b) and all(same(x, y, rel) for x, y in zip(a, b))
    if isinstance(a, (int, float)) and isinstance(b, (int, float)):
        return abs(a - b) <= rel * max(1.0, abs(a), abs(b))
    return a == b


# -- reading a revision -----------------------------------------------------------------------------
def store_read(ui, revision: str) -> dict:
    """Every object's identity and class, and each top-level part's (and car's) parameter values, through inspect."""
    objects, cursor = {}, None
    while True:
        args = {"revision": revision, "selector": {"kind": "object"}, "fields": ["identity"], "limit": 3}
        if cursor:
            args["cursor"] = cursor
        page = ui.call("inspect", args)
        if "error" in page:
            raise RuntimeError(f"inspect failed: {page['error']}")
        for item in page["items"]:
            objects[item["path"]] = {"element_id": item.get("element_id"),
                                     "class": (item.get("identity") or {}).get("class_name")}
        cursor = page.get("next_cursor")
        if not cursor:
            break
    parts = sorted(p for p in objects if p.count(".") == 1 and p.startswith(ASSEMBLY + "."))
    values = {}
    for path in [ASSEMBLY] + parts:
        item = ui.call("inspect", {"revision": revision, "selector": {"path": path}, "fields": ["parameters"]})
        if "error" in item:
            raise RuntimeError(f"inspect {path} failed: {item['error']}")
        values[path] = {p["name"]: p.get("value") for p in item["items"][0]["parameters"] or []
                        if p["name"] != "parent_frame"}
    return {"revision": revision, "objects": objects, "values": values}


def mesh_read(glb: bytes) -> dict:
    out = {}
    for node in mesh_rows.nodes(glb):
        out[node.name] = {"positions": node.points(),
                          "materials": [None if prim["material"] is None else
                                        {"base_color": prim["material"].get("pbrMetallicRoughness", {}).get("baseColorFactor"),
                                         "metallic": prim["material"].get("pbrMetallicRoughness", {}).get("metallicFactor"),
                                         "roughness": prim["material"].get("pbrMetallicRoughness", {}).get("roughnessFactor")}
                                        for prim in node.primitives]}
    return out


def snapshot(ui, revision: str) -> dict:
    glb, _ = ui.glb_bytes(revision, timeout=600)
    return {"store": store_read(ui, revision), "mesh": mesh_read(glb)}


# -- comparing ----------------------------------------------------------------------------------------
def _nodes_of(mesh: dict, part: str) -> dict:
    prefix = f"{ASSEMBLY}.{part}"
    return {name[len(prefix):]: v for name, v in mesh.items() if name == prefix or name.startswith(prefix + ".")}


def mesh_difference(a: dict, b: dict) -> dict:
    """Largest position difference and whether materials differ, over two node sets of one part."""
    if set(a) != set(b):
        return {"same_nodes": False, "nodes_before": sorted(a), "nodes_after": sorted(b), "largest_move_m": None,
                "materials_equal": False}
    worst = 0.0
    for name in a:
        pa, pb = a[name]["positions"], b[name]["positions"]
        if len(pa) != len(pb):
            return {"same_nodes": True, "same_vertex_counts": False, "node": name, "largest_move_m": None,
                    "materials_equal": a[name]["materials"] == b[name]["materials"]}
        for p, q in zip(pa, pb):
            worst = max(worst, abs(p[0] - q[0]), abs(p[1] - q[1]), abs(p[2] - q[2]))
    return {"same_nodes": True, "same_vertex_counts": True, "largest_move_m": worst,
            "materials_equal": all(a[n]["materials"] == b[n]["materials"] for n in a)}


def _changed(diff: dict) -> bool:
    return not diff["same_nodes"] or diff["largest_move_m"] is None or diff["largest_move_m"] > T6_M \
        or not diff["materials_equal"]


def judge(before: dict, after: dict, declaration: dict) -> dict:
    sb, sa = before["store"], after["store"]
    structure = declaration.get("expected_to_change_by_structure", {})
    expected = declaration.get("expected_to_change", {})
    must = [p for p in declaration.get("must_stay", []) if p not in structure]
    parts_before = {p.split(".", 1)[1] for p in sb["values"] if p != ASSEMBLY}
    parts_after = {p.split(".", 1)[1] for p in sa["values"] if p != ASSEMBLY}
    new_names = {v["name"][1] for v in structure.values()}
    out = {"exercise": declaration.get("exercise"), "name": declaration.get("name"),
           "before": sb["revision"], "after": sa["revision"], "objects": {}, "car": {}}
    # the car's own values
    car_ok = True
    for name, (old, new) in declaration.get("car_changed", {}).items():
        got_b, got_a = sb["values"][ASSEMBLY].get(name), sa["values"][ASSEMBLY].get(name)
        ok = same(got_b, parse_value(old)) and same(got_a, parse_value(new))
        car_ok &= ok
        out["car"][name] = {"declared": [old, new], "store": [got_b, got_a], "matches": ok}
    unchanged_car = [k for k, v in sb["values"][ASSEMBLY].items() if k not in declaration.get("car_changed", {})
                     and not same(v, sa["values"][ASSEMBLY].get(k), 0.0)]
    out["car"]["other_values_changed"] = unchanged_car
    for part in sorted(parts_before | parts_after):
        path = f"{ASSEMBLY}.{part}"
        if part in structure or part in new_names:
            continue
        ob, oa = sb["objects"].get(path), sa["objects"].get(path)
        vb, va = sb["values"].get(path), sa["values"].get(path)
        diff = mesh_difference(_nodes_of(before["mesh"], part), _nodes_of(after["mesh"], part))
        store_changed = ob != oa or vb != va
        row = {"store_changed": store_changed, "mesh": diff, "changed": store_changed or _changed(diff)}
        if part in expected:
            checks = {}
            for param, (old, new) in expected[part].items():
                got_b, got_a = (vb or {}).get(param), (va or {}).get(param)
                checks[param] = {"declared": [old, new], "store": [got_b, got_a],
                                 "matches": same(got_b, parse_value(old)) and same(got_a, parse_value(new))}
            paint = all(param == "paint" for param in expected[part])
            if paint:
                colours = {tuple(m["base_color"]) for n in _nodes_of(after["mesh"], part).values()
                           for m in n["materials"] if m and m["base_color"]}
                want = tuple(parse_value(expected[part]["paint"][1]))
                mesh_ok = diff["same_nodes"] and diff["largest_move_m"] is not None and diff["largest_move_m"] <= T6_M \
                    and want in colours and not diff["materials_equal"]
                row["mesh_expected"] = "material base color changes to the declared colour; positions within T6"
                row["after_base_colors"] = sorted(colours)
            else:
                mesh_ok = _changed(diff)
                row["mesh_expected"] = "the delivered geometry follows (moves or changes beyond T6)"
            row.update(declared="expected_to_change", parameters=checks,
                       identity_kept=ob == oa, matches=ob == oa and all(c["matches"] for c in checks.values()) and mesh_ok)
        elif part in must:
            row.update(declared="must_stay", identity_kept=ob == oa, values_kept=vb == va,
                       matches=(ob == oa and vb == va and not _changed(diff)))
        else:
            row.update(declared="neither", matches=not row["changed"],
                       finding=("changed although neither declared nor named; it passes only if the stored source "
                                "shows it follows from the edited value through a binding") if row["changed"] else None)
        out["objects"][part] = row
    for old, change in structure.items():
        new = change["name"][1]
        ob, oa = sb["objects"].get(f"{ASSEMBLY}.{old}"), sa["objects"].get(f"{ASSEMBLY}.{new}")
        vb, va = sb["values"].get(f"{ASSEMBLY}.{old}") or {}, sa["values"].get(f"{ASSEMBLY}.{new}") or {}
        nb, na = _nodes_of(before["mesh"], old), _nodes_of(after["mesh"], new)
        tire = mesh_difference({k: v for k, v in nb.items() if k == ".tire"}, {k: v for k, v in na.items() if k == ".tire"})
        wheel = mesh_difference({k: v for k, v in nb.items() if k == ".wheel"}, {k: v for k, v in na.items() if k == ".wheel"})
        row = {"declared": "replaced", "new_part": new,
               "old_ended": f"{ASSEMBLY}.{old}" not in sa["objects"],
               "old_class": class_key((ob or {}).get("class")), "new_class": class_key((oa or {}).get("class")),
               "new_identity": oa is not None and ob is not None and oa["element_id"] != ob["element_id"],
               "values_carried": bool(vb) and all(same(vb.get(k), va.get(k), 0.0) for k in vb if k != "offset"),
               "tire_mesh_kept": not _changed(tire) if tire["same_nodes"] else False,
               "wheel_mesh_changed": _changed(wheel), "tire": tire, "wheel": wheel}
        want = class_key(change["class"][1]).replace("WheelSetDished", "wheel-set-dished").replace("WheelSet", "wheel-set")
        row["matches"] = (row["old_ended"] and row["new_identity"] and row["values_carried"] and row["tire_mesh_kept"]
                          and row["wheel_mesh_changed"] and row["new_class"] == want)
        out["objects"][old] = row
    missing = [p for p in list(expected) + must if p not in out["objects"]]
    out["declared_parts_missing"] = missing
    out["car_matches"] = car_ok
    out["passed"] = car_ok and not missing and all(r["matches"] for r in out["objects"].values())
    out["summary"] = {p: ("changed" if r.get("changed", True) else "unchanged") + (" (as declared)" if r["matches"] else " (NOT as declared)")
                      for p, r in out["objects"].items()}
    return out


def strip_positions(snap: dict) -> dict:
    """A snapshot without its vertex positions, for records."""
    return {"store": snap["store"], "mesh_nodes": sorted(snap["mesh"])}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--store", type=Path, required=True, help="the program store (its sqlite file)")
    parser.add_argument("--project", default="car")
    parser.add_argument("--before", required=True)
    parser.add_argument("--after", required=True)
    parser.add_argument("--declaration", type=Path, required=True)
    parser.add_argument("--exercise", type=int, required=True)
    parser.add_argument("--outputs", type=Path, help="where the interface writes its artifact files (new directory)")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args(argv)
    from ontokin.authoring.interface import AuthoringInterface
    declaration = next(e for e in json.loads(args.declaration.read_text(encoding="utf-8"))["exercises"]
                       if e["exercise"] == args.exercise)
    outputs = args.outputs or args.store.parent / "compare-outputs"
    ui = AuthoringInterface(args.store, args.project, outputs, call_timeout=600)
    try:
        result = judge(snapshot(ui, args.before), snapshot(ui, args.after), declaration)
    finally:
        ui.close()
    text = json.dumps(result, indent=1, default=str) + "\n"
    if args.output:
        args.output.write_text(text, encoding="utf-8")
    print(json.dumps({"passed": result["passed"], "summary": result["summary"]}, indent=1))
    return 0 if result["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
