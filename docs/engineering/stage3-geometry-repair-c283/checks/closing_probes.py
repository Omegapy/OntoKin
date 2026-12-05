"""The probe of the closing repair's candidates (C283, TASK-008; REQ-008, REQ-015, REQ-025, DEC-005, DEC-017).

    TMPDIR="$(cd "$TMPDIR" && pwd -P)/" .venv/bin/python -B docs/engineering/stage3-geometry-repair-c283/checks/closing_probes.py \
        --work NEW_DIR --output docs/engineering/stage3-geometry-repair-c283/evidence/CLOSING-PROBES.json

For each closing form of ``checks/exterior_source.py`` (``FORM``) and each wheelbase of ``WHEELBASES``, the host's
assembled copy (``exterior_source.engineering``) is delivered through the concise interface in a new store under
NEW_DIR, and its delivery is checked:

- by ``tools/parametric_boundary_check.py`` with ``checks/boundary_declaration.py``'s declaration of the
  configuration (the closing sections and the lower roundings intended to close; the underside's centre declared
  open);
- by ``tools/verify_parametric_glb.py`` with its sidecar;
- for its counted operations: C279's unchanged harness, in its ordinary mode, on the starting project of the same form
  (``create``) and the first five construction actions (the painted panels; the bumpers are the first and the fifth),
  so that each form's cost is seen beside C282's (``c282``). The selected form's measures on the whole sequence are
  ``measure/early_measures.py``'s (evidence/EARLY-MEASURES.json).

The open control (the selected form without its closing parts) is delivered and checked at each wheelbase as well.
Each candidate that is delivered and passes the GLB checker is then rendered with its two controls (C282's
construction and the open control) by ``checks/closing_views.py``, with one camera for each compared set, and the
record keeps each set's views and verdicts. The images stay under NEW_DIR, outside Git; the record gives their SHA-256.
"""
from __future__ import annotations

import argparse
import importlib.util
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
for p in (str(ROOT), str(HERE)):
    if p not in sys.path:
        sys.path.insert(0, p)
import boundary_declaration  # noqa: E402
import closing_views  # noqa: E402
import exterior_source  # noqa: E402

FORMS = ("c282", "floor-parts", "floor-shared", "solid", "long-strip")
SELECTED = "floor-shared"
WHEELBASES = (2600, 2700)
RENDERED = ("floor-shared", "floor-parts", "long-strip")
HARNESS = ROOT / "docs/engineering/stage3-first-shell-c279/measure/measure_edit.py"
CLOSING_PART = re.compile(r"    public part (closure_strip|floor_closure) @ \"[\w-]+\": \w+ \{.*?\n    \}\n", re.S)


def sha(data: bytes) -> str:
    return closing_views.sha(data)


def deliver(bundle: dict, out: Path) -> dict:
    """Create a project from the bundle through the concise interface and copy its GLB and sidecar into ``out``."""
    from ontokin.authoring.interface import AuthoringInterface
    out.mkdir(parents=True, exist_ok=False)
    started = time.monotonic()
    try:
        ui = AuthoringInterface.create_project(out / "store", "probe", bundle, outputs=out / "outputs", call_timeout=900)
        revision = ui.accepted()
    except Exception as error:                         # a refused source is a result of the probe
        return {"delivered": False, "error": repr(error)[:1500].replace(str(out), "NEW_DIR/" + out.name)}
    try:
        glb = ui.call("artifact", {"kind": "glb", "revision": revision})
        sidecar = ui.call("artifact", {"kind": "semantic", "revision": revision})
        if "error" in glb or "error" in sidecar:
            return {"delivered": False, "revision": revision, "error": json.dumps([glb.get("error"), sidecar.get("error")])[:1500]}
        shutil.copy(glb["handle"]["path"], out / "model.glb")
        shutil.copy(sidecar["handle"]["path"], out / "model.semantic.json")
    finally:
        ui.close()
    data = (out / "model.glb").read_bytes()
    return {"delivered": True, "revision": revision, "seconds": round(time.monotonic() - started, 1),
            "glb_sha256": sha(data), "glb_bytes": len(data),
            "sidecar_sha256": sha((out / "model.semantic.json").read_bytes())}


def checks(out: Path, wheelbase: int) -> dict:
    decl = out / "declaration.json"
    decl.write_text(json.dumps(boundary_declaration.declaration(wheelbase / 1000), indent=1), encoding="utf-8")
    boundary = subprocess.run([sys.executable, "-I", "-B", str(ROOT / "tools/parametric_boundary_check.py"), str(out / "model.glb"),
                               "--declaration", str(decl)], capture_output=True, text=True)
    verify = subprocess.run([sys.executable, "-I", "-B", str(ROOT / "tools/verify_parametric_glb.py"), str(out / "model.glb"),
                             "--sidecar", str(out / "model.semantic.json")], capture_output=True, text=True)
    result = json.loads(boundary.stdout)
    return {"boundary_check": {"exit": boundary.returncode, "passed": result["passed"], "problems": result.get("problems", []),
                               "boundaries": [{k: b.get(k) for k in ("name", "intent", "widest_opening_m", "passed")}
                                              for b in result["boundaries"]]},
            "glb_checker": {"exit": verify.returncode, "passed": verify.returncode == 0}}


