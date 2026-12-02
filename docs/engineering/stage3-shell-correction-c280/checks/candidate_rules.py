"""Evaluation of the candidate across-section rules on the focused cases (C280, TASK-009, DEC-006).

    python3 -I -B docs/engineering/stage3-shell-correction-c280/checks/candidate_rules.py --output FILE.json

It imports nothing of ``ontokin``: the profile rule (specification section 4.1 with the bounded knot of
4.6), the across-section rules and every measure are written here. The cases are the committed data of
``tests/parametric_section_cases.py``.

Rules for an interior section that names the option (``INTERIOR`` in the cases):

- ``smooth``: section 4.3, the central tangent ``(C[s+1] - C[s-1]) / 2`` of every control point;
- ``bounded``: section 4.6, the central tangent scaled per coordinate by one factor common to every
  control point of the section (C279's rule, the failure under study);
- ``pointwise``: every control point limited on its own (C279's first form, a control that must show the
  discontinuity along the knots' iso-curves);
- ``knot-group`` (candidate a of DEC-006): one factor per coordinate for each knot's group, the knot and
  its one or two adjacent Bézier handles;
- ``constrained`` (candidate b of DEC-006): for each knot and coordinate, the knot's tangent and the
  across-section change of its profile tangent are the values closest to the smooth rule's for which the
  knot and both handles meet the limit, the knot's tangent settled first.

Rules for an end section that names ``END``: ``one-sided`` (section 4.3, C279's form) and ``square``
(DEC-007 a: the one-sided tangent with its station component set to zero).

The limit of a control point's tangent in one coordinate is section 4.6's: zero when the coordinate is at
a local extreme there (``d0 * d1 <= 0``), otherwise at most three times the shorter neighbouring step, with
the sign of the steps.

Measures for each case and rule:

- ``slopes``: for every judged knot, coordinate (x, y) and interior section through which the coordinate
  changes strictly monotonically, the iso-curve's slope against the station divided by the smaller
  neighbouring chord slope (row O1 asks at least 0.5);
- ``spans``: for every span on which the coordinate changes, the smallest slope magnitude inside the span
  against half the smaller of its end magnitudes, and whether the slope keeps the chord's sign (row O2),
  sampled at 512 parameter steps;
- ``common_knot``: along the iso-curve of every interior knot, the largest angle between the first
  derivatives across the profile of the two patches that meet there, and between their normals;
- ``across_sections``: the largest difference between the across-section derivatives of the two spans
  that meet at a section;
- ``ranges``: the largest excursion of a control point of a column's span beyond the range of the span's
  two end values, coordinate by coordinate (the range guarantee of section 4.6);
- ``level_runs``: the departure of a declared level run from its level;
- ``end``: for a mirrored case, the angle between the limiting normals of the two halves along the end
  section, and the smallest normal length there.
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "tests"))
import parametric_section_cases as cases  # noqa: E402  (pure data)

STEPS = 512


# -- vectors --------------------------------------------------------------------------------------------
def sub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def scale(a, s):
    return tuple(x * s for x in a)


def norm(a):
    return math.sqrt(sum(x * x for x in a))


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def angle(a, b):
    na, nb = norm(a), norm(b)
    if na == 0 or nb == 0:
        return None
    c = max(-1.0, min(1.0, sum(x * y for x, y in zip(a, b)) / (na * nb)))
    return math.degrees(math.acos(c))


def bezier(c, t):
    s = 1 - t
    return tuple(c[0][k] * s * s * s + 3 * c[1][k] * s * s * t + 3 * c[2][k] * s * t * t + c[3][k] * t * t * t
                 for k in range(len(c[0])))


def dbezier(c, t):
    s = 1 - t
    return tuple(3 * (c[1][k] - c[0][k]) * s * s + 6 * (c[2][k] - c[1][k]) * s * t + 3 * (c[3][k] - c[2][k]) * t * t
                 for k in range(len(c[0])))


# -- the profile (section 4.1 with the bounded knot of 4.6) ---------------------------------------------
def knot_limit(t, d0, d1):
    return 0.0 if d0 * d1 <= 0 else math.copysign(min(abs(t), 3 * abs(d0), 3 * abs(d1)), d1)


def profile(points, joints):
    n = len(points)

    def tangents(i):
        p = points[i]
        if i == 0:
            t = sub(points[1], p)
            return t, t
        if i == n - 1:
            t = sub(p, points[n - 2])
            return t, t
        if joints[i] == "sharp":
            return sub(p, points[i - 1]), sub(points[i + 1], p)
        t = scale(sub(points[i + 1], points[i - 1]), 0.5)
        if joints[i] == "bounded":
            d0, d1 = sub(p, points[i - 1]), sub(points[i + 1], p)
            t = tuple(knot_limit(a, b, c) for a, b, c in zip(t, d0, d1))
        return t, t

    out = []
    for i in range(n - 1):
        p0, p1 = points[i], points[i + 1]
        out.append((p0, add(p0, scale(tangents(i)[1], 1 / 3)), sub(p1, scale(tangents(i + 1)[0], 1 / 3)), p1))
    return out


# -- the limit of one column at one section -------------------------------------------------------------
def interval(column, j, c):
    """The allowed interval of the tangent of `column` at interior section j in coordinate c."""
    d0 = column[j][c] - column[j - 1][c]
    d1 = column[j + 1][c] - column[j][c]
    if d0 * d1 <= 0:
        return 0.0, 0.0
    m = min(3 * abs(d0), 3 * abs(d1))
    return (0.0, m) if d1 > 0 else (-m, 0.0)


def central(column, j):
    return scale(sub(column[j + 1], column[j - 1]), 0.5)


def factor(column, j, c):
    """The largest f in [0, 1] for which f times the central tangent meets the limit."""
    t = central(column, j)[c]
    lo, hi = interval(column, j, c)
    if t == 0:
        return 1.0
    if lo == hi == 0.0:
        return 0.0
    return min(1.0, max(abs(lo), abs(hi)) / abs(t))


def clamp(v, lo, hi):
    return max(lo, min(hi, v))


# -- the candidate rules --------------------------------------------------------------------------------
def groups(nseg):
    """Each knot's group: (seg, i) indices of the knot and its adjacent handles. Index 0 of seg k is knot
    k; index 3 of seg k-1 is the same knot."""
    out = []
    for k in range(nseg + 1):
        g = {"index": k, "knot": [], "out": None, "in": None}
        if k < nseg:
            g["knot"].append((k, 0))
            g["out"] = (k, 1)
        if k > 0:
            g["knot"].append((k - 1, 3))
            g["in"] = (k - 1, 2)
        out.append(g)
    return out


def tangents(curves, rule, end_rule, section_joints, knot_joints):
    """Across-section tangents T[(seg, i)][section] under one rule, for every control point."""
    nsec, nseg = len(curves), len(curves[0])
    columns = {(seg, i): [curves[s][seg][i] for s in range(nsec)] for seg in range(nseg) for i in range(4)}
    T = {key: [None] * nsec for key in columns}
    for key, col in columns.items():
        for j in (0, nsec - 1):
            t = sub(col[1], col[0]) if j == 0 else sub(col[-1], col[-2])
            if section_joints[j] == cases.END and end_rule == "square":
                t = (t[0], t[1], 0.0)
            T[key][j] = t
        for j in range(1, nsec - 1):
            T[key][j] = central(col, j)
    for j in range(1, nsec - 1):
        if section_joints[j] != cases.INTERIOR or rule == "smooth":
            continue
        if rule == "bounded":
            f = [min(factor(col, j, c) for col in columns.values()) for c in range(3)]
            for key in columns:
                T[key][j] = tuple(T[key][j][c] * f[c] for c in range(3))
        elif rule == "pointwise":
            for key, col in columns.items():
                T[key][j] = tuple(T[key][j][c] * factor(col, j, c) for c in range(3))
        elif rule == "knot-group":
            for g in groups(nseg):
                members = g["knot"] + [m for m in (g["out"], g["in"]) if m]
                f = [min(factor(columns[m], j, c) for m in members) for c in range(3)]
                for m in members:
                    T[m][j] = tuple(T[m][j][c] * f[c] for c in range(3))
        elif rule == "constrained":
            for g in groups(nseg):
                knot_key = g["knot"][0]
                kc = columns[knot_key]
                handles = [m for m in (g["out"], g["in"]) if m]
                new_knot, new_handles = [], {m: [] for m in handles}
                for c in range(3):
                    sp = central(kc, j)[c]
                    ip = interval(kc, j, c)
                    if len(handles) == 2 and knot_joints[g["index"]] != "sharp":
                        # symmetric handles of a smooth or bounded knot: h+ = P + e, h- = P - e
                        hp, hm = g["out"], g["in"]
                        ap, bp = interval(columns[hp], j, c)
                        am, bm = interval(columns[hm], j, c)
                        lo_p, hi_p = max(ip[0], (ap + am) / 2), min(ip[1], (bp + bm) / 2)
                        tp = clamp(sp, lo_p, hi_p)
                        se = central(columns[hp], j)[c] - sp
                        e = clamp(se, max(ap - tp, tp - bm), min(bp - tp, tp - am))
                        new_knot.append(tp)
                        new_handles[hp].append(tp + e)
                        new_handles[hm].append(tp - e)
                    else:
                        tp = clamp(sp, *ip)
                        new_knot.append(tp)
                        for h in handles:
                            new_handles[h].append(clamp(central(columns[h], j)[c], *interval(columns[h], j, c)))
                for m in g["knot"]:
                    T[m][j] = tuple(new_knot)
                for h in handles:
                    T[h][j] = tuple(new_handles[h])
        else:
            raise ValueError(rule)
    return columns, T


class Surface:
    def __init__(self, recipe, rule, end_rule="one-sided"):
        self.recipe = recipe
        self.sections = recipe["sections"]
        self.names = [s["name"] for s in self.sections]
        knots0 = self.sections[0]["profile"]["knots"]
        self.knots = [k["name"] for k in knots0]
        joints = [k["joint"] for k in knots0]
        self.curves = [profile([(k["position_m"][0], k["position_m"][1], s["station_m"]) for k in s["profile"]["knots"]],
                               joints) for s in self.sections]
        self.nseg = len(self.curves[0])
        self.columns, self.T = tangents(self.curves, rule, end_rule, [s.get("joint") for s in self.sections], joints)

    def net(self, span, seg):
        """net[i][j]: i along the profile, j across the sections."""
        out = []
        for i in range(4):
            c0, c1 = self.curves[span][seg][i], self.curves[span + 1][seg][i]
            t0, t1 = self.T[(seg, i)][span], self.T[(seg, i)][span + 1]
            out.append([c0, add(c0, scale(t0, 1 / 3)), sub(c1, scale(t1, 1 / 3)), c1])
        return out

    def iso(self, k, span):
        seg, i = (k, 0) if k < self.nseg else (k - 1, 3)
        return self.net(span, seg)[i]

    def su(self, span, seg, u, v):
        net = self.net(span, seg)
        return dbezier([bezier(net[i], v) for i in range(4)], u)

    def sv(self, span, seg, u, v):
        net = self.net(span, seg)
        return bezier([dbezier(net[i], v) for i in range(4)], u)


# -- measures -------------------------------------------------------------------------------------------
def measure(case, rule, end_rule="one-sided"):
    recipe = case["loft"]
    s = Surface(recipe, rule, end_rule)
    judged = case["judged"]
    nsec = len(s.sections)
    out = {"slopes": [], "spans": [], "common_knot": [], "across_sections": 0.0, "ranges": 0.0, "level_runs": []}
    for name in judged.get("outline_knots", []):
        k = s.knots.index(name)
        seg, i = (k, 0) if k < s.nseg else (k - 1, 3)
        col = s.columns[(seg, i)]
        for c, axis in ((0, "x"), (1, "y")):
            for j in range(1, nsec - 1):
                d0, d1 = col[j][c] - col[j - 1][c], col[j + 1][c] - col[j][c]
                if d0 * d1 <= 0:
                    continue
                chords = (d0 / (col[j][2] - col[j - 1][2]), d1 / (col[j + 1][2] - col[j][2]))
                t = s.T[(seg, i)][j]
                slope = t[c] / t[2] if t[2] != 0 else math.copysign(math.inf, t[c])
                ref = min(abs(chords[0]), abs(chords[1]))
                handles = [h for h in ((k, 1) if k < s.nseg else None, (k - 1, 2) if k > 0 else None) if h]
                at_extreme = [interval(s.columns[h], j, c) == (0.0, 0.0) or
                              max(abs(v) for v in interval(s.columns[h], j, c)) < 1e-12 for h in handles]
                out["slopes"].append({"knot": name, "axis": axis, "section": s.names[j], "slope": slope,
                                      "chord_slopes": chords, "ratio": slope * math.copysign(1, d1) / ref,
                                      "handles_at_extreme": at_extreme})
            for span in range(nsec - 1):
                d = col[span + 1][c] - col[span][c]
                if d == 0:
                    continue
                piece = s.iso(k, span)
                vals = []
                for n in range(STEPS + 1):
                    dv = dbezier(piece, n / STEPS)
                    vals.append(dv[c] / dv[2] if dv[2] != 0 else math.copysign(math.inf, dv[c]) if dv[c] else 0.0)
                ends = min(abs(vals[0]), abs(vals[-1]))
                low = min(abs(v) for v in vals)
                sign_kept = all(v * d >= 0 for v in vals)
                out["spans"].append({"knot": name, "axis": axis, "span": f"{s.names[span]}-{s.names[span + 1]}",
                                     "smallest": low, "end_magnitudes": (abs(vals[0]), abs(vals[-1])),
                                     "ratio": (low / ends) if ends not in (0, math.inf) else None,
                                     "sign_kept": sign_kept})
    # first derivatives across every interior knot's iso-curve
    for k in range(1, s.nseg):
        worst_d, worst_n = 0.0, 0.0
        for span in range(nsec - 1):
            for n in range(65):
                v = n / 64
                left, right = s.su(span, k - 1, 1.0, v), s.su(span, k, 0.0, v)
                a = angle(left, right)
                nl = cross(left, s.sv(span, k - 1, 1.0, v))
                nr = cross(right, s.sv(span, k, 0.0, v))
                b = angle(nl, nr)
                worst_d = max(worst_d, a or 0.0)
                worst_n = max(worst_n, b or 0.0)
        out["common_knot"].append({"knot": s.knots[k], "derivative_angle_deg": worst_d, "normal_angle_deg": worst_n})
    # across the sections
    for j in range(1, nsec - 1):
        for seg in range(s.nseg):
            for i in range(4):
                a = dbezier(s.net(j - 1, seg)[i], 1.0)
                b = dbezier(s.net(j, seg)[i], 0.0)
                out["across_sections"] = max(out["across_sections"], norm(sub(a, b)))
    # ranges
    for span in range(nsec - 1):
        for seg in range(s.nseg):
            for i in range(4):
                piece = s.net(span, seg)[i]
                for c in range(3):
                    lo, hi = min(piece[0][c], piece[3][c]), max(piece[0][c], piece[3][c])
                    for p in piece[1:3]:
                        out["ranges"] = max(out["ranges"], lo - p[c], p[c] - hi)
    for run in judged.get("level_runs", []):
        k = s.knots.index(run["knot"])
        j0, j1 = s.names.index(run["first"]), s.names.index(run["last"])
        worst = 0.0
        for span in range(j0, j1):
            piece = s.iso(k, span)
            worst = max(worst, max(abs(bezier(piece, n / STEPS)[1] - run["y"]) for n in range(STEPS + 1)))
        out["level_runs"].append({"knot": run["knot"], "departure_m": worst})
    if judged.get("mirrored"):
        j = s.names.index(judged["end_section"])
        span, v = (0, 0.0) if j == 0 else (nsec - 2, 1.0)
        outward = -1.0 if j == 0 else 1.0
        worst, smallest, undefined = 0.0, math.inf, 0
        for seg in range(s.nseg):
            for n in range(65):
                u = n / 64
                nrm = cross(s.su(span, seg, u, v), s.sv(span, seg, u, v))
                smallest = min(smallest, norm(nrm))
                # the mirrored half is the reflection x -> -x with its winding reversed, so its outward
                # normal at the reflected point is (-nx, ny, nz); along the end section the two halves meet
                a = angle(nrm, (-nrm[0], nrm[1], nrm[2]))
                if a is None:
                    undefined += 1
                else:
                    worst = max(worst, a)
        # closing span: every control-point column monotone in each coordinate, and the normal's
        # component along the end's outward direction keeps one sign over the span
        monotone = True
        for seg in range(s.nseg):
            for row in s.net(span, seg):
                for c in range(3):
                    steps = [row[q + 1][c] - row[q][c] for q in range(3)]
                    if any(a * b < 0 for a in steps for b in steps):
                        monotone = False
        signs = set()
        for seg in range(s.nseg):
            for a in range(17):
                for b in range(17):
                    nz = cross(s.su(span, seg, a / 16, b / 16), s.sv(span, seg, a / 16, b / 16))[2] * outward
                    if abs(nz) > 1e-15:
                        signs.add(nz > 0)
        out["end"] = {"rule": end_rule, "angle_between_halves_deg": worst, "smallest_normal_length": smallest,
                      "undefined_points": undefined, "closing_columns_monotone": monotone,
                      "outward_normal_sign_kept": len(signs) == 1,
                      "end_knots_x_m": [k["position_m"][0] for k in s.sections[j]["profile"]["knots"]]}
    out["o1_pass"] = all(r["ratio"] >= 0.5 for r in out["slopes"])
    out["o2_pass"] = all(r["sign_kept"] and (r["ratio"] is None or r["ratio"] >= 0.5) for r in out["spans"])
    out["c1_pass"] = all(r["normal_angle_deg"] <= 0.01 for r in out["common_knot"])
    return out


def summary(result):
    worst_ratio = min((r["ratio"] for r in result["slopes"]), default=None)
    return {"o1_pass": result["o1_pass"], "smallest_o1_ratio": worst_ratio,
            "failing_o1": [{"knot": r["knot"], "axis": r["axis"], "section": r["section"], "ratio": round(r["ratio"], 4),
                            "handles_at_extreme": r["handles_at_extreme"],
                            "kind": "both handles at an extreme (no construction with the shared limit and continuity "
                                    "along the iso-curve keeps a tangent)" if len(r["handles_at_extreme"]) == 2
                                    and all(r["handles_at_extreme"]) else "flattened by the construction"}
                           for r in result["slopes"] if r["ratio"] < 0.5],
            "o2_pass": result["o2_pass"], "c1_pass": result["c1_pass"],
            "largest_normal_angle_at_a_knot_deg": max((r["normal_angle_deg"] for r in result["common_knot"]), default=0.0),
            "across_sections_difference": result["across_sections"], "range_excursion_m": result["ranges"],
            "level_runs": result["level_runs"], **({"end": result["end"]} if "end" in result else {})}


def meets(entry_by_case, rule):
    """Whether a rule meets the judged items of every case (DEC-006, REQ-007): no O1 failure other than the
    infeasible kind, O2, continuity along the knots' iso-curves (0.01 degrees, row T8), no control point
    outside its span's range, level runs level, and for a mirrored case under the square end the halves'
    normals agreeing, no undefined normal, monotone closing columns and the outward normal's sign kept."""
    reasons = []
    for name, entry in entry_by_case.items():
        key = rule
        if f"{rule}+square" in entry["rules"]:
            key = f"{rule}+square"
        r = entry["rules"][key]["summary"]
        other = [f for f in r["failing_o1"] if not f["kind"].startswith("both handles")]
        if other:
            reasons.append(f"{name}: O1 flattened by the construction at {[(f['knot'], f['axis'], f['section']) for f in other]}")
        if not r["o2_pass"]:
            reasons.append(f"{name}: O2")
        if not r["c1_pass"]:
            reasons.append(f"{name}: continuity along a knot's iso-curve ({r['largest_normal_angle_at_a_knot_deg']:.3g} deg)")
        if r["range_excursion_m"] > 1e-12:
            reasons.append(f"{name}: a control point {r['range_excursion_m'] * 1000:.3g} mm outside its span's range")
        if any(x["departure_m"] > 1e-12 for x in r["level_runs"]):
            reasons.append(f"{name}: a level run departs from its level")
        end = r.get("end")
        if end and not (end["angle_between_halves_deg"] <= 0.01 and end["undefined_points"] == 0
                        and end["closing_columns_monotone"] and end["outward_normal_sign_kept"]):
            reasons.append(f"{name}: closing end")
    return not reasons, reasons


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--output", type=Path, required=True, help="the full detail, outside Git")
    parser.add_argument("--evidence", type=Path, help="the compact record of the decision")
    args = parser.parse_args(argv)
    rules = ["smooth", "bounded", "pointwise", "knot-group", "constrained"]
    out = {"schema": "ontokin.c280.candidate-rules/1", "evaluated_by": "candidate_rules.py (imports nothing of ontokin)",
           "cases": {}}
    for case in cases.all_cases():
        entry = {"rh4_item": case.get("rh4_item"), "rules": {}}
        for rule in rules:
            end_rules = ["one-sided", "square"] if case["judged"].get("mirrored") else ["one-sided"]
            for end_rule in end_rules:
                key = rule if end_rule == "one-sided" else f"{rule}+square"
                result = measure(copy.deepcopy(case), rule, end_rule)
                entry["rules"][key] = {"summary": summary(result), "detail": result}
        out["cases"][case["name"]] = entry
    rh4 = next(c for c in cases.all_cases() if c["name"] == "rh4-example")["loft"]
    out["rh4_upper_vertical_tangent_at_s1"] = {rule: Surface(copy.deepcopy(rh4), rule).T[(0, 0)][1][1] for rule in rules}
    text = json.dumps(out, indent=1, default=lambda v: None) + "\n"
    args.output.write_text(text, encoding="utf-8")
    decision = {rule: dict(zip(("meets", "reasons"), meets(out["cases"], rule))) for rule in ("knot-group", "constrained")}
    chosen = "knot-group" if decision["knot-group"]["meets"] else "constrained" if decision["constrained"]["meets"] else None
    controls = {
        "bounded flattens case 1 (REQ-012)": bool(out["cases"]["sloping-beside-flat-run"]["rules"]["bounded"]["summary"]["failing_o1"]),
        "pointwise breaks continuity on case 3 (REQ-012)":
            not out["cases"]["adjoining-patches"]["rules"]["pointwise"]["summary"]["c1_pass"],
        "bounded gives RH4's upper outline a zero vertical tangent at s1": out["rh4_upper_vertical_tangent_at_s1"]["bounded"] == 0.0,
        "the chosen rule does not": chosen is not None and out["rh4_upper_vertical_tangent_at_s1"][chosen] != 0.0,
        "the one-sided end leaves the halves' normals apart on case 4":
            out["cases"]["unequal-spacing-and-end"]["rules"]["constrained"]["summary"]["end"]["angle_between_halves_deg"] > 0.01,
    }
    if args.evidence:
        compact = {"schema": "ontokin.c280.small-cases/1",
                   "script": "docs/engineering/stage3-shell-correction-c280/checks/candidate_rules.py",
                   "cases_module": "tests/parametric_section_cases.py",
                   "full_detail_sha256": hashlib.sha256(text.encode("utf-8")).hexdigest(),
                   "full_detail_location": "outside Git, under the scope's output directory: small-cases/candidates.json",
                   "decision": {"order": ["knot-group", "constrained"], "evaluated": decision, "chosen": chosen,
                                "end_rule": "square"},
                   "controls": controls,
                   "rh4_upper_vertical_tangent_at_s1": out["rh4_upper_vertical_tangent_at_s1"],
                   "cases": {name: {"rh4_item": e["rh4_item"],
                                    "rules": {k: v["summary"] for k, v in e["rules"].items()}}
                             for name, e in out["cases"].items()}}
        args.evidence.write_text(json.dumps(compact, indent=1, default=lambda v: None) + "\n", encoding="utf-8")
    print(json.dumps({"chosen": chosen, "decision": decision, "controls": controls}, indent=1))
    return 0 if chosen and all(controls.values()) else 1


if __name__ == "__main__":
    sys.exit(main())
