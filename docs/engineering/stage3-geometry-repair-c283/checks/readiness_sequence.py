"""The scripted sequence of readiness (C283, TASK-019, TASK-020; REQ-005, REQ-007, REQ-009, REQ-011, REQ-016, REQ-017, REQ-023,
REQ-025).

    TMPDIR="$(cd "$TMPDIR" && pwd -P)/" .venv/bin/python -B docs/engineering/stage3-geometry-repair-c283/checks/readiness_sequence.py \
        --output-dir NEW_DIR --tools ../OntoKin/tools \
        --record docs/engineering/stage3-geometry-repair-c283/evidence/READINESS-SEQUENCE.json [--workers 6] [--renderers 2]

A scripted client (no model session; ``checks/configurations.py``'s ``Client``: the concise interface in process with
C279's unchanged counting harness on its transport) runs every step that the judged sessions will run, and the record
gives each entry of the coverage matrix (``COVERAGE.json``) its field:

1. **The construction.** ``create`` of ``examples/authoring/closed-exterior`` (``exterior_source.starting()``), then
   the 14 ``instantiate`` actions of ``exterior_source.instantiate_plan()``. After each, the revision's stored source
   is delivered fresh twice and judged (``judge_partial``): rows T2, T6, T8, T9, ID, DL and RS on every revision, and
   GZ, LP, T3 and B2 from the first revision on which glazing, lamps or wheels stand, over the parts that stand
   (``construction.<part>.rows``). The counts of four lamps and four wheel sets are the complete exterior's rows, and
   B2's declaration of the arches is made once every body panel stands.
2. **The inspections** of the assembled exterior: ``inspect`` of the car, of each of its fourteen parts and of the four
   parameters that the exercises edit, with ``fields`` ``["identity", "parameters"]``; each result's bytes beside the
   bound of 16,384 (``inspections``).
3. **The exercises** on one line of revisions (C282's ``build_line``, with the refusals' artifacts compared as well):
   row PR after each valid edit against ``exercise_declarations``; the invalid height and the stale revision refused,
   with the accepted revision, its source and its GLB unchanged (``exercises``).
4. **The other configurations** (``crown20``, ``crown85``, ``low``, ``high``, ``crown60``), each from ``start``'s
   accepted source in a store of its own.
5. **Each configuration judged** (``configurations.judge_config``, unchanged in its checks), and its rows mapped to
   the criteria record's rows (``config_rows``; CRITERIA.md section 4 says which check gives each row), with T1 from
   the inspected dimensions against the configuration's derived values, and the inspections of the car and of the four
   parameters at that revision.
6. **The closing ends at each configuration** (``closing``): the configuration's source delivered three ways, as it is
   (the candidate), without its floor closures (C282's construction) and without its closing parts (open); row CB:
   ``tools/parametric_boundary_check.py`` with ``checks/boundary_declaration.py``'s declaration on the candidate; CB's
   control (REQ-009: the same exterior with the repair removed, which is C282's construction): the same check on the
   exterior without its floor closures must fail at both closing ends (the open exterior's result is kept beside it);
   row CV: ``checks/closing_views.py``'s
   compared set of the three, whose verdict is CV's (inconclusive when a control shows no line); rows T7 and T10:
   Blender's import check of the candidate in that set.

Outputs go to NEW_DIR (outside Git); the record keeps each row's result and figures and no machine path.

``--from-raw --measured-at REV`` writes the record again from NEW_DIR/raw.pickle, running nothing; with
``--remeasure-views`` it first measures every closing set's kept images again with the present measure (no new render),
keeping the run's own views record once as NEW_DIR/CLOSING-VIEWS-MEASURE-1.json and each CV's earlier verdicts in its
``measured_again`` (the owner's decision of 2026-12-05 on CV's measure, OWNER-DECISIONS.md).
"""
from __future__ import annotations

import argparse
import concurrent.futures
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import time
import traceback

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
for p in (str(ROOT), str(HERE)):
    if p not in sys.path:
        sys.path.insert(0, p)
import boundary_declaration  # noqa: E402
import compare_revisions  # noqa: E402
import configurations as C  # noqa: E402
import exercise_declarations  # noqa: E402
import exterior_declaration  # noqa: E402
import exterior_source  # noqa: E402
import mesh_rows  # noqa: E402

SCHEMA = "ontokin.c283.readiness-sequence/1"
PROJECT = C.PROJECT
CONSTRUCTION = tuple(a["name"] for a in exterior_source.instantiate_plan())
FIRST = {"glazing": "windshield", "lamps": "head_lamps", "wheels": "wheel_front_left"}
PART_ROWS = {"GZ": "glazing", "LP": "lamps", "T3": "wheels", "B2": "wheels"}
EXERCISE_KEYS = {"ex1": 1, "ex2": 2, "ex3": 3, "ex4-recovery": 4, "ex5-recovery": 5}
INSPECTED_PARAMETERS = ("car.wheelbase", "car.paint", "car.overall_height", "car.ground_clearance")
T7_M = 0.000001
T10_DEG = 0.1
T8_DEG = 0.01
FLOOR_PART = re.compile(r"    public part floor_closure @ \"[\w-]+\": \w+ \{.*?\n    \}\n", re.S)
STRIP_PART = re.compile(r"    public part closure_strip @ \"[\w-]+\": \w+ \{.*?\n    \}\n", re.S)


