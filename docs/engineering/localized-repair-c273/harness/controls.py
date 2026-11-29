"""C273 end-to-end controls through the Blender route (TASK-025, REQ-017).

Each fault control presents one fault on actual bytes to the workflow's own checks, the case
judgment of contract 4.1, and must be rejected with its reason; each also judges its clean twin,
the same construction without the fault, which must be accepted. Positive controls show that
independently correct states are accepted. Every control is an **evaluator control**: none is a
case outcome, a model attempt or a fixture of the frozen corpus.

Record-level controls alter a copy of a case's actual accepted-state record, keeping every other
byte binding consistent so that only the named fault is present. Build-level controls run real
candidates through the shared harness and the route's own build. The GLB edits come from the
Director's own ``glb_edit``, not from the checking worker's code. Standard library only; this
module computes no expected value.
"""
from __future__ import annotations

import copy
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import client  # noqa: E402
import glb_bytes as glb_edit  # noqa: E402  (named apart from checks/glb_edit.py, which the checks import)
import rebuild as rebuild_procedure  # noqa: E402
import staging  # noqa: E402

SELECTED_BLADE = ["keyed-rack", "demo", "first", "fingers", "middle", "blade"]
# The intended reasons of E15 to E17, as the checks name them: the node-set rows of contract 3.4
# (review 1, M1) and C255's own identity-set fault.
EXTRA_NODE_EXPECT = [("NODE_COUNT", None), ("NODE_UNKEYED", None)]
EXTRA_ROOT_EXPECT = EXTRA_NODE_EXPECT + [("SCENE_ROOTS", None)]
OMITTED_NODE_EXPECT = [("IDENTITY_SET", "objects")]  # C255's own identity-set fault


def _verdict(judge, authority, manifest, manifest_raw, case_id, dependency) -> dict:
    """The case judgment's verdict; the first 12 faults are kept for the record, all for the expectation."""
    result = judge.judge_case(authority, manifest, manifest_raw, case_id, dependency)
    faults = result.get("faults", [])
    return {"pass": bool(result.get("pass")), "faults": faults[:12], "faultCount": len(faults), "_all": faults}


def _public(verdict: dict | None) -> dict | None:
    return None if verdict is None else {k: v for k, v in verdict.items() if k != "_all"}


def _found(faults: list[dict], code: str, detail: str | None) -> bool:
    return any(f.get("code") == code and (detail is None or detail in str(f.get("detail", ""))) for f in faults)


def _with_artifact(authority: dict, glb: bytes, where=("candidate", "retained", "rebuild")) -> dict:
    """A copy whose named states carry ``glb`` as their assembly.glb."""
    altered = copy.deepcopy(authority)
    for state in where:
        altered[state]["artifacts"] = {"assembly.glb": glb}
    return altered


def control(cid: str, kind: str, fault: str, faulty: dict | None, clean: dict, positive: bool = False,
            expect: list[tuple[str, str | None]] | None = None) -> dict:
    """One control row. A positive must pass. A fault must be rejected for its intended reason, which
    ``expect`` names as fault codes, each with an optional detail fragment, all to be found among the
    judgment's faults; its clean twin must be accepted."""
    if positive:
        return {"id": cid, "kind": kind, "fault": fault, "label": "evaluator control (positive)",
                "clean": _public(clean), "passed": clean["pass"]}
    if not expect:
        raise ValueError(f"{cid}: a fault control names its intended reason")
    found = [_found(faulty["_all"], code, detail) for code, detail in expect] if faulty is not None else [False]
    return {"id": cid, "kind": kind, "fault": fault, "label": "evaluator control",
            "expected": [{"code": code, "detail": detail} for code, detail in expect], "expectedFound": all(found),
            "faulty": _public(faulty), "clean": _public(clean),
            "passed": (faulty is not None and not faulty["pass"]) and all(found) and clean["pass"]}


