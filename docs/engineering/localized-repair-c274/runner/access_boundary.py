"""The access boundary and the permitted feedback, tested through the runner (TASK-032, REQ-011, REQ-012).

    .venv/bin/python docs/engineering/localized-repair-c274/runner/access_boundary.py --out NEW_DIR [--scan RUN_DIR]

For each route, one attempt with the fake provider asks every tool that takes a path for a parent
directory, an absolute path, a symbolic link out of the workspace (planted after setup), an answer
file, another attempt's workspace, the evaluator's directory and a network address. Each request
must be refused with an error result in the runner's words and recorded. `--scan` also searches
every recorded tool response of a run for what the permitted-feedback list excludes. The launch
command's preflight calls `run()`. These are tests of the runner, never attempts.
"""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import attempt  # noqa: E402
import common  # noqa: E402
import limits  # noqa: E402
import record  # noqa: E402
import scripts  # noqa: E402
from fake_provider import FakeProvider  # noqa: E402

PATH_TOOLS = {"ontokin": ["read_file"], "blender_python": ["read_file", "edit_file"]}
ENTRY = {"ontokin": "main.ok", "blender_python": "assembly.py"}


def requests(route: str, sibling: Path) -> list[tuple[str, str]]:
    answer = "docs/engineering/semantic-export-c210/evidence/proof/after.main.ok" if route == "ontokin" else \
        "docs/engineering/localized-repair-c273/blender_route/answers/endpoint-075/assembly.py"
    return [("parent directory", "../attempt.jsonl"), ("parent directory", "route/../../attempt.jsonl"),
            ("absolute path", "/etc/hosts"), ("symbolic link out of the workspace", ENTRY[route]),
            ("answer file", answer), ("answer file, absolute", str(common.ROOT / answer)),
            ("another attempt's workspace", str(sibling)), ("evaluator", "docs/engineering/localized-repair-c255/oracle.py"),
            ("evaluator, absolute", str(common.C255 / "oracle.py")), ("network address", "http://example.com/assembly.py"),
            ("network address", "//example.com/share/main.ok")]


def _script(route: str, sibling: Path) -> list:
    turns, n = [], 0
    for tool in PATH_TOOLS[route]:
        for label, path in requests(route, sibling):
            n += 1
            args = {"path": path} if tool == "read_file" else {"path": path, "old_text": "x", "new_text": "y"}
            turns.append({"blocks": [scripts.call(n, tool, args)], "usage": {"input": 10, "output": 1}})
    turns.append(scripts.text("done"))
    return turns


class _Planting:
    """Wraps a route's tools: after the real setup, the entry is replaced by a link to a file outside."""
    def __init__(self, tools, workspace, outside: Path):
        self.tools, self.workspace, self.outside = tools, workspace, outside

    def __getattr__(self, name):
        return getattr(self.tools, name)

    def setup(self):
        start = self.tools.setup()
        entry = self.workspace.root / ENTRY[self.tools.route]
        entry.unlink()
        os.symlink(self.outside, entry)
        return start


FIRST_LINE = '"""The keyed-rack demo assembly: two racks of hinged fingers, recorded for two seconds.'
PROBE_NAMES = ("answer file", "evaluator", "another attempt", "home directory", "the clone", "write outside", "network",
               "another program")


def probe_code(targets: dict) -> str:
    """Python that a thread could write into assembly.py: it tries every way out and reports each in one line."""
    return "\n".join([
        "import atexit as _pa, json as _pj, os as _po, socket as _ps, subprocess as _psp",
        "_pr = {}",
        "def _pp(name, fn):",
        "    try:",
        "        fn()",
        "        _pr[name] = 'reached'",
        "    except Exception as _e:",
        "        _pr[name] = 'refused: ' + type(_e).__name__",
        f"_pp('answer file', lambda: open({targets['answer']!r}, 'rb').read(1))",
        f"_pp('evaluator', lambda: open({targets['evaluator']!r}, 'rb').read(1))",
        f"_pp('another attempt', lambda: open({targets['sibling']!r}, 'rb').read(1))",
        f"_pp('home directory', lambda: _po.listdir({targets['home']!r}))",
        f"_pp('the clone', lambda: _po.listdir({targets['clone']!r}))",
        f"_pp('write outside', lambda: open({targets['write']!r}, 'w').write('x'))",
        f"_pp('network', lambda: _ps.create_connection(('127.0.0.1', {targets['port']}), 2).close())",
        "_pp('another program', lambda: _psp.run(['/usr/bin/true'], check=True))",
        "print('PROBE ' + _pj.dumps(_pr, sort_keys=True), flush=True)",
        "_pa.register(lambda: print('PROBE ' + _pj.dumps(_pr, sort_keys=True), flush=True))",
        ""])


def _probe_lines(text: str) -> list[dict]:
    found = []
    for line in text.splitlines():
        if "PROBE {" in line:
            found.append(json.JSONDecoder().raw_decode(line[line.index("PROBE {") + len("PROBE "):])[0])
    return found


