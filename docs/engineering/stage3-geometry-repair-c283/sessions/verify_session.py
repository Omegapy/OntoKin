#!/usr/bin/env python3
"""Verify a C283 model session from its store's bytes, read-only (C277's form; this copy is C283's own, from C282's).

For each project of the session and every edit request, in order, it reads the stored program
bundles and the stored GLBs directly from the project's SQLite store (opened read-only) and
reports:

* for an accepted edit: the source lines that changed, and for every GLB node whether its
  identity (name and element_id), its geometry (a SHA-256 over its primitives' POSITION and
  NORMAL bytes) and its material factors differ between the two revisions, so that an unrelated
  sibling component is shown to be unchanged;
* for a refused edit: that the accepted revision is the same before and after, that the refused
  candidate was never accepted, and that every stored artifact still has the bytes its recorded
  SHA-256 names.

It also checks the session record: every action of the model on a project is a tool call of
the adapter (the client's own tools list is empty and every tool_use names an adapter tool).
A GLB that the session did not export is built from the stored source with the product's own
delivery and named as such. Writes VERIFY.json into the session directory, outside the checkout.
"""
from __future__ import annotations

import argparse
import difflib
import hashlib
import json
from pathlib import Path
import sqlite3
import struct


def bundle_units(raw: bytes) -> dict:
    bundle = json.loads(raw)
    units = {bundle["entry"]["filename"]: bundle["entry"]["source"]}
    for module in bundle.get("modules", []):
        units[module["filename"]] = module["source"]
    return units


def glb_nodes(data: bytes) -> dict:
    length = struct.unpack_from("<I", data, 12)[0]
    document = json.loads(data[20:20 + length])
    offset = 20 + length
    binary = data[offset + 8: offset + 8 + struct.unpack_from("<I", data, offset)[0]]

    def accessor_bytes(index):
        acc = document["accessors"][index]
        view = document["bufferViews"][acc["bufferView"]]
        start = view.get("byteOffset", 0) + acc.get("byteOffset", 0)
        width = {"SCALAR": 1, "VEC3": 3}[acc["type"]]
        return binary[start:start + 4 * width * acc["count"]]

    out = {}
    for node in document.get("nodes", []):
        entry = {"element_id": (node.get("extras") or {}).get("ontokin", {}).get("element_id"),
                 "translation": node.get("translation"), "rotation": node.get("rotation")}
        if "mesh" in node:
            digest = hashlib.sha256()
            materials = []
            for primitive in document["meshes"][node["mesh"]]["primitives"]:
                digest.update(accessor_bytes(primitive["attributes"]["POSITION"]))
                digest.update(accessor_bytes(primitive["attributes"]["NORMAL"]))
                material = document["materials"][primitive["material"]] if "material" in primitive else {}
                materials.append(material.get("pbrMetallicRoughness"))
            entry["geometry_sha256"] = digest.hexdigest()
            entry["materials"] = materials
        out[node.get("name")] = entry
    return out


def build_from_source(raw: bytes) -> bytes:
    """The GLB of a stored revision that the session did not export, built from its stored bundle.

    Delivery is deterministic (repeated builds are byte-identical, SPECIMEN-CHECKS.json), so this is
    the GLB that an export of that revision gives. The record names every revision built this way.
    """
    import sys
    root = Path(__file__).resolve().parents[4]
    if str(root) not in sys.path:
        sys.path.insert(0, str(root))
    from ontokin.bundle import load_bundle
    from ontokin import program_runtime
    from ontokin.parametric.delivery import build_glb
    bundle = load_bundle(json.loads(raw))
    compiler = program_runtime.compile_program(bundle, profile="parametric-0.1")
    return build_glb(compiler, program_revision=bundle.program_revision, entry_sha256=bundle.entry.revision)[0]


def compare_nodes(before: dict, after: dict) -> dict:
    report = {}
    for name in sorted(set(before) | set(after)):
        a, b = before.get(name), after.get(name)
        if a is None or b is None:
            report[name] = {"present_before": a is not None, "present_after": b is not None}
            continue
        report[name] = {"identity_unchanged": a["element_id"] == b["element_id"],
                        "geometry_unchanged": a.get("geometry_sha256") == b.get("geometry_sha256"),
                        "materials_unchanged": a.get("materials") == b.get("materials"),
                        "placement_unchanged": (a["translation"], a["rotation"]) == (b["translation"], b["rotation"])}
    return report


