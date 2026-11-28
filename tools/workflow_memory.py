"""Development memory for OntoKin's offline workflow helper.

Version 2 of the memory and knowledge catalogs, its validation, and the shared primitives
that ``chat_workflow.py`` uses. The contract is docs/workflow/MEMORY-SCHEMA-MAPPING.md and
its meaning docs/workflow/MEMORY-POLICY.md. Standard library only. Nothing here contacts a
remote, executes text from a record or writes a file unless a caller asks for a write.
"""

from __future__ import annotations

from collections import Counter
from datetime import datetime, timezone
import hashlib
import ipaddress
import json
import os
from pathlib import Path, PurePosixPath
import re
import subprocess
from typing import Any, Callable
from urllib.parse import urlsplit


LIMIT = 2_000_000
IDENTIFIER = re.compile(r"[A-Za-z][A-Za-z0-9_-]{0,63}\Z")
SHA = re.compile(r"[0-9a-f]{40}\Z")
SHA256 = re.compile(r"[0-9a-f]{64}\Z")
CATALOG_VERSIONS = (1, 2)

KINDS = {"decision", "lesson", "constraint", "open_question"}
STATUSES = {"current", "historical", "proposed", "unresolved", "superseded"}
CLAIM_CLASSES = {"accepted_decision", "implementation_observation", "execution_result", "failure_observation",
                 "interpretation", "open_question", "legacy_unclassified"}
CAPABILITY_STATUSES = {"documented", "partial", "unimplemented", "deferred"}
ROLES = {"decision", "specification", "implementation", "test", "receipt", "artifact", "context"}
BASES = {"git_blob", "working_tree"}
USES = {"input", "evidence", "both"}
SUPPORT_VERDICTS = {"supported", "context_only", "insufficient"}
APPLICABILITY_VERDICTS = {"current", "historical_only", "not_applicable", "needs_review"}
OUTCOMES = {"passed", "failed", "cancelled", "not_run", "partial"}
EXECUTION_MODES = {"local", "browser"}
TAGS = {"authority", "semantics", "hinge", "provenance", "animation", "verification", "integration", "recovery",
        "evidence-retention", "workflow", "browser-handoff", "local-environment", "comparative-claims"}

MEMORY_V1_FIELDS = ("id", "kind", "status", "summary", "scope", "recorded_at", "sources", "supersedes")
MEMORY_V2_FIELDS = ("claim_class", "limitations", "tags", "related_capabilities", "source_bindings", "applicability",
                    "review", "origin")
TERM_V1_FIELDS = ("id", "term", "definition", "authority", "status")
CAPABILITY_V1_FIELDS = ("id", "name", "description", "status", "sources", "limits")
KNOWLEDGE_V2_FIELDS = ("source_bindings", "applicability", "review", "origin")
BINDING_FIELDS = {"id", "source_ref", "role", "path", "revision", "sha256", "byte_basis", "locator", "use", "receipt"}
RECEIPT_FIELDS = {"command", "observed_at", "tested_revision", "tested_base", "tested_dirty", "tested_patch_sha256",
                  "environment", "outcome", "outputs", "scope", "known_baseline_failures"}
APPLICABILITY_FIELDS = {"conditions", "execution_modes", "environments", "check_bindings"}
REVIEW_FIELDS = {"reviewed_at", "reviewer", "inspected_revision", "record_sha256", "support", "applicability", "rationale"}
ORIGIN_FIELDS = {"task", "work_ref"}
# A blob URL of this repository at a commit names bytes that the local object store may hold.
BLOB_URL = re.compile(r"https://github\.com/Omegapy/OntoKin/blob/([0-9a-f]{40})/([^?#]+)\Z")


class Invalid(ValueError):
    """An actionable workflow-data diagnostic."""


def require(condition: bool, message: str) -> None:
    if not condition:
        raise Invalid(message)


def mapping(value: Any, label: str) -> dict:
    require(isinstance(value, dict), f"{label}: expected an object")
    return value


def sequence(value: Any, label: str, nonempty: bool = False) -> list:
    require(isinstance(value, list), f"{label}: expected an array")
    require(not nonempty or bool(value), f"{label}: must not be empty")
    return value


def text(value: Any, label: str) -> str:
    require(isinstance(value, str) and bool(value.strip()), f"{label}: expected nonempty text")
    return value


def choice(value: Any, values: set[str], label: str) -> str:
    require(isinstance(value, str) and value in values, f"{label}: expected one of {', '.join(sorted(values))}")
    return value


def identifier(value: Any, label: str) -> str:
    require(isinstance(value, str) and bool(IDENTIFIER.fullmatch(value)), f"{label}: invalid identifier")
    return value


def sha(value: Any, label: str, optional: bool = False) -> None:
    require((optional and value is None) or (isinstance(value, str) and bool(SHA.fullmatch(value))),
            f"{label}: expected {'null or ' if optional else ''}40 lowercase hexadecimal characters")


def sha256_value(value: Any, label: str, optional: bool = False) -> None:
    require((optional and value is None) or (isinstance(value, str) and bool(SHA256.fullmatch(value))),
            f"{label}: expected {'null or ' if optional else ''}64 lowercase hexadecimal characters")


def timestamp(value: Any, label: str) -> None:
    raw = text(value, label)
    try:
        parsed = datetime.fromisoformat(raw.replace("Z", "+00:00"))
    except ValueError as exc:
        raise Invalid(f"{label}: invalid ISO timestamp") from exc
    require(parsed.utcoffset() is not None and parsed.utcoffset().total_seconds() == 0,
            f"{label}: expected an explicit UTC timestamp")


def https(value: Any, label: str) -> str:
    raw = text(value, label)
    require(not any(c.isspace() or ord(c) < 32 for c in raw) and "\\" not in raw,
            f"{label}: invalid URL characters")
    try:
        parsed = urlsplit(raw)
        parsed.port
    except ValueError as exc:
        raise Invalid(f"{label}: malformed URL") from exc
    require(parsed.scheme == "https" and bool(parsed.hostname) and parsed.username is None
            and parsed.password is None, f"{label}: expected an HTTPS URL without credentials")
    host = parsed.hostname
    try:
        ipaddress.ip_address(host)
    except ValueError:
        try:
            hostname = host.encode("idna").decode("ascii")
        except UnicodeError as exc:
            raise Invalid(f"{label}: invalid hostname") from exc
        require(len(hostname) <= 253 and all(re.fullmatch(r"[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?", part)
                                            for part in hostname.rstrip(".").split(".")),
                f"{label}: invalid hostname")
    return raw


def safe_relative(value: Any, label: str) -> str:
    """The syntax half of the helper's path confinement; the snapshot checks existence and links."""
    raw = text(value, label)
    require("\\" not in raw and "\x00" not in raw and "?" not in raw and "#" not in raw,
            f"{label}: expected a repository-relative path")
    require(not PurePosixPath(raw).is_absolute() and not any(p in {".", ".."} for p in raw.split("/"))
            and "" not in raw.split("/") and ":" not in raw,
            f"{label}: unsafe repository-relative path")
    return raw


