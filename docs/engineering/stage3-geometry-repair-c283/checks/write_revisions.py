"""Write evidence/REVISIONS.json: the six named revisions of the judged views (C283, TASK-033).

    .venv/bin/python -B docs/engineering/stage3-geometry-repair-c283/checks/write_revisions.py

``checks/judged_views.py`` renders six revisions of the car's line by name. This script names them from
``evidence/RESULT-CHECKS.json`` (the accepted requests of the session records, in order), so that no revision is typed
by hand:

- ``complete``: the last revision accepted in session 2 (every component in place, before any exercise);
- ``wheelbase``: the revision of session 3's accepted edit that sets the wheelbase (exercise 1);
- ``replaced``: the revision of session 3's last accepted ``replace`` (exercise 2);
- ``paint``: the last revision accepted in session 3 (exercise 3; the judged revision);
- ``height``: the revision of session 4's accepted edit of the height (exercise 4's recovery);
- ``clearance``: the last revision accepted in session 4 (exercise 5's recovery).

It checks that the six are in that order on the line and that each named edit is the one described, and writes
nothing when one is not found.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

EVIDENCE = Path(__file__).resolve().parents[1] / "evidence"


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--checks", type=Path, default=EVIDENCE / "RESULT-CHECKS.json")
    parser.add_argument("--output", type=Path, default=EVIDENCE / "REVISIONS.json")
    args = parser.parse_args(argv)
    record = json.loads(args.checks.read_text(encoding="utf-8"))
    line = list(record["revisions"].items())     # in the order of the accepted requests
    order = {rev: n for n, (rev, _) in enumerate(line)}

    def last(session: int, tool: str | None = None) -> str:
        found = [rev for rev, e in line if e["session"] == session and (tool is None or e["tool"] == tool)]
        if not found:
            raise SystemExit(f"no revision of session {session} {tool or ''}")
        return found[-1]

    def edit_of(session: int, key: str) -> str:
        found = []
        previous = None
        for rev, e in line:
            if e["session"] == session and e["tool"] == "edit" and previous is not None \
                    and e["configuration"].get(key) != previous.get(key):
                found.append(rev)
            previous = e["configuration"]
        if len(found) != 1:
            raise SystemExit(f"session {session}: {len(found)} accepted edits of {key}")
        return found[0]

    names = {"complete": last(2), "wheelbase": edit_of(3, "wheelbase"), "replaced": last(3, "replace"),
             "paint": last(3), "height": edit_of(4, "overall_height"), "clearance": last(4)}
    if [order[names[k]] for k in names] != sorted(order[names[k]] for k in names):
        raise SystemExit(f"the named revisions are out of order: {names}")
    args.output.write_text(json.dumps(names, indent=1) + "\n", encoding="utf-8")
    print(json.dumps({k: (v[:19], order[v]) for k, v in names.items()}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
