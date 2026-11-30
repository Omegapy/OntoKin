"""Summarize a run of C273's scripted package at a C274 revision against C273's current recorded run (TASK-043).

    .venv/bin/python -I -B docs/engineering/localized-repair-c274/evidence/c273-package/summarize.py . RUN_DIR OUT_JSON

The run stays outside every checkout; the summary names every field that differs from C273's
recorded run and whether the difference is one that must differ (a revision, a time, a path).
"""
import hashlib
import json
import re
import sys
from pathlib import Path

repo, run, out = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
idx_path = repo / "docs/engineering/localized-repair-c273/evidence/package-run/RESULTS.json"
idx = json.loads(idx_path.read_bytes())
cur = idx["current"]
rec_path = idx_path.parent / cur / "RESULTS.json"
rec_raw = rec_path.read_bytes()
new_raw = (run / "RESULTS.json").read_bytes()
a, b = json.loads(rec_raw), json.loads(new_raw)


def flat(d, p=""):
    o = {}
    if isinstance(d, dict):
        for k, v in d.items():
            o.update(flat(v, p + "/" + k))
    elif isinstance(d, list):
        for i, v in enumerate(d):
            o.update(flat(v, p + "/" + str(i)))
    else:
        o[p] = d
    return o


fa, fb = flat(a), flat(b)
diff = sorted(k for k in set(fa) | set(fb) if fa.get(k) != fb.get(k))
EXPECTED = [r"/revision$", r"/tree$", r"seconds$", r"_utc$", r"Utc$", r"/time_utc$", r"/stderr_tail/\d+$"]
fields = []
for k in diff:
    kind = next((pat for pat in EXPECTED if re.search(pat, k)), None)
    fields.append({"field": k, "expectedToDiffer": kind is not None,
                   "why": {r"/revision$": "the revision", r"/tree$": "the tree", r"seconds$": "a duration",
                           r"_utc$": "a timestamp", r"Utc$": "a timestamp", r"/time_utc$": "a timestamp",
                           r"/stderr_tail/\d+$": "the run directory's absolute path inside a recorded build error of a refusal control"}.get(kind, "unexpected")})
cases = {r: {c: v.get("passed") for c, v in b["routes"][r].get("cases", {}).items()} for r in b["routes"]}
doc = {
    "schema": "ontokin.c274.c273-package-rerun/1",
    "statement": ("C273's scripted package (docs/engineering/localized-repair-c273/harness/package.py), run unchanged at a C274 "
                  "revision on the owner's Mac. It shows that the additions of C274 did not change the scripted qualification "
                  "(REQ-002, TASK-043). The run's own output stays outside every checkout; this summary is the evidence."),
    "command": ".venv/bin/python -I -B docs/engineering/localized-repair-c273/harness/package.py --output-dir ../OntoKin-local/c274/c273-package/REVISION",
    "revision": b["revision"], "tree": b["tree"], "executor": b["executor"],
    "passed": b["passed"], "routes": {r: b["routes"][r].get("passed") for r in b["routes"]}, "cases": cases,
    "seconds": b["seconds"],
    "resultsSha256": hashlib.sha256(new_raw).hexdigest(),
    "blenderIdentityMeasuredEqual": b["blenderIdentity"]["equal"],
    "comparedWith": {"label": cur, "path": str(rec_path.relative_to(repo)), "sha256": hashlib.sha256(rec_raw).hexdigest()},
    "leaves": {"recorded": len(fa), "thisRun": len(fb), "differing": len(diff),
               "unexpectedDifferences": sum(1 for f in fields if not f["expectedToDiffer"])},
    "differingFields": fields,
}
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps(doc, indent=1, ensure_ascii=False) + "\n")
print(out, doc["passed"], doc["leaves"])
