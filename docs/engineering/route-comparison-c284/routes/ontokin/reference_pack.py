#!/usr/bin/env python3
"""The OntoKin route's reference information as its interface serves it (C284, TASK-013; REQ-010).

    .venv/bin/python -B docs/engineering/route-comparison-c284/routes/ontokin/reference_pack.py [--check]

The OntoKin route's reference information is the product's own: the concise interface's ``card`` and its ``help``
topics (``ontokin/authoring/registry.py``), unchanged. This writes a copy of each, exactly as ``card_text()`` and
``help_text(topic)`` return them, under ``routes/ontokin/reference/`` (``CARD.md``, ``help/<topic>.md``), so that the
two routes' reference information can be read side by side and searched (REFERENCE-COMPARISON.md,
``checks/worked_solutions.py``). The copy is not what the agent receives: the agent calls ``card`` and ``help`` on the
served interface, whose hash the runner verifies. ``--check`` reports any copy that differs from what the product
serves. It runs with the checkout on ``sys.path`` (``-B``, not ``-I``), as the product's own commands do.
"""
from __future__ import annotations

import argparse
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from ontokin.authoring import registry  # noqa: E402

OUT = HERE / "reference"


def files() -> dict:
    out = {OUT / "CARD.md": registry.card_text()}
    for topic in sorted(registry.HELP):
        out[OUT / "help" / f"{topic}.md"] = registry.help_text(topic)
    return {path: text if text.endswith("\n") else text + "\n" for path, text in out.items()}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args(argv)
    stale = []
    expected = files()
    present = set(OUT.rglob("*.md")) if OUT.exists() else set()
    for path in sorted(present - set(expected)):
        stale.append(f"not served: {path.relative_to(ROOT)}")
    for path, text in expected.items():
        if (path.read_text(encoding="utf-8") if path.exists() else None) != text:
            stale.append(f"stale: {path.relative_to(ROOT)}")
            if not args.check:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(text, encoding="utf-8")
    for line in stale:
        print(line if args.check else line.replace("stale:", "wrote:"))
    return 1 if args.check and stale else 0


if __name__ == "__main__":
    sys.exit(main())
