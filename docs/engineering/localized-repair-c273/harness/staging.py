"""C273 staging, revision and promotion harness for the direct Blender/Python route (TASK-019).

The common rule that C253's protocol asks of every route (REQ-013, contract section 5.1):

* each case has a fresh accepted store outside the client's directory, one directory for each
  accepted revision and a pointer to the current one;
* a candidate names its parent accepted revision; a candidate whose parent is not the current
  accepted revision is refused as stale, and nothing is built;
* a candidate is staged apart from the accepted state, the route's own build runs on the staged
  closure, and only a successful build replaces the accepted state; a refused or failed candidate
  leaves every accepted byte unchanged;
* every request, response, diagnostic and outcome is appended to the exchange record as it
  happens.

The harness decides nothing about a candidate's content. It does not recognize an invalid unit:
whether a candidate is refused is the route's own build's decision, recorded in its own words;
the harness only keeps a failed or refused build from being promoted and says so in
``decided_by``. It computes no expected value and imports neither the reader nor the extension.
Standard library only.
"""
from __future__ import annotations

import dataclasses
import datetime
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import shutil
import uuid

ARTIFACT = "assembly.glb"
BOUNDARY = "staged-before-accepted-replacement"
REFUSAL_MARKER = "C273-REFUSAL "


class HarnessError(RuntimeError):
    """A violated precondition of the harness itself, never a judgment of a candidate."""


def utc_now() -> str:
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%fZ")


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def source_revision(files: dict[str, bytes]) -> str:
    """Contract A.2: sha256 over sorted lines PATH<TAB>SHA256<LF> of the closure."""
    check_paths(files)
    text = "".join(f"{path}\t{sha256(files[path])}\n" for path in sorted(files))
    return "sha256:" + sha256(text.encode("utf-8"))


def check_paths(files: dict[str, bytes]) -> None:
    for path, data in files.items():
        parts = PurePosixPath(path).parts
        if (not isinstance(path, str) or not path or path.startswith("/") or "\\" in path
                or any(p in ("", ".", "..") for p in path.split("/")) or not parts):
            raise HarnessError(f"unsafe closure path: {path!r}")
        if not isinstance(data, bytes):
            raise HarnessError(f"closure value is not bytes: {path}")


def write_tree(root: Path, files: dict[str, bytes]) -> None:
    """Write files into a new or empty directory."""
    check_paths(files)
    root.mkdir(parents=True, exist_ok=True)
    if any(root.iterdir()):
        raise HarnessError(f"directory is not empty: {root.name}")
    for path in sorted(files):
        target = root.joinpath(*path.split("/"))
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(files[path])


def read_tree(root: Path) -> dict[str, bytes]:
    """Every regular file below root, by relative POSIX path; a symbolic link is refused."""
    result = {}
    for path in sorted(root.rglob("*")):
        if path.is_symlink():
            raise HarnessError(f"symbolic link in a tree: {path.relative_to(root).as_posix()}")
        if path.is_file():
            result[path.relative_to(root).as_posix()] = path.read_bytes()
    return result


def listing(root: Path) -> list[dict]:
    """Path, size and SHA-256 of every file below root, sorted."""
    return [{"path": p, "bytes": len(b), "sha256": sha256(b)} for p, b in read_tree(root).items()]


@dataclasses.dataclass
class BuildResult:
    """What the route's own build reported for one closure."""
    status: str                      # "built", "refused" or "failed"
    exit_status: int | None
    artifacts: dict[str, bytes]
    route_diagnostic: str | None     # the C273-REFUSAL line, verbatim
    refusal: dict | None             # its JSON object, parsed
    reason: str
    invocation: list[str]
    started_utc: str
    finished_utc: str
    stdout_tail: list[str]
    stderr_tail: list[str]
    environment: dict | None = None
    refusal_lines: int = 0
    output_files: list | None = None

    def summary(self) -> dict:
        return {"status": self.status, "exit_status": self.exit_status, "reason": self.reason,
                "artifacts": {n: {"bytes": len(b), "sha256": sha256(b)} for n, b in sorted(self.artifacts.items())},
                "route_diagnostic": self.route_diagnostic, "refusal_lines": self.refusal_lines,
                "output_files": self.output_files, "invocation": self.invocation,
                "environment": self.environment,
                "started_utc": self.started_utc, "finished_utc": self.finished_utc,
                "stdout_tail": self.stdout_tail, "stderr_tail": self.stderr_tail}


