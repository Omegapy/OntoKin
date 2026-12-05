"""The coverage matrix of the acceptance contract and its evaluation (C283, TASK-007; REQ-005, REQ-006, REQ-007).

    .venv/bin/python -B docs/engineering/stage3-geometry-repair-c283/checks/coverage.py --build      # writes COVERAGE.json
    .venv/bin/python -B docs/engineering/stage3-geometry-repair-c283/checks/coverage.py --check      # COVERAGE.json is the build's
    .venv/bin/python -B docs/engineering/stage3-geometry-repair-c283/checks/coverage.py --evaluate readiness|result \
        [--evidence-dir DIR] [--output FILE]

**The matrix** (``COVERAGE.json``, built by ``build()``) is a list of entries. Each names the check, the configuration,
state or revision it applies to, the evaluation or evaluations it belongs to (``readiness``: the scripted sequence
before any session; ``result``: the revisions that the judged sessions accept), the requirements that it serves, and
the evidence: a file of the scope's ``evidence/`` directory and the field, a dotted path, in which its result must
appear. A ``*`` in a path stands for every key of an object or every item of a list: each match must pass, and none
counts as missing. An entry that does not apply carries ``not_applicable`` with its reason.

**The evaluation** (``evaluate``) gives each entry of the chosen evaluation one state, read from its field's value:

- ``passed``: ``true``, the string ``"passed"``, or an object whose ``result`` is ``"passed"`` or, without a
  ``result``, whose ``passed`` is ``true``; with ``expect: "present"``, any value but ``null``;
- ``failed``: ``false``, ``"failed"``, or such an object with ``"failed"`` or ``false``;
- ``skipped``: ``"skipped"``, or such an object with ``result`` ``"skipped"`` or ``skipped`` true;
- ``inconclusive``: ``null``, ``"inconclusive"``, an object with ``result`` ``"inconclusive"``, or any other value;
- ``missing``: the file, or the field, is absent;
- ``not applicable``: the matrix marks the entry so, with its reason; or the field holds a string that begins with
  ``"not applicable:"`` and gives the reason.

For a wildcard path, the entry's state is the worst of its matches, in the order missing, failed, skipped,
inconclusive, not applicable, passed. The overall result is ``passed`` only when every entry is passed or not
applicable; otherwise it is ``not passed``, with the count of each state. A summary never says more than its entries.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
SCOPE = HERE.parent
MATRIX = SCOPE / "COVERAGE.json"
SCHEMA = "ontokin.c283.coverage-matrix/1"
STATES = ("missing", "failed", "skipped", "inconclusive", "not applicable", "passed")

# The configurations of the car (C282's ten, CONFIGURATIONS.md, and the earlier shell's 2,600 mm configuration with a
# crown clearance of 60 mm) and the enclosure's states.
CONFIGURATIONS = ("start", "ex1", "ex2", "ex3", "ex4", "ex5", "crown20", "crown85", "low", "high", "crown60")
ENCLOSURE_STATES = ("assembled", "widened", "replaced")
# The scripted construction's revisions, in instantiate_plan()'s order, and the parts that stand on each.
CONSTRUCTION = ("front_bumper", "hood", "cabin", "rear_quarter", "rear_bumper", "windshield", "side_glazing", "rear_window",
                "head_lamps", "tail_lamps", "wheel_front_left", "wheel_front_right", "wheel_rear_left", "wheel_rear_right")
FIRST = {"glazing": "windshield", "lamps": "head_lamps", "wheels": "wheel_front_left"}
# Rows of the criteria record (CRITERIA.md, section 4): whole-exterior rows at every configuration; the rows that a
# partial revision carries from the first revision on which their parts stand.
CONFIG_ROWS = ("T1", "T2", "T3", "T6", "T7", "T8", "T9", "T10", "E1", "E2", "B1", "B2", "S1", "O1", "O2", "G1", "G2", "SI",
               "SB", "GZ", "LP", "ID", "DL", "MT", "RS", "CB", "CV")
DELIVERY_ROWS = ("T2", "T6", "T8", "T9", "ID", "DL", "RS")
PART_ROWS = {"GZ": "glazing", "LP": "lamps", "T3": "wheels", "B2": "wheels"}
DECISIVE = ("B2", "G1", "SB", "GZ", "LP", "CB", "CV", "PR")
ENCLOSURE_ROWS = ("T2", "GLB", "normals", "khronos", "RS")
INSPECTIONS = ("car", *[f"car.{p}" for p in CONSTRUCTION],
               "car.wheelbase", "car.paint", "car.overall_height", "car.ground_clearance")
EXERCISES = ("ex1", "ex2", "ex3", "ex4-recovery", "ex5-recovery")
DESTINATIONS = {"blender": ("extents", "identities", "material_factors", "glazing_and_lamps"),
                "web": ("extents", "identities", "material_factors", "glazing_and_lamps"),
                "unreal": ("extents", "identities", "material_factors", "glazing_and_lamps")}


def entry(id_, check, applies, evaluations, requirements, file, field, **extra) -> dict:
    return {"id": id_, "check": check, "applies_to": applies, "evaluations": list(evaluations),
            "requirements": list(requirements), "evidence": {"file": file, "field": field}, **extra}


def build() -> dict:
    """The matrix's entries, in a stable order."""
    out = []
    R, B = ("readiness",), ("readiness", "result")
    seq = "READINESS-SEQUENCE.json"
    res = "RESULT-CHECKS.json"
    for cfg in CONFIGURATIONS:
        for row in CONFIG_ROWS:
            out.append(entry(f"cfg/{cfg}/{row}", f"row {row}", f"car configuration {cfg}", R,
                             ["REQ-005", "REQ-023", *({"CB": ["REQ-008", "REQ-009"], "CV": ["REQ-010", "REQ-011"]}.get(row, []))],
                             seq, f"configurations.{cfg}.rows.{row}"))
        out.append(entry(f"cfg/{cfg}/CB-control", "row CB's control: the exterior without its floor closures (C282's construction) fails at both "
                         "closing ends", f"car configuration {cfg}", R, ["REQ-009"], seq, f"configurations.{cfg}.controls.CB"))
        out.append(entry(f"cfg/{cfg}/inspections", "the bytes of each inspection of the configuration's car, within the "
                         "result bound", f"car configuration {cfg}", R, ["REQ-005", "REQ-025"], seq,
                         f"configurations.{cfg}.inspections"))
    for i, part in enumerate(CONSTRUCTION):
        standing = {k for k, first in FIRST.items() if CONSTRUCTION.index(first) <= i}
        for row in DELIVERY_ROWS:
            out.append(entry(f"build/{part}/{row}", f"row {row}", f"scripted construction, revision after {part}", R,
                             ["REQ-016", "REQ-023"], seq, f"construction.{part}.rows.{row}"))
        for row, kind in PART_ROWS.items():
            e = entry(f"build/{part}/{row}", f"row {row}", f"scripted construction, revision after {part}", R,
                      ["REQ-005", "REQ-016", "REQ-023"], seq, f"construction.{part}.rows.{row}")
            if kind not in standing:
                e["not_applicable"] = f"no {kind} stand on this revision"
            out.append(e)
    for name in INSPECTIONS:
        out.append(entry(f"inspect/{name}", f"inspect {name}: its bytes beside the bound of 16,384, not too large",
                         "the assembled exterior", R, ["REQ-005", "REQ-025"], seq, f"inspections.{name}"))
    for ex in EXERCISES:
        out.append(entry(f"exercise/{ex}/PR", "row PR: the comparison against the exercise's declaration",
                         f"the scripted sequence's exercise {ex}", R, ["REQ-016", "REQ-017"], seq, f"exercises.{ex}.rows.PR"))
    for ex in ("ex4-invalid", "ex5-stale"):
        out.append(entry(f"exercise/{ex}/refused", "refused, with the accepted revision and its artifacts unchanged",
                         f"the scripted sequence's {ex}", R, ["REQ-016", "REQ-017"], seq, f"exercises.{ex}.refused_unchanged"))
    for row in DECISIVE:
        out.append(entry(f"control/{row}", f"row {row}'s control fails as declared", "the judged revision's configuration", B,
                         ["REQ-023"], "CONTROLS.json" if row != "CB" else seq,
                         f"controls.{row}" if row != "CB" else "configurations.ex3.controls.CB"))
    for state in ENCLOSURE_STATES:
        for row in ENCLOSURE_ROWS:
            out.append(entry(f"enclosure/{state}/{row}", f"row {row}", f"the enclosure, {state}", R,
                             ["REQ-013", "REQ-014", "REQ-022"], "ENCLOSURE-ASSEMBLY.json", f"states.{state}.rows.{row}"))
    out.append(entry("sequence/resources", "every request of the scripted sequence within 100,000 operations and 30,000 ms; "
                     "every revision within the tessellation and output limits", "the scripted sequence", R,
                     ["REQ-025"], seq, "resources"))
    out.append(entry("sequence/complete", "the scripted sequence reached every configuration and state of the matrix",
                     "the scripted sequence", R, ["REQ-016"], seq, "complete"))
    # The second evaluation: every revision that a judged session accepted.
    for row in CONFIG_ROWS:
        out.append(entry(f"result/revisions/{row}", f"row {row} on every accepted revision of the car's sessions (a row that "
                         "does not apply to a partial revision records why)", "every accepted car revision",
                         ("result",), ["REQ-007", "REQ-023"], res, f"revisions.*.rows.{row}"))
    for row in ENCLOSURE_ROWS:
        out.append(entry(f"result/enclosure/{row}", f"row {row} on every accepted revision of the non-car session",
                         "every accepted enclosure revision", ("result",), ["REQ-007", "REQ-022"], res,
                         f"enclosure_revisions.*.rows.{row}"))
    for n, what in enumerate(("construction", "exercise 1", "exercise 2", "exercise 3", "exercise 4", "exercise 5",
                              "the non-car task"), start=1):
        out.append(entry(f"result/task/{n}", f"{what}: its declared outcome", "the judged sessions", ("result",),
                         ["REQ-021", "REQ-022"], res, f"tasks.{n}"))
    for dest, observations in DESTINATIONS.items():
        for obs in observations:
            out.append(entry(f"result/destination/{dest}/{obs}", f"{obs.replace('_', ' ')} as read in {dest}",
                             "the judged exterior", ("result",), ["REQ-024"], "DESTINATIONS.json", f"{dest}.{obs}"))
    out.append(entry("result/views", "the Director's reading of the judged views, recorded before the verdict",
                     "the judged exterior", ("result",), ["REQ-023"], "RESULT-VIEWS.json", "reading"))
    out.append(entry("result/sessions/ceilings", "the ceilings name the measured sessions they derive from",
                     "the session allowance", ("result",), ["REQ-020"], "SESSIONS.json", "ceilings_derived_from",
                     expect="present"))
    out.append(entry("result/effort", "effort recorded in the five categories as the work was done", "the scope",
                     ("result",), ["REQ-028"], "EFFORT.json", "categories", expect="present"))
    out.append(entry("result/checks/notice", "the --full run, the Unreal start and the lock's npm ci each announced "
                     "in a message of its own before it started", "the scope", ("result",), ["REQ-032"], "CHECKS.json",
                     "notices"))
    out.append(entry("result/checks/full", "the routine driver's --full run: nothing new or worsened beside main's "
                     "known baseline", "the final candidate", ("result",), ["REQ-032"], "CHECKS.json", "full"))
    return {"schema": SCHEMA, "scope": "C283",
            "built_by": "docs/engineering/stage3-geometry-repair-c283/checks/coverage.py --build",
            "configurations": list(CONFIGURATIONS), "enclosure_states": list(ENCLOSURE_STATES),
            "entries": out}


