"""The exterior's declaration of boundaries for tools/parametric_boundary_check.py (C283, TASK-012; REQ-009, DEC-006,
DEC-007).

    .venv/bin/python -B docs/engineering/stage3-geometry-repair-c283/checks/boundary_declaration.py \
        --wheelbase 2700 [--front-overhang 850 --rear-overhang 850] --output DECLARATION.json

The declaration is the scope's, not the tool's: the tool knows no name of the car. For a configuration, it declares:

- **intended to close** (DEC-006), at each closing end: the closing section's curve of each bumper half
  (``nose-closure`` and ``tail-closure``, with their mirrors), from the crown to the floor; and each half's
  ``floor-centre`` curve over the lower rounding, from the nose section to the closing section at the front and from
  the closing section to the tail section at the rear (stations measured from the rear end: the tail section at
  ``TAIL_REACH``, the nose section at the closing station less ``NOSE_REACH``);
- **intentional openings** (DEC-006), measured and reported but not judged: the floor centre of the open underside, the
  ``floor-centre`` curves of the hood, the cabin and the rear quarter, and the bumpers' ``floor-centre`` curves from the
  nose or tail section to the bumper section (which C283's selected closing form closes as well; CLOSING-REPAIR.md).

The threshold is DEC-007's: the existing tolerance of row SB for edges that two parts share, 0.01 mm.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

THRESHOLD_M = 0.00001
NOSE_REACH = 0.120        # the nose section's distance before the front closing station
TAIL_REACH = 0.120        # the tail section's distance after the rear closing station
BUMPER_REACH = 0.300      # the bumper sections' distance from their closing stations
SCHEMA = "ontokin.boundary-declaration/1"


def declaration(wheelbase_m: float, front_overhang_m: float = 0.85, rear_overhang_m: float = 0.85) -> dict:
    front = rear_overhang_m + wheelbase_m + front_overhang_m
    ends = (("car.front_bumper", "nose-closure", front - NOSE_REACH, front, front - BUMPER_REACH, front - NOSE_REACH),
            ("car.rear_bumper", "tail-closure", 0.0, TAIL_REACH, TAIL_REACH, BUMPER_REACH))
    boundaries = []
    for obj, closing, low, high, open_low, open_high in ends:
        for mirror in ("", ":mirror"):
            boundaries.append({"name": f"{obj} {closing}{mirror}: the closing section", "intent": "closed",
                               "object": obj, "curve": closing + mirror})
            boundaries.append({"name": f"{obj} floor-centre{mirror}: the lower rounding", "intent": "closed",
                               "object": obj, "curve": "floor-centre" + mirror,
                               "within": {"axis": "z", "min": round(low, 6), "max": round(high, 6)}})
            boundaries.append({"name": f"{obj} floor-centre{mirror}: the underside to the bumper section (DEC-006)",
                               "intent": "open", "object": obj, "curve": "floor-centre" + mirror,
                               "within": {"axis": "z", "min": round(open_low, 6), "max": round(open_high, 6)}})
    for obj in ("car.hood", "car.cabin", "car.rear_quarter"):
        for mirror in ("", ":mirror"):
            boundaries.append({"name": f"{obj} floor-centre{mirror}: the open underside (DEC-006)", "intent": "open",
                               "object": obj, "curve": "floor-centre" + mirror})
    return {"schema": SCHEMA, "threshold_m": THRESHOLD_M,
            "configuration": {"wheelbase_m": wheelbase_m, "front_overhang_m": front_overhang_m,
                              "rear_overhang_m": rear_overhang_m, "front_closing_station_m": round(front, 6),
                              "rear_closing_station_m": 0.0},
            "boundaries": boundaries}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--wheelbase", type=float, required=True, help="millimetres")
    parser.add_argument("--front-overhang", type=float, default=850.0, help="millimetres")
    parser.add_argument("--rear-overhang", type=float, default=850.0, help="millimetres")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args(argv)
    record = declaration(args.wheelbase / 1000, args.front_overhang / 1000, args.rear_overhang / 1000)
    args.output.write_text(json.dumps(record, indent=1) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
