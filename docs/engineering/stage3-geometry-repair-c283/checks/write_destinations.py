"""Write evidence/DESTINATIONS.json for the judged exterior (C283, TASK-034; REQ-024, REQ-007).

    .venv/bin/python -B docs/engineering/stage3-geometry-repair-c283/checks/write_destinations.py \
        --glb JUDGED/exterior.glb --sidecar JUDGED/exterior.semantic.json --dimensions DIMENSIONS.json \
        --blender BLENDER-READING.json --web WEB-READING.json --web-viewer WEB-VIEWER.json --unreal UNREAL_RUN_DIR \
        --blender-observed TEXT --web-observed TEXT --unreal-observed TEXT --locations JSON

It reads the runs; it runs nothing itself. The judged GLB is the delivery that ``checks/result_checks.py`` made of the
judged revision. For each destination, in the order Blender, web, Unreal, it gives the four observations that the
coverage matrix names (``<destination>.extents``, ``.identities``, ``.material_factors``, ``.glazing_and_lamps``), each
with a result, against the delivered GLB read independently (``checks/mesh_rows.py``: every node's world vertices with
its transforms; the materials' factors):

- **extents**: every mesh node's world bounding box as the destination holds it, against the GLB's, within E1's
  0.5 mm (Blender's after its declared axis conversion, glTF's +Y up to Blender's +Z up), and the whole exterior's
  length, width, height and lowest point against the revision's dimensions (``--dimensions``: the source's
  values in millimetres), within the same 0.5 mm, taken over the body (the five panels with their closing parts), as
  C282's Unreal reading did: the glazing stands 2 mm outside the panels, above the roof;
- **identities**: every node that carries an ``extras.ontokin`` identity in the GLB is found in the destination with
  the same element identity and class (Three.js removes the dots from node names, so the identity is matched by its
  element identity, not by name);
- **material_factors**: each mesh node's set of materials (base colour with alpha, metallic, roughness) equals the
  GLB's within 1e-6;
- **glazing_and_lamps**: how the destination holds the glazing's and the lamps' materials (alpha or opacity, the
  render or blend method, transmission, emission), against what the GLB declares: the glazing opaque, the lamps without
  emission. The record says what each destination shows, in words, beside it.

Blender's reading is ``checks/blender_reading.py`` (Blender 5.2.5's importer), the web's ``checks/web_reading.mjs``
(three.js r180's GLTFLoader in headless Chromium) with the viewer's screenshot (C277's ``view_material_set.mjs``), and
Unreal's C282's ``unreal/`` route as copied (``run_import.py``, ``import_exterior.py``).
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
for p in (str(ROOT), str(HERE)):
    if p not in sys.path:
        sys.path.insert(0, p)
import mesh_rows  # noqa: E402

EVIDENCE = HERE.parent / "evidence"
E1_M = 0.0005
FACTOR_TOLERANCE = 1e-6
GLAZING = ("windshield", "side-glass-left", "side-glass-right", "rear-window")
LAMPS = ("head-lamp", "tail-lamp")
BODY = ("front-bumper", "hood", "cabin", "rear-quarter", "rear-bumper", "closure-strip", "floor-closure")


def res(ok, **details) -> dict:
    return {"result": "passed" if ok is True else "failed" if ok is False else "inconclusive", **details}


def load(path: Path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def key(identity: dict | None):
    if not identity:
        return None
    return (tuple(identity.get("element_id") or ()), identity.get("class"))


def close(a, b) -> bool:
    if isinstance(a, (list, tuple)):
        return len(a) == len(b) and all(close(x, y) for x, y in zip(a, b))
    return a is not None and b is not None and abs(a - b) <= FACTOR_TOLERANCE


def same_sets(mine: list, theirs: list) -> bool:
    return bool(mine) and bool(theirs) and all(any(close(a, b) for b in theirs) for a in mine) \
        and all(any(close(a, b) for a in mine) for b in theirs)


class Reference:
    """The delivered GLB, read independently: each node's identity, world box and material factors."""

    def __init__(self, glb: bytes):
        self.nodes = mesh_rows.nodes(glb)
        self.by_key = {key(n.identity): n for n in self.nodes if n.identity}
        self.boxes, self.factors, self.kinds = {}, {}, {}
        for n in self.nodes:
            if not n.primitives:
                continue
            points = n.points()
            k = key(n.identity) or (n.name,)
            self.boxes[k] = ([min(p[i] for p in points) for i in range(3)], [max(p[i] for p in points) for i in range(3)])
            self.factors[k] = [self.factor(prim["material"]) for prim in n.primitives if prim["material"]]
            self.kinds[k] = n.cls
        everything = [p for n in self.nodes if n.cls in BODY for p in n.points()]   # the body: the glazing stands 2 mm out
        self.overall = ([min(p[i] for p in everything) for i in range(3)], [max(p[i] for p in everything) for i in range(3)])

    @staticmethod
    def factor(material: dict) -> list:
        pbr = material.get("pbrMetallicRoughness", {})
        return [*pbr.get("baseColorFactor", [1, 1, 1, 1]), pbr.get("metallicFactor", 1.0), pbr.get("roughnessFactor", 1.0)]