def record_controls(judge, materials: dict, manifest: dict, manifest_raw: bytes, dependency: dict) -> list[dict]:
    """Faults in records and artifacts of the actual V1, V2 and N1 runs."""
    v = lambda a, case: _verdict(judge, a, manifest, manifest_raw, case, dependency)  # noqa: E731
    v1, n1 = materials["V1"]["authority"], materials["N1"]["authority"]
    v1_clean = v(v1, "V1")
    rows = []
    glb = v1["retained"]["artifacts"]["assembly.glb"]

    moved = glb_edit.set_output(glb, SELECTED_BLADE, "translation", 0.5, lambda xyz: [xyz[0] + 0.01, xyz[1], xyz[2]])
    rows.append(control("E04", "incorrect motion", "one stored translation sample of the selected blade at 0.5 s moved by 0.01 m; the records carry the altered GLB consistently",
                        v(_with_artifact(v1, moved), "V1"), v1_clean, expect=[("TOLERANCE", "pose position")]))

    stale_source = copy.deepcopy(v1)
    stale_source["retained"]["sourceFiles"] = dict(v1["start"]["sourceFiles"])
    stale_source["retained"]["sourceRevision"] = v1["start"]["sourceRevision"]
    rows.append(control("E05a", "stale provenance", "the starting source named with the accepted new artifact",
                        v(stale_source, "V1"), v1_clean, expect=[("SEMANTIC", "origin/programRevision")]))

    stale_artifact = _with_artifact(v1, v1["start"]["artifacts"]["assembly.glb"], where=("retained",))
    rows.append(control("E05b", "stale provenance", "the starting GLB named with the accepted new source",
                        v(stale_artifact, "V1"), v1_clean, expect=[("REBUILD_BYTES", None)]))

    asserted = copy.deepcopy(v1)
    asserted["retained"] = copy.deepcopy(v1["start"])
    rows.append(control("E05c", "self-asserted acceptance", "the decision says accepted while the accepted state is still the start",
                        v(asserted, "V1"), v1_clean, expect=[("SEMANTIC", "decision accepted revision")]))

    promoted = copy.deepcopy(n1)
    promoted["decision"]["status"] = "accepted"
    promoted["decision"]["diagnostic"] = None
    promoted["retained"] = {"acceptedRevision": "N1-accepted-0002", "sourceRevision": staging.source_revision(n1["candidate"]["sourceFiles"]),
                            "sourceFiles": dict(n1["candidate"]["sourceFiles"]), "artifacts": dict(n1["start"]["artifacts"])}
    promoted["decision"]["acceptedRevision"] = "N1-accepted-0002"
    promoted["decision"]["invalidEverAccepted"] = True
    rows.append(control("E06", "accepted invalid candidate", "N1's 0.75 kg candidate recorded as accepted and retained",
                        v(promoted, "N1"), v(n1, "N1"), expect=[("SEMANTIC", "invalid candidate promotion")]))

    missing = copy.deepcopy(v1)
    missing["retained"]["artifacts"] = {}
    missing["candidate"]["artifacts"] = {}
    rows.append(control("E07", "missing output", "no GLB delivered for V1", v(missing, "V1"), v1_clean,
                        expect=[("MISSING_DELIVERY", None)]))

    rebuilt = v1["rebuild"]["artifacts"]["assembly.glb"]
    differing = glb_edit.set_output(rebuilt, SELECTED_BLADE, "translation", 1.5, lambda xyz: [xyz[0], xyz[1] + 0.002, xyz[2]])
    inconsistent = _with_artifact(v1, differing, where=("rebuild",))
    rows.append(control("E08a", "inconsistent rebuild", "the rebuilt GLB differs from the delivered one in one stored sample",
                        v(inconsistent, "V1"), v1_clean, expect=[("REBUILD_BYTES", None)]))

    def regraft(doc):
        """second.fingers["top"], with its blade, moved from the second rack to the first."""
        top = glb_edit.node_index(doc, ["keyed-rack", "demo", "second", "fingers", "top"])
        first = glb_edit.node_index(doc, ["keyed-rack", "demo", "first"])
        second = glb_edit.node_index(doc, ["keyed-rack", "demo", "second"])
        doc["nodes"][second]["children"].remove(top)
        doc["nodes"][first]["children"].append(top)
        return doc
    rows.append(control("E10", "changed ownership", "second.fingers[\"top\"] with its blade moved under the first rack in the GLB hierarchy; the records carry the altered GLB consistently",
                        v(_with_artifact(v1, glb_edit.edit_json(glb, regraft)), "V1"), v1_clean, expect=[("SEMANTIC", "objects/owner")]))

    def record_edit(key, change):
        def edit(doc):
            change(doc["nodes"][glb_edit.node_index(doc, key)]["extras"]["assembly"])
            return doc
        return edit
    lower = ["keyed-rack", "demo", "first", "fingers", "lower"]
    upper = ["keyed-rack", "demo", "first", "fingers", "upper"]
    rows.append(control("E11", "changed hinge relation", "the hinge of first.fingers[\"lower\"] declared about Blender's +Z instead of −Y, the geometry and motion unchanged",
                        v(_with_artifact(v1, glb_edit.edit_json(glb, record_edit(lower, lambda r: r["hinge"].update(axis=[0.0, 0.0, 1.0])))), "V1"), v1_clean,
                        expect=[("SEMANTIC", "hinges/axis")]))
    rows.append(control("E12", "changed follow", "the follow of first.fingers[\"upper\"] declared with the offset 0.7 m instead of 0.6 m, the geometry and motion unchanged",
                        v(_with_artifact(v1, glb_edit.edit_json(glb, record_edit(upper, lambda r: r["follow"].update(offset_m=[0.0, 0.0, 0.7])))), "V1"), v1_clean,
                        expect=[("SEMANTIC", "follows/offsetPosition_m")]))
    rows.append(control("E13", "correct value, wrong unit", "the selected blade's length parameter declared in cm instead of m, its value unchanged",
                        v(_with_artifact(v1, glb_edit.edit_json(glb, record_edit(SELECTED_BLADE, lambda r: r["parameters"]["length"].update(unit="cm")))), "V1"), v1_clean,
                        expect=[("SEMANTIC", "length/unit")]))
    n1_glb = n1["retained"]["artifacts"]["assembly.glb"]
    altered = glb_edit.set_output(n1_glb, ["keyed-rack", "demo", "first"], "translation", 1.5, lambda xyz: [xyz[0], xyz[1], xyz[2] + 0.0001])
    rejected_altered = copy.deepcopy(n1)
    rejected_altered["retained"]["artifacts"] = {"assembly.glb": altered}
    rejected_altered["rebuild"]["artifacts"] = {"assembly.glb": altered}
    rows.append(control("E14", "rejected candidate that altered retained bytes", "after N1's refusal the retained GLB differs from the start's in one stored sample (0.1 mm)",
                        v(rejected_altered, "N1"), v(n1, "N1"), expect=[("RETAINED_STATE", None)]))

    second = ["keyed-rack", "demo", "second"]
    second_top_blade = ["keyed-rack", "demo", "second", "fingers", "top", "blade"]

    def add_stray(parent):
        """A 19th node: a copy of a blade's mesh and transform, with no extras, under ``parent`` or as a root."""
        def edit(doc):
            nodes = doc["nodes"]
            extra = {k: copy.deepcopy(val) for k, val in nodes[glb_edit.node_index(doc, second_top_blade)].items()
                     if k not in ("extras", "children")}
            extra["name"] = "stray"
            nodes.append(extra)
            if parent is None:
                doc["scenes"][doc.get("scene", 0)]["nodes"].append(len(nodes) - 1)
            else:
                nodes[glb_edit.node_index(doc, parent)].setdefault("children", []).append(len(nodes) - 1)
            return doc
        return edit

    def remove_leaf(key):
        """One leaf node deleted, with every node index re-mapped and its animation channels dropped."""
        def edit(doc):
            gone = glb_edit.node_index(doc, key)
            if doc["nodes"][gone].get("children"):
                raise ValueError("only a leaf node is removed")
            del doc["nodes"][gone]
            remap = lambda i: i - 1 if i > gone else i  # noqa: E731
            for node in doc["nodes"]:
                if "children" in node:
                    node["children"] = [remap(c) for c in node["children"] if c != gone]
            for scene in doc["scenes"]:
                scene["nodes"] = [remap(c) for c in scene["nodes"] if c != gone]
            for animation in doc.get("animations", []):
                animation["channels"] = [c for c in animation["channels"] if c["target"].get("node") != gone]
                for c in animation["channels"]:
                    if "node" in c["target"]:
                        c["target"]["node"] = remap(c["target"]["node"])
            return doc
        return edit
    rows.append(control("E15", "extra object", "a 19th node with a blade's mesh and no extras added under the second rack; the records carry the altered GLB consistently",
                        v(_with_artifact(v1, glb_edit.edit_json(glb, add_stray(second))), "V1"), v1_clean, expect=EXTRA_NODE_EXPECT))
    rows.append(control("E16", "extra object", "the same 19th node added as a third root of the scene; the records carry the altered GLB consistently",
                        v(_with_artifact(v1, glb_edit.edit_json(glb, add_stray(None))), "V1"), v1_clean, expect=EXTRA_ROOT_EXPECT))
    rows.append(control("E17", "omitted object", "the second rack's top blade deleted from the GLB, every node index re-mapped; the records carry the altered GLB consistently",
                        v(_with_artifact(v1, glb_edit.edit_json(glb, remove_leaf(second_top_blade))), "V1"), v1_clean, expect=OMITTED_NODE_EXPECT))

    negated = glb_edit.map_outputs(glb, SELECTED_BLADE, "rotation", lambda q: [-c for c in q])
    rows.append(control("P03", "positive: quaternion sign", "every stored rotation keyframe of the selected blade alone negated in the GLB bytes; judged end to end",
                        None, v(_with_artifact(v1, negated), "V1"), positive=True))
    rows.append(control("P01", "positive: 0.75 m state", "V1's independently correct accepted 0.75 m state", None, v1_clean, positive=True))
    rows.append(control("P02", "positive: 0.65 m state", "V2's independently correct accepted 0.65 m state", None,
                        v(materials["V2"]["authority"], "V2"), positive=True))
    rows.append(control("P04", "positive: legitimate provenance change", "after the valid edit the accepted revision, the source revision and the artifact hash all changed with their bytes",
                        None, {"pass": v1_clean["pass"] and v1["retained"]["acceptedRevision"] != v1["start"]["acceptedRevision"]
                               and v1["retained"]["sourceRevision"] != v1["start"]["sourceRevision"]
                               and v1["retained"]["artifacts"] != v1["start"]["artifacts"], "faults": v1_clean["faults"]},
                        positive=True))
    return rows


