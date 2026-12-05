"""Focused tests of the result checks' own logic (C283, TASK-031): the placed components, the exercises found by their
content and the seven tasks' outcomes. The judging functions they call are the scripted sequence's, tested there.

    TMPDIR="$(cd "$TMPDIR" && pwd -P)/" .venv/bin/python -B -m unittest discover \
        -s docs/engineering/stage3-geometry-repair-c283/checks -p 'test_result_checks.py' -v
"""
from __future__ import annotations

from pathlib import Path
import sys
import unittest

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
for p in (str(ROOT), str(HERE)):
    if p not in sys.path:
        sys.path.insert(0, p)
import exercises as X  # noqa: E402
import result_checks as RC  # noqa: E402

SOURCE = '''module car_exterior;
public class FrontBumper @ "front-bumper-class" {
    public part floor_closure @ "floor-closure": FloorClosure {
    }
}
public class CarExterior @ "car-exterior" extends dims.CompactCarDimensions {
    public param paint @ "paint": Color = rgba(0.1, 0.22, 0.42, 1);
    public part front_bumper @ "front-bumper": FrontBumper {
        parent_frame = self.frame;
    }
    public part head_lamps @ "head-lamps": HeadLamps {
        parent_frame = self.frame;
    }
    public part wheel_front_left_dished @ "wheel-front-left-dished": WheelSetDished {
        parent_frame = self.frame;
    }
}
package scene {
    object car @ "car": CarExterior {
        wheelbase = 2600[mm];
    }
}
'''


def call(session, number, tool, arguments, outcome="accepted", base="b", revision="r", **answer):
    return {"session": session, "call": number, "tool": tool, "arguments": arguments,
            "answer": {"outcome": outcome, "base_revision": base, "accepted_revision": revision, **answer}}


def edit(session, number, key, value, **kw):
    return call(session, number, "edit", {"request_id": f"x{number}", "set": [{"path": f"car.{key}", "value": value}]}, **kw)


class Placed(unittest.TestCase):
    def test_the_parts_of_the_car_objects_class_only(self):
        kinds = RC.placed(SOURCE)
        self.assertEqual(kinds["panels"], ["front_bumper"])
        self.assertEqual(kinds["lamps"], ["head_lamps"])
        self.assertEqual(kinds["wheels"], ["wheel_front_left_dished"])
        self.assertEqual(kinds["glazing"], [])

    def test_no_car_object_places_nothing(self):
        self.assertEqual(RC.placed("public class CarExterior @ \"c\" {\n}\n"),
                         {"panels": [], "glazing": [], "lamps": [], "wheels": []})


class Locate(unittest.TestCase):
    def test_every_exercise_found_by_content(self):
        calls = [
            edit(3, 2, "wheelbase", "2650[mm]", revision="w0"),
            edit(3, 3, "wheelbase", "2.7[m]", base="w0", revision="w1"),
            *[call(3, 4 + i, "replace", {"assembly": "car", "part": w, "component": "WheelSetDished", "name": f"{w}_d"})
              for i, w in enumerate(X.WHEELS)],
            edit(3, 9, "paint", "rgba(0.55, 0.08, 0.06, 1)"),
            edit(4, 1, "overall_height", "1500", outcome="refused"),
            edit(4, 2, "overall_height", "1500[mm]", revision="h1"),
            edit(4, 3, "ground_clearance", "150[mm]", outcome="refused", reason="stale_revision"),
            edit(4, 5, "ground_clearance", "150 mm", revision="g1"),
        ]
        found = X.locate(calls)
        self.assertEqual(found[1]["requests"][0]["call"], 3)              # 2,700 mm written in metres
        self.assertEqual(len(found[2]["requests"]), 4)
        self.assertEqual(found[3]["requests"][0]["call"], 9)
        self.assertEqual((found[4]["refused"]["call"], found[4]["requests"][0]["call"]), (1, 2))
        self.assertEqual((found[5]["refused"]["call"], found[5]["requests"][0]["call"]), (3, 5))

    def test_a_missing_exercise_is_named(self):
        found = X.locate([edit(4, 2, "overall_height", "1500[mm]")])     # a recovery without a refusal
        self.assertEqual(found[4], "no refused edit sets car.overall_height")
        self.assertIn("2,700", found[1])
        self.assertIn("stale", found[5])

    def test_the_recovery_must_follow_the_refusal(self):
        calls = [edit(4, 1, "overall_height", "1500[mm]"), edit(4, 2, "overall_height", "1500", outcome="refused")]
        self.assertIn("after the refusal", X.locate(calls)[4])

    def test_a_unitless_value_is_no_length(self):
        self.assertIsNone(X.length_mm("1500"))
        self.assertEqual(X.length_mm("1.5[m]"), 1500.0)


