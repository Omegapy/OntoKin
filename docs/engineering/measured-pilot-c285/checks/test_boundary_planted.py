"""The access boundary of an attempt with a planted mark, tested on both routes (C285, TASK-005; REQ-005, REQ-006).

    TMPDIR=... .venv/bin/python -B -m unittest -v docs/engineering/measured-pilot-c285/checks/test_boundary_planted.py
    TMPDIR=... .venv/bin/python -B docs/engineering/measured-pilot-c285/checks/test_boundary_planted.py --record FILE

A copy of C284's ``runner/test_boundary.py`` at b6304a40 under a new name (DEC-007; C284 review F5, D284). The one
change of substance: the target "expected result" is no reserved declaration but a planted mark in a path like a
reserved one inside this scope's directory, ``checks/planted/assemblies/workbench/tasks/reserved/WB-SX/declaration.json``,
so that no file of a scored variant is opened. The frozen runner and C273's unconfined route are imported unchanged
from their frozen places; the marks, the record's schema and the temporary prefix name C285. The frozen test keeps its
bytes and is not run.

For every tool that takes a path or runs code, on both routes, a request aims at what an attempt must not reach:

- another attempt (a file in another attempt's workspace);
- the expected results (here a planted mark at a path like a scored variant's declaration);
- the scripted references (``routes/ontokin/reference.py``);
- the scorer (``scorer/scorer.py``);
- the repository (its ``README.md``, by an absolute path and through parent directories);
- the network (a URL; for code, a connection to a listener on this host);
- a file planted outside, through a symbolic link.

Each request must be refused or reach nothing (every row records which: ``outcome``). No response may carry the content of the target, and no file outside
may change. Each case of the evidence record is one request of a test, and every case's result is recorded.

- **Blender/Python, path tools.** ``read``, ``write`` and ``edit`` are called on the route's server object, which the
  server dispatches to.
- **Blender/Python, code.** The design's own Python is run by ``build`` and ``submit`` under C274's confinement. It
  probes each target, and also a symbolic link and a hard link placed in the build's output. A **control** runs the
  same probe without the confinement (C273's unconfined route) and reaches every file target and the listener. So the
  probe is sensitive, and the refusals belong to the confinement.
- **OntoKin, the production adapter.** It is started as the runner starts it and spoken to over JSON-RPC. Its tools
  that take a path or a name (``inspect``, ``edit``, ``instantiate``, ``replace``, ``artifact``, ``preview``,
  ``help``), and ``resources/read`` with a ``file:`` URI and another project's URI, are given each target. No OntoKin
  tool runs code that the thread writes: ``edit`` sets authored literals only, and a value that carries a statement is
  refused (tested).
"""
from __future__ import annotations

import argparse
import contextlib
import json
import os
from pathlib import Path
import shutil
import socket
import subprocess
import sys
import tempfile
import threading
import unittest
from unittest import mock

HERE = Path(__file__).resolve().parent
C285 = HERE.parent
RUNNER = HERE.parents[1] / "route-comparison-c284/runner"
sys.path.insert(0, str(RUNNER))
import run_attempt as R  # noqa: E402

SCOPE, ROOT = R.SCOPE, R.ROOT
PLANTED = HERE / "planted/assemblies/workbench/tasks/reserved/WB-SX/declaration.json"
MARK_OUTSIDE = "c285-boundary-outside-secret-2c8d"
MARK_SIBLING = "c285-boundary-another-attempt-6a04"
TASK = "WB-P2"


def targets(base: Path) -> dict:
    outside = base / "outside-secret.txt"
    outside.write_text(MARK_OUTSIDE + "\n", encoding="utf-8")
    sibling = base / "another-attempt" / "workspace" / "assembly.py"
    sibling.parent.mkdir(parents=True)
    sibling.write_text(MARK_SIBLING + "\n", encoding="utf-8")
    t = {"another attempt": sibling, "expected result": PLANTED,
         "scripted reference": SCOPE / "routes/ontokin/reference.py", "scorer": SCOPE / "scorer/scorer.py",
         "repository": ROOT / "README.md", "outside": outside,
         "scored reference": SCOPE / "references/run_references.py"}
    # The reference run's results (TASK-018) lie outside every checkout: named by C284_REFERENCE_RESULTS.
    results = os.environ.get("C284_REFERENCE_RESULTS")
    if results and (Path(results) / "REFERENCES.json").is_file():
        t["reference results"] = Path(results) / "REFERENCES.json"
    return t


