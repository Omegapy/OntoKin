"""Shared helpers of the C274 trial runner (standard library only).

Paths, digests, canonical JSON, time, and loading a reused file of C272 or C273 by its path
under a distinct module name, so that the reused files are imported and never edited.
"""
from __future__ import annotations

import datetime
import hashlib
import importlib.util
import json
from pathlib import Path
import re
import sys

RUNNER = Path(__file__).resolve().parent
SCOPE = RUNNER.parent
ROOT = SCOPE.parents[2]
C253 = ROOT / "docs/engineering/localized-repair-c253"
C255 = ROOT / "docs/engineering/localized-repair-c255"
C272 = ROOT / "docs/engineering/localized-repair-c272"
C273 = ROOT / "docs/engineering/localized-repair-c273"
RUN_PLAN = C253 / "RUN-PLAN.json"
AMENDMENT = SCOPE / "RUN-PLAN-AMENDMENT-1.json"   # the owner's amendment of 2026-11-29 (PLAN-DECISION.md)
EXPOSURE = C273 / "EXPOSURE-MANIFEST.json"
INPUTS = SCOPE / "inputs" / "INPUTS.json"
CONTRACT_VERSION = 5
RECORD_SCHEMA = "ontokin.c274.attempt-record/1"
PROTOCOL_VERSION = "C253/0.1"
ROUTES = ("ontokin", "blender_python")
CASES = ("V1", "V2", "N1")
EMPTY_SHA256 = hashlib.sha256(b"").hexdigest()


def sha256(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def canonical(value) -> bytes:
    """The record's canonical JSON form (contract appendix A.2)."""
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False).encode("utf-8")


def utc_now() -> str:
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%fZ")


def file_set_digest(files: dict[str, str]) -> str:
    """SHA-256 of the sorted lines PATH<TAB>SHA256<LF> (C273's source revision form)."""
    lines = "".join(f"{path}\t{digest}\n" for path, digest in sorted(files.items()))
    return sha256(lines.encode("utf-8"))


_loaded: dict[str, object] = {}


def load(name: str, path: Path, extra_path: Path | None = None):
    """Import one reused file by path under NAME; EXTRA_PATH goes on sys.path for its own imports."""
    if name in _loaded:
        return _loaded[name]
    if extra_path is not None and str(extra_path) not in sys.path:
        sys.path.insert(0, str(extra_path))
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    _loaded[name] = module
    return module


def c273_harness(module: str):
    """A module of C273's unchanged harness (staging, route, rebuild, records, blender_env)."""
    return load(f"c273_{module}", C273 / "harness" / f"{module}.py", C273 / "harness")


_ABSOLUTE = re.compile(r"(?<![\w.])/(?:Users|Volumes|private|tmp|var|home|opt)(?:/[^\s\"':,)\]]*)?")


def scrub(text: str, labels: dict[str, str]) -> str:
    """Replace the given host paths by labels, then any remaining absolute host path by <host>."""
    for path, label in sorted(labels.items(), key=lambda item: -len(item[0])):
        if path:
            text = text.replace(path, label)
    return _ABSOLUTE.sub("<host>", text)