def bare(digest: str | None) -> str | None:
    """A SHA-256 digest without its ``sha256:`` prefix, so that both spellings compare."""
    return None if digest is None else digest.removeprefix("sha256:")


def res(ok, **details) -> dict:
    """A row's result as the coverage evaluation reads it."""
    if ok is None:
        return {"result": "inconclusive", **details}
    return {"result": "passed" if ok else "failed", **details}


def scrub(text: str, *roots: Path) -> str:
    """Each machine path given, longest first, replaced by a label: no machine path is recorded."""
    for root in sorted({str(r) for r in roots}, key=len, reverse=True):
        text = text.replace(root, "NEW_DIR")
    return text


# -- inspections ------------------------------------------------------------------------------------------------------
def inspection(ui, path: str, revision: str | None = None) -> dict:
    from ontokin.authoring.interface import compact
    args = {"selector": {"path": path}, "fields": ["identity", "parameters"]}
    if revision:
        args["revision"] = revision
    result = ui.call("inspect", args)
    data = compact(result)
    error = (result.get("error") or {}).get("code")
    ok = error is None and len(data) <= C.MAX_RESULT_BYTES and bool(result.get("items"))
    return res(ok, path=path, bytes=len(data), bound_bytes=C.MAX_RESULT_BYTES, error=error, sha256=C.sha(data),
               items=len(result.get("items") or []))


def inspections_at(store: Path, revision: str, paths, work: Path) -> dict:
    from ontokin.authoring.interface import AuthoringInterface
    ui = AuthoringInterface(store, PROJECT, work, call_timeout=C.CALL_TIMEOUT_S, profile="parametric-0.1")
    try:
        return {p: inspection(ui, p, revision) for p in paths}
    finally:
        ui.close()


# -- the construction -------------------------------------------------------------------------------------------------
def build_start(work: Path) -> dict:
    _, bundle = exterior_source.bundle(exterior_source.starting())
    store = work / "line" / "store"
    client = C.Client(store, work / "line" / "outputs", bundle)
    steps = {}
    try:
        created = client.accepted()
        for action in exterior_source.instantiate_plan():
            revision = C._accept(client.act(action["name"], "instantiate", action), f"instantiate {action['name']}")
            steps[action["name"]] = {"revision": revision, "action": client.actions[-1]}
        start = client.accepted()
        snap = compare_revisions.snapshot(client.ui, start)
        parts = ("car", *[f"car.{p}" for p in CONSTRUCTION], *INSPECTED_PARAMETERS)
        inspected = {p: inspection(client.ui, p) for p in parts}
    finally:
        client.close()
    return {"store": str(store), "created": created, "start": start, "actions": client.actions, "steps": steps,
            "snapshot": snap, "inspections": inspected}


def glb_sha(ui, revision: str) -> str | None:
    got = ui.call("artifact", {"kind": "glb", "revision": revision})
    return None if "error" in got else C.sha(Path(got["handle"]["path"]).read_bytes())


def build_line(work: Path, start: dict) -> dict:
    """DEC-009's exercises on one line of revisions, from start, in the building store (C282's, with each refusal's
    GLB compared before and after)."""
    store = Path(start["store"])
    client = C.Client(store, work / "line" / "outputs-line")
    declarations = exercise_declarations.declarations()["exercises"]
    revisions, preservation, refusals = {"start": start["start"]}, {}, {}
    previous = start["snapshot"]
    try:
        for name in C.LINE:
            config = C.by_name(name)
            if name == "ex2":
                revision = C.replace_wheels(client, name)
            elif name == "ex4":
                before = client.accepted()
                glb_before = glb_sha(client.ui, before)
                invalid = client.act(name, "edit", {"set": [{"path": "car.overall_height", "value": "1500"}]})
                refusals["ex4 invalid"] = {"outcome": invalid.get("outcome"), "reason": invalid.get("reason"),
                                           "diagnostics": (invalid.get("diagnostics") or {}).get("items"),
                                           "accepted_unchanged": client.accepted() == before,
                                           "source_unchanged": C.stored_bundle(store, before) == C.stored_bundle(store, client.accepted()),
                                           "glb_unchanged": glb_before is not None and glb_sha(client.ui, client.accepted()) == glb_before}
                revision = C._accept(client.act(name, "edit", {"set": C.set_values(config, C.by_name("ex3"))}), name)
            elif name == "ex5":
                before = client.accepted()
                glb_before = glb_sha(client.ui, before)
                stale = client.act(name, "edit", {"set": C.set_values(config, C.by_name("ex4"))}, base=start["start"])
                state = client.act(name, "state", {})
                refusals["ex5 stale"] = {"outcome": stale.get("outcome"), "reason": stale.get("reason"),
                                         "names_current": stale.get("accepted_revision") == before,
                                         "accepted_unchanged": client.accepted() == before,
                                         "source_unchanged": C.stored_bundle(store, before) == C.stored_bundle(store, client.accepted()),
                                         "glb_unchanged": glb_before is not None and glb_sha(client.ui, client.accepted()) == glb_before,
                                         "state_accepted_revision": state.get("accepted_revision")}
                revision = C._accept(client.act(name, "edit", {"set": C.set_values(config, C.by_name("ex4"))},
                                                base=state.get("accepted_revision")), name)
            else:
                prior = C.by_name(C.LINE[C.LINE.index(name) - 1]) if name != "ex1" else C.by_name("start")
                revision = C._accept(client.act(name, "edit", {"set": C.set_values(config, prior)}), name)
            revisions[name] = revision
            snap = compare_revisions.snapshot(client.ui, revision)
            number = C.LINE.index(name) + 1
            declaration = next(e for e in declarations if e["exercise"] == number)
            preservation[f"exercise {number}"] = compare_revisions.judge(previous, snap, declaration)
            previous = snap
    finally:
        client.close()
    return {"revisions": revisions, "actions": client.actions, "preservation": preservation, "refusals": refusals}


