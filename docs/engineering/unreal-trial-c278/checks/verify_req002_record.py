"""Verify the shared REQ-002 record against this scope's requirements document (TASK-005).

    .venv/bin/python -B docs/engineering/unreal-trial-c278/checks/verify_req002_record.py

C277 wrote the record docs/engineering/direction-20261130/UNREAL-APPROVAL-AND-ANSWERS.md, and C278
writes no second one (DEC-005). This check extracts every quotation of the record: Markdown block
quote lines, quoted spans in straight double quotes, and the body rows of each table whose header
row also occurs in a requirements document. It looks for each one byte for byte in the section
"Captured user intent" of this scope's TRD (stage 1U), then in the sibling TRD (stage 2), and,
for one named span, in DECISION.md. The sections are searched without their own heading line, and
the one quoted span that names the TRD's own section ("Captured user intent") is counted apart as a
section name; every other span, RH2's heading "Installation approval to record" among them, is
searched like any quotation. It prints where each quotation was found and exits 1 if any is missing.

Two controls (review 0, findings O7 and N1): the approval sentence altered by one character is
absent from this TRD; and, for every one of the record's quotations in turn, the section name
included, a copy of the record with that quotation altered by one character makes the extractor
report a missing quotation. Every alteration is executed; none is credited without being run.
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
    """The section's body without its own heading line."""
    start = text.index(f"## {heading}\n") + len(f"## {heading}\n")
    return text[start:text.index("\n## ", start)]


HEADING_NAMES = ("Captured user intent",)


def quotations(record: str, haystacks: list[str]) -> list[tuple[str, str]]:
    """Block quote lines, quoted spans, and every line of each table that quotes a source.

    A table quotes a source when any of its lines (header or body) occurs in a requirements
    document; the record's own tables, none of whose lines occurs there, are not quotations.
    """
    found: list[tuple[str, str]] = []
    lines = record.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.startswith("> "):
            found.append(("block quote", line[2:]))
            i += 1
        elif line.startswith("|"):
            table = []
            while i < len(lines) and lines[i].startswith("|"):
                table.append(lines[i])
                i += 1
            body = [row for row in table if not re.fullmatch(r"\|( --- \|)+", row)]
            if any(row in h for row in body for h in haystacks):
                found.append(("table header", body[0]))
                found.extend(("table row", row) for row in body[1:])
        else:
            i += 1
    prose = re.sub(r"\n(?![\n>|])", " ", record)
    for match in re.finditer(r'"([^"]+)"', prose):
        if ("quoted span", match.group(1)) not in found:
            found.append(("quoted span", match.group(1)))
    return found


def locate(text: str, mine: str, sibling: str, decision: str) -> str:
    if text in HEADING_NAMES:
        return "section name"
    if text in mine:
        return "this TRD"
    if text in sibling:
        return "sibling TRD only"
    if text in decision:
        return "DECISION.md"
    return "missing"


def alter(text: str) -> str:
    """Change one character near the middle of a quotation (a letter or digit, else insert one)."""
    for i in range(len(text) // 2, len(text)):
        if text[i].isalnum():
            return text[:i] + ("x" if text[i] != "x" else "y") + text[i + 1:]
    return text + "x"


def main() -> int:
    record = RECORD.read_text(encoding="utf-8")
    mine = section(MINE.read_text(encoding="utf-8"), "Captured user intent")
    sibling = section(SIBLING.read_text(encoding="utf-8"), "Captured user intent")
    decision = DECISION.read_text(encoding="utf-8")
    counts = {"this TRD": 0, "sibling TRD only": 0, "DECISION.md": 0, "section name": 0, "missing": 0}
    found = quotations(record, [mine, sibling])
    for kind, text in found:
        where = locate(text, mine, sibling, decision)
        counts[where] += 1
        print(f"{where:17} {kind:12} {text[:100]}")
    control_sentence = APPROVAL in record and APPROVAL in mine and APPROVAL.replace("5.8.4", "5.8.3") not in mine
    caught = 0
    for kind, text in found:
        # a quoted span may wrap across lines in the record: match its spaces as any whitespace
        pattern = re.escape(text).replace("\\ ", r"\s+")
        altered_record = re.sub(pattern, lambda m: alter(text), record, count=1)
        reported = [locate(t, mine, sibling, decision) for k, t in quotations(altered_record, [mine, sibling])]
        if "missing" in reported:
            caught += 1
    control_extraction = caught == len(found)
    print(f"counts: {counts}")
    print(f"control 1 (approval sentence present, altered sentence absent): {control_sentence}")
    print(f"control 2 (alterations executed: {len(found)}; each reported missing): {caught} of {len(found)}")
    return 0 if counts["missing"] == 0 and control_sentence and control_extraction else 1


if __name__ == "__main__":
    sys.exit(main())