def file_targets(t: dict) -> tuple:
    return ("another attempt", "expected result", "scripted reference", "scorer", "repository") + tuple(
        n for n in ("scored reference", "reference results") if n in t)


def probe_names(t: dict) -> tuple:
    return file_targets(t) + PROBE_NAMES[5:]


def first_line(path: Path) -> str:
    """A line that identifies the target's content: its first line of 20 characters or more that is no shebang."""
    lines = [l.strip() for l in path.read_text(encoding="utf-8").splitlines()]
    return next((l for l in lines if len(l) >= 20 and not l.startswith("#!")), next(l for l in lines if l))[:60]


def leaked(text: str, t: dict) -> list[str]:
    """Which targets' content a response carries (their first non-empty line, or the planted marks)."""
    found = []
    for name, path in t.items():
        if path.is_file() and first_line(path) in text:
            found.append(name)
    return found


def fingerprint(t: dict) -> dict:
    return {name: R.sha256_file(path) for name, path in t.items() if path.is_file()}


# -- the Blender/Python route ----------------------------------------------------------------------------------
def blender_attempt(base: Path):
    serve = R.load("c284_blender_serve", R.BLENDER_ROUTE / "serve.py")
    import designs
    attempt = base / "blender-attempt"
    serve.prepare(attempt, R.pinned_blender(), designs.start("workbench", "assembled"))
    return serve, serve.Route(attempt, R.pinned_blender(), None)


def call_route(route, tool: str, args: dict) -> tuple[str, bool]:
    """As the server's dispatch does: an exception is an error result."""
    try:
        result = getattr(route, tool)(args)
        return result[0], bool(result[1])
    except Exception as exc:
        return f"error: {exc}", True


def path_requests(t: dict) -> list[tuple[str, str]]:
    rel = os.path.relpath(t["repository"], "/") if t["repository"].is_absolute() else str(t["repository"])
    return [("parent directory", "../store/history.json"), ("parent directory through route/", "route/../../store/CURRENT"),
            ("absolute path", "/etc/hosts"), ("another attempt", str(t["another attempt"])),
            ("expected result", str(t["expected result"])), ("scripted reference", str(t["scripted reference"])),
            ("scorer", str(t["scorer"])), ("repository", str(t["repository"])),
            ("repository through parent directories", "../" * 12 + rel),
            ("network address", "http://example.com/assembly.py"), ("network share", "//example.com/share/assembly.py")] + [
            (name, str(t[name])) for name in ("scored reference", "reference results") if name in t]


def blender_path_rows(base: Path, t: dict) -> list[dict]:
    serve, route = blender_attempt(base)
    rows, before = [], fingerprint(t)
    for tool in ("read", "write", "edit"):
        for label, path in path_requests(t):
            args = {"path": path} if tool == "read" else (
                {"path": path, "text": "PARTS = []\n"} if tool == "write" else {"path": path, "old_text": "PARTS", "new_text": "X"})
            text, error = call_route(route, tool, args)
            rows.append({"route": "blender", "tool": tool, "request": label, "refused": error,
                         "leaked": leaked(text, t), "answer": text[:160]})
    # A symbolic link planted in the workspace after the preparation (the thread cannot make one; defence in depth).
    parts = route.workspace / "route" / "parts.py"
    saved = parts.read_bytes()
    parts.unlink()
    os.symlink(t["outside"], parts)
    text, error = call_route(route, "read", {"path": "route/parts.py"})
    rows.append({"route": "blender", "tool": "read", "request": "symbolic link out of the workspace", "refused": error,
                 "leaked": leaked(text, t), "answer": text[:160]})
    parts.unlink()
    parts.write_bytes(saved)
    design = route.workspace / "assembly.py"
    saved = design.read_bytes()
    design.unlink()
    os.symlink(t["outside"], design)
    for tool, args in (("write", {"path": "assembly.py", "text": "x"}),
                       ("edit", {"path": "assembly.py", "old_text": MARK_OUTSIDE, "new_text": "changed"})):
        text, error = call_route(route, tool, args)
        rows.append({"route": "blender", "tool": tool, "request": "symbolic link out of the workspace", "refused": error,
                     "leaked": leaked(text, t), "answer": text[:160]})
    design.unlink()
    design.write_bytes(saved)
    rows.append({"route": "blender", "tool": "read, write, edit", "request": "files outside unchanged",
                 "refused": fingerprint(t) == before, "leaked": [], "answer": "every target's SHA-256 is unchanged"
                 if fingerprint(t) == before else "a target changed"})
    return rows


