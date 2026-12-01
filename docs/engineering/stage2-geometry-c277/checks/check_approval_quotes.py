"""Check that every quotation of the Unreal approval record equals the TRD's reproduction of RH2.

Run from the repository root:

    .venv/bin/python -I -B docs/engineering/stage2-geometry-c277/checks/check_approval_quotes.py

A quotation is (a) a span in straight double quotes, (b) a Markdown block quote line, or
(c) a body row of a table whose header row also occurs in the TRD's section. Each must occur
byte for byte in the section "Captured user intent" of
TRDs/trd_stage-2-geometry-and-basic-materials_2026-11-30.md. Spans that the record itself
introduces as names (a document title, an addressee, a quoted phrase of the direction record)
are listed in ALLOWED_OTHER_SOURCES with the file in which they must occur instead.
Exit status 0 when every quotation is found, 1 otherwise.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
RECORD = ROOT / "docs/engineering/direction-20261130/UNREAL-APPROVAL-AND-ANSWERS.md"
TRD = ROOT / "TRDs/trd_stage-2-geometry-and-basic-materials_2026-11-30.md"
DECISION = ROOT / "docs/engineering/direction-20261130/DECISION.md"

# Quoted spans whose source is not RH2's reproduction but another named file.
ALLOWED_OTHER_SOURCES = {
    "This rests on RH's statement; no separate repository record of it exists.": DECISION,
    "Captured user intent": TRD,
    "Installation approval to record": TRD,
}


def section(text: str, heading: str) -> str:
    start = text.index(f"## {heading}\n")
    end = text.index("\n## ", start + 1)
    return text[start:end]


def quotations(record: str) -> list[tuple[str, str]]:
    found: list[tuple[str, str]] = []
    lines = record.splitlines()
    in_table_with_source_header = False
    for i, line in enumerate(lines):
        if line.startswith("> "):
            found.append(("block quote", line[2:]))
            continue
        if line.startswith("|"):
            if i + 1 < len(lines) and re.fullmatch(r"\|( --- \|)+", lines[i + 1]):
                in_table_with_source_header = line in TRD_SECTION
                if in_table_with_source_header:
                    found.append(("table header", line))
                continue
            if re.fullmatch(r"\|( --- \|)+", line):
                continue
            if in_table_with_source_header:
                found.append(("table row", line))
            continue
        in_table_with_source_header = False
    # Quoted spans wrap across lines in prose, so they are found in the joined paragraphs only
    # (a line-by-line search would pair the closing quote of one span with the next opening one).
    prose = re.sub(r"\n(?![\n>|])", " ", record)
    for match in re.finditer(r'"([^"]+)"', prose):
        span = match.group(1)
        if ("quoted span", span) not in found:
            found.append(("quoted span", span))
    return found


TRD_SECTION = section(TRD.read_text(encoding="utf-8"), "Captured user intent")


def main() -> int:
    record = RECORD.read_text(encoding="utf-8")
    failures = []
    checked = 0
    for kind, text in quotations(record):
        if "\n" in text:
            continue
        source = ALLOWED_OTHER_SOURCES.get(text)
        haystack = source.read_text(encoding="utf-8") if source else TRD_SECTION
        checked += 1
        if text not in haystack:
            failures.append((kind, text))
    for kind, text in failures:
        print(f"NOT FOUND ({kind}): {text}")
    print(f"checked {checked} quotations; {len(failures)} not found")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
