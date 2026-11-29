"""Run the recorded Blender executable in background mode, isolated from user configuration.

C273's harness, rebuild procedure and package use this one recipe (DEC-005):

* the executable is named by an explicit path, by default the approved Blender 4.3.2 for
  macOS arm64 under ``OntoKin-local/tools/`` beside the clone, outside every checkout;
* ``--background --factory-startup`` with ``--offline-mode`` and ``--disable-autoexec``, so
  no startup file, user preference or user add-on is read and no script in a file runs;
* the environment holds nothing but ``PATH``, a new empty ``HOME``, a new temporary
  directory and new empty ``BLENDER_USER_*`` directories, so that no user configuration,
  script, extension or data file can become an undeclared input;
* ``--python-exit-code 1``, so that a Python failure inside Blender is a failing exit
  status, and a prelude that switches off bytecode files, so that importing a route file
  writes nothing beside it.

Standard library only. This module computes no expected value and imports no OntoKin module.
"""
from __future__ import annotations

import hashlib
from pathlib import Path
import subprocess

BLENDER_VERSION = "4.3.2"
BLENDER_DIR_NAME = "blender-4.3.2-macos-arm64"
EXECUTABLE_IN_BUNDLE = "Blender.app/Contents/MacOS/Blender"
EXECUTABLE_LABEL = f"../OntoKin-local/tools/{BLENDER_DIR_NAME}/{EXECUTABLE_IN_BUNDLE}"
FLAGS = ("--background", "--factory-startup", "--offline-mode", "--disable-autoexec",
         "--python-exit-code", "1")
PRELUDE = "import sys; sys.dont_write_bytecode = True"
ISOLATED_DIRS = ("home", "tmp", "user-resources", "user-config", "user-scripts",
                 "user-extensions", "user-datafiles")


def checkout_root() -> Path:
    """The checkout that holds this file (repository root)."""
    return Path(__file__).resolve().parents[4]


def default_blender(root: Path | None = None) -> Path:
    """The approved executable beside the clone, seen from a checkout or one of its worktrees."""
    root = Path(root or checkout_root()).resolve()
    base = root.parent.parent if root.parent.name == "OntoKin-worktrees" else root.parent
    return base / "OntoKin-local" / "tools" / BLENDER_DIR_NAME / EXECUTABLE_IN_BUNDLE


def bundle_of(executable: Path) -> Path:
    """The application bundle that holds the executable."""
    executable = Path(executable)
    if executable.parent.name != "MacOS" or executable.parents[1].name != "Contents":
        raise ValueError(f"not an executable inside an application bundle: {executable.name}")
    return executable.parents[2]


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as stream:
        for block in iter(lambda: stream.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def isolated_env(scratch: Path) -> dict[str, str]:
    """A minimal environment with new, empty user directories under ``scratch``.

    ``scratch`` must not exist yet or be empty, so that each run starts from nothing.
    """
    scratch = Path(scratch)
    scratch.mkdir(parents=True, exist_ok=True)
    if any(scratch.iterdir()):
        raise ValueError("the isolation directory must be new or empty")
    dirs = {name: scratch / name for name in ISOLATED_DIRS}
    for directory in dirs.values():
        directory.mkdir()
    return {
        "PATH": "/usr/bin:/bin",
        "HOME": str(dirs["home"]),
        "TMPDIR": str(dirs["tmp"]) + "/",
        "LANG": "C",
        "LC_ALL": "C",
        "BLENDER_USER_RESOURCES": str(dirs["user-resources"]),
        "BLENDER_USER_CONFIG": str(dirs["user-config"]),
        "BLENDER_USER_SCRIPTS": str(dirs["user-scripts"]),
        "BLENDER_USER_EXTENSIONS": str(dirs["user-extensions"]),
        "BLENDER_USER_DATAFILES": str(dirs["user-datafiles"]),
    }


def describe_env() -> dict[str, str]:
    """The isolated environment's variables with the isolation directory as a label."""
    return {
        "PATH": "/usr/bin:/bin", "HOME": "<isolation>/home", "TMPDIR": "<isolation>/tmp/",
        "LANG": "C", "LC_ALL": "C",
        "BLENDER_USER_RESOURCES": "<isolation>/user-resources", "BLENDER_USER_CONFIG": "<isolation>/user-config",
        "BLENDER_USER_SCRIPTS": "<isolation>/user-scripts", "BLENDER_USER_EXTENSIONS": "<isolation>/user-extensions",
        "BLENDER_USER_DATAFILES": "<isolation>/user-datafiles",
    }


def command(blender: Path, script: Path, args: tuple | list = ()) -> list[str]:
    """The exact argument vector of one background run of ``script`` with ``args``."""
    return [str(blender), *FLAGS, "--python-expr", PRELUDE, "--python", str(script), "--",
            *(str(a) for a in args)]


def run(blender: Path, script: Path, args: tuple | list, scratch: Path, cwd: Path,
        timeout: float = 600.0) -> subprocess.CompletedProcess:
    """Run one isolated background invocation; output is captured, never inherited."""
    blender = Path(blender)
    if not blender.is_file():
        raise FileNotFoundError(f"Blender executable not found: {blender}")
    return subprocess.run(command(blender, script, args), cwd=str(cwd), env=isolated_env(scratch),
                          stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=timeout,
                          check=False)


def labelled(argv: list[str], labels: dict[str, str]) -> list[str]:
    """Replace machine-specific path prefixes by labels, longest prefix first."""
    ordered = sorted(labels.items(), key=lambda item: len(item[0]), reverse=True)
    result = []
    for item in argv:
        for prefix, label in ordered:
            if prefix and item.startswith(prefix):
                item = label + item[len(prefix):]
                break
        result.append(item)
    return result


def environment_labels(env: dict[str, str], scratch: Path) -> dict[str, str]:
    """The isolated environment with its scratch prefix replaced by a label."""
    prefix = str(Path(scratch))
    return {key: value.replace(prefix, "<isolation>") for key, value in sorted(env.items())}


if __name__ == "__main__":  # pragma: no cover - a convenience for people
    print(default_blender())
    print(" ".join(command(default_blender(), Path("SCRIPT.py"), ["ARG"])))
