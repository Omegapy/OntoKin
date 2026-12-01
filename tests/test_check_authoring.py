"""C276 TASK-038: the focused subset says what it does not replace and names render checks it skips."""
from __future__ import annotations

from contextlib import redirect_stdout
import io
from pathlib import Path
import unittest
from unittest.mock import patch

from tools import check_authoring


class CheckAuthoringTests(unittest.TestCase):
    def run_main(self, argv):
        out = io.StringIO()
        with redirect_stdout(out):
            code = check_authoring.main(argv)
        return code, out.getvalue()

    def test_every_run_says_it_replaces_no_required_check(self):
        code, text = self.run_main(["--list", "--blender", "/nonexistent/Blender"])
        self.assertEqual(code, 0)
        self.assertIn("replaces neither tools/check_local.py nor any integration or release check", text)

    def test_without_the_renderer_the_render_checks_are_named_as_not_run(self):
        code, text = self.run_main(["--list", "--blender", "/nonexistent/Blender"])
        self.assertIn("Not run: the render checks in docs/engineering/authoring-loop-c276/checks/test_render.py", text)
        self.assertIn("None of them is reported as passed", text)
        self.assertNotIn("render:", text)

    def test_a_run_reports_each_step_and_its_duration(self):
        trivial = [("interface-and-adapter", ["/usr/bin/true"])]
        with patch.object(check_authoring, "steps", return_value=trivial):
            code, text = self.run_main(["--blender", "/nonexistent/Blender"])
        self.assertEqual(code, 0)
        self.assertRegex(text, r"interface-and-adapter: passed in \d+\.\d s")
        self.assertRegex(text, r"Focused subset: passed in \d+\.\d s \(render checks not run\)")

    def test_a_failing_step_fails_the_subset(self):
        with patch.object(check_authoring, "steps", return_value=[("interface-and-adapter", ["/usr/bin/false"])]):
            code, text = self.run_main(["--blender", "/nonexistent/Blender"])
        self.assertEqual(code, 1)
        self.assertIn("FAILED", text)

    def test_the_planned_steps_cover_the_interface_the_adapter_and_the_render_path(self):
        plan = dict(check_authoring.steps("python", True))
        self.assertIn("test_authoring_*.py", plan["interface-and-adapter"])
        self.assertIn("test_render.py", plan["render"])
        self.assertTrue(Path(check_authoring.ROOT / check_authoring.RENDER_CHECKS).is_file())

    def test_c277_adds_the_parametric_tests_and_the_framing_checks(self):
        plan = dict(check_authoring.steps("python", True))
        self.assertIn("test_*parametric*.py", plan["parametric"])
        self.assertIn("test_render_framing.py", plan["render-framing"])
        self.assertIn("test_render_normals.py", plan["render-normals"])
        self.assertTrue(Path(check_authoring.ROOT / check_authoring.FRAMING_CHECKS).is_file())
        self.assertNotIn("render-framing", dict(check_authoring.steps("python", False)))

    def test_a_failing_c276_render_step_fails_the_subset(self):
        # Review 1, O1: C276's render checks decide the verdict again.
        plan = [("interface-and-adapter", ["/usr/bin/true"]), ("render", ["/usr/bin/false"])]
        with patch.object(check_authoring, "steps", return_value=plan):
            code, text = self.run_main(["--blender", "/nonexistent/Blender"])
        self.assertEqual(code, 1)
        self.assertRegex(text, r"render: FAILED in \d+\.\d s\n")
        self.assertRegex(text, r"Focused subset: FAILED")


if __name__ == "__main__":
    unittest.main()
