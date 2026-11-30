"""Artifact handles of the concise interface: small records that name bytes without carrying them.

A handle is ``{kind, uri, path, revision, sha256, media_type, bytes, state}``. The bytes live in
files that the interface itself wrote under its output directory, named by their SHA-256; a
client that shares the filesystem reads ``path``, any other client reads ``uri`` through the
adapter. Nothing here accepts a path from a caller.
"""
from __future__ import annotations

import hashlib
from pathlib import Path
import re

MEDIA = {"glb": ("model/gltf-binary", ".glb"), "semantic": ("application/json", ".semantic.json"),
         "preview": ("image/png", ".png"), "preview-large": ("image/png", ".large.png")}
URI = re.compile(r"ontokin-author://(?P<project>[A-Za-z0-9._:-]+)/(?P<kind>glb|semantic|preview|preview-large)/(?P<sha>[0-9a-f]{64})")


def sha256(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


class ArtifactFiles:
    def __init__(self, outputs: Path, project: str):
        self.root = Path(outputs).resolve() / "artifacts"
        self.project = project

    def path(self, kind: str, digest: str) -> Path:
        return self.root / (digest + MEDIA[kind][1])

    def write(self, kind: str, raw: bytes) -> str:
        """Write bytes once under their digest; an existing file must hold the same bytes."""
        digest = sha256(raw)
        target = self.path(kind, digest)
        target.parent.mkdir(parents=True, exist_ok=True)
        if target.exists():
            if sha256(target.read_bytes()) != digest:
                raise ValueError(f"artifact file {target.name} does not hold the bytes its name binds")
            return digest
        temporary = target.with_name(target.name + ".partial")
        temporary.write_bytes(raw)
        temporary.replace(target)
        return digest

    def handle(self, kind: str, digest: str, revision: str, accepted: str | None, *, state: str | None = None) -> dict:
        path = self.path(kind, digest)
        size = path.stat().st_size if path.exists() else None
        if state is None:
            state = "ready" if size is not None else "not_ready"
            if state == "ready" and accepted is not None and revision != accepted:
                state = "stale"
        return {"kind": kind, "uri": f"ontokin-author://{self.project}/{kind}/{digest}", "path": str(path),
                "revision": revision, "sha256": "sha256:" + digest, "media_type": MEDIA[kind][0],
                "bytes": size, "state": state}

    def resolve(self, uri: str) -> tuple[str, bytes]:
        """Map a handle's URI to the bytes of a file this interface wrote; verify them."""
        match = URI.fullmatch(uri)
        if match is None or match["project"] != self.project:
            raise KeyError(uri)
        path = self.path(match["kind"], match["sha"])
        if not path.is_file():
            raise KeyError(uri)
        raw = path.read_bytes()
        if sha256(raw) != match["sha"]:
            raise KeyError(uri)
        return MEDIA[match["kind"]][0], raw

    def listing(self) -> list[dict]:
        out = []
        if not self.root.is_dir():
            return out
        for path in sorted(self.root.iterdir()):
            for kind, (media, suffix) in MEDIA.items():
                stem = path.name[: -len(suffix)] if path.name.endswith(suffix) else None
                if stem and re.fullmatch(r"[0-9a-f]{64}", stem) and (kind != "preview" or not path.name.endswith(".large.png")):
                    out.append({"uri": f"ontokin-author://{self.project}/{kind}/{stem}", "name": path.name, "mimeType": media})
                    break
        return out
