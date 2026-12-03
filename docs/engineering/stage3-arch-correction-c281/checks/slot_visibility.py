"""Whether the closing ends' slot shows in the fixed views, at three declared widths (C281, TASK-015).

    .venv/bin/python -B docs/engineering/stage3-arch-correction-c281/checks/slot_visibility.py \
        --output-dir NEW_DIR --record evidence/SLOT-VISIBILITY.json

This scope's copy of C280's ``checks/slot_visibility.py``, which keeps its bytes, with two changes, for the
controlled renders that the plan asks of a line the rows pass. The judged views show a faint vertical line
on the nose's front face of the 2,600 mm revisions (``constructed``, ``corrected``), and not on the judged
shell's. C280's own views of its 2,600 mm revisions show it at the same place. So:

- the dimensions are those of ``corrected``: 2,600 mm, 1,450 mm, 60 mm (C280's were the judged 2,700, 1,500
  and 60 mm);
- every render uses the camera of the judged views (``evidence/VIEWS.json``, the ``height`` render's
  ``views.camera`` and ``highlight.camera``), not the first render's fresh framing, so the nose stands where
  it stands in ``corrected-views.png``.

C280's text follows.

The rubric (C279's, kept unchanged) asks that "the slots of the closing ends are below 1 mm and do not
show". This check renders the engineering copy at C279's judged dimensions (2,700, 1,500, 60 mm) with
the declared ``closure_gap`` at 0.5, 0.25 and 0.2 mm, through the concise interface and the pinned Blender,
all three under the framing of the first (``checks/readiness_views.py``'s ``render``). In the
three-quarter view, inside a stated window on the nose's front face (``WINDOW``, in the panel's pixels,
under this framing), it finds the column where the 0.5 mm render is darkest against the 0.2 mm one (the
nose's centre line, where the slot is), and reports for each width the mean and largest dip of that column
against its two neighbours, in grey levels of 255, over the window's rows, and the largest such mean dip at
the window's other columns (the image's own noise). The numbers support the reading of the views and do not
replace it: whether the slot shows is judged in the views, as the rubric asks of every visual check.
Images are decoded with macOS's ``sips``. ``--measure-only`` measures an existing output directory again.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import struct
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
for path in (str(ROOT), str(HERE)):
    if path not in sys.path:
        sys.path.insert(0, path)
import readiness_views  # noqa: E402
import shell_source  # noqa: E402

WIDTHS = ("0.5", "0.25", "0.2")
DIMENSIONS = ("2600[mm]", "1450[mm]", "60[mm]")
PANEL = (1024, 768, 1024, 768)      # the three-quarter panel of the 2,048 × 1,536 contact sheet: x, y, w, h
WINDOW = (150, 260, 500, 600)       # the nose's front face in that panel: x0, x1, y0, y1 (below the hood's edge)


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


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--record", type=Path, required=True)
    parser.add_argument("--measure-only", action="store_true", help="measure the images of an existing output directory")
    args = parser.parse_args(argv)
    renders = {}
    judged = json.loads((HERE.parent / "evidence/VIEWS.json").read_text(encoding="utf-8"))["renders"]["height"]
    framing = {"views_camera": judged["views"]["camera"], "highlight_camera": judged["highlight"]["camera"]}
    if args.measure_only:
        renders = json.loads(args.record.read_text(encoding="utf-8"))["renders"]
    else:
        args.output_dir.mkdir(parents=True, exist_ok=False)
    with tempfile.TemporaryDirectory(prefix="c281-slot-") as tmp:
        tmp = Path(tmp)
        for width in WIDTHS if not args.measure_only else ():
            text = shell_source.engineering(*DIMENSIONS)
            declared = f'"closure-gap": Length = {shell_source.PARAMS["closure_gap"][2]}'
            text = text.replace(declared, f'"closure-gap": Length = {width}[mm]')
            if text.count(f'"closure-gap": Length = {width}[mm]') != 2:
                raise SystemExit("the two closing components' declared gap was not found")
            result = readiness_views.render(f"gap-{width}", shell_source.bundle(text)[1], tmp, args.output_dir, framing)
            renders[width] = {"revision": result["revision"], "glb_sha256": result["glb_sha256"],
                              "views_sha256": result["views"]["sha256"],
                              "same_camera": result["views_camera"] == framing["views_camera"]}
        panels = {w: grey(args.output_dir / f"gap-{w}-views.png", tmp) for w in WIDTHS}
    wide, narrow = panels["0.5"], panels["0.2"]
    x0, x1, y0, y1 = WINDOW
    changed = list(range(y0, y1))
    column = min(range(x0 + 1, x1 - 1), key=lambda c: sum(wide[r][c] - narrow[r][c] for r in changed))
    record = {"schema": "ontokin.c281.slot-visibility/1",
              "code_revision": subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip(),
              "dimensions": dict(zip(("wheelbase", "overall_height", "arch_crown_clearance"), DIMENSIONS)),
              "framing": "the judged views' camera (evidence/VIEWS.json, height)",
              "declared_in_source": shell_source.PARAMS["closure_gap"][2], "renders": renders,
              "panel": "three-quarter", "column_in_panel": column,
              "window_in_panel": {"x": [x0, x1], "y": [y0, y1]}, "dips": {}, "noise": {}}

    def dip(rows, c):
        return sum((rows[r][c - 1] + rows[r][c + 1]) / 2 - rows[r][c] for r in changed) / len(changed)
    for w, rows in panels.items():
        dips = [(rows[r][column - 1] + rows[r][column + 1]) / 2 - rows[r][column] for r in changed]
        others = sorted(abs(dip(rows, c)) for c in range(x0 + 1, x1 - 1) if abs(c - column) > 2)
        record["dips"][w] = {"mean": round(sum(dips) / len(dips), 3), "largest": round(max(dips), 3)}
        record["noise"][w] = {"largest_mean_dip_at_other_columns": round(others[-1], 3)}
    args.record.write_text(json.dumps(record, indent=1) + "\n", encoding="utf-8")
    print(json.dumps({"column": column, "dips": record["dips"], "noise": record["noise"]}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
