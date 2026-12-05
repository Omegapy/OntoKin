"""Every revision that the judged sessions accepted, judged by the frozen criteria record's rows (C283, TASK-031;
REQ-023, REQ-024, REQ-025, REQ-007, REQ-022).

    TMPDIR="$(cd "$TMPDIR" && pwd -P)/" .venv/bin/python -B docs/engineering/stage3-geometry-repair-c283/checks/result_checks.py \
        --sessions ../OntoKin-local/c283/sessions --output-dir NEW_DIR --tools ../OntoKin/tools \
        --exercises docs/engineering/stage3-geometry-repair-c283/evidence/EXERCISES.json \
        --noncar docs/engineering/stage3-geometry-repair-c283/evidence/NONCAR.json \
        --record docs/engineering/stage3-geometry-repair-c283/evidence/RESULT-CHECKS.json [--workers 6] [--renderers 2]

The result evaluation's ``revisions.*``, ``enclosure_revisions.*`` and ``tasks.*`` fields (COVERAGE.json); run
``exercises.py`` and ``noncar.py`` first. The functions that judge are
the scripted sequence's own (``readiness_sequence.py`` and ``configurations.py``), so a revision of a session is judged
exactly as readiness judged the scripted construction and the configurations:

1. **The requests.** Each session directory's raw event stream (``stream.jsonl``) gives the accepted ``instantiate``,
   ``replace`` and ``edit`` requests in order, with the model's own arguments (C282's ``accepted_requests``). The car's
   sessions (1 to 4 and a contingency of one of them) form one line of revisions in one store; session 5's enclosure has
   its own. Each project's store is read from a copy of its last session's store (a contingency session works in a
   copy of the earlier one), so the raw records never change.
2. **Measures.** Each accepted request is replayed from the revision before it, in a new store, under C279's counting
   harness (``configurations.Client``): its counted operations, elapsed time, tessellation units and result size beside
   the ordinary ceiling and the result bound. The replay must reach the session's revision. These are row RS's building
   request.
3. **A partial revision** of the car (not every one of the fourteen components in place): ``judge_partial`` with the
   kinds of part that stand in the revision's source: rows T2, T6, T8, T9, ID, DL and RS, and GZ, LP, T3 and B2 as soon as
   glazing, lamps or wheels stand. The rows that judge the whole exterior record why they do not apply.
4. **A complete revision**: ``configurations.judge_config`` with the revision's own configuration (its dimensions,
   paint and wheel sets, followed from the model's requests from the starting values), ``closing`` (rows CB and CV and
   Blender's import check) and ``config_rows``: all 27 rows of the criteria record.
5. **The enclosure**: every accepted revision delivered fresh and checked as ``enclosure_source.py`` checks its scripted
   states: rows T2, GLB, normals, khronos and RS.
6. **The seven tasks' declared outcomes** (``task_outcomes``): the construction, the five exercises and the non-car
   task, from the rows above and the records of ``exercises.py`` and ``noncar.py``.

Outputs go to NEW_DIR (outside Git); the record keeps no machine path.

**Changed after the sessions** (the owner's decision of 2026-12-05, OWNER-DECISIONS.md, "The result judge's two
defects"): ``follow()`` keeps the wheel parts' names as the model placed them, so that row ID's clause on the
unreplaced wheels skips the replaced ones; ``enclosure_revision`` measures the enclosure from its loaded program. The
first run at the frozen script is kept as ``evidence/RESULT-CHECKS-RUN-1.json``.
"""
from __future__ import annotations

import argparse
import concurrent.futures
import json
from pathlib import Path
import re
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
for p in (str(ROOT), str(HERE)):
    if p not in sys.path:
        sys.path.insert(0, p)
import configurations as C  # noqa: E402
import exercise_declarations  # noqa: E402
import readiness_sequence as R  # noqa: E402

SCHEMA = "ontokin.c283.result-checks/1"
PANELS = ("FrontBumper", "Hood", "Cabin", "RearQuarter", "RearBumper")
KINDS = {"glazing": ("Windshield", "SideGlazing", "RearWindow"), "lamps": ("HeadLamps", "TailLamps"),
         "wheels": ("WheelSet", "WheelSetDished")}
