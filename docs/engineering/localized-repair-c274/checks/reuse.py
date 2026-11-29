"""The reused components of C255, C272 and C273, each loaded from its pinned bytes (C274 checks).

Every reused file is read once, its SHA-256 is compared with the pin below, and the module is
executed from exactly the bytes that were hashed, as C272's ``observe.pinned`` and C273's
``c255.load_pinned`` do. A changed file is refused with ``PinFault``.

Module names. The reused files import each other by plain names (C272's ``score`` imports
``observe`` and ``semantic_observe``; C273's checks import ``c255``, ``route_extension``,
``score_route`` and ``glb_reader``). Each family is loaded under names of its own
(``_c274_c272_*``, ``_c274_c273_*``); the plain names exist in ``sys.modules`` only while a
family is being executed and are restored afterwards, so that nothing here shadows another
module of the same plain name in the process (C272's ``runner.py`` beside the trial's
``runner/`` package, the two ``glb_edit.py`` of C272 and C273).

Standard library only. Nothing here imports the OntoKin product, the trial's ``runner/`` or its
``inputs/``. C272's ``runner.py`` is loaded for its pure functions only (``accepted_identity``,
``translate_diagnostic``, ``encode_authority``); the product is imported by none of them.
"""
from __future__ import annotations

import hashlib
import importlib.util
from pathlib import Path
import sys

CHECKS = Path(__file__).resolve().parent
SCOPE = CHECKS.parent
ENGINEERING = SCOPE.parent
REPO = CHECKS.parents[3]

C272 = "docs/engineering/localized-repair-c272/"
C273_CHECKS = "docs/engineering/localized-repair-c273/checks/"
C273_HARNESS = "docs/engineering/localized-repair-c273/harness/"

# Full SHA-256 of every reused file at the base a5382960 (REUSE.md lists their prefixes).
PINS = {
    "docs/engineering/localized-repair-c255/oracle.py": "b7275bd40bd429397ce6db5608bc025493a5e92cfc378f70e05cc799f50ff593",
    C272 + "runner.py": "b41a4ca4917fe2241659783c8a1f9070ee34df44ac02c0d524be29a2e18039f9",
    C272 + "score.py": "0def2441cf34fa5cacf5591a308eb8f178557eda485653e9df0709a8b2d9288f",
    C272 + "observe.py": "11e167fbd70e3acb12092d796b78740846e93049c25932cbf0910602d87c4a63",
    C272 + "semantic_observe.py": "7ec262576f5f722015a16baf7b10467ebb6d0cb3a4ab0393ebc10b1a97b73c4a",
    C272 + "glb_edit.py": "82290c283bbb2f789cbaccb40f6293989815aadb2a62b8486461aaa1a48c899e",
    C272 + "controls.py": "7c9ef76121814d4d5cf7d459322884c5cd0ac096a7e9068b2b63e0411525c6e8",
    C272 + "rebuild.py": "e41c5f20a40362de376778c94ce5ed8822ed1116595889acce3fd20967ea04b8",
    C272 + "rebuild_entry.py": "cacf088649f70796a4074e4d15da3846b37b1604df8ead3f5fe18c78878d8780",
    C273_CHECKS + "c255.py": "09695fe1c054bf9e1aaeab3753953880699596364b911f79aff316e8dc896aa7",
    C273_CHECKS + "route_extension.py": "f2da6154824ac6b3d44b051a5e300232bf3567956884305d7862ab38969c1743",
    C273_CHECKS + "score_route.py": "d31a34d5b0aa4b6d3a8ffbd61503fa7985e5a8fe84adc8810f86b28f3ca10b92",
    C273_CHECKS + "judge.py": "1ac1ca2f8792e2b8c5ea4b3b17e6785a420484065c80aa0bd45bceac897dbcc4",
    C273_CHECKS + "glb_reader.py": "b904ce4b039f00f5f3947fe8ad3914366817294b6dccac8653560d08fb1d630a",
    C273_CHECKS + "glb_edit.py": "87d16cdc4609097b39c3ad3c407682e4e36fca3b499f7143a56df0eb075596c1",
    C273_HARNESS + "staging.py": "ef2a1fd45d7ade79ddc29aac8ce641a5eb293c6033482be2e79c7c8ac8c7dcea",
    C273_HARNESS + "records.py": "3d8cc64cbfcafbe868b05ebac1c78a9b51b57bee0651db0f7469b7524d500f64",
    C273_HARNESS + "rebuild.py": "38e1fff4ce19714dd6bb53fc5e980511ad70c2cbab15d677a9e964da7186b4f7",
    C273_HARNESS + "route.py": "797732571958b3e811ae6c87a0035c874a386908a0d27d48f992202f2dbd0f67",
    C273_HARNESS + "blender_env.py": "a77950c40ed29920c6ca9701827dd167e826513f37aee4359bd2b8e073603f49",
    C273_HARNESS + "client.py": "7db13baa971a992f01a89f4bef22659beaac9f621c4ca2859216865d7fef71b5",
}
# Committed records the checks read (their bytes, not code).
DATA_PINS = {
    "docs/engineering/localized-repair-c273/blender_route/MANIFEST.json": "edb680fdb8def30a4ea6f2bc6cc722bc19dc4b02470b7c84936ba2b195c2e6d4",
    "docs/engineering/localized-repair-c273/evidence/BLENDER-DEPENDENCY.json": "ec29b569ce88cf7a11676e346e08094475ac40f13a1bc98a311b2ba349a3be0c",
    "docs/engineering/localized-repair-c273/EXPOSURE-MANIFEST.json": "d13bedda0ba26617cb38bbb82853ebbe8018639f498ad9cdaf1493f617926366",
    "docs/engineering/localized-repair-c253/RUN-PLAN.json": "f0338df8f33d4a9c58aa9b41d03c22260f22a0820b3e17ac834e65059d74d86b",
}
RUN_PLAN = "docs/engineering/localized-repair-c253/RUN-PLAN.json"
ROUTE_MANIFEST = "docs/engineering/localized-repair-c273/blender_route/MANIFEST.json"
DEPENDENCY = "docs/engineering/localized-repair-c273/evidence/BLENDER-DEPENDENCY.json"
EXPOSURE = "docs/engineering/localized-repair-c273/EXPOSURE-MANIFEST.json"

