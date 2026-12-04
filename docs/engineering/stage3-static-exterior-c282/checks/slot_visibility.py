"""Row SL: the slot check of REQ-009 on any configuration's delivery, under two framings (C282, TASK-017).

    TMPDIR="$(cd "$TMPDIR" && pwd -P)/" .venv/bin/python -B docs/engineering/stage3-static-exterior-c282/checks/slot_visibility.py \
        --bundle NAME=BUNDLE.json [--bundle ...] --output-dir NEW_DIR [--record FILE]
    ... slot_visibility.py --measure-only --output-dir DIR --record FILE

This scope's generalization of ``checks/slot_probes.py`` (TASK-006), itself an adaptation of C281's
``checks/slot_visibility.py``, which keeps its bytes. The probe compared two candidates at one configuration; this
check takes any configuration's accepted source (a bundle) as the **candidate** and makes its **control** by removing
the two bumpers' ``closure_strip`` parts from the same source (``slot_probes.STRIP_PART``): the control shows the
slot that the strips close. Both are delivered through the concise interface and rendered by its ``preview`` with the
pinned Blender 5.2.5, under two framings:

- ``judged``: the camera of C281's judged views (C281's ``evidence/VIEWS.json``, the ``height`` render, ``views.camera``);
- ``fresh``: the candidate's own fresh framing; the control is rendered with the candidate's camera, so that within a
  framing both images share one camera (each render's stored camera is compared with the one asked for).

**The measure** (CRITERIA.md, row SL; CLOSING-CONSTRUCTION.md):

- *The window.* In the three-quarter panel of the contact sheet (``PANEL``), a stated window on the nose's front face:
  the slot's line (``x = 0`` at the nose's closing station, from the closing section's floor to its crown, 220 to
  740 mm) is projected with the render's own orthographic camera (``project``: Blender's ``track_quat('-Z', 'Y')``
  orientation of the view direction ``VIEW``, the glTF importer's ``(x, -z, y)``); the window's columns are those within
  ``HALF_WIDTH`` pixels of the projected line and its rows those between the projected crown and floor, less the
  ``INSET`` row at each end, so that the window lies inside the face: the first whole row under the projected crown
  still holds the face's top edge, whose outline darkens the candidate and the control alike (readiness run 3, the
  start configuration's fresh framing: crown at row 520.63, edge dips 3.7 and 4.0 in row 521; the owner's decision
  of 2026-12-03 keeps the window inside the face). At the
  probe's configuration (2,600 mm) this places the line at the probe's columns 211 (judged) and 198 (fresh).
- *The column.* The column of the window where the control is darkest against the candidate, summed over the window's
  rows (the slot's column).
- *The rows.* Every row of the window. (The rows where the control's dip at that column exceeds ``SHOWS``, 1 grey
  level, are reported as ``rows_in_slot`` and decide nothing. Until the owner's decision of 2026-12-03 the dips were
  taken over those rows only; where the control barely shows the slot that left two or three noisy rows to decide
  the verdict, and readiness run 3's ex1 passed on three rows and failed on two.)
- *The dips.* A column's dip in a row is the mean of its two neighbours less its own grey level (0 to 255). For each
  image, the mean dip of the slot's column over the rows, and the noise: the largest mean dip, over the same rows,
  of the other columns within ``NEAR`` (40) pixels (columns at most 2 pixels from the slot's are not counted).
- *The threshold.* SL passes in a framing when the candidate's mean dip is at most its noise; the row passes when it
  passes in both framings. The control is judged by the same threshold at the same column (``control_fails``: its mean
  dip above its noise); that is SL's control (``checks/controls.py``). Where the control itself does not show the
  slot (``control_shows_slot`` false, the same test), the record says so: the candidate's pass there shows only that
  the framing shows no slot in either image.

The numbers support the reading of the views and do not replace it (CRITERIA.md, section 3). Images are decoded with
macOS's ``sips``. ``--measure-only`` measures an existing output directory again from its record.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
from pathlib import Path
import struct
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
C281 = ROOT / "docs/engineering/stage3-arch-correction-c281"
for path in (str(ROOT), str(HERE)):
    if path not in sys.path:
        sys.path.insert(0, path)

PANEL = (1024, 768, 1024, 768)      # the three-quarter panel of the 2,048 x 1,536 contact sheet: x, y, w, h
VIEW = (1.0, -1.0, 0.7)             # the three-quarter view's direction (ontokin/authoring/preview_settings.py)
HALF_WIDTH = 65                     # the window's columns on either side of the projected slot (the probe's 130-pixel window)
NEAR = 40                           # columns on either side of the slot's column in which noise is measured
SHOWS = 1.0                         # rows where the control's dip exceeds this are reported (grey levels); they decide nothing
INSET = 1                           # rows left out at each end of the window: the face's top and bottom edges
SLOT_FLOOR_M, SLOT_CROWN_M = 0.22, 0.74   # the nose closing section's floor and crown (exterior_source.STRIPS)


def sha(data: bytes) -> str:
    return "sha256:" + hashlib.sha256(data).hexdigest()


def blender() -> Path:
    base = ROOT.parent.parent if ROOT.parent.name == "OntoKin-worktrees" else ROOT.parent
    return base / "OntoKin-local/tools/blender-5.2.5-macos-arm64/Blender.app/Contents/MacOS/Blender"


def judged_camera() -> dict:
    return json.loads((C281 / "evidence/VIEWS.json").read_text(encoding="utf-8"))["renders"]["height"]["views"]["camera"]


def control_of(bundle: dict) -> dict:
    """The same source without the two bumpers' closure strips."""
    import slot_probes
    out = json.loads(json.dumps(bundle))
    text, removed = slot_probes.STRIP_PART.subn("", out["entry"]["source"])
    if removed != 2:
        raise ValueError(f"expected the two closure_strip parts, found {removed}")
    out["entry"]["source"] = text
    return out


