"""The readiness inspections and the scripted cases of the interface additions (C282, TASK-021 part and TASK-022).

    .venv/bin/python -B docs/engineering/stage3-static-exterior-c282/checks/interface_cases.py \
        --work ../OntoKin-local/c282/interface-cases/run-REV \
        --inspections docs/engineering/stage3-static-exterior-c282/evidence/READINESS-INSPECTIONS.json \
        --cases docs/engineering/stage3-static-exterior-c282/evidence/INTERFACE-CASES.json

A scripted client through the concise interface in process (``AuthoringInterface``, the production code that the
adapter serves) with the pinned Blender as its previewer. It is no model session and is never counted.

**The exterior.** From ``examples/authoring/static-exterior``, the 14 ``instantiate`` actions of
``exterior_source.instantiate_plan()`` build the complete exterior. Then, on one line of revisions:

1. the comparable pair (REQ-011): the overall height 1,450 → 1,500 mm, then ``preview`` with ``compare_with`` the
   revision before; the pair must share one camera (equal ``camera_sha256``) and one scale (equal frame width and
   height in every view), and each half says per view whether the object lies inside the frame;
2. the replacement (REQ-016): ``replace`` of ``wheel_front_left`` by ``WheelSetDished`` under its own name first,
   which must be refused with nothing changed, then under ``wheel_front_left_dished``, which must be accepted with
   every bound value carried; the GLB and sidecar of that revision are kept for rows T3 and B2;
3. the inspections (REQ-012): for each of the 14 named parts as they stand after the replacement, ``inspect`` with ``identity`` and ``parameters`` must
   return the part's own element identity and each parameter that the plan binds, with its source; then an edit of
   one of its authored parameters (its ``offset``, raised by 1 mm) must be accepted and read back.

**The enclosure.** From ``examples/authoring/instrument-enclosure``, the four ``instantiate`` actions of
``enclosure_source.CONSTRUCTION``; ``inspect`` with ``parameters`` on each part; the width 240 → 300 mm with the
comparable pair; ``replace`` of ``knob_upper`` refused under its own name, then accepted as ``knob_upper_pointer``.

Writes the two records; the work directory (stores, GLBs, images) stays outside the checkout.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import platform
from pathlib import Path
import shutil
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
for path in (str(ROOT), str(HERE)):
    if path not in sys.path:
        sys.path.insert(0, path)
import enclosure_source  # noqa: E402
import exterior_source  # noqa: E402
import interface_freeze  # noqa: E402

EXTERIOR = ROOT / "examples/authoring/static-exterior/bundle.json"
ENCLOSURE = ROOT / "examples/authoring/instrument-enclosure/bundle.json"


def pinned_blender() -> Path:
    base = ROOT.parent.parent if ROOT.parent.name == "OntoKin-worktrees" else ROOT.parent
    return base / "OntoKin-local/tools/blender-5.2.5-macos-arm64/Blender.app/Contents/MacOS/Blender"


def sha(data: bytes) -> str:
    return "sha256:" + hashlib.sha256(data).hexdigest()


class Client:
    """One project through the interface, recording every call's operation, outcome, size and duration."""

    def __init__(self, work: Path, project: str, bundle: Path, blender: Path):
        from ontokin.authoring.interface import AuthoringInterface
        from ontokin.authoring.preview import Previewer
        self.ui = AuthoringInterface.create_project(work / "store", project, json.loads(bundle.read_text(encoding="utf-8")),
                                                    outputs=work / "out", call_timeout=900, previewer=Previewer(blender))
        self.calls, self.n = [], 0

    def call(self, operation: str, args: dict, label: str) -> dict:
        self.n += 1
        if operation in ("edit", "instantiate", "replace"):
            args = {"request_id": f"case-{self.n}", "expected_revision": self.ui.accepted(), **args}
        start = time.monotonic()
        result = self.ui.call(operation, args)
        self.calls.append({"n": self.n, "label": label, "operation": operation,
                           "outcome": result.get("outcome") or ("error" if "error" in result else "ok"),
                           "error_code": (result.get("error") or {}).get("code"),
                           "diagnostic_codes": [d.get("code") for d in (result.get("diagnostics") or {}).get("items", [])],
                           "result_bytes": len(json.dumps(result, separators=(",", ":")).encode()),
                           "seconds": round(time.monotonic() - start, 2), "accepted_after": self.ui.accepted()})
        return result

    def close(self):
        self.ui.close()


def pair_case(client: Client, before: str, label: str) -> dict:
    result = client.call("preview", {"compare_with": before}, label)
    if "error" in result:
        return {"passed": False, "error": result["error"]}
    pair = result["pair"]
    report = pair["frame_report"]
    scale_equal = all((b["frame_width_m"], b["frame_height_m"]) == (a["frame_width_m"], a["frame_height_m"])
                      and b["view"] == a["view"] for b, a in zip(report["before"], report["after"]))
    return {"before": pair["before"]["revision"], "after": pair["after"]["revision"],
            "same_camera": pair["same_camera"], "camera_sha256": pair["camera_sha256"],
            "same_scale_in_every_view": scale_equal, "frame_report": report,
            "images": {role: {"compact_sha256": pair[role]["image"]["sha256"], "large_sha256": pair[role]["large"]["sha256"]}
                       for role in ("before", "after")},
            "passed": pair["same_camera"] and scale_equal and len(report["before"]) == len(report["after"]) == 4}