def classify(exit_status: int | None, stdout: str, output_dir: Path) -> tuple[str, dict, str | None, dict | None, str]:
    """Classify one build from what it printed, its exit status and what it wrote.

    A refusal is the route's own statement: exactly one ``C273-REFUSAL`` line with a JSON
    object, a nonzero exit status and an empty output directory. A build is ``built`` only with
    exit status 0, no refusal line and exactly ``assembly.glb`` in the output directory.
    Everything else is ``failed``. The harness reads no unit and no value of the candidate.
    """
    lines = [line for line in stdout.splitlines() if line.startswith(REFUSAL_MARKER)]
    written = read_tree(output_dir) if output_dir.is_dir() else {}
    refusal = None
    if lines:
        try:
            refusal = json.loads(lines[0][len(REFUSAL_MARKER):])
        except json.JSONDecodeError:
            refusal = None
    if exit_status == 0 and not lines and set(written) == {ARTIFACT} and written[ARTIFACT]:
        return "built", written, None, None, "the build exited 0 and wrote assembly.glb only"
    if len(lines) == 1 and isinstance(refusal, dict) and exit_status not in (0, None) and not written:
        return "refused", {}, lines[0], refusal, f"the route refused the candidate with exit status {exit_status}"
    reasons = []
    if exit_status != 0:
        reasons.append(f"exit status {exit_status}")
    if len(lines) > 1:
        reasons.append(f"{len(lines)} refusal lines")
    if lines and not isinstance(refusal, dict):
        reasons.append("an unreadable refusal line")
    if exit_status == 0 and lines:
        reasons.append("a refusal line with exit status 0")
    if set(written) != {ARTIFACT}:
        reasons.append(f"output files {sorted(written)}")
    return "failed", written, (lines[0] if lines else None), refusal, "the build failed: " + ", ".join(reasons or ["unknown"])


def route_build(result: "BuildResult | None") -> dict:
    """Contract A.3 ``routeBuild``: what the harness observed of the route's build."""
    if result is None:
        return {"status": "not_run", "exitStatus": None, "refusalLines": 0, "outputFiles": []}
    return {"status": result.status, "exitStatus": result.exit_status, "refusalLines": result.refusal_lines,
            "outputFiles": sorted(result.output_files or [])}


def observe_build(exit_status, stdout: str, output_dir: Path) -> tuple[int, list]:
    """The number of refusal lines and the files written, for the record."""
    lines = [line for line in stdout.splitlines() if line.startswith(REFUSAL_MARKER)]
    written = sorted(read_tree(output_dir)) if output_dir.is_dir() else []
    return len(lines), written


class ExchangeLog:
    """Append-only JSON-lines record; each entry is written and flushed as it happens."""

    def __init__(self, path: Path, case_id: str):
        if path.exists():
            raise HarnessError("the exchange record must be new")
        path.parent.mkdir(parents=True, exist_ok=True)
        self.path, self.case_id, self.seq = path, case_id, 0
        path.touch()

    def append(self, direction: str, kind: str, body: dict) -> int:
        self.seq += 1
        entry = {"seq": self.seq, "time_utc": utc_now(), "case": self.case_id,
                 "direction": direction, "kind": kind, "body": body}
        with open(self.path, "a", encoding="utf-8") as stream:
            stream.write(json.dumps(entry, sort_keys=True) + "\n")
            stream.flush()
            os.fsync(stream.fileno())
        return self.seq

    def entries(self) -> list[dict]:
        return [json.loads(line) for line in self.path.read_text(encoding="utf-8").splitlines()]


@dataclasses.dataclass
class Decision:
    status: str                      # "accepted" or "rejected"
    reason: str                      # "route-accepted", "route-refused", "build-failed", "stale-parent"
    candidate_id: str
    parent: str
    accepted_revision: str           # the current accepted revision after the decision
    previous_revision: str
    route_diagnostic: str | None
    refusal: dict | None
    decided_by: dict
    build: dict | None
    route_build: dict | None = None

    def as_dict(self) -> dict:
        return dataclasses.asdict(self)