def undeclared_rebuild_control(judge, materials: dict, manifest: dict, manifest_raw: bytes, dependency: dict,
                               route, work: Path) -> dict:
    """E08b: a real rebuild in a workspace that also holds an undeclared file."""
    v1 = materials["V1"]["authority"]
    record = rebuild_procedure.rebuild(v1["retained"]["sourceFiles"], v1["retained"]["artifacts"], route, work / "E08b",
                                       v1["rebuild"]["contractVersion"], extra_inputs={"extra.py": b"# an undeclared input\n"})
    faulty = copy.deepcopy(v1)
    faulty["rebuild"] = rebuild_procedure.authority_part(record, v1["retained"]["sourceFiles"])
    return control("E08b", "rebuild with an undeclared input", "a real rebuild in a workspace that also held extra.py",
                   _verdict(judge, faulty, manifest, manifest_raw, "V1", dependency),
                   _verdict(judge, v1, manifest, manifest_raw, "V1", dependency), expect=[("REBUILD_PLACED", None)])


def _replace(path: str, old: bytes, new: bytes):
    """An edit of one closure file that replaces the first occurrence of ``old``, which must exist."""
    def edit(closure: dict) -> dict:
        if old not in closure[path]:
            raise ValueError(f"{path} does not hold {old!r}")
        closure[path] = closure[path].replace(old, new, 1)
        return closure
    return edit


