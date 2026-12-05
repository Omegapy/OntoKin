"""One SHA-256 over what a client of the concise interface is shown (C283, TASK-024, REQ-019; C282's script, copied).

    .venv/bin/python -B docs/engineering/stage3-geometry-repair-c283/checks/interface_freeze.py [--json]

The hashed document is canonical JSON (sorted keys, no spaces, UTF-8) of:

- ``interface``: the identifier ``INTERFACE_ID``;
- ``tools``: ``registry.tool_definitions()``, the answer of ``tools/list`` (each tool's name, description and
  input schema);
- ``card``: ``registry.card_text()``, the text of the ``card`` tool and of the generated CARD.md;
- ``help``: ``registry.help_text(topic)`` for every help topic, by topic.

Every judged session records this hash from the interface it was served (REQ-019); a session whose hash
differs from the freeze's used a different interface. The interface's code identity
(``interface_code_sha256``) is reported beside it and is not part of the hash.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[4]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from ontokin.authoring import INTERFACE_ID, interface_code_sha256, registry  # noqa: E402


def document() -> dict:
    return {"interface": INTERFACE_ID, "tools": registry.tool_definitions(), "card": registry.card_text(),
            "help": {topic: registry.help_text(topic) for topic in sorted(registry.HELP)}}


def canonical(value) -> bytes:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")


def freeze() -> dict:
    doc = document()
    return {"interface": INTERFACE_ID, "served_sha256": "sha256:" + hashlib.sha256(canonical(doc)).hexdigest(),
            "tools": [tool["name"] for tool in doc["tools"]], "help_topics": sorted(doc["help"]),
            "parts_sha256": {key: "sha256:" + hashlib.sha256(canonical(doc[key])).hexdigest()
                             for key in ("tools", "card", "help")},
            "interface_code_sha256": interface_code_sha256()}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--json", action="store_true", help="print the whole record, not only the hash")
    args = parser.parse_args(argv)
    record = freeze()
    print(json.dumps(record, indent=1) if args.json else record["served_sha256"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