def parse_json(raw: bytes, label: str) -> dict:
    """UTF-8 JSON object with duplicate keys refused, as every workflow record is read."""
    def unique_object(pairs: list[tuple[str, Any]]) -> dict:
        result = {}
        for key, value in pairs:
            require(key not in result, f"{label}: duplicate JSON key {key}")
            result[key] = value
        return result
    try:
        return mapping(json.loads(raw.decode("utf-8"), object_pairs_hook=unique_object), label)
    except (UnicodeError, json.JSONDecodeError) as exc:
        raise Invalid(f"{label}: invalid UTF-8 JSON: {exc}") from exc


def replace_file(target: Path, data: bytes) -> None:
    """Atomic replacement of one file. Two replacements are two operations, never one transaction."""
    import tempfile
    handle, temporary = tempfile.mkstemp(dir=target.parent, prefix=f".{target.name}.", suffix=".tmp")
    try:
        with os.fdopen(handle, "wb") as stream:
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary, target)
    except BaseException:
        if os.path.exists(temporary):
            os.unlink(temporary)
        raise


def closed(value: Any, fields: set[str], label: str) -> dict:
    for key in sorted(set(mapping(value, label)) - fields):
        raise Invalid(f"{label}.{key}: not a field of schema 2")
    return value


def texts(value: Any, label: str) -> list:
    for i, item in enumerate(sequence(value, label)):
        text(item, f"{label}[{i}]")
    return value


def distinct(value: Any, label: str, check: Callable[[Any, str], Any]) -> list:
    items = sequence(value, label)
    for i, item in enumerate(items):
        check(item, f"{label}[{i}]")
    require(len(set(items)) == len(items), f"{label}: repeated value")
    return items


def citation_path(citation: str) -> str | None:
    """The repository path that a citation names, or None for an external URL."""
    if citation.startswith("https://"):
        match = BLOB_URL.fullmatch(citation)
        return match.group(2) if match else None
    return citation.split("#", 1)[0]


