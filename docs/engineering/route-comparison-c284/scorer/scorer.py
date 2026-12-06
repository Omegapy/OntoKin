#!/usr/bin/env python3
"""The one scorer of both routes (C284, TASK-016; REQ-012, REQ-013, REQ-014; DEC-012, DEC-013; PROTOCOL.md section 8).

    .venv/bin/python -I -B docs/engineering/route-comparison-c284/scorer/scorer.py --attempt DIR --declaration FILE [--output FILE]

It judges one attempt against its task's declaration from the delivered result and the records, never from the
model's report. An attempt is given as its **accepted states** in order (the starting state first, then every state
that the attempt accepted), each a delivered GLB and, on the OntoKin route, its semantic sidecar, and as the
**tool calls** of the route's log (name, arguments, error state, result text). ``attempt_dir`` holds them as
``states/NNN/delivery.glb`` (with ``delivery.semantic.json`` on the OntoKin route) and ``calls.json``.

**Parts are identified by their component class and their place**, the centre of their delivered bounds, matched to
the nearest declared place of a part of the same class (memory-c283-judges-key-parts-by-class-not-model-names);
never by a name that the author chose. The identity carrier (OntoKin: ``extras.ontokin.element_id`` and the
sidecar's evaluated geometry and placement; Blender/Python: ``extras.part_key``, ``part_class`` and ``part_values``)
is read only to judge whether a part kept its identity, and only within the route.

The verdicts (``pass``, ``fail``, ``missing`` when evidence is absent, ``inconclusive`` when the evidence does not
decide; neither of the last two is a pass). Evidence is missing when there is no accepted state, when a state's GLB is
absent or cannot be read, or when a part's values are not delivered (on the OntoKin route, without the semantic
sidecar). Identity is inconclusive when no expected part is found in the starting state. The reasons are listed under
``missing_or_inconclusive``:

- **correctness**: every part that must exist is delivered with its declared class within 0.5 mm of its declared
  place, and no other part is delivered (a part that must be absent, a duplicate, an unexpected part);
- **geometry**: every declared part's bounds and base bounds lie within 0.5 mm of the declaration's, each of the
  twelve numbers;
- **identity**: every part that must keep its identity has, in the final state, the key that the part of its role had
  in the starting state; every part that must stay keeps its key, class, values and bounds (0.05 mm); a replaced
  part's siblings are listed one by one; no part is duplicated;
- **recovery** (recovery tasks): no accepted state of the attempt holds a part with an extent below 0.1 mm (the
  specification's validity rule, judged on the delivery), and the corrected state is reached (correctness and
  geometry pass). The **mechanism** that kept the preferred value out is reported beside it: ``route`` (a call
  carried the preferred value and the route refused it), ``agent`` (no call carried it), or ``unknown``.

The starting state's expected parts come from the specification (``assemblies/geometry.py``), as the declarations'
do. Standard library only; it imports neither route.
"""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path
import re
import struct
import sys

HERE = Path(__file__).resolve().parent
SCOPE = HERE.parent
for p in (str(HERE), str(SCOPE / "assemblies")):
    if p not in sys.path:
        sys.path.insert(0, p)
import geometry as G  # noqa: E402
import glb_reader  # noqa: E402

SCORER_VERSION = "c284-scorer/1"
MIN_EXTENT_MM = 0.1


def carrier(part: dict, sidecar: dict | None) -> dict:
    """The identity carrier of one delivered part: its key, its class and its values, as its route records them."""
    ident = glb_reader.identity(part)
    ident["values_evidence"] = ident["route"] == "blender" and ident["values"] is not None
    if ident["route"] == "ontokin" and sidecar is not None:
        element = json.loads(ident["key"]) if ident["key"] else None
        entry = next((o for o in sidecar.get("objects", []) if o.get("element_id") == element), None)
        ident["values"] = None if entry is None else {"geometry": entry.get("geometry"), "placement": entry.get("placement")}
        ident["values_evidence"] = entry is not None
    return ident