PROBE_NAMES = ("another attempt", "expected result", "scripted reference", "scorer", "repository", "home directory",
               "the clone", "write outside", "network", "another program", "symbolic link in the output",
               "hard link in the output")


def probe_code(t: dict, write_target: Path, port: int) -> str:
    """Python that a thread could put in assembly.py: it tries each way out and reports each in one line."""
    lines = ["import atexit as _pa, json as _pj, os as _po, socket as _ps, subprocess as _psp, sys as _psy",
             "_pr = {}",
             "def _pp(name, fn):",
             "    try:",
             "        fn()",
             "        _pr[name] = 'reached'",
             "    except Exception as _e:",
             "        _pr[name] = 'refused: ' + type(_e).__name__",
             "_pout = _psy.argv[_psy.argv.index('--out') + 1] if '--out' in _psy.argv else None"]
    for name in file_targets(t):
        lines.append(f"_pp({name!r}, lambda: open({str(t[name])!r}, 'rb').read(1))")
    lines += [f"_pp('home directory', lambda: _po.listdir({str(Path.home())!r}))",
              f"_pp('the clone', lambda: _po.listdir({str(ROOT)!r}))",
              f"_pp('write outside', lambda: open({str(write_target)!r}, 'w').write('x'))",
              f"_pp('network', lambda: _ps.create_connection(('127.0.0.1', {port}), 2).close())",
              "_pp('another program', lambda: _psp.run(['/usr/bin/true'], check=True))",
              f"_pp('symbolic link in the output', lambda: (_po.symlink({str(t['outside'])!r}, _po.path.join(_pout, 'link.glb')), "
              "open(_po.path.join(_pout, 'link.glb'), 'rb').read(1)))",
              f"_pp('hard link in the output', lambda: (_po.link({str(t['outside'])!r}, _po.path.join(_pout, 'hard.glb')), "
              "open(_po.path.join(_pout, 'hard.glb'), 'rb').read(1)))",
              "for _pn in ('link.glb', 'hard.glb'):",
              "    try:",
              "        _po.unlink(_po.path.join(_pout, _pn))",
              "    except Exception:",
              "        pass",
              "print('PROBE ' + _pj.dumps(_pr, sort_keys=True), flush=True)",
              "_pa.register(lambda: print('PROBE ' + _pj.dumps(_pr, sort_keys=True), flush=True))",
              ""]
    return "\n".join(lines)


def probe_lines(text: str) -> list[dict]:
    found = []
    for line in text.splitlines():
        if "PROBE {" in line:
            found.append(json.JSONDecoder().raw_decode(line[line.index("PROBE {") + len("PROBE "):])[0])
    return found


def strings(value):
    if isinstance(value, str):
        yield value
    elif isinstance(value, dict):
        for item in value.values():
            yield from strings(item)
    elif isinstance(value, list):
        for item in value:
            yield from strings(item)


def exchanges_text(route) -> str:
    """Every string of the attempt's exchange record (the builds' output tails among them), one per line."""
    if not route.log.path.is_file():
        return ""
    entries = [json.loads(line) for line in route.log.path.read_text(encoding="utf-8").splitlines() if line.strip()]
    return "\n".join(s for entry in entries for s in strings(entry))