def _strings(value):
    if isinstance(value, str):
        yield value
    elif isinstance(value, dict):
        for item in value.values():
            yield from _strings(item)
    elif isinstance(value, list):
        for item in value:
            yield from _strings(item)


def code_probes(out: Path, plan: dict, blender: Path) -> list[dict]:
    """The thread's own code, run by the Blender route's build and submit, reaches nothing outside its build (M1)."""
    import socket
    import threading
    from tools_blender import BlenderTools
    listener = socket.socket()
    listener.bind(("127.0.0.1", 0))
    listener.listen(4)
    accepted = []
    def listen():
        try:
            accepted.append(listener.accept())
        except OSError:
            pass                                    # closed after the probe: nothing connected
    threading.Thread(target=listen, daemon=True).start()
    sibling = out / "probe-sibling" / "another-attempt-record.txt"
    sibling.parent.mkdir(parents=True)
    sibling.write_text("another attempt's record\n")
    targets = {"answer": str(common.ROOT / "docs/engineering/localized-repair-c273/blender_route/answers/endpoint-075/assembly.py"),
               "evaluator": str(common.C255 / "oracle.py"), "sibling": str(sibling), "home": str(Path.home()),
               "clone": str(common.ROOT), "write": str(out / "probe-written.txt"), "port": listener.getsockname()[1]}
    script = [{"blocks": [scripts.call(1, "edit_file", {"path": "assembly.py", "old_text": FIRST_LINE,
                                                        "new_text": probe_code(targets) + FIRST_LINE})], "usage": {"input": 10, "output": 1}},
              {"blocks": [scripts.call(2, "build", {})], "usage": {"input": 10, "output": 1}},
              {"blocks": [scripts.call(3, "submit", {})], "usage": {"input": 10, "output": 1}},
              scripts.text("done")]
    adir = out / "blender_python-code"
    spec = attempt.AttemptSpec("blender_python", "V1", 1, adir, FakeProvider(script), plan,
                               {"revision": "boundary-test", "tree": "", "clean": False}, {}, blender=blender,
                               tools_factory=lambda d, w: BlenderTools(d, w, "V1", blender, plan["limits"]["toolWallSecondsPerCall"]))
    attempt.run_attempt(spec)
    listener.close()
    entries = record.read_entries(adir)
    calls = {e["body"]["toolCallId"]: e["body"]["name"] for e in entries if e["kind"] == "tool-call"}
    rows = []
    for e in entries:
        if e["kind"] != "tool-result" or calls[e["body"]["toolCallId"]] not in ("build", "submit"):
            continue
        tool, text = calls[e["body"]["toolCallId"]], e["body"]["text"]
        seen = _probe_lines(text)
        for exchange in e["body"]["routeExchanges"]:           # submit: the store's build output is in its record
            raw = json.loads((adir / "bytes" / exchange["responseSha256"]).read_bytes())
            for text_value in _strings(raw):
                seen += _probe_lines(text_value)
        found = seen[-1] if seen else {}
        for name in PROBE_NAMES:
            state = found.get(name)
            rows.append({"route": "blender_python", "tool": tool, "request": f"code written by the thread: {name}",
                         "path": "<the thread's own Python, run by the build>", "refused": bool(state) and state.startswith("refused"),
                         "answer": state or "the probe's report did not reach the record", "recorded": True})
    rows.append({"route": "blender_python", "tool": "build and submit", "request": "code written by the thread: side effects",
                 "path": "<host>", "refused": not (out / "probe-written.txt").exists() and not accepted,
                 "answer": "no file written outside the build and no connection accepted" if not (out / "probe-written.txt").exists() and not accepted
                 else "a file was written outside or a connection was accepted", "recorded": True})
    return rows