COMPLETE = {"panels": 5, "glazing": 3, "lamps": 2, "wheels": 4}
PLACED = re.compile(r"^    public part (\w+) @ \"[\w-]+\": (\w+) \{", re.M)
OBJECT_CAR = re.compile(r"^\s*object car @ \"[\w-]+\": (\w+)", re.M)
NOT_PARTIAL = ("T1", "T7", "T10", "E1", "E2", "B1", "S1", "O1", "O2", "G1", "G2", "SI", "SB", "MT", "CB", "CV")
WHY_PARTIAL = ("not applicable: a partial revision (not every component is in place); the row judges the whole "
               "exterior, as at the scripted construction's partial revisions")
ROWS = ("T1", "T2", "T3", "T6", "T7", "T8", "T9", "T10", "E1", "E2", "B1", "B2", "S1", "O1", "O2", "G1", "G2", "SI", "SB",
        "GZ", "LP", "ID", "DL", "MT", "RS", "CB", "CV")
NO_MEASURE = {"largest_request_operations": None, "largest_request_elapsed_ms": None, "result_bytes": None,
              "within_ceiling": False, "result_within_bound": False}
LENGTH = re.compile(r"^\s*(-?\d+(?:\.\d+)?)\s*(?:\[\s*(mm|m)\s*\]|(mm|m))?\s*$")


# -- the sessions' requests -------------------------------------------------------------------------------------------
def accepted_requests(session_dir: Path) -> list:
    """The session's accepted instantiate, replace and edit requests, in order (C282's reading of the event stream)."""
    calls, out = {}, []
    for line in (session_dir / "stream.jsonl").read_text(encoding="utf-8").splitlines():
        try:
            event = json.loads(line)
        except ValueError:
            continue
        if event.get("type") == "assistant":
            for c in event["message"]["content"]:
                if c.get("type") == "tool_use":
                    calls[c["id"]] = c
        elif event.get("type") == "user" and isinstance(event["message"]["content"], list):
            for c in event["message"]["content"]:
                if not (isinstance(c, dict) and c.get("type") == "tool_result" and c["tool_use_id"] in calls):
                    continue
                call = calls[c["tool_use_id"]]
                tool = call["name"].split("__")[-1]
                if tool not in ("instantiate", "replace", "edit") or c.get("is_error"):
                    continue
                content = c["content"]
                try:
                    body = json.loads(content if isinstance(content, str)
                                      else "".join(x.get("text", "") for x in content))
                except ValueError:
                    continue
                if body.get("outcome") == "accepted":
                    out.append({"request_id": call["input"].get("request_id"), "tool": tool, "arguments": call["input"],
                                "base": body.get("base_revision"), "revision": body.get("accepted_revision")})
    return out


def sessions(base: Path) -> list:
    """Each session's directory, number, project and requests, in the order the sessions started."""
    found = []
    for directory in sorted(p for p in base.iterdir() if (p / "SESSION-RECORD.json").is_file()):
        record = json.loads((directory / "SESSION-RECORD.json").read_text(encoding="utf-8"))
        given = json.loads((directory / "given.json").read_text(encoding="utf-8"))
        found.append({"dir": directory, "session": record["session"], "name": record["name"],
                      "contingency_of": record.get("contingency_of"),
                      "project": next(iter(record["projects"])), "started_utc": record["started_utc"],
                      "store": Path(given["store_dirs"][next(iter(record["projects"]))]),
                      "requests": accepted_requests(directory)})
    return sorted(found, key=lambda s: s["started_utc"])


# -- a revision's configuration, followed from the requests -----------------------------------------------------------
def length_mm(value) -> float | None:
    """A length as the model wrote it (``2700[mm]``, ``2.7[m]``, ``2700 mm`` or a number of metres), in millimetres."""
    if isinstance(value, (int, float)):
        return float(value) * 1000.0
    match = LENGTH.match(str(value))
    if not match:
        return None
    unit = match.group(2) or match.group(3) or "m"
    return float(match.group(1)) * (1.0 if unit == "mm" else 1000.0)