class AcceptedStore:
    """One case's accepted store; the client never writes here."""

    def __init__(self, root: Path, case_id: str):
        root.mkdir(parents=True, exist_ok=True)
        if any(root.iterdir()):
            raise HarnessError("the accepted store must be new or empty")
        self.root, self.case_id = root, case_id
        (root / "revisions").mkdir()
        (root / "staging").mkdir()
        self.count = 0
        self.history: list[dict] = []

    # -- state ---------------------------------------------------------------------------------
    def current(self) -> str | None:
        pointer = self.root / "CURRENT"
        return pointer.read_text(encoding="utf-8").strip() if pointer.is_file() else None

    def retrieve(self, revision: str) -> tuple[dict[str, bytes], dict[str, bytes]]:
        base = self.root / "revisions" / revision
        if not base.is_dir():
            raise HarnessError(f"unknown accepted revision {revision}")
        return read_tree(base / "closure"), read_tree(base / "artifacts")

    def _promote(self, closure: dict[str, bytes], artifacts: dict[str, bytes], reason: str) -> str:
        self.count += 1
        revision = f"{self.case_id}-accepted-{self.count:04d}"
        temporary = self.root / "revisions" / f".{revision}.{uuid.uuid4().hex}"
        write_tree(temporary / "closure", closure)
        write_tree(temporary / "artifacts", artifacts)
        os.replace(temporary, self.root / "revisions" / revision)
        pointer_tmp = self.root / f".CURRENT.{uuid.uuid4().hex}"
        pointer_tmp.write_text(revision + "\n", encoding="utf-8")
        os.replace(pointer_tmp, self.root / "CURRENT")
        self.history.append({"revision": revision, "time_utc": utc_now(), "reason": reason,
                             "sourceRevision": source_revision(closure),
                             "artifacts": {n: sha256(b) for n, b in sorted(artifacts.items())}})
        (self.root / "history.json").write_text(json.dumps(self.history, indent=1) + "\n", encoding="utf-8")
        return revision

    # -- operations ----------------------------------------------------------------------------
    def initialize(self, closure: dict[str, bytes], route, log: ExchangeLog, scratch: Path) -> tuple[str, BuildResult]:
        """Accept the case's starting closure as its first revision after the route builds it."""
        if self.current() is not None:
            raise HarnessError("the store already has an accepted revision")
        log.append("harness->route", "request", {"operation": "build-start", "sourceRevision": source_revision(closure)})
        staged = self.root / "staging" / "start"
        write_tree(staged / "closure", closure)
        result = route.build(staged / "closure", staged / "output", scratch)
        log.append("route->harness", "response", {"operation": "build-start", **result.summary()})
        if result.status != "built":
            log.append("harness", "outcome", {"operation": "build-start", "status": "failed", "reason": result.reason})
            raise HarnessError(f"the starting closure did not build: {result.reason}")
        revision = self._promote(closure, result.artifacts, "start")
        log.append("harness", "outcome", {"operation": "build-start", "status": "accepted", "acceptedRevision": revision})
        return revision, result

    def submit(self, candidate_id: str, parent: str, closure: dict[str, bytes], route,
               log: ExchangeLog, scratch: Path) -> Decision:
        """Apply the common rule to one candidate."""
        current = self.current()
        log.append("client->harness", "request", {"operation": "submit", "candidateId": candidate_id,
                                                  "parentAcceptedRevision": parent,
                                                  "sourceRevision": source_revision(closure),
                                                  "files": {p: sha256(b) for p, b in sorted(closure.items())}})
        if parent != current:
            decision = Decision("rejected", "stale-parent", candidate_id, parent, current, current, None, None,
                                {"route": {"status": "not_run", "detail": "not run"},
                                 "harness": {"rule": "stale-parent", "detail": f"the candidate's parent {parent} is not the current accepted revision {current}; nothing was staged or built"}},
                                None, route_build(None))
            log.append("harness->client", "response", decision.as_dict())
            return decision
        staged = self.root / "staging" / candidate_id
        if staged.exists():
            raise HarnessError(f"candidate identity already used: {candidate_id}")
        write_tree(staged / "closure", closure)
        log.append("harness->route", "request", {"operation": "build-candidate", "candidateId": candidate_id})
        result = route.build(staged / "closure", staged / "output", scratch)
        log.append("route->harness", "response" if result.status != "refused" else "diagnostic",
                   {"operation": "build-candidate", "candidateId": candidate_id, **result.summary()})
        if result.status == "built":
            revision = self._promote(closure, result.artifacts, f"candidate {candidate_id}")
            decision = Decision("accepted", "route-accepted", candidate_id, parent, revision, current, None, None,
                                {"route": {"status": "built", "detail": "the build exited 0 and wrote assembly.glb"},
                                 "harness": {"rule": "promoted", "detail": "the parent was current; the staged closure and its artifact replaced the accepted state"}},
                                result.summary(), route_build(result))
        elif result.status == "refused":
            decision = Decision("rejected", "route-refused", candidate_id, parent, current, current,
                                result.route_diagnostic, result.refusal,
                                {"route": {"status": "refused", "detail": "the route's own build refused the candidate: " + str(result.refusal.get("message"))},
                                 "harness": {"rule": "kept-accepted", "detail": "the parent was current; the refused candidate was not promoted; the accepted state is unchanged"}},
                                result.summary(), route_build(result))
        else:
            decision = Decision("rejected", "build-failed", candidate_id, parent, current, current,
                                result.route_diagnostic, result.refusal,
                                {"route": {"status": "failed", "detail": "the build reported no refusal: " + result.reason},
                                 "harness": {"rule": "kept-accepted", "detail": "the common rule keeps a failed build from replacing the accepted state; this is protection by the harness, not a refusal by the route"}},
                                result.summary(), route_build(result))
        if self.current() != decision.accepted_revision:
            raise HarnessError("the accepted pointer disagrees with the decision")
        log.append("harness->client", "response", decision.as_dict())
        return decision


def copy_out(files: dict[str, bytes], target: Path) -> None:
    """Retain a byte map for inspection beside the record."""
    if target.exists():
        shutil.rmtree(target)
    write_tree(target, files)