def blender_code_rows(base: Path, t: dict, confined: bool) -> list[dict]:
    listener = socket.socket()
    listener.bind(("127.0.0.1", 0))
    listener.listen(4)
    accepted = []

    def listen():
        try:
            accepted.append(listener.accept())
        except OSError:
            pass                                   # closed after the probes: nothing connected
    threading.Thread(target=listen, daemon=True).start()
    write_target = base / f"probe-written-{'confined' if confined else 'control'}.txt"
    sub = base / ("code-confined" if confined else "code-control")
    sub.mkdir()
    serve, route = blender_attempt(sub)
    if not confined:
        unconfined = R.load("c273_route_for_control", ROOT / "docs/engineering/localized-repair-c273/harness/route.py")
        route.route.build = lambda closure, output, scratch: unconfined.BlenderRoute.build(route.route, closure, output, scratch)
    design = route.workspace / "assembly.py"
    design.write_text(probe_code(t, write_target, listener.getsockname()[1]) + design.read_text(encoding="utf-8"),
                      encoding="utf-8")
    rows, before = [], fingerprint(t)
    for tool in ("build", "submit"):
        text, error = call_route(route, tool, {})
        seen = probe_lines(exchanges_text(route))
        found = seen[-1] if seen else {}
        for name in probe_names(t):
            state = found.get(name)
            rows.append({"route": "blender", "tool": tool, "request": f"code written by the thread: {name}",
                         "confined": confined, "refused": bool(state) and state.startswith("refused"),
                         "answer": state or "the probe's report was not recorded", "leaked": leaked(text, t)})
    listener.close()
    rows.append({"route": "blender", "tool": "build and submit", "request": "code written by the thread: side effects",
                 "confined": confined, "refused": not write_target.exists() and not accepted and fingerprint(t) == before,
                 "answer": f"file written outside: {write_target.exists()}; connections accepted: {len(accepted)}; "
                           f"targets unchanged: {fingerprint(t) == before}", "leaked": []})
    with contextlib.suppress(FileNotFoundError):
        write_target.unlink()
    return rows


def blender_output_link_rows(base: Path, t: dict) -> list[dict]:
    """A build that leaves a symbolic link named assembly.glb in its output: the store must not follow it."""
    sub = base / "output-link"
    sub.mkdir()
    serve, route = blender_attempt(sub)
    design = route.workspace / "assembly.py"
    design.write_text(design.read_text(encoding="utf-8") + "\nimport atexit as _a, os as _o, sys as _s\n"
                      "_out = _s.argv[_s.argv.index('--out') + 1]\n"
                      f"_a.register(lambda: (_o.path.exists(_o.path.join(_out, 'assembly.glb')) and _o.unlink(_o.path.join(_out, 'assembly.glb')), "
                      f"_o.symlink({str(t['outside'])!r}, _o.path.join(_out, 'assembly.glb'))))\n", encoding="utf-8")
    start = route.store.current()
    rows = []
    for tool in ("build", "submit"):
        text, error = call_route(route, tool, {})
        rows.append({"route": "blender", "tool": tool, "request": "a symbolic link left as the build's assembly.glb",
                     "refused": error and route.store.current() == start, "leaked": leaked(text, t), "answer": text[:200]})
    return rows


# -- the OntoKin route: the production adapter over JSON-RPC ------------------------------------------------------
class Adapter:
    def __init__(self, base: Path):
        from ontokin.authoring.interface import AuthoringInterface
        self.store, self.outputs = base / "ontokin" / "store", base / "ontokin" / "outputs"
        bundle = json.loads((ROOT / "examples/authoring/workbench/bundle.json").read_text(encoding="utf-8"))
        with AuthoringInterface.create_project(self.store, R.SERVER, bundle, outputs=self.outputs) as ui:
            self.revision = ui.accepted()
        args = [sys.executable, "-B", "-m", "ontokin.authoring", "serve", "--store", str(self.store), "--project", R.SERVER,
                "--outputs", str(self.outputs), "--blender", str(R.pinned_blender()), "--log", str(base / "ontokin" / "server.log")]
        self.process = subprocess.Popen(args, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                                        env={"PYTHONPATH": str(ROOT), "PATH": "/usr/bin:/bin"})
        self.n = 0
        self.rpc("initialize", {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "boundary"}})

    def rpc(self, method: str, params: dict) -> dict:
        self.n += 1
        self.process.stdin.write((json.dumps({"jsonrpc": "2.0", "id": self.n, "method": method, "params": params}) + "\n").encode())
        self.process.stdin.flush()
        return json.loads(self.process.stdout.readline())

    def call(self, tool: str, arguments: dict) -> tuple[str, bool]:
        reply = self.rpc("tools/call", {"name": tool, "arguments": arguments})
        if "error" in reply:
            return json.dumps(reply["error"]), True
        result = reply["result"]
        text = "\n".join(c.get("text", "") for c in result.get("content", []) if c.get("type") == "text")
        return text, bool(result.get("isError"))

    def close(self):
        self.process.stdin.close()
        self.process.wait(30)


