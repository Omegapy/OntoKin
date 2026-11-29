"""The route manifest binds the files it names, and each case's patch turns its start into its candidate."""
import hashlib
import io
import json
import tokenize
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = json.loads((ROOT / "MANIFEST.json").read_text(encoding="utf-8"))
ROLES = {"route/definitions.py": "definitions", "route/build.py": "build",
         "route/unit_check.py": "unit-check"}


def tokens(data):
    stream = io.StringIO(data.decode("utf-8")).readline
    return [(token.type, token.string) for token in tokenize.generate_tokens(stream)]


class Files(unittest.TestCase):
    def test_header(self):
        self.assertEqual(MANIFEST["schema"], "ontokin.c273.blender-route-manifest/1")
        self.assertEqual(MANIFEST["route"], "blender-python")

    def test_every_bound_file_has_its_size_and_digest_and_is_not_empty(self):
        for relative, row in MANIFEST["files"].items():
            with self.subTest(file=relative):
                data = (ROOT / relative).read_bytes()
                self.assertGreater(len(data), 0)
                self.assertEqual(row["bytes"], len(data))
                self.assertEqual(row["sha256"], hashlib.sha256(data).hexdigest())

    def test_shared_is_every_file_of_route_sorted_with_its_role(self):
        present = sorted(path.relative_to(ROOT).as_posix() for path in (ROOT / "route").rglob("*")
                         if path.is_file() and "__pycache__" not in path.parts)
        self.assertEqual(MANIFEST["shared"], present)
        self.assertEqual(MANIFEST["definitions"], ["route/definitions.py"])
        for relative in present:
            self.assertEqual(MANIFEST["files"][relative]["role"], ROLES.get(relative, "support"))

    def test_states_are_the_entries(self):
        self.assertEqual(sorted(MANIFEST["states"].values()),
                         sorted(path for path, row in MANIFEST["files"].items()
                                if row["role"] == "entry"))
        self.assertEqual(sorted(MANIFEST["files"]),
                         sorted([*MANIFEST["shared"], *MANIFEST["states"].values()]))

    def test_starts_equal_the_endpoints_of_the_reverse_cases(self):
        state = {name: (ROOT / path).read_bytes() for name, path in MANIFEST["states"].items()}
        self.assertEqual(state["start-075"], state["endpoint-075"])
        self.assertEqual(state["start-065"], state["endpoint-065"])


class Cases(unittest.TestCase):
    def entries(self, case):
        start = (ROOT / MANIFEST["states"][case["start"]]).read_bytes()
        candidate = (ROOT / MANIFEST["states"][case["candidate"]]).read_bytes()
        return start, candidate

    def test_each_patch_turns_the_start_into_the_candidate(self):
        for name, case in MANIFEST["cases"].items():
            with self.subTest(case=name):
                start, candidate = self.entries(case)
                patch = case["patch"]
                begin, end = patch["startByte"], patch["endByteExclusive"]
                self.assertEqual(start[begin:end], patch["expectedText"].encode("utf-8"))
                patched = start[:begin] + patch["replacement"].encode("utf-8") + start[end:]
                self.assertEqual(patched, candidate)
                self.assertEqual(case["parameter"], 'first.fingers["middle"].length')

    def test_tokens_differ_only_in_the_value_and_for_the_invalid_case_its_unit(self):
        for name, case in MANIFEST["cases"].items():
            with self.subTest(case=name):
                start, candidate = map(tokens, self.entries(case))
                self.assertEqual(len(start), len(candidate))
                changed = [(old, new) for old, new in zip(start, candidate) if old != new]
                kinds = [old[0] for old, _ in changed]
                if case["kind"] == "valid_edit":
                    self.assertEqual(kinds, [tokenize.NUMBER])
                else:
                    self.assertEqual(kinds, [tokenize.NUMBER, tokenize.STRING])
                    self.assertEqual((changed[1][0][1], changed[1][1][1]), ('"m"', '"kg"'))


if __name__ == "__main__":
    unittest.main()