def follow(config: dict, request: dict) -> tuple[dict, list]:
    """The configuration after one accepted request, and what the request set that is not a configuration value."""
    config = json.loads(json.dumps(config))
    other = []
    args = request["arguments"]
    if request["tool"] == "edit":
        for item in args.get("set", []):
            path, value = item.get("path"), item.get("value")
            key = (path or "").removeprefix("car.")
            if key in ("wheelbase", "overall_height", "ground_clearance", "arch_crown_clearance"):
                mm = length_mm(value)
                config[key] = mm if mm is None or mm != int(mm) else int(mm)
            elif key == "paint":
                same = re.sub(r"\s", "", str(value)) == re.sub(r"\s", "", exercise_declarations.PAINT_AFTER)
                start = re.sub(r"\s", "", str(value)) == re.sub(r"\s", "", C.PAINTS["starting"])
                config["paint"] = "exercise 3" if same else "starting" if start else f"other: {value}"
            else:
                other.append({"path": path, "value": value})
    elif request["tool"] == "replace" and args.get("assembly") == "car":
        old, new = args.get("part"), args.get("name")
        origin = next((k for k, v in config["replaced"].items() if v == old), old)
        config["replaced"][origin] = new
        # ``wheel_parts`` keeps the names as the model placed them: row ID skips the replaced ones by those names
        # (``configurations.judge_config``). Changed after the sessions under the owner's decision of 2026-12-05
        # ("The result judge's two defects"): the frozen script renamed them to the successors.
        if len(config["replaced"]) == 4 and args.get("component") == "WheelSetDished":
            config["wheels"] = "WheelSetDished"
    return config, other


def placed(source: str) -> dict:
    """The car's placed components by kind, from the revision's source: the parts that ``instantiate`` adds to the class
    of the object ``car`` (``CarExterior``), whose body ends at the first line that closes a top-level block."""
    car = OBJECT_CAR.search(source)
    start = source.find(f"class {car.group(1)} ") if car else -1
    end = source.find("\n}", start) if start >= 0 else -1
    body = source[start:end] if start >= 0 and end > start else ""
    parts = {name: cls for name, cls in PLACED.findall(body)}
    kinds = {"panels": sorted(n for n, c in parts.items() if c in PANELS)}
    for kind, classes in KINDS.items():
        kinds[kind] = sorted(n for n, c in parts.items() if c in classes)
    return kinds


def wheel_ids(store_db: Path, revision: str) -> dict:
    """The element identity of each wheel set in the GLB that the session's store exported for the revision."""
    import mesh_rows
    db = sqlite3.connect(f"file:{store_db}?mode=ro", uri=True)
    try:
        glbs = [bytes(r[0]) for r in db.execute("SELECT data FROM artifacts WHERE project_id='car' AND source_revision=?",
                                                (revision,))]
    finally:
        db.close()
    glb = next((g for g in glbs if g[:4] == b"glTF"), None)
    if glb is None:
        return {}
    return {n.name.split(".", 1)[1]: (n.identity or {}).get("element_id") for n in mesh_rows.nodes(glb)
            if n.cls in mesh_rows.WHEEL_SETS}


def stored(store_db: Path, project: str, revision: str) -> tuple[dict, str | None]:
    """The revision's stored bundle and the GLB that the session's store exported for it."""
    db = sqlite3.connect(f"file:{store_db}?mode=ro", uri=True)
    try:
        row = db.execute("SELECT raw FROM sources WHERE project_id=? AND revision=?", (project, revision)).fetchone()
        glbs = [bytes(r[0]) for r in db.execute("SELECT data FROM artifacts WHERE project_id=? AND source_revision=?",
                                                (project, revision))]
    finally:
        db.close()
    shas = sorted({C.sha(g) for g in glbs if g[:4] == b"glTF"})
    return json.loads(row[0]), (shas[0] if len(shas) == 1 else ",".join(shas) if shas else None)


# -- the workers ------------------------------------------------------------------------------------------------------
def replay(project: str, base_bundle_path: str, request: dict, work: str) -> dict:
    """The model's own request, replayed from the revision before it under the counting harness, in a new store."""
    C.PROJECT = project          # this worker process only: the Client serves one project
    from ontokin.parametric import entry
    entry.MEMO.clear()
    bundle = json.loads(Path(base_bundle_path).read_text(encoding="utf-8"))
    client = C.Client(Path(work) / "store", Path(work) / "outputs", bundle)
    try:
        base = client.accepted()
        args = {k: v for k, v in request["arguments"].items() if k not in ("request_id", "expected_revision")}
        result = client.act(request["request_id"] or "replayed", request["tool"], args, base=base)
        row = client.actions[-1]
    finally:
        client.close()
    shutil.rmtree(Path(work) / "store", ignore_errors=True)
    return {"request_id": request["request_id"], "tool": request["tool"], "base_equal_to_session": base == request["base"],
            "revision": result.get("edit_revision"), "same_revision_as_session": result.get("edit_revision") == request["revision"],
            **{k: row[k] for k in ("outcome", "elapsed_s", "result_bytes", "largest_request_operations",
                                   "largest_request_elapsed_ms", "tessellation_units", "within_ceiling",
                                   "result_within_bound")}}


