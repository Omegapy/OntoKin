"""Focused tests of the preservation script on a small made-up run directory (C275 TASK-016)."""
from __future__ import annotations

import io
import json
import os
from pathlib import Path
import sys
import tarfile
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import preserve as p  # noqa: E402


def snapshot(folder: Path) -> list:
    """Every path under FOLDER with its modification time and bytes, links not followed."""
    out = []
    for dirpath, dirnames, filenames in os.walk(folder, followlinks=False):
        for name in sorted(dirnames + filenames):
            path = Path(dirpath) / name
            st = path.lstat()
            out.append((str(path), st.st_mtime_ns, st.st_size, path.read_bytes() if path.is_file() and not path.is_symlink() else None))
    return sorted(out)


class PreserveTests(unittest.TestCase):
    def setUp(self):
        self.base = Path(tempfile.mkdtemp(prefix="c275-preserve-")).resolve()
        self.run = self.base / "OntoKin-local" / "c275" / "measured" / "run-1"
        (self.run / "attempts" / "att-a" / "bytes").mkdir(parents=True)
        (self.run / "attempts" / "att-a" / "attempt.jsonl").write_text('{"kind":"attempt-start"}\n')
        (self.run / "attempts" / "att-a" / "bytes" / "abc").write_bytes(b"\x00\x01payload")
        (self.run / "results.json").write_text('{"complete": true}')
        (self.run / "preflight").mkdir()
        os.symlink(self.run / "preflight" / "outside-secret.txt", self.run / "preflight" / "probe")
        (self.run / "ontokin-rebuild-env" / "lib").mkdir(parents=True)
        (self.run / "ontokin-rebuild-env" / "lib" / "big.bin").write_bytes(b"x" * 1000)
        self.console = self.run.parent / "run-1.console.log"
        self.console.write_text(" 1/36 ontokin V1 rep 1: model_ended\n")
        self.before = snapshot(self.run)
        self.inv = p.inventory(self.run, [self.console])

    def test_inventory_lists_files_and_links_and_leaves_out_the_rebuild_environment(self):
        paths = [e["path"] for e in self.inv["entries"]]
        self.assertEqual(paths, ["run/attempts/att-a/attempt.jsonl", "run/attempts/att-a/bytes/abc",
                                 "run/preflight/probe", "run/results.json"])
        link = next(e for e in self.inv["entries"] if e["kind"] == "link")
        self.assertEqual(link["target"], "<run>/preflight/outside-secret.txt")
        self.assertEqual(self.inv["leftOut"][0]["path"], "run/ontokin-rebuild-env")
        self.assertEqual(self.inv["leftOut"][0]["bytes"], 1000)
        self.assertEqual([e["path"] for e in self.inv["beside"]], ["beside/run-1.console.log"])
        self.assertNotIn(str(self.base), json.dumps(self.inv))

    def test_nothing_in_the_run_directory_changes(self):
        out = self.base / "a.tar.gz"
        p.archive(self.run, self.inv, out, [self.console])
        p.verify(out, self.inv)
        p.verify_tree(self.run, self.inv, [self.console])
        self.assertEqual(snapshot(self.run), self.before)

    def test_the_archive_verifies(self):
        out = self.base / "a.tar.gz"
        made = p.archive(self.run, self.inv, out, [self.console])
        self.assertEqual(made["sha256"], p.sha256_file(out))
        result = p.verify(out, self.inv)
        self.assertTrue(result["passed"], result)
        self.assertEqual(result["members"], 5)

    def test_the_archive_must_lie_outside_the_run_and_be_new(self):
        with self.assertRaises(ValueError):
            p.archive(self.run, self.inv, self.run / "inside.tar.gz", [self.console])
        out = self.base / "b.tar.gz"
        out.write_bytes(b"")
        with self.assertRaises(FileExistsError):
            p.archive(self.run, self.inv, out, [self.console])

    def _tampered(self, changes):
        """An archive written with CHANGES: {name: bytes or None to leave out}, plus added names."""
        out = self.base / f"t-{len(list(self.base.iterdir()))}.tar.gz"
        with tarfile.open(out, "w:gz") as tar:
            names = [e["path"] for e in self.inv["entries"] + self.inv["beside"]]
            for name in names + [n for n in changes if n not in names]:
                if name in changes and changes[name] is None:
                    continue
                if name == "run/preflight/probe" and name not in changes:
                    info = tarfile.TarInfo(name)
                    info.type, info.linkname = tarfile.SYMTYPE, os.readlink(self.run / "preflight" / "probe")
                    tar.addfile(info)
                    continue
                raw = changes.get(name)
                if raw is None:
                    raw = p._source(self.run, {"run-1.console.log": self.console}, name).read_bytes()
                info = tarfile.TarInfo(name)
                info.size = len(raw)
                tar.addfile(info, io.BytesIO(raw))
        return p.verify(out, self.inv)

    def test_a_changed_byte_is_reported(self):
        result = self._tampered({"run/attempts/att-a/bytes/abc": b"\x00\x02payload"})
        self.assertEqual(result["changed"], ["run/attempts/att-a/bytes/abc"])
        self.assertFalse(result["passed"])

    def test_a_missing_file_is_reported(self):
        result = self._tampered({"run/results.json": None})
        self.assertEqual(result["missing"], ["run/results.json"])
        self.assertFalse(result["passed"])

    def test_an_added_file_is_reported(self):
        result = self._tampered({"run/extra.txt": b"new"})
        self.assertEqual(result["added"], ["run/extra.txt"])
        self.assertFalse(result["passed"])

    def test_the_tree_itself_is_verified(self):
        self.assertTrue(p.verify_tree(self.run, self.inv, [self.console])["passed"])
        (self.run / "results.json").write_text('{"complete": false}')
        result = p.verify_tree(self.run, self.inv, [self.console])
        self.assertEqual(result["changed"], ["run/results.json"])


if __name__ == "__main__":
    unittest.main()
