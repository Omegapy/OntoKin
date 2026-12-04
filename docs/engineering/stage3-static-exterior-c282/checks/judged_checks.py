"""Every revision the judged sessions accepted, delivered fresh, checked and measured (C282, TASK-032, TASK-033, TASK-037).

    TMPDIR="$(cd "$TMPDIR" && pwd -P)/" .venv/bin/python -B docs/engineering/stage3-static-exterior-c282/checks/judged_checks.py \
        --sessions ../OntoKin-local/c282/sessions --output-dir NEW_DIR --tools ../../OntoKin/tools \
        --checks-out evidence/EXTERIOR-CHECKS.json --bounds-out evidence/DEVIATION-BOUNDS.json \
        --measures-out evidence/MEASURES.json --noncar-out NEW_DIR/NONCAR-CHECKS.json \
        --bundle-out evidence/judged-bundle.json [--workers 6]

This scope's adaptation of C281's ``checks/judged_checks.py``, which keeps its bytes. The car's store is the one of
sessions 1 to 4 (each continued session 1's in place), the enclosure's that of session 5. Copies are read, so the raw
records never change. The accepted revisions and the requests that made them are read from each session's raw event
stream (``stream.jsonl``), in order:

1. **The complete exterior** (from session 2's last placement on): each revision is judged by
   ``configurations.judge_config``, exactly as the readiness gate judged its ten configurations, with the revision's
   own configuration (``FULL``): row DL against the GLB that the session store holds for it, C279's delivery check
   (the independent GLB checker with normals, the deviation bound against 1.0 mm, the Khronos validator with the
   Three.js loader), the shape rows with ``checks/exterior_declaration.py`` from the revision's own dimensions, the
   rows on the delivered mesh (GZ, LP, SB, T3, the arch's mesh probe, E1, ID with the replacement under the model's
   own names, the materials) and row RS.
2. **A partial revision** of the construction (``partial``, before every component is in place): two fresh
   deliveries, byte-identical, the sidecar naming its GLB and the revision, equal to the session store's GLB; C279's
   delivery check; row RS. It has no whole exterior to judge by shape.
3. **The enclosure** (session 5): every accepted revision, as a partial one (TASK-037's artifact checks).
4. **Measures** (TASK-032): each accepted request of the sessions is replayed under C279's counting harness, from the
   revision before it in a new store, with the model's own arguments: each service request's counted operations,
   elapsed time and tessellation units, and the result's size, beside the ordinary ceiling. The replay must reach
   the same revision as the session.

The judged revision's bundle (the last revision of exercise 3, MODEL-SESSIONS.md) is written to ``--bundle-out``.
Deliveries go to NEW_DIR/<name>/ (outside Git).
"""
from __future__ import annotations

import argparse
import concurrent.futures
import json
from pathlib import Path
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
for path in (str(ROOT), str(HERE)):
    if path not in sys.path:
        sys.path.insert(0, path)
import configurations  # noqa: E402
import mesh_rows  # noqa: E402

JUDGED = "sha256:3dc401e06daad27c941ed0d0a5a6c651a0df0292ef3a8e72e7841d6670bccfaa"
FIRST_COMPLETE = "add-wheel-rr-1"     # session 2's last placement: from here on every component is in place
BASE = {"wheelbase": 2600, "overall_height": 1450, "ground_clearance": 140, "arch_crown_clearance": 45,
        "wheels": "WheelSet", "paint": "starting"}
# The configuration that each request of the complete exterior reaches (CRITERIA.md, section 5; the sessions' requests).
FULL_STEPS = {
    "add-wheel-rr-1": {},
    "wheelbase-2700": {"wheelbase": 2700},
    "replace-wfl-dished": {"replaced": {"wheel_front_left": "dished_front_left"}},
    "replace-wfr-dished": {"replaced": {"wheel_front_right": "dished_front_right"}},
    "replace-wrl-dished": {"replaced": {"wheel_rear_left": "dished_rear_left"}},
    "replace-wrr-dished": {"replaced": {"wheel_rear_right": "dished_rear_right"}, "wheels": "WheelSetDished"},
    "paint-red-055": {"paint": "exercise 3"},
    "height-1500mm": {"overall_height": 1500},
    "clearance-150": {"ground_clearance": 150},
}