def enclosure_revision(name: str, bundle_path: str, built_sha: str | None, measure: dict, output_dir: str,
                       tools_dir: str) -> dict:
    """An enclosure revision delivered fresh and checked as the scripted assembly checks its states."""
    import enclosure_source
    from ontokin.authoring.interface import AuthoringInterface
    from ontokin.parametric import entry
    entry.MEMO.clear()
    started = time.time()
    bundle = json.loads(Path(bundle_path).read_text(encoding="utf-8"))
    target = Path(output_dir) / "enclosure" / name
    target.mkdir(parents=True)
    with tempfile.TemporaryDirectory(prefix=f"c283-result-{name}-") as tmp:
        ui = AuthoringInterface.create_project(Path(tmp) / "s", "enclosure", bundle, outputs=Path(tmp) / "o",
                                               call_timeout=C.CALL_TIMEOUT_S)
        try:
            revision = ui.accepted()
            glb = Path(ui.call("artifact", {"kind": "glb"})["handle"]["path"]).read_bytes()
            side = Path(ui.call("artifact", {"kind": "semantic"})["handle"]["path"]).read_bytes()
        finally:
            ui.close()
    (target / "delivery.glb").write_bytes(glb)
    (target / "delivery.semantic.json").write_bytes(side)
    check_delivery = C.load(C.C279_CHECKS / "check_delivery.py", "c279_check_delivery")
    delivery = check_delivery.check_dir(target, Path(C.NODE), Path(tools_dir).resolve())
    (target / "delivery-checks.json").write_text(json.dumps(delivery, indent=1, default=str) + "\n", encoding="utf-8")
    regions = delivery["deviation_bound"].get("regions", [])
    worst = max(((r.get("bound_m") or 0) * 1000 for r in regions), default=None)
    v = delivery["verdicts"]
    from ontokin.bundle import load_bundle
    # the loaded program, as ``enclosure_source`` measures its states; changed after the sessions under the owner's
    # decision of 2026-12-05 ("The result judge's two defects"): the frozen script passed the plain bundle
    budget = enclosure_source.resources(load_bundle(bundle), glb)
    sidecar = json.loads(side)
    requests_ok = bool(measure) and measure.get("within_ceiling") and measure.get("result_within_bound")
    rows = {"T2": R.res(bool(v.get("deviation")), largest_bound_mm=worst, target_mm=1.0, regions=len(regions)),
            "GLB": R.res(bool(v.get("structure")) and bool(v.get("sidecar_names_glb")),
                         sidecar_names_revision=sidecar.get("program_revision") == revision,
                         identical_to_session_store_glb=built_sha == C.sha(glb)),
            "normals": R.res(bool(v.get("normals"))),
            "khronos": R.res(bool(v.get("khronos")), **{k: delivery["khronos_and_three"].get(k) for k in
                                                         ("validator_version", "errors", "warnings", "three_version")
                                                         if k in delivery["khronos_and_three"]}),
            "RS": R.res(budget["within_limits"] is True and bool(requests_ok), tessellation=budget, building_request=measure)}
    return {"revision": revision, "glb_sha256": C.sha(glb), "rows": rows, "seconds": round(time.time() - started, 1)}


# -- the seven tasks' declared outcomes (CRITERIA.md sections 1, 2, 5 and 6; NONCAR-TASK.md) -------------------------
def not_passed(rows: dict) -> dict:
    """The rows of a revision that did not pass (a row that does not apply is a string and is not counted)."""
    return {code: row.get("result") for code, row in rows.items() if isinstance(row, dict) and row.get("result") != "passed"}


