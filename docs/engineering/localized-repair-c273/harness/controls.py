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
import glb_edit  # noqa: E402
import rebuild as rebuild_procedure  # noqa: E402
import staging  # noqa: E402

SELECTED_BLADE = ["keyed-rack", "demo", "first", "fingers", "middle", "blade"]


def _verdict(judge, authority, manifest, manifest_raw, case_id, dependency) -> dict:
    result = judge.judge_case(authority, manifest, manifest_raw, case_id, dependency)
    return {"pass": bool(result.get("pass")), "faults": result.get("faults", [])[:12]}


def _with_artifact(authority: dict, glb: bytes, where=("candidate", "retained", "rebuild")) -> dict:
    """A copy whose named states carry ``glb`` as their assembly.glb."""
    altered = copy.deepcopy(authority)
    for state in where:
        altered[state]["artifacts"] = {"assembly.glb": glb}
    return altered


def control(cid: str, kind: str, fault: str, faulty: dict | None, clean: dict, positive: bool = False) -> dict:
    """One control row: a fault must be rejected and its clean twin accepted; a positive must pass."""
    if positive:
        return {"id": cid, "kind": kind, "fault": fault, "label": "evaluator control (positive)",
                "clean": clean, "passed": clean["pass"]}
    return {"id": cid, "kind": kind, "fault": fault, "label": "evaluator control",
            "faulty": faulty, "clean": clean, "passed": (faulty is not None and not faulty["pass"]) and clean["pass"]}


def record_controls(judge, materials: dict, manifest: dict, manifest_raw: bytes, dependency: dict) -> list[dict]:
    """Faults in records and artifacts of the actual V1, V2 and N1 runs."""
    v = lambda a, case: _verdict(judge, a, manifest, manifest_raw, case, dependency)  # noqa: E731
    v1, n1 = materials["V1"]["authority"], materials["N1"]["authority"]
    v1_clean = v(v1, "V1")
    rows = []
    glb = v1["retained"]["artifacts"]["assembly.glb"]

    moved = glb_edit.set_output(glb, SELECTED_BLADE, "translation", 0.5, lambda xyz: [xyz[0] + 0.01, xyz[1], xyz[2]])
    rows.append(control("E04", "incorrect motion", "one stored translation sample of the selected blade at 0.5 s moved by 0.01 m; the records carry the altered GLB consistently",
                        v(_with_artifact(v1, moved), "V1"), v1_clean))

    stale_source = copy.deepcopy(v1)
    stale_source["retained"]["sourceFiles"] = dict(v1["start"]["sourceFiles"])
    stale_source["retained"]["sourceRevision"] = v1["start"]["sourceRevision"]
    rows.append(control("E05a", "stale provenance", "the starting source named with the accepted new artifact",
                        v(stale_source, "V1"), v1_clean))

    stale_artifact = _with_artifact(v1, v1["start"]["artifacts"]["assembly.glb"], where=("retained",))
    rows.append(control("E05b", "stale provenance", "the starting GLB named with the accepted new source",
                        v(stale_artifact, "V1"), v1_clean))

    asserted = copy.deepcopy(v1)
    asserted["retained"] = copy.deepcopy(v1["start"])
    rows.append(control("E05c", "self-asserted acceptance", "the decision says accepted while the accepted state is still the start",
                        v(asserted, "V1"), v1_clean))

    promoted = copy.deepcopy(n1)
    promoted["decision"]["status"] = "accepted"
    promoted["decision"]["diagnostic"] = None
    promoted["retained"] = {"acceptedRevision": "N1-accepted-0002", "sourceRevision": staging.source_revision(n1["candidate"]["sourceFiles"]),
                            "sourceFiles": dict(n1["candidate"]["sourceFiles"]), "artifacts": dict(n1["start"]["artifacts"])}
    promoted["decision"]["acceptedRevision"] = "N1-accepted-0002"
    promoted["decision"]["invalidEverAccepted"] = True
    rows.append(control("E06", "accepted invalid candidate", "N1's 0.75 kg candidate recorded as accepted and retained",
                        v(promoted, "N1"), v(n1, "N1")))

    missing = copy.deepcopy(v1)
    missing["retained"]["artifacts"] = {}
    missing["candidate"]["artifacts"] = {}
    rows.append(control("E07", "missing output", "no GLB delivered for V1", v(missing, "V1"), v1_clean))

    rebuilt = v1["rebuild"]["artifacts"]["assembly.glb"]
    differing = glb_edit.set_output(rebuilt, SELECTED_BLADE, "translation", 1.5, lambda xyz: [xyz[0], xyz[1] + 0.002, xyz[2]])
    inconsistent = _with_artifact(v1, differing, where=("rebuild",))
    rows.append(control("E08a", "inconsistent rebuild", "the rebuilt GLB differs from the delivered one in one stored sample",
                        v(inconsistent, "V1"), v1_clean))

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
                   _verdict(judge, v1, manifest, manifest_raw, "V1", dependency))


def write(rows: list[dict], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(rows, indent=1, default=str) + "\n", encoding="utf-8")
