"""C279: the reuse of a recipe's mesh across compilations in one process (SPECIFICATION section 5).

A kept recipe is charged exactly as a fresh tessellation, so counts, limits, diagnostics and delivered
bytes are the same with and without the memo; only the time differs.
"""
from __future__ import annotations

import hashlib
import json
import time
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ASSEMBLY = ROOT / "examples/authoring/static-assembly/bundle.json"


def program():
    from ontokin.bundle import load_bundle
    return load_bundle(json.loads(ASSEMBLY.read_text(encoding="utf-8")))


def compile_():
    from ontokin import program_runtime
    started = time.perf_counter()
    compiler = program_runtime.compile_program(program(), profile="parametric-0.1")
    return compiler, time.perf_counter() - started


def glb(compiler):
    from ontokin.parametric.delivery import build_glb
    p = program()
    data, _ = build_glb(compiler, program_revision=p.program_revision, entry_sha256=p.entry.revision)
    return hashlib.sha256(data).hexdigest()


class Memo(unittest.TestCase):
    def setUp(self):
        from ontokin.parametric import entry
        entry.MEMO.clear()

    def test_a_reuse_charges_the_same_and_delivers_the_same_bytes(self):
        cold, cold_s = compile_()
        warm, warm_s = compile_()
        for name in ("units", "triangles", "memory"):
            self.assertEqual(getattr(cold.tessellation_budget, name), getattr(warm.tessellation_budget, name), name)
        self.assertEqual(cold.budget.operations if hasattr(cold.budget, "operations") else None,
                         warm.budget.operations if hasattr(warm.budget, "operations") else None)
        self.assertEqual(glb(cold), glb(warm))
        self.assertEqual(cold.parametric_checks, warm.parametric_checks)
        self.assertLess(warm_s, cold_s)

    def test_a_limit_fails_the_same_way_with_a_warm_memo(self):
        from ontokin.parametric import entry
        from ontokin.diagnostics import OntoKinError
        compile_()  # warm the memo
        saved = entry.MAX_TESSELLATION_UNITS
        entry.MAX_TESSELLATION_UNITS = 50_000
        try:
            with self.assertRaises(OntoKinError) as warm:
                compile_()
            entry.MEMO.clear()
            with self.assertRaises(OntoKinError) as cold:
                compile_()
        finally:
            entry.MAX_TESSELLATION_UNITS = saved
        self.assertEqual(warm.exception.diagnostic.code, cold.exception.diagnostic.code)
        self.assertEqual(warm.exception.diagnostic.details, cold.exception.diagnostic.details)
        self.assertEqual(warm.exception.diagnostic.details["budget"], "tessellation_units")

    def test_the_memo_is_bounded(self):
        from ontokin.parametric.entry import _Memo

        class Mesh:
            def __init__(self, triangles):
                self.triangle_count = triangles
        memo = _Memo()
        memo.MAX_ENTRIES, memo.MAX_TRIANGLES = 3, 100
        for i in range(5):
            memo.put(f"k{i}", Mesh(10), {}, [10])
        self.assertIsNone(memo.get("k0"))
        self.assertIsNotNone(memo.get("k4"))
        memo.put("big", Mesh(95), {}, [95])
        self.assertLessEqual(sum(m.triangle_count for m, _, _ in memo._entries.values()), 100)
        memo.put("huge", Mesh(101), {}, [101])
        self.assertIsNone(memo.get("huge"))


if __name__ == "__main__":
    unittest.main()
