"""C255's unchanged checker, loaded from its pinned bytes (contract version 3, section 4.1).

As C272's ``observe.pinned`` does, the file is read once, its SHA-256 is compared with the pin,
the module is registered in ``sys.modules`` and only then executed, from exactly the bytes that
were hashed. A changed file is refused. Nothing here computes an expected value: the expected
states come from C255's own ``expected_state`` on its own frozen corpus.

Standard library only; it imports no OntoKin product module and nothing of the Blender design.
"""
from __future__ import annotations

import hashlib
import importlib.util
from pathlib import Path
import sys

CHECKS = Path(__file__).resolve().parent
C273 = CHECKS.parent
ENGINEERING = CHECKS.parents[1]
REPO = CHECKS.parents[3]
ORACLE_RELATIVE = "docs/engineering/localized-repair-c255/oracle.py"
ORACLE_SHA256 = "b7275bd40bd429397ce6db5608bc025493a5e92cfc378f70e05cc799f50ff593"
MODULE_NAME = "_c273_checks_c255_oracle"
DEPENDENCY_RELATIVE = "docs/engineering/localized-repair-c273/evidence/BLENDER-DEPENDENCY.json"
CONTRACT_VERSION = 3

_CORPUS = []


class PinFault(Exception):
    """C255's file is missing, a link, or not the pinned bytes."""

    def __init__(self, code: str, detail: str):
        self.code, self.detail = code, detail
        super().__init__(f"{code}: {detail}")


def load_pinned(path: Path, expected_sha256: str, module_name: str):
    """Execute one file as a module from exactly the bytes whose SHA-256 equals the pin."""
    path = Path(path)
    if path.is_symlink() or not path.is_file():
        raise PinFault("COMPONENT_PIN", f"{path.name}: missing or a link")
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != expected_sha256:
        raise PinFault("COMPONENT_PIN", f"{path.name}: the bytes are not the pinned ones")
    spec = importlib.util.spec_from_file_location(module_name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[module_name] = module
    try:
        exec(compile(raw, str(path), "exec", dont_inherit=True), module.__dict__)
    except BaseException:
        del sys.modules[module_name]
        raise
    return module


def oracle():
    """C255's ``oracle.py`` as a module, executed from its verified bytes."""
    if MODULE_NAME in sys.modules:
        return sys.modules[MODULE_NAME]
    return load_pinned(REPO / ORACLE_RELATIVE, ORACLE_SHA256, MODULE_NAME)


def corpus():
    """C255's frozen corpus, loaded once with C255's own authority and source checks."""
    if not _CORPUS:
        _CORPUS.append(oracle().load_corpus(REPO))
    return _CORPUS[0]


def expected(case_id: str, phase: str) -> dict:
    """C255's independent expectations for a case and phase ("start" or "final")."""
    return oracle().expected_state(corpus(), case_id, phase)


def committed_dependency() -> tuple[dict, bytes]:
    """The committed BLENDER-DEPENDENCY.json, parsed strictly, with its bytes."""
    path = REPO / DEPENDENCY_RELATIVE
    raw = path.read_bytes()
    return oracle().read_json(path), raw


def exporter_generator(dependency: dict) -> str:
    """The ``asset.generator`` text of the exporter version that the dependency record names."""
    version = dependency["identity"]["gltf_exporter"]["version"]
    return "Khronos glTF Blender I/O v" + ".".join(str(int(x)) for x in version)
