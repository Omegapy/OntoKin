#!/usr/bin/env python3
"""The search of C285's records for a claim that the frozen rule does not allow (TASK-020, REQ-018, REQ-021).

    .venv/bin/python -I -B docs/engineering/measured-pilot-c285/records/claim_search.py \
        --judgements docs/engineering/measured-pilot-c285/records/claim-judgements.json \
        --record docs/engineering/measured-pilot-c285/evidence/CLAIM-SEARCH.json

It searches the scope's written records (every ``.md`` file of the scope and of its task record) for the words of
the claims that DECISION-RULE.md section 13 lists, of an advantage of either route beyond the outcome, and of a cost
in money. Each hit is judged by the first entry of the judgements file whose file (a suffix of the path), word and
phrase (a substring of the hit's line, never empty, so that a judgement clears one line and a new line is
judged again) match; a hit that no entry judges is unjudged, and the search holds only when
none is. The record gives every hit with its file, line, word, context and judgement.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import subprocess

HERE = Path(__file__).resolve().parent
SCOPE = HERE.parent
ROOT = SCOPE.parents[2]
PATTERN = re.compile(
    r"\b(better|worse|superior|inferior|non-inferior|outperform\w*|cheaper|costs? less|more efficient|less efficient|"
    r"more reliable|less reliable|in general|generali[sz]\w*|invest\w*|human|learning over time|the car|"
    r"price\w*|dollars?|USD|EUR|money|30 % less effort|faster|slower|wins?|fewer|lower cost\w*|gains?)\b|\$\s?\d",
    re.IGNORECASE)


def files() -> list[str]:
    out = subprocess.run(["git", "ls-files", "--others", "--cached", "--exclude-standard", "--",
                          "docs/engineering/measured-pilot-c285", "docs/workflow/tasks/C285"],
                         cwd=ROOT, capture_output=True, text=True).stdout.splitlines()
    return sorted(f for f in set(out) if f.endswith(".md"))


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--judgements", type=Path, required=True)
    parser.add_argument("--record", type=Path)
    args = parser.parse_args(argv)
    judgements = json.loads(args.judgements.read_text(encoding="utf-8"))["judgements"]
    hits, unjudged = [], []
    searched = files()
    for name in searched:
        for n, line in enumerate((ROOT / name).read_text(encoding="utf-8").splitlines(), start=1):
            for m in PATTERN.finditer(line):
                word = m.group(0)
                judged = next((j["judgement"] for j in judgements
                               if name.endswith(j["file"]) and j["word"].lower() == word.lower()
                               and j["phrase"] and j["phrase"] in line), None)
                hit = {"file": name, "line": n, "word": word,
                       "context": line[max(0, m.start() - 70): m.end() + 70].strip(), "judgement": judged}
                hits.append(hit)
                if judged is None:
                    unjudged.append(hit)
    revision = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    record = {"schema": "ontokin.c285.claim-search/1", "task": "TASK-020", "requirements": ["REQ-018", "REQ-021"],
              "revision_when_run": revision, "pattern": PATTERN.pattern, "files_searched": searched,
              "hits": hits, "unjudged": unjudged,
              "by_judgement": sorted({h["judgement"] for h in hits if h["judgement"]}), "holds": not unjudged}
    if args.record:
        args.record.write_text(json.dumps(record, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"files": len(searched), "hits": len(hits), "unjudged": [
        f"{h['file']}:{h['line']} {h['word']}: {h['context']}" for h in unjudged]}, indent=1, ensure_ascii=False))
    return 0 if not unjudged else 1


if __name__ == "__main__":
    raise SystemExit(main())