def box_difference(a, b) -> float:
    return max(abs(x - y) for pair in zip(a, b) for x, y in zip(*pair))


def overall_against_dimensions(box, dims: dict) -> dict:
    """The exterior's extents (glTF axes: x across, y up, z along) against the source's dimensions in millimetres."""
    (x0, y0, z0), (x1, y1, z1) = box
    want = {"length_m": (dims["wheelbase"] + dims["front_overhang"] + dims["rear_overhang"]) / 1000,
            "width_m": dims["body_width"] / 1000, "height_m": dims["overall_height"] / 1000,
            "lowest_m": dims["ground_clearance"] / 1000}
    have = {"length_m": z1 - z0, "width_m": x1 - x0, "height_m": y1, "lowest_m": y0}
    return {k: {"destination_m": round(have[k], 6), "source_m": round(want[k], 6),
                "difference_m": round(have[k] - want[k], 6), "within_E1": abs(have[k] - want[k]) <= E1_M} for k in want}


def from_blender(box):
    """Blender's (x, y, z) is glTF's (x, -z, y): a box back in glTF's axes."""
    (bx0, by0, bz0), (bx1, by1, bz1) = box
    return [bx0, bz0, -by1], [bx1, bz1, -by0]


def glazing_lamps_glb(ref: Reference) -> dict:
    glass = [f for k, f in ref.factors.items() if ref.kinds[k] in GLAZING]
    return {"glazing_alpha": sorted({m[3] for fs in glass for m in fs})}


def blender(reading: dict, ref: Reference, dims: dict, observed: str) -> dict:
    meshes = {key(m["identity"]): m for m in reading["meshes"] if m["identity"]}
    nodes = {key(n["identity"]) for n in reading["nodes"]}
    boxes = {k: box_difference(from_blender((m["box_min"], m["box_max"])), ref.boxes[k])
             for k, m in meshes.items() if k in ref.boxes}
    every = [from_blender((m["box_min"], m["box_max"])) for k, m in meshes.items() if ref.kinds.get(k) in BODY]
    overall = ([min(b[0][i] for b in every) for i in range(3)], [max(b[1][i] for b in every) for i in range(3)])
    against = overall_against_dimensions(overall, dims)
    out = {"reading": {"blender_version": reading["blender_version"], "importer": reading["importer"],
                       "axis_note": reading["axis_note"], "meshes": len(reading["meshes"])}}
    out["extents"] = res(set(boxes) == set(ref.boxes) and all(v <= E1_M for v in boxes.values())
                         and all(v["within_E1"] for v in against.values()),
                         nodes_compared=len(boxes), nodes_in_glb=len(ref.boxes),
                         largest_node_box_difference_m=max(boxes.values(), default=None), overall=against)
    missing = sorted(str(k) for k in ref.by_key if k not in nodes)
    out["identities"] = res(not missing and nodes == set(ref.by_key), glb_nodes_with_identity=len(ref.by_key),
                            found=len(nodes & set(ref.by_key)), missing=missing[:10],
                            extra=sorted(str(k) for k in nodes - set(ref.by_key))[:10])
    factors = {}
    for k, m in meshes.items():
        mine = [[*(x["base_color"] or [None] * 3)[:3], x.get("alpha"), x.get("metallic"), x.get("roughness")]
                for x in m["materials"] if x]
        factors[str(k)] = same_sets(mine, ref.factors.get(k, []))
    out["material_factors"] = res(bool(factors) and all(factors.values()) and len(factors) == len(ref.factors),
                                  nodes=len(factors), differing=[k for k, v in factors.items() if not v][:10])
    special = {m["name"]: [{x: mat.get(x) for x in ("name", "alpha", "render_method", "blend_method", "transmission",
                                                    "emission_strength")} for mat in m["materials"] if mat]
               for k, m in meshes.items() if ref.kinds.get(k) in GLAZING + LAMPS}
    opaque = all(mat["alpha"] == 1.0 and not mat.get("transmission") for k, m in meshes.items()
                 if ref.kinds.get(k) in GLAZING for mat in m["materials"] if mat)
    dark = all(not mat.get("emission_strength") for k, m in meshes.items() if ref.kinds.get(k) in LAMPS
               for mat in m["materials"] if mat)
    out["glazing_and_lamps"] = res(bool(special) and opaque and dark, parts=special, glazing_opaque=opaque,
                                   lamps_without_emission=dark, observed=observed)
    return out


