"""Development memory for OntoKin's offline workflow helper.

Version 2 of the memory and knowledge catalogs, its validation, and the shared primitives
that ``chat_workflow.py`` uses. The contract is docs/workflow/MEMORY-SCHEMA-MAPPING.md and
its meaning docs/workflow/MEMORY-POLICY.md. Standard library only. Nothing here contacts a
remote, executes text from a record or writes a file unless a caller asks for a write.
"""

from __future__ import annotations

from datetime import datetime
import hashlib
import ipaddress
import json
from pathlib import PurePosixPath
import re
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