def resolve(data, parts: list) -> list:
    """Every value at a dotted path (``*`` matches every key or item); [] when a step is absent."""
    if not parts:
        return [data]
    head, rest = parts[0], parts[1:]
    if head == "*":
        items = data.values() if isinstance(data, dict) else data if isinstance(data, list) else []
        return [v for item in items for v in resolve(item, rest)] if items else []
    if isinstance(data, dict):   # a key may itself hold dots (an inspected path such as ``car.hood``): longest first
        for k in range(len(parts), 0, -1):
            key = ".".join(parts[:k])
            if key in data:
                found = resolve(data[key], parts[k:])
                if found:
                    return found
        return []
    if isinstance(data, list) and head.isdigit() and int(head) < len(data):
        return resolve(data[int(head)], rest)
    return []


def state_of(value, expect: str = "passed") -> tuple[str, str | None]:
    if expect == "present":
        return ("passed", None) if value is not None else ("inconclusive", "null")
    if isinstance(value, str) and value.startswith("not applicable:"):
        return "not applicable", value[len("not applicable:"):].strip()
    if value is True or value == "passed":
        return "passed", None
    if value is False or value == "failed":
        return "failed", None
    if value == "skipped":
        return "skipped", None
    if isinstance(value, dict):
        if "result" in value:
            r = value["result"]
            if isinstance(r, str) and r in ("passed", "failed", "skipped", "inconclusive"):
                return r, value.get("reason")
            if isinstance(r, str) and r.startswith("not applicable:"):
                return "not applicable", r[len("not applicable:"):].strip()
            return "inconclusive", f"unrecognized result {r!r}"
        if value.get("skipped") is True:
            return "skipped", value.get("reason")
        if value.get("passed") is True:
            return "passed", None
        if value.get("passed") is False:
            return "failed", value.get("reason")
        return "inconclusive", "the object carries no result and no passed"
    return "inconclusive", f"unrecognized value {str(value)[:80]!r}"


