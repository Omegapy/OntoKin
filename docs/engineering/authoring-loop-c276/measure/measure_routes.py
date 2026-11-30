#!/usr/bin/env python3
"""C276 measurement of response sizes and round trips on the keyed rack (REQ-032, TASK-010/032).

One scripted client, no model. From the frozen C253 starting source it measures the sequence
"an inspection of the edit target, case V1, the retrieval of the GLB" on one of two routes:

* ``agent0.2``: the existing ``ontokin.agent/0.2`` program service, called in process with the
  requests that C272's runner sends;
* ``author0.1``: the concise interface ``ontokin.author/0.1`` (C276), called in process, and,
  when ``--adapter`` is given, through the production MCP adapter, whose complete tool-result
  envelope is measured as well.

For every response it records the UTF-8 bytes of its compact JSON serialization
(``separators=(",", ":")``, ``ensure_ascii=False``) and, for the existing route, also of the
default ``json.dumps`` form that C275's tools saw. Round trips count requests sent. Output goes
to a new directory outside every checkout; the frozen files are read and verified, never
changed. Standard library and the product package only.
"""
from __future__ import annotations

import argparse
import base64
import hashlib
import json
from pathlib import Path
import platform
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[4]
CORPUS = "docs/engineering/localized-repair-c253/corpus.json"
TARGET_PATH = 'first.fingers["middle"].length'
DESTINATION = "ontokin.glb/0.2"
CHUNK = 65536