def task_outcomes(lines: dict, revisions: dict, enclosure: dict, exercises: dict, noncar: dict) -> dict:
    """``tasks.1`` to ``tasks.7`` of the coverage matrix.

    1. **The construction** (sessions 1 and 2, and a contingency of either): its last accepted revision holds every
       component of section 2 (five panels, three glazing parts, two lamp sets, four wheel sets), each placed by an
       accepted ``instantiate`` of the model, and every one of the 27 rows passes there. The visual rubric is judged in
       the reading of the views (RESULT-VIEWS.json), not here.
    2. to 6. **Exercises 1 to 5**: ``exercises.py``'s result (row PR against the declaration, the refusals of exercises
       4 and 5 with the store's evidence); for exercise 2, rows T3 and B2 pass at the revision after the fourth
       replacement, as section 5 declares.
    7. **The non-car task**: ``noncar.py``'s results (the preview, the width edit, the replacement, the search of the
       product code) and, at the assembled, widened and replaced revisions, every row of the enclosure's fresh delivery.
    """
    tasks = {}
    construction = [r for r in lines["car"] if r["planned_session"] in (1, 2)]
    if not construction:
        tasks["1"] = R.res(False, reason="the construction sessions accepted no request")
    else:
        last = construction[-1]["revision"]
        entry = revisions[last]
        placed_by = [r["arguments"].get("name") for r in construction if r["tool"] == "instantiate"]
        missing = {k: COMPLETE[k] - len(entry["placed"].get(k, [])) for k in COMPLETE
                   if len(entry["placed"].get(k, [])) != COMPLETE[k]}
        every = [n for k in COMPLETE for n in entry["placed"].get(k, [])]
        failing = not_passed(entry["rows"])
        tasks["1"] = R.res(entry["kind"] == "complete" and not missing and not failing
                           and all(n in placed_by for n in every),
                           revision=last, sessions=sorted({r["session"] for r in construction}),
                           placed=entry["placed"], components_missing=missing,
                           placed_by_the_models_instantiate=sorted(n for n in every if n in placed_by),
                           not_placed_by_an_instantiate_of_the_construction=sorted(n for n in every if n not in placed_by),
                           rows_not_passed=failing)
    by_number = {e["exercise"]: e for e in exercises.get("exercises", [])}
    for number in range(1, 6):
        e = by_number.get(number)
        if e is None:
            tasks[str(number + 1)] = R.res(None, reason="exercises.py's record holds no result for this exercise")
            continue
        details = {"exercise": number, "name": e.get("name"), "exercises_record": "evidence/EXERCISES.json",
                   "not_found": e.get("not_found"), "summary": e.get("summary"),
                   "refusal_passed": (e.get("refusal") or {}).get("passed") if "refusal" in e else None,
                   "recovery_passed": e.get("recovery_passed")}
        ok = bool(e.get("passed"))
        if number == 2 and ok:
            after = e["requests"][-1]["accepted_revision"]
            rows = (revisions.get(after) or {}).get("rows", {})
            t3b2 = {code: (rows.get(code) or {}).get("result") if isinstance(rows.get(code), dict) else rows.get(code)
                    for code in ("T3", "B2")}
            details["after_revision"], details["T3_and_B2_after"] = after, t3b2
            ok = all(v == "passed" for v in t3b2.values())
        tasks[str(number + 1)] = R.res(ok, **details)
    passed = noncar.get("passed") or {}
    task_revisions = noncar.get("revisions") or {}
    deliveries = {name: not_passed((enclosure.get(rev) or {}).get("rows") or {"judged": {"result": "missing"}})
                  for name, rev in task_revisions.items()}
    tasks["7"] = R.res(bool(passed) and all(passed.values()) and bool(task_revisions)
                       and not any(deliveries.values()),
                       noncar_record="evidence/NONCAR.json", noncar_passed=passed, not_found=noncar.get("not_found"),
                       revisions=task_revisions, delivery_rows_not_passed=deliveries,
                       statement="a transfer check on one small object; it claims no general support")
    return tasks


