"""Import tests (C273 assignment): no module of the checks imports the Blender design or the OntoKin product.

Each module is read as text and parsed (not imported); C255 is loaded only from its pinned bytes.
"""
from __future__ import annotations

import ast
import hashlib
from pathlib import Path
import sys
import tempfile
import unittest

CHECKS = Path(__file__).resolve().parent
sys.path.insert(0, str(CHECKS))

import c255  # noqa: E402

OWN = {p.stem for p in CHECKS.glob("*.py")}
STANDARD = set(sys.stdlib_module_names)
BLENDER = {"bpy"}  # only probe_scene.py, which runs inside Blender for the worker's own probe scene


def imports(path: Path) -> set[str]:
    tree = ast.parse(path.read_bytes())
    names = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            names |= {alias.name.split(".")[0] for alias in node.names}
        elif isinstance(node, ast.ImportFrom) and node.level == 0:
            names.add(node.module.split(".")[0])
    return names


class Imports(unittest.TestCase):
    def test_only_the_standard_library_and_the_checks_own_modules(self):
        for path in sorted(CHECKS.glob("*.py")):
            with self.subTest(module=path.name):
                found = imports(path)
                allowed = STANDARD | OWN | (BLENDER if path.name == "probe_scene.py" else set())
                self.assertEqual(found - allowed, set(), path.name)
                self.assertNotIn("ontokin", found)

    def test_no_reference_to_the_design(self):
        forbidden = ("blender" + "_route", "work/c273-" + "design")
        for path in sorted(CHECKS.rglob("*")):
            if path.is_file() and path.suffix in (".py", ".md", ".json"):
                text = path.read_text(encoding="utf-8", errors="replace")
                for word in forbidden:
                    self.assertNotIn(word, text, f"{path.relative_to(CHECKS)} names {word}")

    def test_c255_is_loaded_from_its_pinned_bytes(self):
        oracle = c255.oracle()
        self.assertIs(sys.modules[c255.MODULE_NAME], oracle)
        raw = (c255.REPO / c255.ORACLE_RELATIVE).read_bytes()
        self.assertEqual(hashlib.sha256(raw).hexdigest(), c255.ORACLE_SHA256)
        with tempfile.TemporaryDirectory() as tmp:
            changed = Path(tmp) / "oracle.py"
            changed.write_bytes(raw + b"\n# changed\n")
            with self.assertRaises(c255.PinFault):
                c255.load_pinned(changed, c255.ORACLE_SHA256, "_c273_checks_changed_oracle")
            self.assertNotIn("_c273_checks_changed_oracle", sys.modules)


if __name__ == "__main__":
    unittest.main()
