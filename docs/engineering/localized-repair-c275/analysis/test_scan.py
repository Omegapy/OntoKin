"""Focused tests of the publication scan (C275 TASK-025)."""
from __future__ import annotations

import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import scan  # noqa: E402


class ScanTests(unittest.TestCase):
    def run_scan(self, text: str, account: str | None = None) -> dict:
        folder = Path(tempfile.mkdtemp(prefix="c275-scan-"))
        (folder / "f.md").write_text(text)
        return scan.scan([folder / "f.md"], account)

    def test_host_paths_addresses_and_credentials_are_found(self):
        # The made-up samples are put together at run time, so that this file itself holds no match.
        at, slash = "@", "/"
        samples = [f"a {slash}Users{slash}x{slash}b", f"c {slash}Volumes{slash}Disk{slash}d",
                   f"e {slash}private{slash}var{slash}folders{slash}ab{slash}f", f"mail me{at}host.org",
                   "sk" + "-ant-api03-ABCDEFGHIJ", "gh" + "o_" + "a" * 36, "Bear" + "er abcdefghijklmnopqrstu",
                   "-----BEGIN OPENSSH " + "PRIVATE KEY-----", "ANTHROPIC_API" + "_KEY=realvalue123"]
        result = self.run_scan("\n".join(samples) + "\n")
        found = sorted({m["pattern"] for m in result["matches"]})
        self.assertEqual(found, sorted(["host path /Users", "host path /Volumes", "host path /private/var/folders",
                                        "email address", "Anthropic key", "GitHub token", "bearer token", "private key",
                                        "API key assignment"]))
        self.assertFalse(result["passed"])

    def test_the_account_address_is_found_and_never_recorded(self):
        at = "@"
        result = self.run_scan(f"written by Owner.Name{at}Example.ORG here\n", account=f"owner.name{at}example.org")
        self.assertIn("the account's own address", [m["pattern"] for m in result["matches"]])
        self.assertNotIn("owner.name", json.dumps(result).casefold())

    def test_pattern_names_and_placeholders_are_not_matches(self):
        result = self.run_scan("the strings `/Users/`, `/Volumes/` and `/private/var/folders/`\n"
                               'ANTHROPIC_API_KEY="c274-capture-placeholder-not-a-credential"\n'
                               "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\n")
        self.assertEqual(result["matches"], [])
        self.assertTrue(result["passed"])


if __name__ == "__main__":
    unittest.main()
