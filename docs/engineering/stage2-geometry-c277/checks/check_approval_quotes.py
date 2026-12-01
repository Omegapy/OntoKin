"""Check that every quotation of the Unreal approval record equals the TRD's reproduction of RH2.

Run from anywhere:

    .venv/bin/python -I -B docs/engineering/stage2-geometry-c277/checks/check_approval_quotes.py

A quotation is (a) a span in straight double quotes, (b) a Markdown block quote line, or
(c) a row of a table whose header row occurs in the TRD's section. Each must occur byte for byte
in the section "Captured user intent" of
TRDs/trd_stage-2-geometry-and-basic-materials_2026-11-30.md, unless ALLOWED_OTHER_SOURCES names
the file in which it must occur instead.

The check fails rather than skips (review 0, finding O1):
- on a table whose header row is neither in the TRD's section nor listed in OWN_TABLE_HEADERS
  as the record's own table;
- on a quoted span that crosses a paragraph break, and on a paragraph with an odd number of
  straight double quotes;
- on any typographic double quote in the record, which would make the pairing ambiguous.

Exit status 0 when every quotation is found and nothing was skipped, 1 otherwise.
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

# Tables that the record states in its own words and that quote nothing.
OWN_TABLE_HEADERS = {
    "| Act | Who | Date |",
}

SEPARATOR = re.compile(r"\|( --- \|)+")


def section(text: str, heading: str) -> str:
    start = text.index(f"## {heading}\n")
    end = text.index("\n## ", start + 1)
    return text[start:end]


def quotations(record: str, trd_section: str) -> tuple[list[tuple[str, str]], list[str]]:
    """Return the quotations to check and the problems that make the check fail."""
    found: list[tuple[str, str]] = []
    problems: list[str] = []
    if "“" in record or "”" in record:
        problems.append("typographic double quote in the record")
    lines = record.splitlines()
    table_kind = None  # None outside a table; "source", "own" inside one
    for i, line in enumerate(lines):
        if line.startswith("> "):
            found.append(("block quote", line[2:]))
            continue
        if line.startswith("|"):
            if i + 1 < len(lines) and SEPARATOR.fullmatch(lines[i + 1]):
                if line in trd_section:
                    table_kind = "source"
                    found.append(("table header", line))
                elif line in OWN_TABLE_HEADERS:
                    table_kind = "own"
                else:
                    table_kind = "unlisted"
                    problems.append(f"table neither in the TRD nor listed as the record's own: {line}")
                continue
            if SEPARATOR.fullmatch(line):
                continue
            if table_kind == "source":
                found.append(("table row", line))
            elif table_kind == "unlisted":
                problems.append(f"row of an unlisted table: {line}")
            continue
        table_kind = None
    # Prose: join wrapped lines into paragraphs; tables and block quotes stay on their own lines.
    paragraphs = re.split(r"\n\s*\n", record)
    for paragraph in paragraphs:
        if paragraph.lstrip().startswith(("|", ">")):
            continue
        joined = re.sub(r"\s*\n\s*", " ", paragraph.strip())
        # A straight quote inside inline code is no quotation mark: protect it while pairing.
        masked = re.sub(r"`[^`]*`", lambda m: m.group(0).replace('"', "\0"), joined)
        if masked.count('"') % 2:
            problems.append(f"odd number of straight double quotes in paragraph: {joined[:80]}...")
            continue
        for match in re.finditer(r'"([^"]+)"', masked):
            found.append(("quoted span", match.group(1).replace("\0", '"')))
    return found, problems


def main(record_path: Path = RECORD) -> int:
    trd_section = section(TRD.read_text(encoding="utf-8"), "Captured user intent")
    record = record_path.read_text(encoding="utf-8")
    found, problems = quotations(record, trd_section)
    failures = []
    for kind, text in found:
        source = ALLOWED_OTHER_SOURCES.get(text)
        haystack = source.read_text(encoding="utf-8") if source else trd_section
        if text not in haystack:
            failures.append(f"NOT FOUND ({kind}): {text}")
    for line in problems + failures:
        print(line)
    print(f"checked {len(found)} quotations; {len(failures)} not found; {len(problems)} problems")
    return 1 if failures or problems else 0


if __name__ == "__main__":
    sys.exit(main(Path(sys.argv[1]) if len(sys.argv) > 1 else RECORD))
