"""C286: the adapter's own next steps name only operations of its listing (the specification's section D1).

When a call passes the adapter's time limit, or the interface raises, the adapter answers by itself. In the default
listing (the model's), its next step names design and a resend of the same request, never ``state`` or
``reconcile``, which that listing does not offer; with ``--tools all`` it keeps 0.2's text. A stand-in interface,
which is slow or raises, is driven in process: no service and no model.
"""
from __future__ import annotations

import io
import json
import threading
import time
import unittest

from ontokin.authoring import registry
from ontokin.authoring.mcp_server import Server


class StandIn:
    def __init__(self, listing: str, behaviour: str):
        self.listing, self.behaviour = listing, behaviour
        self.release = threading.Event()

    def call(self, name, arguments):
        if self.behaviour == "raise":
            raise RuntimeError("stand-in failure")
        self.release.wait(5)
        return {"operation": name}


def answer(listing: str, behaviour: str) -> dict:
    interface = StandIn(listing, behaviour)
    server = Server(interface, tool_timeout=0.2)
    server._out = io.BytesIO()
    server.log = lambda *a, **k: None
    server.tool_call(1, {"name": "edit", "arguments": {"request_id": "r1", "expected_revision": "sha256:" + "0" * 64,
                                                       "set": []}})
    deadline = time.monotonic() + 5
    while not server._out.getvalue() and time.monotonic() < deadline:
        time.sleep(0.02)
    interface.release.set()
    return json.loads(server._out.getvalue().splitlines()[0])["result"]["structuredContent"]


class ServerNextTests(unittest.TestCase):
    def test_the_adapters_own_answers_name_only_listed_operations(self):
        for behaviour, code in (("slow", "timeout"), ("raise", "service_error")):
            with self.subTest(behaviour=behaviour):
                model = answer("model", behaviour)
                self.assertEqual(model["error"]["code"], code)
                text = model["error"]["next"]
                for unlisted in sorted(set(registry.OPERATIONS) - set(registry.operations("model"))):
                    self.assertNotIn(unlisted, text)
                self.assertIn("design", text)
                self.assertIn("send the same request again", text)
                hosts = answer("all", behaviour)
                self.assertIn("reconcile", hosts["error"]["next"])
        self.assertEqual(answer("model", "slow")["outcome"], "unknown")


if __name__ == "__main__":
    unittest.main()
