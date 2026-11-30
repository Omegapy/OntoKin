"""Import tests: the checks import nothing of the trial's runner/ or inputs/, nor the product, except where a control runs the route.

Each module is parsed, not imported, for its import statements; then the process that ran the
judgments is inspected for what it actually loaded.
"""
from __future__ import annotations

import ast
from pathlib import Path
import sys
import unittest

import testsupport as T
import reuse

CHECKS = Path(__file__).resolve().parent
OWN = {p.stem for p in CHECKS.glob("*.py")}
STANDARD = set(sys.stdlib_module_names)
# The two child-process drivers that run the route under test (never imported by the checks):
# C272's runner and rebuild and the product for the OntoKin controls, C273's harness for the deliveries.
CHILD = {"parity_service.py": {"ontokin", "runner", "rebuild"}, "scripted_runs.py": {"runner", "rebuild", "client", "records", "route"}}


def imports(path: Path) -> set[str]:
    names = set()
    for node in ast.walk(ast.parse(path.read_bytes())):
        if isinstance(node, ast.Import):
            names |= {a.name.split(".")[0] for a in node.names}
        elif isinstance(node, ast.ImportFrom) and node.level == 0:
            names.add(node.module.split(".")[0])
    return names


class Imports(unittest.TestCase):
    def test_only_the_standard_library_and_the_checks_own_modules(self):
        for path in sorted(CHECKS.glob("*.py")):
            with self.subTest(module=path.name):
                extra = imports(path) - STANDARD - OWN
                self.assertEqual(extra, CHILD.get(path.name, set()), path.name)
                if path.name not in CHILD:
                    self.assertNotIn("ontokin", imports(path))

    def test_no_module_imports_the_child_drivers(self):
        for path in sorted(CHECKS.glob("*.py")):
            with self.subTest(module=path.name):
                self.assertFalse(imports(path) & {"parity_service", "scripted_runs"}, path.name)

    def test_no_reference_to_the_trials_runner_or_inputs(self):
        for path in sorted(CHECKS.glob("*.py")):
            text = path.read_text(encoding="utf-8")
            scope = "localized-repair-" + "c274/"
            for word in (scope + "runner", scope + "inputs", "c274/" + "runner/", "c274/" + "inputs/"):
                self.assertNotIn(word, text, path.name)

    def test_the_child_drivers_load_c272s_runner_by_path(self):
        for name in CHILD:
            text = (CHECKS / name).read_text(encoding="utf-8")
            self.assertIn("localized-repair-c272", text)
            self.assertIn("pinned_bytes", text)

    def test_what_a_judgment_actually_loads(self):
        T.judged("v1-success", "ontokin")
        T.judged("v1-success", "blender_python")
        loaded = {name: getattr(m, "__file__", None) for name, m in list(sys.modules.items())}
        self.assertFalse([n for n in loaded if n == "ontokin" or n.startswith("ontokin.")])
        trial = (reuse.SCOPE / "runner").resolve(), (reuse.SCOPE / "inputs").resolve()
        for name, path in loaded.items():
            if path:
                resolved = Path(path).resolve()
                self.assertFalse(any(resolved.is_relative_to(t) for t in trial), name)
        self.assertNotIn("runner", loaded)  # C272's runner is loaded only under its own name
        self.assertIn("_c274_c272_runner", loaded)

    def test_every_reused_file_is_pinned(self):
        for relative in reuse.PINS:
            with self.subTest(file=relative):
                reuse.pinned_bytes(relative)


if __name__ == "__main__":
    unittest.main()