def record_digest(record: dict) -> str:
    """Identity of a record without its review, as the review's record_sha256 states it."""
    body = {key: value for key, value in record.items() if key != "review"}
    canonical = json.dumps(body, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def validate_receipt(value: Any, label: str) -> None:
    """Field types of a receipt. Whether it is complete is judged by the audit, not by check."""
    receipt = closed(value, RECEIPT_FIELDS, label)
    for key in ("command", "environment", "scope"):
        if receipt.get(key) is not None:
            text(receipt[key], f"{label}.{key}")
    if receipt.get("observed_at") is not None:
        timestamp(receipt["observed_at"], f"{label}.observed_at")
    for key in ("tested_revision", "tested_base"):
        sha(receipt.get(key), f"{label}.{key}", optional=True)
    sha256_value(receipt.get("tested_patch_sha256"), f"{label}.tested_patch_sha256", optional=True)
    require(type(receipt.get("tested_dirty", False)) is bool, f"{label}.tested_dirty: expected true or false")
    if receipt.get("outcome") is not None:
        choice(receipt["outcome"], OUTCOMES, f"{label}.outcome")
    for i, item in enumerate(sequence(receipt.get("outputs", []), f"{label}.outputs")):
        item = closed(item, {"path", "sha256"}, f"{label}.outputs[{i}]")
        safe_relative(item.get("path"), f"{label}.outputs[{i}].path")
        sha256_value(item.get("sha256"), f"{label}.outputs[{i}].sha256")
    texts(receipt.get("known_baseline_failures", []), f"{label}.known_baseline_failures")


def validate_bindings(value: Any, citations: list, label: str) -> dict[str, dict]:
    bindings: dict[str, dict] = {}
    for i, binding in enumerate(sequence(value, f"{label}.source_bindings")):
        where = f"{label}.source_bindings[{i}]"
        binding = closed(binding, BINDING_FIELDS, where)
        for key in BINDING_FIELDS - {"receipt"}:
            require(key in binding, f"{where}.{key}: required, null when unknown")
        key = identifier(binding["id"], f"{where}.id")
        where = f"{label} binding {key}"
        require(key not in bindings, f"{label}.source_bindings: duplicate binding id {key}")
        reference = text(binding["source_ref"], f"{where}.source_ref")
        require(reference in citations, f"{where}.source_ref: matches no citation of the record")
        choice(binding["role"], ROLES, f"{where}.role")
        choice(binding["use"], USES, f"{where}.use")
        sha(binding["revision"], f"{where}.revision", optional=True)
        sha256_value(binding["sha256"], f"{where}.sha256", optional=True)
        if binding["byte_basis"] is not None:
            choice(binding["byte_basis"], BASES, f"{where}.byte_basis")
        require((binding["sha256"] is None) == (binding["byte_basis"] is None),
                f"{where}: a digest needs its byte basis, and a byte basis its digest")
        require(binding["byte_basis"] != "git_blob" or binding["revision"] is not None,
                f"{where}: a git_blob digest needs the revision of its blob")
        if binding["locator"] is not None:
            text(binding["locator"], f"{where}.locator")
        path = binding["path"]
        if reference.startswith("https://"):
            url = BLOB_URL.fullmatch(reference)
            if path is None:
                require(binding["revision"] is None and binding["sha256"] is None,
                        f"{where}: an external citation without local bytes carries no revision or digest")
            else:
                require(url is not None and path == url.group(2) and binding["revision"] == url.group(1),
                        f"{where}.path: identifies another source than its citation names")
                safe_relative(path, f"{where}.path")
        else:
            require(path == reference.split("#", 1)[0], f"{where}.path: identifies another source than its citation names")
            safe_relative(path, f"{where}.path")
        if "receipt" in binding:
            require(binding["role"] == "receipt", f"{where}.receipt: only a binding with role receipt has one")
            if binding["receipt"] is not None:
                validate_receipt(binding["receipt"], f"{where}.receipt")
                require(binding["revision"] is not None and binding["path"] is not None,
                        f"{where}.revision: a receipt names the commit that publishes it (its evidence location)")
        bindings[key] = binding
    return bindings


def pinned_citations(bindings: dict[str, dict]) -> set[str]:
    """Citations whose historical bytes a binding pins; their paths may be absent from the snapshot."""
    return {b["source_ref"] for b in bindings.values() if b["path"] is not None and b["revision"] is not None}


def validate_applicability(value: Any, bindings: dict[str, dict], label: str) -> None:
    if value is None:
        return
    entry = closed(value, APPLICABILITY_FIELDS, f"{label}.applicability")
    for key in APPLICABILITY_FIELDS:
        require(key in entry, f"{label}.applicability.{key}: required")
    texts(entry["conditions"], f"{label}.applicability.conditions")
    distinct(entry["execution_modes"], f"{label}.applicability.execution_modes",
             lambda item, where: choice(item, EXECUTION_MODES, where))
    texts(entry["environments"], f"{label}.applicability.environments")
    checked = distinct(entry["check_bindings"], f"{label}.applicability.check_bindings", identifier)
    inputs = {key for key, b in bindings.items() if b["use"] in {"input", "both"}}
    for key in checked:
        require(key in bindings, f"{label}.applicability.check_bindings: unknown binding {key}")
    require(set(checked) == inputs,
            f"{label}.applicability.check_bindings: must list exactly the bindings whose use is input or both")


def validate_review(value: Any, label: str) -> None:
    if value is None:
        return
    review = closed(value, REVIEW_FIELDS, f"{label}.review")
    for key in REVIEW_FIELDS:
        require(key in review, f"{label}.review.{key}: required, null when unknown")
    timestamp(review["reviewed_at"], f"{label}.review.reviewed_at")
    if review["reviewer"] is not None:
        text(review["reviewer"], f"{label}.review.reviewer")
    sha(review["inspected_revision"], f"{label}.review.inspected_revision")
    sha256_value(review["record_sha256"], f"{label}.review.record_sha256")
    choice(review["support"], SUPPORT_VERDICTS, f"{label}.review.support")
    choice(review["applicability"], APPLICABILITY_VERDICTS, f"{label}.review.applicability")
    text(review["rationale"], f"{label}.review.rationale")


def validate_origin(value: Any, label: str) -> None:
    if value is None:
        return
    origin = closed(value, ORIGIN_FIELDS, f"{label}.origin")
    require(set(origin) == ORIGIN_FIELDS, f"{label}.origin: expected task and work_ref")
    require(origin["task"] is not None or origin["work_ref"] is not None, f"{label}.origin: use null when both are unknown")
    if origin["task"] is not None:
        identifier(origin["task"], f"{label}.origin.task")
    if origin["work_ref"] is not None:
        reference = text(origin["work_ref"], f"{label}.origin.work_ref")
        if reference.startswith("https://"):
            https(reference, f"{label}.origin.work_ref")
        else:
            safe_relative(reference.split("#", 1)[0], f"{label}.origin.work_ref")


def validate_entry_v2(entry: dict, label: str, citations: list, v1_fields: tuple, v2_fields: tuple) -> dict[str, dict]:
    """Shared rules of a version-2 memory record or knowledge entry; returns its bindings by ID."""
    closed(entry, set(v1_fields) | set(v2_fields), label)
    for key in v2_fields:
        require(key in entry, f"{label}.{key}: required in schema 2, null or empty when unknown")
    bindings = validate_bindings(entry["source_bindings"], citations, label)
    validate_applicability(entry["applicability"], bindings, label)
    validate_review(entry["review"], label)
    validate_origin(entry["origin"], label)
    return bindings


def validate_memory_v2(record: dict, label: str) -> dict[str, dict]:
    bindings = validate_entry_v2(record, label, record.get("sources") if isinstance(record.get("sources"), list) else [],
                                 MEMORY_V1_FIELDS, MEMORY_V2_FIELDS)
    choice(record["claim_class"], CLAIM_CLASSES, f"{label}.claim_class")
    if record["limitations"] is not None:
        texts(record["limitations"], f"{label}.limitations")
    distinct(record["tags"], f"{label}.tags", lambda item, where: choice(item, TAGS, where))
    distinct(record["related_capabilities"], f"{label}.related_capabilities", identifier)
    return bindings


def validate_knowledge_v2(entry: dict, label: str, citation_field: str, v1_fields: tuple) -> dict[str, dict]:
    citations = entry.get(citation_field) if isinstance(entry.get(citation_field), list) else []
    return validate_entry_v2(entry, label, citations, v1_fields, KNOWLEDGE_V2_FIELDS)


def validate_links(memory: dict, knowledge: dict) -> None:
    """Rules that join the two catalogs of one snapshot."""
    require(memory.get("schema_version") == knowledge.get("schema_version"),
            f"catalog_inconsistent: memory has schema_version {memory.get('schema_version')} and knowledge "
            f"{knowledge.get('schema_version')}; both catalogs of one snapshot use the same version")
    if memory["schema_version"] < 2:
        return
    capabilities = {item.get("id") for item in knowledge.get("capabilities", []) if isinstance(item, dict)}
    for record in memory.get("records", []):
        for name in record.get("related_capabilities", []):
            require(name in capabilities,
                    f"catalog_inconsistent: memory {record.get('id')}.related_capabilities names unknown capability {name}")


# --- Git and snapshots -------------------------------------------------------------------------

AUDIT_SCHEMA = "ontokin.memory-audit/1"
AUDIT_NOTICE = ("Assessments are computed from the named snapshot and written nowhere. A matching digest identifies bytes and "
                "proves no claim; a review is checked for presence and binding, not for correct reasoning.")
REGULAR_MODES = {"100644", "100755"}
LFS_POINTER = b"version https://git-lfs.github.com/spec/v1"


def git_environment() -> dict[str, str]:
    """The caller's GIT_ variables name other repositories or objects; a missing object is never fetched."""
    environment = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
    environment.update(GIT_NO_LAZY_FETCH="1", GIT_TERMINAL_PROMPT="0")
    return environment


def run_git(root: Path, *args: str, timeout: int = 30) -> subprocess.CompletedProcess | None:
    """The one entry point for Git: local reads only, no optional locks, no transport protocol, no lazy fetch."""
    try:
        return subprocess.run(["git", "--no-optional-locks", "-c", "core.fsmonitor=false", "-c", "protocol.allow=never",
                               "-C", str(root), *args], capture_output=True, timeout=timeout, env=git_environment())
    except (OSError, subprocess.SubprocessError):
        return None


class GitObjects:
    """Read-only access to the local object store of one checkout; a missing object is reported, not fetched."""

    def __init__(self, root: Path):
        self.root = root
        self.trees: dict[str, dict[str, tuple[str, str]] | None] = {}
        self.blobs: dict[tuple[str, str], tuple[str, bytes | None, str | None]] = {}
        self._store: dict | None = None

    def store(self) -> dict:
        """Whether the local object store is shallow or partial, so that an absent commit can be read correctly."""
        if self._store is None:
            def output(*args: str) -> str:
                done = run_git(self.root, *args, timeout=10)
                return done.stdout.decode("utf-8", "replace").strip() if done is not None and done.returncode == 0 else ""
            promisors = [line for line in output("config", "--get-regexp", r"^remote\..*\.promisor$").splitlines() if line.endswith(" true")]
            self._store = {"shallow": output("rev-parse", "--is-shallow-repository") == "true",
                           "partial": bool(promisors or output("config", "--get", "extensions.partialclone"))}
        return self._store

    def explain_missing(self) -> str:
        store = self.store()
        if store["shallow"] or store["partial"]:
            return "the local repository is " + " and ".join(name for name in ("shallow", "partial") if store[name])
        return "the local repository is neither shallow nor partial, so the pinned object may never have existed here"

    def commit_available(self, revision: str) -> bool:
        done = run_git(self.root, "cat-file", "-e", f"{revision}^{{commit}}")
        return done is not None and done.returncode == 0

    def tree(self, revision: str) -> dict[str, tuple[str, str]] | None:
        """Path to (mode, object) for one commit, or None when the commit or a tree is not held locally."""
        if revision not in self.trees:
            listing = None
            if self.commit_available(revision):
                done = run_git(self.root, "ls-tree", "-r", "-z", "--full-tree", revision)
                if done is not None and done.returncode == 0:
                    listing = {}
                    for item in done.stdout.split(b"\0"):
                        if item:
                            meta, path = item.split(b"\t", 1)
                            mode, _, oid = meta.decode("ascii").split(" ")
                            listing[path.decode("utf-8", "surrogateescape")] = (mode, oid)
            self.trees[revision] = listing
        return self.trees[revision]

    def read(self, revision: str, path: str) -> tuple[str, bytes | None, str | None]:
        """("ok", bytes, None) or a status absent, not_regular, too_large or unavailable with its explanation."""
        if (revision, path) not in self.blobs:
            self.blobs[(revision, path)] = self._read(revision, path)
        return self.blobs[(revision, path)]

    def _read(self, revision: str, path: str) -> tuple[str, bytes | None, str | None]:
        tree = self.tree(revision)
        if tree is None:
            return "unavailable", None, f"commit {revision} is not in the local object store ({self.explain_missing()}); nothing was fetched"
        entry = tree.get(path)
        if entry is None:
            return "absent", None, f"{path} does not exist at {revision}"
        mode, oid = entry
        if mode not in REGULAR_MODES:
            return "not_regular", None, f"{path} at {revision} is not a regular file (mode {mode})"
        size = run_git(self.root, "cat-file", "-s", oid)
        if size is None or size.returncode != 0:
            return "unavailable", None, f"object {oid} of {path} at {revision} is not in the local object store; nothing was fetched"
        if int(size.stdout.strip() or 0) > LIMIT:
            return "too_large", None, f"{path} at {revision} exceeds the {LIMIT}-byte input limit and was not read"
        blob = run_git(self.root, "cat-file", "blob", oid)
        if blob is None or blob.returncode != 0:
            return "unavailable", None, f"object {oid} of {path} at {revision} is not in the local object store; nothing was fetched"
        return "ok", blob.stdout, None


class WorkingTree:
    """The checkout's files as they are: a provisional snapshot."""

    kind, basis, immutable = "working_tree", "working_tree", False

    def __init__(self, root: Path, objects: GitObjects | None = None):
        self.root = root.resolve()
        self.objects = objects or GitObjects(self.root)

    def locate(self, raw: str, label: str) -> Path:
        target = self.root.joinpath(*PurePosixPath(safe_relative(raw, label)).parts)
        require(target.resolve().is_relative_to(self.root), f"{label}: path escapes repository")
        return target

    def read(self, raw: str, label: str = "path") -> tuple[str, bytes | None, str | None]:
        target = self.locate(raw, label)
        if not target.is_file():
            return "absent", None, f"{raw} is absent from the working tree"
        if target.stat().st_size > LIMIT:
            return "too_large", None, f"{raw} exceeds the {LIMIT}-byte input limit and was not read"
        return "ok", target.read_bytes(), None

    def head(self) -> str | None:
        if not hasattr(self, "_head"):
            done = run_git(self.root, "rev-parse", "--verify", "--quiet", "HEAD^{commit}", timeout=10)
            self._head = done.stdout.decode("ascii", "replace").strip() if done is not None and done.returncode == 0 else None
        return self._head

    def exists(self, raw: str) -> bool:
        return self.locate(raw, raw).is_file()

    def git_state(self) -> tuple[set[str], set[str]] | None:
        """Paths that Git reports as changed or untracked, and paths whose index flags hide changes from Git."""
        if not hasattr(self, "_state"):
            status = run_git(self.root, "status", "--porcelain=v1", "-z", "--untracked-files=all", timeout=30)
            flags = run_git(self.root, "ls-files", "-v", "-z", timeout=30)
            if status is None or status.returncode != 0 or flags is None or flags.returncode != 0:
                self._state = None
            else:
                changed, items = set(), status.stdout.split(b"\0")
                index = 0
                while index < len(items):
                    item = items[index]
                    if len(item) > 3:
                        changed.add(item[3:].decode("utf-8", "surrogateescape"))
                        if item[:1] in {b"R", b"C"} and index + 1 < len(items):
                            index += 1
                            changed.add(items[index].decode("utf-8", "surrogateescape"))
                    index += 1
                hidden = {item[2:].decode("utf-8", "surrogateescape") for item in flags.stdout.split(b"\0")
                          if len(item) > 2 and (item[:1].islower() or item[:1] == b"S")}
                self._state = (changed, hidden)
        return self._state

    def unmodified(self, raw: str) -> bool:
        """Git reports no change for this tracked path and no index flag (assume-unchanged, skip-worktree) hides one."""
        state = self.git_state()
        return state is not None and raw not in state[0] and raw not in state[1]

    def current(self, raw: str, basis: str) -> tuple[str, bytes | None, str | None, str | None]:
        """Current bytes of a path on the recorded basis: (status, bytes, basis of those bytes, note).

        For a git_blob digest an unmodified tracked file is compared through its blob at HEAD, so that a line-ending
        or filter conversion of the checkout is not reported as a change. A file that Git reports as changed or
        untracked is compared as it is."""
        status, data, explanation = self.read(raw)
        if status != "ok" or basis != "git_blob":
            return status, data, "working_tree", explanation
        head = self.head()
        if head is not None and self.unmodified(raw):
            entry = (self.objects.tree(head) or {}).get(raw)
            if entry is not None and entry[0] in REGULAR_MODES:
                blob_status, blob, blob_explanation = self.objects.read(head, raw)
                if blob_status == "ok":
                    return "ok", blob, "git_blob", f"compared with the blob at HEAD {head}, which Git reports unchanged in the working tree"
        if head is not None:
            return "ok", data, "git_blob", "Git reports the working-tree file as changed or untracked, so its bytes are compared as they are"
        return "ok", data, "working_tree", explanation

    def describe(self) -> dict:
        def output(*args: str) -> str | None:
            done = run_git(self.root, *args, timeout=10)
            return done.stdout.decode("utf-8", "replace").strip() if done is not None and done.returncode == 0 else None
        head = output("rev-parse", "HEAD")
        status = output("status", "--porcelain", "--untracked-files=normal") if head else None
        state = self.git_state() if head else None
        return {"snapshot_kind": "working_tree", "provisional": True, "head": head,
                "branch": output("symbolic-ref", "--quiet", "--short", "HEAD") if head else None,
                "dirty": bool(status) if status is not None else None,
                "paths_with_hiding_index_flags": sorted(state[1]) if state else [],
                "object_store": self.objects.store() if head else None,
                "note": "Provisional: the files of the working tree, committed or not."}


class CommitSnapshot:
    """One locally available commit, read from Git objects only."""

    kind, basis, immutable = "commit", "git_blob", True

    def __init__(self, root: Path, revision: Any, objects: GitObjects | None = None):
        sha(revision, "--ref")
        self.root = root.resolve()
        self.revision = revision
        self.objects = objects or GitObjects(self.root)
        require(self.objects.tree(revision) is not None,
                f"--ref {revision}: the commit is not available in the local object store; nothing was fetched")

    def entry(self, raw: str) -> tuple[str, str] | None:
        return self.objects.tree(self.revision).get(raw)

    def is_file(self, raw: str) -> bool:
        entry = self.entry(raw)
        return entry is not None and entry[0] in REGULAR_MODES

    def exists(self, raw: str) -> bool:
        return self.is_file(raw)

    def is_dir(self, raw: str) -> bool:
        return any(path.startswith(raw + "/") for path in self.objects.tree(self.revision))

    def read(self, raw: str, label: str = "path") -> tuple[str, bytes | None, str | None]:
        return self.objects.read(self.revision, safe_relative(raw, label))

    def current(self, raw: str, basis: str) -> tuple[str, bytes | None, str | None, str | None]:
        status, data, explanation = self.read(raw)
        return status, data, "git_blob", explanation

    def read_bytes(self, raw: str, label: str) -> bytes:
        status, data, explanation = self.read(raw, label)
        require(status == "ok", f"{label}: {explanation}")
        return data

    def describe(self) -> dict:
        return {"snapshot_kind": "commit", "provisional": False, "revision": self.revision, "object_store": self.objects.store(),
                "note": "Both catalogs and every current-applicability input were read from this commit's Git objects."}


# --- Source bindings: byte checks ---------------------------------------------------------------

def diagnostic(code: str, source: str | None, explanation: str) -> dict:
    return {"code": code, "source": source, "explanation": explanation}


def compare_bytes(binding: dict, data: bytes, data_basis: str) -> str:
    """match, differs (same basis) or basis_differs. A digest is compared only with bytes of its own basis."""
    if hashlib.sha256(data).hexdigest() == binding["sha256"]:
        return "match"
    return "differs" if binding["byte_basis"] == data_basis else "basis_differs"


def check_binding(binding: dict, snapshot) -> dict:
    """Identity checks of one binding at the snapshot; the evidence and input states it supports."""
    label = f"{binding['id']} ({binding['path'] or binding['source_ref']})"
    result = {"id": binding["id"], "source_ref": binding["source_ref"], "role": binding["role"], "use": binding["use"],
              "path": binding["path"], "revision": binding["revision"], "byte_basis": binding["byte_basis"],
              "evidence": None, "input": None, "immutable": None, "lfs_pointer": False, "compared": None, "diagnostics": []}
    wants_evidence = binding["use"] in {"evidence", "both"}
    wants_input = binding["use"] in {"input", "both"}
    issues = result["diagnostics"]
    if binding["path"] is None:
        issues.append(diagnostic("external_uninspected", label, "External citation without local bytes; the offline checker "
                                 "does not inspect it and never fetches it."))
        result["evidence"] = "uninspected" if wants_evidence else None
        result["input"] = "uninspected" if wants_input else None
        return result
    if binding["sha256"] is None:
        issues.append(diagnostic("digest_unrecorded", label, "No digest with a byte basis is recorded, so no byte match can be reported."))
        result["evidence"] = "unverified" if wants_evidence else None
        result["input"] = "unknown" if wants_input else None
        return result
    if wants_evidence:
        if binding["revision"] is not None:
            status, data, explanation = snapshot.objects.read(binding["revision"], binding["path"])
            basis, immutable = "git_blob", True
        else:
            status, data, basis, explanation = snapshot.current(binding["path"], binding["byte_basis"])
            immutable = snapshot.immutable
        if status == "unavailable":
            issues.append(diagnostic("pinned_source_unavailable", label, f"{explanation}. The claim is not disproved."))
            result["evidence"] = "unavailable"
        elif status in {"absent", "not_regular"} and binding["revision"] is not None:
            issues.append(diagnostic("evidence_mismatch", label, f"The pinned revision holds no regular file at this path: {explanation}."))
            result["evidence"] = "mismatch"
        elif status in {"absent", "not_regular"}:
            issues.append(diagnostic("missing_at_target", label, f"{explanation}; no revision is pinned for this evidence."))
            result["evidence"] = "unavailable"
        elif status == "too_large":
            issues.append(diagnostic("input_too_large", label, explanation))
            result["evidence"] = "unverified"
        else:
            outcome = compare_bytes(binding, data, basis)
            result["lfs_pointer"] = data.startswith(LFS_POINTER)
            if result["lfs_pointer"]:
                issues.append(diagnostic("lfs_pointer_only", label, "The bound bytes are a Git LFS pointer, not its payload; the payload "
                                         "is not verified, so this binding supports no claim and is no receipt."))
                result["pointer_matches"] = outcome == "match"
            if result["lfs_pointer"] and outcome == "match":
                result["evidence"] = "unverified"
            elif outcome == "match":
                result["evidence"], result["immutable"] = "verified", immutable
            elif outcome == "differs":
                issues.append(diagnostic("evidence_mismatch", label, f"The retained {basis} bytes do not match the recorded SHA-256."))
                result["evidence"] = "mismatch"
            else:
                issues.append(diagnostic("basis_differs", label, f"The recorded digest is of {binding['byte_basis']} bytes and the "
                                         f"available {basis} bytes differ; a conversion can cause this, so neither a match nor a change is reported."))
                result["evidence"] = "unverified"
    if not wants_input and not snapshot.exists(binding["path"]) and not any(d["code"] == "missing_at_target" for d in issues):
        issues.append(diagnostic("missing_at_target", label, f"{binding['path']} is absent at the target"
                                 + (f"; its pinned bytes at {binding['revision']} remain the evidence" if binding["revision"] else "") + "."))
    if wants_input:
        status, data, basis, explanation = snapshot.current(binding["path"], binding["byte_basis"])
        if status == "ok" and explanation:
            result["compared"] = explanation
        if status == "ok" and data.startswith(LFS_POINTER) and not result["lfs_pointer"]:
            result["lfs_pointer"] = True
            issues.append(diagnostic("lfs_pointer_only", label, "The current bytes are a Git LFS pointer; only the pointer is compared."))
        if status in {"absent", "not_regular"}:
            issues.append(diagnostic("missing_at_target", label, f"{explanation}."))
            result["input"] = "missing"
        elif status == "too_large":
            issues.append(diagnostic("input_too_large", label, explanation))
            result["input"] = "unknown"
        elif status == "unavailable":
            issues.append(diagnostic("pinned_source_unavailable", label, f"{explanation}."))
            result["input"] = "unknown"
        else:
            outcome = compare_bytes(binding, data, basis)
            if outcome == "match":
                result["input"] = "matches"
            elif outcome == "differs":
                issues.append(diagnostic("source_changed", label, f"The current bytes ({basis} basis) differ from the reviewed version."))
                result["input"] = "changed"
            else:
                issues.append(diagnostic("basis_differs", label, f"The recorded digest is of {binding['byte_basis']} bytes and the "
                                         f"snapshot gives {basis} bytes that differ; a conversion can cause this, so neither a match "
                                         "nor a change is reported."))
                result["input"] = "unknown"
    return result


def coverage(citations: list, bindings: list, checks: list[dict]) -> dict:
    bound = {b["source_ref"] for b in bindings}
    verified = sum(1 for c in checks if c["path"] is not None and c["evidence"] in {None, "verified"} and c["input"] in {None, "matches"}
                   and (c["evidence"] is not None or c["input"] is not None))
    return {"citations": len(citations), "bound_citations": len(bound & set(citations)), "bindings": len(bindings),
            "verified_bindings": verified, "unbound_citations": [c for c in citations if c not in bound]}


# --- Computed assessments -----------------------------------------------------------------------

RECEIPT_REQUIRED = ("command", "observed_at", "environment", "outcome", "scope")


def receipt_gaps(receipt: Any) -> list[str]:
    """The contents that an execution claim needs and this receipt does not give."""
    if not isinstance(receipt, dict):
        return ["receipt"]
    gaps = [key for key in RECEIPT_REQUIRED if not receipt.get(key)]
    clean = receipt.get("tested_revision") is not None and not receipt.get("tested_dirty")
    dirty = (receipt.get("tested_dirty") is True and receipt.get("tested_base") is not None
             and receipt.get("tested_patch_sha256") is not None)
    if not (clean or dirty):
        gaps.append("tested code identity")
    elif receipt.get("tested_revision") is not None and (receipt.get("tested_base") is not None or receipt.get("tested_patch_sha256") is not None):
        gaps.append("one tested code identity (a commit, or a base with its patch, not both)")
    if not receipt.get("outputs"):
        gaps.append("outputs")
    if not isinstance(receipt.get("known_baseline_failures"), list):
        gaps.append("known_baseline_failures")
    return gaps


def entries(memory: dict, knowledge: dict):
    """Every assessed entry as (kind, record, citations); relationships carry no bindings and are not assessed."""
    for record in memory["records"]:
        yield "memory", record, record["sources"]
    for term in knowledge["terms"]:
        yield "term", term, term["authority"]
    for capability in knowledge["capabilities"]:
        yield "capability", capability, capability["sources"]


def successors(memory: dict) -> dict[str, list[str]]:
    """The computed reverse of supersedes; no catalog stores it."""
    result: dict[str, list[str]] = {}
    for record in memory["records"]:
        if record.get("supersedes"):
            result.setdefault(record["supersedes"], []).append(record["id"])
    return {key: sorted(value) for key, value in result.items()}


def reverse_map(memory: dict, knowledge: dict) -> dict:
    """Which entries a path or a capability ID affects, computed from the catalogs on each run."""
    paths: dict[str, set[str]] = {}
    capabilities: dict[str, set[str]] = {}
    for kind, record, citations in entries(memory, knowledge):
        key = f"{kind}:{record['id']}"
        for citation in citations:
            path = citation_path(citation)
            if path:
                paths.setdefault(path, set()).add(key)
        for binding in record.get("source_bindings") or []:
            if binding["path"]:
                paths.setdefault(binding["path"], set()).add(key)
        for name in record.get("related_capabilities") or []:
            capabilities.setdefault(name, set()).add(key)
        if kind == "capability":
            capabilities.setdefault(record["id"], set()).add(key)
    return {"paths": {k: sorted(v) for k, v in sorted(paths.items())},
            "capabilities": {k: sorted(v) for k, v in sorted(capabilities.items())}}


def assess_entry(kind: str, record: dict, citations: list, snapshot, later: dict[str, list[str]], mode: str | None = None) -> dict:
    """Historical support, current applicability, retention and diagnostics of one entry at one snapshot."""
    key = record["id"]
    bindings = record.get("source_bindings") or []
    checks = [check_binding(binding, snapshot) for binding in bindings]
    review = record.get("review")
    applicability = record.get("applicability")
    status = record.get("status")
    claim_class = record.get("claim_class") if kind == "memory" else None
    issues = [item for check in checks for item in check["diagnostics"]]
    evidence = [check for check in checks if check["evidence"] is not None]
    digested = [check for binding, check in zip(bindings, checks) if binding["path"] is not None and binding["sha256"] is not None]

    if not digested:
        identity = "not_performed"
    elif any(c["evidence"] == "mismatch" or c["input"] == "changed" for c in digested):
        identity = "failed"
    elif all(c["evidence"] in {None, "verified"} and c["input"] in {None, "matches"} for c in digested):
        identity = "passed"
    else:
        identity = "partial"

    review_problem = None
    if review is not None:
        if record_digest(record) != review["record_sha256"]:
            review_problem = "the record changed after its review, so the recorded judgment no longer covers it"
        elif datetime.fromisoformat(review["reviewed_at"].replace("Z", "+00:00")) > datetime.now(timezone.utc):
            review_problem = f"the review is dated {review['reviewed_at']}, after the time of this assessment"
        elif not snapshot.objects.commit_available(review["inspected_revision"]):
            review_problem = (f"the review's inspected revision {review['inspected_revision']} is not in the local object store "
                              f"({snapshot.objects.explain_missing()})")

    receipt = None
    if claim_class == "execution_result":
        for binding, check in zip(bindings, checks):
            if (binding["role"] == "receipt" and binding["revision"] is not None and check["evidence"] == "verified"
                    and check["immutable"] and not check["lfs_pointer"] and not receipt_gaps(binding.get("receipt"))):
                receipt = binding
                break
        if receipt is None:
            gaps = sorted({gap for b in bindings if b["role"] == "receipt" for gap in receipt_gaps(b.get("receipt"))})
            issues.append(diagnostic("receipt_required", key, "An execution_result claim needs a receipt binding pinned to the commit "
                                     "that publishes it, whose bytes (not an LFS pointer) match there and that gives every required content"
                                     + (f"; missing: {', '.join(gaps)}" if gaps else "; none is bound") + "."))

    if not digested:
        support = "unverified"
        issues.append(diagnostic("legacy_unverified", key, "No binding ties a citation to identified bytes, so neither support nor "
                                 "applicability is established; the record is endorsed only as far as its status says."))
    elif any(c["evidence"] == "mismatch" for c in evidence):
        support = "mismatch"
    elif any(c["evidence"] == "unavailable" for c in evidence):
        support = "unavailable"
    else:
        verified = bool(evidence) and all(c["evidence"] == "verified" for c in evidence)
        if review is None:
            support = "unverified"
            issues.append(diagnostic("review_required", key, "Bindings exist, but no recorded review judges whether the bound "
                                     "evidence supports the claim; matching bytes alone are no support."))
        elif review_problem is not None:
            support = "unverified"
            issues.append(diagnostic("review_required", key, f"The recorded review cannot be used: {review_problem}."))
        elif claim_class == "legacy_unclassified":
            support = "unverified"
            issues.append(diagnostic("review_required", key, "The claim has no reviewed classification."))
        elif claim_class == "execution_result" and receipt is None:
            support = "unverified"
        elif review["support"] == "supported" and verified:
            support = "supported"
        elif review["support"] == "context_only" and verified:
            support = "context_only"
        else:
            support = "unverified"
            if review["support"] != "insufficient":
                issues.append(diagnostic("review_required", key, "The review's verdict rests on evidence bindings that are not all "
                                         "verified at this snapshot, or on none."))

    later_records = later.get(key, []) if kind == "memory" else []
    target = None
    lifecycle = kind != "capability"
    if lifecycle and status in {"historical", "superseded"}:
        current = "historical_only"
    elif lifecycle and status in {"proposed", "unresolved"}:
        current = "unknown"
    elif review is None:
        current = "unknown"
    elif review_problem is not None:
        current = "needs_review"
        issues.append(diagnostic("review_required", key, f"The recorded applicability verdict cannot be used: {review_problem}."))
    elif review["applicability"] in {"historical_only", "not_applicable"}:
        current = review["applicability"]
    elif review["applicability"] == "needs_review":
        current = "needs_review"
        issues.append(diagnostic("review_required", key, "The recorded review leaves current applicability open."))
    else:
        problems = []
        if support not in {"supported", "context_only"}:
            problems.append(f"its historical support is {support}, so no applicability rests on it")
        if later_records:
            problems.append(f"it is superseded by {', '.join(later_records)}")
        if support == "mismatch":
            problems.append("its retained evidence no longer matches")
        declared = set((applicability or {}).get("check_bindings") or [])
        inputs = [check for check in checks if check["id"] in declared]
        if not inputs:
            problems.append("it declares no input whose current version can be checked")
        changed = [check["id"] for check in inputs if check["input"] != "matches"]
        modes = (applicability or {}).get("execution_modes") or []
        if mode is not None and modes and mode not in modes:
            current = "not_applicable"
        elif problems or changed:
            current = "needs_review"
            explanation = "; ".join(problems + ([f"inputs {', '.join(changed)} do not match the reviewed version"] if changed else []))
            issues.append(diagnostic("review_required", key, f"The review's current verdict no longer applies: {explanation}."))
        else:
            current = "reviewed_current"
            description = snapshot.describe()
            target = {"snapshot_kind": description["snapshot_kind"],
                      "revision": description.get("revision") or description.get("head"),
                      "provisional": description["provisional"], "reviewed_at": review["reviewed_at"],
                      "inspected_revision": review["inspected_revision"],
                      "conditions": applicability["conditions"], "execution_modes": modes,
                      "environments": applicability["environments"], "checked_bindings": sorted(declared)}

    if not evidence or any(c["evidence"] != "verified" or c["lfs_pointer"] for c in evidence):
        retention = "unconfirmed"
    elif all(c["immutable"] for c in evidence):
        retention = "retained"
    else:
        retention = "local_only"

    execution = None
    if claim_class == "execution_result":
        execution = {"receipt_binding": receipt["id"] if receipt else None, "observed": None}
        if receipt is not None and support == "supported":
            body = receipt["receipt"]
            execution["observed"] = {"outcome_source": "the receipt object recorded in the catalog; the helper verified only the "
                                                       "receipt file's bytes at its pinned commit, not the outcome inside it and not "
                                                       "the outputs or digests that the receipt lists",
                                     "outcome": body["outcome"], "passing": body["outcome"] == "passed",
                                     "observed_at": body["observed_at"], "tested_revision": body["tested_revision"],
                                     "tested_base": body["tested_base"], "tested_dirty": body["tested_dirty"],
                                     "evidence_revision": receipt["revision"], "evidence_path": receipt["path"]}

    return {"key": f"{kind}:{key}", "kind": kind, "id": key, "status": status, "claim_class": claim_class,
            "coverage": coverage(citations, bindings, checks), "historical_support": support, "identity_check": identity,
            "current_applicability": current, "applicability_target": target, "retention": retention, "execution": execution,
            "navigation": {"predecessor": record.get("supersedes"), "successors": later_records} if kind == "memory" else None,
            "sources": list(citations), "source_bindings": json.loads(json.dumps(bindings)),
            "review": json.loads(json.dumps(review)),
            "binding_checks": [{k: v for k, v in check.items() if k != "diagnostics"} for check in checks], "diagnostics": issues}


def assess(memory: dict, knowledge: dict, snapshot, mode: str | None = None) -> list[dict]:
    later = successors(memory)
    return [assess_entry(kind, record, citations, snapshot, later, mode) for kind, record, citations in entries(memory, knowledge)]


def audit(memory: dict, knowledge: dict, snapshot, catalogs: dict, paths: tuple = (), capabilities: tuple = (),
          notice: str = "") -> dict:
    """The memory-audit report. It reads the snapshot and writes nothing."""
    for i, path in enumerate(paths):
        safe_relative(path, f"memory-audit.path[{i}]")
    for i, name in enumerate(capabilities):
        identifier(name, f"memory-audit.capability[{i}]")
    results = assess(memory, knowledge, snapshot)
    links = reverse_map(memory, knowledge)
    selection = None
    if paths or capabilities:
        keys = {key for path in paths for key in links["paths"].get(path, [])}
        keys |= {key for name in capabilities for key in links["capabilities"].get(name, [])}
        results = [result for result in results if result["key"] in keys]
        selection = {"paths": list(paths), "capabilities": list(capabilities), "matched": len(results)}
    counts = {name: dict(sorted(Counter(r[name] for r in results).items()))
              for name in ("historical_support", "current_applicability", "retention", "identity_check")}
    return {"output_schema": AUDIT_SCHEMA, "snapshot": snapshot.describe(), "catalog_schema_version": memory["schema_version"],
            "catalogs": catalogs, "filter": selection, "records": results,
            "totals": {"entries": dict(sorted(Counter(r["kind"] for r in results).items())),
                       "relationships_not_assessed": len(knowledge["relationships"]),
                       **counts,
                       "diagnostics": dict(sorted(Counter(d["code"] for r in results for d in r["diagnostics"]).items())),
                       "entries_with_diagnostics": sum(1 for r in results if r["diagnostics"])},
            "reverse_map": links, "notice": " ".join(part for part in (notice, AUDIT_NOTICE) if part)}


# --- Migration: an explicit write command; no read command calls it -------------------------------

MIGRATION_SCHEMA = "ontokin.memory-migration/1"
COMPARISON_SCHEMA = "ontokin.memory-migration-comparison/1"
MAPPING_DOCUMENT = "docs/workflow/MEMORY-SCHEMA-MAPPING.md"
DEFAULT_REASONS = {
    "claim_class": ("legacy_unclassified", "No classification was reviewed."),
    "limitations": (None, "Not assessed; an empty list would claim a review that did not take place."),
    "tags": ([], "No tag was assigned."),
    "related_capabilities": ([], "No capability link was reviewed."),
    "source_bindings": ([], "No binding was added; a binding is added only after its bound version is inspected."),
    "applicability": (None, "Unknown; nothing is invented."),
    "review": (None, "No review took place."),
    "origin": (None, "The actual task and work reference were not established; nothing is invented."),
}


def serialize(document: dict) -> bytes:
    """The catalogs' own format: two-space indentation and a final newline; key and record order are kept."""
    return (json.dumps(document, indent=2, ensure_ascii=False) + "\n").encode("utf-8")


def migrate_entry(entry: dict, fields: tuple) -> tuple[dict, list[dict]]:
    migrated = dict(entry)
    added = []
    for field in fields:
        if field not in migrated:
            value, reason = DEFAULT_REASONS[field]
            migrated[field] = json.loads(json.dumps(value))
            added.append({"field": field, "value": value, "reason": reason})
    return migrated, added


def migrate(memory: dict, knowledge: dict) -> tuple[dict, dict, list[dict]]:
    """Version-2 candidates of both catalogs and, for each entry, what was carried over and what was added."""
    report = []

    def catalog(document: dict, groups: dict[str, tuple]) -> dict:
        result = {}
        for key, value in document.items():
            if key == "schema_version":
                result[key] = 2
            elif key in groups:
                items = []
                for item in value:
                    fields, v1 = groups[key]
                    migrated, added = migrate_entry(item, fields)
                    report.append({"catalog": "memory" if key == "records" else "knowledge", "group": key, "id": item["id"],
                                   "carried_over": [f for f in item if f in v1],
                                   "other_fields_kept": [f for f in item if f not in v1], "added": added})
                    items.append(migrated)
                result[key] = items
            else:
                result[key] = json.loads(json.dumps(value))
        return result

    new_memory = catalog(memory, {"records": (MEMORY_V2_FIELDS, MEMORY_V1_FIELDS)})
    new_knowledge = catalog(knowledge, {"terms": (KNOWLEDGE_V2_FIELDS, TERM_V1_FIELDS),
                                        "capabilities": (KNOWLEDGE_V2_FIELDS, CAPABILITY_V1_FIELDS)})
    return new_memory, new_knowledge, report


def mapping_report(inputs: dict, memory: dict, knowledge: dict, contract: dict) -> tuple[bytes, bytes, dict]:
    new_memory, new_knowledge, entries_report = migrate(memory, knowledge)
    outputs = {"memory": serialize(new_memory), "knowledge": serialize(new_knowledge)}
    report = {"output_schema": MIGRATION_SCHEMA, "contract": contract, "inputs": inputs,
              "outputs": {name: {"sha256": hashlib.sha256(data).hexdigest(), "bytes": len(data), "schema_version": 2}
                          for name, data in outputs.items()},
              "changed": any(outputs[name] != inputs[name]["bytes_read"] for name in outputs),
              "entries": entries_report,
              "relationships": {"count": len(knowledge.get("relationships", [])),
                                "carried_over": ["subject", "relation", "object", "source"], "added": []},
              "notice": ("Candidate only until it is written with the expected input digests. The migration keeps every "
                         "version-1 field and value in its order, adds only the conservative defaults of the contract, and "
                         "verifies, classifies, binds or reviews nothing.")}
    for name in ("memory", "knowledge"):
        report["inputs"][name] = {k: v for k, v in inputs[name].items() if k != "bytes_read"}
    return outputs["memory"], outputs["knowledge"], report


def compare_catalogs(old_memory: dict, old_knowledge: dict, new_memory: dict, new_knowledge: dict) -> dict:
    """Identity and substantive content of the baseline catalogs, entry by entry, in the compared catalogs."""
    differences = []

    def entries_of(document: dict, group: str) -> dict:
        result = {}
        for i, item in enumerate(sequence(document.get(group, []), f"{group}")):
            key = identifier(mapping(item, f"{group}[{i}]").get("id"), f"{group}[{i}].id")
            require(key not in result, f"{group}: duplicate id {key}")
            result[key] = item
        return result

    sections = {}
    for name, old_doc, new_doc, group, fields in (
            ("memory", old_memory, new_memory, "records", MEMORY_V1_FIELDS),
            ("terms", old_knowledge, new_knowledge, "terms", TERM_V1_FIELDS),
            ("capabilities", old_knowledge, new_knowledge, "capabilities", CAPABILITY_V1_FIELDS)):
        old_items, new_items = entries_of(old_doc, group), entries_of(new_doc, group)
        unchanged = 0
        for key, item in old_items.items():
            if key not in new_items:
                differences.append({"section": name, "id": key, "field": None, "difference": "missing in the compared catalog"})
                continue
            changed = [field for field in fields if item.get(field) != new_items[key].get(field)]
            for field in changed:
                differences.append({"section": name, "id": key, "field": field, "baseline": item.get(field),
                                    "compared": new_items[key].get(field)})
            unchanged += not changed
        order = [key for key in new_items if key in old_items] == list(old_items)
        if not order:
            differences.append({"section": name, "id": None, "field": None, "difference": "the order of entries changed"})
        sections[name] = {"baseline": len(old_items), "unchanged": unchanged, "added": sorted(set(new_items) - set(old_items)),
                          "order_kept": order, "compared_fields": list(fields)}
    def relation(r: Any) -> tuple:
        r = mapping(r, "relationships[]")
        return tuple(text(r.get(field), f"relationship.{field}") for field in ("subject", "relation", "object", "source"))
    old_relations = [relation(r) for r in old_knowledge.get("relationships", [])]
    new_relations = [relation(r) for r in new_knowledge.get("relationships", [])]
    if old_relations != new_relations:
        differences.append({"section": "relationships", "id": None, "field": None,
                            "difference": "the relationships differ", "baseline": old_relations, "compared": new_relations})
    sections["relationships"] = {"baseline": len(old_relations), "unchanged": len(set(old_relations) & set(new_relations))}
    return {"sections": sections, "differences": differences, "passed": not differences}
