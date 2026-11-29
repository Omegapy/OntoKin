"""C273 scripted client and case driver for the direct Blender/Python route.

``run_case`` takes one frozen case through the common rule of ``staging``: a fresh accepted
store, the case's starting closure accepted with its baseline delivery, the scripted edit (the
route manifest's byte patch applied to the start, which must give the frozen candidate exactly),
the acceptance decision, the accepted state read back, a clean rebuild of it, and the
accepted-state record of contract appendix A.3 written from the bytes the harness received.
``run_protocol_exercise`` exercises a stale candidate, a failed build and a retry on the same
route, in a store of its own, so that no case record is mixed with them.

No model takes part; the scripted client is a fixed sequence of requests. Nothing here computes
an expected value or judges a delivery: the extension and the scoring step do that. Standard
library only.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import records  # noqa: E402
import rebuild as rebuild_procedure  # noqa: E402
import staging  # noqa: E402

MANIFEST = "MANIFEST.json"
MANIFEST_SCHEMA = "ontokin.c273.blender-route-manifest/1"


class RouteMismatch(RuntimeError):
    """A route file does not match the route manifest; the run stops."""


def load_manifest(route_dir: Path) -> tuple[dict, bytes]:
    raw = (Path(route_dir) / MANIFEST).read_bytes()

    def unique(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise RouteMismatch(f"duplicate key in the manifest: {key}")
            result[key] = value
        return result
    manifest = json.loads(raw, object_pairs_hook=unique)
    if manifest.get("schema") != MANIFEST_SCHEMA:
        raise RouteMismatch("unknown route manifest schema")
    return manifest, raw


def verify_route(route_dir: Path, manifest: dict) -> list[dict]:
    """Every manifest file has its recorded size and SHA-256, and route/ holds no other file."""
    route_dir = Path(route_dir)
    rows = []
    for path, row in sorted(manifest["files"].items()):
        target = route_dir.joinpath(*path.split("/"))
        if target.is_symlink() or not target.is_file():
            raise RouteMismatch(f"missing route file: {path}")
        data = target.read_bytes()
        if len(data) != row["bytes"] or hashlib.sha256(data).hexdigest() != row["sha256"]:
            raise RouteMismatch(f"route file differs from the manifest: {path}")
        rows.append({"path": path, "bytes": len(data), "sha256": row["sha256"]})
    present = sorted(p.relative_to(route_dir).as_posix() for p in (route_dir / "route").rglob("*")
                     if p.is_file() and "__pycache__" not in p.parts)
    if present != sorted(manifest["shared"]) or not set(manifest["shared"]) <= set(manifest["files"]):
        raise RouteMismatch(f"route/ holds files that the manifest does not share: {sorted(set(present) ^ set(manifest['shared']))}")
    return rows


def closure_for(route_dir: Path, manifest: dict, state_name: str) -> dict[str, bytes]:
    """Contract A.2: the case's entry as assembly.py beside every shared file of route/."""
    route_dir = Path(route_dir)
    closure = {"assembly.py": route_dir.joinpath(*manifest["states"][state_name].split("/")).read_bytes()}
    for path in manifest["shared"]:
        closure[path] = route_dir.joinpath(*path.split("/")).read_bytes()
    return closure


def apply_patch(start: bytes, patch: dict) -> bytes:
    """The scripted edit: replace exactly the manifest's byte range."""
    a, b = patch["startByte"], patch["endByteExclusive"]
    expected = patch["expectedText"].encode("utf-8")
    if start[a:b] != expected:
        raise RouteMismatch("the start entry does not hold the patch's expected text")
    return start[:a] + patch["replacement"].encode("utf-8") + start[b:]


