"""Actual scripted deliveries of both routes for the tests and the controls, made once and kept (C274 checks).

``scripted(route)`` returns the bytes of C272's (OntoKin) or C273's (Blender) own scripted runs
of V1, V2 and N1 from their start states, made by ``scripted_runs.py`` in a child process into
the checking worker's scratch directory beside the clone:

    ../OntoKin-local/c274/checks-runs/deliveries/<key>/<route>/

``<key>`` is a digest of every pinned component, the committed records and the product's files,
so that a kept run is reused only for the same inputs. ``C274_CHECKS_RUNS`` names another
directory. Nothing here imports the product.

[OntoKin] The retained source of each case is rebuilt with C272's ``rebuild_case`` in a new empty
workspace. Its installed environment is an existing one beside the clone whose installed
``ontokin`` payload equals the checkout's ``ontokin/`` byte for byte (verified here, file by file);
nothing is installed. Without such an environment the rebuild is not run and is reported so.
"""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

import reuse

ROUTES = ("ontokin", "blender_python")


def local_base() -> Path:
    root = reuse.REPO.resolve()
    return (root.parent.parent if root.parent.name == "OntoKin-worktrees" else root.parent) / "OntoKin-local"


def runs_dir() -> Path:
    override = os.environ.get("C274_CHECKS_RUNS")
    return Path(override).resolve() if override else local_base() / "c274" / "checks-runs"


def _tracked(prefix: str) -> list[str]:
    listing = subprocess.run(["git", "ls-files", prefix], cwd=reuse.REPO, capture_output=True, text=True, check=True).stdout
    return sorted(p for p in listing.splitlines() if p)


def key() -> str:
    h = hashlib.sha256()
    used = [n for n in reuse.PINS if n.startswith(reuse.C273_HARNESS) or n.endswith(("c272/runner.py", "c272/rebuild.py", "rebuild_entry.py"))]
    for name in sorted(used) + sorted(reuse.DATA_PINS):
        h.update(f"{name}\t{reuse.PINS.get(name) or reuse.DATA_PINS[name]}\n".encode())
    for relative in _tracked("ontokin") + _tracked("docs/engineering/localized-repair-c273/blender_route") \
            + _tracked("docs/engineering/semantic-export-c210/evidence/proof") + ["docs/engineering/localized-repair-c253/corpus.json"]:
        h.update(f"{relative}\t{hashlib.sha256((reuse.REPO / relative).read_bytes()).hexdigest()}\n".encode())
    h.update(hashlib.sha256((Path(__file__).resolve().parent / "scripted_runs.py").read_bytes()).digest())
    return h.hexdigest()[:20]


def verified_install_env() -> tuple[Path | None, dict]:
    """An existing installed environment whose ``ontokin`` payload equals the checkout's ``ontokin/``."""
    tracked = _tracked("ontokin")
    base = local_base()
    candidates = sorted(base.glob("c273/package/*/ontokin/rebuild/install-env")) + sorted(base.glob("c272/runs/*/rebuild/install-env"))
    tried = []
    for env in candidates:
        payloads = sorted(env.glob("lib/python*/site-packages/_ontokin_reference_payload"))
        python = env / "bin" / "python"
        if len(payloads) != 1 or not python.exists():
            tried.append({"env": str(env.relative_to(base)), "reason": "no single payload or interpreter"})
            continue
        payload = payloads[0]
        mismatch = [t for t in tracked if not (payload / t).is_file() or (payload / t).read_bytes() != (reuse.REPO / t).read_bytes()]
        installed = sorted(str(p.relative_to(payload)) for p in (payload / "ontokin").rglob("*") if p.is_file() and "__pycache__" not in p.parts)
        extra = sorted(set(installed) - set(tracked))
        if mismatch or extra:
            tried.append({"env": str(env.relative_to(base)), "reason": f"{len(mismatch)} files differ, {len(extra)} extra"})
            continue
        return env, {"environment": "<OntoKin-local>/" + str(env.relative_to(base)), "verified": "the installed ontokin payload "
                     f"equals the checkout's ontokin/ in all {len(tracked)} tracked files", "tried": tried}
    return None, {"environment": None, "reason": "no installed environment with the checkout's ontokin/ was found", "tried": tried}