# -- deliveries -------------------------------------------------------------------------------------------------------
def deliver(bundle: dict, work: Path) -> dict:
    """A fresh delivery through the interface in a new store: the GLB, the sidecar and the car's dimensions (a partial
    revision may lack a bumper, so no closure gap is read)."""
    client = C.Client(work / "store", work / "outputs", bundle)
    try:
        ui = client.ui
        revision = client.accepted()
        started, t = len(client.requests), time.perf_counter()
        glb = Path(ui.call("artifact", {"kind": "glb"})["handle"]["path"]).read_bytes()
        side = Path(ui.call("artifact", {"kind": "semantic"})["handle"]["path"]).read_bytes()
        client._record("deliver", "artifact (glb, semantic)", {}, {"outcome": "delivered"}, started, t)
        car = ui.call("inspect", {"selector": {"path": "car"}, "fields": ["parameters"]})["items"][0]["parameters"]
        values = {p["name"]: p["value"] for p in car}
    finally:
        client.close()
    return {"revision": revision, "glb": glb, "sidecar": side, "values": values, "actions": client.actions}


def normal_rows(delivery: dict) -> tuple[dict, dict]:
    objects = delivery["normals"]["objects"]
    smooth = [o.get("smooth_max_deg") for o in objects if o.get("smooth_max_deg") is not None]
    sharp = [o.get("sharp_min_deg") for o in objects if o.get("sharp_min_deg") is not None]
    verdict = bool(delivery["verdicts"].get("normals"))
    t8 = res(verdict and all(v <= T8_DEG for v in smooth), largest_smooth_deg=max(smooth, default=None), tolerance_deg=T8_DEG,
             normals_verdict=verdict)
    t9 = res(verdict and all(v > T8_DEG for v in sharp), smallest_sharp_deg=min(sharp, default=None), threshold_deg=T8_DEG,
             normals_verdict=verdict)
    return t8, t9