def operations(form: str) -> dict:
    """The counted operations of the form's starting project and of its first five construction actions."""
    spec = importlib.util.spec_from_file_location("c279_measure_edit", HARNESS)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    from ontokin.parametric.service import ParametricService
    from ontokin.parametric import entry
    exterior_source.FORM = form
    _, starting = exterior_source.bundle(exterior_source.starting())
    out = {"steps": []}
    entry.MEMO.clear()
    with tempfile.TemporaryDirectory(prefix="c283-probe-ops-") as tmp:
        service = ParametricService(Path(tmp) / "s.sqlite3")
        counter, n = m.Counter(), [0]

        def send(request):
            n[0] += 1
            return m.counted(service, counter, {"schema_version": m.PROTOCOL, "project_id": "p", "request_id": f"r{n[0]}", **request})
        try:
            with m.instrumented(service, counter):
                created = send({"operation": "create", "bundle": starting, "expected_program_revision": None,
                                "requested_level": "evaluated"})
                out["create"] = {"status": created["status"], "operations": created["operations_total"]}
                revision = created["accepted_program_revision"]
                for action in exterior_source.instantiate_plan()[:5] if revision else []:
                    patches = m.instantiate_patches(service, "p", revision, action)
                    step = send({"operation": "edit", "expected_program_revision": revision, "requested_level": "evaluated",
                                 "patches": patches})
                    entry_ = {"name": action["name"], "status": step["status"], "operations": step["operations_total"]}
                    if step["status"] != "succeeded":
                        entry_["diagnostics"] = [d.get("message") for d in step["_response"].get("diagnostics", [])][:2]
                        out["steps"].append(entry_)
                        break
                    out["steps"].append(entry_)
                    revision = step["accepted_program_revision"]
        finally:
            service.close()
    entry.MEMO.clear()
    return out


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--work", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--no-render", action="store_true")
    args = parser.parse_args(argv)
    args.work.mkdir(parents=True, exist_ok=False)
    record = {"schema": "ontokin.c283.closing-probes/1", "task": "TASK-008", "requirement": ["REQ-008", "REQ-015", "REQ-025"],
              "code_revision": subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip(),
              "command": "TMPDIR=... .venv/bin/python -B docs/engineering/stage3-geometry-repair-c283/checks/closing_probes.py "
                         "--work NEW_DIR --output docs/engineering/stage3-geometry-repair-c283/evidence/CLOSING-PROBES.json",
              "forms": list(FORMS), "selected": SELECTED, "wheelbases_mm": list(WHEELBASES),
              "operations": {}, "deliveries": {}, "views": {}}
    for form in FORMS:
        record["operations"][form] = operations(form)
    for wheelbase in WHEELBASES:
        for form in FORMS:
            exterior_source.FORM = form
            _, bundle = exterior_source.bundle(exterior_source.engineering(wheelbase=f"{wheelbase}[mm]"))
            out = args.work / f"{form}-{wheelbase}"
            entry = {"form": form, "wheelbase_mm": wheelbase} | deliver(bundle, out)
            if entry["delivered"]:
                entry |= checks(out, wheelbase)
            record["deliveries"][f"{form}-{wheelbase}"] = entry
            print(form, wheelbase, entry.get("delivered"), entry.get("boundary_check", {}).get("passed"),
                  entry.get("glb_checker", {}).get("passed"), flush=True)
        exterior_source.FORM = SELECTED
        _, bundle = exterior_source.bundle(exterior_source.engineering(wheelbase=f"{wheelbase}[mm]"))
        source, removed = CLOSING_PART.subn("", bundle["entry"]["source"])
        bundle["entry"]["source"] = source
        out = args.work / f"open-{wheelbase}"
        entry = {"form": "open", "closing_parts_removed": removed, "wheelbase_mm": wheelbase} | deliver(bundle, out)
        if entry["delivered"]:
            entry |= checks(out, wheelbase)
        record["deliveries"][f"open-{wheelbase}"] = entry
    exterior_source.FORM = SELECTED
    if not args.no_render:
        views = args.work / "views"
        sets = []
        for wheelbase in WHEELBASES:
            station = 0.85 + wheelbase / 1000 + 0.85
            for form in RENDERED:
                if record["deliveries"][f"{form}-{wheelbase}"].get("glb_checker", {}).get("passed"):
                    sets.append((f"{form}-{wheelbase}", {"candidate": args.work / f"{form}-{wheelbase}/model.glb",
                                                         "c282": args.work / f"c282-{wheelbase}/model.glb",
                                                         "open": args.work / f"open-{wheelbase}/model.glb"},
                                 {"front": round(station, 6), "rear": 0.0}))
        rendered = closing_views.run(sets, views)
        for name, s in rendered["sets"].items():
            record["views"][name] = {"result": s["result"], "deliveries": s["deliveries"],
                                     "views": {v: {"judged": e["judged"], "result": e["verdict"]["result"],
                                                   "reason": e["verdict"]["reason"],
                                                   "images": {r: i["sha256"] for r, i in e["images"].items()},
                                                   "measures": {r: {k: m.get(k) for k in ("statistic", "noise", "threshold", "line")}
                                                                for r, m in e["measures"].items()}}
                                               for v, e in s["views"].items()}}
        record["views_parameters"] = rendered["parameters"]
        record["views_record"] = "NEW_DIR/views/CLOSING-VIEWS.json (outside Git)"
    sel = [record["deliveries"][f"{SELECTED}-{w}"] for w in WHEELBASES]
    record["selected_passes"] = {
        "boundary_check": all(d.get("boundary_check", {}).get("passed") for d in sel),
        "glb_checker": all(d.get("glb_checker", {}).get("passed") for d in sel),
        "views": None if args.no_render else all(record["views"].get(f"{SELECTED}-{w}", {}).get("result") == "passed"
                                                 for w in WHEELBASES)}
    text = json.dumps(record, indent=1) + "\n"
    if "/Users/" in text or "/Volumes/" in text:
        raise SystemExit("a machine path would be recorded")
    args.output.write_text(text, encoding="utf-8")
    print(json.dumps(record["selected_passes"]))
    return 0 if all(v is not False for v in record["selected_passes"].values()) else 1


if __name__ == "__main__":
    raise SystemExit(main())
