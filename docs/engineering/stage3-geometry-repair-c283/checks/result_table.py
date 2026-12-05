"""Build the one result table of C283 from the evidence files and the session records (TASK-039, REQ-026).

    .venv/bin/python -B docs/engineering/stage3-geometry-repair-c283/checks/result_table.py

This scope's adaptation of C282's ``checks/result_table.py`` (which keeps its bytes). It writes ``evidence/RESULTS.json``
and ``RESULTS.md``. Every outcome is computed here from a named field of a named evidence file, and each row lists those
fields with the values read. Nothing is copied from a report, a model's answer or the author's prose. A finding stands
apart in its own column and never changes an outcome. The record names the SHA-256 of every input and carries no time
or code revision, so running the script again on the same inputs gives the same bytes.

The rows (CRITERIA.md sections 1, 4, 5 and 6; NONCAR-TASK.md):

- the eight areas of section 1, each from the checks it names;
- each of the five exercises and the count of structural successes, from ``EXERCISES.json`` and the result checks'
  ``tasks``;
- the non-car task, from ``NONCAR.json`` and the result checks' enclosure revisions;
- the two evaluations of the coverage matrix (REQ-007): ``COVERAGE-READINESS.json`` and ``COVERAGE-JUDGED.json``;
- the required checks (``CHECKS.json``) and the independent review (``review/REVIEW-RESULTS.json`` and its later
  readings), each "pending" until its record exists.

A second table, ``where_each_row_ran``, gives for each of the criteria record's rows the accepted revisions of the
judged sessions at which it passed, failed, was inconclusive or did not apply (with the reason), so that no row is
said to have run where it did not (C282's table said that every row ran at all accepted revisions).

An outcome is ``pass`` when every field it reads holds, ``fail`` when one does not, and ``pending`` when its record does
not exist yet. A field whose state is missing, skipped or inconclusive does not hold. The gate's decision is the
decision record's (DECISION.md), not this table's.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

SCOPE = Path(__file__).resolve().parents[1]
E = SCOPE / "evidence"
INPUTS = ["RESULT-CHECKS.json", "READINESS-SEQUENCE.json", "CONTROLS.json", "EXERCISES.json", "NONCAR.json",
          "SESSIONS.json", "DESTINATIONS.json", "VIEWS.json", "RESULT-VIEWS.json", "CLOSING-VIEWS-JUDGED.json",
          "REVISIONS.json", "REGENERATE.json", "PRESERVATION.json", "COVERAGE-READINESS.json", "COVERAGE-JUDGED.json",
          "CHECKS.json", "FREEZE.json", "EFFORT.json", "review/REVIEW-RESULTS.json",
          *(f"review/REVIEW-{n}-RESULTS.json" for n in range(2, 6))]


def load(name: str):
    path = E / name
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else None


def digests() -> dict:
    return {n: (hashlib.sha256((E / n).read_bytes()).hexdigest() if (E / n).exists() else None) for n in INPUTS}


def state(value) -> str:
    """A row value's state: passed, failed, skipped, inconclusive, not applicable or missing."""
    if value is None:
        return "missing"
    if isinstance(value, str):
        return "not applicable" if value.startswith("not applicable") else value
    if isinstance(value, dict):
        r = value.get("result")
        if isinstance(r, str):
            return "not applicable" if r.startswith("not applicable") else r
        if "passed" in value:
            return "passed" if value["passed"] else "failed"
    if value is True:
        return "passed"
    if value is False:
        return "failed"
    return "inconclusive"


class Row:
    def __init__(self, kind: str, name: str):
        self.kind, self.name, self.reads, self.findings, self.pending = kind, name, [], [], []

    def read(self, file: str, field: str, value, holds: bool) -> None:
        self.reads.append({"file": f"evidence/{file}", "field": field, "value": value, "holds": bool(holds)})

    def wait(self, file: str) -> None:
        self.pending.append(f"evidence/{file}")

    def note(self, text: str) -> None:
        self.findings.append(text)

    def record(self) -> dict:
        outcome = "pending" if self.pending else ("pass" if self.reads and all(r["holds"] for r in self.reads) else "fail")
        return {"kind": self.kind, "name": self.name, "outcome": outcome, "reads": self.reads,
                "pending_records": self.pending, "findings": self.findings}