def judge_partial(part: str, index: int, bundle_path: str, built_sha: str | None, action: dict, output_dir: str,
                  tools_dir: str, standing_kinds: list | None = None) -> dict:
    """A partial revision of the construction: its delivery rows, and its part rows over the parts that stand.

    ``standing_kinds`` (glazing, lamps, wheels) is given by the result checks, whose sessions may place the parts in
    another order; the scripted sequence leaves it out and takes it from its own order."""
    from ontokin.parametric import entry
    entry.MEMO.clear()
    started = time.time()
    bundle = json.loads(Path(bundle_path).read_text(encoding="utf-8"))
    target = Path(output_dir) / "construction" / f"{index:02d}-{part}"
    target.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=f"c283-build-{part}-") as tmp:
        first = deliver(bundle, Path(tmp) / "first")
        second = deliver(bundle, Path(tmp) / "second")
    glb, side = first["glb"], first["sidecar"]
    (target / "delivery.glb").write_bytes(glb)
    (target / "delivery.semantic.json").write_bytes(side)
    check_delivery = C.load(C.C279_CHECKS / "check_delivery.py", "c279_check_delivery")
    delivery = check_delivery.check_dir(target, Path(C.NODE), Path(tools_dir).resolve())
    (target / "delivery-checks.json").write_text(json.dumps(delivery, indent=1, default=str) + "\n", encoding="utf-8")
    sidecar = json.loads(side)
    values = first["values"]
    nodes = mesh_rows.nodes(glb)
    classes = {n.cls for n in nodes if n.primitives}
    budget = C.resources(bundle, glb)
    v = delivery["verdicts"]
    regions = delivery["deviation_bound"].get("regions", [])
    rows = {}
    rows["T2"] = res(bool(v.get("deviation")), largest_bound_m=max((r.get("bound_m") or 0.0 for r in regions), default=None),
                     tolerance_m=0.001, regions=len(regions))
    rows["T6"] = res(bool(v.get("structure")), problems=delivery["verify_parametric_glb"].get("problems", [])[:5])
    rows["T8"], rows["T9"] = normal_rows(delivery)
    identity = mesh_rows.identity_rows(glb, sidecar, nodes)
    rows["ID"] = res(identity["passed"], nodes=identity["nodes"], without_identity=identity["without_identity"][:5],
                     differing_from_sidecar=identity["differing_from_sidecar"][:5])
    dl = {"sidecar_names_revision": sidecar["program_revision"] == first["revision"],
          "sidecar_names_glb": sidecar["glb"]["sha256"].split(":")[-1] == C.sha(glb),
          "second_delivery_identical": (second["revision"], second["glb"], second["sidecar"]) == (first["revision"], glb, side),
          "identical_to_building_store_glb": built_sha == C.sha(glb), "khronos_and_three": bool(v.get("khronos"))}
    rows["DL"] = res(all(dl.values()), **dl)
    requests_ok = all(a["within_ceiling"] and a["result_within_bound"] for a in first["actions"] + [action])
    rows["RS"] = res(budget["within_limits"] and requests_ok, building_action={k: action[k] for k in (
        "largest_request_operations", "largest_request_elapsed_ms", "result_bytes", "within_ceiling", "result_within_bound")},
        fresh_delivery_requests_within=all(a["within_ceiling"] and a["result_within_bound"] for a in first["actions"]),
        **{k: budget[k] for k in ("tessellation_units", "triangles_scene", "largest_geometry_triangles", "mesh_memory_bytes",
                                   "memory_limit", "glb_bytes", "within_limits")})
    standing = (set(standing_kinds) if standing_kinds is not None
                else {k for k, first_part in FIRST.items() if CONSTRUCTION.index(first_part) <= index})
    for row, kind in PART_ROWS.items():
        if kind not in standing:
            rows[row] = f"not applicable: no {kind} stand on this revision"
    if "glazing" in standing:
        gz = [r for r in mesh_rows.glazing_rows(glb, sidecar, C.OUTSET_M, nodes) if r["name"].split(" over ")[0] in classes]
        rows["GZ"] = res(bool(gz) and all(r["passed"] for r in gz), parts=[r["name"] for r in gz],
                         failed=[r for r in gz if not r["passed"]][:4])
    if "lamps" in standing:
        # the count of four lamps is the complete exterior's (judge_config); here only the lamps that stand
        lp = [r for r in mesh_rows.lamp_rows(glb, values, nodes) if r["name"] != "four lamps delivered"]
        rows["LP"] = res(bool(lp) and all(r["passed"] for r in lp), lamps=[r["name"] for r in lp],
                         failed=[r for r in lp if not r["passed"]][:4])
    if "wheels" in standing:
        t3 = [r for r in mesh_rows.wheel_rows(glb, values, nodes) if r["name"] != "four wheel sets delivered"]
        rows["T3"] = res(bool(t3) and all(r["passed"] for r in t3), wheels=[r["name"] for r in t3],
                         largest_departure_m=max((r["largest_departure_m"] for r in t3), default=None),
                         failed=[r for r in t3 if not r["passed"]][:4])
    if "wheels" in standing and not set(mesh_rows.PANELS) <= classes:
        # the declaration of the arches is made from the five panels (exterior_declaration.declaration)
        rows["B2"] = "not applicable: not every body panel, among them the arches' hood and rear quarter, stands on this revision"
    elif "wheels" in standing:
        probe = mesh_rows.arch_mesh_probe(glb, values, nodes)
        try:
            # B2 reads the declaration's arches only; a partial revision's delivery reads no bumper, so the closure gap
            # (which only the declaration's closures use) is given as not read
            decl = exterior_declaration.declaration(sidecar, {**values, "closure_gap": values.get("closure_gap", float("nan"))})
            shape = C.tool("parametric_shape_check").check(sidecar, {"arches": decl["arches"]})
            b2 = [C.compact_row(r) for r in shape["rows"] if r["row"] == "B2"]
            b2_error = None
        except Exception as error:  # noqa: BLE001  (the reason is kept; the row then cannot pass)
            b2, b2_error = [], f"{type(error).__name__}: {error}"[:300]
        rows["B2"] = res(bool(b2) and all(r["passed"] for r in b2) and probe["passed"], surface_rows=b2,
                         surface_error=b2_error, mesh_probe=probe)
    return {"part": part, "revision": first["revision"], "glb_sha256": C.sha(glb), "parts_standing": sorted(classes),
            "standing": sorted(standing), "rows": rows, "seconds": round(time.time() - started, 1)}


# -- a configuration --------------------------------------------------------------------------------------------------
def shape_row(record: dict, code: str) -> dict:
    found = [r for r in record["shape"]["rows"] if r["row"] == code]
    if not found:
        return res(None, reason=f"the shape check gave no row {code}")
    return res(all(r["passed"] for r in found), rows=len(found), failed=[r for r in found if not r["passed"]][:4])


def t1_row(config: dict, dimensions: dict) -> dict:
    """T1: each inspected dimension against the configuration's authored or derived value."""
    car = dict(exercise_declarations.STARTING)
    for key in ("wheelbase", "overall_height", "ground_clearance", "arch_crown_clearance"):
        car[key] = float(config[key])
    car["paint"] = C.PAINTS[config["paint"]]
    want = exercise_declarations.derived(car)
    compared, failed = 0, []
    for name, value in dimensions.items():
        if name not in want:
            continue
        expected = want[name]
        if name == "paint":
            ok = compare_revisions.parse_value(value) == compare_revisions.parse_value(expected)
        else:
            expected = expected / 1000.0
            ok = abs(value - expected) <= max(1e-12, 1e-12 * abs(expected))
        compared += 1
        if not ok:
            failed.append({"name": name, "inspected": value, "expected": expected})
    return res(compared > 0 and not failed, compared=compared, failed=failed)


