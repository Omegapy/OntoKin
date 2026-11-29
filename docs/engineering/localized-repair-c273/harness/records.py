"""The harness's accepted-state record for the Blender route (contract 5.1 and appendix A.3).

Built only from bytes the harness itself received: the closures and artifacts read back from the
accepted store, the staged candidate, and the rebuild. Byte maps are actual ``bytes`` in memory
and C255's hex transport in files. Standard library only; it computes no expected value.
"""
from __future__ import annotations

import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import staging  # noqa: E402

SCHEMA = "ontokin.c273.python-route-authority/1"
CONTRACT_VERSION = 3
EXPORTER_SETTINGS = {
    "export_format": "GLB", "export_yup": True, "export_apply": False, "export_extras": True,
    "export_animations": True, "export_animation_mode": "ACTIVE_ACTIONS", "export_force_sampling": True,
    "export_frame_step": 1, "export_frame_range": True, "export_anim_slide_to_zero": False,
    "export_optimize_animation_size": False, "export_texcoords": False, "export_normals": True,
    "export_materials": "EXPORT", "export_cameras": False, "export_lights": False,
}
SCENE_SETTINGS = {"fps": 24, "fps_base": 1.0, "frame_start": 0, "frame_end": 48, "unit_scale_length": 1.0}
NOT_APPLICABLE = {"model": "not applicable to a scripted client", "modelSettings": "not applicable to a scripted client",
                  "modelUsage": "not applicable to a scripted client"}


def tools_record(dependency_path: Path) -> dict:
    """The Blender identity from the committed dependency record, with the fixed settings."""
    dep = json.loads(Path(dependency_path).read_text(encoding="utf-8"))
    identity = dep["identity"]
    return {"blender": {"version": identity["version_string"], "buildHash": identity["build_hash"],
                        "executableSha256": dep["executable"]["sha256"],
                        "bundleManifestSha256": dep["bundle"]["manifest_sha256"],
                        "exporterVersion": identity["gltf_exporter"]["version"],
                        "python": identity["python_version_info"]},
            "exporterSettings": dict(EXPORTER_SETTINGS), "sceneSettings": dict(SCENE_SETTINGS)}


def state(revision: str, closure: dict[str, bytes], artifacts: dict[str, bytes]) -> dict:
    return {"acceptedRevision": revision, "sourceRevision": staging.source_revision(closure),
            "sourceFiles": dict(closure), "artifacts": dict(artifacts)}


def diagnostic(decision: staging.Decision) -> dict | None:
    """C255's diagnostic form for a rejected candidate; the route's own words stay in ``message``."""
    if decision.status != "rejected" or decision.reason == "stale-parent":
        return None
    if decision.reason == "route-refused":
        refusal = decision.refusal or {}
        # The mechanism is the one the route's own refusal names; the harness infers none.
        mechanism = ("script_unit_validator" if refusal.get("check") == "script-level unit check"
                     else "unclassified-route-refusal")
        return {"code": refusal.get("code"), "expectedDimension": refusal.get("expected_dimension"),
                "receivedDimension": refusal.get("received_dimension"), "mechanism": mechanism,
                "message": refusal.get("message")}
    return {"code": "harness-rejection", "expectedDimension": None, "receivedDimension": None,
            "mechanism": "harness", "message": decision.decided_by["route"]["detail"]}


def authority(attempt_id: str, case_id: str, start: dict, candidate_id: str, parent: str,
              candidate_closure: dict[str, bytes], candidate_artifacts: dict[str, bytes], retained: dict,
              rebuild_part: dict, decision: staging.Decision, tools: dict, invalid_ever_accepted: bool,
              manifest_sha256: str) -> dict:
    return {
        "schema": SCHEMA, "attemptId": attempt_id, "caseId": case_id, "routeManifestSha256": manifest_sha256,
        "start": start,
        "candidate": {"candidateId": candidate_id, "parentAcceptedRevision": parent,
                      "sourceFiles": dict(candidate_closure), "artifacts": dict(candidate_artifacts)},
        "retained": retained,
        "rebuild": rebuild_part,
        "decision": {"status": decision.status, "candidateId": candidate_id, "parentAcceptedRevision": parent,
                     "acceptedRevision": decision.accepted_revision, "boundary": staging.BOUNDARY,
                     "invalidEverAccepted": invalid_ever_accepted, "diagnostic": diagnostic(decision),
                     "routeDiagnostic": decision.route_diagnostic,
                     "routeBuild": dict(decision.route_build or staging.route_build(None)),
                     "decidedBy": {k: dict(v) for k, v in decision.decided_by.items()}},
        "tools": tools,
        "notApplicable": dict(NOT_APPLICABLE),
    }


def to_transport(value):
    """Replace every ``bytes`` by C255's hex envelope, recursively."""
    if isinstance(value, bytes):
        return {"encoding": "hex", "data": value.hex()}
    if isinstance(value, dict):
        return {k: to_transport(v) for k, v in value.items()}
    if isinstance(value, list):
        return [to_transport(v) for v in value]
    return value


def from_transport(value):
    """Inverse of ``to_transport`` for byte maps written by this module."""
    if isinstance(value, dict):
        if set(value) == {"encoding", "data"} and value.get("encoding") == "hex":
            return bytes.fromhex(value["data"])
        return {k: from_transport(v) for k, v in value.items()}
    if isinstance(value, list):
        return [from_transport(v) for v in value]
    return value


def write_json(path: Path, value) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(to_transport(value), indent=1, sort_keys=False, allow_nan=False) + "\n", encoding="utf-8")


def digest_view(value):
    """A readable copy of a record with byte maps replaced by size and SHA-256."""
    if isinstance(value, bytes):
        return {"bytes": len(value), "sha256": staging.sha256(value)}
    if isinstance(value, dict):
        return {k: digest_view(v) for k, v in value.items()}
    if isinstance(value, list):
        return [digest_view(v) for v in value]
    return value