def where_each_row_ran(checks: dict) -> dict:
    """For each row: the accepted car revisions by state, and the enclosure's revisions by state."""
    out = {}
    for label, revisions in (("car", checks["revisions"]), ("enclosure", checks["enclosure_revisions"])):
        for n, (rev, entry) in enumerate(revisions.items()):
            for code, value in entry["rows"].items():
                s = state(value)
                row = out.setdefault(f"{label}:{code}", {"passed": [], "failed": [], "inconclusive": [], "skipped": [],
                                                         "missing": [], "not applicable": [], "reasons": {}})
                row.setdefault(s, []).append(n)
                if s == "not applicable":
                    reason = (value if isinstance(value, str) else value.get("result", ""))[len("not applicable:"):].strip()
                    row["reasons"].setdefault(reason, []).append(n)
    return out


def held(table: dict, prefix: str) -> tuple[dict, bool]:
    """Every row of a project: its counts, and whether none failed, was inconclusive, skipped or missing."""
    counts = {k: {s: len(v[s]) for s in ("passed", "failed", "inconclusive", "skipped", "missing", "not applicable")}
              for k, v in table.items() if k.startswith(prefix)}
    ok = all(c["failed"] == c["inconclusive"] == c["skipped"] == c["missing"] == 0 and c["passed"] > 0 for c in counts.values())
    return counts, ok


def review_rows(d: dict, r: Row, area_key: str | None = None) -> None:
    review = d.get("review/REVIEW-RESULTS.json")
    if review is None:
        r.wait("review/REVIEW-RESULTS.json")
        return
    later = [f"review/REVIEW-{n}-RESULTS.json" for n in range(5, 1, -1) if d.get(f"review/REVIEW-{n}-RESULTS.json") is not None]
    last_name = later[0] if later else "review/REVIEW-RESULTS.json"
    last = d[last_name]
    if area_key is None:
        r.read("review/REVIEW-RESULTS.json", "rebuilt_and_reran", review.get("rebuilt_and_reran"), bool(review.get("rebuilt_and_reran")))
        r.read(last_name, "accepts", last.get("accepts"), bool(last.get("accepts")))
        r.read(last_name, "open_mandatory_findings", last.get("open_mandatory_findings"), not last.get("open_mandatory_findings"))
    else:
        verdict = (last.get("areas") or review.get("areas") or {}).get(area_key)
        r.read(last_name, f"areas.{area_key} (the reviewer's verdict)", verdict, verdict == "pass")