def _run(route: str, out: Path) -> dict:
    command = [sys.executable, "-I", "-B", str(Path(__file__).resolve().parent / "scripted_runs.py"), "--route", route, "--out", str(out)]
    env_info = {}
    if route == "ontokin":
        env, env_info = verified_install_env()
        if env is not None:
            command += ["--install-env", str(env)]
    environment = {k: v for k, v in os.environ.items() if k in ("PATH", "HOME", "LANG", "LC_ALL")}
    environment["TMPDIR"] = str(Path(tempfile.gettempdir()).resolve()) + "/"
    process = subprocess.run(command, cwd=reuse.REPO, capture_output=True, text=True, env=environment, timeout=1800)
    (out.parent / f"{route}.log").write_text(process.stdout + "\n--- stderr ---\n" + process.stderr)
    if process.returncode != 0:
        raise RuntimeError(f"the scripted runs of {route} failed: {process.stderr[-2000:]}")
    return {"installEnvironment": env_info}


def scripted(route: str) -> dict:
    """The kept scripted runs of one route, made now if absent (see the module text)."""
    if route not in ROUTES:
        raise ValueError(route)
    base = runs_dir() / "deliveries" / key()
    out = base / route
    marker = base / f"{route}.COMPLETE.json"
    if not marker.is_file():
        if out.exists():
            raise RuntimeError(f"an incomplete run exists at {out}; it is kept, not replaced: remove it or set C274_CHECKS_RUNS")
        base.mkdir(parents=True, exist_ok=True)
        info = _run(route, out)
        marker.write_text(json.dumps({"key": base.name, "route": route, **info}, indent=1) + "\n")
    info = json.loads(marker.read_text())
    return {"route": route, "dir": out, "key": base.name, "info": info,
            "cases": {case: (_ontokin_case(out, case) if route == "ontokin" else _blender_case(out, case))
                      for case in ("V1", "V2", "N1") + (("V1-other-form",) if route == "ontokin" else ())}}


def _hex_map(value: dict) -> dict:
    return {name: bytes.fromhex(v["data"]) for name, v in value.items()}


def _lines(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]


def _ontokin_case(out: Path, case: str) -> dict:
    record = out / "cases" / case / "record"
    authority = json.loads((record / "authority.json").read_text())
    outcome = json.loads((record / "outcome.json").read_text())
    log = _lines(record / "exchanges.jsonl")
    edit_request = next(x["request"] for x in log if x["kind"] == "request" and x["label"] == "edit")
    edit_response = next(x["response"] for x in log if x["kind"] == "response" and x["label"] == "edit")
    state = {k: {"sourceFiles": _hex_map(authority[k]["sourceFiles"]), "artifacts": _hex_map(authority[k]["artifacts"]),
                 **{f: authority[k][f] for f in authority[k] if f not in ("sourceFiles", "artifacts")}}
             for k in ("start", "candidate", "retained")}
    keep = out / "cases" / case / "rebuild"
    rebuild = None
    if (keep / "rebuild-record.json").is_file():
        document = json.loads((keep / "rebuild-record.json").read_text())
        rebuild = {"record": document, "artifacts": {n: (keep / n).read_bytes() for n in document["artifacts"]},
                   "sources": dict(state["retained"]["sourceFiles"])}
    return {"case": case, "start": state["start"], "candidate": state["candidate"], "retained": state["retained"],
            "decision": authority["decision"], "implementation": outcome["implementation"],
            "editRequest": edit_request, "editResponse": edit_response, "rebuild": rebuild}


def _blender_case(out: Path, case: str) -> dict:
    base = out / case
    authority = json.loads((base / "record" / "authority.json").read_text())

    def decode(value):
        if isinstance(value, dict):
            if set(value) == {"encoding", "data"} and value.get("encoding") == "hex":
                return bytes.fromhex(value["data"])
            return {k: decode(v) for k, v in value.items()}
        if isinstance(value, list):
            return [decode(v) for v in value]
        return value
    authority = decode(authority)
    decision = json.loads((base / "record" / "decision.json").read_text())
    rebuild_record_raw = (base / "rebuild" / "record.json").read_bytes()
    rebuilt = {n: (base / "rebuild" / "retained" / "rebuilt" / n).read_bytes()
               for n in ("assembly.glb",) if (base / "rebuild" / "retained" / "rebuilt" / n).is_file()}
    return {"case": case, "authority": authority, "decision": decision, "rebuildRecordRaw": rebuild_record_raw,
            "rebuilt": rebuilt}
