"""The stations of every loft at every executed configuration (C280, TASK-020, TASK-022).

    .venv/bin/python -B docs/engineering/stage3-shell-correction-c280/checks/stations.py \
        --run-dir ../OntoKin-local/c280/configurations/run-1 --record evidence/STATIONS.json

Reads the delivered sidecar (``shell.semantic.json``) of each configuration directory that
``checks/configurations.py`` wrote, and checks, from the evaluated stations of the source:

- the stations of each body loft increase strictly;
- the rear joint stands behind the rear arch's last station (the rear body's ``rear-arch-4``) and the cowl
  ahead of the front arch's first (``front-arch-0``), so no shared boundary lies within an arch's span;
- each arch is a loft opening whose first and last sections are interior sections and whose knots are not
  the profile's end knots, so the opening touches no outer boundary.

Standard library only; it imports nothing of ``ontokin/``.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import sys

BODY = ("car.front_body", "car.cabin", "car.rear_body")


def check(sidecar: dict) -> dict:
    lofts = {o["path"]: o["geometry"]["source"] for o in sidecar["objects"] if o["path"] in BODY}
    out = {"lofts": {}, "passed": True}
    for path in BODY:
        source = lofts[path]
        stations = [(s["name"], s["station_m"]) for s in source["sections"]]
        steps = [b[1] - a[1] for a, b in zip(stations, stations[1:])]
        strict = all(step > 0 for step in steps)
        names = [n for n, _ in stations]
        knots = [k["name"] for k in source["sections"][0]["profile"]["knots"]]
        openings = []
        for opening in source.get("openings", []):
            first, last = names.index(opening["first_section"]), names.index(opening["last_section"])
            k1, k2 = knots.index(opening["first_knot"]), knots.index(opening["last_knot"])
            inside = 0 < first < last < len(names) - 1 and 0 < k1 < k2 < len(knots) - 1
            openings.append({"name": opening["name"], "sections": [opening["first_section"], opening["last_section"]],
                             "knots": [opening["first_knot"], opening["last_knot"]], "touches_no_outer_boundary": inside})
        out["lofts"][path] = {"stations_m": stations, "smallest_step_m": min(steps), "strictly_increasing": strict,
                              "openings": openings}
        out["passed"] &= strict and all(o["touches_no_outer_boundary"] for o in openings)
    rear = dict(out["lofts"]["car.rear_body"]["stations_m"])
    front = dict(out["lofts"]["car.front_body"]["stations_m"])
    out["rear_joint_behind_rear_arch_m"] = rear["rear-joint"] - rear["rear-arch-4"]
    out["cowl_ahead_of_front_arch_m"] = front["front-arch-0"] - front["cowl"]
    out["passed"] &= out["rear_joint_behind_rear_arch_m"] > 0 and out["cowl_ahead_of_front_arch_m"] > 0
    return out


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--run-dir", type=Path, required=True)
    parser.add_argument("--record", type=Path, required=True)
    args = parser.parse_args(argv)
    record = {"schema": "ontokin.c280.stations/1", "configurations": {}}
    for directory in sorted(p for p in args.run_dir.iterdir() if (p / "shell.semantic.json").is_file()):
        raw = (directory / "shell.semantic.json").read_bytes()
        result = check(json.loads(raw))
        result["sidecar_sha256"] = hashlib.sha256(raw).hexdigest()
        record["configurations"][directory.name] = result
    record["executed"] = sorted(record["configurations"])
    # The control: the first configuration's sidecar with the rear joint moved 10 mm inside the arch's span.
    first = sorted(p for p in args.run_dir.iterdir() if (p / "shell.semantic.json").is_file())[0]
    control = json.loads((first / "shell.semantic.json").read_bytes())
    sections = next(o for o in control["objects"] if o["path"] == "car.rear_body")["geometry"]["source"]["sections"]
    by_name = {s["name"]: s for s in sections}
    by_name["rear-joint"]["station_m"] = by_name["rear-arch-4"]["station_m"] - 0.010
    record["control"] = {"what": f"{first.name}: the rear joint moved 10 mm inside the rear arch's span",
                         "fails_as_it_should": not check(control)["passed"]}
    record["passed"] = (bool(record["configurations"]) and all(r["passed"] for r in record["configurations"].values())
                        and record["control"]["fails_as_it_should"])
    args.record.write_text(json.dumps(record, indent=1) + "\n", encoding="utf-8")
    for name, r in record["configurations"].items():
        print(name, r["passed"], round(r["rear_joint_behind_rear_arch_m"] * 1000, 2), round(r["cowl_ahead_of_front_arch_m"] * 1000, 2))
    return 0 if record["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
