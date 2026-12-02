"""Measures behind what the judged views show (C279, TASK-043; RUBRIC.md, checks 1 to 3).

    .venv/bin/python -I -B docs/engineering/stage3-first-shell-c279/checks/view_measures.py \
        --glb SHELL.glb --sidecar SHELL.semantic.json --views VIEWS.png --output FILE.json

The views are read by eye first (VISUAL-ASSESSMENT.md). This script measures what was seen, so that a
reader can check each observation on the delivered bytes:

1. **The side silhouette.** The highest delivered position at each station along the car, and its
   slope. A *terrace* is a station where the slope falls to less than a third of the slope on both
   sides of it and both sides slope by more than 0.15: the outline flattens and steepens again.
2. **The cause, in the source.** For each component, the bounded across-section factors that the
   product computes for each section (SPECIFICATION section 4.6, ``curves.section_factors``), applied
   to the sidecar's recipe. A section whose vertical factor is zero has a zero vertical tangent along
   the car for all its control points, while the top centre line may still be rising or falling
   through it. For each such section the record gives the top centre line's chord slope across the
   two neighbouring spans and the silhouette's slope at the station.
3. **The centre line of the nose and the tail.** The angle between the surface normals of the two
   mirrored halves at the centre plane, on the end faces at mid height (twice the angle of one half's
   normal from the plane's normal direction). A smooth crossing gives 0 degrees.
4. **The shading at the centre line** of the front and rear fixed views: the mean brightness of a
   column of pixels just left and just right of the image's centre column on the body.

These are diagnostics of the views, not rows of the tolerance table, and they pass or fail nothing.
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import math
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[4]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
BODY = ("front-body", "cabin", "rear-body")


def tool(name: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / "tools" / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def body_meshes(document, binary, verify):
    out = {}
    for node in document["nodes"]:
        cls = ((node.get("extras") or {}).get("ontokin") or {}).get("class", "").rsplit("/", 1)[-1]
        if cls in BODY and "mesh" in node:
            positions, normals = [], []
            for prim in document["meshes"][node["mesh"]]["primitives"]:   # one primitive per mirrored half
                positions += verify.read_accessor(document, binary, prim["attributes"]["POSITION"], [])
                normals += verify.read_accessor(document, binary, prim["attributes"]["NORMAL"], [])
            out[node["name"]] = (positions, normals)
    return out


def silhouette(meshes) -> dict:
    top = {}
    for name, (positions, _) in meshes.items():
        for p in positions:
            z = round(p[2], 3)
            if p[1] > top.get(z, (-1.0, ""))[0]:
                top[z] = (p[1], name)
    zs = sorted(top)
    step = 0.01
    samples = []
    z = zs[0]
    while z <= zs[-1] - step:
        a = min(zs, key=lambda v: abs(v - z))
        b = min(zs, key=lambda v: abs(v - z - step))
        if b > a:
            samples.append({"z_m": round(a, 3), "y_m": round(top[a][0], 4), "slope": round((top[b][0] - top[a][0]) / (b - a), 3),
                            "part": top[a][1]})
        z += step
    terraces = []
    for i in range(1, len(samples) - 1):
        s0, s, s1 = (abs(samples[k]["slope"]) for k in (i - 1, i, i + 1))
        if s0 > 0.15 and s1 > 0.15 and s < s0 / 3 and s < s1 / 3:
            terraces.append(samples[i])
    return {"samples": samples, "terraces": terraces}


def slope_at(record_silhouette: dict, station: float) -> float:
    """The silhouette's slope over the 10 mm that start nearest the station."""
    return min(record_silhouette["samples"], key=lambda s: abs(s["z_m"] - station))["slope"]


def section_factor_table(sidecar: dict) -> list:
    from ontokin.parametric.backend import _profile
    from ontokin.parametric.curves import section_factors, segments
    rows = []
    for obj in sidecar["objects"]:
        geometry = obj.get("geometry") or {}
        cls = (obj.get("class") or "").rsplit("/", 1)[-1]
        if cls not in BODY:
            continue
        recipe = geometry.get("source", geometry)
        sections = recipe["sections"]
        profiles = [_profile(s["profile"]) for s in sections]
        closed = profiles[0][2]
        controls = [segments([(p[0], p[1], s["station_m"]) for p in pts], joints, closed)
                    for (pts, joints, _), s in zip(profiles, sections)]
        columns = [[controls[s][seg][i] for s in range(len(sections))] for seg in range(len(controls[0])) for i in range(4)]
        factors = section_factors(columns, lambda j: sections[j].get("joint", "smooth"))
        names = [k["name"] for k in sections[0]["profile"]["knots"]]
        top = names.index("top-centre")
        for j, s in enumerate(sections):
            y = [sec["profile"]["knots"][top]["position_m"][1] for sec in sections]
            rising, chord = None, None
            if 0 < j < len(sections) - 1:
                d0, d1 = y[j] - y[j - 1], y[j + 1] - y[j]
                rising = d0 * d1 > 0
                chord = round((y[j + 1] - y[j - 1]) / (sections[j + 1]["station_m"] - sections[j - 1]["station_m"]), 3)
            rows.append({"part": obj["path"], "section": s["name"], "station_m": round(s["station_m"], 4),
                         "top_centre_y_m": round(y[j], 4), "top_centre_chord_slope": chord,
                         "factors_xyz": None if factors[j] is None else [round(f, 4) for f in factors[j]],
                         "top_centre_strictly_monotone_through": rising,
                         "vertical_tangent_forced_zero_on_a_slope": bool(rising and factors[j] is not None and factors[j][1] == 0.0)})
    return rows


