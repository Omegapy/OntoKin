#!/usr/bin/env python3
"""C286 TASK-009: the adapter's tool listing before and after the lean tool set (REQ-001; the specification's D1).

    TMPDIR=... .venv/bin/python -B docs/engineering/authoring-repair-c286/checks/tool_listing.py \
        NEW_DIR docs/engineering/authoring-repair-c286/evidence/TOOLS.json

It starts ``python -m ontokin.authoring serve`` on a new project under NEW_DIR twice, once with its default listing
and once with ``--tools all``, asks each for ``tools/list`` and measures the list of definitions as compact JSON
(the measure of BEFORE.json's 0.2 figure: 13 tools, 6,578 characters). It records each listed tool's size and
the before figures read from BEFORE.json, and exits 1 if the default listing is not the registry's nine.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import platform
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[4]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from ontokin.authoring import INTERFACE_ID, interface_code_sha256, registry  # noqa: E402
from ontokin.authoring.interface import AuthoringInterface  # noqa: E402
from ontokin.authoring.mcp_client import StdioClient  # noqa: E402

BEFORE = ROOT / "docs/engineering/authoring-repair-c286/evidence/BEFORE.json"
START = ROOT / "docs/engineering/route-comparison-c284/routes/ontokin/starts/workbench-assembled.json"


def compact(value) -> str:
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"))


def listing(new_dir: Path, tools: str | None) -> list[dict]:
    client = StdioClient.start(store=new_dir / "store", project="workbench", outputs=new_dir / "out",
                               env={"PATH": "/usr/bin:/bin"}, cwd=ROOT, tools=tools)
    try:
        client.initialize()
        reply, _ = client.request("tools/list")
        return reply["result"]["tools"]
    finally:
        client.close()


def main(argv: list[str]) -> int:
    new_dir, output = Path(argv[1]), Path(argv[2])
    new_dir.mkdir(parents=True, exist_ok=False)
    bundle = json.loads(START.read_text(encoding="utf-8"))
    AuthoringInterface.create_project(new_dir / "store", "workbench", bundle, outputs=new_dir / "out").close()
    before = json.loads(BEFORE.read_text(encoding="utf-8"))
    measured = {}
    for name, tools in (("default", None), ("all", "all")):
        listed = listing(new_dir, tools)
        text = compact(listed)
        measured[name] = {"tools": len(listed), "names": [t["name"] for t in listed],
                          "compact_json_characters": len(text), "compact_json_utf8_bytes": len(text.encode()),
                          "compact_json_sha256": hashlib.sha256(text.encode()).hexdigest(),
                          "tools_list_result_compact_characters": len(compact({"tools": listed})),
                          "per_tool_characters": {t["name"]: len(compact(t)) for t in listed},
                          "registry_equal": listed == registry.tool_definitions("model" if tools is None else "all")}
    failures = []
    if measured["default"]["names"] != registry.operations("model") or len(measured["default"]["names"]) != 9:
        failures.append(f"default listing {measured['default']['names']}")
    if not all(m["registry_equal"] for m in measured.values()):
        failures.append("an adapter's listing differs from the registry's definitions")
    old = next(v for k, v in before.items() if isinstance(v, dict) and v.get("expected", {}).get("tools") == 13)
    head = subprocess.run(["git", "-C", str(ROOT), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    dirty = subprocess.run(["git", "-C", str(ROOT), "status", "--porcelain", "--", "ontokin"],
                           capture_output=True, text=True).stdout.strip()
    record = {"record": "C286 TASK-009: the adapter's tool listing before and after the lean tool set (REQ-001)",
              "note": "Engineering measurement of the list of tool definitions that a client receives from tools/list; "
                      "it states no advantage.",
              "source_revision": head, "ontokin_tree_clean": not dirty, "interface": INTERFACE_ID,
              "interface_code_sha256": interface_code_sha256(), "check_sha256": hashlib.sha256(
                  Path(__file__).read_bytes()).hexdigest(), "python": platform.python_version(),
              "command": "TMPDIR=... .venv/bin/python -B docs/engineering/authoring-repair-c286/checks/tool_listing.py "
                         "NEW_DIR docs/engineering/authoring-repair-c286/evidence/TOOLS.json",
              "measure": "len(json.dumps(tools, ensure_ascii=False, separators=(',', ':'))) of the tools/list result's tools",
              "before": {"interface": "ontokin.author/0.2", "source": "evidence/BEFORE.json",
                         "tools": old["expected"]["tools"], "compact_json_characters": old["compact_json_characters_ensure_ascii_false"],
                         "tools_list_result_compact_characters": old["tools_list_result_compact_characters"]},
              "after": measured,
              "change_default_listing": {"tools": measured["default"]["tools"] - old["expected"]["tools"],
                                         "compact_json_characters": measured["default"]["compact_json_characters"]
                                         - old["compact_json_characters_ensure_ascii_false"]},
              "failures": failures, "passed": not failures}
    output.write_text(json.dumps(record, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"passed": record["passed"], "before": record["before"],
                      "default": {k: measured["default"][k] for k in ("tools", "compact_json_characters")},
                      "all": {k: measured["all"][k] for k in ("tools", "compact_json_characters")}}))
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