def replace_case(client: Client, part: str, component: str, new_name: str, assembly: str) -> dict:
    accepted = client.ui.accepted()
    refused = client.call("replace", {"assembly": assembly, "part": part, "component": component, "name": part,
                                      "set": []}, f"replace {part} under its own name")
    unchanged = client.ui.accepted() == accepted
    refused_ok = (refused.get("outcome") == "refused" or "error" in refused) and unchanged
    retry = client.call("replace", {"assembly": assembly, "part": part, "component": component, "name": new_name,
                                    "set": []}, f"replace {part} as {new_name}")
    retry_ok = retry.get("outcome") == "accepted"
    return {"part": part, "component": component, "new_name": new_name,
            "refusal": {"outcome": refused.get("outcome"), "diagnostics": [
                {k: d.get(k) for k in ("code", "message")} for d in (refused.get("diagnostics") or {}).get("items", [])][:2],
                "error": refused.get("error"), "accepted_unchanged": unchanged},
            "retry": {"outcome": retry.get("outcome"), "accepted_revision": retry.get("accepted_revision"),
                      "replacement": retry.get("replacement")},
            "passed": refused_ok and retry_ok}


def deliver(client: Client, revision: str, keep: Path) -> dict:
    keep.mkdir(parents=True, exist_ok=True)
    out = {"revision": revision}
    for kind, name in (("glb", "exterior.glb"), ("semantic", "exterior.semantic.json")):
        handle = client.call("artifact", {"kind": kind, "revision": revision}, f"artifact {kind}")["handle"]
        shutil.copyfile(handle["path"], keep / name)
        out[kind] = {"sha256": handle["sha256"], "bytes": (keep / name).stat().st_size, "kept_as": name}
    return out


def inspections(client: Client, plan: list) -> list:
    rows = []
    for action in plan:
        name = action["name"]
        path = f"{action['assembly']}.{name}"
        got = client.call("inspect", {"selector": {"path": path}, "fields": ["identity", "parameters"]}, f"inspect {name}")
        item = (got.get("items") or [{}])[0]
        params = {p["name"]: p for p in item.get("parameters", [])}
        expected_id = name.replace("_", "-")
        bound = {s["param"]: s["value"] for s in action["set"]}
        identity_ok = (item.get("element_id") or [None])[-1] == expected_id and item.get("path") == path
        params_ok = all(p in params and params[p]["source"] == src for p, src in bound.items())
        before = params.get("offset", {}).get("value")
        edit = client.call("edit", {"set": [{"path": f"{path}.offset", "value": "vec3(0[mm], 0[mm], 1[mm])"}]},
                           f"edit {name}.offset")
        after = client.call("inspect", {"selector": {"path": path}, "fields": ["parameters"]}, f"read back {name}")
        after_offset = next((p["value"] for p in (after.get("items") or [{}])[0].get("parameters", [])
                             if p["name"] == "offset"), None)
        edit_ok = edit.get("outcome") == "accepted" and after_offset is not None and abs(after_offset[2] - 0.001) < 1e-12
        rows.append({"part": name, "component": action["component"], "element_id": item.get("element_id"),
                     "identity_is_the_parts_own": identity_ok,
                     "parameters_returned": sorted(params), "bound_parameters_with_their_source": params_ok,
                     "edit": {"path": f"{path}.offset", "value": "vec3(0[mm], 0[mm], 1[mm])", "outcome": edit.get("outcome"),
                              "offset_before_m": before, "offset_after_m": after_offset},
                     "passed": identity_ok and params_ok and edit_ok})
    return rows