def web(reading: dict, viewer: dict, ref: Reference, dims: dict, glb_sha: str, observed: str) -> dict:
    by_node: dict = {}
    for m in reading["meshes"]:
        by_node.setdefault(key(m["identity"]), []).append(m)
    boxes = {}
    for k, ms in by_node.items():
        if k in ref.boxes:
            box = ([min(m["box_min"][i] for m in ms) for i in range(3)], [max(m["box_max"][i] for m in ms) for i in range(3)])
            boxes[k] = box_difference(box, ref.boxes[k])
    body = [m for k, ms in by_node.items() if ref.kinds.get(k) in BODY for m in ms]
    overall = ([min(m["box_min"][i] for m in body) for i in range(3)], [max(m["box_max"][i] for m in body) for i in range(3)])
    against = overall_against_dimensions(overall, dims)
    nodes = {key(n["identity"]) for n in reading["nodes"]}
    out = {"reading": {"runtime": reading["runtime"], "three_revision": reading["three_revision"],
                       "browser_version": reading.get("browser_version"), "page_errors": reading["page_errors"],
                       "glb_is_delivered_glb": reading["glb_sha256"] == glb_sha},
           "viewer": {k: viewer.get(k) for k in ("glb_sha256", "screenshot", "screenshot_sha256", "load_status",
                                                  "page_errors", "viewer")},
           "viewer_glb_is_delivered_glb": viewer.get("glb_sha256") == glb_sha}
    ok_read = reading["glb_sha256"] == glb_sha and not reading["page_errors"]
    out["extents"] = res(ok_read and set(boxes) == set(ref.boxes) and all(v <= E1_M for v in boxes.values())
                         and all(v["within_E1"] for v in against.values()),
                         nodes_compared=len(boxes), nodes_in_glb=len(ref.boxes),
                         largest_node_box_difference_m=max(boxes.values(), default=None), overall=against)
    missing = sorted(str(k) for k in ref.by_key if k not in nodes)
    out["identities"] = res(ok_read and not missing and nodes == set(ref.by_key), glb_nodes_with_identity=len(ref.by_key),
                            found=len(nodes & set(ref.by_key)), missing=missing[:10],
                            note="three.js removes the dots from node names; identities are matched by element identity")
    factors = {}
    for k, ms in by_node.items():
        mine = [[*m["material"]["color"], m["material"]["opacity"], m["material"]["metalness"], m["material"]["roughness"]]
                for m in ms]
        factors[str(k)] = same_sets(mine, ref.factors.get(k, []))
    out["material_factors"] = res(ok_read and bool(factors) and all(factors.values()) and len(factors) == len(ref.factors),
                                  nodes=len(factors), differing=[k for k, v in factors.items() if not v][:10],
                                  note="three.js holds a glTF base colour factor as its linear colour, unchanged")
    special = {str(k): [{x: m["material"].get(x) for x in ("name", "opacity", "transparent", "transmission", "emissive")}
                        for m in ms] for k, ms in by_node.items() if ref.kinds.get(k) in GLAZING + LAMPS}
    opaque = all(m["material"]["opacity"] == 1 and not m["material"]["transparent"] and not m["material"].get("transmission")
                 for k, ms in by_node.items() if ref.kinds.get(k) in GLAZING for m in ms)
    dark = all(not any(m["material"]["emissive"]) for k, ms in by_node.items() if ref.kinds.get(k) in LAMPS for m in ms)
    out["glazing_and_lamps"] = res(ok_read and bool(special) and opaque and dark, parts=special, glazing_opaque=opaque,
                                   lamps_without_emission=dark, observed=observed)
    return out


