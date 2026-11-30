"""The accounts of use of every started attempt, and their summary by route (C275 TASK-021, REQ-019).

    accounts.py RUN_DIR --out-dir DIR

Runs C274's unchanged `runner/account.py --json` on each started attempt's record, publishes each account with
host paths replaced as NN-ROUTE-CASE-rREP.json, and writes SUMMARY.json with the same headings for both routes:
the sequences of functions the threads called, the offered functions never used, the diagnostics met and what the
thread did next. Recorded facts only; the local agent's readings are written in README.md and marked there.
Standard library only.
"""
from __future__ import annotations

import argparse
import collections
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import runread as rr  # noqa: E402

ACCOUNT = rr.C274 / "runner" / "account.py"


def account(attempt_dir: Path) -> dict:
    out = subprocess.run([sys.executable, "-I", "-B", str(ACCOUNT), str(attempt_dir), "--json"],
                         capture_output=True, text=True, check=True)
    return json.loads(out.stdout)


def summarize(accounts: list[tuple[dict, dict]]) -> dict:
    out = {}
    for slot, acc in accounts:
        route = out.setdefault(slot["routeId"], {"attempts": 0, "byCase": {}})
        route["attempts"] += 1
        case = route["byCase"].setdefault(slot["caseId"], {"attempts": 0, "sequences": collections.Counter(),
                                                           "functionCalls": collections.Counter(),
                                                           "offeredNeverUsed": collections.Counter(),
                                                           "diagnosticsMet": [], "terminal": collections.Counter()})
        case["attempts"] += 1
        sequence = " > ".join(s["function"] for s in acc["steps"])
        case["sequences"][sequence] += 1
        for s in acc["steps"]:
            case["functionCalls"][s["function"]] += 1
            for d in s.get("diagnostics") or []:
                case["diagnosticsMet"].append({"n": slot["n"], "function": s["function"], "diagnostic": d[:200],
                                               "next": s.get("next")})
        for f in acc.get("offeredNeverUsed") or []:
            case["offeredNeverUsed"][f if isinstance(f, str) else json.dumps(f)] += 1
        case["terminal"][(acc.get("terminal") or {}).get("cause")] += 1
    for route in out.values():
        for case in route["byCase"].values():
            for key in ("sequences", "functionCalls", "offeredNeverUsed", "terminal"):
                case[key] = dict(case[key].most_common())
    return out


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("run_dir")
    parser.add_argument("--out-dir", required=True)
    args = parser.parse_args(argv)
    run = rr.Run(Path(args.run_dir))
    pairs = rr.replacements(run.dir)
    out = Path(args.out_dir)
    made = []
    for a in run.attempts():
        acc = rr.scrub(account(run.attempt_dir(a["opaqueId"])), pairs)
        name = f"{a['n']:02d}-{a['routeId']}-{a['caseId']}-r{a['repetition']}.json"
        rr.write_json(out / name, acc)
        made.append(({k: a[k] for k in ("n", "routeId", "caseId", "repetition", "opaqueId")}, acc))
    summary = {"schema": "ontokin.c275.usage-accounts-summary/1", "tool": "docs/engineering/localized-repair-c274/runner/account.py --json, unchanged",
               "accounts": len(made), "startedAttempts": len(run.attempts()),
               "files": [f"{s['n']:02d}-{s['routeId']}-{s['caseId']}-r{s['repetition']}.json" for s, _ in made],
               "routes": summarize(made), "note": "recorded facts only; readings are in README.md, marked as readings"}
    rr.write_json(out / "SUMMARY.json", rr.scrub(summary, pairs))
    print(json.dumps({"accounts": len(made), "started": len(run.attempts())}))
    return 0 if len(made) == len(run.attempts()) else 1


if __name__ == "__main__":
    raise SystemExit(main())
