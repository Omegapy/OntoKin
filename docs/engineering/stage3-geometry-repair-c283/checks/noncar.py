#!/usr/bin/env python3
"""The non-car result: session 5's enclosure against its task sheet, and a search of the product code (C283, TASK-035; REQ-022).

    TMPDIR="$(cd "$TMPDIR" && pwd -P)/" .venv/bin/python -B docs/engineering/stage3-geometry-repair-c283/checks/noncar.py \
        --sessions ../OntoKin-local/c283/sessions \
        --output docs/engineering/stage3-geometry-repair-c283/evidence/NONCAR.json

C283's adaptation of C282's ``checks/noncar.py`` (which keeps its bytes); the task sheet's task is unchanged
(NONCAR-TASK.md). What differs: the projects searched are C283's (``instrument-enclosure-fine`` and
``closed-exterior``); the enclosure's session is found by its record (the last session of the project ``enclosure``,
a contingency of session 5 included); and the deliveries are not read here: ``result_checks.py`` judges every
accepted revision of the enclosure fresh (rows T2, GLB, normals, khronos and RS) and combines them with this record's
results in its ``tasks.7``.

What it reads, never the model's report (REQ-027; NONCAR-TASK.md, which is part of the criteria record):

- **The session.** Session 5's raw event stream: every accepted ``instantiate``, ``edit`` and ``replace`` with its
  revisions, and each ``preview`` with the number of images its answer delivered to the model.
- **The store.** A copy of session 5's store, read through the concise interface's public ``inspect`` and its
  delivered GLB (``compare_revisions.snapshot`` with the assembly ``enclosure``), at the assembled revision (the
  fourth ``instantiate``), after the width edit and after the replacement:

  * the width edit is judged by ``compare_revisions.judge`` against the task sheet's table of expected changes,
    transcribed here as ``WIDEN`` (width 240 → 300 mm, ``display_right`` 170 → 230 mm, ``control_station``
    205 → 265 mm on the assembly; the case's ``width`` and ``display_right``, the glass's ``display_right`` and both
    knobs' ``station`` follow). Every other value of the assembly must stay (``other_values_changed`` empty). On the
    delivered mesh, along the axis the knobs moved: the case's and the glass's left ends stay (0 and 12 mm), their
    right ends move by 60 mm (300 and 233 mm), and each knob moves by 60 mm along the width only;
  * the replacement: ``knob_upper`` ends; ``knob_upper_pointer`` has the class ``KnobPointer``, its own identity and
    the carried ``station``, ``face``, ``height`` and ``side``; the case, the glass and ``knob_lower`` keep their
    identity, class, values and delivered mesh (within ``compare_revisions.T6_M``).
- **The product code.** A whole-word search of every file under ``ontokin/`` for the class and parameter names of
  the enclosure's project and of the car's (``examples/authoring/instrument-enclosure-fine`` and ``closed-exterior``).
  A name that is an ordinary word of geometry (``width``, ``side`` and the like) is searched as well; its hits are
  listed by file for the reviewer, and the verdict rests on the names that are the objects' own. Every line of the
  Python files that names a part of either object in words (``OBJECT_WORDS``) is listed too, for the review.

The result is a transfer check on one small object, and the record says so; it claims no general support.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
for path in (str(ROOT), str(HERE)):
    if path not in sys.path:
        sys.path.insert(0, path)
import compare_revisions  # noqa: E402
import exercises  # noqa: E402

PROJECTS = {"enclosure": ROOT / "examples/authoring/instrument-enclosure-fine/bundle.json",
            "car": ROOT / "examples/authoring/closed-exterior/bundle.json"}
WIDEN = {"exercise": "non-car width", "name": "the width edit of NONCAR-TASK.md",
         "car_changed": {"width": [240.0, 300.0], "display_right": [170.0, 230.0], "control_station": [205.0, 265.0]},
         "expected_to_change": {"case": {"width": [240.0, 300.0], "display_right": [170.0, 230.0]},
                                "display_glass": {"display_right": [170.0, 230.0]},
                                "knob_upper": {"station": [205.0, 265.0]}, "knob_lower": {"station": [205.0, 265.0]}},
         "must_stay": []}
CARRIED = ("station", "face", "height", "side")
MM = 0.001
# ordinary words of geometry or appearance, which the product code uses in its own sense
GENERIC = {"color", "corner", "crown", "depth", "face", "floor", "height", "metallic", "offset", "overlap", "paint",
           "parent_frame", "roughness", "side", "station", "thickness", "width", "Wheel", "Tire", "Case", "extends"}

CLASS_KEYS = {"KnobDome": "knob-dome", "KnobPointer": "knob-pointer"}  # each class's element key in the source


def names(bundle_path: Path) -> dict:
    bundle = json.loads(bundle_path.read_text(encoding="utf-8"))
    texts = [bundle["entry"]["source"]] + [m["source"] for m in bundle.get("modules", [])]
    classes, params = set(), set()
    for text in texts:
        classes |= set(re.findall(r"\bclass (\w+)", text)) - {"extends"}
        params |= set(re.findall(r"\bparam (\w+)", text))
    return {"classes": sorted(classes), "parameters": sorted(params)}


def enclosure_session(base: Path) -> tuple[Path, Path]:
    """The last session of the project ``enclosure`` (session 5, or its contingency) and the store it used."""
    found = []
    for directory in sorted(p for p in base.iterdir() if (p / "SESSION-RECORD.json").is_file()):
        record = json.loads((directory / "SESSION-RECORD.json").read_text(encoding="utf-8"))
        if "enclosure" in record.get("projects", {}):
            given = json.loads((directory / "given.json").read_text(encoding="utf-8"))
            found.append((record["started_utc"], directory, Path(given["store_dirs"]["enclosure"])))
    if not found:
        raise SystemExit("no session of the project enclosure")
    _, directory, store = sorted(found)[-1]
    return directory, store


def search(word: str) -> list:
    found = subprocess.run(["grep", "-rlw", "--include=*", word, "ontokin"], cwd=ROOT, capture_output=True, text=True)
    return sorted(line for line in found.stdout.splitlines() if "__pycache__" not in line)


# Hits of the objects' own names, read one by one on 2026-12-04 (C282's TASK-037): each is another sense of the word or a
# name of the language, not a path for either object. A hit not listed here fails the check until it is read.
REVIEWED = {
    ("Enclosure", "ontokin/reach_numeric.py"): "the numerical sense: an interval enclosure of a value (an error message)",
    ("angular_steps", "ontokin/parametric/backend.py"): "an argument of the language's revolve primitive, which the car's classes pass on",
    ("angular_steps", "ontokin/parametric/catalog.py"): "the same argument in the catalog of the language's primitives",
    ("angular_steps", "ontokin/parametric/recipe.py"): "the same argument in the primitive's recipe",
    ("segment_divisions", "ontokin/parametric/backend.py"): "an argument of the language's primitives, which the car's classes pass on",
    ("segment_divisions", "ontokin/parametric/catalog.py"): "the same argument in the catalog of the language's primitives",
    ("segment_divisions", "ontokin/parametric/recipe.py"): "the same argument in the primitive's recipe",
    ("outer_radius", "ontokin/authoring/interface.py"): "a comment's example from an earlier project (housing.dial.outer_radius)",
    ("outer_radius", "ontokin/authoring/registry.py"): "a help example's path from an earlier project (wheel_tire.tire.outer_radius)",
    # C283's car adds the floor closure's parameter `turn` (CLOSING-REPAIR.md); its hits, read on 2026-12-04
    # (America/Denver) before the judged sessions:
    ("turn", "ontokin/holes.py"): "a local variable: the orientation of three points in a point-in-polygon test",
    ("turn", "ontokin/impulse_conformance.py"): "a path name of the impulse conformance cases (carry, turn)",
    ("turn", "ontokin/reach_pose.py"): "the English verb in a comment",
    ("turn", "ontokin/force_conformance.py"): "a value of the force conformance's orientation action",
}
OBJECT_WORDS = r"car|cars|vehicle|wheel|wheels|tire|tyre|bumper|hood|glazing|lamp|enclosure|knob|knobs"


def object_words() -> list:
    """Every line of ontokin/ (Python files) that names a car's or the enclosure's part in words, for the reviewer."""
    found = subprocess.run(["grep", "-rnwiE", OBJECT_WORDS, "ontokin", "--include=*.py"], cwd=ROOT, capture_output=True, text=True)
    return [line[:300] for line in found.stdout.splitlines()]


def extent(mesh: dict, part: str, axis: int, sign: float) -> tuple:
    values = [sign * p[axis] for name, node in mesh.items() if name == f"enclosure.{part}" or name.startswith(f"enclosure.{part}.")
              for p in node["positions"]]
    return (min(values), max(values)) if values else (None, None)


def translation(before: dict, after: dict, part: str) -> dict:
    """The knob's move: one constant vector for every vertex, or not."""
    nb = {k: v for k, v in before.items() if k == f"enclosure.{part}" or k.startswith(f"enclosure.{part}.")}
    na = {k: v for k, v in after.items() if k == f"enclosure.{part}" or k.startswith(f"enclosure.{part}.")}
    if set(nb) != set(na):
        return {"same_nodes": False}
    moves = [tuple(q[i] - p[i] for i in range(3)) for k in nb for p, q in zip(nb[k]["positions"], na[k]["positions"])]
    first = moves[0]
    spread = max(abs(m[i] - first[i]) for m in moves for i in range(3))
    return {"same_nodes": True, "vector_m": list(first), "spread_m": spread, "rigid": spread <= compare_revisions.T6_M,
            "materials_equal": all(nb[k]["materials"] == na[k]["materials"] for k in nb)}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--sessions", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args(argv)
    from ontokin.authoring.interface import AuthoringInterface
    session_dir, store_dir = enclosure_session(args.sessions)
    calls = exercises.session_calls(session_dir)
    accepted = [c for c in calls if c["tool"] in ("instantiate", "edit", "replace") and c["answer"].get("outcome") == "accepted"]
    previews = []
    for line in (session_dir / "stream.jsonl").read_text(encoding="utf-8").splitlines():
        try:
            event = json.loads(line)
        except ValueError:
            continue
        if event.get("type") == "assistant":
            for c in event["message"]["content"]:
                if c.get("type") == "tool_use" and c["name"].endswith("__preview"):
                    previews.append({"id": c["id"], "arguments": c["input"], "images": None})
        elif event.get("type") == "user" and isinstance(event["message"]["content"], list):
            for c in event["message"]["content"]:
                for p in previews:
                    if isinstance(c, dict) and c.get("tool_use_id") == p["id"] and isinstance(c.get("content"), list):
                        p["images"] = sum(1 for x in c["content"] if x.get("type") == "image")
    instantiated = [c for c in accepted if c["tool"] == "instantiate"]
    edit = next((c for c in accepted if c["tool"] == "edit"), None)
    replace = next((c for c in accepted if c["tool"] == "replace"), None)
    missing = [what for what, call in (("an accepted instantiate", (instantiated or [None])[-1]),
                                       ("an accepted edit", edit), ("an accepted replace", replace)) if call is None]
    if missing:   # the task's steps were not all accepted: the task fails, and the record says which is missing
        record = {"schema": "ontokin.c283.noncar/1", "task": "TASK-035", "requirements": ["REQ-022"],
                  "session_location_label": f"OntoKin-local/c283/sessions/{session_dir.name}/",
                  "accepted": [{"call": c["call"], "tool": c["tool"]} for c in accepted],
                  "not_found": missing, "passed": {"steps_accepted": False}}
        args.output.write_text(json.dumps(record, indent=1) + "\n", encoding="utf-8")
        print(json.dumps(record["passed"]))
        return 1
    assembled, widened, replaced = (instantiated[-1]["answer"]["accepted_revision"], edit["answer"]["accepted_revision"],
                                    replace["answer"]["accepted_revision"])
    compare_revisions.ASSEMBLY = "enclosure"
    with tempfile.TemporaryDirectory(prefix="c283-noncar-") as tmp:
        store = Path(tmp) / "store"
        shutil.copytree(store_dir, store)
        ui = AuthoringInterface(store, "enclosure", Path(tmp) / "outputs", call_timeout=600)
        try:
            snaps = {rev: compare_revisions.snapshot(ui, rev) for rev in (assembled, widened, replaced)}
        finally:
            ui.close()
    a, w, r = snaps[assembled], snaps[widened], snaps[replaced]
    widen = compare_revisions.judge(a, w, WIDEN)
    widen["assembly_other_values_kept"] = not widen["car"]["other_values_changed"]
    moves = {k: translation(a["mesh"], w["mesh"], k) for k in ("knob_upper", "knob_lower")}
    vector = moves["knob_upper"].get("vector_m") or [0, 0, 0]
    axis = max(range(3), key=lambda i: abs(vector[i]))
    sign = 1.0 if vector[axis] >= 0 else -1.0
    ends = {part: {"before_mm": [None if v is None else round(v / MM, 4) for v in extent(a["mesh"], part, axis, sign)],
                   "after_mm": [None if v is None else round(v / MM, 4) for v in extent(w["mesh"], part, axis, sign)]}
            for part in ("case", "display_glass")}
    want = {"case": ([0.0, 240.0], [0.0, 300.0]), "display_glass": ([12.0, 173.0], [12.0, 233.0])}
    tol = compare_revisions.T6_M / MM
    for part, (before, after) in want.items():
        got = ends[part]
        got["declared_mm"] = [before, after]
        got["matches"] = all(g is not None and abs(g - e) <= tol for g, e in zip(got["before_mm"] + got["after_mm"], before + after))
    for k, m in moves.items():
        v = m.get("vector_m") or [0, 0, 0]
        m["along_width_mm"] = round(sign * v[axis] / MM, 4)
        m["across_mm"] = round(max(abs(v[i]) for i in range(3) if i != axis) / MM, 6)
        m["matches"] = bool(m.get("rigid")) and abs(m["along_width_mm"] - 60.0) <= tol and m["across_mm"] <= tol and m["materials_equal"]
    widen["mesh"] = {"width_axis": {"glb_axis": "xyz"[axis], "sign": sign}, "ends": ends, "knob_moves": moves}
    widen["passed_with_mesh"] = (widen["passed"] and widen["assembly_other_values_kept"]
                                 and all(e["matches"] for e in ends.values()) and all(m["matches"] for m in moves.values()))
    # the replacement
    sb, sa = w["store"], r["store"]
    old, new = "enclosure.knob_upper", "enclosure.knob_upper_pointer"
    vb, va = sb["values"].get(old) or {}, sa["values"].get(new) or {}
    kept = {}
    for part in ("case", "display_glass", "knob_lower"):
        path = f"enclosure.{part}"
        diff = compare_revisions.mesh_difference(compare_revisions._nodes_of(w["mesh"], part), compare_revisions._nodes_of(r["mesh"], part))
        kept[part] = {"identity_kept": sb["objects"].get(path) == sa["objects"].get(path), "values_kept": sb["values"].get(path) == sa["values"].get(path),
                      "mesh": diff, "matches": (sb["objects"].get(path) == sa["objects"].get(path) and sb["values"].get(path) == sa["values"].get(path)
                                                and not compare_revisions._changed(diff))}
    replacement = {"old_ended": old not in sa["objects"], "new_present": new in sa["objects"],
                   "new_class": compare_revisions.class_key((sa["objects"].get(new) or {}).get("class")),
                   "old_class": compare_revisions.class_key((sb["objects"].get(old) or {}).get("class")),
                   "new_identity": (sa["objects"].get(new) or {}).get("element_id") not in (None, (sb["objects"].get(old) or {}).get("element_id")),
                   "carried": {k: {"before": vb.get(k), "after": va.get(k), "equal": compare_revisions.same(vb.get(k), va.get(k), 0.0)} for k in CARRIED},
                   "assembly_values_kept": sb["values"]["enclosure"] == sa["values"]["enclosure"], "kept": kept}
    # The store names a class by its element key: the source declares `KnobPointer @ "knob-pointer"` and
    # `KnobDome @ "knob-dome"` (examples/authoring/instrument-enclosure/main.ok). The first run (NONCAR-RUN-1.json)
    # compared the key with the class's source name and failed on that alone.
    replacement["passed"] = (replacement["old_ended"] and replacement["new_present"]
                             and replacement["new_class"] == CLASS_KEYS["KnobPointer"]
                             and replacement["old_class"] == CLASS_KEYS["KnobDome"] and replacement["new_identity"]
                             and all(c["equal"] for c in replacement["carried"].values()) and replacement["assembly_values_kept"]
                             and all(k["matches"] for k in kept.values()))
    # the product code
    searched = {}
    for project, bundle in PROJECTS.items():
        for kind, words in names(bundle).items():
            for word in words:
                hits = search(word)
                searched.setdefault(word, {"projects": [], "kind": kind, "generic": word in GENERIC, "files": hits})
                searched[word]["projects"].append(project)
    own_hits = {w: s["files"] for w, s in searched.items() if not s["generic"] and s["files"]}
    unread = {w: [f for f in files if (w, f) not in REVIEWED] for w, files in own_hits.items()}
    unread = {w: files for w, files in unread.items() if files}
    words = object_words()
    record = {"schema": "ontokin.c283.noncar/1", "task": "TASK-035", "requirements": ["REQ-022"],
              "code_revision": subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip(),
              "statement": "a transfer check on one small object; it claims no general support",
              "task_sheet": "NONCAR-TASK.md", "task_sheet_sha256": hashlib.sha256((HERE.parent / "NONCAR-TASK.md").read_bytes()).hexdigest(),
              "session_location_label": f"OntoKin-local/c283/sessions/{session_dir.name}/",
              "store": "the enclosure session's store, read from a copy",
              "session": {"accepted": [{"call": c["call"], "tool": c["tool"], "request_id": c["arguments"].get("request_id"),
                                        "component": c["arguments"].get("component"), "name": c["arguments"].get("name"),
                                        "base_revision": c["answer"]["base_revision"], "accepted_revision": c["answer"]["accepted_revision"]}
                                       for c in accepted],
                          "previews": [{"arguments": p["arguments"], "images_delivered": p["images"]} for p in previews],
                          "comparable_preview_of_the_width_change": any(p["arguments"].get("compare_with") == assembled
                                                                        and p["arguments"].get("revision") == widened and (p["images"] or 0) > 0
                                                                        for p in previews)},
              "revisions": {"assembled": assembled, "widened": widened, "replaced": replaced},
              "width_edit": widen, "replacement": replacement,
              "deliveries": "judged fresh by result_checks.py (RESULT-CHECKS.json enclosure_revisions); combined there in tasks.7",
              "product_code_search": {"command": "grep -rlw WORD ontokin (each name of either project's classes and parameters)",
                                      "names": searched, "own_names_found": own_hits,
                                      "own_names_read": {f"{w} in {f}": REVIEWED[(w, f)] for w, files in own_hits.items()
                                                         for f in files if (w, f) in REVIEWED},
                                      "own_names_not_read": unread,
                                      "generic_words": sorted(w for w, s in searched.items() if s["generic"]),
                                      "object_words": {"command": f"grep -rnwiE '{OBJECT_WORDS}' ontokin --include=*.py",
                                                       "lines": words,
                                                       "note": "listed for the review of REQ-034; each line is judged in NONCAR.md"}},
              "snapshots": {rev: compare_revisions.strip_positions(s) for rev, s in snaps.items()}}
    record["passed"] = {"preview_delivered": record["session"]["comparable_preview_of_the_width_change"],
                        "width_edit": widen["passed_with_mesh"], "replacement": replacement["passed"],
                        "no_own_name_in_product_code_unread": not unread}
    text = json.dumps(record, indent=1, default=str) + "\n"
    for marker in ("/Users/", "/Volumes/", "/private/"):
        if marker in text:
            raise SystemExit(f"a machine path ({marker}) would be recorded")
    args.output.write_text(text, encoding="utf-8")
    print(json.dumps({"passed": record["passed"], "own_names_not_read": unread}, indent=1))
    return 0 if all(record["passed"].values()) else 1


if __name__ == "__main__":
    sys.exit(main())