def project(point_gltf, camera: dict, width: int = PANEL[2], height: int = PANEL[3]) -> tuple:
    """A glTF world point's pixel in a view of the orthographic camera (column, row from the top)."""
    p = (point_gltf[0], -point_gltf[2], point_gltf[1])
    n = math.sqrt(sum(c * c for c in VIEW))
    d = [c / n for c in VIEW]
    up = [(0.0, 0.0, 1.0)[i] - d[2] * d[i] for i in range(3)]
    m = math.sqrt(sum(c * c for c in up))
    up = [c / m for c in up]
    right = [up[1] * d[2] - up[2] * d[1], up[2] * d[0] - up[0] * d[2], up[0] * d[1] - up[1] * d[0]]
    q = [p[i] - camera["center"][i] for i in range(3)]
    pixel = camera["ortho_scale"] / width
    return (width / 2 + sum(a * b for a, b in zip(q, right)) / pixel, height / 2 - sum(a * b for a, b in zip(q, up)) / pixel)


def window(camera: dict, nose_station_m: float) -> tuple:
    top = project((0.0, SLOT_CROWN_M, nose_station_m), camera)
    bottom = project((0.0, SLOT_FLOOR_M, nose_station_m), camera)
    column = round((top[0] + bottom[0]) / 2)
    return (column - HALF_WIDTH, column + HALF_WIDTH, math.ceil(min(top[1], bottom[1])) + INSET,
            math.floor(max(top[1], bottom[1])) - INSET + 1)