def evaluate(matrix: dict, evaluation: str, evidence_dir: Path) -> dict:
    cache: dict = {}
    results = []
    for e in matrix["entries"]:
        if evaluation not in e["evaluations"]:
            continue
        out = {"id": e["id"]}
        if e.get("not_applicable"):
            out.update(state="not applicable", reason=e["not_applicable"])
            results.append(out)
            continue
        file = evidence_dir / e["evidence"]["file"]
        if file not in cache:
            try:
                cache[file] = json.loads(file.read_text(encoding="utf-8"))
            except FileNotFoundError:
                cache[file] = FileNotFoundError
            except (OSError, json.JSONDecodeError) as error:
                cache[file] = ValueError(str(error)[:200])
        data = cache[file]
        if data is FileNotFoundError:
            out.update(state="missing", reason=f"no file {e['evidence']['file']}")
        elif isinstance(data, ValueError):
            out.update(state="inconclusive", reason=f"unreadable {e['evidence']['file']}: {data}")
        else:
            values = resolve(data, e["evidence"]["field"].split("."))
            if not values:
                out.update(state="missing", reason=f"no field {e['evidence']['field']}")
            else:
                states = [state_of(v, e.get("expect", "passed")) for v in values]
                worst = min(states, key=lambda s: STATES.index(s[0]))
                out.update(state=worst[0], matches=len(values))
                if worst[1]:
                    out["reason"] = worst[1]
        results.append(out)
    counts = {s: sum(1 for r in results if r["state"] == s) for s in STATES}
    passed = bool(results) and all(r["state"] in ("passed", "not applicable") for r in results)
    return {"schema": "ontokin.c283.coverage-evaluation/1", "evaluation": evaluation, "entries": len(results),
            "counts": counts, "result": "passed" if passed else "not passed", "states": results}


def dumps(data) -> str:
    return json.dumps(data, indent=1, ensure_ascii=False) + "\n"


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--build", action="store_true")
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--evaluate", choices=("readiness", "result"))
    parser.add_argument("--matrix", type=Path, default=MATRIX)
    parser.add_argument("--evidence-dir", type=Path, default=SCOPE / "evidence")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args(argv)
    if args.build:
        args.matrix.write_text(dumps(build()), encoding="utf-8")
        return 0
    if args.check:
        same = args.matrix.read_text(encoding="utf-8") == dumps(build())
        print("COVERAGE.json is the build's" if same else "COVERAGE.json differs from the build")
        return 0 if same else 1
    if args.evaluate:
        result = evaluate(json.loads(args.matrix.read_text(encoding="utf-8")), args.evaluate, args.evidence_dir)
        if args.output:
            args.output.write_text(dumps(result), encoding="utf-8")
        print(json.dumps({"evaluation": result["evaluation"], "entries": result["entries"], "counts": result["counts"],
                          "result": result["result"]}))
        return 0 if result["result"] == "passed" else 1
    parser.error("choose --build, --check or --evaluate")


if __name__ == "__main__":
    sys.exit(main())
