"""Concise authoring interface ``ontokin.author/0.3`` (experimental; C276, extended in C277, repaired in C286).

A wrapper around the existing program service at ``ontokin.agent/0.2``. It lives in this
subpackage so that the implementation identity of the historical routes, a hash over the Python
files directly in ``ontokin/``, stays as it was; the interface publishes its own code identity.
"""
from __future__ import annotations

from functools import lru_cache
import hashlib
from pathlib import Path

INTERFACE_ID = "ontokin.author/0.3"


@lru_cache(maxsize=1)
def interface_code_sha256() -> str:
    """SHA-256 over the names and bytes of this subpackage's Python files, in name order."""
    digest = hashlib.sha256()
    for path in sorted(Path(__file__).parent.glob("*.py")):
        digest.update(path.name.encode("utf-8") + b"\0" + path.read_bytes() + b"\0")
    return "sha256:" + digest.hexdigest()