def accepted_requests(session_dir: Path) -> list:
    """The session's accepted instantiate, replace and edit requests, in order: (request_id, tool, arguments, revision)."""
    calls, out = {}, []
    for line in (session_dir / "stream.jsonl").read_text(encoding="utf-8").splitlines():
        event = json.loads(line)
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
                body = json.loads(content if isinstance(content, str) else "".join(x.get("text", "") for x in content))
                if body.get("outcome") == "accepted":
                    out.append({"request_id": call["input"]["request_id"], "tool": tool, "arguments": call["input"],
                                "base": body["base_revision"], "revision": body["accepted_revision"]})
    return out


def stored(store_db: Path, project: str, revision: str) -> tuple:
    db = sqlite3.connect(f"file:{store_db}?mode=ro", uri=True)
    try:
        raw = db.execute("SELECT raw FROM sources WHERE project_id=? AND revision=?", (project, revision)).fetchone()[0]
        glbs = [bytes(r[0]) for r in db.execute("SELECT data FROM artifacts WHERE project_id=? AND source_revision=?",
                                                (project, revision))]
    finally:
        db.close()
    return json.loads(raw), sorted({configurations.sha(g) for g in glbs if g[:4] == b"glTF"})


def run_partial(name: str, project: str, bundle_path: str, store_shas: list, output_dir: str, tools_dir: str) -> dict:
    """Two fresh deliveries, C279's delivery check, the store's GLB and row RS (a partial revision, or the enclosure)."""
    from ontokin.authoring.interface import AuthoringInterface
    from ontokin.parametric import entry
    entry.MEMO.clear()
    started = time.time()
    bundle = json.loads(Path(bundle_path).read_text(encoding="utf-8"))
    target = Path(output_dir) / name
    target.mkdir(parents=True)
    out = []
    with tempfile.TemporaryDirectory(prefix=f"c282-judged-{name}-") as tmp:
        for i in range(2):
            ui = AuthoringInterface.create_project(Path(tmp) / f"s{i}", project, bundle, outputs=Path(tmp) / f"o{i}",
                                                   call_timeout=configurations.CALL_TIMEOUT_S)
            try:
                rev = ui.accepted()
                glb = Path(ui.call("artifact", {"kind": "glb"})["handle"]["path"]).read_bytes()
                side = Path(ui.call("artifact", {"kind": "semantic"})["handle"]["path"]).read_bytes()
            finally:
                ui.close()
            out.append((rev, glb, side))
    rev, glb, side = out[0]
    (target / "delivery.glb").write_bytes(glb)
    (target / "delivery.semantic.json").write_bytes(side)
    check_delivery = configurations.load(configurations.C279_CHECKS / "check_delivery.py", "c279_check_delivery")
    delivery = check_delivery.check_dir(target, Path(configurations.NODE), Path(tools_dir).resolve())
    (target / "delivery-checks.json").write_text(json.dumps(delivery, indent=1, default=str) + "\n", encoding="utf-8")
    sidecar = json.loads(side)
    regions = delivery["deviation_bound"].get("regions", [])
    budget = configurations.resources(bundle, glb)
    nodes = mesh_rows.nodes(glb)
    record = {"revision": rev, "partial": "no whole exterior to judge by shape" if project == "car" else "the enclosure",
              "parts": sorted(n.name for n in nodes),
              "delivery": {"glb_sha256": configurations.sha(glb), "glb_bytes": len(glb), "sidecar_sha256": configurations.sha(side),
                           "sidecar_names_revision": sidecar["program_revision"] == rev,
                           "sidecar_names_glb": sidecar["glb"]["sha256"].split(":")[-1] == configurations.sha(glb),
                           "second_delivery_identical": out[1] == out[0], "session_store_glb_sha256": store_shas,
                           "identical_to_session_store_glb": bool(store_shas) and store_shas == [configurations.sha(glb)]},
              "delivery_checks": {"verdicts": delivery["verdicts"],
                                  "structure_problems": delivery["verify_parametric_glb"].get("problems", [])[:20],
                                  "khronos": {k: delivery["khronos_and_three"].get(k) for k in
                                              ("validator_version", "errors", "warnings", "three_version", "failed")
                                              if k in delivery["khronos_and_three"]}},
              "deviation_bound": {"largest_bound_m": max((r.get("bound_m") or 0.0 for r in regions), default=None),
                                  "regions": regions},
              "identity": {"every_node_has_source_identity": all(n.identity for n in nodes)},
              "resources": budget}
    record["passed"] = {"DL": (record["delivery"]["sidecar_names_revision"] and record["delivery"]["sidecar_names_glb"]
                               and record["delivery"]["second_delivery_identical"]
                               and (not store_shas or record["delivery"]["identical_to_session_store_glb"])),
                        **{f"delivery:{k}": v for k, v in delivery["verdicts"].items()},
                        "ID": record["identity"]["every_node_has_source_identity"],
                        "RS tessellation and output": budget["within_limits"]}
    record["seconds"] = round(time.time() - started, 1)
    return record