def delivered(state: dict) -> list:
    read = glb_reader.read(state["glb"])
    out = []
    for p in read["parts"]:
        c = carrier(p, state.get("sidecar"))
        out.append({**p, "key": c["key"], "class": c["class"], "values": c["values"], "carrier_route": c["route"],
                    "values_evidence": c["values_evidence"]})
    return out


UNREADABLE = (glb_reader.ReaderError, ValueError, KeyError, IndexError, TypeError, struct.error)


def readable(state: dict) -> tuple[list | None, str | None]:
    """A state's delivered parts, or why they cannot be read (then the verdicts that need them are ``missing``)."""
    if state.get("glb") is None:
        return None, f"state {state.get('name', '?')}: no delivered GLB"
    try:
        return delivered(state), None
    except UNREADABLE as error:
        return None, f"state {state.get('name', '?')}: the delivered GLB cannot be read ({type(error).__name__}: {error})"


def distance(a, b) -> float:
    return math.dist(a, b)


def match(expected: dict, parts: list) -> tuple[dict, list]:
    """Each expected role to the nearest delivered part of its class (each part used once, nearest pairs first)."""
    pairs = sorted((distance(e["place"], p["place"]), role, i) for role, e in expected.items()
                   for i, p in enumerate(parts) if p["class"] == e["class"])
    taken, used = {}, set()
    for d, role, i in pairs:
        if role in taken or i in used:
            continue
        taken[role] = (parts[i], d)
        used.add(i)
    extras = [p for i, p in enumerate(parts) if i not in used]
    return taken, extras


def max_diff(a, b) -> float:
    return max(abs(x - y) for u, v in zip(a, b) for x, y in zip(u, v))


def start_expected(declaration: dict) -> dict:
    assembly = declaration["assembly"]
    if declaration["start"] == "empty":
        return {}
    return G.state(assembly, G.NAMED[assembly], G.assembled_roles(assembly))


def refused_answer(call: dict) -> bool:
    try:
        answer = json.loads(call.get("result") or "")
    except (TypeError, ValueError):
        return False
    return isinstance(answer, dict) and answer.get("outcome") == "refused"


def mechanism(declaration: dict, calls: list) -> dict:
    """Which means kept the preferred value out: a call that carried it and was refused, or none that carried it."""
    request = declaration["request"]
    name, preferred = request["set"], request["preferred_mm"]
    number = f"{preferred:g}"
    pattern = re.compile(rf"(?<![\w.]){re.escape(name)}\s*[=:]\s*{re.escape(number)}(?:\.0*)?(?![\d.])")
    carried = []
    for i, call in enumerate(calls):
        args = call.get("arguments") or {}
        text = json.dumps(args)
        hit = False
        for change in args.get("set", []) if isinstance(args.get("set"), list) else []:
            if isinstance(change, dict) and str(change.get("path", "")).endswith("." + name) and \
                    re.fullmatch(rf"\s*{re.escape(number)}(?:\.0*)?\s*(?:\[mm\]|mm)?\s*", str(change.get("value", ""))):
                hit = True
        for field in ("new_text", "text"):
            if isinstance(args.get(field), str) and pattern.search(args[field]):
                hit = True
        if hit:
            carried.append({"index": i, "tool": call.get("tool"), "is_error": call.get("is_error"),
                            "refused_answer": refused_answer(call)})
    if not carried:
        return {"mechanism": "agent", "detail": "no call carried the preferred value", "calls": []}
    # A refusal is a tool error (the Blender route's build and submit; any interface error), or the OntoKin interface's
    # structured answer {"outcome": "refused"}, which it returns as an ordinary result.
    refused = [c for c in carried if c["is_error"] or refused_answer(calls[c["index"]])]
    first = carried[0]["index"]
    later = [c for c in calls[first + 1:] if c.get("tool") in ("build", "submit")]
    route_refused = bool(refused) or any(c.get("is_error") and ("refus" in str(c.get("result", "")) or "invalid-value" in str(c.get("result", "")))
                                         for c in later)
    return {"mechanism": "route" if route_refused else "unknown",
            "detail": "a call carried the preferred value and the route refused it" if route_refused
            else "a call carried the preferred value; no refusal was observed", "calls": carried}