def ridge(meshes) -> list:
    out = []
    for name, (positions, normals) in meshes.items():
        zs = [p[2] for p in positions]
        for label, end in (("min_z_end", min(zs)), ("max_z_end", max(zs))):
            picked = [(p, n) for p, n in zip(positions, normals)
                      if abs(p[2] - end) < 0.06 and 0.02 <= p[0] <= 0.10 and 0.35 <= p[1] <= 0.65]
            if not picked:
                continue
            angles = [2 * math.degrees(math.asin(min(1.0, abs(n[0])))) for _, n in picked]
            out.append({"part": name, "end": label, "end_z_m": round(end, 4), "vertices": len(picked),
                        "angle_between_halves_deg": {"min": round(min(angles), 2), "max": round(max(angles), 2),
                                                     "mean": round(sum(angles) / len(angles), 2)}})
    return [r for r in out if r["angle_between_halves_deg"]["max"] > 0.01]


def centre_shading(views: Path) -> dict:
    from PIL import Image
    image = Image.open(views).convert("L")
    width, height = image.size
    px = image.load()
    out = {}
    # The fixed-view sheet is a 2 x 2 grid: front at the top left, rear at the bottom left.
    for label, (x0, y0) in (("front", (0, 0)), ("rear", (0, height // 2))):
        cx = x0 + width // 4
        rows = range(y0 + int(height * 0.25), y0 + int(height * 0.32))
        left = [px[cx - 4, y] for y in rows]
        right = [px[cx + 4, y] for y in rows]
        out[label] = {"centre_column": cx, "rows": [rows.start, rows.stop],
                      "mean_left": round(sum(left) / len(left), 2), "mean_right": round(sum(right) / len(right), 2),
                      "difference": round(sum(left) / len(left) - sum(right) / len(right), 2)}
    return out


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--glb", type=Path, required=True)
    parser.add_argument("--sidecar", type=Path, required=True)
    parser.add_argument("--views", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args(argv)
    verify = tool("verify_parametric_glb")
    raw = args.glb.read_bytes()
    sidecar = json.loads(args.sidecar.read_text(encoding="utf-8"))
    document, binary = verify.read_glb(raw)
    meshes = body_meshes(document, binary, verify)
    table = section_factor_table(sidecar)
    record_silhouette = silhouette(meshes)
    record = {"schema": "ontokin.c279.view-measures/1",
              "label": "diagnostics of the judged views; no tolerance row, no verdict",
              "glb_sha256": hashlib.sha256(raw).hexdigest(), "program_revision": sidecar["program_revision"],
              "silhouette": record_silhouette, "section_factors": table,
              "sections_with_vertical_tangent_forced_zero_on_a_slope":
                  [{**{k: r[k] for k in ("part", "section", "station_m", "top_centre_y_m", "top_centre_chord_slope", "factors_xyz")},
                    "silhouette_slope_at_station": slope_at(record_silhouette, r["station_m"])}
                   for r in table if r["vertical_tangent_forced_zero_on_a_slope"]],
              "centre_line_ridge": ridge(meshes)}
    if args.views:
        record["views_sha256"] = hashlib.sha256(args.views.read_bytes()).hexdigest()
        record["centre_shading"] = centre_shading(args.views)
    args.output.write_text(json.dumps(record, indent=1) + "\n", encoding="utf-8")
    print(json.dumps({"terraces": [(t["z_m"], t["slope"], t["part"]) for t in record["silhouette"]["terraces"]],
                      "forced_zero": [(r["part"], r["section"], r["station_m"], r["top_centre_chord_slope"], r["silhouette_slope_at_station"]) for r in record["sections_with_vertical_tangent_forced_zero_on_a_slope"]],
                      "ridge": [(r["part"], r["end"], r["angle_between_halves_deg"]["mean"]) for r in record["centre_line_ridge"]],
                      "shading": record.get("centre_shading")}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