def config_rows(config: dict, record: dict, build_actions: list, closing: dict) -> dict:
    p = record["passed"]
    rows = {"T1": t1_row(config, record["dimensions"])}
    regions = record["deviation_bound"]
    rows["T2"] = res(p["delivery:deviation"], largest_bound_m=regions["largest_bound_m"], tolerance_m=0.001)
    rows["T3"] = res(p["T3"], largest_departure_m=max((r["largest_departure_m"] for r in record["rows"]["T3"]
                                                       if "largest_departure_m" in r), default=None))
    rows["T6"] = res(p["delivery:structure"], problems=record["delivery_checks"]["structure_problems"][:5])
    objects = record["delivery_checks"]["normals"].values()
    smooth = [o["smooth_max_deg"] for o in objects if o.get("smooth_max_deg") is not None]
    sharp = [o["sharp_min_deg"] for o in objects if o.get("sharp_min_deg") is not None]
    rows["T8"] = res(p["delivery:normals"] and all(v <= T8_DEG for v in smooth), largest_smooth_deg=max(smooth, default=None))
    rows["T9"] = res(p["delivery:normals"] and all(v > T8_DEG for v in sharp), smallest_sharp_deg=min(sharp, default=None))
    check = (closing.get("import_check") or {})
    normals = check.get("normals") or {}
    if check:
        rows["T7"] = res(check.get("objects_checked", 0) > 0 and check.get("max_coordinate_difference_m") is not None
                         and check["max_coordinate_difference_m"] <= T7_M,
                         max_coordinate_difference_m=check.get("max_coordinate_difference_m"), tolerance_m=T7_M,
                         objects_checked=check.get("objects_checked"))
        rows["T10"] = res(normals.get("max_angle_deg") is not None and normals["max_angle_deg"] <= T10_DEG
                          and bool(normals.get("correspondence")), max_angle_deg=normals.get("max_angle_deg"),
                          tolerance_deg=T10_DEG, method=normals.get("method"))
    else:
        rows["T7"] = rows["T10"] = res(None, reason="no Blender import check of this configuration")
    rows["E1"] = res(shape_row(record, "E1")["result"] == "passed" and p["E1 delivered"],
                     surface=shape_row(record, "E1"), delivered=record["envelope_delivered"]["passed"])
    for code in ("E2", "B1", "S1", "O1", "O2", "G1", "G2", "SI"):
        rows[code] = shape_row(record, code)
    rows["B2"] = res(shape_row(record, "B2")["result"] == "passed" and p["B2 mesh probe"], surface=shape_row(record, "B2"),
                     mesh_probe=record["arch_mesh_probe"]["passed"])
    for code in ("SB", "GZ", "LP"):
        failed = [r for r in record["rows"][code] if not r["passed"]]
        rows[code] = res(p[code], rows=len(record["rows"][code]), failed=failed[:4])
    rows["ID"] = res(p["ID"], nodes=record["identity"]["nodes"], replacement_passed=record["identity"]["replacement_passed"])
    dl = {k: record["delivery"][k] for k in ("sidecar_names_revision", "sidecar_names_glb", "second_delivery_identical",
                                             "identical_to_building_store_glb")}
    rows["DL"] = res(p["DL"] and p["delivery:khronos"] and p.get("delivery:sidecar_names_glb", True),
                     khronos_and_three=p["delivery:khronos"], **dl)
    build_ok = all(a["within_ceiling"] and a["result_within_bound"] for a in build_actions)
    rows["RS"] = res(p["RS tessellation and output"] and p["RS fresh delivery requests"] and build_ok,
                     building_actions=len(build_actions), building_actions_within=build_ok,
                     largest_building_request_operations=max((a["largest_request_operations"] for a in build_actions), default=None),
                     **{k: record["resources"][k] for k in ("tessellation_units", "triangles_scene", "largest_geometry",
                                                             "largest_geometry_triangles", "mesh_memory_bytes", "memory_limit",
                                                             "glb_bytes", "within_limits")})
    rows["MT"] = res(p["materials"], nodes=record["materials"]["nodes"], failed=record["materials"]["failed"][:4])
    rows["CB"] = closing.get("CB") or res(None, reason="the closing check did not run")
    rows["CV"] = closing.get("CV") or res(None, reason="the closing views did not run")
    return rows


def boundary(glb: Path, wheelbase_mm: float, work: Path) -> dict:
    decl = work / f"{glb.parent.name}-declaration.json"
    decl.write_text(json.dumps(boundary_declaration.declaration(wheelbase_mm / 1000), indent=1), encoding="utf-8")
    done = subprocess.run([sys.executable, "-I", "-B", str(ROOT / "tools/parametric_boundary_check.py"), str(glb),
                           "--declaration", str(decl)], capture_output=True, text=True)
    result = json.loads(done.stdout)
    return {"exit": done.returncode, "passed": result["passed"], "problems": result.get("problems", []),
            "boundaries": [{k: b.get(k) for k in ("name", "object", "intent", "widest_opening_m", "passed")}
                           for b in result["boundaries"]]}


