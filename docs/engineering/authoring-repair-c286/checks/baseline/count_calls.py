"""C286 TASK-002: counts over C285's 30 OntoKin measured attempts' calls.json (before side). Standard library only.

Run from the worktree root:
    .venv/bin/python -I -B ../../OntoKin-local/c286/baseline/tools/count_calls.py \
        docs/engineering/measured-pilot-c285/evidence/LEDGER.json ../../OntoKin-local/c285/attempts OUT.json

A call is a refusal or an error by C285's breakdown rule (checks/breakdown.py classify, imported unchanged): a result
whose JSON has outcome "refused" is a refusal; a call with is_error true is an error with the code
result.error.code. The literal-spelling diagnostic is the substring "found 'mm'" in the call's result text.
"""
import importlib.util
import json
import sys
from pathlib import Path

ledger_path, attempts, out = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
spec = importlib.util.spec_from_file_location("c285_breakdown", "docs/engineering/measured-pilot-c285/checks/breakdown.py")
bd = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bd)
ledger = json.loads(ledger_path.read_text(encoding="utf-8"))
entries = [e for e in ledger["attempts"] if e["use"] == "measured" and e["route"] == "ontokin"]
literal = {"refusals": [], "errors": [], "other_calls": []}
previews, too_large, too_large_text, cursors = [], [], [], []
for e in entries:
    calls = json.loads((attempts / e["output"] / "calls.json").read_text(encoding="utf-8"))
    for call in calls:
        kind, mark = bd.classify("ontokin", call)
        text = call.get("result") or ""
        where = {"attempt": e["id"], "index": call["index"], "tool": call["tool"]}
        if "found 'mm'" in text:
            key = "refusals" if mark == "refusal" else "errors" if mark else "other_calls"
            literal[key].append(dict(where, mark=mark))
        if call["tool"] == "preview":
            previews.append(dict(where, mark=mark))
        if mark == "error:result_too_large":
            too_large.append(where)
        if '"result_too_large"' in text:
            too_large_text.append(where)
        args = call.get("arguments") or {}
        if "cursor" in args:
            cursors.append(dict(where, length=len(args["cursor"]) if isinstance(args["cursor"], str) else None))
lengths = [c["length"] for c in cursors if c["length"] is not None]
lit_all = literal["refusals"] + literal["errors"]
result = {
    "attempts_read": len(entries),
    "attempt_ids": [e["id"] for e in entries],
    "literal_spelling": {"substring": "found 'mm'", "refusals": len(literal["refusals"]), "errors": len(literal["errors"]),
                         "refusals_and_errors": len(lit_all),
                         "attempts": sorted({c["attempt"] for c in lit_all}),
                         "other_calls_with_substring": len(literal["other_calls"]), "calls": literal},
    "preview": {"calls": len(previews), "attempts": sorted({c["attempt"] for c in previews}),
                "by_attempt": {a: sum(1 for c in previews if c["attempt"] == a) for a in sorted({c["attempt"] for c in previews})},
                "calls_detail": previews},
    "result_too_large": {"errors_by_breakdown_rule": len(too_large),
                         "results_naming_code_in_text": len(too_large_text),
                         "attempts": sorted({c["attempt"] for c in too_large}), "calls": too_large},
    "cursor_argument": {"calls": len(cursors), "by_tool": {t: sum(1 for c in cursors if c["tool"] == t) for t in sorted({c["tool"] for c in cursors})},
                        "attempts": sorted({c["attempt"] for c in cursors}),
                        "length_min": min(lengths) if lengths else None, "length_max": max(lengths) if lengths else None,
                        "lengths": sorted(lengths), "calls_detail": cursors},
}
out.write_text(json.dumps(result, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print(json.dumps({k: {kk: vv for kk, vv in v.items() if kk not in ("calls", "calls_detail", "lengths")} if isinstance(v, dict) else v
                  for k, v in result.items() if k != "attempt_ids"}, indent=1))