def unreal(run: Path, ref: Reference, glb: bytes, glb_sha: str, dims: dict, observed: str) -> dict:
    record = load(run / "RUN-IMPORT.json")
    result = load(run / "run" / "import-exterior.json")
    lookup = load(run / "run" / "identity-lookup.json")
    wanted = overall_against_dimensions(ref.overall, dims)
    extents = {k: {"engine_m": result["extents"][k], "source_m": wanted[k]["source_m"],
                   "difference_m": round(result["extents"][k] - wanted[k]["source_m"], 6),
                   "within_E1": abs(result["extents"][k] - wanted[k]["source_m"]) <= E1_M} for k in wanted}
    glb_factors = {}
    for n in ref.nodes:
        if n.primitives:
            glb_factors[n.name] = [Reference.factor(p["material"]) for p in n.primitives if p["material"]]
    parts = {}
    for p, v in result["parts"].items():
        mine = [[*m["base_color"][:3], m["base_color"][3] if len(m["base_color"]) > 3 else 1.0, m["metallic"],
                 m["roughness"]] for m in v["materials"]]
        parts[p] = {"path": v["path"], "class": v.get("class"), "blend_mode": [m.get("blend_mode") for m in v["materials"]],
                    "emissive": [m.get("emissive") for m in v["materials"]],
                    "factors_equal_glb": same_sets(mine, glb_factors.get(v["path"], []))}
    same_glb = (result["glb_sha256"].split(":")[-1] == glb_sha and record["glb_sha256"].split(":")[-1] == glb_sha)
    out = {"run": {k: record.get(k) for k in ("editor_sha256", "editor_matches_c278_pin", "runner_exit",
                                              "project_unchanged", "project_files_added", "glb_sha256", "ddc")},
           "engine_version": result["engine_version"], "glb_is_delivered_glb": same_glb,
           "renders": result.get("renders")}
    out["extents"] = res(same_glb and all(e["within_E1"] for e in extents.values())
                         and result["mirrored_control"]["fails_as_it_should"],
                         under_declared_conversion=extents, mirrored_control=result["mirrored_control"])
    out["identities"] = res(same_glb and not result["identity_problems"] and not lookup["problems"]
                            and len(lookup["lookup"]) > 0, parts=len(lookup["lookup"]),
                            problems=(result["identity_problems"] or []) + (lookup["problems"] or []))
    out["material_factors"] = res(same_glb and bool(parts) and all(v["factors_equal_glb"] for v in parts.values()),
                                  parts=len(parts), differing=[p for p, v in parts.items() if not v["factors_equal_glb"]],
                                  note="the engine merges primitives with equal materials into one slot; sets are compared")
    kind = {p: (v["class"] or "").rsplit("/", 1)[-1] for p, v in parts.items()}
    special = {p: {k: v[k] for k in ("path", "blend_mode", "emissive")} for p, v in parts.items()
               if kind[p] in GLAZING + LAMPS}
    opaque = all("BLEND_OPAQUE" in str(b) for p, v in parts.items() if kind[p] in GLAZING for b in v["blend_mode"])
    dark = all(not any(e[:3]) for p, v in parts.items() if kind[p] in LAMPS     # an emissive colour's alpha is not emission
               for e in v["emissive"] if e is not None)
    out["glazing_and_lamps"] = res(same_glb and bool(special) and opaque and dark, parts=special, glazing_opaque=opaque,
                                   lamps_without_emission=dark, observed=observed)
    return out


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    for name in ("--glb", "--sidecar", "--dimensions", "--blender", "--web", "--web-viewer", "--unreal"):
        parser.add_argument(name, type=Path, required=True)
    for name in ("--blender-observed", "--web-observed", "--unreal-observed"):
        parser.add_argument(name, required=True)
    parser.add_argument("--locations", required=True, help="JSON: each input's label outside Git (no machine path)")
    parser.add_argument("--record", type=Path, default=EVIDENCE / "DESTINATIONS.json")
    args = parser.parse_args(argv)
    glb = args.glb.read_bytes()
    glb_sha = hashlib.sha256(glb).hexdigest()
    ref = Reference(glb)
    dims = load(args.dimensions)
    sidecar = load(args.sidecar)
    record = {"schema": "ontokin.c283.destinations/1", "task": "TASK-034",
              "code_revision": subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True,
                                              text=True).stdout.strip(),
              "judged_revision": sidecar.get("program_revision"), "glb_sha256": "sha256:" + glb_sha,
              "inputs": json.loads(args.locations), "dimensions_mm": dims, "order": ["blender", "web", "unreal"],
              "glb_declares": glazing_lamps_glb(ref), "tolerances": {"extents_m": E1_M, "factors": FACTOR_TOLERANCE},
              "blender": blender(load(args.blender), ref, dims, args.blender_observed),
              "web": web(load(args.web), load(args.web_viewer), ref, dims, glb_sha, args.web_observed),
              "unreal": unreal(args.unreal, ref, glb, glb_sha, dims, args.unreal_observed),
              "physics": "none: no engine physics enters the scope"}
    observations = ("extents", "identities", "material_factors", "glazing_and_lamps")
    record["passed"] = all(record[d][o]["result"] == "passed" for d in ("blender", "web", "unreal") for o in observations)
    text = json.dumps(record, indent=1, default=str) + "\n"
    if "/Users/" in text or "/Volumes/" in text or "/private/" in text:
        raise SystemExit("a machine path would be recorded")
    args.record.write_text(text, encoding="utf-8")
    print(json.dumps({d: {o: record[d][o]["result"] for o in observations} for d in ("blender", "web", "unreal")}))
    return 0 if record["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