def closing(name: str, bundle_path: str, output_dir: str, config: dict | None = None) -> dict:
    """Row CB, CB's control, row CV and Blender's import check of the candidate, at one configuration (``config``
    defaults to the configuration record's entry of that name; the result checks pass a revision's own)."""
    import closing_probes
    import closing_views
    from ontokin.parametric import entry
    entry.MEMO.clear()
    started = time.time()
    config = config or C.by_name(name)
    bundle = json.loads(Path(bundle_path).read_text(encoding="utf-8"))
    work = Path(output_dir) / "closing" / name
    work.mkdir(parents=True, exist_ok=False)
    source = bundle["entry"]["source"]
    c282, floors = FLOOR_PART.subn("", source)
    opened, strips = STRIP_PART.subn("", c282)
    variants = {"candidate": source, "c282": c282, "open": opened}
    out = {"configuration": name, "parts_removed": {"floor_closure": floors, "closure_strip": strips}, "deliveries": {}}
    if floors != 2 or strips != 2:
        out["CB"] = out["CV"] = res(None, reason=f"expected two floor closures and two closure strips, found {floors} and {strips}")
        return out
    for role, text in variants.items():
        b = dict(bundle, entry=dict(bundle["entry"], source=text))
        d = closing_probes.deliver(b, work / role)
        out["deliveries"][role] = {k: d.get(k) for k in ("delivered", "revision", "glb_sha256", "error")}
        if not d.get("delivered"):
            out["CB"] = out["CV"] = res(None, reason=f"the {role} source was not delivered")
            return out
    wheelbase = config["wheelbase"]
    cand = boundary(work / "candidate" / "model.glb", wheelbase, work)
    opened_check = boundary(work / "open" / "model.glb", wheelbase, work)
    c282_check = boundary(work / "c282" / "model.glb", wheelbase, work)
    out["CB"] = res(cand["passed"], candidate=cand)
    failing = {b["object"] for b in c282_check["boundaries"] if b["intent"] == "closed" and not b["passed"]}
    out["controls"] = {"CB": res({"car.front_bumper", "car.rear_bumper"} <= failing, repair_removed=c282_check,
                                 failing_ends=sorted(failing), open=opened_check)}
    station = 0.85 + wheelbase / 1000 + 0.85
    (work / "views").mkdir()
    s = closing_views.compared_set(name, {r: work / r / "model.glb" for r in ("candidate", "c282", "open")},
                                   {"front": round(station, 6), "rear": 0.0}, work / "views")
    out["CV"] = {"result": s["result"], "views": {v: {"judged": e["judged"], "result": e["verdict"]["result"],
                                                       "reason": e["verdict"]["reason"]} for v, e in s["views"].items()}}
    out["views_set"] = s
    out["import_check"] = s.get("import_checks", {}).get(f"{name}-candidate")
    out["seconds"] = round(time.time() - started, 1)
    return out


def remeasure_views(state: dict, out: Path) -> None:
    """Measure every closing set's kept images again with the present measure and set CV from it (no new render). The
    raw results always hold the run's own measure, so the views record that the run wrote is kept, once, as
    NEW_DIR/CLOSING-VIEWS-MEASURE-1.json, and each CV keeps the run's verdicts in ``measured_again``."""
    import closing_views
    import line_visibility
    earlier = out / "CLOSING-VIEWS.json"
    n = 1
    if earlier.exists() and not (out / "CLOSING-VIEWS-MEASURE-1.json").exists():
        shutil.copyfile(earlier, out / "CLOSING-VIEWS-MEASURE-1.json")
    for name, cl in state["closings"].items():
        s = cl.get("views_set")
        if not s:
            continue
        before = cl["CV"]
        closing_views.measure_set(s, out / "closing" / name / "views")
        cl["CV"] = {"result": s["result"], "views": {v: {"judged": e["judged"], "result": e["verdict"]["result"],
                                                         "reason": e["verdict"]["reason"]} for v, e in s["views"].items()},
                    "measured_again": {"parameters": line_visibility.PARAMETERS, "earlier_result": before.get("result"),
                                       "earlier_views": before.get("views"),
                                       "earlier_record": f"NEW_DIR/CLOSING-VIEWS-MEASURE-{n}.json (outside Git)"}}


def guard(fn, *args):
    try:
        return fn(*args)
    except Exception as exc:  # noqa: BLE001  (kept and reported, never dropped)
        return {"failed_to_run": f"{type(exc).__name__}: {exc}"[:2000], "trace": traceback.format_exc()[-3000:]}


