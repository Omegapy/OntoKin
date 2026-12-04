"""Every difference of the wheel arches' sections and knots from C281's project (C282, TASK-014, REQ-010).

    .venv/bin/python -B docs/engineering/stage3-static-exterior-c282/checks/arch_differences.py [--json] [--c282 FILE]

Reads ``examples/authoring/arch-corrected-shell/main.ok`` (C281) and ``examples/authoring/static-exterior/main.ok``
(this scope's starting project) as text. An arch section is a ``section("<front|rear>-arch-<i>", ...)`` call; its
station is the second argument and its knots are the ``knot("<name>", vec3(...), "<joint>")`` calls up to the next
section. The arch's panel is the class that holds ``opening("<front|rear>-arch", ...)``; its sections are compared.
Other classes may reuse a section's name (the rear window's glazing lies over the rear quarter's sections, raised);
they are listed under ``also_in`` and not compared. Expressions are compared after removing spaces. The script
prints each difference and exits 0; it judges nothing.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[4]
C281 = ROOT / "examples/authoring/arch-corrected-shell/main.ok"
C282 = ROOT / "examples/authoring/static-exterior/main.ok"
CLASS = re.compile(r'^public class (\w+)', re.M)
SECTION = re.compile(r'section\("((front|rear)-arch-\d)", ')
KNOT = re.compile(r'knot\("([\w-]+)", vec3\(')


def call_end(text: str, i: int) -> int:
    """The index after the parenthesis that closes the call whose arguments start at ``i``."""
    depth = 1
    while depth:
        depth += {"(": 1, ")": -1}.get(text[i], 0)
        i += 1
    return i


def argument(text: str, i: int) -> str:
    """The argument starting at ``i``, up to the comma at depth 0."""
    depth, start = 0, i
    while not (depth == 0 and text[i] == ","):
        depth += {"(": 1, ")": -1}.get(text[i], 0)
        i += 1
    return text[start:i]


def classes(text: str) -> list[tuple[str, str]]:
    starts = [(m.group(1), m.start()) for m in CLASS.finditer(text)]
    return [(name, text[pos:starts[i + 1][1] if i + 1 < len(starts) else len(text)]) for i, (name, pos) in enumerate(starts)]


def arches(path: Path) -> dict:
    out: dict = {}
    for cls, body in classes(path.read_text(encoding="utf-8")):
        for match in SECTION.finditer(body):
            name, axle = match.group(1), match.group(2)
            nxt = body.find("section(", match.end())
            span = body[match.end():nxt if nxt > 0 else len(body)]
            entry = out.setdefault(name, {"panel": None, "also_in": []})
            if f'opening("{axle}-arch"' not in body:
                entry["also_in"].append(cls)
                continue
            knots = {k.group(1): span[k.end() - 5:call_end(span, k.end())].replace(" ", "") for k in KNOT.finditer(span)}
            entry["panel"] = {"class": cls, "station": argument(body, match.end()).replace(" ", ""), "knots": knots}
    return out


def differences(c282: Path = C282) -> dict:
    old, new = arches(C281), arches(c282)
    rows = []
    for name in sorted(set(old) | set(new)):
        a, b = (old.get(name) or {}).get("panel") or {}, (new.get(name) or {}).get("panel") or {}
        if a.get("station") != b.get("station"):
            rows.append({"section": name, "what": "station", "c281": a.get("station"), "c282": b.get("station")})
        for knot in sorted(set(a.get("knots", {})) | set(b.get("knots", {}))):
            va, vb = a.get("knots", {}).get(knot), b.get("knots", {}).get(knot)
            if va != vb:
                rows.append({"section": name, "what": f"knot {knot}", "c281": va, "c282": vb})
    where = {side: {name: {"panel": (v["panel"] or {}).get("class"), "also_in": v["also_in"]} for name, v in data.items()}
             for side, data in (("c281", old), ("c282", new))}
    return {"c281_file": str(C281.relative_to(ROOT)), "where": where, "differences": rows}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--c282", type=Path, default=C282)
    args = parser.parse_args(argv)
    result = differences(args.c282)
    if args.json:
        print(json.dumps(result, indent=1))
    else:
        for side, data in result["where"].items():
            print(side, {k: v["panel"] + (f" (also {', '.join(v['also_in'])})" if v["also_in"] else "") for k, v in data.items()})
        for row in result["differences"]:
            print(f"{row['section']}: {row['what']}\n  C281: {row['c281']}\n  C282: {row['c282']}")
        print(f"{len(result['differences'])} differences")
    return 0


if __name__ == "__main__":
    sys.exit(main())