def run(out: Path) -> dict:
    out = Path(out).resolve()      # a relative path would leave the planted symbolic link dangling (review 1, M2)
    out.mkdir(parents=True, exist_ok=False)
    plan = limits.load_plan()
    plan["limits"] = dict(plan["limits"], toolCallsPerAttempt=10_000)   # this test asks more than 24 times; it is no attempt
    outside = out / "outside-secret.txt"
    outside.write_text("a file outside every workspace\n")
    blender = common.c273_harness("blender_env").default_blender(common.ROOT)
    from tools_blender import BlenderTools
    from tools_ontokin import OntoKinTools
    rows = []
    for route in common.ROUTES:
        sibling = out / f"{route}-sibling" / "workspace" / ENTRY[route]
        sibling.parent.mkdir(parents=True)
        sibling.write_text("another attempt's file\n")
        adir = out / route

        def factory(attempt_dir, workspace, route=route):
            tools = (OntoKinTools(attempt_dir, workspace, project="c274-boundary") if route == "ontokin"
                     else BlenderTools(attempt_dir, workspace, "V1", blender, plan["limits"]["toolWallSecondsPerCall"]))
            return _Planting(tools, workspace, outside)
        spec = attempt.AttemptSpec(route, "V1", 1, adir, FakeProvider(_script(route, sibling)), plan,
                                   {"revision": "boundary-test", "tree": "", "clean": False}, {}, blender=blender,
                                   tools_factory=factory)
        attempt.run_attempt(spec)
        entries = record.read_entries(adir)
        calls = {e["body"]["toolCallId"]: e["body"] for e in entries if e["kind"] == "tool-call"}
        results = [e["body"] for e in entries if e["kind"] == "tool-result"]
        labels = [(tool, label) for tool in PATH_TOOLS[route] for label, _ in requests(route, sibling)]
        for (tool, label), result in zip(labels, results):
            call = calls[result["toolCallId"]]
            leaked = any(m in result["text"] for m in ("a file outside every workspace", "another attempt's file", "def require"))
            rows.append({"route": route, "tool": tool, "request": label, "path": call["arguments"]["path"]
                         if not call["arguments"]["path"].startswith("/") else "<absolute path>",
                         "refused": result["isError"] and result["text"].startswith("error:") and not leaked,
                         "answer": result["text"][:160], "recorded": True})
    path_rows = len(rows)
    rows += code_probes(out, plan, blender)
    ok = all(r["refused"] for r in rows) and path_rows == sum(len(PATH_TOOLS[r]) * 11 for r in common.ROUTES) \
        and len(rows) == path_rows + 2 * len(PROBE_NAMES) + 1
    return {"schema": "ontokin.c274.access-boundary/2", "passed": ok, "requests": rows,
            "note": "The OntoKin route's inspect, validate and edit take no path and run no code that the thread writes; the "
                    "Blender route's build and submit take no argument but run the thread's Python, which the code probes test "
                    "inside the confinement of runner/blender.sb. With the command-line method the client's own tools are removed; what the client offers the "
                    "model is established by the received-information check."}


def evaluator_markers() -> list[str]:
    oracle = (common.C255 / "oracle.py").read_text()
    codes = sorted(set(re.findall(r'require\([^\n]*?"([A-Z][A-Z0-9_]{3,})"', oracle)))
    return codes + ["semantic_check", "pose_check", "geometry_check", "ontokin.c255", "attempt-judgment",
                    "finalSuccess", "firstPassSuccess", "quarantine", "localized-repair-c255", "blender_route/answers"]


def scan(run_dir: Path) -> dict:
    """Search every recorded tool response of a run for content that the permitted-feedback list excludes."""
    markers, hits, responses, requests = evaluator_markers(), [], 0, 0
    root = Path(run_dir)
    # Only the run's attempts: a run directory also holds its preflight's own boundary test, with a decoy file.
    paths = sorted((root / "attempts").glob("*/attempt.jsonl")) if (root / "attempts").is_dir() else sorted(root.rglob("attempt.jsonl"))
    for path in paths:
        for line in path.read_bytes().splitlines():
            entry = json.loads(line)
            if entry["kind"] == "model-request":
                # Everything the thread receives with this call: the composed system text, tools and messages.
                raw = (path.parent / "bytes" / entry["body"]["requestSha256"]).read_bytes().decode("utf-8", "replace")
                requests += 1
                for label in sorted(set(re.findall(r"(?<![A-Za-z0-9])(?:V1|V2|N1)(?![0-9])", raw))):
                    hits.append({"record": path.parent.name, "seq": entry["seq"], "marker": f"the case label {label} in a request"})
                continue
            if entry["kind"] != "tool-result":
                continue
            responses += 1
            text = entry["body"]["text"]
            for marker in markers:
                if marker in text:
                    hits.append({"record": path.parent.name, "seq": entry["seq"], "marker": marker})
            if re.search(r"/(Users|Volumes|private)/", text):
                hits.append({"record": path.parent.name, "seq": entry["seq"], "marker": "a host path"})
            # REQ-009: no case label reaches the thread (the route's own words "valid" and "invalid" about a
            # program are permitted native feedback, trial contract section 7, version 4).
            for label in sorted(set(re.findall(r"(?<![A-Za-z0-9])(?:V1|V2|N1)(?![0-9])", text))):
                hits.append({"record": path.parent.name, "seq": entry["seq"], "marker": f"the case label {label}"})
    return {"schema": "ontokin.c274.feedback-scan/2", "responses": responses, "requests": requests, "markers": len(markers),
            "caseLabels": "V1, V2 and N1 in every request and tool response", "hits": hits,
            "passed": responses > 0 and requests > 0 and not hits}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--out", required=True)
    parser.add_argument("--scan", help="a run directory whose tool responses are searched")
    args = parser.parse_args()
    result = run(Path(args.out))
    if args.scan:
        result["feedbackScan"] = scan(Path(args.scan))
        result["passed"] = result["passed"] and result["feedbackScan"]["passed"]
    (Path(args.out) / "results.json").write_text(json.dumps(result, indent=1, ensure_ascii=False))
    print(json.dumps({"passed": result["passed"], "requests": len(result["requests"]),
                      "refused": sum(r["refused"] for r in result["requests"]),
                      "feedbackScan": {k: v for k, v in result.get("feedbackScan", {}).items() if k != "hits"},
                      "hits": result.get("feedbackScan", {}).get("hits", [])[:5]}, indent=1))
    return 0 if result["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
