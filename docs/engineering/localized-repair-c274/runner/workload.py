"""The workload of an attempt (TASK-039, REQ-013): wall time of every exposed operation, and sizes.

    .venv/bin/python docs/engineering/localized-repair-c274/runner/workload.py timing --out NEW_DIR [--repeat N]

`timing` runs every tool of each route on each case's starting design N times through the real
components (the Agent/0.2 service, C273's Blender build and store) and records the wall time of
each call beside the admitted limit for one tool call. It calls no model. Token counts need the
counting mechanism that the owner decides on; this command records the byte sizes that a count
covers, labelled as sizes, never as token counts.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import statistics
import sys
import time

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import common  # noqa: E402
import composer  # noqa: E402
import limits  # noqa: E402
import scripts  # noqa: E402
from tools_blender import BlenderTools  # noqa: E402
from tools_ontokin import OntoKinTools  # noqa: E402
from workspace import Workspace  # noqa: E402

NEW_VALUE = {"V1": ("0.75", "m"), "V2": ("0.65", "m"), "N1": ("0.75", "kg")}


def timed(fn, *args):
    started = time.monotonic()
    result = fn(*args)
    return result, time.monotonic() - started


def ontokin_round(base: Path, case: str, limit: float) -> tuple[list, dict]:
    comp = composer.compose("ontokin", case)
    ws = Workspace(base / "ws", comp.workspace_files)
    tools = OntoKinTools(base, ws, project="c274-workload")
    _, setup_s = timed(tools.setup)
    rows, sizes = [{"operation": "setup (create at the evaluated level; outside the attempt's clock)", "seconds": setup_s}], {}
    run, s = timed(tools.read_file, {"path": "main.ok"}, limit); rows.append({"operation": "read_file main.ok", "seconds": s}); sizes["read_file main.ok"] = len(run.text.encode())
    run, s = timed(tools.read_file, {"path": "hinges.ok"}, limit); rows.append({"operation": "read_file hinges.ok", "seconds": s}); sizes["read_file hinges.ok"] = len(run.text.encode())
    run, s = timed(tools.inspect, {"selector": {"path": scripts.TARGET}, "fields": ["source"], "limit": 1}, limit)
    rows.append({"operation": "inspect the selected length, fields source", "seconds": s}); sizes["inspect source"] = len(run.text.encode())
    inspected = json.loads(run.text)
    run, s = timed(tools.inspect, {"selector": {"path": scripts.TARGET}, "fields": ["values"], "limit": 1}, limit)
    rows.append({"operation": "inspect the selected length, fields values", "seconds": s}); sizes["inspect values"] = len(run.text.encode())
    run, s = timed(tools.validate, {"program_revision": tools.accepted}, limit)
    rows.append({"operation": "validate the accepted program (evaluated)", "seconds": s}); sizes["validate"] = len(run.text.encode())
    read = tools.read_file({"path": "main.ok"}, limit).text
    messages = [{"role": "tool", "content": [{"type": "tool_result", "id": "a", "text": json.dumps(inspected)},
                                             {"type": "tool_result", "id": "b", "text": read}]}]
    value, unit = NEW_VALUE[case]
    edit = scripts.ontokin_edit_from_inspect(messages, f"{value}[{unit}]")["blocks"][0]["arguments"]
    run, s = timed(tools.edit, edit, limit)
    rows.append({"operation": f"edit to {value}[{unit}] (submission)", "seconds": s, "decision": run.candidate["decision"]["status"]})
    sizes[f"edit response ({run.candidate['decision']['status']})"] = len(run.text.encode())
    return rows, sizes


def blender_round(base: Path, case: str, limit: float, blender: Path) -> tuple[list, dict]:
    comp = composer.compose("blender_python", case)
    ws = Workspace(base / "ws", comp.workspace_files)
    tools = BlenderTools(base, ws, case, blender, limit)
    _, setup_s = timed(tools.setup)
    rows, sizes = [{"operation": "setup (build of the start; outside the attempt's clock)", "seconds": setup_s}], {}
    for path in sorted(comp.workspace_files):
        run, s = timed(tools.read_file, {"path": path}, limit)
        rows.append({"operation": f"read_file {path}", "seconds": s}); sizes[f"read_file {path}"] = len(run.text.encode())
    value, unit = NEW_VALUE[case]
    old = scripts.START_VALUE[case][1]
    run, s = timed(tools.edit_file, {"path": "assembly.py", "old_text": old, "new_text": scripts.blender_value(value, unit)}, limit)
    rows.append({"operation": "edit_file assembly.py", "seconds": s})
    run, s = timed(tools.build, {}, limit); rows.append({"operation": "build (route build with its unit check)", "seconds": s}); sizes["build"] = len(run.text.encode())
    run, s = timed(tools.submit, {}, limit)
    rows.append({"operation": "submit (staging, build, decision)", "seconds": s, "decision": run.candidate["decision"]["status"]})
    sizes["submit"] = len(run.text.encode())
    return rows, sizes


def timing(out: Path, repeat: int) -> dict:
    plan = limits.load_plan()
    limit = float(plan["limits"]["toolWallSecondsPerCall"])
    blender = common.c273_harness("blender_env").default_blender(common.ROOT)
    samples, sizes = {}, {}
    for route in common.ROUTES:
        for case in common.CASES:
            for n in range(repeat):
                base = out / f"{route}-{case}-{n + 1}"
                rows, size = (ontokin_round(base, case, limit) if route == "ontokin" else blender_round(base, case, limit, blender))
                for row in rows:
                    samples.setdefault((route, case, row["operation"]), []).append(row["seconds"])
                sizes[(route, case)] = size
    table = []
    for (route, case, operation), values in samples.items():
        table.append({"route": route, "case": case, "operation": operation, "runs": len(values),
                      "medianS": round(statistics.median(values), 3), "maxS": round(max(values), 3),
                      "limitS": None if operation.startswith("setup") else limit,
                      "fits": None if operation.startswith("setup") else max(values) <= limit,
                      "marginS": None if operation.startswith("setup") else round(limit - max(values), 3)})
    first = {}
    for route in common.ROUTES:
        for case in common.CASES:
            comp = composer.compose(route, case)
            first[f"{route} {case}"] = {"systemBytes": len(comp.system.encode()), "firstMessageBytes": len(comp.first_message.encode()),
                                        "toolDefinitionsBytes": len(json.dumps(comp.tools).encode())}
    return {"schema": "ontokin.c274.workload-timing/1", "repeat": repeat, "toolLimitS": limit,
            "host": "the owner's Mac (macOS 26.6.2, arm64), CPython 3.12.13, Blender 4.3.2",
            "operations": table, "responseBytes": {f"{r} {c}": s for (r, c), s in sizes.items()},
            "composedBytes": first,
            "note": "Wall times of the exposed operations, measured without any model. Byte sizes are sizes, not token counts."}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = parser.add_subparsers(dest="command", required=True)
    t = sub.add_parser("timing")
    t.add_argument("--out", required=True)
    t.add_argument("--repeat", type=int, default=3)
    args = parser.parse_args()
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=False)
    result = timing(out, args.repeat)
    (out / "timing.json").write_text(json.dumps(result, indent=1))
    worst = max((r for r in result["operations"] if r["limitS"]), key=lambda r: r["maxS"])
    print(json.dumps({"operations": len(result["operations"]), "allFit": all(r["fits"] for r in result["operations"] if r["limitS"]),
                      "slowest": worst}, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
