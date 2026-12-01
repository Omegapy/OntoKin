"""Verify the shared REQ-002 record against this scope's requirements document (TASK-005).

    .venv/bin/python -B docs/engineering/unreal-trial-c278/checks/verify_req002_record.py

C277 wrote the record docs/engineering/direction-20261130/UNREAL-APPROVAL-AND-ANSWERS.md, and C278
writes no second one (DEC-005). This check extracts every quotation of the record: Markdown block
quote lines, quoted spans in straight double quotes, and the body rows of each table whose header
row also occurs in a requirements document. It looks for each one byte for byte in the section
"Captured user intent" of this scope's TRD (stage 1U), then in the sibling TRD (stage 2), and,
for one named span, in DECISION.md. It prints where each quotation was found and exits 1 if any
is missing. A control alters the approval sentence and expects it not to be found.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
RECORD = ROOT / "docs/engineering/direction-20261130/UNREAL-APPROVAL-AND-ANSWERS.md"
DECISION = ROOT / "docs/engineering/direction-20261130/DECISION.md"
MINE = ROOT / "TRDs/trd_stage-1u-unreal-engine-5-8-4-feasibility-trial_2026-11-30.md"
SIBLING = ROOT / "TRDs/trd_stage-2-geometry-and-basic-materials_2026-11-30.md"
APPROVAL = ("Alex approves downloading and installing Unreal Engine 5.8.4 on the local development machine "
            "for OntoKin and accepts the Unreal Engine 5.8.x editor target.")


def section(text: str, heading: str) -> str:
    start = text.index(f"## {heading}\n")
    return text[start:text.index("\n## ", start + 1)]


def quotations(record: str, haystacks: list[str]) -> list[tuple[str, str]]:
    found: list[tuple[str, str]] = []
    lines = record.splitlines()
    table_from_source = False
    for i, line in enumerate(lines):
        if line.startswith("> "):
            found.append(("block quote", line[2:]))
        elif line.startswith("|"):
            if re.fullmatch(r"\|( --- \|)+", line):
                continue
            if i + 1 < len(lines) and re.fullmatch(r"\|( --- \|)+", lines[i + 1]):
                table_from_source = any(line in h for h in haystacks)
                if table_from_source:
                    found.append(("table header", line))
            elif table_from_source:
                found.append(("table row", line))
        else:
            table_from_source = False
    prose = re.sub(r"\n(?![\n>|])", " ", record)
    for match in re.finditer(r'"([^"]+)"', prose):
        if ("quoted span", match.group(1)) not in found:
            found.append(("quoted span", match.group(1)))
    return found


def main() -> int:
    record = RECORD.read_text(encoding="utf-8")
    mine = section(MINE.read_text(encoding="utf-8"), "Captured user intent")
    sibling = section(SIBLING.read_text(encoding="utf-8"), "Captured user intent")
    decision = DECISION.read_text(encoding="utf-8")
    counts = {"this TRD": 0, "sibling TRD only": 0, "DECISION.md": 0, "heading name": 0, "missing": 0}
    for kind, text in quotations(record, [mine, sibling]):
        if text in mine:
            where = "this TRD"
        elif text in sibling:
            where = "sibling TRD only"
        elif text in decision:
            where = "DECISION.md"
        elif text in ("Captured user intent", "Installation approval to record"):
            where = "heading name"
        else:
            where = "missing"
        counts[where] += 1
        print(f"{where:17} {kind:12} {text[:100]}")
    control = APPROVAL in record and APPROVAL in mine and APPROVAL.replace("5.8.4", "5.8.3") not in mine
    print(f"counts: {counts}; control (approval sentence present, altered sentence absent): {control}")
    return 0 if counts["missing"] == 0 and control else 1


if __name__ == "__main__":
    sys.exit(main())
