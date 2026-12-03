"""Whether the closing ends' slot shows in the fixed views, at three declared widths (C280, change 11).

    .venv/bin/python -B docs/engineering/stage3-shell-correction-c280/checks/slot_visibility.py \
        --output-dir NEW_DIR --record evidence/SLOT-VISIBILITY.json

The rubric (C279's, kept unchanged) asks that "the slots of the closing ends are below 1 mm and do not
show". This check renders the engineering copy at C279's judged dimensions (2,700, 1,500, 60 mm) with
the declared ``closure_gap`` at 0.5, 0.25 and 0.2 mm, through the concise interface and the pinned Blender,
all three under the framing of the first (``checks/readiness_views.py``'s ``render``). In the
three-quarter view it finds the image column where the 0.5 mm render is darkest against the 0.2 mm one
(the nose's centre line, where the slot is), and reports for each width the mean and largest dip of that
column against its two neighbours, in grey levels of 255, over the rows where the renders differ. A dip
near the image's own noise is a slot that does not show. Images are decoded with macOS's ``sips``.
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
PANEL = (1024, 768, 1024, 768)      # the three-quarter panel of the 2,048 × 1,536 contact sheet: x, y, w, h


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
    args = parser.parse_args(argv)
    args.output_dir.mkdir(parents=True, exist_ok=False)
    renders, framing = {}, None
    with tempfile.TemporaryDirectory(prefix="c280-slot-") as tmp:
        tmp = Path(tmp)
        for width in WIDTHS:
            text = shell_source.engineering("2700[mm]", "1500[mm]", "60[mm]")
            declared = f'"closure-gap": Length = {shell_source.PARAMS["closure_gap"][2]}'
            text = text.replace(declared, f'"closure-gap": Length = {width}[mm]')
            if text.count(f'"closure-gap": Length = {width}[mm]') != 2:
                raise SystemExit("the two closing components' declared gap was not found")
            result = readiness_views.render(f"gap-{width}", shell_source.bundle(text)[1], tmp, args.output_dir, framing)
            if framing is None:
                framing = {"views_camera": result["views_camera"], "highlight_camera": result["highlight_camera"]}
            renders[width] = {"revision": result["revision"], "glb_sha256": result["glb_sha256"],
                              "views_sha256": result["views"]["sha256"],
                              "same_camera": result["views_camera"] == framing["views_camera"]}
        panels = {w: grey(args.output_dir / f"gap-{w}-views.png", tmp) for w in WIDTHS}
    wide, narrow = panels["0.5"], panels["0.2"]
    height, width = len(wide), len(wide[0])
    changed = [r for r in range(height) if any(abs(wide[r][c] - narrow[r][c]) >= 1 for c in range(width))]
    column = min(range(1, width - 1), key=lambda c: sum(wide[r][c] - narrow[r][c] for r in changed))
    record = {"schema": "ontokin.c280.slot-visibility/1",
              "code_revision": subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip(),
              "dimensions": {"wheelbase": "2700[mm]", "overall_height": "1500[mm]", "arch_crown_clearance": "60[mm]"},
              "declared_in_source": shell_source.PARAMS["closure_gap"][2], "renders": renders,
              "panel": "three-quarter", "column_in_panel": column,
              "rows_in_panel": [min(changed), max(changed)] if changed else None, "dips": {}}
    for w, rows in panels.items():
        dips = [(rows[r][column - 1] + rows[r][column + 1]) / 2 - rows[r][column] for r in changed]
        record["dips"][w] = {"mean": round(sum(dips) / len(dips), 3) if dips else None, "largest": round(max(dips), 3) if dips else None}
    args.record.write_text(json.dumps(record, indent=1) + "\n", encoding="utf-8")
    print(json.dumps(record["dips"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
