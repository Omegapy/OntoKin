#!/usr/bin/env python3
"""Regenerate C276's GLBs and contact sheets from a fresh checkout and compare them with the manifest.

Run from the root of a checkout of the scope's final revision, with the pinned Blender 5.2.5 beside
the clone and a ready ``.venv`` (REQ-033, TASK-034):

    .venv/bin/python -B docs/engineering/authoring-loop-c276/regenerate.py --output-dir ../OntoKin-local/c276/regenerate/NEW_NAME

It replays, through the concise interface, the chains of accepted edits that the scope's evidence
records: the keyed rack and case V1; the edits of model sessions 1, 2 and 3 (values from
evidence/SESSIONS.json, the second client's edit from the launcher); for every accepted revision it
exports the GLB through the service and renders a contact sheet without a session code. It then
compares every revision, GLB and sheet with ``evidence/OUTPUTS.json`` and prints which match byte
for byte. ``--write-manifest-part`` writes the regenerated part of the manifest instead (used once,
to make the reference). Standard library and the product package only; outputs stay outside every
checkout.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(HERE / "sessions"))
MANIFEST = HERE / "evidence" / "OUTPUTS.json"
RACK = "docs/engineering/semantic-export-c210/evidence/proof/before.program.bundle.json"
CABINET = "examples/authoring/second-object/bundle.json"
TARGET = 'first.fingers["middle"].length'


def sha(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def chains() -> dict:
    import launch_session
    sessions = {s["session"]: s for s in json.loads((HERE / "evidence/SESSIONS.json").read_text())["sessions"]}

    def model_edits(number):
        out = []
        for call in sessions[number]["tool_calls"]:
            if call["tool"] == "edit" and call.get("outcome") == "accepted":
                out.append(call["arguments"]["set"])
        return out
    second = launch_session.SESSIONS[2]["second_client_edit"]
    return {
        "rack-v1": (RACK, [[{"path": TARGET, "value": "0.75[m]"}]]),
        "session-1": (RACK, model_edits(1)),
        "session-2": (RACK, [[{"path": second["path"], "value": second["value"]}]] + model_edits(2)),
        "session-3": (CABINET, model_edits(3)),
    }


def regenerate(out: Path, blender: Path) -> dict:
    from ontokin.authoring.interface import AuthoringInterface
    from ontokin.authoring.preview import Previewer
    result = {}
    for name, (bundle_path, edits) in chains().items():
        bundle = json.loads((ROOT / bundle_path).read_text(encoding="utf-8"))
        with AuthoringInterface.create_project(out / name / "store", "project", bundle, outputs=out / name / "outputs",
                                               previewer=Previewer(blender)) as interface:
            steps = []
            for index in range(len(edits) + 1):
                if index:
                    edited = interface.call("edit", {"request_id": f"regenerate-{index}", "expected_revision": interface.accepted(),
                                                     "set": edits[index - 1]})
                    if edited.get("outcome") != "accepted":
                        raise SystemExit(f"{name}: edit {index} was not accepted: {edited}")
                revision = interface.accepted()
                glb, _ = interface.glb_bytes(revision, timeout=150)
                preview = interface.call("preview", {})
                if "error" in preview:
                    raise SystemExit(f"{name}: the preview of {revision} failed: {preview['error']}")
                steps.append({"revision": revision, "glb_sha256": sha(glb), "glb_bytes": len(glb),
                              "compact_sha256": preview["image"]["sha256"].split(":")[1],
                              "large_sha256": preview["large"]["sha256"].split(":")[1],
                              "camera_sha256": preview["binding"]["camera_sha256"],
                              "settings_sha256": preview["binding"]["settings_sha256"],
                              "framing": preview["framing"]})
            result[name] = {"source": bundle_path, "edits": edits, "steps": steps}
    return result


def pinned_blender() -> Path:
    base = ROOT.parent.parent if ROOT.parent.name == "OntoKin-worktrees" else ROOT.parent
    return base / "OntoKin-local/tools/blender-5.2.5-macos-arm64/Blender.app/Contents/MacOS/Blender"


def compare(reference: dict, fresh: dict) -> dict:
    report = {}
    for name, chain in reference.items():
        rows = []
        for want, got in zip(chain["steps"], fresh.get(name, {}).get("steps", [])):
            rows.append({key: want[key] == got.get(key) for key in
                         ("revision", "glb_sha256", "compact_sha256", "large_sha256", "camera_sha256", "settings_sha256")})
        report[name] = {"steps": rows, "steps_expected": len(chain["steps"]),
                        "steps_regenerated": len(fresh.get(name, {}).get("steps", []))}
    return report


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--blender", type=Path, default=pinned_blender())
    parser.add_argument("--write-manifest-part", type=Path, help="write the regenerated part here instead of comparing")
    args = parser.parse_args(argv)
    out = args.output_dir.resolve()
    if out.exists() or ROOT == out or ROOT in out.parents:
        parser.error("the output directory must be new and outside the checkout")
    out.mkdir(parents=True)
    revision = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    dirty = subprocess.run(["git", "status", "--porcelain"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    fresh = regenerate(out, args.blender)
    record = {"revision": revision, "clean_tree": not dirty, "chains": fresh}
    (out / "REGENERATED.json").write_text(json.dumps(record, indent=1), encoding="utf-8")
    if args.write_manifest_part:
        args.write_manifest_part.write_text(json.dumps(record, indent=1), encoding="utf-8")
        print(json.dumps({name: len(c["steps"]) for name, c in fresh.items()}))
        return 0
    reference = json.loads(MANIFEST.read_text(encoding="utf-8"))["regenerated"]["chains"]
    report = compare(reference, fresh)
    (out / "COMPARISON.json").write_text(json.dumps(report, indent=1), encoding="utf-8")
    everything = all(all(all(row.values()) for row in chain["steps"]) and chain["steps_expected"] == chain["steps_regenerated"]
                     for chain in report.values())
    print(json.dumps({"revision": revision, "clean_tree": not dirty, "all_byte_identical": everything, "report": report}, indent=1))
    return 0 if everything else 1


if __name__ == "__main__":
    raise SystemExit(main())
