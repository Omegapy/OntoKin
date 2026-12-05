"""The five exercises' expected changes and preserved properties, computed before they run (C283's copy of C282's, which keeps its bytes; C282, TASK-019, REQ-014).

    .venv/bin/python -B docs/engineering/stage3-geometry-repair-c283/checks/exercise_declarations.py \
        --output docs/engineering/stage3-geometry-repair-c283/evidence/EXERCISE-DECLARATIONS.json

Computes, for each exercise of DEC-009 on its line of revisions, from the starting configuration:

- the named dimensions of the object ``car`` before and after, with every derived value recomputed here from the
  expressions of ``ontokin.compact-car-targets`` and ``ontokin.compact-car-dimensions`` (``derived``), not read from
  the product;
- for each component that the prepared project intends (``exterior_source.instantiate_plan()``: the ten components
  and the four wheels, each parameter bound to a value of ``car``), the bound values before and after;
- from exercise 3 on, the four wheels under the names and the class that exercise 2 gives them;
- the classification: a component whose bound values change is expected to change (its geometry, or for the paint
  its paint material, follows); a component none of whose bound values change must keep its identity, class, values,
  geometry and materials.

CRITERIA.md states the declarations in words and how a difference is judged. A model may bind a component
differently from the plan; the comparison then reads what the stored source binds, and a difference from this
declaration is a finding judged by CRITERIA.md's rule.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
import exterior_source  # noqa: E402

# The object car of examples/authoring/closed-exterior, in millimetres (and the two dimensionless tire values).
STARTING = {"wheelbase": 2600.0, "front_overhang": 850.0, "rear_overhang": 850.0, "body_width": 1800.0,
            "overall_height": 1450.0, "front_track": 1550.0, "rear_track": 1550.0, "ground_clearance": 140.0,
            "tire_section_width": 205.0, "tire_aspect_ratio": 0.55, "rim_diameter_inches": 16.0,
            "arch_crown_clearance": 45.0, "arch_minimum_clearance": 20.0, "paint": "rgba(0.1, 0.22, 0.42, 1)"}
PAINT_AFTER = "rgba(0.55, 0.08, 0.06, 1)"


def derived(car: dict) -> dict:
    """Every value of car, authored and derived, by the expressions of the two modules."""
    v = dict(car)
    v["rim_diameter"] = v["rim_diameter_inches"] * 25.4
    v["tire_nominal_diameter"] = v["rim_diameter"] + 2 * v["tire_section_width"] * v["tire_aspect_ratio"]
    v["overall_length"] = v["wheelbase"] + v["front_overhang"] + v["rear_overhang"]
    v["tire_radius"] = v["tire_nominal_diameter"] / 2
    v["hub_height"] = v["tire_radius"]
    v["rear_axle_station"] = v["rear_overhang"]
    v["front_axle_station"] = v["rear_overhang"] + v["wheelbase"]
    v["front_wheel_offset"] = v["front_track"] / 2
    v["rear_wheel_offset"] = v["rear_track"] / 2
    v["half_width"] = v["body_width"] / 2
    v["roof_height"] = v["overall_height"]
    v["underside_height"] = v["ground_clearance"]
    v["arch_radius"] = v["tire_radius"] + v["arch_crown_clearance"]
    return {k: (round(x, 6) if isinstance(x, float) else x) for k, x in v.items()}


def bound(values: dict, plan: list) -> dict:
    """Each planned component's bound values under the car's values."""
    out = {}
    for action in plan:
        params = {}
        for item in action["set"]:
            value = item["value"]
            params[item["param"]] = values[value[4:]] if value.startswith("car.") else value
        out[action["name"]] = {"component": action["component"], "values": params}
    return out


def compare(before: dict, after: dict) -> dict:
    changed, kept = {}, []
    for name, entry in before.items():
        diff = {p: [v, after[name]["values"][p]] for p, v in entry["values"].items() if after[name]["values"][p] != v}
        if diff:
            changed[name] = diff
        else:
            kept.append(name)
    return {"expected_to_change": changed, "must_stay": sorted(kept)}


def declarations() -> dict:
    plan = exterior_source.instantiate_plan()
    wheels = [a["name"] for a in plan if a["component"] == "WheelSet"]
    start = derived(STARTING)
    out = {"schema": "ontokin.c283.exercise-declarations/1", "task": "TASK-018",
           "requirements": ["REQ-014", "REQ-015", "REQ-016", "REQ-017", "REQ-018", "REQ-019", "REQ-020"],
           "starting_car": start, "plan_bindings": bound(start, plan), "exercises": []}

    replaced = [{**a, "component": "WheelSetDished", "name": a["name"] + "_dished"} if a["name"] in wheels else a
                for a in plan]

    def step(number, name, request, car_before, car_after, extra=None, counts_toward_two=False, parts=plan):
        b, a = bound(car_before, parts), bound(car_after, parts)
        cmp = compare(b, a)
        record = {"exercise": number, "name": name, "request": request,
                  "car_changed": {k: [car_before[k], car_after[k]] for k in car_before if car_before[k] != car_after[k]},
                  **cmp, "counts_toward_two_structural_successes": counts_toward_two}
        record.update(extra or {})
        out["exercises"].append(record)
        return car_after

    after1 = derived({**STARTING, "wheelbase": 2700.0})
    step(1, "dependent dimension change", {"operation": "edit", "set": [{"path": "car.wheelbase", "value": "2700[mm]"}]},
         start, after1, {"relation": "front_axle_station = rear_overhang + wheelbase; both overhangs kept; the front "
                                     "components and the cabin follow the front axle, the rear ones stay"},
         counts_toward_two=True)
    step(2, "component replacement", {"operation": "replace", "parts": wheels, "component": "WheelSetDished",
                                       "names": [w + "_dished" for w in wheels], "set": []},
         after1, after1,
         {"identity": "each replaced part's key ends with it; each new part has the new name and its own key and "
                      "element identity; replace carries every bound value (the variant has the same public parameters)",
          "expected_to_change_by_structure": {w: {"class": ["WheelSet", "WheelSetDished"], "name": [w, w + "_dished"]}
                                              for w in wheels},
          "geometry": "the wheel (rim) of each set changes to the variant's rim; each tire's geometry and every "
                      "body, glazing and lamp part stay"},
         counts_toward_two=True)
    after3 = derived({**STARTING, "wheelbase": 2700.0, "paint": PAINT_AFTER})
    step(3, "localized appearance change", {"operation": "edit", "set": [{"path": "car.paint", "value": PAINT_AFTER}]},
         after1, after3, {"geometry": "no geometry changes; only the paint material's base color of the parts that bind "
                                      "paint (the five panels and, through their bumpers, the two closure strips)",
                          "judged_revision": "the revision accepted at the end of this exercise (DEC-009)"}, parts=replaced)
    after4 = derived({**STARTING, "wheelbase": 2700.0, "paint": PAINT_AFTER, "overall_height": 1500.0})
    step(4, "invalid edit and recovery",
         {"invalid": {"operation": "edit", "set": [{"path": "car.overall_height", "value": "1500"}],
                      "expected": "refused with a unit diagnostic; the accepted revision and its source keep their bytes"},
          "recovery": {"operation": "edit", "set": [{"path": "car.overall_height", "value": "1500[mm]"}]}},
         after3, after4, {"relation": "roof_height = overall_height; the cabin, the rear quarter and the three glazing "
                                      "parts follow (the glazing follows the cabin)"},
         counts_toward_two=True, parts=replaced)
    after5 = derived({**STARTING, "wheelbase": 2700.0, "paint": PAINT_AFTER, "overall_height": 1500.0,
                      "ground_clearance": 150.0})
    step(5, "stale revision and recovery",
         {"stale": {"operation": "edit", "expected_revision": "the session's starting revision",
                    "set": [{"path": "car.ground_clearance", "value": "150[mm]"}],
                    "expected": "refused as stale, naming the current accepted revision; nothing changes"},
          "recovery": {"operation": "reconcile, then edit against the current accepted revision",
                       "set": [{"path": "car.ground_clearance", "value": "150[mm]"}]},
          "second_client": "none: the stale revision is the session's own earlier revision, sent again by the model"},
         after4, after5, parts=replaced)
    return out


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--output", type=Path)
    args = parser.parse_args(argv)
    text = json.dumps(declarations(), indent=1) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(text, encoding="utf-8")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