def sha256(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def compact(value) -> bytes:
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"), allow_nan=False).encode("utf-8")


def default_form(value) -> bytes:
    return json.dumps(value).encode("utf-8")


def frozen_inputs(case_id: str = "V1", root: Path = ROOT) -> dict:
    """Read the case's starting bundle and patch, verified against the C253 corpus."""
    manifest = json.loads((root / CORPUS).read_text(encoding="utf-8"))
    task = next(t for t in manifest["tasks"] if t["id"] == case_id)
    verified = {}
    for name in (task["startEntry"], task["startBundle"], "hinges"):
        binding = manifest["files"][name]
        raw = (root / binding["path"]).read_bytes()
        if len(raw) != binding["bytes"] or sha256(raw) != binding["sha256"]:
            raise SystemExit(f"{name} does not match its corpus binding; nothing is measured")
        verified[name] = {"path": binding["path"], "bytes": len(raw), "sha256": binding["sha256"]}
    bundle = json.loads((root / manifest["files"][task["startBundle"]]["path"]).read_text(encoding="utf-8"))
    return {"task": task, "bundle": bundle, "verified": verified,
            "start_sha256": manifest["files"][task["startEntry"]]["sha256"]}


class Meter:
    def __init__(self):
        self.calls = []

    def add(self, step: str, response: dict, *, envelope: bytes | None = None) -> None:
        entry = {"step": step, "response_bytes": len(compact(response))}
        if envelope is not None:
            entry["envelope_bytes"] = len(envelope)
        else:
            entry["default_json_bytes"] = len(default_form(response))
        self.calls.append(entry)

    def summary(self) -> dict:
        total = sum(c["response_bytes"] for c in self.calls)
        out = {"round_trips": len(self.calls), "response_bytes_total": total, "calls": self.calls}
        if all("envelope_bytes" in c for c in self.calls) and self.calls:
            out["envelope_bytes_total"] = sum(c["envelope_bytes"] for c in self.calls)
        return out


def measure_agent02(store: Path, inputs: dict) -> dict:
    """The existing route: inspect, V1 edit, export and chunked GLB retrieval."""
    if str(ROOT) not in sys.path:
        sys.path.insert(0, str(ROOT))
    from ontokin.program_agent import ProgramAgentService
    meter, serial = Meter(), [0]
    with ProgramAgentService(store, protocol="ontokin.agent/0.2") as service:
        def call(operation, **fields):
            serial[0] += 1
            return service.handle({"schema_version": "ontokin.agent/0.2", "project_id": "rack",
                                   "request_id": f"m-{serial[0]:03d}-{operation}", "operation": operation, **fields})
        created = call("create", bundle=inputs["bundle"], expected_program_revision=None, requested_level="evaluated")
        start = created["program_revision"]
        program = service.read_program("rack", start)
        started = time.perf_counter()
        inspected = call("inspect", program_revision=start, selector={"path": TARGET_PATH},
                         fields=["identity", "source", "values"], limit=1)
        meter.add("inspect", inspected)
        target = inspected["result"]["items"][0]["source"]["initializer_target"]
        patch = inputs["task"]["patch"]
        edited = call("edit", expected_program_revision=start, requested_level="evaluated", patches=[{
            "source_id": "entry", "source_revision": program.entry.revision, "element_id": target["element_id"],
            "start_byte": patch["startByte"], "end_byte": patch["endByteExclusive"],
            "expected_text": patch["expectedText"], "replacement": patch["replacement"]}])
        meter.add("edit", edited)
        exported = call("export", program_revision=edited["program_revision"], destination=DESTINATION,
                        options={"helpers": False})
        meter.add("export", exported)
        data, offset = bytearray(), 0
        while offset is not None:
            chunk = call("artifact", artifact_id=exported["result"]["artifact_id"], offset=offset, max_bytes=CHUNK)
            meter.add("artifact-chunk", chunk)
            data.extend(base64.b64decode(chunk["result"]["data_base64"]))
            offset = chunk["result"]["next_offset"]
        elapsed = time.perf_counter() - started
        return {"route": "ontokin.agent/0.2", "start_revision": start, "edit_status": edited["status"],
                "accepted_revision": edited["accepted_program_revision"],
                "glb": {"bytes": len(data), "sha256": sha256(bytes(data))},
                "implementation": service.implementation, "elapsed_s": round(elapsed, 3), **meter.summary()}


def measure_author01(store: Path, inputs: dict, workdir: Path, adapter: bool, fixture: str | None = None,
                     target_path: str = TARGET_PATH, value: str = "0.75[m]") -> dict:
    """The concise interface: inspect, V1 edit and the GLB handle with its bytes."""
    if str(ROOT) not in sys.path:
        sys.path.insert(0, str(ROOT))
    from ontokin.authoring.interface import AuthoringInterface
    bundle = inputs["bundle"] if fixture is None else json.loads(Path(fixture).read_text(encoding="utf-8"))
    meter = Meter()
    if adapter:
        from ontokin.authoring import mcp_client
        AuthoringInterface.create_project(store, "rack", bundle, outputs=workdir / "outputs").close()
        client = mcp_client.StdioClient.start(store=store, project="rack", outputs=workdir / "outputs")
        try:
            client.initialize()
            started = time.perf_counter()
            calls = [("inspect", {"selector": {"path": target_path}, "fields": ["identity", "source", "values"], "limit": 1})]
            state = client.tool("state", {})
            base = state["structured"]["accepted_revision"]
            inspected = client.tool("inspect", calls[0][1])
            meter.add("inspect", inspected["structured"], envelope=inspected["envelope"])
            edited = client.tool("edit", {"request_id": "m-edit-1", "expected_revision": base,
                                          "set": [{"path": target_path, "value": value}]})
            meter.add("edit", edited["structured"], envelope=edited["envelope"])
            handle = client.tool("artifact", {"kind": "glb"})
            meter.add("artifact", handle["structured"], envelope=handle["envelope"])
            raw = client.read_resource(handle["structured"]["handle"]["uri"])
            meter.add("resource-read", {"bytes": len(raw["data"])}, envelope=raw["envelope"])
            elapsed = time.perf_counter() - started
            summary = meter.summary()
            return {"route": "ontokin.author/0.1 via MCP adapter", "edit": edited["structured"],
                    "edit_result_bytes": len(compact(edited["structured"])), "edit_envelope_bytes": len(edited["envelope"]),
                    "glb": {"bytes": len(raw["data"]), "sha256": sha256(raw["data"])}, "elapsed_s": round(elapsed, 3),
                    "note": "The resource read returns the GLB bytes in base64 inside the envelope; its response_bytes row counts only a size record.",
                    **summary}
        finally:
            client.close()
    interface = AuthoringInterface.create_project(store, "rack", bundle, outputs=workdir / "outputs")
    with interface:
        started = time.perf_counter()
        base = interface.call("state", {})["accepted_revision"]
        inspected = interface.call("inspect", {"selector": {"path": target_path}, "fields": ["identity", "source", "values"], "limit": 1})
        meter.add("inspect", inspected)
        edited = interface.call("edit", {"request_id": "m-edit-1", "expected_revision": base,
                                         "set": [{"path": target_path, "value": value}]})
        meter.add("edit", edited)
        handle = interface.call("artifact", {"kind": "glb"})
        meter.add("artifact", handle)
        if handle.get("handle", {}).get("state") in ("ready", "stale"):
            data = Path(handle["handle"]["path"]).read_bytes()
            glb = {"bytes": len(data), "sha256": sha256(data)}
        else:  # recorded as it is: the export did not complete inside the service's ceiling
            glb = {"state": handle.get("handle", {}).get("state"), "handle": handle.get("handle")}
        elapsed = time.perf_counter() - started
        return {"route": "ontokin.author/0.1 in process", "edit": edited, "edit_result_bytes": len(compact(edited)),
                "glb": glb, "elapsed_s": round(elapsed, 3),
                "note": "The GLB bytes are read from the handle's path (shared filesystem); no response carries them.",
                **meter.summary()}


def git(*args) -> str:
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True).stdout.strip()


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--route", choices=("agent0.2", "author0.1"), required=True)
    parser.add_argument("--adapter", action="store_true", help="author0.1 only: measure through the MCP adapter")
    parser.add_argument("--fixture", help="author0.1 only: a bundle JSON to load instead of the frozen start")
    parser.add_argument("--output-dir", required=True, type=Path, help="a new directory outside every checkout")
    args = parser.parse_args(argv)
    out = args.output_dir.resolve()
    if out.exists():
        parser.error("the output directory must not exist")
    if ROOT in out.parents or out == ROOT:
        parser.error("the output directory must lie outside the checkout")
    out.mkdir(parents=True)
    inputs = frozen_inputs("V1")
    if args.route == "agent0.2":
        result = measure_agent02(out / "store", inputs)
    else:
        result = measure_author01(out / "store", inputs, out, args.adapter, args.fixture)
    record = {
        "schema": "ontokin.c276.measure/1",
        "revision": git("rev-parse", "HEAD"),
        "ontokin_tree": git("rev-parse", "HEAD:ontokin"),
        "pyproject_sha256": sha256((ROOT / "pyproject.toml").read_bytes()),
        "dirty_product_paths": git("status", "--porcelain", "--", "ontokin", "pyproject.toml"),
        "interpreter": f"{platform.python_implementation()} {platform.python_version()}",
        "platform": platform.platform(),
        "command": "measure_routes.py " + " ".join(a for a in (argv or sys.argv[1:]) if not a.startswith("/")),
        "inputs": inputs["verified"], "start_entry_sha256": inputs["start_sha256"],
        "byte_rule": "UTF-8 bytes of compact JSON (separators ',' ':', ensure_ascii False); default_json_bytes is json.dumps with its default form",
        "result": result,
    }
    (out / "MEASURE.json").write_text(json.dumps(record, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"route": result["route"], "round_trips": result["round_trips"],
                      "response_bytes_total": result["response_bytes_total"],
                      "edit_bytes": next(c["response_bytes"] for c in result["calls"] if c["step"] == "edit")}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