def row(result="passed"):
    return {"result": result}


class PlacedNames(unittest.TestCase):
    """The owner's decision of 2026-12-05: a declared part is matched to the model's only part of its component."""

    def instantiate(self, number, name, component, outcome="accepted"):
        return call(2, number, "instantiate", {"assembly": "car", "name": name, "component": component}, outcome=outcome)

    def test_the_only_part_of_a_component_is_matched_by_its_component(self):
        calls = [self.instantiate(1, "glazing", "SideGlazing"), self.instantiate(2, "windshield", "Windshield")]
        self.assertEqual(X.placed_names(calls), {"side_glazing": "glazing"})

    def test_wheel_sets_and_refused_parts_are_not_matched(self):
        calls = [self.instantiate(1, "wfl", "WheelSet"), self.instantiate(2, "glass", "SideGlazing", outcome="refused")]
        self.assertEqual(X.placed_names(calls), {})

    def test_two_parts_of_one_component_are_not_matched(self):
        calls = [self.instantiate(1, "glazing", "SideGlazing"), self.instantiate(2, "glazing_two", "SideGlazing")]
        self.assertEqual(X.placed_names(calls), {})

    def test_the_mapped_declaration_uses_the_models_name(self):
        declaration = {"must_stay": ["side_glazing", "hood"], "expected_to_change": {"cabin": {}}}
        out, differences = X.mapped(declaration, {}, {"side_glazing": "glazing"})
        self.assertEqual(out["must_stay"], ["glazing", "hood"])
        self.assertEqual(differences, [{"declared": "side_glazing", "model": "glazing"}])


class Tasks(unittest.TestCase):
    def setUp(self):
        self.complete = {"panels": ["a", "b", "c", "d", "e"], "glazing": ["f", "g", "h"], "lamps": ["i", "j"],
                         "wheels": ["k", "l", "m", "n"]}
        names = [n for v in self.complete.values() for n in v]
        self.lines = {"car": [{"tool": "instantiate", "arguments": {"name": n}, "revision": f"r{i}", "session": 1 if i < 7 else 2,
                               "planned_session": 1 if i < 7 else 2} for i, n in enumerate(names)], "enclosure": []}
        self.revisions = {"r13": {"kind": "complete", "placed": self.complete,
                                  "rows": {"T1": row(), "SB": row(), "CV": row(), "T3": row(), "B2": row()}},
                          "x4": {"rows": {"T3": row(), "B2": row()}}}
        self.exercises = {"exercises": [{"exercise": n, "name": str(n), "passed": True,
                                         "requests": [{"accepted_revision": "x4"}]} for n in range(1, 6)]}
        self.noncar = {"passed": {"width_edit": True, "replacement": True}, "revisions": {"assembled": "e1", "widened": "e2"}}
        self.enclosure = {"e1": {"rows": {"T2": row()}}, "e2": {"rows": {"T2": row()}}}

    def outcomes(self):
        return RC.task_outcomes(self.lines, self.revisions, self.enclosure, self.exercises, self.noncar)

    def test_all_pass(self):
        self.assertEqual({k: v["result"] for k, v in self.outcomes().items()}, {str(n): "passed" for n in range(1, 8)})

    def test_construction_fails_on_a_row_or_a_part_not_placed_by_the_model(self):
        self.revisions["r13"]["rows"]["CV"] = row("inconclusive")
        self.assertEqual(self.outcomes()["1"]["result"], "failed")
        self.revisions["r13"]["rows"]["CV"] = row()
        self.lines["car"] = self.lines["car"][1:]
        self.lines["car"][-1]["revision"] = "r13"
        self.assertEqual(self.outcomes()["1"]["not_placed_by_an_instantiate_of_the_construction"], ["a"])

    def test_a_row_that_does_not_apply_is_not_a_failure(self):
        self.revisions["r13"]["rows"]["GZ"] = "not applicable: x"
        self.assertEqual(self.outcomes()["1"]["result"], "passed")

    def test_exercise_two_needs_t3_and_b2_after(self):
        self.revisions["x4"]["rows"]["B2"] = row("failed")
        out = self.outcomes()
        self.assertEqual(out["3"]["result"], "failed")
        self.assertEqual(out["2"]["result"], "passed")

    def test_noncar_fails_on_a_delivery_row(self):
        self.enclosure["e2"]["rows"]["T2"] = row("failed")
        self.assertEqual(self.outcomes()["7"]["result"], "failed")
        self.enclosure.pop("e2")
        self.assertEqual(self.outcomes()["7"]["delivery_rows_not_passed"]["widened"], {"judged": "missing"})


if __name__ == "__main__":
    unittest.main()