# -- the run ----------------------------------------------------------------------------------------------------------
def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--sessions", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--tools", type=Path, required=True)
    parser.add_argument("--record", type=Path, required=True)
    parser.add_argument("--exercises", type=Path, required=True, help="exercises.py's record (EXERCISES.json)")
    parser.add_argument("--noncar", type=Path, required=True, help="noncar.py's record (NONCAR.json)")
    parser.add_argument("--workers", type=int, default=6)
    parser.add_argument("--renderers", type=int, default=2)
    args = parser.parse_args(argv)
    out = args.output_dir.resolve()
    out.mkdir(parents=True, exist_ok=False)
    began = time.time()
    found = sessions(args.sessions)
    stores = {}
    for s in reversed(found):     # the last session of a project: a contingency works in a copy of the earlier store
        if s["project"] not in stores:
            target = out / "stores" / s["project"]
            shutil.copytree(s["store"], target)
            stores[s["project"]] = target / "program-agent.sqlite3"
    lines = {"car": [], "enclosure": []}
    for s in found:
        for i, request in enumerate(s["requests"]):
            lines[s["project"]].append({**request, "session": s["session"], "index_in_session": i,
                                        "planned_session": s["contingency_of"] or s["session"]})
    (out / "bundles").mkdir()

    by_revision = {}

    def bundle_file(project: str, revision: str, label: str) -> tuple[str, str | None]:
        bundle, built = stored(stores[project], project, revision)
        path = out / "bundles" / f"{project}-{label}.json"
        path.write_text(json.dumps(bundle, indent=1) + "\n", encoding="utf-8")
        by_revision.setdefault(revision, path.name)
        (out / "bundles" / "revisions.json").write_text(json.dumps(by_revision, indent=1) + "\n", encoding="utf-8")
        return str(path), built

    with concurrent.futures.ProcessPoolExecutor(max_workers=max(1, min(args.workers, 6))) as pool, \
            concurrent.futures.ProcessPoolExecutor(max_workers=max(1, args.renderers)) as renderers:
        replays = {}
        for project, line in lines.items():
            for n, request in enumerate(line):
                base_path, _ = bundle_file(project, request["base"], f"{n:02d}-base")
                replays[(project, n)] = pool.submit(R.guard, replay, project, base_path, request,
                                                    str(out / "replay" / f"{project}-{n:02d}"))
        measured = {key: f.result() for key, f in replays.items()}
        print("replayed", round(time.time() - began, 1), flush=True)

        def action(measure: dict) -> dict:
            return measure if measure.get("largest_request_operations") is not None else NO_MEASURE

        car_config = {**C.by_name("start"), "name": "session", "replaced": {}, "wheel_parts": list(C.WHEELS)}
        partial_f, complete_f, configs, others, labels, start_wheels = {}, {}, {}, {}, {}, None
        for n, request in enumerate(lines["car"]):
            car_config, other = follow(car_config, request)
            configs[n], others[n] = car_config, other
            path, built = bundle_file("car", request["revision"], f"{n:02d}")
            kinds = placed(json.loads(Path(path).read_text(encoding="utf-8"))["entry"]["source"])
            labels[n] = f"{n:02d}-{request['request_id'] or request['tool']}"
            if all(len(kinds[k]) == COMPLETE[k] for k in COMPLETE):
                if start_wheels is None:     # the first complete revision: the wheel sets as first placed
                    start_wheels = wheel_ids(stores["car"], request["revision"])
                config = dict(car_config, name=labels[n], wheel_parts=list(car_config["wheel_parts"]))
                configs[n] = config
                complete_f[n] = (kinds, pool.submit(R.guard, C.judge_config, labels[n], path, built, start_wheels,
                                                    str(out / "configurations"), str(args.tools), config),
                                 renderers.submit(R.guard, R.closing, labels[n], path, str(out), config))
            else:
                standing = [k for k in ("glazing", "lamps", "wheels") if kinds[k]]
                partial_f[n] = (kinds, pool.submit(R.guard, R.judge_partial, labels[n], n, path, built,
                                                   action(measured[("car", n)]), str(out), str(args.tools), standing))
        enc_f = {}
        for n, request in enumerate(lines["enclosure"]):
            path, built = bundle_file("enclosure", request["revision"], f"{n:02d}")
            label = f"{n:02d}-{request['request_id'] or request['tool']}"
            enc_f[n] = (label, request, pool.submit(R.guard, enclosure_revision, label, path, built,
                                                    measured[("enclosure", n)], str(out), str(args.tools)))
        revisions = {}
        for n, request in enumerate(lines["car"]):
            measure = measured[("car", n)]
            same = bool(measure.get("same_revision_as_session"))
            entry = {"session": request["session"], "request_id": request["request_id"], "tool": request["tool"],
                     "base": request["base"], "configuration": configs[n], "other_values_set": others[n],
                     "measure": measure}
            if n in partial_f:
                kinds, future = partial_f[n]
                judged = future.result()
                entry.update(kind="partial", placed=kinds, judged={k: judged.get(k) for k in (
                    "failed_to_run", "trace", "glb_sha256", "parts_standing", "standing", "seconds")})
                if judged.get("failed_to_run"):
                    rows = {code: R.res(None, reason=judged["failed_to_run"][:300]) for code in ROWS}
                else:
                    rows = dict(judged["rows"])
                    for code in NOT_PARTIAL:
                        rows[code] = WHY_PARTIAL
            else:
                kinds, jf, cf = complete_f[n]
                judged, closed = jf.result(), cf.result()
                entry.update(kind="complete", placed=kinds,
                             judged={"failed_to_run": judged.get("failed_to_run"), "trace": judged.get("trace"),
                                     "seconds": judged.get("seconds"),
                                     "glb_sha256": (judged.get("delivery") or {}).get("glb_sha256")},
                             closing={k: closed.get(k) for k in ("failed_to_run", "trace", "deliveries",
                                                                 "parts_removed", "controls", "seconds")})
                reason = judged.get("failed_to_run") or closed.get("failed_to_run")
                if reason:
                    rows = {code: R.res(None, reason=reason[:300]) for code in ROWS}
                else:
                    rows = R.config_rows(configs[n], judged, [action(measure)], closed)
                    candidate = (closed.get("deliveries") or {}).get("candidate", {}).get("glb_sha256")
                    if R.bare(candidate) != R.bare(judged["delivery"]["glb_sha256"]):
                        for code in ("CB", "CV", "T7", "T10"):
                            rows[code] = R.res(None, reason="the closing checks' candidate is not the judged GLB")
            if not same and isinstance(rows.get("RS"), dict):
                rows["RS"] = R.res(False, reason="the replay did not reach the session's revision", judged=rows["RS"])
            entry["rows"] = rows
            revisions[request["revision"]] = entry
            print(labels[n], entry["kind"], {k: (v if isinstance(v, str) else v.get("result")) for k, v in rows.items()},
                  flush=True)
        enclosure = {}
        for n, (label, request, future) in enc_f.items():
            judged = future.result()
            rows = judged.get("rows") or {code: R.res(None, reason=judged.get("failed_to_run"))
                                          for code in ("T2", "GLB", "normals", "khronos", "RS")}
            if not measured[("enclosure", n)].get("same_revision_as_session"):
                rows["RS"] = R.res(False, reason="the replay did not reach the session's revision", judged=rows["RS"])
            enclosure[request["revision"]] = {"session": request["session"], "request_id": request["request_id"],
                                              "tool": request["tool"], "measure": measured[("enclosure", n)],
                                              "rows": rows, "judged": {k: judged.get(k) for k in (
                                                  "failed_to_run", "trace", "glb_sha256", "seconds")}}
            print(label, {k: v.get("result") for k, v in rows.items()}, flush=True)
    head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    dirty = subprocess.run(["git", "status", "--porcelain", "--", "ontokin", "tools",
                            "docs/engineering/stage3-geometry-repair-c283/checks"],
                           cwd=ROOT, capture_output=True, text=True).stdout.strip()
    record = {"schema": SCHEMA, "task": "TASK-031", "code_revision": head, "tree_clean": dirty == "",
              "sessions": [{k: s[k] for k in ("session", "name", "project", "started_utc")} | {
                  "accepted_requests": len(s["requests"]), "location_label": f"OntoKin-local/c283/sessions/{s['dir'].name}/"}
                  for s in found],
              "outputs_label": f"OntoKin-local/c283/{out.name}/", "revisions": revisions, "enclosure_revisions": enclosure,
              "tasks": task_outcomes(lines, revisions, enclosure, json.loads(args.exercises.read_text(encoding="utf-8")),
                                     json.loads(args.noncar.read_text(encoding="utf-8"))),
              "wall_seconds": round(time.time() - began, 1)}
    text = R.scrub(json.dumps(record, indent=1, default=str), ROOT, out, args.sessions.resolve(), Path.home())
    args.record.write_text(text + "\n", encoding="utf-8")
    print("wall seconds", record["wall_seconds"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