# -- the sequence -----------------------------------------------------------------------------------------------------
def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--tools", type=Path, required=True, help="a tools/ directory with the pinned node_modules")
    parser.add_argument("--record", type=Path, required=True)
    parser.add_argument("--workers", type=int, default=6)
    parser.add_argument("--renderers", type=int, default=2, help="closing sets rendered at once")
    parser.add_argument("--from-raw", action="store_true",
                        help="write the record again from NEW_DIR/raw.pickle of an earlier run, running nothing")
    parser.add_argument("--measured-at", help="with --from-raw: the code revision at which the earlier run measured")
    parser.add_argument("--remeasure-views", action="store_true",
                        help="with --from-raw: measure every closing set's kept images again with the present measure "
                             "(no new render); the earlier NEW_DIR/CLOSING-VIEWS.json is kept beside it")
    args = parser.parse_args(argv)
    if args.remeasure_views and not args.from_raw:
        parser.error("--remeasure-views needs --from-raw")
    out = args.output_dir.resolve()
    if args.from_raw:
        if not args.measured_at:
            parser.error("--from-raw needs --measured-at")
        import pickle
        with (out / "raw.pickle").open("rb") as handle:
            state = pickle.load(handle)
        if args.remeasure_views:
            remeasure_views(state, out)
        return assemble(state, args, out)
    out.mkdir(parents=True, exist_ok=False)
    began = time.time()
    started_utc = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    work = out / "build"
    start = build_start(work)
    print("start", start["start"], round(time.time() - began, 1), flush=True)
    bundles = out / "bundles"
    bundles.mkdir()
    store = Path(start["store"])
    with concurrent.futures.ProcessPoolExecutor(max_workers=max(1, min(args.workers, 6))) as pool, \
            concurrent.futures.ProcessPoolExecutor(max_workers=max(1, args.renderers)) as renderers:
        partial_f = {}
        for i, part in enumerate(CONSTRUCTION):
            step = start["steps"][part]
            path = bundles / f"build-{i:02d}-{part}.json"
            path.write_text(json.dumps(C.stored_bundle(store, step["revision"]), indent=1) + "\n", encoding="utf-8")
            partial_f[part] = pool.submit(guard, judge_partial, part, i, str(path),
                                          C.built_glb_sha(store, step["revision"]), step["action"], str(out), str(args.tools))
        line_f = pool.submit(build_line, work, start)
        branch_f = {name: pool.submit(C.build_branch, name, work, start) for name in C.BRANCHES}
        line = line_f.result()
        branches = {name: f.result() for name, f in branch_f.items()}
        print("built", round(time.time() - began, 1), flush=True)
        revisions = dict(line["revisions"])
        stores = {name: start["store"] for name in revisions}
        actions_of = {"start": start["actions"]}
        for name in C.LINE:
            actions_of[name] = [a for a in line["actions"] if a["label"] == name]
        for name, b in branches.items():
            revisions[name], stores[name] = b["revision"], b["store"]
            actions_of[name] = b["actions"]
        snap_ids = start["snapshot"]["store"]["objects"]
        start_wheels = {w: snap_ids.get(f"car.{w}", {}).get("element_id") for w in C.WHEELS}
        judge_f, closing_f = {}, {}
        for config in C.CONFIGURATIONS:
            name = config["name"]
            path = bundles / f"{name}.json"
            path.write_text(json.dumps(C.stored_bundle(Path(stores[name]), revisions[name]), indent=1) + "\n", encoding="utf-8")
            judge_f[name] = pool.submit(guard, C.judge_config, name, str(path), C.built_glb_sha(Path(stores[name]), revisions[name]),
                                        start_wheels, str(out / "configurations"), str(args.tools))
            closing_f[name] = renderers.submit(guard, closing, name, str(path), str(out))
        inspected = {name: inspections_at(Path(stores[name]), revisions[name], ("car", *INSPECTED_PARAMETERS),
                                          out / "inspections" / name) for name in revisions}
        partials = {part: f.result() for part, f in partial_f.items()}
        print("construction judged", round(time.time() - began, 1), flush=True)
        judged = {}
        for name, f in judge_f.items():
            judged[name] = f.result()
            print(name, "judged", judged[name].get("seconds"), judged[name].get("failed_to_run", ""), flush=True)
        closings = {}
        for name, f in closing_f.items():
            closings[name] = f.result()
            print(name, "closing", (closings[name].get("CB") or {}).get("result"), (closings[name].get("CV") or {}).get("result"),
                  closings[name].get("failed_to_run", ""), flush=True)
    state = {"began": began, "started_utc": started_utc, "start": start, "line": line, "branches": branches,
             "revisions": revisions, "actions_of": actions_of, "judged": judged, "closings": closings,
             "partials": partials, "inspected": inspected,
             "finished": time.time(), "finished_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
    import pickle
    with (out / "raw.pickle").open("wb") as handle:   # kept, so that the record can be written again (--from-raw)
        pickle.dump(state, handle)
    return assemble(state, args, out)


def assemble(state: dict, args, out: Path) -> int:
    """The record from the run's results: each row of the matrix given its field."""
    began, started_utc, start, line, branches = (state[k] for k in ("began", "started_utc", "start", "line", "branches"))
    revisions, actions_of, judged, closings = (state[k] for k in ("revisions", "actions_of", "judged", "closings"))
    partials, inspected = state["partials"], state["inspected"]
    configurations_out = {}
    for config in C.CONFIGURATIONS:
        name = config["name"]
        r, cl = judged[name], closings[name]
        entry = {"revision": revisions[name], "inspections": res(all(v["result"] == "passed" for v in inspected[name].values()),
                                                                 each=inspected[name])}
        if "failed_to_run" in r:
            entry["rows"] = {row: res(False, reason="the configuration's judging failed to run") for row in ("T1",)}
            entry["failed_to_run"] = r["failed_to_run"]
        else:
            entry["rows"] = config_rows(config, r, actions_of.get(name, []), cl if "failed_to_run" not in cl else {})
            entry["glb_sha256"] = r["delivery"]["glb_sha256"]
            # the closing checks name a digest "sha256:<hex>", the configuration's delivery the bare hex
            entry["closing_candidate_is_the_judged_glb"] = (
                bare(cl.get("deliveries", {}).get("candidate", {}).get("glb_sha256")) == bare(r["delivery"]["glb_sha256"]))
            if not entry["closing_candidate_is_the_judged_glb"]:
                for row in ("CB", "CV", "T7", "T10"):
                    entry["rows"][row] = res(None, reason="the closing checks' candidate is not the judged GLB")
        entry["controls"] = {"CB": (cl.get("controls") or {}).get("CB") or res(None, reason="CB's control did not run")}
        if "failed_to_run" in cl:
            entry["closing_failed_to_run"] = cl["failed_to_run"]
        entry["closing"] = {k: cl.get(k) for k in ("parts_removed", "deliveries", "seconds")}
        configurations_out[name] = entry
    construction = {}
    for part in CONSTRUCTION:
        p = partials[part]
        if "failed_to_run" in p:
            construction[part] = {"rows": {}, "failed_to_run": p["failed_to_run"]}
        else:
            construction[part] = p
    refusals = line["refusals"]
    exercises = {key: {"revision": revisions[("ex4" if n == 4 else "ex5" if n == 5 else f"ex{n}")],
                       "rows": {"PR": res(line["preservation"][f"exercise {n}"]["passed"],
                                          summary=line["preservation"][f"exercise {n}"]["summary"],
                                          not_as_declared=sorted(o for o, v in line["preservation"][f"exercise {n}"]["objects"].items()
                                                                 if not v["matches"]))}}
                 for key, n in EXERCISE_KEYS.items()}
    inv, stale = refusals["ex4 invalid"], refusals["ex5 stale"]
    exercises["ex4-invalid"] = {"refusal": inv, "refused_unchanged": res(
        inv["outcome"] == "refused" and inv["accepted_unchanged"] and inv["source_unchanged"] and inv["glb_unchanged"])}
    exercises["ex5-stale"] = {"refusal": stale, "refused_unchanged": res(
        stale["reason"] == "stale_revision" and stale["names_current"] and stale["accepted_unchanged"]
        and stale["source_unchanged"] and stale["glb_unchanged"])}
    all_actions = start["actions"] + line["actions"] + [a for b in branches.values() for a in b["actions"]]
    revision_limits = ([p["rows"]["RS"]["within_limits"] for p in construction.values() if "RS" in p.get("rows", {})]
                       + [c["rows"]["RS"]["within_limits"] for c in configurations_out.values() if "RS" in c["rows"]])
    resources = res(all(a["within_ceiling"] and a["result_within_bound"] for a in all_actions) and bool(revision_limits)
                    and all(revision_limits),
                    actions=len(all_actions), largest_request_operations=max(a["largest_request_operations"] for a in all_actions),
                    largest_request_elapsed_ms=max(a["largest_request_elapsed_ms"] for a in all_actions),
                    largest_result_bytes=max(a["result_bytes"] for a in all_actions),
                    over=[{k: a[k] for k in ("label", "operation", "largest_request_operations", "largest_request_elapsed_ms",
                                             "result_bytes")} for a in all_actions
                          if not (a["within_ceiling"] and a["result_within_bound"])][:10],
                    revisions_within_limits=len([v for v in revision_limits if v]), revisions=len(revision_limits))
    complete = res(all("failed_to_run" not in judged[c["name"]] and "failed_to_run" not in closings[c["name"]]
                       for c in C.CONFIGURATIONS) and all("failed_to_run" not in p for p in partials.values()),
                   configurations=[c["name"] for c in C.CONFIGURATIONS], construction=list(CONSTRUCTION))
    head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    dirty = subprocess.run(["git", "status", "--porcelain", "--", "ontokin", "tools", "examples/authoring/closed-exterior",
                            "docs/engineering/stage3-geometry-repair-c283/checks"], cwd=ROOT, capture_output=True,
                           text=True).stdout.strip()
    record = {"schema": SCHEMA, "task": ["TASK-019", "TASK-020"], "code_revision": head, "tree_clean": dirty == "",
              "started_utc": started_utc, "finished_utc": state["finished_utc"], "record_written_again_from_raw": bool(args.from_raw),
              "measured_at_code_revision": args.measured_at if args.from_raw else head,
              "views_measured_again_at_code_revision": head if getattr(args, "remeasure_views", False) else None,
              "raw_results_sha256": (C.sha((out / "raw.pickle").read_bytes()) if (out / "raw.pickle").exists() else None),
              "command": "TMPDIR=... .venv/bin/python -B docs/engineering/stage3-geometry-repair-c283/checks/readiness_sequence.py "
                         "--output-dir NEW_DIR --tools TOOLS --record docs/engineering/stage3-geometry-repair-c283/evidence/"
                         "READINESS-SEQUENCE.json",
              "scripted_client": "AuthoringInterface in process with C279's counting harness; no model session",
              "starting_source_sha256": C.sha(exterior_source.bundle(exterior_source.starting())[0].encode("utf-8")),
              "ceiling": C.CEILING, "result_bound_bytes": C.MAX_RESULT_BYTES,
              "revisions": {"created": start["created"], "start": start["start"],
                            "construction": {p: start["steps"][p]["revision"] for p in CONSTRUCTION}, **revisions},
              "construction": construction, "inspections": start["inspections"], "exercises": exercises,
              "configurations": configurations_out, "resources": resources, "complete": complete,
              "build_actions": {"start": start["actions"], "line": line["actions"],
                                "branches": {k: v["actions"] for k, v in branches.items()}},
              "wall_seconds": round(state["finished"] - began, 1)}
    views = {name: cl["views_set"] for name, cl in closings.items() if cl.get("views_set")}
    (out / "CLOSING-VIEWS.json").write_text(json.dumps({"sets": views}, indent=1, default=str) + "\n", encoding="utf-8")
    record["closing_views_record"] = {"location": "NEW_DIR/CLOSING-VIEWS.json (outside Git)",
                                      "sha256": C.sha((out / "CLOSING-VIEWS.json").read_bytes())}
    text = scrub(json.dumps(record, indent=1, default=str) + "\n", out, ROOT, args.tools.resolve(), ROOT.parent.parent,
                 Path.home())
    if "/Users/" in text or "/Volumes/" in text or "/private/" in text:
        (out / "READINESS-SEQUENCE.unscrubbed.json").write_text(text, encoding="utf-8")
        raise SystemExit("a machine path would be recorded: see NEW_DIR/READINESS-SEQUENCE.unscrubbed.json")
    args.record.write_text(text, encoding="utf-8")
    import coverage
    evaluation = coverage.evaluate(json.loads(coverage.MATRIX.read_text(encoding="utf-8")), "readiness", args.record.parent)
    print(json.dumps({"counts": evaluation["counts"], "result": evaluation["result"]}))
    print("wall seconds", record["wall_seconds"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