def run(work: Path, blender: Path) -> tuple[dict, dict]:
    work.mkdir(parents=True, exist_ok=False)
    started = time.monotonic()
    revision = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    head = {"code_revision": revision, "interface_served_sha256": interface_freeze.freeze()["served_sha256"],
            "host": f"{platform.system()} {platform.machine()}", "python": platform.python_version(),
            "work_location_label": f"OntoKin-local/c282/interface-cases/{work.name}/",
            "scripted_client": "AuthoringInterface in process, the production code that the adapter serves; no model "
                               "session, never counted against the ceiling"}

    car = Client(work / "exterior", "car", EXTERIOR, blender)
    try:
        plan = exterior_source.instantiate_plan()
        revisions = {"starting": car.ui.accepted()}
        for action in plan:
            built = car.call("instantiate", action, f"instantiate {action['name']}")
            if built.get("outcome") != "accepted":
                raise RuntimeError(f"instantiate {action['name']}: {json.dumps(built)[:600]}")
        revisions["assembled"] = car.ui.accepted()
        height = car.call("edit", {"set": [{"path": "car.overall_height", "value": "1500[mm]"}]}, "overall height 1500 mm")
        revisions["height"] = car.ui.accepted()
        height_pair = pair_case(car, revisions["assembled"], "preview pair: height")
        wheel = replace_case(car, "wheel_front_left", "WheelSetDished", "wheel_front_left_dished", "car")
        revisions["replaced"] = car.ui.accepted()
        wheel["delivery_for_T3_B2"] = deliver(car, revisions["replaced"], work / "kept-replaced")
        # The parts as they now stand: the replaced wheel under its new name and class, every bound value carried.
        current = [{**a, "name": wheel["new_name"], "component": wheel["component"]} if a["name"] == wheel["part"] else a
                   for a in plan]
        inspected = inspections(car, current)
        revisions["inspected"] = car.ui.accepted()
        exterior_calls = car.calls
    finally:
        car.close()

    box = Client(work / "enclosure", "enclosure", ENCLOSURE, blender)
    try:
        e_revisions = {"starting": box.ui.accepted()}
        for component, name, values in enclosure_source.CONSTRUCTION:
            built = box.call("instantiate", {"assembly": "enclosure", "component": component, "name": name,
                                             "offset": [0, 0, 0], "set": values}, f"instantiate {name}")
            if built.get("outcome") != "accepted":
                raise RuntimeError(f"instantiate {name}: {json.dumps(built)[:600]}")
        e_revisions["assembled"] = box.ui.accepted()
        e_params = []
        for _, name, values in enclosure_source.CONSTRUCTION:
            got = box.call("inspect", {"selector": {"path": f"enclosure.{name}"}, "fields": ["parameters"]}, f"inspect {name}")
            params = {p["name"]: p for p in (got.get("items") or [{}])[0].get("parameters", [])}
            e_params.append({"part": name, "parameters_returned": sorted(params),
                             "bound_parameters_with_their_source": all(params.get(s["param"], {}).get("source") == s["value"]
                                                                       for s in values)})
        widen = box.call("edit", {"set": [enclosure_source.WIDTH]}, "width 300 mm")
        e_revisions["widened"] = box.ui.accepted()
        e_pair = pair_case(box, e_revisions["assembled"], "preview pair: width")
        knob = replace_case(box, enclosure_source.REPLACEMENT["part"], enclosure_source.REPLACEMENT["component"],
                            enclosure_source.REPLACEMENT["name"], "enclosure")
        e_revisions["replaced"] = box.ui.accepted()
        enclosure_calls = box.calls
    finally:
        box.close()

    seconds = round(time.monotonic() - started, 1)
    inspections_record = {"schema": "ontokin.c282.readiness-inspections/1", "task": "TASK-021", "requirement": "REQ-012",
                          **head, "revisions": revisions, "parts": inspected,
                          "passed": len(inspected) == 14 and all(r["passed"] for r in inspected)}
    cases = {"schema": "ontokin.c282.interface-cases/1", "task": "TASK-022",
             "requirements": ["REQ-011", "REQ-016", "REQ-013", "REQ-027"], **head, "seconds": seconds,
             "exterior": {"revisions": revisions, "height_edit": {"outcome": height.get("outcome")},
                          "comparable_pair": height_pair, "replacement": wheel,
                          "inspect_parameters": "every part, in READINESS-INSPECTIONS.json", "calls": exterior_calls},
             "enclosure": {"revisions": e_revisions, "inspect_parameters": e_params, "width_edit": {"outcome": widen.get("outcome")},
                           "comparable_pair": e_pair, "replacement": knob, "calls": enclosure_calls,
                           "operations_not_applicable": "none: compare_with, parameters and replace each apply to the enclosure"},
             "rows_after_replacement": "T3 and B2 on the kept delivery are judged by the scope's rows (TASK-017) and "
                                       "recorded in READINESS-CHECKS.json"}
    cases["passed"] = (height.get("outcome") == "accepted" and height_pair["passed"] and wheel["passed"]
                       and widen.get("outcome") == "accepted" and e_pair["passed"] and knob["passed"]
                       and all(p["bound_parameters_with_their_source"] for p in e_params))
    return inspections_record, cases


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--work", type=Path, required=True, help="a new directory outside the checkout")
    parser.add_argument("--blender", type=Path, default=pinned_blender())
    parser.add_argument("--inspections", type=Path)
    parser.add_argument("--cases", type=Path)
    args = parser.parse_args(argv)
    inspected, cases = run(args.work.resolve(), args.blender)
    for record, path in ((inspected, args.inspections), (cases, args.cases)):
        text = json.dumps(record, indent=1, ensure_ascii=False) + "\n"
        if "/Users/" in text:
            raise SystemExit("a home-directory path would be recorded")
        if path:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
    print(json.dumps({"inspections_passed": inspected["passed"], "cases_passed": cases["passed"],
                      "seconds": cases["seconds"]}, indent=1))
    return 0 if inspected["passed"] and cases["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
