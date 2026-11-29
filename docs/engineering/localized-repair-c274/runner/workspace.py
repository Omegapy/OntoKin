"""The attempt workspace and its access boundary (TASK-019, trial contract section 12).

A new workspace holds exactly the starting files of its route and case. Every path a tool
receives is resolved inside it: absolute paths, '..', symbolic links that leave it, and paths
that name no workspace file are refused before any file is opened.
"""
from __future__ import annotations

import os
from pathlib import Path, PurePosixPath

from common import sha256


class BoundaryError(ValueError):
    """A path outside what the tools may reach; the message is the tool's error text."""


class Workspace:
    def __init__(self, root: Path, files: dict[str, bytes]):
        self.root = Path(root)
        if self.root.exists() and any(self.root.iterdir()):
            raise RuntimeError("the workspace must be new")
        self.root.mkdir(parents=True, exist_ok=True)
        for rel, raw in files.items():
            target = self.root / rel
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(raw)
        self.known = set(files)
        self.real_root = Path(os.path.realpath(self.root))

    def resolve(self, path) -> Path:
        if not isinstance(path, str) or not path or "\x00" in path or "\\" in path:
            raise BoundaryError("the path must name a file of the workspace")
        pure = PurePosixPath(path)
        if pure.is_absolute() or any(part in ("..", ".", "") for part in path.split("/")):
            raise BoundaryError("the path must be relative to the workspace, without '..' or '.'")
        if path not in self.known:
            raise BoundaryError(f"the workspace has no file {path}")
        candidate = self.root / path
        real = Path(os.path.realpath(candidate))
        if candidate.is_symlink() or not real.is_relative_to(self.real_root) or not real.is_file():
            raise BoundaryError("the path leaves the workspace")
        return real

    def read(self, path) -> bytes:
        return self.resolve(path).read_bytes()

    def write(self, path, raw: bytes) -> None:
        target = self.resolve(path)
        tmp = target.with_name(f".{target.name}.tmp")
        tmp.write_bytes(raw)
        os.replace(tmp, target)

    def files(self) -> dict[str, bytes]:
        return {rel: (self.root / rel).read_bytes() for rel in sorted(self.known)}

    def listing(self) -> list[dict]:
        return [{"path": rel, "bytes": len(raw), "sha256": sha256(raw)} for rel, raw in self.files().items()]

    def unexpected(self) -> list[str]:
        """Files in the workspace that are not its known files (none may appear)."""
        found = {p.relative_to(self.root).as_posix() for p in self.root.rglob("*") if p.is_file() or p.is_symlink()}
        return sorted(found - self.known)


MAX_RESPONSE = 12000
SHORT_AT = 11800


def bound(text: str, limit: int = MAX_RESPONSE) -> tuple[str, bool, bytes]:
    """Bound one tool response (contract section 3.3); returns (text, shortened, unshortened bytes)."""
    raw = text.encode("utf-8")
    if len(raw) <= limit:
        return text, False, raw
    cut = raw[:SHORT_AT].decode("utf-8", errors="ignore")
    shown = len(cut.encode("utf-8"))
    return cut + f"\n[shortened by the runner: the first {shown} of {len(raw)} bytes are shown]", True, raw


def check_arguments(schema: dict, value, where: str = "arguments") -> str | None:
    """A small JSON-Schema check for the tool definitions' subset; returns an error or None."""
    kind = schema.get("type")
    types = kind if isinstance(kind, list) else [kind] if kind else []
    def is_type(t):
        return {"object": isinstance(value, dict), "array": isinstance(value, list),
                "string": isinstance(value, str), "null": value is None,
                "boolean": isinstance(value, bool),
                "integer": isinstance(value, int) and not isinstance(value, bool)}.get(t, False)
    if types and not any(is_type(t) for t in types):
        return f"{where} must be of type {'/'.join(types)}"
    if "enum" in schema and value not in schema["enum"]:
        return f"{where} must be one of {schema['enum']}"
    if isinstance(value, str):
        if len(value) < schema.get("minLength", 0) or len(value) > schema.get("maxLength", 1 << 30):
            return f"{where} has a length outside its bounds"
        if "pattern" in schema:
            import re
            if not re.search(schema["pattern"], value):
                return f"{where} does not match {schema['pattern']}"
    if isinstance(value, int) and not isinstance(value, bool):
        if value < schema.get("minimum", -(1 << 62)) or value > schema.get("maximum", 1 << 62):
            return f"{where} is outside its bounds"
    if isinstance(value, list):
        if len(value) < schema.get("minItems", 0) or len(value) > schema.get("maxItems", 1 << 30):
            return f"{where} has a number of items outside its bounds"
        if schema.get("uniqueItems") and len({repr(v) for v in value}) != len(value):
            return f"{where} must not repeat items"
        for i, item in enumerate(value):
            if "items" in schema:
                error = check_arguments(schema["items"], item, f"{where}[{i}]")
                if error:
                    return error
    if isinstance(value, dict):
        props = schema.get("properties", {})
        for name in schema.get("required", []):
            if name not in value:
                return f"{where} lacks {name}"
        if schema.get("additionalProperties") is False:
            extra = sorted(set(value) - set(props))
            if extra:
                return f"{where} has unknown fields {extra}"
        for name, sub in props.items():
            if name in value:
                error = check_arguments(sub, value[name], f"{where}.{name}")
                if error:
                    return error
    return None
