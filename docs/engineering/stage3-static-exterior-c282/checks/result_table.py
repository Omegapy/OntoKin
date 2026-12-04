"""Build the one result table of C282 from the evidence files and the session records (TASK-040, REQ-033, REQ-025).

    .venv/bin/python -B docs/engineering/stage3-static-exterior-c282/checks/result_table.py

It writes ``evidence/RESULTS.json`` and ``RESULTS.md``. Every outcome is computed here from a named field of a
named evidence file, and each row lists those fields with the values read. Nothing is copied from a report, a model's
answer or the author's prose. Where a row has a finding, the finding is a separate column and never changes the
outcome. The record names the SHA-256 of every input and carries no time or code revision, so running the script again
on the same inputs gives the same bytes.

The rows (CRITERIA.md sections 1, 5 and 6; NONCAR-TASK.md):

- the eight areas of section 1, each from the checks it names;
- each of the five exercises, from ``EXERCISES.json``;
- the non-car task, from ``NONCAR.json``;
- the required checks (``CHECKS.json``) and the independent review (``review/REVIEW-RESULTS.json``), each "pending" until
  its record exists.

An outcome is ``pass`` when every field it reads holds, ``fail`` when one does not, and ``pending`` when its record
does not exist yet. The gate's decision is the decision record's (DECISION.md), not this table's.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

SCOPE = Path(__file__).resolve().parents[1]
E = SCOPE / "evidence"
JUDGED = "s3-paint-red-055"
INPUTS = ["EXTERIOR-CHECKS.json", "READINESS-RUN-3.json", "SLOT-MEASURES-RUN-3.json", "SLOT-VISIBILITY.json", "CONTROLS.json",
          "EXERCISES.json", "SESSIONS.json", "MEASURES.json", "DESTINATIONS.json", "VIEWS.json", "REGENERATE.json",
          "PRESERVATION.json", "NONCAR.json", "NONCAR-CHECKS.json", "CHECKS.json", "review/REVIEW-RESULTS.json",
          *(f"review/REVIEW-{n}-RESULTS.json" for n in range(2, 6))]


def load(name: str):
    path = E / name
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else None


def digests() -> dict:
    return {n: (hashlib.sha256((E / n).read_bytes()).hexdigest() if (E / n).exists() else None) for n in INPUTS}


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
        outcome = "pending" if self.pending else ("pass" if all(r["holds"] for r in self.reads) else "fail")
        return {"kind": self.kind, "name": self.name, "outcome": outcome, "reads": self.reads,
                "pending_records": self.pending, "findings": self.findings}


def areas(d: dict) -> list:
    checks, readiness, slot3 = d["EXTERIOR-CHECKS.json"], d["READINESS-RUN-3.json"], d["SLOT-MEASURES-RUN-3.json"]
    controls, exercises, sessions = d["CONTROLS.json"], d["EXERCISES.json"], d["SESSIONS.json"]
    measures, dest, views = d["MEASURES.json"], d["DESTINATIONS.json"], d["VIEWS.json"]
    regen, slot, judged = d["REGENERATE.json"], d["SLOT-VISIBILITY.json"], checks["revisions"][JUDGED]
    rows = []

    r = Row("area", "Exterior completeness")
    r.read("EXTERIOR-CHECKS.json", f"revisions.{JUDGED}.identity.nodes", judged["identity"]["nodes"], judged["identity"]["passed"])
    r.read("EXTERIOR-CHECKS.json", f"revisions.{JUDGED}.passed.shape", judged["passed"]["shape"], judged["passed"]["shape"])
    r.read("EXTERIOR-CHECKS.json", f"revisions.{JUDGED}.passed.materials", judged["passed"]["materials"], judged["passed"]["materials"])
    r.read("VIEWS.json", "passed", views["passed"], views["passed"])
    if d.get("review/REVIEW-RESULTS.json") is None:
        r.wait("review/REVIEW-RESULTS.json")
    else:
        verdict = (d["review/REVIEW-RESULTS.json"].get("visual") or {}).get("exterior_completeness")
        r.read("review/REVIEW-RESULTS.json", "visual.exterior_completeness", verdict, verdict == "pass")
    r.note("The views are judged by the rubric (CRITERIA.md section 3): the author's verdicts are in "
           "evidence/VISUAL-ASSESSMENT.md, the reviewer's in its own record; no image passes a numerical row.")
    rows.append(r)

    r = Row("area", "Geometry")
    r.read("EXTERIOR-CHECKS.json", "passed (every row at the nine whole revisions; DL, ID, RS and the delivery checks at all 22)", checks["passed"], checks["passed"])
    r.read("EXTERIOR-CHECKS.json", "order[*].passed: revisions", len(checks["order"]), all(o["passed"] for o in checks["order"]))
    r.read("READINESS-RUN-3.json", "passed.configurations (ten)", readiness["passed"]["configurations"],
           all(readiness["passed"]["configurations"].values()))
    r.read("SLOT-MEASURES-RUN-3.json", "result.candidate_passes_every_framing", slot3["result"]["candidate_passes_every_framing"],
           slot3["result"]["candidate_passes_every_framing"])
    r.read("SLOT-VISIBILITY.json", "passed (six revisions, two framings)", slot["passed"], slot["passed"])
    for name, c in controls["controls"].items():
        r.read("CONTROLS.json", f"controls.{name}.unviolated_passes (the row passes its unviolated copy)",
               c["unviolated_passes"], c["unviolated_passes"])
        r.read("CONTROLS.json", f"controls.{name}.failed (the violated control fails as declared)", c["failed"], c["failed"])
    if not controls["controls"]["SL"]["failed"]:
        r.note("SL's control (the copy without its closure strips) did not fail in both framings at the judged revision "
               "(CONTROLS.json; SLOT-VISIBILITY.json: it shows the slot in the judged framing only). At 2,700 mm the open slot "
               "itself barely shows under these cameras.")
    largest = max((v.get("largest_bound_m") or 0) for v in checks["revisions"].values())
    r.read("EXTERIOR-CHECKS.json", "revisions[*].largest_bound_m (T2, at most 0.001 m)", largest, largest <= 0.001)
    rows.append(r)

    r = Row("area", "Preservation")
    for n, ok in sorted(exercises["passed"].items()):
        r.read("EXERCISES.json", f"passed.{n} (row PR against the declaration)", ok, ok)
    r.read("READINESS-RUN-3.json", "passed.pr_control_fails", readiness["passed"]["pr_control_fails"], readiness["passed"]["pr_control_fails"])
    rows.append(r)

    r = Row("area", "Agent control")
    counts = sessions["counts"]
    r.read("SESSIONS.json", "counts.interventions", counts["interventions"], counts["interventions"] == 0)
    r.read("SESSIONS.json", "counts.every_call_answered", counts["every_call_answered"], counts["every_call_answered"])
    r.read("SESSIONS.json", "counts.adapter_logs_agree", counts["adapter_logs_agree"], counts["adapter_logs_agree"])
    every = all(s["verification"]["every_action_is_an_adapter_tool_call"] for s in sessions["sessions"])
    r.read("SESSIONS.json", "sessions[*].verification.every_action_is_an_adapter_tool_call", every, every)
    served = sorted({s["interface_served_sha256"] for s in sessions["sessions"]})
    r.read("SESSIONS.json", "sessions[*].interface_served_sha256 (one interface)", served, len(served) == 1)
    r.read("SESSIONS.json", "ceiling.used / sessions_authorized", f"{sessions['ceiling']['used']} / {sessions['ceiling']['sessions_authorized']}",
           sessions["ceiling"]["used"] <= sessions["ceiling"]["sessions_authorized"])
    within = []
    for s in sessions["sessions"]:
        usage, ceiling = s["usage_reported_by_client"], s["token_ceilings_checked_afterwards"]
        within.append(usage["output_tokens"] <= ceiling["output"] and usage["cache_read_input_tokens"] <= ceiling["cache_read"]
                      and s["seconds"] <= s["limits"]["time_s"] and len(s["adapter_calls"]) <= s["limits"]["tool_calls"])
    r.read("SESSIONS.json", "sessions[*]: output and cache-read tokens, seconds, tool calls within the session's ceilings", within, all(within))
    rows.append(r)

    r = Row("area", "Delivery")
    for key in ("DL", "delivery:structure", "delivery:normals", "delivery:deviation", "delivery:khronos", "ID"):
        r.read("EXTERIOR-CHECKS.json", f"revisions.{JUDGED}.passed.{key}", judged["passed"][key], judged["passed"][key])
    for dest_name in ("blender", "web", "unreal"):
        r.read("DESTINATIONS.json", f"{dest_name}.passed", dest[dest_name]["passed"], dest[dest_name]["passed"])
    r.read("DESTINATIONS.json", "source_and_glb.glazing_opaque (reported loss: no transparency)", dest["source_and_glb"]["glazing_opaque"], True)
    r.read("DESTINATIONS.json", "source_and_glb.lamps_emit (reported: no emission)", dest["source_and_glb"]["lamps_emit"], True)
    if regen is None:
        r.wait("REGENERATE.json")
    else:
        r.read("REGENERATE.json", "passed (fresh checkout)", regen["passed"], regen["passed"])
        r.read("REGENERATE.json", "c281_at_candidate.passed", regen["c281_at_candidate"]["passed"], regen["c281_at_candidate"]["passed"])
    r.note("The non-car task's deliveries are judged in their own row; they fail T2 on the prepared case's bound.")
    r.note("Unreal's rear capture shows streaks that Blender and the web viewer do not show on the same GLB "
           "(DESTINATIONS.json, unreal.observed).")
    rows.append(r)

    r = Row("area", "Resources")
    for key, value in measures["passed"].items():
        if isinstance(value, bool):
            r.read("MEASURES.json", f"passed.{key}", value, value)
    r.read("MEASURES.json", "passed.largest_request_operations (at most ceiling.max_operations)",
           measures["passed"]["largest_request_operations"], measures["passed"]["largest_request_operations"] <= measures["ceiling"]["max_operations"])
    r.read("MEASURES.json", "passed.largest_request_elapsed_ms (at most ceiling.max_elapsed_ms)",
           measures["passed"]["largest_request_elapsed_ms"], measures["passed"]["largest_request_elapsed_ms"] <= measures["ceiling"]["max_elapsed_ms"])
    rs = all(v["passed"].get("RS tessellation and output", False) for v in checks["revisions"].values())
    r.read("EXTERIOR-CHECKS.json", "revisions[*].passed['RS tessellation and output']", rs, rs)
    r.read("READINESS-RUN-3.json", "passed.build_within_ceiling", readiness["passed"]["build_within_ceiling"], readiness["passed"]["build_within_ceiling"])
    preservation = d["PRESERVATION.json"]
    r.read("PRESERVATION.json", "limits.equal_at_both (no limit raised)", preservation["limits"]["equal_at_both"], preservation["limits"]["equal_at_both"])
    rows.append(r)

    r = Row("area", "Evidence")
    r.read("SESSIONS.json", "counts.sessions", counts["sessions"], counts["sessions"] == len(sessions["sessions"]))
    r.read("SESSIONS.json", "counts.tool_calls", counts["tool_calls"], counts["tool_calls"] == sum(b["tool_calls"] for b in counts["by_session"]))
    for key in ("errors", "refusals", "rejected_candidates", "not_found", "interventions"):
        r.read("SESSIONS.json", f"counts.{key} (listed by call in counts.by_session)", counts[key], True)
    r.read("SESSIONS.json", "archive.verified_against_inventory", sessions["archive"]["verified_against_inventory"],
           sessions["archive"]["verified_against_inventory"])
    same = len({p["sha256"] for p in sessions["archive"]["places"]}) == 1 and len(sessions["archive"]["places"]) == 2
    r.read("SESSIONS.json", "archive.places (two, one SHA-256)", [p["sha256"][:12] for p in sessions["archive"]["places"]], same)
    rows.append(r)

    r = Row("area", "Review")
    review = d.get("review/REVIEW-RESULTS.json")
    if review is None:
        r.wait("review/REVIEW-RESULTS.json")
    else:
        r.read("review/REVIEW-RESULTS.json", "rebuilt_and_reran", review.get("rebuilt_and_reran"), bool(review.get("rebuilt_and_reran")))
        later = [f"review/REVIEW-{n}-RESULTS.json" for n in range(5, 1, -1) if d.get(f"review/REVIEW-{n}-RESULTS.json") is not None]
        second = d[later[0]] if later else None
        if second is None:
            r.read("review/REVIEW-RESULTS.json", "accepts", review.get("accepts"), bool(review.get("accepts")))
            if not review.get("accepts"):
                r.note("The first review's mandatory findings are open until the reviewer reads the answers again "
                       "(review/RESPONSE.md, review/REVIEW-2.md).")
        else:
            r.read("review/REVIEW-RESULTS.json", "accepts (the first review)", review.get("accepts"), True)
            r.read(later[0], "accepts (the last reading of the answers)", second.get("accepts"), bool(second.get("accepts")))
            r.read(later[0], "open_mandatory_findings", second.get("open_mandatory_findings"),
                   not second.get("open_mandatory_findings"))
    rows.append(r)
    return rows


def exercise_rows(d: dict) -> list:
    exercises = d["EXERCISES.json"]
    rows = []
    for i, ex in enumerate(exercises["exercises"]):
        key = str(ex["exercise"])
        r = Row("exercise", f"{key}. {ex['name']}")
        r.read("EXERCISES.json", f"exercises[{i}].passed", ex["passed"], ex["passed"])
        r.read("EXERCISES.json", f"passed.{key}", exercises["passed"][key], exercises["passed"][key])
        if isinstance(ex.get("refusal"), dict):
            ok = ex["refusal"].get("passed", True)
            r.read("EXERCISES.json", f"exercises[{i}].refusal.passed", ok, ok)
        r.read("EXERCISES.json", f"exercises[{i}].counts_toward_two_structural_successes",
               ex["counts_toward_two_structural_successes"], True)
        if ex.get("names"):
            r.note("judged under the model's names for the successors (EXERCISES.md, finding 1)")
        if ex.get("request_differences"):
            r.note("the model's requests differ from the declared ones in form; the result is judged from the store "
                   "(EXERCISES.md, findings)")
        rows.append(r)
    r = Row("exercise", "Two structural successes (REQ-020)")
    r.read("EXERCISES.json", "structural_successes", exercises["structural_successes"], len(exercises["structural_successes"]) >= 2)
    r.read("EXERCISES.json", "two_structural_successes", exercises["two_structural_successes"], exercises["two_structural_successes"])
    rows.append(r)
    return rows


def noncar_row(d: dict) -> list:
    n = d["NONCAR.json"]
    r = Row("non-car", "The instrument enclosure (session 5)")
    for key, value in n["passed"].items():
        r.read("NONCAR.json", f"passed.{key}", value, value)
    bounds = {k: max((reg.get("bound_m") or 0) for reg in v["deviation_bound"]["regions"])
              for k, v in d["NONCAR-CHECKS.json"]["revisions"].items()}
    r.read("NONCAR-CHECKS.json", "revisions[*].deviation_bound.regions: largest bound_m (T2, at most 0.001 m)", bounds,
           max(bounds.values()) <= 0.001)
    r.note("A transfer check on one small object. T2 fails on the prepared case's bound (NONCAR.md).")
    return [r]


def check_rows(d: dict) -> list:
    r = Row("checks", "The required checks (TASK-039)")
    checks = d.get("CHECKS.json")
    if checks is None:
        r.wait("CHECKS.json")
    else:
        verdict = (checks.get("baseline") or {}).get("no_new_or_worsened_failure")
        r.read("CHECKS.json", "baseline.no_new_or_worsened_failure", verdict, bool(verdict))
        for other in checks.get("other_checks_at_the_candidate", []):
            if other.get("superseded_by"):
                later = next((o for o in checks.get("other_checks_at_the_candidate", [])
                              if o["name"] == other["superseded_by"]), None)
                r.read("CHECKS.json", f"other_checks_at_the_candidate[{other['name']}].result (superseded by "
                       f"{other['superseded_by']}, which must exist and pass)", other["result"],
                       later is not None and later.get("result") == "passed")
            else:
                r.read("CHECKS.json", f"other_checks_at_the_candidate[{other['name']}].result", other["result"],
                       other["result"] == "passed")
    return [r]


def markdown(record: dict) -> str:
    lines = ["# C282: the result table", "",
             "Generated by [checks/result_table.py](checks/result_table.py) from the evidence files; the same table is "
             "[evidence/RESULTS.json](evidence/RESULTS.json). Do not edit it by hand. Each outcome comes from the fields "
             "listed in its row; a finding stands apart and changes no outcome. The gate's decision is DECISION.md's.", "",
             "| Kind | Row | Outcome | Evidence: file, field = value | Findings |", "| --- | --- | --- | --- | --- |"]
    for row in record["rows"]:
        reads = "<br>".join(f"`{x['file']}` {x['field']} = `{json.dumps(x['value'])}`{'' if x['holds'] else ' **(fails)**'}"
                            for x in row["reads"])
        if row["pending_records"]:
            reads = (reads + "<br>" if reads else "") + "waiting for " + ", ".join(f"`{p}`" for p in row["pending_records"])
        lines.append(f"| {row['kind']} | {row['name']} | **{row['outcome']}** | {reads} | {'<br>'.join(row['findings'])} |")
    lines += ["", "Inputs (SHA-256):", ""]
    lines += [f"- `evidence/{k}`: `{v}`" if v else f"- `evidence/{k}`: not yet written" for k, v in record["inputs"].items()]
    return "\n".join(lines) + "\n"


def main() -> int:
    d = {n: load(n) for n in INPUTS}
    rows = areas(d) + exercise_rows(d) + noncar_row(d) + check_rows(d)
    record = {"schema": "ontokin.c282.results/1", "task": "TASK-040",
              "statement": "outcomes computed from evidence fields; explanations stand apart and change no outcome",
              "inputs": digests(), "rows": [r.record() for r in rows]}
    text = json.dumps(record, indent=1) + "\n"
    if "/Users/" in text:
        raise SystemExit("a home-directory path would be recorded")
    (E / "RESULTS.json").write_text(text, encoding="utf-8")
    (SCOPE / "RESULTS.md").write_text(markdown(record), encoding="utf-8")
    for row in record["rows"]:
        print(f"{row['outcome']:8} {row['kind']:9} {row['name']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