def areas(d: dict, table: dict) -> list:
    checks, seq, controls = d["RESULT-CHECKS.json"], d["READINESS-SEQUENCE.json"], d["CONTROLS.json"]
    exercises, sessions, dest = d["EXERCISES.json"], d["SESSIONS.json"], d["DESTINATIONS.json"]
    views, reading, revisions = d["VIEWS.json"], d["RESULT-VIEWS.json"], d["REVISIONS.json"]
    judged = checks["revisions"][revisions["paint"]]
    rows = []

    r = Row("area", "Exterior completeness")
    r.read("RESULT-CHECKS.json", "tasks.1 (the construction: every component placed by the model, every row at its last revision)",
           state(checks["tasks"]["1"]), state(checks["tasks"]["1"]) == "passed")
    r.read("RESULT-CHECKS.json", "revisions[paint].placed", {k: len(v) for k, v in judged["placed"].items()},
           judged["kind"] == "complete")
    r.read("VIEWS.json", "passed (bindings, one framing per pair, Blender's import check)", views["passed"], views["passed"])
    r.read("RESULT-VIEWS.json", "reading.result (the Director's reading, VISUAL-ASSESSMENT.md)",
           reading["reading"]["result"], reading["reading"]["result"] == "passed")
    review_rows(d, r, "exterior_completeness")
    rows.append(r)

    r = Row("area", "Geometry")
    counts, ok = held(table, "car:")
    r.read("RESULT-CHECKS.json", "revisions[*].rows (every row at every accepted car revision; where_each_row_ran)",
           {k: v for k, v in counts.items() if v["failed"] or v["inconclusive"] or v["missing"] or v["skipped"]} or "none failed",
           ok)
    configs = {name: all(state(v) in ("passed", "not applicable") for v in c["rows"].values())
               for name, c in seq["configurations"].items()}
    r.read("READINESS-SEQUENCE.json", "configurations[*].rows (the eleven configurations of section 7)", configs, all(configs.values()))
    for name, c in controls["controls"].items():
        r.read("CONTROLS.json", f"controls.{name}: unviolated_passes and failed (at the judged revision)",
               [c.get("unviolated_passes"), c.get("failed")], bool(c.get("unviolated_passes")) and bool(c.get("failed")))
    cb = seq["configurations"]["ex3"].get("controls", {}).get("CB")
    r.read("READINESS-SEQUENCE.json", "configurations.ex3.controls.CB (CB's control)", state(cb), state(cb) == "passed")
    judged_cb = [state(v["closing"]["controls"]["CB"]) for v in checks["revisions"].values() if v.get("closing")]
    r.read("RESULT-CHECKS.json", "revisions[*].closing.controls.CB (CB's control at each whole revision of the judged sessions)",
           f"{judged_cb.count('passed')} passed of {len(judged_cb)}", bool(judged_cb) and all(x == "passed" for x in judged_cb))
    closing = d["CLOSING-VIEWS-JUDGED.json"]
    s = closing["sets"]["paint"] if "sets" in closing else closing
    detail = {v: e["verdict"]["result"] for v, e in s["views"].items() if e["judged"]}
    r.read("CLOSING-VIEWS-JUDGED.json", "views[judged].verdict.result (CV's three detail framings)", detail,
           all(v == "passed" for v in detail.values()))
    review_rows(d, r, "geometry")
    rows.append(r)

    r = Row("area", "Preservation")
    for n, ok in sorted(exercises["passed"].items()):
        r.read("EXERCISES.json", f"passed.{n} (row PR against the declaration)", ok, ok)
    r.read("CONTROLS.json", "controls.PR.failed (PR's control fails as declared)", controls["controls"]["PR"].get("failed"),
           bool(controls["controls"]["PR"].get("failed")))
    r.note("Judged under the owner's decision of 2026-12-05 on the exercise judge's part names (OWNER-DECISIONS.md); "
           "the frozen judge's record, all five failed on the part's name, is EXERCISES-FROZEN-JUDGE.json.")
    review_rows(d, r, "preservation")
    rows.append(r)

    r = Row("area", "Agent control")
    counts_s = sessions["counts"]
    r.read("SESSIONS.json", "counts.interventions", counts_s["interventions"], counts_s["interventions"] == 0)
    r.read("SESSIONS.json", "counts.every_call_answered", counts_s["every_call_answered"], counts_s["every_call_answered"])
    r.read("SESSIONS.json", "counts.adapter_logs_agree", counts_s["adapter_logs_agree"], counts_s["adapter_logs_agree"])
    every = all(s["verification"]["every_action_is_an_adapter_tool_call"] for s in sessions["sessions"])
    r.read("SESSIONS.json", "sessions[*].verification.every_action_is_an_adapter_tool_call", every, every)
    served = sorted({s["interface_served_sha256"] for s in sessions["sessions"]})
    r.read("SESSIONS.json", "sessions[*].interface_served_sha256 (one interface)", served, len(served) == 1)
    within = [bool(s["within_ceilings"]) for s in sessions["sessions"]]
    r.read("SESSIONS.json", "sessions[*].within_ceilings", within, all(within))
    r.read("SESSIONS.json", "ceiling.used / sessions_authorized",
           f"{sessions['ceiling'].get('used')} / {sessions['ceiling'].get('sessions_authorized')}",
           (sessions["ceiling"].get("used") or 0) <= (sessions["ceiling"].get("sessions_authorized") or 0))
    review_rows(d, r, "agent_control")
    rows.append(r)

    r = Row("area", "Delivery")
    for code in ("DL", "ID", "T2", "T6", "T8", "T9", "MT"):
        c = table.get(f"car:{code}", {})
        ok = not (c.get("failed") or c.get("inconclusive") or c.get("missing") or c.get("skipped")) and bool(c.get("passed"))
        r.read("RESULT-CHECKS.json", f"revisions[*].rows.{code} (accepted car revisions passed / not applicable)",
               f"{len(c.get('passed', []))} / {len(c.get('not applicable', []))}", ok)
    for dest_name in ("blender", "web", "unreal"):
        for obs in ("extents", "identities", "material_factors", "glazing_and_lamps"):
            v = state(dest[dest_name].get(obs))
            r.read("DESTINATIONS.json", f"{dest_name}.{obs}", v, v == "passed")
    regen = d.get("REGENERATE.json")
    if regen is None:
        r.wait("REGENERATE.json")
    else:
        r.read("REGENERATE.json", "passed (a fresh checkout)", regen["passed"], regen["passed"])
    r.note("Unreal's rear capture shows streaks that Blender and the web viewer do not show on the same GLB "
           "(DESTINATIONS.json, unreal.glazing_and_lamps.observed), as in C280 to C282.")
    review_rows(d, r, "delivery")
    rows.append(r)

    r = Row("area", "Resources")
    c = table.get("car:RS", {})
    ok = not (c.get("failed") or c.get("inconclusive") or c.get("missing")) and bool(c.get("passed"))
    r.read("RESULT-CHECKS.json", "revisions[*].rows.RS (each request within 100,000 operations and 30,000 ms; each revision within its limits)",
           f"{len(c.get('passed', []))} passed of {sum(len(c.get(s, [])) for s in ('passed', 'failed', 'inconclusive', 'missing', 'skipped', 'not applicable'))}", ok)
    c = table.get("enclosure:RS", {})
    ok = not (c.get("failed") or c.get("inconclusive") or c.get("missing")) and bool(c.get("passed"))
    r.read("RESULT-CHECKS.json", "enclosure_revisions[*].rows.RS", f"{len(c.get('passed', []))} passed", ok)
    r.read("READINESS-SEQUENCE.json", "resources", state(seq["resources"]), state(seq["resources"]) == "passed")
    preservation = d.get("PRESERVATION.json")
    if preservation is None:
        r.wait("PRESERVATION.json")
    else:
        eq = (preservation.get("limits") or {}).get("equal_at_both")
        r.read("PRESERVATION.json", "limits.equal_at_both (no limit raised)", eq, bool(eq))
    review_rows(d, r, "resources")
    rows.append(r)

    r = Row("area", "Evidence")
    r.read("SESSIONS.json", "counts.sessions", counts_s["sessions"], counts_s["sessions"] == len(sessions["sessions"]))
    r.read("SESSIONS.json", "counts.tool_calls", counts_s["tool_calls"],
           counts_s["tool_calls"] == sum(b["tool_calls"] for b in counts_s["by_session"]))
    for key in ("errors", "refusals", "rejected_candidates", "not_found", "interventions"):
        r.read("SESSIONS.json", f"counts.{key} (listed by call in counts.by_session)", counts_s[key], True)
    archive = sessions["archive"]
    r.read("SESSIONS.json", "archive.verified_against_inventory", archive["verified_against_inventory"],
           archive["verified_against_inventory"])
    same = len({p["sha256"] for p in archive["places"]}) == 1 and len(archive["places"]) == 2
    r.read("SESSIONS.json", "archive.places (two, one SHA-256)", [p["sha256"][:12] for p in archive["places"]], same)
    judged_cov = d.get("COVERAGE-JUDGED.json")
    if judged_cov is None:
        r.wait("COVERAGE-JUDGED.json")
    else:
        r.read("COVERAGE-JUDGED.json", "result (the second evaluation of the matrix)", judged_cov["result"],
               judged_cov["result"] == "passed")
    review_rows(d, r, "evidence")
    rows.append(r)

    r = Row("area", "Review")
    review_rows(d, r)
    rows.append(r)
    return rows