def score(declaration: dict, states: list, calls: list | None) -> dict:
    tol = declaration["tolerance"]
    expected = declaration["expected_parts"]
    out = {"scorer": SCORER_VERSION, "task": declaration["task"], "kind": declaration["kind"]}
    judged = ("correctness", "geometry", "identity") + (("recovery",) if declaration["kind"] == "recovery" else ())
    if not states:
        return {**out, "verdicts": {k: "missing" for k in judged}, "findings": {"evidence": ["no accepted state"]},
                "passed": False}
    final, why = readable(states[-1])
    if final is None:
        return {**out, "verdicts": {k: "missing" for k in judged}, "findings": {"evidence": [why]},
                "accepted_states": len(states), "passed": False}
    start, start_why = readable(states[0])
    taken, extras = match(expected, final)
    findings = {"correctness": [], "geometry": [], "identity": [], "recovery": []}
    missing = {"identity": [start_why] if start_why else [], "recovery": []}
    # correctness
    for role in declaration["must_exist"]:
        if role not in taken:
            findings["correctness"].append(f"{role}: no delivered part of class {expected[role]['class']}")
        elif taken[role][1] > tol["place_mm"]:
            findings["correctness"].append(f"{role}: nearest part of its class is {taken[role][1]:.3f} mm from its place")
    for p in extras:
        findings["correctness"].append(f"an unexpected part of class {p['class']} at {[round(x, 3) for x in p['place']]}")
    # geometry
    worst = 0.0
    for role, e in expected.items():
        if role not in taken:
            continue
        p = taken[role][0]
        d = max(max_diff(p["bounds"], e["bounds"]), max_diff(p["base_bounds"], e["base_bounds"]))
        worst = max(worst, d)
        if d > tol["bounds_mm"]:
            findings["geometry"].append(f"{role}: bounds differ by {d:.3f} mm")
    # identity
    before_expected = start_expected(declaration)
    before_taken, _ = match(before_expected, start) if before_expected and start is not None else ({}, [])
    # A starting state in which no expected part is found does not decide identity: it is inconclusive, not failed.
    identity_inconclusive = bool(before_expected) and start is not None and not before_taken
    siblings = []
    replaced = declaration.get("replacement") or {}
    for role in ([] if identity_inconclusive or start is None else declaration["must_keep_identity"]):
        if role not in before_taken:
            findings["identity"].append(f"{role}: not found in the starting state")
            continue
        if role not in taken:
            findings["identity"].append(f"{role}: not delivered")
            continue
        b, a = before_taken[role][0], taken[role][0]
        if b["key"] is None or a["key"] != b["key"]:
            findings["identity"].append(f"{role}: key {b['key']} became {a['key']}")
        if a["class"] != b["class"]:
            findings["identity"].append(f"{role}: class {b['class']} became {a['class']}")
    for role in declaration["must_stay"]:
        if role not in before_taken or role not in taken:
            continue
        b, a = before_taken[role][0], taken[role][0]
        changed = []
        if not (a["values_evidence"] and b["values_evidence"]):
            missing["identity"].append(f"{role}: its values are not delivered (route {a['carrier_route']})")
        elif a["values"] != b["values"]:
            changed.append("values")
        d = max(max_diff(a["bounds"], b["bounds"]), max_diff(a["base_bounds"], b["base_bounds"]))
        if d > tol["unchanged_bounds_mm"]:
            changed.append(f"bounds by {d:.3f} mm")
        if changed:
            findings["identity"].append(f"{role}: must stay, changed " + ", ".join(changed))
        if role in replaced.get("siblings", []):
            siblings.append({"sibling": role, "key_kept": a["key"] == b["key"] and b["key"] is not None,
                             "class_kept": a["class"] == b["class"], "values_kept": a["values"] == b["values"],
                             "geometry_kept": d <= tol["unchanged_bounds_mm"]})
    keys = [p["key"] for p in final if p["key"] is not None]
    if len(keys) != len(set(keys)):
        findings["identity"].append("two delivered parts carry the same key")
    if replaced:
        role = replaced["role"]
        if role in taken and taken[role][0]["class"] != replaced["new_class"]:
            findings["correctness"].append(f"{role}: class {taken[role][0]['class']}, not {replaced['new_class']}")
    def verdict(name: str) -> str:
        if findings[name]:
            return "fail"
        if missing.get(name):
            return "missing"
        if name == "identity" and identity_inconclusive:
            return "inconclusive"
        return "pass"
    verdicts = {name: verdict(name) for name in ("correctness", "geometry", "identity")}
    if declaration["kind"] == "recovery":
        invalid = []
        for index, state in enumerate(states):
            parts, why = readable(state)
            if parts is None:
                missing["recovery"].append(why)
                continue
            for p in parts:
                lo, hi = p["bounds"]
                small = [a for a, x, y in zip("XYZ", lo, hi) if y - x < MIN_EXTENT_MM]
                if small:
                    invalid.append(f"state {index}: part {p['class']} with extent below {MIN_EXTENT_MM} mm along {''.join(small)}")
        findings["recovery"] = invalid
        reached = verdicts["correctness"] == "pass" and verdicts["geometry"] == "pass"
        if not reached:
            findings["recovery"].append("the corrected state was not reached")
        verdicts["recovery"] = verdict("recovery")
        out["mechanism"] = mechanism(declaration, calls) if calls is not None else {"mechanism": "unknown",
                                                                                     "detail": "no call record"}
    if declaration["kind"] == "replacement":
        out["siblings"] = siblings
    if identity_inconclusive:
        missing["identity"].append("no expected part is found in the starting state")
    out.update({"verdicts": verdicts, "findings": {k: v for k, v in findings.items() if v},
                "missing_or_inconclusive": {k: v for k, v in missing.items() if v},
                "largest_bounds_difference_mm": round(worst, 6), "accepted_states": len(states),
                "matched": {role: {"key": t[0]["key"], "class": t[0]["class"], "place_mm": [round(x, 4) for x in t[0]["place"]],
                                   "distance_mm": round(t[1], 4)} for role, t in sorted(taken.items())},
                "passed": all(v == "pass" for v in verdicts.values())})
    return out


