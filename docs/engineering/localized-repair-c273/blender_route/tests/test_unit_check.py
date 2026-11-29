"""The route's script-level unit check on the frozen entries, with plain CPython and no Blender."""
import copy
import json
import runpy
import sys
import unittest
from pathlib import Path

from route import quantities, unit_check

ROOT = Path(__file__).resolve().parents[1]
VALID = ("start/start-065/assembly.py", "start/start-075/assembly.py",
         "answers/endpoint-075/assembly.py", "answers/endpoint-065/assembly.py")
CANDIDATE = "answers/candidate-075kg/assembly.py"
SELECTED = 'first.fingers["middle"].length'


def load(relative):
    return runpy.run_path(str(ROOT / relative), run_name="assembly")


class FrozenEntries(unittest.TestCase):
    def test_valid_entries_pass(self):
        for relative in VALID:
            with self.subTest(entry=relative):
                self.assertIsNone(unit_check.check(load(relative)))

    def test_candidate_is_refused_as_a_mass_given_for_a_length(self):
        refusal = unit_check.check(load(CANDIDATE))
        self.assertEqual(set(refusal), {"code", "parameter", "expected_dimension",
                                        "received_dimension", "received_unit", "check", "message"})
        self.assertEqual(refusal["code"], "incompatible-dimension")
        self.assertEqual(refusal["parameter"], SELECTED)
        self.assertEqual(refusal["expected_dimension"], "length")
        self.assertEqual(refusal["received_dimension"], "mass")
        self.assertEqual(refusal["received_unit"], "kg")
        self.assertEqual(refusal["check"], "script-level unit check")
        self.assertIn(SELECTED, refusal["message"])

    def test_refusal_line_is_the_marker_and_the_refusal_as_json_on_one_line(self):
        refusal = unit_check.check(load(CANDIDATE))
        line = unit_check.refusal_line(refusal)
        self.assertTrue(line.startswith("C273-REFUSAL {"))
        self.assertNotIn("\n", line)
        self.assertEqual(json.loads(line[len(unit_check.MARKER):]), refusal)

    def test_entries_and_check_run_without_blender(self):
        for relative in (*VALID, CANDIDATE):
            load(relative)
        self.assertNotIn("bpy", sys.modules)


class Coverage(unittest.TestCase):
    """Every length that a definition takes from the entry is checked, and nothing else is."""

    @classmethod
    def setUpClass(cls):
        cls.start = load("start/start-065/assembly.py")

    def setUp(self):
        self.entry = copy.deepcopy(self.start)

    def test_each_length_of_a_rack_is_checked(self):
        cases = {("first", "location"): "first.location",
                 ("second", "size"): "second.size",
                 ("second", "finger_length"): "second.finger_length",
                 ("second", "mounts", "top"): 'second.mounts["top"]',
                 ("first", "fingers", "middle", "length"): SELECTED}
        for (rack, *path), display in cases.items():
            with self.subTest(parameter=display):
                entry = copy.deepcopy(self.start)
                target = entry["RACKS"][rack]
                for step in path[:-1]:
                    target = target[step]
                target[path[-1]] = (target[path[-1]][0], "kg")
                refusal = unit_check.check(entry)
                self.assertEqual((refusal["parameter"], refusal["received_dimension"]),
                                 (display, "mass"))

    def test_another_dimension_is_named_as_received(self):
        self.entry["RACKS"]["first"]["fingers"]["middle"]["length"] = (0.65, "s")
        self.assertEqual(unit_check.check(self.entry)["received_dimension"], "time")

    def test_quantities_other_than_lengths_are_outside_the_check(self):
        self.entry["ACTIONS"]["flex"]["target"] = (45.0, "kg")
        self.assertIsNone(unit_check.check(self.entry))

    def test_an_unknown_unit_or_a_bare_number_is_an_entry_error(self):
        self.entry["RACKS"]["first"]["fingers"]["middle"]["length"] = (0.65, "furlong")
        with self.assertRaises(quantities.EntryError):
            unit_check.check(self.entry)
        self.entry["RACKS"]["first"]["fingers"]["middle"]["length"] = 0.65
        with self.assertRaises(quantities.EntryError):
            unit_check.check(self.entry)


class Magnitudes(unittest.TestCase):
    def test_conversion_to_base_units(self):
        self.assertEqual(quantities.magnitude((0.65, "m"), "length", "x"), 0.65)
        self.assertEqual(quantities.magnitude(((0.0, 0.0, -0.6), "m"), "length", "x"),
                         (0.0, 0.0, -0.6))
        self.assertEqual(quantities.magnitude((45.0, "deg"), "angle", "x"), 0.7853981633974483)
        with self.assertRaises(quantities.EntryError):
            quantities.magnitude((0.65, "kg"), "length", "x")


if __name__ == "__main__":
    unittest.main()