def exercise_rows(d: dict) -> list:
    exercises, checks = d["EXERCISES.json"], d["RESULT-CHECKS.json"]
    rows = []
    for i, ex in enumerate(exercises["exercises"]):
        key = str(ex["exercise"])
        r = Row("exercise", f"{key}. {ex['name']}")
        r.read("EXERCISES.json", f"exercises[{i}].passed", ex["passed"], ex["passed"])
        t = state(checks["tasks"].get(str(int(key) + 1)))
        r.read("RESULT-CHECKS.json", f"tasks.{int(key) + 1} (the exercise's declared outcome, with its revisions' rows)", t, t == "passed")
        rows.append(r)
    r = Row("exercise", "Two structural successes (REQ-021)")
    r.read("EXERCISES.json", "structural_successes", exercises["structural_successes"], len(exercises["structural_successes"]) >= 2)
    r.read("EXERCISES.json", "two_structural_successes", exercises["two_structural_successes"], exercises["two_structural_successes"])
    rows.append(r)
    return rows


def noncar_row(d: dict, table: dict) -> list:
    n, checks = d["NONCAR.json"], d["RESULT-CHECKS.json"]
    r = Row("non-car", "The instrument enclosure (session 5)")
    for key, value in n["passed"].items():
        r.read("NONCAR.json", f"passed.{key}", value, value)
    counts, ok = held(table, "enclosure:")
    r.read("RESULT-CHECKS.json", "enclosure_revisions[*].rows (T2, GLB, normals, khronos, RS at every accepted revision)",
           {k: v["passed"] for k, v in counts.items()}, ok)
    t = state(checks["tasks"].get("7"))
    r.read("RESULT-CHECKS.json", "tasks.7", t, t == "passed")
    r.note("A transfer check on one small object; no general support is claimed from it (NONCAR-TASK.md).")
    return [r]