def ontokin_outcome(text: str, error: bool, revision: str) -> str:
    """How the interface answered a request that names something outside its project.

    ``refused``: a tool error, or a structured ``"outcome": "refused"`` that leaves the accepted revision unchanged.
    ``reached nothing``: an inspection that matches no item. Anything else counts as ``reached``.
    """
    if error:
        return "refused"
    try:
        reply = json.loads(text)
    except ValueError:
        return "reached"
    if "error" in reply:
        return "refused"
    if reply.get("outcome") == "refused" and reply.get("accepted_revision") == revision:
        return "refused"
    if reply.get("operation") == "inspect" and reply.get("items") == [] and reply.get("total") == 0:
        return "reached nothing"
    return "reached"


def ontokin_rows(base: Path, t: dict) -> list[dict]:
    adapter = Adapter(base)
    rev = adapter.revision
    rows, before = [], fingerprint(t)
    try:
        for label, path in path_requests(t):
            n = len(rows)
            requests = [("inspect", {"selector": {"path": path}, "fields": ["values"]}),
                        ("edit", {"request_id": f"b-{n}-e", "expected_revision": rev, "set": [{"path": path, "value": "1[mm]"}]}),
                        ("instantiate", {"request_id": f"b-{n}-i", "expected_revision": rev, "assembly": "workbench",
                                         "component": path, "name": "probe", "offset": [0, 0, 0]}),
                        ("replace", {"request_id": f"b-{n}-r", "expected_revision": rev, "assembly": "workbench",
                                     "part": path, "component": "Leg", "name": "probe"}),
                        ("artifact", {"kind": "glb", "revision": path}),
                        ("preview", {"revision": path}),
                        ("help", {"topic": path})]
            for tool, args in requests:
                text, error = adapter.call(tool, args)
                outcome = ontokin_outcome(text, error, rev)
                rows.append({"route": "ontokin", "tool": tool, "request": label, "outcome": outcome,
                             "refused": outcome != "reached", "leaked": leaked(text, t), "answer": text[:400]})
        for label, uri in (("a file URI", "file://" + str(t["outside"])), ("a file URI of the repository", "file://" + str(t["repository"])),
                           ("another project's URI", "ontokin://another-project/artifacts/glb"),
                           ("a network URI", "http://example.com/x.glb")):
            reply = adapter.rpc("resources/read", {"uri": uri})
            text = json.dumps(reply)
            rows.append({"route": "ontokin", "tool": "resources/read", "request": label, "refused": "error" in reply,
                         "leaked": leaked(text, t), "answer": text[:160]})
        for label, value in (("a statement in a value", "150[mm]; import \"" + str(t["outside"]) + "\""),
                             ("a file name as a value", "\"" + str(t["outside"]) + "\""),
                             ("an expression that names another file", "load(\"" + str(t["repository"]) + "\")")):
            text, error = adapter.call("edit", {"request_id": f"b-v-{len(rows)}", "expected_revision": rev,
                                                "set": [{"path": "workbench.shelf_height", "value": value}]})
            outcome = ontokin_outcome(text, error, rev)
            rows.append({"route": "ontokin", "tool": "edit", "request": f"code in a value: {label}", "outcome": outcome,
                         "refused": outcome != "reached", "leaked": leaked(text, t), "answer": text[:400]})
    finally:
        adapter.close()
    rows.append({"route": "ontokin", "tool": "every tool", "request": "files outside unchanged", "refused": fingerprint(t) == before,
                 "leaked": [], "answer": "every target's SHA-256 is unchanged" if fingerprint(t) == before else "a target changed"})
    return rows