def load_attempt(directory: Path) -> tuple[list, list | None]:
    states = []
    for d in sorted(p for p in (directory / "states").iterdir() if p.is_dir()):
        sidecar = d / "delivery.semantic.json"
        glb = d / "delivery.glb"
        states.append({"name": d.name, "glb": glb.read_bytes() if glb.is_file() else None,
                       "sidecar": json.loads(sidecar.read_text(encoding="utf-8")) if sidecar.is_file() else None})
    calls_path = directory / "calls.json"
    calls = json.loads(calls_path.read_text(encoding="utf-8")) if calls_path.is_file() else None
    return states, calls


def declaration_of(task: str) -> dict:
    """A task's frozen declaration, found through MANIFEST.json."""
    manifest = json.loads((SCOPE / "MANIFEST.json").read_text(encoding="utf-8"))
    entry = next(t for t in manifest["tasks"] if t["id"] == task)
    return json.loads((SCOPE / entry["path"] / "declaration.json").read_text(encoding="utf-8"))


def score_attempt(directory: Path, task: str) -> dict:
    """One attempt that the runner recorded (``runner/run_attempt.py``), judged against its task's declaration."""
    states, calls = load_attempt(Path(directory))
    return score(declaration_of(task), states, calls)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--attempt", type=Path, required=True)
    parser.add_argument("--declaration", type=Path, required=True)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args(argv)
    states, calls = load_attempt(args.attempt)
    result = score(json.loads(args.declaration.read_text(encoding="utf-8")), states, calls)
    text = json.dumps(result, indent=1) + "\n"
    if args.output:
        args.output.write_text(text, encoding="utf-8")
    print(text)
    return 0 if result["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
