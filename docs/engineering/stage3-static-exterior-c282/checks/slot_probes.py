"""The closing slot's candidates, probed with controlled renders at 2,600 mm under two framings (C282, TASK-006).

    .venv/bin/python -B docs/engineering/stage3-static-exterior-c282/checks/slot_probes.py \
        --output-dir NEW_DIR --record docs/engineering/stage3-static-exterior-c282/evidence/SLOT-PROBES.json

This scope's adaptation of C281's ``checks/slot_visibility.py``, which keeps its bytes. C281 compared
three declared gaps of one construction. This probe compares closing constructions of the complete
exterior (``checks/exterior_source.py``), at the dimensions where C281's views showed the slot: wheelbase
2,600 mm, height 1,450 mm, arch crown clearance 45 mm. The candidates are:

- ``control``: C281's closing construction as it stands, the halves' square closing ends with the
  declared 0.25 mm slot between them and nothing behind it (the generator's source with the two
  ``closure_strip`` parts removed);
- ``strip``: the same ends with each bumper's ``closure_strip``, a thin closed box 20 mm deep whose cap
  lies in the closing plane and spans the slot from the floor to the crown (CLOSING-CONSTRUCTION.md).

Each is rendered through the concise interface and the pinned Blender under two framings:

- ``judged``: the camera of C281's judged views (C281's ``evidence/VIEWS.json``, the ``height`` render), under
  which C281 measured the slot;
- ``fresh``: the exterior's own fresh framing, a camera that stands elsewhere (REQ-009: the result must not
  depend on where the camera stands).

In each framing, inside a stated window on the nose's front face of the three-quarter panel (``WINDOW``,
between the head lamps, below the hood's edge; the panel's label, which differs between revisions, lies
outside it), the slot's column is the one where the control is darkest against the strip, summed over the
window's rows. For each candidate the probe reports the mean and largest dip of that column against
its two neighbours over the rows where the control's dip shows (grey levels of 255). It also reports the
largest mean dip at the other columns within 80 pixels, over the same rows: the image's own noise. The
numbers support the reading of the views and do not replace it. Images are decoded with macOS's ``sips``.
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
C281 = ROOT / "docs/engineering/stage3-arch-correction-c281"
for path in (str(ROOT), str(HERE), str(C281 / "checks")):
    if path not in sys.path:
        sys.path.insert(0, path)
import exterior_source  # noqa: E402
import readiness_views  # noqa: E402  (C281's render through the interface and the pinned Blender)

DIMENSIONS = {"wheelbase": "2600[mm]", "height": "1450[mm]", "crown": "45[mm]"}
PANEL = (1024, 768, 1024, 768)      # the three-quarter panel of the 2,048 × 1,536 contact sheet: x, y, w, h
WINDOW = (150, 280, 440, 660)        # the nose's front face in that panel, both framings: x0, x1, y0, y1
NEAR = 40                            # columns on either side of the slot's column in which noise is measured
SHOWS = 1.0                          # a row is in the slot when the control's dip there exceeds this (grey levels)
STRIP_PART = re.compile(r'    public part closure_strip @ "closure-strip": ClosureStrip \{\n(?:        .*\n)*?    \}\n')


def sha(data: bytes) -> str:
    return "sha256:" + hashlib.sha256(data).hexdigest()


def candidates() -> dict:
    text = exterior_source.engineering(DIMENSIONS["wheelbase"], DIMENSIONS["height"], DIMENSIONS["crown"])
    control, removed = STRIP_PART.subn("", text)
    if removed != 2:
        raise SystemExit(f"expected the two closure_strip parts, found {removed}")
    return {"control": exterior_source.bundle(control)[1], "strip": exterior_source.bundle(text)[1]}


def grey(png: Path, work: Path) -> list[list[float]]:
    x, y, w, h = PANEL
    bmp = work / (png.stem + ".bmp")
    subprocess.run(["/usr/bin/sips", "-c", str(h), str(w), "--cropOffset", str(y), str(x), str(png), "-s", "format", "bmp",
                    "--out", str(bmp)], check=True, capture_output=True)
    import struct
    data = bmp.read_bytes()
    offset = struct.unpack_from("<I", data, 10)[0]
    width, height = struct.unpack_from("<ii", data, 18)
    depth = struct.unpack_from("<H", data, 28)[0] // 8
    stride = ((width * depth + 3) // 4) * 4
    rows = [[sum(data[offset + r * stride + c * depth:offset + r * stride + c * depth + 3]) / 3 for c in range(width)]
            for r in range(abs(height))]
    return rows[::-1] if height > 0 else rows


def measure(panels: dict) -> dict:
    control, strip = panels["control"], panels["strip"]
    x0, x1, y0, y1 = WINDOW
    column = max(range(x0 + 1, x1 - 1), key=lambda c: sum(strip[r][c] - control[r][c] for r in range(y0, y1)))

    def dip(rows, r, c):
        return (rows[r][c - 1] + rows[r][c + 1]) / 2 - rows[r][c]
    rows = [r for r in range(y0, y1) if dip(control, r, column) > SHOWS]
    out = {"window_in_panel": {"x": [x0, x1], "y": [y0, y1]}, "column_in_panel": column, "rows_in_slot": len(rows),
           "row_range": [min(rows), max(rows)] if rows else None, "candidates": {}}
    if not rows:
        return out
    for name, image in panels.items():
        dips = [dip(image, r, column) for r in rows]
        others = [abs(sum(dip(image, r, c) for r in rows) / len(rows))
                  for c in range(max(x0 + 1, column - NEAR), min(x1 - 1, column + NEAR + 1)) if abs(c - column) > 2]
        out["candidates"][name] = {"mean_dip": round(sum(dips) / len(dips), 3), "largest_dip": round(max(dips), 3),
                                   "noise_largest_mean_dip_at_other_columns": round(max(others), 3)}
    return out


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--record", type=Path, required=True)
    parser.add_argument("--measure-only", action="store_true", help="measure the images of an existing output directory")
    args = parser.parse_args(argv)
    if args.measure_only:
        record = json.loads(args.record.read_text(encoding="utf-8"))
        with tempfile.TemporaryDirectory(prefix="c282-slot-") as tmp:
            for frame in record["framings"]:
                panels = {name: grey(args.output_dir / f"{name}-{frame}-views.png", Path(tmp)) for name in record["candidates"]}
                same = record["measures"][frame]["same_camera"]
                record["measures"][frame] = measure(panels) | {"same_camera": same}
        args.record.write_text(json.dumps(record, indent=1) + "\n", encoding="utf-8")
        print(json.dumps(record["measures"], indent=1))
        return 0
    args.output_dir.mkdir(parents=True, exist_ok=False)
    judged = json.loads((C281 / "evidence/VIEWS.json").read_text(encoding="utf-8"))["renders"]["height"]
    framings = {"judged": {"views_camera": judged["views"]["camera"], "highlight_camera": judged["highlight"]["camera"]},
                "fresh": None}
    bundles = candidates()
    record = {"schema": "ontokin.c282.slot-probes/1", "task": "TASK-006", "requirement": ["REQ-009", "REQ-010"],
              "code_revision": subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip(),
              "dimensions": DIMENSIONS, "closure_gap": exterior_source.PARAMS["closure_gap"][2],
              "candidates": {"control": "the generator's source without the two closure_strip parts",
                             "strip": "the generator's source with each bumper's closure_strip"},
              "framings": {"judged": "C281's judged views' camera (evidence/VIEWS.json, height)",
                           "fresh": "the exterior's own fresh framing"},
              "panel": "three-quarter", "renders": {}, "measures": {}}
    with tempfile.TemporaryDirectory(prefix="c282-slot-") as tmp:
        tmp = Path(tmp)
        for frame, framing in framings.items():
            panels = {}
            for name, bundle in bundles.items():
                label = f"{name}-{frame}"
                result = readiness_views.render(label, bundle, tmp, args.output_dir, framing)
                record["renders"][label] = {"revision": result["revision"], "glb_sha256": result["glb_sha256"],
                                            "views_file": result["views"]["file"], "views_sha256": result["views"]["sha256"],
                                            "highlight_file": result["highlight"]["file"],
                                            "highlight_sha256": result["highlight"]["sha256"],
                                            "views_camera": result["views_camera"]}
                panels[name] = grey(args.output_dir / f"{label}-views.png", tmp)
            record["measures"][frame] = measure(panels)
            record["measures"][frame]["same_camera"] = (record["renders"][f"control-{frame}"]["views_camera"]
                                                        == record["renders"][f"strip-{frame}"]["views_camera"])
    text = json.dumps(record, indent=1) + "\n"
    if "/Users/" in text:
        raise SystemExit("a home-directory path would be recorded")
    args.record.parent.mkdir(parents=True, exist_ok=True)
    args.record.write_text(text, encoding="utf-8")
    print(json.dumps(record["measures"], indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