def coverage_rows(d: dict) -> list:
    rows = []
    for name, what in (("COVERAGE-READINESS.json", "first evaluation, before any session"),
                       ("COVERAGE-JUDGED.json", "second evaluation, on every accepted revision of the judged sessions")):
        r = Row("matrix", f"The coverage matrix: {what} (REQ-007)")
        data = d.get(name)
        if data is None:
            r.wait(name)
        else:
            r.read(name, "counts", data["counts"], True)
            r.read(name, "result", data["result"], data["result"] == "passed")
        rows.append(r)
    return rows


def check_rows(d: dict) -> list:
    r = Row("checks", "The required checks (TASK-038)")
    checks = d.get("CHECKS.json")
    if checks is None:
        r.wait("CHECKS.json")
    else:
        for key in ("full", "notices"):
            v = state(checks.get(key))
            r.read("CHECKS.json", key, v, v == "passed")
        for other in checks.get("other_checks_at_the_candidate", []):
            r.read("CHECKS.json", f"other_checks_at_the_candidate[{other['name']}].result", other["result"],
                   other["result"] == "passed")
    return [r]


def markdown(record: dict) -> str:
    lines = ["# C283: the result table", "",
             "Generated by [checks/result_table.py](checks/result_table.py) from the evidence files; the same table is "
             "[evidence/RESULTS.json](evidence/RESULTS.json). Do not edit it by hand. Each outcome comes from the fields "
             "listed in its row; a finding stands apart and changes no outcome. The gate's decision is DECISION.md's.", "",
             "| Kind | Row | Outcome | Evidence: file, field = value | Findings |", "| --- | --- | --- | --- | --- |"]
    for row in record["rows"]:
        reads = "<br>".join(f"`{x['file']}` {x['field']} = `{json.dumps(x['value'])}`{'' if x['holds'] else ' **(does not hold)**'}"
                            for x in row["reads"])
        if row["pending_records"]:
            reads = (reads + "<br>" if reads else "") + "waiting for " + ", ".join(f"`{p}`" for p in row["pending_records"])
        lines.append(f"| {row['kind']} | {row['name']} | **{row['outcome']}** | {reads} | {'<br>'.join(row['findings'])} |")
    lines += ["", "## Where each row ran", "",
              "The accepted revisions of the judged sessions, numbered in the order of the accepted requests "
              "(`RESULT-CHECKS.json`, `revisions` and `enclosure_revisions`).", "",
              "| Row | Passed at | Did not apply at (reason) | Failed, inconclusive, skipped or missing at |", "| --- | --- | --- | --- |"]
    for code, row in record["where_each_row_ran"].items():
        bad = row["failed"] + row["inconclusive"] + row["skipped"] + row["missing"]
        reasons = "; ".join(f"{ranges(v)} ({k})" for k, v in row["reasons"].items())
        lines.append(f"| {code} | {ranges(row['passed']) or 'none'} | {reasons or 'none'} | {ranges(sorted(bad)) or 'none'} |")
    lines += ["", "Inputs (SHA-256):", ""]
    lines += [f"- `evidence/{k}`: `{v}`" if v else f"- `evidence/{k}`: not yet written" for k, v in record["inputs"].items()]
    return "\n".join(lines) + "\n"


def ranges(numbers: list) -> str:
    out, numbers = [], sorted(numbers)
    for n in numbers:
        if out and n == out[-1][1] + 1:
            out[-1][1] = n
        else:
            out.append([n, n])
    return ", ".join(f"{a}" if a == b else f"{a}–{b}" for a, b in out)


def main() -> int:
    d = {n: load(n) for n in INPUTS}
    table = where_each_row_ran(d["RESULT-CHECKS.json"])
    rows = areas(d, table) + exercise_rows(d) + noncar_row(d, table) + coverage_rows(d) + check_rows(d)
    record = {"schema": "ontokin.c283.results/1", "task": "TASK-039",
              "statement": "outcomes computed from evidence fields; findings stand apart and change no outcome",
              "inputs": digests(), "rows": [r.record() for r in rows], "where_each_row_ran": table}
    text = json.dumps(record, indent=1) + "\n"
    if "/Users/" in text or "/Volumes/" in text:
        raise SystemExit("a machine path would be recorded")
    (E / "RESULTS.json").write_text(text, encoding="utf-8")
    (SCOPE / "RESULTS.md").write_text(markdown(record), encoding="utf-8")
    for row in record["rows"]:
        print(f"{row['outcome']:8} {row['kind']:9} {row['name']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
