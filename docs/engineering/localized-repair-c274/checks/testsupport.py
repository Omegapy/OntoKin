"""Shared helpers of the checks' tests: constructed records built once per process (tests only).

The records are constructed (``constructed.LABEL``), never attempts. They are written under the
checking worker's scratch directory, ``deliveries.runs_dir()/tests/<process>``, outside every
checkout.
"""
from __future__ import annotations

import os
from pathlib import Path
import shutil
import sys
import tempfile

CHECKS = Path(__file__).resolve().parent
if str(CHECKS) not in sys.path:
    sys.path.insert(0, str(CHECKS))

import deliveries  # noqa: E402
import outcomes  # noqa: E402
import reuse  # noqa: E402
import scenarios  # noqa: E402

_ROOT = []
_BUILT: dict = {}
_JUDGED: dict = {}


def root() -> Path:
    if not _ROOT:
        base = deliveries.runs_dir() / "tests"
        base.mkdir(parents=True, exist_ok=True)
        _ROOT.append(Path(tempfile.mkdtemp(prefix=f"run-{os.getpid()}-", dir=base)))
    return _ROOT[0]


def fresh(name: str) -> Path:
    """A new directory for one test's own record."""
    path = root() / "own" / name
    if path.exists():
        shutil.rmtree(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    return path


def record(name: str, route: str) -> Path:
    key = (name, route)
    if key not in _BUILT:
        _BUILT[key] = scenarios.build(name, route, root() / "scenarios" / route / name)
    return _BUILT[key]


def judged(name: str, route: str) -> dict:
    key = (name, route)
    if key not in _JUDGED:
        _JUDGED[key] = outcomes.judge_attempt(record(name, route), reuse.REPO)
    return _JUDGED[key]


def copy_record(name: str, route: str, to: str) -> Path:
    target = fresh(to)
    shutil.copytree(record(name, route), target)
    return target
