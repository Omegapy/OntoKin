"""C276 TASK-017: the production MCP adapter stands outside the trial tree (REQ-018)."""
from __future__ import annotations

import ast
import json
from pathlib import Path
import sys
import tempfile
import tomllib
import unittest

from authoring_support import ROOT, Project, frozen_bundle
from ontokin.authoring import registry
from ontokin.authoring.interface import AuthoringInterface
from ontokin.authoring.mcp_client import StdioClient

PACKAGE = ROOT / "ontokin/authoring"
STDLIB = set(sys.stdlib_module_names)


class AdapterStructureTests(unittest.TestCase):
    def test_the_subpackage_imports_the_standard_library_and_the_product_only(self):
        for path in PACKAGE.glob("*.py"):
            if path.name == "blender_studio.py":
                continue  # runs inside the pinned Blender with its bundled bpy; never imported by the product
            tree = ast.parse(path.read_text(encoding="utf-8"))
            for node in ast.walk(tree):
                if isinstance(node, ast.Import):
                    names = [alias.name for alias in node.names]
                elif isinstance(node, ast.ImportFrom) and node.level == 0:
                    names = [node.module]
                else:
                    continue
                for name in names:
                    top = name.split(".")[0]
                    self.assertTrue(top in STDLIB or top == "ontokin", f"{path.name} imports {name}")

    def test_no_trial_variable_socket_or_trial_path(self):
        for path in PACKAGE.glob("*.py"):
            text = path.read_text(encoding="utf-8")
            for word in ("C274_BRIDGE", "C274_TOKEN", "C274_TOOLS", "localized-repair-c274", "import socket"):
                self.assertNotIn(word, text, path.name)

    def test_pyproject_keeps_no_dependencies_and_lists_the_subpackage(self):
        data = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
        self.assertEqual(data["project"]["dependencies"], [])
        self.assertIn("_ontokin_reference_payload.ontokin.authoring", data["tool"]["setuptools"]["packages"])

    def test_the_adapter_starts_with_only_path_and_lists_the_registry_tools(self):
        with tempfile.TemporaryDirectory() as temporary:
            base = Path(temporary)
            AuthoringInterface.create_project(base / "store", "rack", frozen_bundle(), outputs=base / "out").close()
            client = StdioClient.start(store=base / "store", project="rack", outputs=base / "out",
                                       env={"PATH": "/usr/bin:/bin"}, cwd=ROOT)
            try:
                self.assertEqual(client.initialize()["result"]["protocolVersion"], "2025-11-25")
                reply, _ = client.request("tools/list")
                tools = reply["result"]["tools"]
                self.assertEqual([t["name"] for t in tools], list(registry.OPERATIONS))
                for tool in tools:
                    self.assertEqual(tool["inputSchema"]["type"], "object")
            finally:
                self.assertEqual(client.close(), 0)

    def test_the_default_listing_lists_and_accepts_the_marked_operations_only(self):
        # C286, section D1: by default the adapter lists and accepts the operations marked for a model;
        # an operation outside the listing is answered as an unknown tool.
        with tempfile.TemporaryDirectory() as temporary:
            base = Path(temporary)
            AuthoringInterface.create_project(base / "store", "rack", frozen_bundle(), outputs=base / "out").close()
            client = StdioClient.start(store=base / "store", project="rack", outputs=base / "out",
                                       env={"PATH": "/usr/bin:/bin"}, cwd=ROOT, tools=None)
            try:
                client.initialize()
                reply, _ = client.request("tools/list")
                names = [t["name"] for t in reply["result"]["tools"]]
                self.assertEqual(names, registry.operations("model"))
                self.assertLess(len(names), len(registry.OPERATIONS))
                for unlisted in sorted(set(registry.OPERATIONS) - set(names)):
                    reply, _ = client.request("tools/call", {"name": unlisted, "arguments": {}})
                    self.assertEqual(reply["error"]["code"], -32602, unlisted)
                    self.assertEqual(reply["error"]["data"]["tools"], names)
                card = client.tool("card", {})["structured"]
                self.assertEqual(card["interface"], "ontokin.author/0.3")
                listed_in_card = [line.split("|")[1].strip() for line in card["card"].splitlines()
                                  if line.startswith("| ") and not line.startswith(("| operation", "| ---"))]
                self.assertEqual(listed_in_card, names)
            finally:
                self.assertEqual(client.close(), 0)

    def test_fault_flags_need_the_explicit_switch(self):
        import subprocess
        with tempfile.TemporaryDirectory() as temporary:
            plan = Path(temporary) / "faults.json"
            plan.write_text("{}", encoding="utf-8")
            run = subprocess.run([sys.executable, "-B", "-m", "ontokin.authoring", "serve", "--store", temporary,
                                  "--project", "rack", "--outputs", temporary, "--fault-plan", str(plan)],
                                 cwd=ROOT, env={"PATH": "/usr/bin:/bin"}, capture_output=True, text=True,
                                 stdin=subprocess.DEVNULL, timeout=60)
            self.assertEqual(run.returncode, 2)
            self.assertIn("ONTOKIN_AUTHOR_EXECUTED_CASES", run.stderr)

    def test_size_of_the_adapter(self):
        lines = {p.name: len(p.read_text(encoding="utf-8").splitlines()) for p in PACKAGE.glob("mcp_*.py")}
        self.assertLess(lines["mcp_server.py"], 400)


if __name__ == "__main__":
    unittest.main()
