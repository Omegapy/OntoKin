#!/usr/bin/env python3
"""Verify a C276 model session from its store's bytes, read-only (REQ-027, REQ-028).

For every edit request of the session, in order, it reads the stored program bundles directly
from the session's SQLite store (opened read-only) and reports:

* for an accepted edit: the unified difference between the predecessor's and the successor's
  source units (it must be one changed literal), and a comparison of the two GLBs' nodes (only the
  nodes of the changed part may differ in their mesh bounds or translation);
* for a refused edit: that the accepted revision named before and after it is the same, that the
  refused candidate was never accepted, and that every stored artifact still has the bytes its
  recorded SHA-256 names.

Standard library only; writes one JSON file outside the checkout.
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
    out = {}
    for node in document.get("nodes", []):
        entry = {"translation": node.get("translation"), "rotation": node.get("rotation")}
        if "mesh" in node:
            primitive = document["meshes"][node["mesh"]]["primitives"][0]
            accessor = document["accessors"][primitive["attributes"]["POSITION"]]
            entry["bounds"] = [accessor.get("min"), accessor.get("max")]
        out[node.get("name")] = entry
    return out


def verify(store: Path) -> dict:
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
        response = json.loads(response)
        payload = json.loads(payload)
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
                                                               after_units.get(name, "").splitlines(), name, name, n=0, lineterm="")
                         if line[:1] in "+-" and not line.startswith(("+++", "---"))]
            entry["outcome"] = "accepted"
            entry["source_lines_changed"] = diff
            if base in glb_by_revision and after in glb_by_revision:
                a, b = glb_nodes(glb_by_revision[base]), glb_nodes(glb_by_revision[after])
                entry["glb_nodes_differing"] = sorted(n for n in set(a) | set(b) if a.get(n) != b.get(n))
                entry["glb_nodes_total"] = len(b)
            else:
                entry["glb_nodes_differing"] = "not compared: a GLB of one of the two revisions was not exported"
            accepted = after
        else:
            entry["outcome"] = "refused" if state == "rejected" else state
            entry["accepted_unchanged"] = after == accepted
            candidate = response.get("program_revision")
            entry["candidate_never_accepted"] = candidate is None or candidate == base or not sources.get(candidate, (b"", 0))[1]
            entry["diagnostic_codes"] = [d.get("code") for d in response.get("diagnostics", [])]
        report.append(entry)
    return {"store": store.name, "edits": report, "artifacts": len(artifacts), "artifact_bytes_match_recorded_sha256": intact,
            "final_accepted": db.execute("SELECT accepted_revision FROM projects").fetchone()[0]}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("session_dir", type=Path)
    args = parser.parse_args(argv)
    result = verify(args.session_dir / "store" / "program-agent.sqlite3")
    (args.session_dir / "VERIFY.json").write_text(json.dumps(result, indent=1), encoding="utf-8")
    print(json.dumps(result, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