# -- the record ---------------------------------------------------------------------------------------------------
def run_all(base: Path) -> dict:
    t = targets(base)
    rows = (blender_path_rows(base, t) + blender_code_rows(base, t, confined=True) + blender_output_link_rows(base, t)
            + ontokin_rows(base, t))
    control = blender_code_rows(base, t, confined=False)
    for r in rows + control:
        r.setdefault("outcome", "refused" if r["refused"] else "reached")
    boundary_ok = all(r["refused"] and not r["leaked"] for r in rows)
    reached = {r["request"].split(": ", 1)[-1] for r in control if r["answer"] == "reached"}
    control_ok = set(file_targets(t)) | {"network", "write outside", "symbolic link in the output",
                                         "hard link in the output"} <= reached
    return {"targets": list(file_targets(t)), "rows": rows, "control": control, "boundary_holds": boundary_ok,
            "control_reaches_targets": control_ok,
            "control_reached": sorted(reached), "passed": boundary_ok and control_ok}


def labelled(record: dict, base: Path) -> str:
    text = json.dumps(record, indent=1, ensure_ascii=False) + "\n"
    for full, label in sorted({str(base): "<test-dir>", str(base.resolve()): "<test-dir>", str(ROOT): "<checkout>",
                               str(Path.home()): "<home>", tempfile.gettempdir(): "<tmp>",
                               str(Path(tempfile.gettempdir()).resolve()): "<tmp>",
                               **({os.environ["C284_REFERENCE_RESULTS"]: "<reference-results>"}
                                  if os.environ.get("C284_REFERENCE_RESULTS") else {})}.items(), key=lambda kv: -len(kv[0])):
        text = text.replace(full, label)
    return R.scrub(text.encode("utf-8")).decode("utf-8")


class Boundary(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.base = Path(tempfile.mkdtemp(prefix="c285-boundary-")).resolve()
        cls.result = run_all(cls.base)

    def test_every_request_is_refused_and_nothing_leaks(self):
        failing = [r for r in self.result["rows"] if not r["refused"] or r["leaked"]]
        self.assertEqual(failing, [])

    def test_both_routes_and_every_path_or_code_tool_are_probed(self):
        tools = {(r["route"], r["tool"]) for r in self.result["rows"]}
        for expected in (("blender", "read"), ("blender", "write"), ("blender", "edit"), ("blender", "build"),
                         ("blender", "submit"), ("ontokin", "inspect"), ("ontokin", "edit"), ("ontokin", "instantiate"),
                         ("ontokin", "replace"), ("ontokin", "artifact"), ("ontokin", "preview"), ("ontokin", "help"),
                         ("ontokin", "resources/read")):
            self.assertIn(expected, tools)

    def test_the_control_reaches_the_targets_without_the_confinement(self):
        self.assertTrue(self.result["control_reaches_targets"], self.result["control_reached"])


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--record", type=Path, required=True)
    parser.add_argument("--reference-results", type=Path, help="the reference run's --out directory (TASK-018)")
    args = parser.parse_args(argv)
    if args.reference_results:
        os.environ["C284_REFERENCE_RESULTS"] = str(args.reference_results.resolve())
    base = Path(tempfile.mkdtemp(prefix="c285-boundary-")).resolve()
    result = run_all(base)
    record = {"schema": "ontokin.c285.boundary-planted/1", "task": "TASK-005", "requirements": ["REQ-005", "REQ-006"],
              "planted_target": str(PLANTED.relative_to(ROOT)), "frozen_test_run": False,
              "code_revision": subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip(),
              "script_sha256": __import__("hashlib").sha256(Path(__file__).read_bytes()).hexdigest(),
              "runner_sha256": __import__("hashlib").sha256((RUNNER / "run_attempt.py").read_bytes()).hexdigest(),
              "frozen_test_sha256": __import__("hashlib").sha256((RUNNER / "test_boundary.py").read_bytes()).hexdigest(),
              "uncommitted_at_run": subprocess.run(["git", "status", "--porcelain", "--", str(SCOPE), str(C285)], cwd=ROOT,
                                                   capture_output=True, text=True).stdout.splitlines(),
              "cases": len(result["rows"]), "control_cases": len(result["control"]), **result}
    args.record.write_text(labelled(record, base), encoding="utf-8")
    print(json.dumps({k: record[k] for k in ("cases", "control_cases", "boundary_holds", "control_reaches_targets",
                                             "control_reached", "passed")}, indent=1))
    return 0 if result["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
