"""The collector after an attempt's terminal event (trial contract section 9).

Outside the attempt's clock and the thread's reach it keeps the delivery of every accepted
revision, the files of every candidate, and the rebuild of the final accepted source in a new,
empty workspace under the route's existing rule (C272's rebuild, C273's rebuild). It writes no
judgment and no authority record; the checks build those from the record.
"""
from __future__ import annotations

import base64
import json
from pathlib import Path

from common import C272, canonical, c273_harness, load, sha256


class Collector:
    def __init__(self, ontokin_prepared: dict | None = None, ontokin_work: Path | None = None,
                 blender_route=None, rebuild_root: Path | None = None):
        """ontokin_prepared/ontokin_work: C272's rebuild.prepare() result and its directory, made once per run."""
        self.prepared, self.work = ontokin_prepared, ontokin_work
        self.blender_route, self.rebuild_root = blender_route, rebuild_root

    def collect(self, attempt_dir: Path, record, tools, route: str) -> None:
        entries = [json.loads(l) for l in (attempt_dir / "attempt.jsonl").read_bytes().splitlines()]
        start = next(e["body"] for e in entries if e["kind"] == "attempt-start")["start"]
        accepted = [e["body"] for e in entries if e["kind"] == "accepted"]
        revisions = [start["acceptedRevision"]] + [a["acceptedRevision"] for a in accepted]
        final = next(e["body"] for e in entries if e["kind"] == "terminal")["finalAcceptedRevision"]
        deliveries = {}
        for revision in revisions:
            try:
                files, artifacts = self._delivery(attempt_dir, tools, route, revision)
            except Exception as failure:
                record.append("finalization", {"step": "incident", "kind": "collector",
                                               "detail": f"delivery of {revision}: {type(failure).__name__}: {failure}"})
                continue
            deliveries[revision] = (files, artifacts)
            record.append("finalization", {"step": "delivery", "acceptedRevision": revision,
                                           "files": record.put_files(files), "artifacts": record.put_files(artifacts)})
        for entry in entries:
            if entry["kind"] == "candidate" and entry["body"].get("candidateId"):
                record.append("finalization", {"step": "candidate-files", "candidateId": entry["body"]["candidateId"],
                                               "files": entry["body"]["files"]})
        self._rebuild(attempt_dir, record, route, final, deliveries.get(final))
        # The first-pass state is judged by the same full predicate, its rebuild included (CHECKS-CONTRACT, reading 10).
        first = next((e["body"] for e in entries if e["kind"] == "candidate"), None)
        if first and first["decision"]["status"] == "accepted":
            first_revision = next((a["acceptedRevision"] for a in accepted if a["candidateId"] == first["candidateId"]),
                                  first["decision"]["acceptedRevisionAfter"])
            if first_revision != final and first_revision in deliveries:
                self._rebuild(attempt_dir, record, route, first_revision, deliveries[first_revision])

    def _delivery(self, attempt_dir, tools, route, revision):
        if route == "blender_python":
            return tools.store.retrieve(revision)
        out = attempt_dir / "scratch" / "deliveries" / revision.split(":")[-1][:16]
        result = tools._call("export", 120.0, revision=revision, out=out)
        if "artifacts" not in result:
            raise RuntimeError(json.dumps(result)[:500])
        artifacts = {name: (out / name).read_bytes() for name in result["artifacts"]}
        return tools.program_files(revision, 60.0), artifacts

    def _rebuild(self, attempt_dir, record, route, final, delivered) -> None:
        if delivered is None:
            record.append("finalization", {"step": "rebuild", "acceptedRevision": final, "rule": None, "status": "not_run",
                                           "artifacts": {}, "recordSha256": None})
            return
        files, artifacts = delivered
        label_revision = final
        if route == "ontokin":
            if self.prepared is None:
                record.append("finalization", {"step": "rebuild", "acceptedRevision": final, "rule": None,
                                               "status": "not_run", "artifacts": {}, "recordSha256": None})
                return
            rebuild = load("c272_rebuild", C272 / "rebuild.py")
            label = attempt_dir.name + "-" + final.split(":")[-1][:12]
            n = 1
            while (self.work / "workspaces" / label).exists():
                n += 1
                label = attempt_dir.name + "-" + final.split(":")[-1][:12] + f"-run{n}"
            result = rebuild.rebuild_case(self.work, self.prepared, label, files)
            rebuilt = result.get("artifacts") or {}
            comparison = rebuild.compare(artifacts, rebuilt) if rebuilt else {}
            kept = {k: v for k, v in result.items() if k not in ("artifacts", "sources_used")}
            kept["artifacts"] = record.put_files(rebuilt)
            kept["sources_used"] = record.put_files(result.get("sources_used") or {})
            kept["comparison"] = comparison
            # C272's own status ("completed" or "failed"); byte identity is judged by the checks.
            status, rule = result.get("status"), "C272: byte identity of scene.glb and scene.semantic.json, clean workspace"
        else:
            if self.blender_route is None or self.rebuild_root is None:
                record.append("finalization", {"step": "rebuild", "acceptedRevision": final, "rule": None,
                                               "status": "not_run", "artifacts": {}, "recordSha256": None})
                return
            rebuild = c273_harness("rebuild")
            work = self.rebuild_root / f"{attempt_dir.name}-{final}"
            n = 1
            while work.exists():
                n += 1
                work = self.rebuild_root / f"{attempt_dir.name}-{final}-run{n}"
            result = rebuild.rebuild(files, artifacts, self.blender_route, work, 3)
            rebuilt = result.pop("_rebuilt_bytes", {})
            kept, status, rule = result, result["result"], rebuild.RULE
        record.append("finalization", {"step": "rebuild", "acceptedRevision": final, "rule": rule, "status": status,
                                       "artifacts": record.put_files(rebuilt),
                                       "recordSha256": record.put(canonical(_portable(kept)))})


def _portable(value):
    if isinstance(value, bytes):
        return {"encoding": "base64", "data": base64.b64encode(value).decode()}
    if isinstance(value, dict):
        return {str(k): _portable(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [_portable(v) for v in value]
    if isinstance(value, Path):
        return str(value)
    return value