def run_case(case_id: str, route_dir: Path, route, out_dir: Path, tools: dict,
             contract_version: int = records.CONTRACT_VERSION, attempt_id: str | None = None,
             start_edit=None, edit=None) -> dict:
    """Run one case; every step is appended to the exchange record as it happens.

    ``start_edit`` and ``edit`` exist for the end-to-end controls only: ``start_edit(closure)``
    replaces the case's starting closure and ``edit(closure)`` the scripted edit, so that a
    control can present one fault through the same path. A case run passes neither.
    """
    out_dir = Path(out_dir)
    if out_dir.exists() and any(out_dir.iterdir()):
        raise staging.HarnessError("the case directory must be new or empty")
    record_dir, store_dir, client_dir = out_dir / "record", out_dir / "store", out_dir / "client"
    scratch = out_dir / "scratch"
    log = staging.ExchangeLog(record_dir / "exchanges.jsonl", case_id)
    attempt_id = attempt_id or f"c273-scripted-{case_id}"
    log.append("client->harness", "request", {"operation": "start-case", "caseId": case_id, "attemptId": attempt_id})
    manifest, manifest_raw = load_manifest(route_dir)
    try:
        verified = verify_route(route_dir, manifest)
    except RouteMismatch as error:
        log.append("harness", "outcome", {"operation": "verify-route", "status": "stopped", "reason": str(error)})
        raise
    log.append("harness", "outcome", {"operation": "verify-route", "status": "passed",
                                      "manifestSha256": staging.sha256(manifest_raw), "files": len(verified)})
    case = manifest["cases"][case_id]
    store = staging.AcceptedStore(store_dir, case_id)
    start_closure = closure_for(route_dir, manifest, case["start"])
    if start_edit is not None:
        start_closure = start_edit(dict(start_closure))
        log.append("harness", "outcome", {"operation": "control-start-edit", "sourceRevision": staging.source_revision(start_closure)})
    start_revision, start_build = store.initialize(start_closure, route, log, scratch)
    start_closure, start_artifacts = store.retrieve(start_revision)
    log.append("harness->client", "response", {"operation": "read-accepted", "acceptedRevision": start_revision,
                                               "files": {p: staging.sha256(b) for p, b in sorted(start_closure.items())},
                                               "artifacts": {n: staging.sha256(b) for n, b in sorted(start_artifacts.items())}})
    staging.write_tree(client_dir / "start", start_closure)
    if edit is None:
        candidate_entry = apply_patch(start_closure["assembly.py"], case["patch"])
        frozen = Path(route_dir).joinpath(*manifest["states"][case["candidate"]].split("/")).read_bytes()
        if candidate_entry != frozen:
            raise RouteMismatch("the manifest's patch does not give the frozen candidate")
        candidate_closure = dict(start_closure, **{"assembly.py": candidate_entry})
    else:
        candidate_closure = edit(dict(start_closure))
        log.append("harness", "outcome", {"operation": "control-edit", "sourceRevision": staging.source_revision(candidate_closure)})
    staging.write_tree(client_dir / "candidate", candidate_closure)
    candidate_id = f"{case_id}-candidate-0001"
    decision = store.submit(candidate_id, start_revision, candidate_closure, route, log, scratch)
    staged_output = store.root / "staging" / candidate_id / "output"
    candidate_artifacts = staging.read_tree(staged_output) if staged_output.is_dir() else {}
    current = store.current()
    retained_closure, retained_artifacts = store.retrieve(current)
    log.append("harness->client", "response", {"operation": "read-accepted", "acceptedRevision": current,
                                               "files": {p: staging.sha256(b) for p, b in sorted(retained_closure.items())},
                                               "artifacts": {n: staging.sha256(b) for n, b in sorted(retained_artifacts.items())}})
    invalid_ever = case["kind"] == "invalid_edit" and any(h["revision"] != start_revision for h in store.history)
    rb = rebuild_procedure.rebuild(retained_closure, retained_artifacts, route, out_dir / "rebuild", contract_version)
    log.append("harness", "outcome", {"operation": "rebuild", "result": rb["result"], "reasons": rb["reasons"],
                                      "byteIdentical": rb["byteIdentical"]})
    start = records.state(start_revision, start_closure, start_artifacts)
    retained = records.state(current, retained_closure, retained_artifacts)
    authority = records.authority(attempt_id, case_id, start, candidate_id, start_revision, candidate_closure,
                                  candidate_artifacts, retained, rebuild_procedure.authority_part(rb, retained_closure),
                                  decision, tools, invalid_ever, staging.sha256(manifest_raw))
    records.write_json(record_dir / "authority.json", authority)
    records.write_json(record_dir / "accepted-state.json", records.digest_view(authority))
    (record_dir / "decision.json").write_text(json.dumps(decision.as_dict(), indent=1) + "\n", encoding="utf-8")
    for name, files in (("start", start_closure), ("candidate", candidate_closure), ("retained", retained_closure)):
        staging.copy_out(files, record_dir / "files" / name)
    staging.copy_out(start_artifacts, record_dir / "files" / "start-artifacts")
    staging.copy_out(retained_artifacts, record_dir / "files" / "retained-artifacts")
    outcome = {"caseId": case_id, "attemptId": attempt_id, "contractVersion": contract_version,
               "manifestSha256": staging.sha256(manifest_raw), "startRevision": start_revision,
               "decision": decision.status, "reason": decision.reason, "acceptedRevision": current,
               "acceptedHistory": store.history, "invalidEverAccepted": invalid_ever,
               "rebuild": {k: v for k, v in rb.items() if k != "_rebuilt_bytes"}}
    (record_dir / "outcome.json").write_text(json.dumps(outcome, indent=1) + "\n", encoding="utf-8")
    log.append("harness", "outcome", {"operation": "case-complete", "decision": decision.status, "reason": decision.reason,
                                      "acceptedRevision": current})
    return {"outcome": outcome, "authority": authority, "baseline": start_artifacts, "retained": retained_artifacts,
            "record_dir": record_dir, "manifest": manifest}


