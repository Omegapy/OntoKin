"""Focused tests of the measuring script (C275 TASK-008)."""
from __future__ import annotations

import json
import os
from pathlib import Path
import stat
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import measure_bindings as m  # noqa: E402

ADMISSION = m.ROOT / "docs" / "engineering" / "localized-repair-c274" / "TRIAL-ADMISSION.json"

FAKE_CLIENT = """#!/bin/sh
printf '%s\\n' "$*" >> "{log}"
case "$1" in
  --version) echo "9.9.9 (Fake Client)";;
  auth) echo '{{"loggedIn": true, "email": "someone@example.com", "orgName": "Example"}}';;
  *) echo "unexpected" ; exit 9;;
esac
"""


def fake_client(folder: Path) -> tuple[Path, Path]:
    log = folder / "calls.log"
    target = folder / "versions" / "9.9.9"
    target.parent.mkdir(parents=True)
    target.write_text(FAKE_CLIENT.format(log=log))
    target.chmod(target.stat().st_mode | stat.S_IXUSR)
    link = folder / "bin" / "claude"
    link.parent.mkdir()
    link.symlink_to(target)
    return link, log


class ScrubTests(unittest.TestCase):
    def test_root_and_home_are_replaced_everywhere(self):
        value = {"a": "/h/me/x", "b": ["/r/oot/docs/f", 3], "c": {"d": "/r/oot"}}
        self.assertEqual(m.scrub(value, Path("/r/oot"), "/h/me"),
                         {"a": "~/x", "b": ["<checkout>/docs/f", 3], "c": {"d": "<checkout>"}})


class CompareTests(unittest.TestCase):
    def test_the_launch_commands_comparison_reports_each_key(self):
        sys.path.insert(0, str(m.RUNNER))
        import qualify_trial
        admission = {"bindings": {k: {"x": 1} for k in m.BOUND_KEYS}}
        measured = {k: {"x": 1} for k in m.BOUND_KEYS}
        measured["interpreter"] = {"x": 2}
        result = m.compare_bindings(admission, measured, qualify_trial.compare)
        self.assertEqual([k for k, v in result.items() if v], ["interpreter"])
        admission["bindings"]["model"] = None
        self.assertEqual(m.compare_bindings(admission, measured, qualify_trial.compare)["model"],
                         ["the admission record has no model"])

    def test_measurements_are_compared_field_by_field(self):
        before = {"measuredAtUtc": "t1", "checkout": {"head": "a", "clean": True},
                  "client": {"userSettings": {"sha256": "s1"}}, "measured": {"runner": {"codeDigest": "d"}}}
        after = json.loads(json.dumps(before))
        after["measuredAtUtc"] = "t2"
        self.assertEqual(m.compare_measurements(before, after), [])
        after["client"]["userSettings"]["sha256"] = "s2"
        changes = m.compare_measurements(before, after)
        self.assertEqual(len(changes), 1)
        self.assertTrue(changes[0].startswith("client.userSettings.sha256"))


class ClientTests(unittest.TestCase):
    def test_only_logged_in_is_kept_from_auth_status(self):
        folder = Path(tempfile.mkdtemp(prefix="c275-client-"))
        link, log = fake_client(folder)
        settings = folder / "settings.json"
        settings.write_text('{"secret": "do not copy"}')
        state = m.client_state(link, settings)
        text = json.dumps(state)
        self.assertTrue(state["auth"]["loggedIn"])
        self.assertNotIn("someone@example.com", text)
        self.assertNotIn("Example", text.replace("Fake", ""))
        self.assertNotIn("do not copy", text)
        self.assertTrue(state["isLink"])
        self.assertEqual(Path(state["target"]).name, "9.9.9")
        self.assertEqual(len(state["userSettings"]["sha256"]), 64)


class MeasureTests(unittest.TestCase):
    """The whole measurement against the real admission record, with a stand-in client: no model call."""

    @classmethod
    def setUpClass(cls):
        cls.folder = Path(tempfile.mkdtemp(prefix="c275-measure-test-"))
        cls.link, cls.log = fake_client(cls.folder)
        cls.record = m.measure(ADMISSION, claude=cls.link, settings=cls.folder / "absent.json")

    def test_the_client_is_only_asked_its_version_and_login(self):
        calls = self.log.read_text().splitlines()
        self.assertEqual(sorted(set(calls)), ["--version", "auth status"])
        self.assertEqual(self.record["modelCalls"], 0)

    def test_a_different_client_is_a_difference(self):
        self.assertEqual(self.record["verdict"], "difference")
        model = self.record["differences"]["model"]
        self.assertTrue(any(d.startswith("model.clientSha256") for d in model))
        self.assertTrue(any(d.startswith("model.clientVersion") for d in model))

    def test_the_bound_code_and_plan_equal_the_admission(self):
        for key in ("runner", "plan", "inputs", "checks"):
            self.assertEqual(self.record["differences"][key], [], key)

    def test_the_published_form_holds_no_home_path(self):
        text = json.dumps(m.scrub(self.record))
        self.assertNotIn(os.path.expanduser("~") + "/", text)
        self.assertNotIn(str(m.ROOT), text)

    def test_the_missing_settings_file_is_recorded_as_missing(self):
        self.assertFalse(self.record["client"]["userSettings"]["exists"])
        self.assertIsNone(self.record["client"]["userSettings"]["sha256"])


if __name__ == "__main__":
    unittest.main()