def grey(png: Path, work: Path) -> list[list[float]]:
    """The three-quarter panel as rows of grey levels (top row first)."""
    x, y, w, h = PANEL
    bmp = work / (png.stem + ".bmp")
    subprocess.run(["/usr/bin/sips", "-c", str(h), str(w), "--cropOffset", str(y), str(x), str(png), "-s", "format", "bmp",
                    "--out", str(bmp)], check=True, capture_output=True)
    data = bmp.read_bytes()
    offset = struct.unpack_from("<I", data, 10)[0]
    width, height = struct.unpack_from("<ii", data, 18)
    depth = struct.unpack_from("<H", data, 28)[0] // 8
    stride = ((width * depth + 3) // 4) * 4
    rows = [[sum(data[offset + r * stride + c * depth:offset + r * stride + c * depth + 3]) / 3 for c in range(width)]
            for r in range(abs(height))]
    return rows[::-1] if height > 0 else rows


def dip(rows, r, c) -> float:
    return (rows[r][c - 1] + rows[r][c + 1]) / 2 - rows[r][c]


def measure(control: list, candidate: list, win: tuple) -> dict:
    """The slot's column, its rows, each image's mean dip there and its noise, and the verdict (see the docstring)."""
    x0, x1, y0, y1 = win
    x0, x1 = max(x0, 1), min(x1, len(control[0]) - 2)
    column = max(range(x0 + 1, x1 - 1), key=lambda c: sum(candidate[r][c] - control[r][c] for r in range(y0, y1)))
    shown = [r for r in range(y0, y1) if dip(control, r, column) > SHOWS]
    rows = list(range(y0, y1))
    out = {"window_in_panel": {"x": [x0, x1], "y": [y0, y1]}, "column_in_panel": column, "rows_measured": len(rows),
           "rows_in_slot": len(shown), "row_range": [min(shown), max(shown)] if shown else None, "images": {}}
    for name, image in (("control", control), ("candidate", candidate)):
        dips = [dip(image, r, column) for r in rows]
        others = [abs(sum(dip(image, r, c) for r in rows) / len(rows))
                  for c in range(max(x0 + 1, column - NEAR), min(x1 - 1, column + NEAR + 1)) if abs(c - column) > 2]
        out["images"][name] = {"mean_dip": round(sum(dips) / len(dips), 3), "largest_dip": round(max(dips), 3),
                               "noise_largest_mean_dip_at_other_columns": round(max(others), 3)}
    cand, ctrl = out["images"]["candidate"], out["images"]["control"]
    shows = ctrl["mean_dip"] > ctrl["noise_largest_mean_dip_at_other_columns"]
    out.update(measurable=True, passed=cand["mean_dip"] <= cand["noise_largest_mean_dip_at_other_columns"],
               control_fails=shows, control_shows_slot=shows)
    return out


def render(label: str, bundle: dict, work: Path, out: Path, camera: dict | None) -> dict:
    """The candidate's or control's views through the interface's preview (no highlight view)."""
    from ontokin.authoring.interface import AuthoringInterface
    from ontokin.authoring.preview import Previewer
    ui = AuthoringInterface.create_project(work / label / "store", label, bundle, outputs=work / label / "out",
                                           call_timeout=900, previewer=Previewer(blender(), render_timeout=900))
    try:
        revision = ui.accepted()
        glb, _ = ui.glb_bytes(revision, timeout=900)
        if camera is not None:
            previews = work / label / "out" / "previews"
            previews.mkdir(parents=True, exist_ok=True)
            (previews / "framing.json").write_text(json.dumps(camera, sort_keys=True), encoding="utf-8")
        preview = ui.call("preview", {"revision": revision, "fresh_framing": camera is None})
        if "error" in preview:
            raise RuntimeError(f"{label}: preview failed: {preview['error']}")
        views = Path(preview["large"]["path"]).read_bytes()
        used = json.loads((work / label / "out" / "previews" / "framing.json").read_text(encoding="utf-8"))
    finally:
        ui.close()
    out.mkdir(parents=True, exist_ok=True)
    (out / f"{label}-views.png").write_bytes(views)
    return {"revision": revision, "glb_sha256": sha(glb), "views_file": f"{label}-views.png", "views_sha256": sha(views),
            "camera": used, "same_camera_as_asked": camera is None or used == camera}


def nose_station(bundle: dict) -> float:
    """The nose's closing station from the configuration's own source: rear_overhang + wheelbase + front_overhang."""
    import re
    text = bundle["entry"]["source"]
    values = {k: float(re.search(rf"\b{k} = ([\d.]+)\[mm\];", text).group(1)) / 1000
              for k in ("wheelbase", "front_overhang", "rear_overhang")}
    return values["rear_overhang"] + values["wheelbase"] + values["front_overhang"]


def run(bundles: dict, output_dir: str, candidates: dict | None = None) -> dict:
    """Row SL for each named bundle file. ``candidates`` may give another candidate bundle (the controls' use)."""
    out_dir = Path(output_dir)
    out_dir.mkdir(parents=True, exist_ok=False)
    record = {"schema": "ontokin.c282.slot-visibility/1", "row": "SL", "requirement": "REQ-009",
              "code_revision": subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip(),
              "blender": "OntoKin-local/tools/blender-5.2.5-macos-arm64", "panel": "three-quarter",
              "framings": {"judged": "C281's judged views' camera (evidence/VIEWS.json, height)",
                           "fresh": "the candidate's own fresh framing; the control rendered with the candidate's camera"},
              "configurations": {}}
    with tempfile.TemporaryDirectory(prefix="c282-sl-") as tmp:
        tmp = Path(tmp)
        for name, path in bundles.items():
            bundle = json.loads(Path(path).read_text(encoding="utf-8"))
            candidate = bundle if not candidates or name not in candidates else candidates[name]
            control = control_of(bundle)
            station = nose_station(bundle)
            entry = {"nose_station_m": station, "renders": {}, "framings": {}}
            for frame in ("judged", "fresh"):
                camera = judged_camera() if frame == "judged" else None
                cand = render(f"{name}-candidate-{frame}", candidate, tmp, out_dir, camera)
                ctrl = render(f"{name}-control-{frame}", control, tmp, out_dir, cand["camera"])
                entry["renders"][f"candidate-{frame}"] = cand
                entry["renders"][f"control-{frame}"] = ctrl
                win = window(cand["camera"], station)
                result = measure(grey(out_dir / ctrl["views_file"], tmp), grey(out_dir / cand["views_file"], tmp), win)
                result["same_camera"] = cand["camera"] == ctrl["camera"] and cand["same_camera_as_asked"]
                result["passed"] = result["passed"] and result["same_camera"]
                entry["framings"][frame] = result
            entry["passed"] = all(f["passed"] for f in entry["framings"].values())
            record["configurations"][name] = entry
    record["passed"] = all(e["passed"] for e in record["configurations"].values())
    (out_dir / "SLOT.json").write_text(json.dumps(record, indent=1) + "\n", encoding="utf-8")
    return record


def remeasure(output_dir: Path, record: dict) -> dict:
    with tempfile.TemporaryDirectory(prefix="c282-sl-") as tmp:
        for entry in record["configurations"].values():
            for frame, result in entry["framings"].items():
                cand, ctrl = entry["renders"][f"candidate-{frame}"], entry["renders"][f"control-{frame}"]
                again = measure(grey(output_dir / ctrl["views_file"], Path(tmp)), grey(output_dir / cand["views_file"], Path(tmp)),
                                window(cand["camera"], entry["nose_station_m"]))
                again["same_camera"] = result["same_camera"]
                again["passed"] = again["passed"] and again["same_camera"]
                entry["framings"][frame] = again
            entry["passed"] = all(f["passed"] for f in entry["framings"].values())
    record["passed"] = all(e["passed"] for e in record["configurations"].values())
    record["measured_again"] = {
        "code_revision": subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip(),
        "note": "the renders are those of code_revision; the window, column, rows and dips are measured again"}
    return record


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--bundle", action="append", default=[], help="NAME=PATH of a configuration's bundle")
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--record", type=Path)
    parser.add_argument("--measure-only", action="store_true")
    args = parser.parse_args(argv)
    if args.measure_only:
        record = remeasure(args.output_dir, json.loads((args.record or args.output_dir / "SLOT.json").read_text(encoding="utf-8")))
    else:
        record = run(dict(b.split("=", 1) for b in args.bundle), str(args.output_dir))
    text = json.dumps(record, indent=1) + "\n"
    if args.record:
        args.record.write_text(text, encoding="utf-8")
    print(json.dumps({n: {f: {k: r.get(k) for k in ("column_in_panel", "rows_in_slot", "images", "passed")}
                          for f, r in e["framings"].items()} for n, e in record["configurations"].items()}, indent=1))
    return 0 if record["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
