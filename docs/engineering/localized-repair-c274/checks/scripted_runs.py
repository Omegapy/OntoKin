#!/usr/bin/env python3
"""Actual deliveries for the checks' tests and controls: C272's and C273's own scripted runs (child process).

    python -I -B scripted_runs.py --route ontokin|blender_python --out NEW_DIR [--install-env ENV]

This file runs as a child process of ``deliveries.py`` so that the checks' own process never
imports the product: here C272's unchanged ``runner.run_case`` drives the real Agent/0.2 service
for V1, V2 and N1 (and, with C272's own variant hook, V1 written as ``0.750[m]``, a further
accepted state for the tests), and C272's unchanged ``rebuild.rebuild_case`` rebuilds each retained source in
a new empty workspace with an installed environment that ``deliveries.py`` verified; or C273's
unchanged ``client.run_case`` takes each case through the shared harness with the recorded
Blender executable, its rebuild included. Each reused file is checked against its pin first.

These are the scripted clients' runs, not trial attempts and not evidence of a model.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
CASES = ("V1", "V2", "N1")


def _verify(relatives: list[str]) -> None:
    sys.path.insert(0, str(HERE))
    import reuse  # noqa: E402  (pins only)
    for relative in relatives:
        reuse.pinned_bytes(relative)


def ontokin(out: Path, install_env: Path | None) -> dict:
    c272 = REPO / "docs/engineering/localized-repair-c272"
    _verify(["docs/engineering/localized-repair-c272/runner.py", "docs/engineering/localized-repair-c272/rebuild.py",
             "docs/engineering/localized-repair-c272/rebuild_entry.py"])
    sys.path.insert(0, str(c272))
    import rebuild  # noqa: E402
    import runner  # noqa: E402
    summary = {"route": "ontokin", "cases": {}}
    work = out / "rebuild-work"
    if install_env is not None:
        (work / "workspaces").mkdir(parents=True)
        (work / "home").mkdir()
        os.symlink(install_env, work / "install-env")
    def other_form(patch, program):
        """A correct change in another textual form (0.750[m]): a further actual accepted state."""
        return [{**patch, "replacement": "0.750[m]"}]
    for case, label, variant in [(c, c, None) for c in CASES] + [("V1", "V1-other-form", other_form)]:
        outcome = runner.run_case(case, out, label=label, variant=variant)
        case = label
        row = {"status": outcome["status"], "error": outcome.get("error")}
        if outcome["status"] == "completed" and install_env is not None:
            authority = json.loads((out / "cases" / case / "record/authority.json").read_text())
            sources = {n: bytes.fromhex(v["data"]) for n, v in authority["retained"]["sourceFiles"].items()}
            record = rebuild.rebuild_case(work, {"install_python": str(work / "install-env/bin/python")}, f"{case}-1", sources)
            keep = out / "cases" / case / "rebuild"
            keep.mkdir()
            for name, raw in (record.get("artifacts") or {}).items():
                (keep / name).write_bytes(raw)
            portable = {k: v for k, v in record.items() if k not in ("artifacts", "sources_used")}
            portable["artifacts"] = {n: hashlib.sha256(b).hexdigest() for n, b in (record.get("artifacts") or {}).items()}
            portable["sources_used"] = {n: hashlib.sha256(b).hexdigest() for n, b in (record.get("sources_used") or {}).items()}
            (keep / "rebuild-record.json").write_text(json.dumps(portable, sort_keys=True, indent=1) + "\n")
            row["rebuild"] = {"status": record["status"], "clean": record.get("clean")}
        summary["cases"][case] = row
    return summary


def blender(out: Path) -> dict:
    harness = REPO / "docs/engineering/localized-repair-c273/harness"
    _verify(["docs/engineering/localized-repair-c273/harness/" + n for n in
             ("client.py", "staging.py", "records.py", "rebuild.py", "route.py", "blender_env.py")])
    sys.path.insert(0, str(harness))
    import client  # noqa: E402
    import records  # noqa: E402
    import route as route_module  # noqa: E402
    scope = harness.parent
    route = route_module.BlenderRoute()
    tools = records.tools_record(scope / "evidence" / "BLENDER-DEPENDENCY.json")
    summary = {"route": "blender_python", "cases": {}}
    for case in CASES:
        ran = client.run_case(case, scope / "blender_route", route, out / case, tools)
        summary["cases"][case] = {"decision": ran["outcome"]["decision"], "reason": ran["outcome"]["reason"],
                                  "rebuild": ran["outcome"]["rebuild"]["result"]}
    return summary


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--route", choices=("ontokin", "blender_python"), required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--install-env", type=Path)
    args = parser.parse_args()
    out = args.out.resolve()
    out.mkdir(parents=True, exist_ok=False)
    summary = ontokin(out, args.install_env) if args.route == "ontokin" else blender(out)
    (out / "SUMMARY.json").write_text(json.dumps(summary, indent=1) + "\n")
    print(json.dumps(summary))
    return 0


if __name__ == "__main__":
    sys.exit(main())
