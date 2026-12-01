"""Build each specimen's bundle.json from its committed .ok files (C277).

The pins in each entry's import lines are the SHA-256 of the module files, so the bundle is
the exact set of committed bytes. Run from the repository root:

    .venv/bin/python -B docs/engineering/stage2-geometry-c277/specimens/bundles.py [--check]
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
EXAMPLES = ROOT / "examples/authoring"
TARGETS = EXAMPLES / "design-targets/targets.ok"
COMPONENTS = EXAMPLES / "wheel-tire/components.ok"
# example directory -> modules it imports: (package id, version, file)
SPECIMENS = {
    "design-targets": [("ontokin.compact-car-targets", "0.1.0", TARGETS)],
    "wheel-tire": [("ontokin.compact-car-targets", "0.1.0", TARGETS), ("ontokin.wheel-tire-components", "0.1.0", COMPONENTS)],
    "curved-panel": [("ontokin.compact-car-targets", "0.1.0", TARGETS)],
    "instrument-housing": [],
    "material-set": [],
    "static-assembly": [("ontokin.compact-car-targets", "0.1.0", TARGETS), ("ontokin.wheel-tire-components", "0.1.0", COMPONENTS)],
}
PIN = re.compile(r'(import \w+ @ "[^"]+" from "(?P<package>[^"]+)" version "[^"]+"\s+digest ")(sha256:[0-9a-f]{64}|PIN)(";)')


def pin(text: str, modules) -> str:
    digests = {package: "sha256:" + hashlib.sha256(path.read_bytes()).hexdigest() for package, _, path in modules}
    return PIN.sub(lambda m: m.group(1) + digests[m.group("package")] + m.group(4), text)


def build(name: str) -> tuple[str, dict]:
    directory = EXAMPLES / name
    modules = SPECIMENS[name]
    entry = pin((directory / "main.ok").read_text(encoding="utf-8"), modules)
    bundle = {"schema_version": "ontokin.bundle/0.1", "entry": {"filename": "main.ok", "source": entry},
              "modules": [{"package_id": package, "version": version, "filename": path.name,
                           "source": path.read_text(encoding="utf-8")} for package, version, path in modules]}
    return entry, bundle


def main(argv=None) -> int:
    check = "--check" in (argv if argv is not None else sys.argv[1:])
    stale = []
    for name in SPECIMENS:
        directory = EXAMPLES / name
        if not (directory / "main.ok").exists():
            continue
        entry, bundle = build(name)
        text = json.dumps(bundle, indent=1, ensure_ascii=False) + "\n"
        targets = {directory / "main.ok": entry, directory / "bundle.json": text}
        for path, content in targets.items():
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
