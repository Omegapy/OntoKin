"""Focused tests of the C276 measurement script (no model, no renderer)."""
from __future__ import annotations

import json
from pathlib import Path
import sys
import tempfile
import unittest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import measure_routes as m  # noqa: E402


class MeasureRoutesTests(unittest.TestCase):
    def test_frozen_inputs_verify_against_the_corpus(self):
        inputs = m.frozen_inputs("V1")
        self.assertEqual(inputs["task"]["patch"]["replacement"], "0.75[m]")
        self.assertEqual(set(inputs["verified"]), {"start_065", "bundle_065", "hinges"})

    def test_a_changed_frozen_file_stops_the_measurement(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            corpus = json.loads((m.ROOT / m.CORPUS).read_text(encoding="utf-8"))
            (root / Path(m.CORPUS).parent).mkdir(parents=True)
            (root / m.CORPUS).write_text(json.dumps(corpus), encoding="utf-8")
            for name in ("start_065", "bundle_065", "hinges"):
                path = corpus["files"][name]["path"]
                (root / path).parent.mkdir(parents=True, exist_ok=True)
                (root / path).write_bytes((m.ROOT / path).read_bytes())
            target = root / corpus["files"]["hinges"]["path"]
            target.write_bytes(target.read_bytes() + b"\n")
            with self.assertRaises(SystemExit):
                m.frozen_inputs("V1", root=root)

    def test_compact_bytes_count_utf8(self):
        self.assertEqual(m.compact({"a": "é"}), '{"a":"é"}'.encode("utf-8"))
        self.assertEqual(len(m.compact({"a": "é"})), 10)

    def test_existing_route_sequence_on_v1(self):
        with tempfile.TemporaryDirectory() as temporary:
            result = m.measure_agent02(Path(temporary) / "store", m.frozen_inputs("V1"))
        self.assertEqual(result["edit_status"], "succeeded")
        self.assertEqual([c["step"] for c in result["calls"]][:3], ["inspect", "edit", "export"])
        self.assertGreater(result["round_trips"], 3)
        self.assertGreater(result["glb"]["bytes"], 0)

    def test_output_inside_the_checkout_is_refused(self):
        with self.assertRaises(SystemExit):
            m.main(["--route", "agent0.2", "--output-dir", str(m.ROOT / "build" / "c276-measure")])


if __name__ == "__main__":
    unittest.main()
