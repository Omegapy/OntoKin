#!/usr/bin/env python3
"""Read and validate OntoKin's repository-owned workflow records for local and browser sessions.

This offline helper checks recorded structure and local references. It does not
authenticate evidence, contact GitHub, establish merge state, or grant authority.
Only ``new-task``, ``memory-migrate --write``, ``memory-apply --write`` and ``knowledge-summary --write``
write files; ``new-task`` creates an unselected local draft. ``lookup`` stays the literal search unless
``--mode ranked`` selects the ranked recall of workflow_memory.py.

The registry and CURRENT have two schemas. Schema 1 has one browser entry point and embedded
handoff receipts; it stays valid for earlier records. Schema 2 names an entry point and read
set for each execution mode and links retained history instead of embedding it. The mapping is
in docs/engineering/local-migration-20261124/SCHEMA-MAPPING.md.

The memory and knowledge catalogs have two schemas as well. Schema 2 adds source bindings,
applicability, review and origin, which the module workflow_memory.py beside this file
validates. Both catalogs of one snapshot use the same schema. The mapping is in
docs/workflow/MEMORY-SCHEMA-MAPPING.md.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import subprocess  # noqa: F401 -- the helper's tests patch chat_workflow.subprocess.run; every Git call goes through workflow_memory.run_git
import sys
from typing import Any


def _memory_module():
    """The sibling module, also when the helper runs as a script under python -I, which omits its directory."""
    if __package__:
        from . import workflow_memory
        return workflow_memory
    import importlib.util
    spec = importlib.util.spec_from_file_location("workflow_memory", Path(__file__).resolve().with_name("workflow_memory.py"))
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


workflow_memory = _memory_module()
Invalid, require, mapping, sequence, text, choice, identifier, sha, timestamp, https = (
    workflow_memory.Invalid, workflow_memory.require, workflow_memory.mapping, workflow_memory.sequence,
    workflow_memory.text, workflow_memory.choice, workflow_memory.identifier, workflow_memory.sha,
    workflow_memory.timestamp, workflow_memory.https)
LIMIT, IDENTIFIER, SHA, SHA256 = workflow_memory.LIMIT, workflow_memory.IDENTIFIER, workflow_memory.SHA, workflow_memory.SHA256
REGISTRY = "docs/workflow/registry.json"
TASK_STATES = {"draft", "ready", "in_progress", "blocked", "review", "done", "retired", "cancelled"}
CLOSED_STATES = {"done", "retired", "cancelled"}
MODES = {"local", "browser"}
CURRENT_FIELDS = {"schema_version", "project", "latest_task", "active_task", "execution_mode", "observed_main", "snapshot_date",
                  "next_action", "checkpoint", "unfinished", "boundaries", "delivery_policy", "history"}
POINTER_FIELDS = {"next_action": {"status", "summary", "suggested_task", "sources"}, "checkpoint": {"record", "session"},
                  "unfinished": {"task", "status", "mode", "branch", "observed_head", "observed_at", "pull_request", "scope_issue",
                                 "open_gates", "record", "note"},
                  "delivery_policy.local": {"contract", "zip_required", "completion_gate"},
                  "delivery_policy.browser": {"kind", "required", "contract", "folder", "completion_gate"},
                  "history": {"path", "sha256", "bytes", "source_commit", "holds", "purpose"}}
NOTICE = "Local structural check only; live GitHub state and the truth of cited evidence require separate verification."


class Project:
    def __init__(self, root: Path, snapshot: Any = None):
        """``snapshot`` is None for the working tree of ``root``, or a workflow_memory.CommitSnapshot."""
        self.root = root.resolve()
        self.snapshot = snapshot
        self.digests: dict[str, str] = {}
        self.errors: list[str] = []
        self.registry: dict = {}
        self.current: dict = {}
        self.memory: dict = {}
        self.knowledge: dict = {}
        self.modes: dict[str, dict] = {}
        self.tasks: dict[str, dict] = {}

    def path(self, value: Any, label: str, exists: bool = True, directory: bool = False) -> Path:
        raw = workflow_memory.safe_relative(value, label)
        target = self.root.joinpath(*PurePosixPath(raw).parts)
        if self.snapshot is not None:
            # A commit's tree has no link to follow: a symbolic link is no regular file.
            if exists:
                require(self.snapshot.is_dir(raw) if directory else self.snapshot.is_file(raw),
                        f"{label}: missing {'directory' if directory else 'file'} {raw} at {self.snapshot.revision}")
            return target
        require(target.resolve().is_relative_to(self.root), f"{label}: path escapes repository")
        if exists:
            require(target.is_dir() if directory else target.is_file(), f"{label}: missing {'directory' if directory else 'file'} {raw}")
        return target

    def source(self, value: Any, label: str) -> None:
        raw = text(value, label)
        if raw.startswith("https://"):
            https(raw, label)
        else:
            self.path(raw.split("#", 1)[0], label)

    def sources(self, value: Any, label: str, nonempty: bool = True, pinned: frozenset | set = frozenset()) -> list:
        """Citations. Under catalog schema 2 a repository path whose bytes a binding pins may be absent."""
        items = sequence(value, label, nonempty)
        for i, item in enumerate(items):
            if isinstance(item, str) and item in pinned and not item.startswith("https://"):
                self.path(item.split("#", 1)[0], f"{label}[{i}]", exists=False)
            else:
                self.source(item, f"{label}[{i}]")
        return items

    def load(self, relative: str, versions: tuple[int, ...] = (1,)) -> dict:
        file = self.path(relative, relative)
        if self.snapshot is not None:
            raw = self.snapshot.read_bytes(relative, relative)
        else:
            require(file.stat().st_size <= LIMIT, f"{relative}: exceeds {LIMIT}-byte input limit")
            raw = file.read_bytes()
        self.digests[relative] = hashlib.sha256(raw).hexdigest()
        data = workflow_memory.parse_json(raw, relative)
        require(type(data.get("schema_version")) is int and data["schema_version"] in versions,
                f"{relative}: unsupported schema_version; expected {' or '.join(map(str, versions))}")
        return data

    def group(self, value: Any, label: str, nonempty: bool = False) -> dict[str, dict]:
        result = {}
        for item in sequence(value, label, nonempty):
            item = mapping(item, label)
            key = identifier(item.get("id"), f"{label}.id")
            require(key not in result, f"{label}: duplicate id {key}")
            result[key] = item
        return result

    def validate_registry(self) -> None:
        r = self.registry = self.load(REGISTRY, (1, 2))
        require(r.get("repository") == "Omegapy/OntoKin", "registry.repository: expected Omegapy/OntoKin")
        if r["schema_version"] == 1:
            # Schema 1 predates local mode; its single entry point is the browser entry point.
            self.modes = {"browser": self.read_set(r, "registry")}
        else:
            for key in ("entrypoint", "required_reads"):
                require(key not in r, f"registry.{key}: schema 2 names it only inside modes")
            modes = mapping(r.get("modes"), "registry.modes")
            require(set(modes) == MODES, f"registry.modes: expected exactly {', '.join(sorted(MODES))}")
            for name in sorted(modes):
                self.modes[name] = self.read_set(mapping(modes[name], f"registry.modes.{name}"), f"registry.modes.{name}")
                text(modes[name].get("declared_by"), f"registry.modes.{name}.declared_by")
            require(len({entry["entrypoint"] for entry in self.modes.values()}) == len(self.modes),
                    "registry.modes: each mode needs its own entrypoint")
        self.path(r.get("task_root"), "registry.task_root", directory=True)
        for key in ("memory", "knowledge", "current"):
            self.path(r.get(key), f"registry.{key}")
        for key, skill in self.group(r.get("skills"), "registry.skills", True).items():
            file = self.path(skill.get("path"), f"skill {key}.path")
            text(skill.get("when"), f"skill {key}.when")
            require(file.stat().st_size <= LIMIT, f"skill {key}: exceeds input limit")
            lines = file.read_text(encoding="utf-8").splitlines()
            require(lines and lines[0] == "---" and "---" in lines[1:], f"skill {key}: missing frontmatter")
            front = lines[1:lines.index("---", 1)]
            fields = {}
            for line in front:
                if not line.strip() or line.lstrip().startswith("#"):
                    continue
                require(":" in line and not line.startswith((" ", "\t")),
                        f"skill {key}: use simple single-line name and description frontmatter")
                name, value = line.split(":", 1)
                require(name not in fields, f"skill {key}: duplicate frontmatter key {name}")
                fields[name] = value.strip().strip("\"'")
            require(fields.get("name") == key, f"skill {key}: frontmatter name mismatch")
            text(fields.get("description"), f"skill {key}.description")

    def read_set(self, entry: dict, label: str) -> dict:
        self.path(entry.get("entrypoint"), f"{label}.entrypoint")
        for path in sequence(entry.get("required_reads"), f"{label}.required_reads", True):
            self.path(path, f"{label}.required_reads")
        require(entry["entrypoint"] in entry["required_reads"], f"{label}.required_reads: must include entrypoint")
        return {"entrypoint": entry["entrypoint"], "required_reads": entry["required_reads"]}

    def validate_current(self) -> None:
        c = self.current = self.load(self.registry["current"], (1, 2))
        require(c["schema_version"] == self.registry["schema_version"], "current.schema_version: must equal the registry's")
        require(c.get("project") == self.registry["repository"], "current.project: repository mismatch")
        identifier(c.get("latest_task"), "current.latest_task")
        if c.get("active_task") is not None:
            identifier(c["active_task"], "current.active_task")
        sha(c.get("observed_main"), "current.observed_main")
        timestamp(c.get("snapshot_date"), "current.snapshot_date")
        n = mapping(c.get("next_action"), "current.next_action")
        choice(n.get("status"), {"awaiting_user_direction", "ready", "blocked"}, "current.next_action.status")
        text(n.get("summary"), "current.next_action.summary")
        text(n.get("suggested_task"), "current.next_action.suggested_task")
        self.sources(n.get("sources"), "current.next_action.sources")
        for item in sequence(c.get("boundaries"), "current.boundaries", True):
            text(item, "current.boundaries")
        if c["schema_version"] == 2:
            self.validate_pointers(c)
            return
        h = mapping(c.get("historical_handoff"), "current.historical_handoff")
        https(h.get("url"), "current.historical_handoff.url")
        require(isinstance(h.get("sha256"), str) and bool(SHA256.fullmatch(h["sha256"])),
                "current.historical_handoff.sha256: expected 64 lowercase hexadecimal characters")
        require(type(h.get("bytes")) is int and h["bytes"] > 0, "current.historical_handoff.bytes: expected positive integer")
        text(h.get("scope"), "current.historical_handoff.scope")

    @staticmethod
    def closed(value: Any, fields: set, label: str) -> dict:
        """An object of schema 2 with no other field, so that no receipt is embedded at any level."""
        for key in sorted(set(mapping(value, label)) - fields):
            raise Invalid(f"{label}.{key}: schema 2 keeps receipts and phase records in linked history or in the task record")
        return value

    def validate_pointers(self, c: dict) -> None:
        """Schema 2: the selected mode and checkpoint, unfinished scopes and links to retained history."""
        self.closed(c, CURRENT_FIELDS, "current")
        self.closed(c["next_action"], POINTER_FIELDS["next_action"], "current.next_action")
        active, mode = c.get("active_task"), c.get("execution_mode")
        if mode is not None:
            choice(mode, set(self.modes), "current.execution_mode")
        require((active is None) == (mode is None), "current.execution_mode: an active task needs its recorded mode, and only an active task has one")
        checkpoint = self.closed(c.get("checkpoint"), POINTER_FIELDS["checkpoint"], "current.checkpoint")
        for key in ("record", "session"):
            require(key in checkpoint, f"current.checkpoint.{key}: expected a path or null")
            if checkpoint[key] is not None:
                self.path(checkpoint[key], f"current.checkpoint.{key}")
        require(active is None or checkpoint["record"] == f"{self.registry['task_root']}/{active}/task.json",
                "current.checkpoint.record: must be the active task's record")
        owner = f"{self.registry['task_root']}/{active or c['latest_task']}/"
        require(checkpoint["session"] is None or checkpoint["session"].startswith(owner) and checkpoint["session"].endswith(".md"),
                f"current.checkpoint.session: must be a Markdown record in {owner}")
        require(active is not None or checkpoint["record"] in {None, owner + "task.json"}, "current.checkpoint.record: without an active task, null or the latest task's record")
        names = set()
        for item in sequence(c.get("unfinished"), "current.unfinished"):
            item = self.closed(item, POINTER_FIELDS["unfinished"], "current.unfinished")
            name = identifier(item.get("task"), "current.unfinished.task")
            require(name not in names and name != active, f"current.unfinished: {name} is repeated or is the active task")
            names.add(name)
            choice(item.get("status"), TASK_STATES - CLOSED_STATES, f"current.unfinished {name}.status")
            choice(item.get("mode"), MODES, f"current.unfinished {name}.mode")
            text(item.get("branch"), f"current.unfinished {name}.branch")
            sha(item.get("observed_head"), f"current.unfinished {name}.observed_head")
            timestamp(item.get("observed_at"), f"current.unfinished {name}.observed_at")
            for key in ("pull_request", "scope_issue"):
                if item.get(key) is not None:
                    https(item[key], f"current.unfinished {name}.{key}")
            for gate in sequence(item.get("open_gates"), f"current.unfinished {name}.open_gates", True):
                text(gate, f"current.unfinished {name}.open_gates")
            self.source(item.get("record"), f"current.unfinished {name}.record")
            if item.get("note") is not None:
                text(item["note"], f"current.unfinished {name}.note")
        policy = mapping(c.get("delivery_policy"), "current.delivery_policy")
        require(set(policy) == set(self.modes), f"current.delivery_policy: expected exactly {', '.join(sorted(self.modes))}")
        for name, entry in policy.items():
            entry = self.closed(entry, POINTER_FIELDS.get(f"delivery_policy.{name}", set()), f"current.delivery_policy.{name}")
            self.source(entry.get("contract"), f"current.delivery_policy.{name}.contract")
            text(entry.get("completion_gate"), f"current.delivery_policy.{name}.completion_gate")
            for key in ("kind", "folder"):
                if key in entry:
                    text(entry[key], f"current.delivery_policy.{name}.{key}")
            for key in ("required", "zip_required"):
                require(type(entry.get(key, False)) is bool, f"current.delivery_policy.{name}.{key}: expected true or false")
        for item in sequence(c.get("history"), "current.history", True):
            item = self.closed(item, POINTER_FIELDS["history"], "current.history")
            file = self.path(item.get("path"), "current.history.path")
            digest = hashlib.sha256()
            with file.open("rb") as stream:
                for block in iter(lambda: stream.read(1024 * 1024), b""):
                    digest.update(block)
            require(isinstance(item.get("sha256"), str) and item["sha256"] == digest.hexdigest(),
                    f"current.history {item['path']}: SHA-256 differs from the retained file")
            require(type(item.get("bytes")) is int and item["bytes"] == file.stat().st_size,
                    f"current.history {item['path']}: size differs from the retained file")
            sha(item.get("source_commit"), f"current.history {item['path']}.source_commit")
            text(item.get("purpose"), f"current.history {item['path']}.purpose")
            holds = [text(key, f"current.history {item['path']}.holds") for key in sequence(item.get("holds"), f"current.history {item['path']}.holds", True)]
            try:
                retained = json.loads(file.read_text(encoding="utf-8"))
            except (UnicodeError, json.JSONDecodeError) as exc:
                raise Invalid(f"current.history {item['path']}: expected a JSON record") from exc
            for key in holds:
                require(isinstance(retained, dict) and key in retained, f"current.history {item['path']}.holds: {key} is not in the retained file")

    def validate_task(self, task: dict, folder: str) -> None:
        name = identifier(task.get("id"), f"task {folder}.id")
        require(name == folder, f"task {folder}: id must match directory")
        state = choice(task.get("status"), TASK_STATES, f"task {name}.status")
        for key in ("title", "intent", "owner", "branch", "next_action"):
            text(task.get(key), f"task {name}.{key}")
        if "execution_mode" in task:
            choice(task["execution_mode"], MODES, f"task {name}.execution_mode")
        sha(task.get("base_sha"), f"task {name}.base_sha")
        # A draft can be cancelled or retired before planning ever starts.
        planned = state not in {"draft", "cancelled", "retired"}
        requirements = self.group(task.get("requirements"), f"task {name}.requirements", planned)
        for key, req in requirements.items():
            for field in ("description", "acceptance"):
                text(req.get(field), f"{name}/{key}.{field}")
            done = choice(req.get("status"), {"not_done", "done"}, f"{name}/{key}.status") == "done"
            self.sources(req.get("evidence"), f"{name}/{key}.evidence", done)
            require(state != "done" or done, f"task {name}: done with unfinished requirement {key}")
        plan = self.group(task.get("plan"), f"task {name}.plan", planned)
        covered = set()
        for key, step in plan.items():
            text(step.get("title"), f"{name}/{key}.title")
            done = choice(step.get("status"), {"not_done", "in_progress", "done"}, f"{name}/{key}.status") == "done"
            for req in sequence(step.get("requirements"), f"{name}/{key}.requirements", True):
                identifier(req, f"{name}/{key}.requirements")
                require(req in requirements, f"{name}/{key}: unknown requirement {req}")
                covered.add(req)
            for item in sequence(step.get("artifacts"), f"{name}/{key}.artifacts", True):
                self.path(item, f"{name}/{key}.artifacts", exists=done)
            for item in sequence(step.get("verification"), f"{name}/{key}.verification", True):
                text(item, f"{name}/{key}.verification")
            require(state != "done" or done, f"task {name}: done with unfinished plan step {key}")
        require(covered == set(requirements), f"task {name}: requirements missing from plan: {', '.join(sorted(set(requirements) - covered))}")
        required_checks = []
        seen_checks = set()
        for check in sequence(task.get("checks"), f"task {name}.checks"):
            check = mapping(check, f"task {name}.checks")
            label = text(check.get("name"), f"task {name}.check.name")
            require(label not in seen_checks, f"task {name}: duplicate check {label}")
            seen_checks.add(label)
            text(check.get("command"), f"check {label}.command")
            result = choice(check.get("result"), {"passed", "failed", "not_run"}, f"check {label}.result")
            require(type(check.get("required")) is bool, f"check {label}.required: expected Boolean")
            self.sources(check.get("evidence"), f"check {label}.evidence", result != "not_run")
            if check["required"]:
                required_checks.append(check)
        completion = mapping(task.get("completion"), f"task {name}.completion")
        for key in ("implementation_commit", "merge_commit"):
            sha(completion.get(key), f"task {name}.completion.{key}", optional=state != "done")
        if completion.get("pull_request") is not None:
            url = https(completion["pull_request"], f"task {name}.completion.pull_request")
            require(bool(re.fullmatch(r"https://github\.com/Omegapy/OntoKin/pull/[1-9][0-9]*", url)),
                    f"task {name}: pull_request must identify an OntoKin PR")
        disposition = choice(completion.get("branch_disposition"), {"active", "deleted", "deletion_pending", "retained"}, f"task {name}.completion.branch_disposition")
        self.sources(completion.get("evidence"), f"task {name}.completion.evidence", state == "done")
        if state == "done":
            require(bool(required_checks) and all(c["result"] == "passed" for c in required_checks),
                    f"task {name}: done requires passing recorded required checks")
            require(completion.get("pull_request") is not None, f"task {name}: done requires a pull_request")
            require(disposition in {"deleted", "deletion_pending"}, f"task {name}: done requires branch cleanup disposition")

    def validate_tasks(self) -> None:
        directory = self.path(self.registry["task_root"], "registry.task_root", directory=True)
        for child in sorted(directory.iterdir()):
            if not child.is_dir():
                continue
            identifier(child.name, "task directory")
            relative = f"{self.registry['task_root']}/{child.name}/task.json"
            task = self.load(relative)
            self.validate_task(task, child.name)
            self.tasks[child.name] = task
        for key in ("latest_task", "active_task"):
            value = self.current.get(key)
            require(value is None or (isinstance(value, str) and value in self.tasks),
                    f"current.{key}: task {value!r} is missing")
        active = self.current.get("active_task")
        if active:
            require(self.tasks[active]["status"] not in CLOSED_STATES,
                    "current.active_task: completed or retired tasks cannot be active")
            if self.current.get("schema_version") == 2:
                require(self.tasks[active].get("execution_mode") == self.current.get("execution_mode"),
                        "current.execution_mode: differs from the active task's recorded mode")
        # A malformed CURRENT has its own diagnostics; this only compares well-formed entries with known records.
        for item in self.current.get("unfinished") if isinstance(self.current.get("unfinished"), list) else []:
            known = self.tasks.get(item.get("task")) if isinstance(item, dict) and isinstance(item.get("task"), str) else None
            require(known is None or known["status"] not in CLOSED_STATES, f"current.unfinished: {item.get('task') if isinstance(item, dict) else item} is closed in its own record")

    def validate_memory(self) -> None:
        self.memory = {}
        memory = self.load(self.registry["memory"], workflow_memory.CATALOG_VERSIONS)
        version = memory["schema_version"]
        records = self.group(memory.get("records"), "memory.records")
        for key, record in records.items():
            choice(record.get("kind"), workflow_memory.KINDS, f"memory {key}.kind")
            choice(record.get("status"), workflow_memory.STATUSES, f"memory {key}.status")
            for field in ("summary", "scope", "recorded_at"):
                text(record.get(field), f"memory {key}.{field}")
            require("superseded_by" not in record, f"memory {key}.superseded_by: not stored; the successor is computed from supersedes")
            bindings = workflow_memory.validate_memory_v2(record, f"memory {key}") if version == 2 else {}
            self.sources(record.get("sources"), f"memory {key}.sources", pinned=workflow_memory.pinned_citations(bindings))
            previous = record.get("supersedes")
            require(previous is None or (isinstance(previous, str) and previous in records and previous != key),
                    f"memory {key}.supersedes: must name another existing record or null")
        for key in records:
            seen = set()
            cursor = key
            while cursor is not None:
                require(cursor not in seen, f"memory {key}: supersedes cycle")
                seen.add(cursor)
                cursor = records[cursor].get("supersedes")
        self.memory = memory

    def validate_knowledge(self) -> None:
        self.knowledge = {}
        knowledge = self.load(self.registry["knowledge"], workflow_memory.CATALOG_VERSIONS)
        version = knowledge["schema_version"]
        terms = self.group(knowledge.get("terms"), "knowledge.terms")
        capabilities = self.group(knowledge.get("capabilities"), "knowledge.capabilities")
        require(not set(terms) & set(capabilities), "knowledge: term and capability IDs must be distinct")
        for key, term in terms.items():
            for field in ("term", "definition", "status"):
                text(term.get(field), f"term {key}.{field}")
            bindings = {}
            if version == 2:
                choice(term["status"], workflow_memory.STATUSES, f"term {key}.status")
                bindings = workflow_memory.validate_knowledge_v2(term, f"term {key}", "authority", workflow_memory.TERM_V1_FIELDS)
            self.sources(term.get("authority"), f"term {key}.authority", pinned=workflow_memory.pinned_citations(bindings))
        for key, capability in capabilities.items():
            for field in ("name", "description", "status", "limits"):
                text(capability.get(field), f"capability {key}.{field}")
            bindings = {}
            if version == 2:
                choice(capability["status"], workflow_memory.CAPABILITY_STATUSES, f"capability {key}.status")
                bindings = workflow_memory.validate_knowledge_v2(capability, f"capability {key}", "sources",
                                                                 workflow_memory.CAPABILITY_V1_FIELDS)
            self.sources(capability.get("sources"), f"capability {key}.sources", pinned=workflow_memory.pinned_citations(bindings))
        ids = set(terms) | set(capabilities)
        seen = set()
        for relation in sequence(knowledge.get("relationships"), "knowledge.relationships"):
            relation = mapping(relation, "knowledge.relationships")
            if version == 2:
                workflow_memory.closed(relation, {"subject", "relation", "object", "source"}, "knowledge.relationships")
            for field in ("subject", "object"):
                key = identifier(relation.get(field), f"relationship.{field}")
                require(key in ids, f"relationship.{field}: unknown knowledge ID {key}")
            text(relation.get("relation"), "relationship.relation")
            self.source(relation.get("source"), "relationship.source")
            key = (relation["subject"], relation["relation"], relation["object"])
            require(key not in seen, "knowledge.relationships: duplicate relationship")
            seen.add(key)
        self.knowledge = knowledge

    def validate_catalog_links(self) -> None:
        # Only two catalogs that each validated are compared; a broken one already has its diagnostic.
        if self.memory and self.knowledge:
            workflow_memory.validate_links(self.memory, self.knowledge)

    def validate(self) -> dict:
        try:
            self.validate_registry()
        except (Invalid, OSError, UnicodeError, RuntimeError) as exc:
            self.errors.append(str(exc))
            return self.report()
        for procedure in (self.validate_current, self.validate_tasks, self.validate_memory, self.validate_knowledge,
                          self.validate_catalog_links):
            try:
                procedure()
            except (Invalid, OSError, UnicodeError, RuntimeError) as exc:
                self.errors.append(str(exc))
        return self.report()

    def validate_catalogs(self) -> dict:
        """Only the two catalogs and the registry that names them, from the selected snapshot (memory-audit --ref)."""
        try:
            self.registry = self.load(REGISTRY, (1, 2))
            for key in ("memory", "knowledge"):
                self.path(self.registry.get(key), f"registry.{key}")
        except (Invalid, OSError, UnicodeError, RuntimeError) as exc:
            self.errors.append(str(exc))
            return self.report()
        for procedure in (self.validate_memory, self.validate_knowledge, self.validate_catalog_links):
            try:
                procedure()
            except (Invalid, OSError, UnicodeError, RuntimeError) as exc:
                self.errors.append(str(exc))
        return self.report()

    def validate_registry_only(self) -> dict:
        try:
            self.validate_registry()
        except (Invalid, OSError, UnicodeError, RuntimeError) as exc:
            self.errors.append(str(exc))
        return self.report()

    def report(self) -> dict:
        return {"passed": not self.errors, "errors": self.errors, "tasks_checked": len(self.tasks), "notice": NOTICE}

    def catalog_bytes(self, name: str) -> bytes:
        """The catalog's bytes now, refused when they differ from the bytes that were validated."""
        relative = self.registry[name]
        raw = (self.root / relative).read_bytes()
        require(hashlib.sha256(raw).hexdigest() == self.digests[relative], f"{relative}: changed while the helper ran; nothing was written")
        return raw

    def memory_migrate(self, output_dir: Path | None, write: bool, expected: dict[str, str | None],
                       compare_to: str | None, candidate_dir: Path | None) -> dict:
        """The explicit migration: a candidate outside the checkout, a digest-guarded write, or a comparison with a commit."""
        if compare_to is not None:
            return self.migration_comparison(compare_to, candidate_dir)
        require(output_dir is not None or write, "memory-migrate: give --output-dir for a candidate, or --write with the expected digests")
        inputs = {name: {"path": self.registry[name], "sha256": self.digests[self.registry[name]],
                         "schema_version": document["schema_version"], "bytes_read": self.catalog_bytes(name)}
                  for name, document in (("memory", self.memory), ("knowledge", self.knowledge))}
        contract_file = self.path(workflow_memory.MAPPING_DOCUMENT, "memory-migrate.contract")
        contract_text = contract_file.read_bytes()
        revision = re.search(rb"\*\*Revision (\d+),", contract_text)
        contract = {"path": workflow_memory.MAPPING_DOCUMENT, "revision": int(revision.group(1)) if revision else None,
                    "sha256": hashlib.sha256(contract_text).hexdigest()}
        memory_bytes, knowledge_bytes, report = workflow_memory.mapping_report(inputs, self.memory, self.knowledge, contract)
        written, location = [], None
        if output_dir is not None:
            target = output_dir.resolve()
            require(not target.is_relative_to(self.root), "memory-migrate: the output directory must be outside the checkout")
            require(not target.exists() or (target.is_dir() and not any(target.iterdir())),
                    "memory-migrate: the output directory must be new or empty")
            target.mkdir(parents=True, exist_ok=True)
            for name, data in (("memory.json", memory_bytes), ("knowledge.json", knowledge_bytes),
                               ("MAPPING-REPORT.json", workflow_memory.serialize(report))):
                with (target / name).open("xb") as stream:
                    stream.write(data)
            location = str(target)
        if write:
            for name in ("memory", "knowledge"):
                workflow_memory.sha256_value(expected.get(name), f"memory-migrate --expect-{name}-sha256")
                require(inputs[name]["sha256"] == expected[name],
                        f"memory-migrate: {self.registry[name]} differs from the expected SHA-256; nothing was written")
            for name, data in (("memory", memory_bytes), ("knowledge", knowledge_bytes)):
                file = self.root / self.registry[name]
                # Each file is rechecked immediately before its own replacement.
                require(hashlib.sha256(file.read_bytes()).hexdigest() == expected[name],
                        f"memory-migrate: {self.registry[name]} changed before it was replaced; written so far: {written or 'nothing'}")
                if file.read_bytes() != data:
                    try:
                        workflow_memory.replace_file(file, data)
                    except OSError as exc:
                        raise Invalid(f"memory-migrate: replacing {self.registry[name]} failed ({exc}); already replaced: "
                                      f"{', '.join(written) or 'nothing'}. Inspect both catalogs and Git before any retry.") from exc
                    written.append(self.registry[name])
        return {"passed": True, "mode": "write" if write else "candidate", "output_dir": location, "written": written,
                "report": report, "notice": NOTICE}

    def migration_comparison(self, revision: str, candidate_dir: Path | None) -> dict:
        baseline = Project(self.root, workflow_memory.CommitSnapshot(self.root, revision))
        checked = baseline.validate_catalogs()
        require(checked["passed"], "memory-migrate --compare-to: the baseline catalogs do not validate: " + "; ".join(checked["errors"]))
        if candidate_dir is None:
            memory, knowledge = self.memory, self.knowledge
            compared = {name: {"path": self.registry[name], "sha256": self.digests[self.registry[name]], "source": "working tree"}
                        for name in ("memory", "knowledge")}
        else:
            documents, compared = {}, {}
            for name in ("memory", "knowledge"):
                raw = (candidate_dir / f"{name}.json").read_bytes()
                documents[name] = workflow_memory.parse_json(raw, f"{name}.json")
                compared[name] = {"path": f"{name}.json", "sha256": hashlib.sha256(raw).hexdigest(), "source": "candidate directory"}
            memory, knowledge = documents["memory"], documents["knowledge"]
        result = workflow_memory.compare_catalogs(baseline.memory, baseline.knowledge, memory, knowledge)
        identity = {name: {"path": baseline.registry[name], "git_blob": baseline.snapshot.entry(baseline.registry[name])[1],
                           "sha256": baseline.digests[baseline.registry[name]], "schema_version": document["schema_version"]}
                    for name, document in (("memory", baseline.memory), ("knowledge", baseline.knowledge))}
        for name, document in (("memory", memory), ("knowledge", knowledge)):
            compared[name]["schema_version"] = document.get("schema_version")
        return {"output_schema": workflow_memory.COMPARISON_SCHEMA, "baseline": {"revision": revision, **identity},
                "compared": compared, **result,
                "notice": "Read-only comparison; the baseline bytes come from Git objects of the named commit. " + NOTICE}

    def ranked_lookup(self, snapshot: Any, query: str, options: dict) -> dict:
        result = workflow_memory.ranked_lookup(self.memory, self.knowledge, snapshot, query, notice=NOTICE, **options)
        result["catalogs"] = {name: {"path": self.registry[name], "sha256": self.digests[self.registry[name]]}
                              for name in ("memory", "knowledge")}
        return result

    def memory_apply(self, candidate_dir: Path | None, write: bool, expected: dict[str, str | None]) -> dict:
        """Validate a complete catalog candidate over this working tree and, with --write, replace the catalogs
        whose current bytes still have the expected digests. Each file is replaced on its own; the pair is no
        atomic transaction, and a validated Git commit remains the publication boundary."""
        require(candidate_dir is not None, "memory-apply: give --candidate-dir with memory.json and knowledge.json")
        source = candidate_dir.resolve()
        require(not source.is_relative_to(self.root), "memory-apply: the candidate directory must be outside the checkout")
        paths = {name: self.registry[name] for name in ("memory", "knowledge")}
        for name in paths:
            workflow_memory.sha256_value(expected.get(name), f"memory-apply --expect-{name}-sha256")
        candidate = {}
        for name in paths:
            file = source / f"{name}.json"
            require(file.is_file() and not file.is_symlink(), f"memory-apply: missing regular file {name}.json in the candidate directory")
            require(file.stat().st_size <= LIMIT, f"memory-apply: {name}.json exceeds the {LIMIT}-byte input limit")
            candidate[name] = file.read_bytes()
        overlay = Project(self.root, workflow_memory.CandidateOverlay(self.root, {paths[n]: candidate[n] for n in paths}))
        checked = overlay.validate_catalogs()
        require(checked["passed"], "memory-apply: the candidate does not validate; nothing was written: " + "; ".join(checked["errors"]))
        current = {name: (self.root / paths[name]).read_bytes() for name in paths}
        plan = workflow_memory.apply_plan(paths, {n: expected[n] for n in paths}, candidate, current)
        written = []
        if write:
            for step in plan:
                if step["action"] != "replace":
                    continue
                file = self.root / step["path"]
                # Each file is rechecked immediately before its own replacement.
                now = hashlib.sha256(file.read_bytes()).hexdigest()
                require(now == expected[step["catalog"]],
                        f"memory-apply: {step['path']} changed before it was replaced; written so far: {', '.join(written) or 'nothing'}. "
                        "Inspect both catalogs and Git before any retry.")
                try:
                    workflow_memory.replace_file(file, candidate[step["catalog"]])
                except OSError as exc:
                    raise Invalid(f"memory-apply: replacing {step['path']} failed ({exc}); already replaced: "
                                  f"{', '.join(written) or 'nothing'}. Inspect both catalogs and Git before any retry.") from exc
                written.append(step["path"])
        return {"output_schema": workflow_memory.APPLY_SCHEMA, "passed": True, "mode": "write" if write else "check",
                "candidate": {name: {"file": f"{name}.json", "sha256": hashlib.sha256(candidate[name]).hexdigest()} for name in paths},
                "expected": {name: expected[name] for name in paths}, "plan": plan, "written": written,
                "next": ("Run check and memory-audit on the checkout; when a capability changed, run knowledge-summary --write; commit "
                         "both catalogs, the guide and the task's disposition together, publish through the conditional Git and "
                         "pull-request procedure and read the publication back." if write else "Run again with --write to apply this plan."),
                "notice": "Two file replacements are not one atomic transaction; a validated Git commit is the publication boundary. " + NOTICE}

    def knowledge_summary(self, write: bool) -> dict:
        """Compare the guide's generated section with the knowledge catalog; with --write, rewrite that section only."""
        guide = self.path(workflow_memory.SUMMARY_GUIDE, "knowledge-summary.guide")
        require(guide.stat().st_size <= LIMIT, f"{workflow_memory.SUMMARY_GUIDE}: exceeds the {LIMIT}-byte input limit")
        raw = guide.read_bytes()
        state = workflow_memory.summary_state(raw.decode("utf-8"), self.knowledge)
        written = False
        if write and state["drift"]:
            require(guide.read_bytes() == raw, f"knowledge-summary: {workflow_memory.SUMMARY_GUIDE} changed while the helper ran; nothing was written")
            workflow_memory.replace_file(guide, state["updated"].encode("utf-8"))
            written = True
        catalog = self.registry["knowledge"]
        return {"output_schema": workflow_memory.SUMMARY_SCHEMA, "passed": not state["drift"] or written,
                "mode": "write" if write else "check", "guide": workflow_memory.SUMMARY_GUIDE,
                "catalog": {"path": catalog, "sha256": self.digests[catalog]}, "drift": state["drift"], "written": written,
                "current_sha256": state["current_sha256"], "expected_sha256": state["expected_sha256"],
                "diff": [] if not state["drift"] else state["diff"],
                "notice": "The section is derived from the knowledge catalog alone; the catalog's sources govern it. " + NOTICE}

    def memory_audit(self, snapshot: Any, paths: tuple = (), capabilities: tuple = (), tasks: tuple = ()) -> dict:
        catalogs = {name: {"path": self.registry[name], "sha256": self.digests[self.registry[name]]} for name in ("memory", "knowledge")}
        return workflow_memory.audit(self.memory, self.knowledge, snapshot, catalogs, paths, capabilities, NOTICE, tasks)

    def local_git(self, top_only: bool = False) -> dict:
        # Another repository named in the caller's environment is not this checkout, and nothing is fetched.
        def run(*args: str) -> str | None:
            done = workflow_memory.run_git(self.root, *args, timeout=5)
            return done.stdout.decode("utf-8", "replace").strip() if done is not None and done.returncode == 0 else None
        head = run("rev-parse", "HEAD")
        if top_only and head and Path(run("rev-parse", "--show-toplevel") or "/").resolve() != self.root:
            head = None  # A surrounding repository is not this checkout.
        dirty = run("status", "--porcelain", "--untracked-files=normal") if head else None
        return {"head": head, "branch": run("symbolic-ref", "--quiet", "--short", "HEAD") if head else None,
                "dirty": bool(dirty) if dirty is not None else None,
                "scope": "local checkout only; no remote fetch or live-state verification"}

    def brief(self) -> dict:
        def task_summary(task_id: str | None) -> dict | None:
            if task_id is None:
                return None
            task = self.tasks[task_id]
            return {"id": task_id, "title": task["title"], "status": task["status"],
                    "record": f"{self.registry['task_root']}/{task_id}/task.json",
                    "owner": task["owner"], "branch": task["branch"], "next_action": task["next_action"],
                    "requirements_done": sum(r["status"] == "done" for r in task["requirements"]),
                    "requirements_total": len(task["requirements"]), "completion": task["completion"]}
        # Schema 1 has one entry point; schema 2 reads the selected task's mode and guesses none.
        mode = self.current.get("execution_mode") if self.current["schema_version"] == 2 else next(iter(self.modes))
        return {"project": self.registry["repository"], "current": self.current, "modes": self.modes,
                "required_reads": self.modes[mode]["required_reads"] if mode else None, "skills": self.registry["skills"],
                "active_task": task_summary(self.current.get("active_task")),
                "latest_task": task_summary(self.current["latest_task"]), "local_git": self.local_git(), "notice": NOTICE}

    def lookup(self, query: str) -> dict:
        words = query.casefold().split()
        require(bool(words), "lookup: query must not be empty")
        matches = []
        for kind, records in (("memory", self.memory["records"]), ("term", self.knowledge["terms"]),
                              ("capability", self.knowledge["capabilities"])):
            for record in records:
                corpus = " ".join(str(record.get(k, "")) for k in
                                  ("id", "summary", "scope", "term", "definition", "name", "description", "limits")).casefold()
                if all(word in corpus for word in words):
                    matches.append({"kind": kind, "record": record})
        return {"query": query, "matches": matches, "method": "literal case-insensitive AND search; no inference", "notice": NOTICE}

    def starting_revision(self, base: str | None) -> tuple[str, str]:
        """A supplied commit or the observed local head; never the recorded CURRENT.observed_main.

        CURRENT records an earlier observation and can be older than the actual head. Nothing is
        fetched: a head observed on the remote is supplied with --base.
        """
        if base is not None:
            sha(base, "new-task.base")
            require(set(base) != {"0"}, "new-task.base: a commit is needed, not the all-zero placeholder")
            return base, "supplied with --base"
        local = self.local_git(top_only=True)
        require(local["head"] is not None and bool(SHA.fullmatch(local["head"])),
                "new-task.base: the local Git head of this root was not observed; supply --base with the observed starting commit")
        return local["head"], f"observed local head of this checkout, {'branch ' + local['branch'] if local['branch'] else 'detached'}"

    def new_task(self, task_id: str, title: str, intent: str, base: str | None = None, mode: str | None = None) -> dict:
        identifier(task_id, "new-task.id")
        text(title, "new-task.title")
        text(intent, "new-task.intent")
        if mode is not None:
            choice(mode, MODES, "new-task.mode")
        relative = f"{self.registry['task_root']}/{task_id}"
        directory = self.path(relative, "new-task.directory", exists=False)
        require(not directory.exists() and not directory.is_symlink(), f"new-task: {task_id} already exists; refusing overwrite")
        revision, origin = self.starting_revision(base)
        recorded = self.current["observed_main"]
        observation = origin + ("" if revision == recorded else f"; CURRENT.observed_main records {recorded}")
        task = {"schema_version": 1, "id": task_id, "title": title, "intent": intent, "status": "draft",
                **({"execution_mode": mode} if mode else {}),
                "owner": "unassigned", "branch": "unassigned", "base_sha": revision, "base_observation": observation,
                "requirements": [], "plan": [], "checks": [],
                "completion": {"implementation_commit": None, "merge_commit": None, "pull_request": None,
                               "branch_disposition": "active", "evidence": []},
                "next_action": "Reconcile live GitHub state; assign scope and owner, then complete requirements and plan before implementation."}
        def literal(value: str) -> str:
            # A longer fence keeps supplied Markdown, HTML and embedded fences inert.
            fence = "`" * max(3, max((len(run) for run in re.findall(r"`+", value)), default=0) + 1)
            return f"{fence}text\n{value}\n{fence}"
        requirements = (
            f"# {task_id} requirements: draft\n\n"
            "This local draft is not selected work and makes no implementation or verification claim. "
            "Reconcile live repository state and the current user request before completing it.\n\n"
            f"## Requested title\n\n{literal(title)}\n\n"
            f"## Supplied intent\n\n{literal(intent)}\n\n"
            "## Scope and constraints\n\nNot yet specified. Record inclusions, exclusions, sources and unresolved questions.\n\n"
            "## Requirements and acceptance\n\nNot yet specified. Assign stable requirement IDs and observable acceptance criteria. "
            "Keep the requirements in [task.json](task.json) consistent with this document.\n\n"
            "## Evidence\n\nNo implementation or verification evidence has been recorded for this draft.\n"
        )
        plan = (
            f"# {task_id} implementation plan: draft\n\n"
            "This local draft is not authorization to execute and makes no completion claim.\n\n"
            f"## Requested title\n\n{literal(title)}\n\n"
            "## Inputs\n\nRead the supplied intent and acceptance criteria in [REQUIREMENTS.md](REQUIREMENTS.md), "
            "the current repository instructions, and the actual GitHub state.\n\n"
            "## Work and ownership\n\nNot yet specified. Map every requirement to a bounded step, owner, dependencies and intended artifacts. "
            "Keep the plan in [task.json](task.json) consistent with this document.\n\n"
            "## Verification and integration\n\nNot yet specified. Name applicable checks, evidence, review, integration and branch cleanup requirements.\n\n"
            "## Next action\n\nComplete this plan and the requirements after scope selection. "
            "Do not mark any step or requirement complete without supporting evidence.\n"
        )
        directory.mkdir()
        # On a failed write, leave any partial record visible for recovery.
        documents = {"task.json": json.dumps(task, indent=2, ensure_ascii=False) + "\n",
                     "REQUIREMENTS.md": requirements, "PLAN.md": plan}
        for name, content in documents.items():
            with (directory / name).open("x", encoding="utf-8") as output:
                output.write(content)
        return {"created": f"{relative}/task.json", "created_files": [f"{relative}/{name}" for name in documents],
                "status": "draft", "selected": False, "base_sha": revision, "base_observation": observation,
                "notice": "Created a local draft only. CURRENT, GitHub, authorization and integration ownership are unchanged."}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1], help="repository checkout root")
    commands = parser.add_subparsers(dest="command", required=True)
    for name in ("check", "brief", "lookup", "new-task", "memory-audit", "memory-migrate", "memory-apply", "knowledge-summary"):
        command = commands.add_parser(name)
        command.add_argument("--json", action="store_true", help="emit machine-readable JSON")
        if name == "lookup":
            command.add_argument("query")
            command.add_argument("--mode", choices=("literal", "ranked"), default="literal",
                                 help="literal: the unchanged AND search (default); ranked: bounded ranked recall")
            ranked = command.add_argument_group("ranked mode only")
            ranked.add_argument("--limit", type=int, help=f"results to return (default {workflow_memory.DEFAULT_LIMIT}, "
                                f"at most {workflow_memory.MAX_LIMIT})")
            ranked.add_argument("--budget-chars", type=int, help=f"context budget in characters (default {workflow_memory.DEFAULT_BUDGET})")
            ranked.add_argument("--kind", action="append", default=[], help="entry kind (memory, term, capability) or record kind")
            ranked.add_argument("--tag", action="append", default=[], help="controlled tag")
            ranked.add_argument("--capability", action="append", default=[], help="capability ID: entries linked to it")
            ranked.add_argument("--status", action="append", default=[], help="lifecycle or capability status; names it explicitly")
            ranked.add_argument("--execution-mode", choices=sorted(MODES), help="assess applicability for this execution mode")
            ranked.add_argument("--include-history", action="store_true",
                                help="also return historical, superseded and proposed records and records of other execution modes, marked")
            ranked.add_argument("--applicable-only", action="store_true", help="only entries whose reviewed applicability is current")
            ranked.add_argument("--ref", help="full commit SHA: read both catalogs and the current inputs from this commit")
        if name == "memory-apply":
            command.add_argument("--candidate-dir", type=Path, help="directory outside the checkout with memory.json and knowledge.json")
            command.add_argument("--expect-memory-sha256", help="SHA-256 that the memory catalog had when the candidate was prepared")
            command.add_argument("--expect-knowledge-sha256", help="SHA-256 that the knowledge catalog had when the candidate was prepared")
            command.add_argument("--write", action="store_true", help="replace the catalogs; without it the plan is only checked")
        if name == "knowledge-summary":
            action = command.add_mutually_exclusive_group(required=True)
            action.add_argument("--check", action="store_true", help="report drift of the generated section; write nothing")
            action.add_argument("--write", action="store_true", help="rewrite the generated section of the guide")
        if name == "memory-audit":
            command.add_argument("--ref", help="full commit SHA: read both catalogs and the current inputs from this commit")
            command.add_argument("--path", action="append", default=[], help="report only the entries that this path affects")
            command.add_argument("--capability", action="append", default=[], help="report only the entries that this capability affects")
            command.add_argument("--task", action="append", default=[], help="report only the entries whose origin names this task")
        if name == "memory-migrate":
            command.add_argument("--output-dir", type=Path, help="new or empty directory outside the checkout for the candidate and its report")
            command.add_argument("--write", action="store_true", help="replace both catalogs in the checkout; needs both expected digests")
            command.add_argument("--expect-memory-sha256", help="SHA-256 that the memory catalog must have before it is replaced")
            command.add_argument("--expect-knowledge-sha256", help="SHA-256 that the knowledge catalog must have before it is replaced")
            command.add_argument("--compare-to", help="full commit SHA: compare with the catalogs of this commit and write nothing")
            command.add_argument("--candidate-dir", type=Path, help="with --compare-to: compare this candidate instead of the working tree")
        if name == "new-task":
            command.add_argument("id")
            command.add_argument("--title", required=True)
            command.add_argument("--intent", required=True)
            command.add_argument("--base", help="observed starting commit; default: the local head of this checkout")
            command.add_argument("--mode", help="execution mode to record, local or browser; required before the task is selected")
    args = parser.parse_args(argv)
    if args.command == "lookup" and args.mode == "literal":
        given = [flag for flag, value in (("--limit", args.limit), ("--budget-chars", args.budget_chars), ("--kind", args.kind),
                                          ("--tag", args.tag), ("--capability", args.capability), ("--status", args.status),
                                          ("--execution-mode", args.execution_mode), ("--include-history", args.include_history),
                                          ("--applicable-only", args.applicable_only), ("--ref", args.ref))
                 if value is not None and value is not False and value != []]
        if given:
            parser.error(f"lookup: {', '.join(given)} apply only to --mode ranked; the literal search takes no option")
    project = Project(args.root)
    snapshot = None
    if args.command in {"memory-audit", "lookup"} and getattr(args, "ref", None) is not None:
        # One commit for both catalogs; the working tree, valid or not, is not read.
        try:
            snapshot = workflow_memory.CommitSnapshot(project.root, args.ref)
            project = Project(args.root, snapshot)
            result = project.validate_catalogs()
        except (Invalid, OSError, RuntimeError) as exc:
            result = {"passed": False, "errors": [str(exc)], "notice": NOTICE}
    elif args.command == "memory-apply":
        # The working tree may hold the mixed pair of an interrupted update; the candidate is validated instead.
        result = project.validate_registry_only()
    else:
        result = project.validate()
    if result["passed"]:
        try:
            if args.command == "brief":
                result = project.brief()
            elif args.command == "lookup" and args.mode == "literal":
                result = project.lookup(args.query)
            elif args.command == "lookup":
                options = {"limit": args.limit, "budget_chars": args.budget_chars, "kinds": tuple(args.kind),
                           "tags": tuple(args.tag), "capabilities": tuple(args.capability), "statuses": tuple(args.status),
                           "execution_mode": args.execution_mode, "include_history": args.include_history,
                           "applicable_only": args.applicable_only}
                result = project.ranked_lookup(snapshot or workflow_memory.WorkingTree(project.root), args.query, options)
            elif args.command == "new-task":
                result = project.new_task(args.id, args.title, args.intent, args.base, args.mode)
            elif args.command == "memory-audit":
                result = project.memory_audit(snapshot or workflow_memory.WorkingTree(project.root),
                                              tuple(args.path), tuple(args.capability), tuple(args.task))
            elif args.command == "memory-migrate":
                result = project.memory_migrate(args.output_dir, args.write,
                                                {"memory": args.expect_memory_sha256, "knowledge": args.expect_knowledge_sha256},
                                                args.compare_to, args.candidate_dir)
            elif args.command == "memory-apply":
                result = project.memory_apply(args.candidate_dir, args.write,
                                              {"memory": args.expect_memory_sha256, "knowledge": args.expect_knowledge_sha256})
            elif args.command == "knowledge-summary":
                result = project.knowledge_summary(args.write)
        except (Invalid, OSError, RuntimeError) as exc:
            result = {"passed": False, "errors": [str(exc)], "notice": NOTICE}
    failed = result.get("passed") is False
    if args.json or args.command in {"brief", "lookup", "memory-audit", "memory-migrate", "memory-apply", "knowledge-summary"}:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    elif failed:
        print("Workflow check failed:")
        for error in result["errors"]:
            print(f"- {error}")
        print(result["notice"])
    elif args.command == "new-task":
        print("Created local draft files:")
        for path in result["created_files"]:
            print(f"- {path}")
        print(f"Base: {result['base_sha']} ({result['base_observation']})")
        print(result["notice"])
    else:
        print(f"Workflow structure passed ({result['tasks_checked']} tasks).\n{NOTICE}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