def verify_store(store: Path) -> dict:
    db = sqlite3.connect(f"file:{store}?mode=ro", uri=True)
    sources = {rev: (raw, accepted) for rev, raw, accepted in db.execute("SELECT revision, raw, accepted_once FROM sources")}
    artifacts = list(db.execute("SELECT id, source_revision, data, sha256 FROM artifacts"))
    intact = all("sha256:" + hashlib.sha256(bytes(data)).hexdigest() == digest for _, _, data, digest in artifacts)
    glb_by_revision = {}
    for _, revision, data, _ in artifacts:
        glb_by_revision.setdefault(revision, bytes(data))
    rows = list(db.execute("SELECT sequence, id, operation, state, payload, response FROM requests "
                           "WHERE operation IN ('create', 'edit') ORDER BY sequence"))
    accepted, report = None, []
    for sequence, request_id, operation, state, payload, response in rows:
        response, payload = json.loads(response), json.loads(payload)
        after = response.get("accepted_program_revision")
        if operation == "create":
            accepted = after
            continue
        base = payload.get("expected_program_revision")
        entry = {"sequence": sequence, "request_id": request_id, "state": state, "expected_revision": base,
                 "accepted_before": accepted, "accepted_after": after}
        if state == "succeeded" and after == response.get("program_revision"):
            before_units, after_units = bundle_units(sources[base][0]), bundle_units(sources[after][0])
            diff = []
            for name in sorted(set(before_units) | set(after_units)):
                diff += [line for line in difflib.unified_diff(before_units.get(name, "").splitlines(),
                                                               after_units.get(name, "").splitlines(), name, name, n=0,
                                                               lineterm="")
                         if line[:1] in "+-" and not line.startswith(("+++", "---"))]
            entry["outcome"] = "accepted"
            entry["source_lines_changed"] = diff
            built = []
            for revision in (base, after):
                if revision not in glb_by_revision:
                    glb_by_revision[revision] = build_from_source(sources[revision][0])
                    built.append(revision)
            entry["nodes"] = compare_nodes(glb_nodes(glb_by_revision[base]), glb_nodes(glb_by_revision[after]))
            entry["glb_built_from_stored_source"] = built
            accepted = after
        else:
            entry["outcome"] = "refused" if state == "rejected" else state
            entry["accepted_unchanged"] = after == accepted
            candidate = response.get("program_revision")
            entry["candidate_never_accepted"] = (candidate is None or candidate == base
                                                 or not sources.get(candidate, (b"", 0))[1])
            entry["diagnostic_codes"] = [d.get("code") for d in response.get("diagnostics", [])]
        report.append(entry)
    return {"edits": report, "artifacts": len(artifacts), "artifact_bytes_match_recorded_sha256": intact,
            "final_accepted": db.execute("SELECT accepted_revision FROM projects").fetchone()[0]}


def verify_record(record: dict) -> dict:
    tools = [step["tool"] for step in record.get("sequence", []) if "tool" in step]
    servers = set(record.get("projects", {}))
    adapter_tools = all(t.startswith("mcp__") and t.split("__")[1] in servers for t in tools)
    return {"client_builtin_tools": [t for t in (record.get("client_tools") or []) if not t.startswith("mcp__")],
            "tool_calls": len(tools), "every_action_is_an_adapter_tool_call": adapter_tools,
            "interventions": record.get("interventions")}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("session_dir", type=Path)
    args = parser.parse_args(argv)
    given = json.loads((args.session_dir / "given.json").read_text(encoding="utf-8"))
    # Sessions 2 to 4 (and a contingency session) continue on the previous store in place; given.json names it.
    stores = given.get("store_dirs") or {server: str(args.session_dir / server / "store") for server in given["projects"]}
    result = {"projects": {server: verify_store(Path(stores[server]) / "program-agent.sqlite3")
                           for server in given["projects"]}}
    record_path = args.session_dir / "SESSION-RECORD.json"
    if record_path.exists():
        result["record"] = verify_record(json.loads(record_path.read_text(encoding="utf-8")))
    (args.session_dir / "VERIFY.json").write_text(json.dumps(result, indent=1), encoding="utf-8")
    print(json.dumps(result, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