def run_protocol_exercise(route_dir: Path, route, out_dir: Path) -> dict:
    """A stale candidate, a failed build and a retry on the route, in their own store."""
    out_dir = Path(out_dir)
    log = staging.ExchangeLog(out_dir / "record" / "exchanges.jsonl", "protocol")
    manifest, _ = load_manifest(route_dir)
    verify_route(route_dir, manifest)
    case = manifest["cases"]["V1"]
    store = staging.AcceptedStore(out_dir / "store", "protocol")
    scratch = out_dir / "scratch"
    start_revision, _ = store.initialize(closure_for(route_dir, manifest, case["start"]), route, log, scratch)
    closure, artifacts_before = store.retrieve(start_revision)
    edited = dict(closure, **{"assembly.py": apply_patch(closure["assembly.py"], case["patch"])})
    stale = store.submit("protocol-stale-0001", "protocol-accepted-0000", edited, route, log, scratch)
    # A syntax error fails the build under any reading of the entry, executed or parsed.
    broken = dict(closure, **{"assembly.py": closure["assembly.py"] + b"\n# C273 protocol exercise: a failing build\n)\n"})
    failed = store.submit("protocol-failing-0001", start_revision, broken, route, log, scratch)
    unchanged = store.retrieve(store.current()) == (closure, artifacts_before)
    retry = store.submit("protocol-retry-0001", start_revision, edited, route, log, scratch)
    result = {"stale": {"status": stale.status, "reason": stale.reason},
              "failed": {"status": failed.status, "reason": failed.reason, "build": failed.build},
              "acceptedUnchangedAfterFailure": unchanged,
              "retry": {"status": retry.status, "reason": retry.reason, "acceptedRevision": retry.accepted_revision},
              "history": store.history}
    (out_dir / "record" / "outcome.json").write_text(json.dumps(result, indent=1) + "\n", encoding="utf-8")
    log.append("harness", "outcome", {"operation": "protocol-exercise-complete", **{k: result[k] for k in ("stale", "retry")}})
    return result