_LOADED: dict[str, object] = {}


class PinFault(Exception):
    """A reused file is missing, a link, or not its pinned bytes."""

    def __init__(self, code: str, detail: str):
        self.code, self.detail = code, detail
        super().__init__(f"{code}: {detail}")


def sha256(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def pinned_bytes(relative: str) -> bytes:
    """The bytes of a reused file or committed record, refused unless they are the pinned ones."""
    expected = PINS.get(relative) or DATA_PINS.get(relative)
    if expected is None:
        raise PinFault("COMPONENT_PIN", f"{relative}: no pin")
    path = REPO / relative
    if path.is_symlink() or not path.is_file():
        raise PinFault("COMPONENT_PIN", f"{relative}: missing or a link")
    raw = path.read_bytes()
    if sha256(raw) != expected:
        raise PinFault("COMPONENT_PIN", f"{relative}: the bytes are not the pinned ones")
    return raw


def _execute(relative: str, name: str):
    raw = pinned_bytes(relative)
    path = REPO / relative
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    try:
        exec(compile(raw, str(path), "exec", dont_inherit=True), module.__dict__)
    except BaseException:
        del sys.modules[name]
        raise
    return module


def _family(prefix: str, files: list[tuple[str, str]]) -> dict:
    """Load modules that import each other by plain names; the plain names are restored afterwards."""
    saved = {plain: sys.modules.get(plain) for _, plain in files}
    loaded = {}
    try:
        for relative, plain in files:
            module = _execute(relative, prefix + plain)
            sys.modules[plain] = module
            loaded[plain] = module
    finally:
        for plain, previous in saved.items():
            if previous is None:
                sys.modules.pop(plain, None)
            else:
                sys.modules[plain] = previous
    return loaded


def c273() -> dict:
    """C273's checks: ``c255`` (its pinned C255 loader), ``glb_reader``, ``route_extension``, ``score_route``, ``judge``."""
    if "c273" not in _LOADED:
        _LOADED["c273"] = _family("_c274_c273_", [(C273_CHECKS + "c255.py", "c255"),
                                                  (C273_CHECKS + "glb_reader.py", "glb_reader"),
                                                  (C273_CHECKS + "route_extension.py", "route_extension"),
                                                  (C273_CHECKS + "score_route.py", "score_route"),
                                                  (C273_CHECKS + "judge.py", "judge")])
        # C273's loader executes C255 from its own pin; it must be the same bytes as ours.
        oracle_pin = PINS["docs/engineering/localized-repair-c255/oracle.py"]
        if _LOADED["c273"]["c255"].ORACLE_SHA256 != oracle_pin:
            raise PinFault("COMPONENT_PIN", "C273's C255 pin differs from this scope's")
    return _LOADED["c273"]


def c272() -> dict:
    """C272's ``observe``, ``semantic_observe``, ``score``, ``glb_edit`` and ``controls`` (C255 through ``observe.pinned``).

    ``controls`` is loaded for its ``rebind`` (the sidecar's binding to an altered GLB) only.
    """
    if "c272" not in _LOADED:
        _LOADED["c272"] = _family("_c274_c272_", [(C272 + "observe.py", "observe"),
                                                  (C272 + "semantic_observe.py", "semantic_observe"),
                                                  (C272 + "score.py", "score"),
                                                  (C272 + "glb_edit.py", "glb_edit"),
                                                  (C272 + "controls.py", "controls")])
    return _LOADED["c272"]


def single(relative: str, name: str):
    """One reused file that imports only the standard library, under a name of its own."""
    key = "single:" + relative
    if key not in _LOADED:
        _LOADED[key] = _execute(relative, name)
    return _LOADED[key]


def c272_runner():
    """C272's runner, for ``accepted_identity``, ``translate_diagnostic`` and ``encode_authority`` only."""
    return single(C272 + "runner.py", "_c274_c272_runner")


def c272_glb_edit():
    return c272()["glb_edit"]


def c273_glb_edit():
    return single(C273_CHECKS + "glb_edit.py", "_c274_c273_glb_edit")


def oracle():
    """C255's ``oracle.py`` as C273's checks load it (used for the Blender route and constants)."""
    return c273()["c255"].oracle()


def oracle_c272():
    """C255's ``oracle.py`` as C272's ``observe.pinned`` loads it (used for the OntoKin route)."""
    return c272()["score"].ORACLE


def same_repository(repo_root: Path) -> Path:
    """The repository whose files the checks load must be the one the caller names."""
    root = Path(repo_root).resolve()
    if root != REPO.resolve():
        raise PinFault("REPOSITORY", "repo_root is not the checkout that holds these checks")
    return root
