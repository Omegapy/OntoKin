#!/usr/bin/env python3
"""The rehearsal of the frozen analysis on a ledger in the driver's form (TASK-009; REQ-015, REQ-016).

    TMPDIR=... .venv/bin/python -B docs/engineering/measured-pilot-c285/checks/rehearse_analysis.py \
        --attempts ../../OntoKin-local/c284/attempts --work ../../OntoKin-local/c285/rehearsal \
        --record docs/engineering/measured-pilot-c285/evidence/ANALYSIS-REHEARSAL.json

From C284's ledger (``evidence/LEDGER.json``, read and never changed) it writes three ledgers into ``--work``, a new
directory outside the checkout:

* ``c284-form.json``: C284's ledger with its attempts cut to the 20 practice attempts P01 to P20 (the two reviewer
  attempts R01 and R02 left out), every entry unchanged;
* ``driver-form.json``: the same 20 attempts in the form that ``driver/run_sequence.py`` writes (``ontokin.c285.ledger/1``),
  with use ``practice`` in place of ``measured`` (the frozen analysis reads entries whose use is not ``measured`` under
  ``--label practice``) and each entry's repetition set to 1;
* ``driver-form-repetition.json``: the driver's form with one attempt's repetition set to 2 (P04, WB-P2 on the OntoKin
  route), so that its pair no longer forms.

It runs the frozen analysis (C284's ``analysis/analyze.py``, unchanged) with ``--label practice`` on each and compares
the tables. The first two must give the same tables; the third must differ, and only where a repetition shows.
It prints the comparison only.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
SCOPE = HERE.parent
ROOT = SCOPE.parents[2]
C284 = ROOT / "docs/engineering/route-comparison-c284"
ANALYZE = C284 / "analysis/analyze.py"
PRACTICE = [f"P{n:02d}" for n in range(1, 21)]
CHANGED = "P04"


def kinds() -> dict:
    return {t["id"]: t["kind"] for t in json.loads((C284 / "MANIFEST.json").read_text(encoding="utf-8"))["tasks"]
            if t["set"] == "practice"}


def driver_form(c284: dict) -> dict:
    kind = kinds()
    launches, attempts = [], []
    for n, e in enumerate([e for e in c284["attempts"] if e["id"] in PRACTICE], start=1):
        name = Path(e["output"]).name
        common = {"id": e["id"], "use": "practice", "slot": n, "task": e["task"], "kind": kind[e["task"]],
                  "route": e["route"], "repetition": 1, "output": name, "launched_utc": e["launched_utc"],
                  "ended_utc": e["ended_utc"], "runner_exit": e["runner_exit"]}
        launches.append(common | {"second_copy": name, "started": True, "end": e["end"],
                                  "successful": e.get("successful"), "counted_tokens": e["counted_tokens"],
                                  "seconds": e["seconds"]})
        attempts.append({k: common.get(k) for k in ("id", "use", "output", "repetition", "slot", "task", "kind",
                                                    "route", "launched_utc", "ended_utc", "runner_exit")}
                        | {"end": e["end"], "successful": e.get("successful"), "counted_tokens": e["counted_tokens"],
                           "seconds": e["seconds"], "second_copy_agrees": True})
    return {"schema": "ontokin.c285.ledger/1",
            "record": "C285 rehearsal: C284's 20 practice attempts in the driver's form (not a ledger of launches)",
            "mode": "rehearsal", "authorization": None,
            "authorized": {"measured": 0, "further_launches": 0, "launch_check": 0},
            "sequence_sha256": None, "launches": launches, "attempts": attempts, "launches_without_attempt": [],
            "started_without_records": [], "stops": [], "resumes": [], "freeze_checks": []}


def analyze(ledger: Path, attempts: Path, out: Path) -> dict:
    done = subprocess.run([sys.executable, "-B", str(ANALYZE), "--label", "practice", "--ledger", str(ledger),
                           "--attempts", str(attempts), "--out", str(out)], cwd=ROOT, capture_output=True, text=True)
    if done.returncode != 0:
        raise SystemExit(f"the frozen analysis failed on {ledger.name} (exit {done.returncode})")
    return json.loads(out.read_text(encoding="utf-8"))


def differing(a: dict, b: dict) -> list[str]:
    return [k for k in sorted(set(a) | set(b)) if a.get(k) != b.get(k)]


def sha(path: Path) -> str:
    return "sha256:" + hashlib.sha256(path.read_bytes()).hexdigest()


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--attempts", type=Path, required=True)
    parser.add_argument("--work", type=Path, required=True)
    parser.add_argument("--record", type=Path)
    args = parser.parse_args(argv)
    work = args.work.resolve()
    if work.exists() or ROOT in work.parents:
        raise SystemExit("--work must be a new directory outside the checkout")
    work.mkdir(parents=True)
    c284 = json.loads((C284 / "evidence/LEDGER.json").read_text(encoding="utf-8"))
    cut = dict(c284) | {"attempts": [e for e in c284["attempts"] if e["id"] in PRACTICE]}
    ledgers = {"c284-form": cut, "driver-form": driver_form(c284)}
    changed = json.loads(json.dumps(ledgers["driver-form"]))
    for e in changed["attempts"] + changed["launches"]:
        if e["id"] == CHANGED:
            e["repetition"] = 2
    ledgers["driver-form-repetition"] = changed
    results = {}
    for name, ledger in ledgers.items():
        path = work / f"{name}.json"
        path.write_text(json.dumps(ledger, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        results[name] = analyze(path, args.attempts.resolve(), work / f"analysis-{name}.json")
    t_c284, t_driver, t_rep = (results[k]["tables"] for k in ("c284-form", "driver-form", "driver-form-repetition"))
    same = differing(t_c284, t_driver)
    by_repetition = differing(t_driver, t_rep)
    eff = "T6 efficiency: counted tokens (primary)"
    record = {"schema": "ontokin.c285.analysis-rehearsal/1", "task": "TASK-009", "requirements": ["REQ-015", "REQ-016"],
              "analysis": "C284 analysis/analyze.py, unchanged", "analysis_sha256": sha(ANALYZE),
              "label": "practice",
              "command": ".venv/bin/python -B docs/engineering/route-comparison-c284/analysis/analyze.py --label practice "
                         "--ledger <ledger> --attempts <C284's practice attempts> --out <work>/analysis-<ledger>.json",
              "attempts": PRACTICE,
              "ledgers": {k: {"file": f"{k}.json", "sha256": sha(work / f"{k}.json"),
                              "analysis_output_sha256": sha(work / f"analysis-{k}.json"),
                              "attempts_read": results[k]["attempts"], "attempt_ids": results[k]["attempt_ids"]}
                          for k in ledgers},
              "tables": sorted(t_c284),
              "c284_form_and_driver_form": {"tables_differing": same, "same_tables": not same},
              "repetition_from_the_ledger": {
                  "changed": f"{CHANGED}: repetition 1 -> 2",
                  "tables_differing": by_repetition,
                  "pairs_included": [t_driver[eff].get("pairs_included"), t_rep[eff].get("pairs_included")],
                  "pairs_left_out": [len(t_driver[eff].get("pairs_left_out", []) or []),
                                     len(t_rep[eff].get("pairs_left_out", []) or [])],
                  "taken_from_the_ledger": bool(by_repetition)},
              "note": "Practice attempts: no table here is a measurement or decides an outcome. The ledgers and outputs "
                      "lie outside Git in OntoKin-local/c285/rehearsal; their hashes are above."}
    if args.record:
        args.record.write_text(json.dumps(record, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"same_tables": not same, "tables_differing": same,
                      "repetition_changes": by_repetition,
                      "pairs_included": record["repetition_from_the_ledger"]["pairs_included"]}, indent=1))
    return 0 if not same and by_repetition else 1


if __name__ == "__main__":
    raise SystemExit(main())