def run_full(name: str, bundle_path: str, store_shas: list, start_wheels: dict, config: dict, output_dir: str,
             tools_dir: str) -> dict:
    built = store_shas[0] if len(store_shas) == 1 else (",".join(store_shas) if store_shas else None)
    return configurations.judge_config(name, bundle_path, built, start_wheels, output_dir, tools_dir, config=config)


def replay(project: str, base_bundle_path: str, request: dict, work: str) -> dict:
    """The model's own request, replayed from the revision before it under the counting harness, in a new store."""
    configurations.PROJECT = project          # this worker process only: the Client serves one project
    from ontokin.parametric import entry
    entry.MEMO.clear()
    bundle = json.loads(Path(base_bundle_path).read_text(encoding="utf-8"))
    client = configurations.Client(Path(work) / "store", Path(work) / "outputs", bundle)
    try:
        base = client.accepted()
        args = {k: v for k, v in request["arguments"].items() if k not in ("request_id", "expected_revision")}
        result = client.act(request["request_id"], request["tool"], args, base=base)
        row = client.actions[-1]
    finally:
        client.close()
    return {"request_id": request["request_id"], "tool": request["tool"], "base_equal_to_session": base == request["base"],
            "revision": result.get("edit_revision"), "same_revision_as_session": result.get("edit_revision") == request["revision"],
            **{k: row[k] for k in ("outcome", "elapsed_s", "result_bytes", "largest_request_operations",
                                   "largest_request_elapsed_ms", "tessellation_units", "within_ceiling",
                                   "result_within_bound", "requests")}}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--sessions", type=Path, required=True, help="OntoKin-local/c282/sessions")
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--tools", type=Path, required=True)
    parser.add_argument("--checks-out", type=Path, required=True)
    parser.add_argument("--bounds-out", type=Path, required=True)
    parser.add_argument("--measures-out", type=Path, required=True)
    parser.add_argument("--noncar-out", type=Path, required=True)
    parser.add_argument("--bundle-out", type=Path, required=True)
    parser.add_argument("--workers", type=int, default=6)
    args = parser.parse_args(argv)
    args.output_dir.mkdir(parents=True, exist_ok=False)
    began = time.time()
    car_requests = [r for s in (1, 2, 3, 4) for r in accepted_requests(args.sessions / f"session-{s}")]
    for s in (1, 2, 3, 4):
        for r in accepted_requests(args.sessions / f"session-{s}"):
            next(x for x in car_requests if x["request_id"] == r["request_id"])["session"] = s
    enclosure_requests = [dict(r, session=5) for r in accepted_requests(args.sessions / "session-5")]
    bundles = args.output_dir / "bundles"
    bundles.mkdir()
    store_shas = {}
    with tempfile.TemporaryDirectory(prefix="c282-judged-store-") as tmp:
        for project, session in (("car", 1), ("enclosure", 5)):
            copy = Path(tmp) / project
            shutil.copytree(args.sessions / f"session-{session}" / project / "store", copy)
            requests = car_requests if project == "car" else enclosure_requests
            revisions = [requests[0]["base"]] + [r["revision"] for r in requests]
            for revision in revisions:
                bundle, shas = stored(copy / "program-agent.sqlite3", project, revision)
                (bundles / f"{revision.split(':')[1][:16]}.json").write_text(json.dumps(bundle, indent=1, ensure_ascii=False) + "\n",
                                                                            encoding="utf-8")
                store_shas[revision] = shas
    judged_text = (bundles / f"{JUDGED.split(':')[1][:16]}.json").read_text(encoding="utf-8")
    args.bundle_out.write_text(judged_text, encoding="utf-8")
    path = lambda revision: str(bundles / f"{revision.split(':')[1][:16]}.json")  # noqa: E731
    complete_from = next(i for i, r in enumerate(car_requests) if r["request_id"] == FIRST_COMPLETE)
    plan, config = [], dict(BASE, replaced={})
    for i, r in enumerate(car_requests):
        name = f"s{r['session']}-{r['request_id']}"
        if i < complete_from:
            plan.append(("partial", name, r))
            continue
        step = FULL_STEPS[r["request_id"]]
        config = dict(config, **{k: v for k, v in step.items() if k != "replaced"},
                      replaced={**config["replaced"], **step.get("replaced", {})}, name=name)
        plan.append(("full", name, r, dict(config)))
    # the starting wheel sets' identities (ID: a replaced wheel's successor has its own), from session 2's last revision
    with tempfile.TemporaryDirectory(prefix="c282-judged-wheels-") as tmp:
        first = configurations.deliver(json.loads(Path(path(car_requests[complete_from]["revision"])).read_text(encoding="utf-8")),
                                       Path(tmp) / "d")
    start_wheels = {n.name.split(".", 1)[1]: (n.identity or {}).get("element_id") for n in mesh_rows.nodes(first["glb"])
                    if n.cls in mesh_rows.WHEEL_SETS}
    results, measures, noncar = {}, {}, {}
    with concurrent.futures.ProcessPoolExecutor(max_workers=max(1, min(args.workers, 6))) as pool:
        futures = {}
        for item in plan:
            kind, name, r = item[:3]
            if kind == "full":
                f = pool.submit(run_full, name, path(r["revision"]), store_shas[r["revision"]], start_wheels, item[3],
                                str(args.output_dir), str(args.tools))
            else:
                f = pool.submit(run_partial, name, "car", path(r["revision"]), store_shas[r["revision"]],
                                str(args.output_dir), str(args.tools))
            futures[f] = ("car", name)
        for r in enclosure_requests:
            name = f"s5-{r['request_id']}"
            futures[pool.submit(run_partial, name, "enclosure", path(r["revision"]), store_shas[r["revision"]],
                                str(args.output_dir), str(args.tools))] = ("enclosure", name)
        for project, requests in (("car", car_requests), ("enclosure", enclosure_requests)):
            for r in requests:
                work = args.output_dir / "replay" / r["request_id"]
                futures[pool.submit(replay, project, path(r["base"]), r, str(work))] = ("replay", f"s{r['session']}-{r['request_id']}")
        for future in concurrent.futures.as_completed(futures):
            group, name = futures[future]
            try:
                result = future.result()
            except Exception as exc:  # noqa: BLE001  (kept and reported, never dropped)
                import traceback
                result = {"failed_to_run": f"{type(exc).__name__}: {exc}"[:2000], "trace": traceback.format_exc()[-3000:]}
            {"car": results, "enclosure": noncar, "replay": measures}[group][name] = result
            failed = [k for k, v in (result.get("passed") or {}).items() if not v] if group != "replay" else []
            print(group, name, result.get("failed_to_run") or (("failed: " + str(failed)) if failed else "ok"),
                  result.get("seconds", result.get("elapsed_s")), flush=True)
    head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    dirty = subprocess.run(["git", "status", "--porcelain", "--", "ontokin", "tools", "docs/engineering/stage3-static-exterior-c282/checks"],
                           cwd=ROOT, capture_output=True, text=True).stdout.strip()
    order = [item[1] for item in plan]

    def ok(r):
        return isinstance(r.get("passed"), dict) and all(r["passed"].values())
    for item in plan:
        r = results[item[1]]
        if r.get("revision") and r["revision"] != item[2]["revision"]:
            r.setdefault("passed", {})["fresh_revision_equals_stored"] = False
    compact = {name: {k: v for k, v in results[name].items() if k not in ("deviation_bound",)} for name in order}
    for name in order:
        if "deviation_bound" in results[name]:
            compact[name]["largest_bound_m"] = results[name]["deviation_bound"].get("largest_bound_m")
    checks = {"schema": "ontokin.c282.exterior-checks/1", "task": "TASK-032, TASK-033", "code_revision": head,
              "tree_clean": dirty == "", "store": "the store of sessions 1 to 4 (OntoKin-local/c282/sessions/session-1/car/store), read from a copy",
              "judged": {"revision": JUDGED, "bundle": "evidence/judged-bundle.json",
                         "bundle_sha256": configurations.sha(judged_text.encode("utf-8"))},
              "tolerances": {"E1_m": mesh_rows.E1_M, "T3_m": mesh_rows.T3_M, "T2_mm": 1.0, "SB_m": mesh_rows.SB_TOLERANCE_M,
                             "GZ_outset_m": [configurations.OUTSET_M, mesh_rows.GZ_OUTSET_TOLERANCE_M],
                             "LP_centre_m": mesh_rows.LP_CENTRE_TOLERANCE_M},
              "order": [{"name": item[1], "kind": item[0], "session": item[2]["session"], "request_id": item[2]["request_id"],
                         "revision": item[2]["revision"], "passed": ok(results[item[1]])} for item in plan],
              "wall_seconds": round(time.time() - began, 1), "revisions": compact}
    checks["passed"] = all(ok(results[n]) for n in order)
    bounds = {"schema": "ontokin.c282.deviation-bounds/1", "code_revision": head, "target_m": 0.001,
              "note": "an engineering target for the tessellation's deviation, not a claim of exact geometry",
              "revisions": {n: {"revision": results[n].get("revision"),
                                "largest_bound_m": (results[n].get("deviation_bound") or {}).get("largest_bound_m")}
                            for n in order}}
    replays = [measures[f"s{r['session']}-{r['request_id']}"] for r in car_requests + enclosure_requests]
    measured = {"schema": "ontokin.c282.measures/1", "code_revision": head,
                "label": "engineering measurements on one host (the owner's Mac) with one model; not a scale limit, a benchmark or an advantage",
                "ceiling": configurations.CEILING, "result_bound_bytes": configurations.MAX_RESULT_BYTES,
                "replays": {f"s{r['session']}-{r['request_id']}": measures[f"s{r['session']}-{r['request_id']}"]
                            for r in car_requests + enclosure_requests},
                "resources": {n: results[n].get("resources") for n in order},
                "enclosure_resources": {n: noncar[n].get("resources") for n in noncar}}
    measured["passed"] = {"every_replay_reached_the_session_revision": all(m.get("same_revision_as_session") for m in replays),
                          "every_request_within_ceiling": all(m.get("within_ceiling") for m in replays),
                          "every_result_within_bound": all(m.get("result_within_bound") for m in replays),
                          "largest_request_operations": max((m.get("largest_request_operations") or 0) for m in replays),
                          "largest_request_elapsed_ms": max((m.get("largest_request_elapsed_ms") or 0) for m in replays)}
    noncar_record = {"schema": "ontokin.c282.noncar-checks/1", "code_revision": head,
                     "revisions": {f"s5-{r['request_id']}": dict(noncar[f"s5-{r['request_id']}"], request=r["request_id"])
                                   for r in enclosure_requests}}
    noncar_record["passed"] = all(ok(v) for v in noncar_record["revisions"].values())
    for target, record in ((args.checks_out, checks), (args.bounds_out, bounds), (args.measures_out, measured),
                           (args.noncar_out, noncar_record)):
        text = json.dumps(record, indent=1, default=str) + "\n"
        if "/Users/" in text:
            raise SystemExit(f"a home-directory path would be recorded in {target.name}")
        target.write_text(text, encoding="utf-8")
    print(json.dumps({"passed": checks["passed"], "measures": measured["passed"], "noncar": noncar_record["passed"],
                      "wall_seconds": round(time.time() - began, 1)}, indent=1))
    return 0 if checks["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
