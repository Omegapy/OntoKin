"""The admission record of the comparison and its check (C284, TASK-026; REQ-025).

    .venv/bin/python -B docs/engineering/route-comparison-c284/checks/admission.py build
    .venv/bin/python -B docs/engineering/route-comparison-c284/checks/admission.py check [--record FILE]

``build`` writes ``ADMISSION.json`` under an identifier of its own (``C284-ADMISSION-2``, which replaces ``C284-ADMISSION-1`` with the freeze it names): the freeze record with its
SHA-256, each approved scored variant by the SHA-256 of its statement and of its declaration, the host, the model and
client, the limits of a measured attempt, the decision with the statement of what is admitted, the rule for the pilot
in the freeze record's words, the dates of the owner's decisions under REQ-019 and REQ-022, the known limits of the
comparison, and the statement that no measured attempt has started. Admission starts no attempt and authorizes none.

``check`` validates the record against ``FREEZE.json`` and ``MANIFEST.json``: the freeze's SHA-256 and identifier,
every scored variant and its hashes (and no practice case), the limits, the model and client, the rule's words, the
owner's decisions as OWNER-DECISIONS.md records them, every limit that REQ-025 lists, no measured attempt in the
ledger, and that the reviewer's acceptance is either absent or entered alone. Standard library only.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import platform

HERE = Path(__file__).resolve().parent
SCOPE = HERE.parent
ADMISSION_ID = "C284-ADMISSION-2"
SUPERSEDES = {"admission_id": "C284-ADMISSION-1", "why": "it named C284-FREEZE-1, which C284-FREEZE-2 replaces (repair R006)"}
DECISIONS = {"REQ-019": {"answered_utc": "2026-12-06T02:08:11Z", "answer": "Authorize (Recommended)",
                         "what": "the model, client, settings, allowance and ceilings of the practice attempts"},
             "REQ-022": {"answered_utc": "2026-12-06T04:30:18Z", "answer": "Adopt as written (Recommended)",
                         "what": "the complete decision rule (DECISION-RULE.md at c50fddd6), with the construction's tool-call limit kept at 50"}}
# REQ-025's list: each key must be in the record's limits.
REQUIRED_LIMITS = ("routes", "model", "client", "host", "assemblies", "scored_variants", "exporters",
                   "not_settable_or_observable", "openusd", "claims")


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def build() -> dict:
    freeze_path = SCOPE / "FREEZE.json"
    freeze = json.loads(freeze_path.read_text(encoding="utf-8"))
    manifest = json.loads((SCOPE / "MANIFEST.json").read_text(encoding="utf-8"))
    scored = [t for t in manifest["tasks"] if t["set"] == "scored"]
    plan = json.loads((SCOPE / "PILOT-PLAN.json").read_text(encoding="utf-8"))
    settings = freeze["settings"]
    return {
        "schema": "ontokin.c284.admission/1", "admission_id": ADMISSION_ID, "supersedes": SUPERSEDES, "task": "TASK-026", "requirements": ["REQ-025"],
        "freeze": {"record": "FREEZE.json", "freeze_id": freeze["freeze_id"], "sha256": sha256(freeze_path),
                   "built_from": freeze["repository"]["revision_built_from"],
                   "permitted_changes": "FREEZE-CHANGES.json (none at admission)"},
        "approved_scored_variants": [{"task": t["id"], "assembly": t["assembly"], "kind": t["kind"],
                                      "statement_sha256": t["statement_sha256"],
                                      "declaration_sha256": sha256(SCOPE / t["path"] / "declaration.json")} for t in scored],
        "host": {"what": "the owner's Mac (macOS on Apple silicon), the persistent clone, local execution mode",
                 "platform": freeze["tools"]["platform"], "blender": freeze["tools"]["blender"]["version"],
                 "python": freeze["tools"]["python"]["version"]},
        "model": {"model": settings["model"]["value"], "effort": settings["effort"]["value"],
                  "client": f"Claude Code {settings['client_version']['value']}, headless",
                  "login": settings["login"]["value"]},
        "limits_of_a_measured_attempt": settings["limits_of_a_measured_attempt"]["value"],
        "pilot": {"attempts": plan["attempts"], "repetitions": plan["repetitions"], "order": plan["order"],
                  "upper_bound": plan["upper_bound"]},
        "decision": {"admitted": True,
                     "statement": (f"Admitted for measurement: the comparison frozen as {freeze['freeze_id']}, with the ten scored variants listed here, "
                                   "on the host, model, client and settings named here, under the limits of a measured attempt and the pilot plan "
                                   "that the freeze records, judged by the decision rule the owner adopted (DECISION-RULE.md at c50fddd6). "
                                   "Nothing else is admitted: no other version, task, model, client, host or limit."),
                     "starts_nothing": "Admission starts no attempt and authorizes none."},
        "rule_for_the_pilot": freeze["rules"],
        "owner_decisions": DECISIONS,
        "no_measured_attempt": "No measured attempt has started: the ledger (evidence/LEDGER.json) holds only practice attempts.",
        "what_the_pilot_needs": "The pilot needs the owner's selection of it as a task and an authorization of its own: the measured attempts with their ceiling, on the owner's subscription, and the report that the decision rule requires.",
        "limits": {
            "routes": "Two routes only: OntoKin's ontokin.author/0.2 and direct Blender/Python with the prepared design file and parts library.",
            "model": "One model (claude-opus-5-5) at one effort (medium).",
            "client": "One client (Claude Code 2.1.332, headless).",
            "host": "One host (the owner's Mac).",
            "assemblies": "Two assemblies (a workbench and a lamp post), both unfamiliar to the routes' earlier work.",
            "scored_variants": "Ten scored variants (five kinds on each assembly), three repetitions each on each route.",
            "exporters": "The two routes deliver through different exporters (OntoKin's GLB exporter and Blender 5.2.5's glTF exporter), so a difference belongs to the complete workflows, not to the authoring language alone.",
            "not_settable_or_observable": "The method cannot set or observe: the client's additions to a thread (billing header, Agent SDK line, the # Environment message, metadata, the account's email address in a reminder), the client's thinking settings, sampling, the service's serving and the client's internal retries (RECEIVED.md).",
            "openusd": "No OpenUSD-native route was assessed or compared.",
            "claims": "The pilot supports only what the decision rule says (DECISION-RULE.md sections 11 and 13); in particular it cannot show success non-inferiority at 5 points with 30 attempts per route (section 10)."},
        "reviewer_acceptance": None,
        "reviewer_acceptance_note": "Entered when the separate reviewer of REQ-026 has accepted, by a commit that changes nothing else.",
    }


def check(record: dict) -> dict:
    problems = []
    freeze_path = SCOPE / "FREEZE.json"
    freeze = json.loads(freeze_path.read_text(encoding="utf-8"))
    manifest = json.loads((SCOPE / "MANIFEST.json").read_text(encoding="utf-8"))
    ledger = json.loads((SCOPE / "evidence/LEDGER.json").read_text(encoding="utf-8"))
    owner = (SCOPE / "OWNER-DECISIONS.md").read_text(encoding="utf-8")
    if record.get("admission_id") != ADMISSION_ID:
        problems.append("the admission's identifier")
    if record["freeze"]["sha256"] != sha256(freeze_path) or record["freeze"]["freeze_id"] != freeze["freeze_id"]:
        problems.append("the freeze record's SHA-256 or identifier differs")
    scored = {t["id"]: t for t in manifest["tasks"] if t["set"] == "scored"}
    listed = {v["task"]: v for v in record["approved_scored_variants"]}
    if set(listed) != set(scored):
        problems.append(f"the approved variants are not exactly the scored ones: {sorted(set(listed) ^ set(scored))}")
    for task, v in listed.items():
        t = scored.get(task)
        if t is None:
            continue
        if v["statement_sha256"] != t["statement_sha256"] or v["statement_sha256"] != freeze["scored_variants"][task]["statement_sha256"]:
            problems.append(f"{task}: the statement's SHA-256 differs from the manifest or the freeze")
        if v["declaration_sha256"] != sha256(SCOPE / t["path"] / "declaration.json") or \
                freeze["files"].get(f"docs/engineering/route-comparison-c284/{t['path']}/declaration.json") != v["declaration_sha256"]:
            problems.append(f"{task}: the declaration's SHA-256 differs from the file or the freeze")
    if record["limits_of_a_measured_attempt"] != freeze["settings"]["limits_of_a_measured_attempt"]["value"]:
        problems.append("the limits differ from the freeze")
    if record["model"]["model"] != freeze["settings"]["model"]["value"] or record["model"]["effort"] != freeze["settings"]["effort"]["value"]:
        problems.append("the model or effort differs from the freeze")
    if record["rule_for_the_pilot"] != freeze["rules"]:
        problems.append("the rule for the pilot is not in the freeze record's words")
    for req, d in DECISIONS.items():
        if record["owner_decisions"].get(req) != d or d["answer"] not in owner or d["answered_utc"][11:19] not in owner:
            problems.append(f"the owner's decision under {req} is not as OWNER-DECISIONS.md records it")
    missing = [k for k in REQUIRED_LIMITS if not record["limits"].get(k)]
    if missing:
        problems.append(f"limits missing: {missing}")
    measured = [a["id"] for a in ledger["attempts"] if a.get("use") == "measured"]
    if measured:
        problems.append(f"measured attempts exist: {measured}")
    if "Admission starts no attempt" not in record["decision"]["starts_nothing"] or "No measured attempt has started" not in record["no_measured_attempt"]:
        problems.append("the statements that admission starts nothing and that no measured attempt has started")
    if "selection" not in record["what_the_pilot_needs"] or "authorization of its own" not in record["what_the_pilot_needs"]:
        problems.append("the statement of what the pilot needs")
    return {"schema": "ontokin.c284.admission-check/1", "admission_id": record.get("admission_id"),
            "freeze_sha256": sha256(freeze_path), "variants": len(listed), "problems": problems, "valid": not problems,
            "python": platform.python_version()}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("mode", choices=("build", "check"))
    parser.add_argument("--admission", type=Path, default=SCOPE / "ADMISSION.json")
    parser.add_argument("--record", type=Path)
    args = parser.parse_args(argv)
    if args.mode == "build":
        args.admission.write_text(json.dumps(build(), indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    result = check(json.loads(args.admission.read_text(encoding="utf-8")))
    if args.record:
        args.record.write_text(json.dumps(result, indent=1) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=1))
    return 0 if result["valid"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
