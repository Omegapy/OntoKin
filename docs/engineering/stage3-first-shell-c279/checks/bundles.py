"""Build each C279 project's bundle.json from its committed .ok files (C279; the form of C277's bundles.py).

The pins in each source's import lines are the SHA-256 of the imported module files, so a bundle is
the exact set of committed bytes. Run from the repository root:

    .venv/bin/python -B docs/engineering/stage3-first-shell-c279/checks/bundles.py [--check]
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
EXAMPLES = ROOT / "examples/authoring"
TARGETS = ("ontokin.compact-car-targets", "0.1.0", EXAMPLES / "design-targets/targets.ok")
COMPONENTS = ("ontokin.wheel-tire-components", "0.1.0", EXAMPLES / "wheel-tire/components.ok")
DIMENSIONS = ("ontokin.compact-car-dimensions", "0.1.0", EXAMPLES / "compact-car-shell/dimensions.ok")
BODY = ("ontokin.compact-car-body", "0.1.0", EXAMPLES / "compact-car-shell/body.ok")
# project directory -> the modules of its bundle, in dependency order
PROJECTS = {
    "body-section": [TARGETS, DIMENSIONS],
    "compact-car-shell": [TARGETS, COMPONENTS, DIMENSIONS, BODY],
}
PIN = re.compile(r'(import \w+ @ "[^"]+" from "(?P<package>[^"]+)" version "[^"]+"\s+digest ")(sha256:[0-9a-f]{64}|sha256:PIN|PIN)(";)')


def digest(path: Path) -> str:
    return "sha256:" + hashlib.sha256(path.read_bytes()).hexdigest()


def pin(text: str, modules) -> str:
    digests = {package: digest(path) for package, _, path in modules}
    return PIN.sub(lambda m: m.group(1) + digests[m.group("package")] + m.group(4), text)


def pinned_modules(modules):
    """Pin each module's own imports first (a module's bytes then include its pins)."""
    for package, _, path in modules:
        if path.exists():
            text = path.read_text(encoding="utf-8")
            pinned = pin(text, [m for m in modules if m[0] != package])
            if pinned != text:
                path.write_text(pinned, encoding="utf-8")


def build(name: str) -> tuple[str, dict]:
    modules = PROJECTS[name]
    entry = pin((EXAMPLES / name / "main.ok").read_text(encoding="utf-8"), modules)
    bundle = {"schema_version": "ontokin.bundle/0.1", "entry": {"filename": "main.ok", "source": entry},
              "modules": [{"package_id": package, "version": version, "filename": path.name,
                           "source": path.read_text(encoding="utf-8")} for package, version, path in modules]}
    return entry, bundle


def main(argv=None) -> int:
    check = "--check" in (argv if argv is not None else sys.argv[1:])
    stale = []
    for name, modules in PROJECTS.items():
        directory = EXAMPLES / name
        if not (directory / "main.ok").exists():
            continue
        if not check:
            pinned_modules(modules)
        entry, bundle = build(name)
        text = json.dumps(bundle, indent=1, ensure_ascii=False) + "\n"
        for path, content in {directory / "main.ok": entry, directory / "bundle.json": text}.items():
            current = path.read_text(encoding="utf-8") if path.exists() else None
            if current != content:
                stale.append(str(path.relative_to(ROOT)))
                if not check:
                    path.write_text(content, encoding="utf-8")
    for path in stale:
        print(("stale: " if check else "wrote: ") + path)
    return 1 if check and stale else 0


if __name__ == "__main__":
    sys.exit(main())
