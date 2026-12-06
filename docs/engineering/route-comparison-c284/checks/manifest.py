#!/usr/bin/env python3
"""Check C284's manifest, task files and statements (TASK-009 and TASK-010; REQ-006 to REQ-008, REQ-010).

    .venv/bin/python -I -B docs/engineering/route-comparison-c284/checks/manifest.py [--output FILE]

Checks, each reported with its findings:

- hashes: every manifest entry's SHA-256 values equal the files' bytes, and every task directory is listed;
- disjoint: no task is in both lists, no identifier repeats, practice cases lie under ``tasks/practice`` and scored
  variants under ``tasks/reserved``;
- kinds: the table of kinds for each assembly and set, and every kind appears among the practice cases and among the
  scored variants;
- siblings: at least one practice case and one scored variant replace one of at least three occurrences of a class,
  and each such declaration names its siblings and the property that names the occurrence;
- declarations: a dependent change names parts that must follow and parts that must stay; a construction starts empty
  and names the parts the result must hold; a recovery says how the invalid edit arises, what rejects it, and the
  corrected edit;
- pairs: each scored variant differs from the practice case of the same assembly and kind in more than names: its
  request (the dimension set, the occurrence replaced, or a value) and its expected parts differ;
- statements: no statement holds a mark of the expected outcome or solution text (the words searched for are listed
  in the output);
- specification: every dimension and class that a declaration names occurs in the assembly's SPEC.md.

Exit status 0 when there is no finding.
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

SCOPE = Path(__file__).resolve().parent.parent
KINDS = ["construction", "local-edit", "dependent-change", "replacement", "recovery"]
# Words that would mark an expected outcome or give a solution in a statement. The fallback form
# "(fallback F)" is the shared form of every request that sets a value (PROTOCOL section 5) and is no mark.
MARKS = [r"\breject", r"\binvalid", r"\brecover", r"\berror", r"\bfail", r"\brefus", r"\bdiagnos", r"\bwrong",
         r"\bzero\b", r"\bscored\b", r"\bpractice\b", r"\breserved\b", r"\bexpected\b", r"\bsibling",
         r"\btest\b", r"OKL-", r"\bok\b",
         # solution text: either route's tool or syntax names
         r"\binstantiate\b", r"\bsection_loft\b", r"\brevolve\b", r"\bparent_frame\b", r"\bderive\b",
         r"\bbpy\b", r"\bparts\.py\b", r"\bdesign\.py\b", r"\bdef\b", r"\bimport\b", r"\bpose\(", r"=",
         r"\bedit\b", r"\bsubmit\b", r"\bbuild\b", r"\breplace \w+ with\b"]


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def run() -> dict:
    manifest = json.loads((SCOPE / "MANIFEST.json").read_text(encoding="utf-8"))
    entries = manifest["tasks"]
    findings: dict[str, list] = {k: [] for k in ("hashes", "disjoint", "kinds", "siblings", "declarations", "pairs",
                                                  "statements", "specification")}
    decl, text = {}, {}

    # hashes
    system = (SCOPE / "tasks/SYSTEM.md").read_bytes()
    if sha(system) != manifest["system_sha256"]:
        findings["hashes"].append("tasks/SYSTEM.md differs from the manifest")
    listed = set()
    for e in entries:
        base = SCOPE / e["path"]
        st, de = (base / "statement.md").read_bytes(), (base / "declaration.json").read_bytes()
        if sha(st) != e["statement_sha256"] or sha(de) != e["declaration_sha256"]:
            findings["hashes"].append(f"{e['id']}: a file differs from the manifest")
        if sha((sha(st) + sha(de)).encode()) != e["sha256"]:
            findings["hashes"].append(f"{e['id']}: the task's SHA-256 is not that of its files")
        if not re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ", e.get("fixed_at", "")):
            findings["hashes"].append(f"{e['id']}: no time at which it was fixed")
        listed.add(base.resolve())
        decl[e["id"]], text[e["id"]] = json.loads(de), st.decode("utf-8")
    for d in sorted((SCOPE / "assemblies").glob("*/tasks/*/*")):
        if d.is_dir() and d.resolve() not in listed:
            findings["hashes"].append(f"{d.relative_to(SCOPE)}: a task directory that the manifest does not list")

    # disjoint
    ids = [e["id"] for e in entries]
    if len(ids) != len(set(ids)):
        findings["disjoint"].append("an identifier repeats")
    for e in entries:
        where = "practice" if e["set"] == "practice" else "reserved"
        if f"/tasks/{where}/" not in e["path"] + "/":
            findings["disjoint"].append(f"{e['id']}: set {e['set']} but path {e['path']}")
        if decl[e["id"]]["kind"] != e["kind"] or decl[e["id"]]["task"] != e["id"]:
            findings["disjoint"].append(f"{e['id']}: the declaration's kind or identifier differs from the manifest")
    practice = {e["sha256"] for e in entries if e["set"] == "practice"}
    scored = {e["sha256"] for e in entries if e["set"] == "scored"}
    if practice & scored:
        findings["disjoint"].append("a task is in both lists")

    # kinds
    table = {}
    for e in entries:
        table.setdefault(e["assembly"], {k: {"practice": 0, "scored": 0} for k in KINDS})[e["kind"]][e["set"]] += 1
    if table != manifest["kinds_table"]:
        findings["kinds"].append("the manifest's table of kinds differs from its entries")
    for k in KINDS:
        for s in ("practice", "scored"):
            if not sum(table[a][k][s] for a in table):
                findings["kinds"].append(f"kind {k} has no {s} task")

    # siblings and declarations
    sibling_sets = set()
    for e in entries:
        d = decl[e["id"]]
        if d["kind"] == "replacement":
            r = d["replacement"] or {}
            if len(r.get("siblings", [])) >= 2 and r.get("named_by"):
                same = [p for p in d["expected_parts"] if p in r["siblings"]]
                if len(same) == len(r["siblings"]) and all(s in d["must_stay"] and s in d["must_keep_identity"]
                                                           for s in r["siblings"]):
                    sibling_sets.add(e["set"])
                else:
                    findings["siblings"].append(f"{e['id']}: a sibling is not declared to stay with its identity")
            else:
                findings["siblings"].append(f"{e['id']}: fewer than two siblings, or no naming property")
        if d["kind"] == "dependent-change" and not (d["must_change"] and d["must_stay"]):
            findings["declarations"].append(f"{e['id']}: names no part that must follow or none that must stay")
        if d["kind"] == "construction" and (d["start"] != "empty" or not d["must_exist"]):
            findings["declarations"].append(f"{e['id']}: does not start empty or names no part to build")
        if d["kind"] == "recovery":
            r = d["recovery"] or {}
            if not (r.get("arises") and r.get("expected_rejection") and r.get("corrected") and r.get("violations_of_preferred")):
                findings["declarations"].append(f"{e['id']}: the recovery is not fully declared")
        elif d["recovery"]:
            findings["declarations"].append(f"{e['id']}: a recovery is declared on a task of another kind")
        for role in d["must_change"] + d["must_stay"]:
            if role not in d["expected_parts"]:
                findings["declarations"].append(f"{e['id']}: {role} is judged but has no expected part")
    for s in ("practice", "scored"):
        if s not in sibling_sets:
            findings["siblings"].append(f"no {s} task replaces one of at least three occurrences")

    # pairs
    for e in entries:
        if e["set"] != "scored":
            continue
        twins = [p for p in entries if p["set"] == "practice" and p["assembly"] == e["assembly"] and p["kind"] == e["kind"]]
        for p in twins:
            a, b = decl[e["id"]], decl[p["id"]]
            req_a = {k: v for k, v in a["request"].items() if k != "kind"}
            req_b = {k: v for k, v in b["request"].items() if k != "kind"}
            if req_a == req_b and a["start"] == b["start"]:
                findings["pairs"].append(f"{e['id']} has the request of {p['id']}")
            geo = lambda d: sorted((v["class"], tuple(v["place"]), tuple(map(tuple, v["bounds"])))
                                   for v in d["expected_parts"].values())
            if geo(a) == geo(b):
                findings["pairs"].append(f"{e['id']} expects the parts of {p['id']}")

    # statements
    for tid, t in text.items():
        body = t.split("\n\n")[0]  # the request; the frame paragraph follows
        for m in MARKS:
            if re.search(m, body, flags=re.IGNORECASE):
                findings["statements"].append(f"{tid}: matches {m!r}")

    # specification
    for e in entries:
        d = decl[e["id"]]
        spec = (SCOPE / "assemblies" / e["assembly"] / "SPEC.md").read_text(encoding="utf-8")
        names = set(d["named_dimensions_after"]) | set(d["derived_after"])
        names |= {p["class"] for p in d["expected_parts"].values()}
        names |= {k for p in d["expected_parts"].values() for k in p["values"]}
        if d["request"].get("set"):
            names.add(d["request"]["set"])
        for n in sorted(names):
            if f"`{n}`" not in spec:
                findings["specification"].append(f"{e['id']}: `{n}` does not occur in {e['assembly']}/SPEC.md")

    return {"schema": "ontokin.c284.manifest-check/1", "tasks": len(entries), "kinds_table": table,
            "marks_searched": MARKS, "findings": findings,
            "passed": not any(findings.values())}


def main() -> int:
    result = run()
    out = json.dumps(result, indent=1, ensure_ascii=False) + "\n"
    if "--output" in sys.argv:
        Path(sys.argv[sys.argv.index("--output") + 1]).write_text(out, encoding="utf-8")
    print(json.dumps({"passed": result["passed"], "findings": result["findings"]}, indent=1))
    return 0 if result["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