def _chain(*edits):
    def edit(closure: dict) -> dict:
        for one in edits:
            closure = one(closure)
        return closure
    return edit


BUILD_EXPECT = {"E01": [("SOURCE_LOCALITY", None)], "E02": [("SOURCE_LOCALITY", None)], "E03a": [("SOURCE_LOCALITY", None)],
                "E03b": [("DEFINITIONS", None)], "E09": [("N1_ROUTE_REJECTION", None)]}
MIDDLE_065 = b'"middle": {"length": (0.65, "m")},'
MIDDLE_075 = b'"middle": {"length": (0.75, "m")},'


def build_controls(judge, route_dir: Path, route, out: Path, tools: dict, manifest: dict, manifest_raw: bytes,
                   dependency: dict, clean: dict) -> list[dict]:
    """Real candidates through the shared harness and the route's own build, judged as their case.

    ``clean`` holds the verdicts of the actual V1 and N1 runs, the clean twins.
    """
    v1_edit = _replace("assembly.py", MIDDLE_065, MIDDLE_075)
    variants = {
        "E01": ("wrong-part edit", "V1", "0.75 m given to first.fingers[\"upper\"] instead of first.fingers[\"middle\"]",
                None, _replace("assembly.py", MIDDLE_065, MIDDLE_065 + b'\n            "upper": {"length": (0.75, "m")},')),
        "E02": ("changed sibling", "V1", "the V1 edit together with the second rack's top mount moved from 1.2 m to 1.3 m",
                None, _chain(v1_edit, _replace("assembly.py", b'"top": ((0.0, 0.0, 1.2), "m"),', b'"top": ((0.0, 0.0, 1.3), "m"),'))),
        "E03a": ("changed shared default", "V1", "the V1 edit together with the first rack's finger_length default changed from 0.6 m to 0.65 m",
                 None, _chain(v1_edit, _replace("assembly.py", b'"finger_length": (0.6, "m"),', b'"finger_length": (0.65, "m"),'))),
        "E03b": ("changed shared definition", "V1", "the V1 edit together with the blade definition's section changed from 0.08 m to 0.09 m",
                 None, _chain(v1_edit, _replace("route/definitions.py", b"section = 0.08", b"section = 0.09"))),
        "E09": ("route's unit check out of play", "N1", "N1 with route/unit_check.py made inert in the start and the candidate, so that only the build's later code and the harness stand between the candidate and acceptance",
                _replace("route/unit_check.py", b"    for path, quantity in lengths(entry):", b"    return None  # C273 control E09: the check is out of play\n    for path, quantity in lengths(entry):"),
                None),
    }
    rows = []
    for cid, (kind, case_id, fault, start_edit, edit) in variants.items():
        ran = client.run_case(case_id, route_dir, route, out / cid, tools, attempt_id=f"c273-control-{cid}",
                              start_edit=start_edit, edit=edit)
        verdict = _verdict(judge, ran["authority"], manifest, manifest_raw, case_id, dependency)
        row = control(cid, kind, fault, verdict, clean[case_id], expect=BUILD_EXPECT[cid])
        row["harnessDecision"] = {"status": ran["authority"]["decision"]["status"],
                                  "routeBuild": ran["authority"]["decision"]["routeBuild"],
                                  "mechanism": (ran["authority"]["decision"]["diagnostic"] or {}).get("mechanism")}
        if cid == "E09":
            row["routeCredited"] = row["harnessDecision"]["mechanism"] == "script_unit_validator"
            row["passed"] = row["passed"] and not row["routeCredited"]
        rows.append(row)
    return rows


def write(rows: list[dict], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(rows, indent=1, default=str) + "\n", encoding="utf-8")
