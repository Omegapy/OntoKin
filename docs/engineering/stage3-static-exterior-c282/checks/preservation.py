"""The preservation baseline and comparison of the scope (C282, TASK-004 and TASK-033; REQ-003, REQ-032, REQ-037, REQ-040).

    .venv/bin/python -I -B docs/engineering/stage3-static-exterior-c282/checks/preservation.py --baseline --base 69b5bbfd --output FILE
    .venv/bin/python -I -B docs/engineering/stage3-static-exterior-c282/checks/preservation.py --base 69b5bbfd --output FILE

This scope's own adaptation of C281's ``checks/preservation.py``, which keeps its bytes.

With ``--baseline`` it records, at the base revision, the Git tree identity of every directory under
``docs/engineering/`` (C279's, C280's and C281's among them), of every existing project under
``examples/authoring/``, of the other preserved paths of the plan, and the ordinary limits and interface bounds
named in the product. That is ``evidence/BASELINE.json`` (TASK-004).

Without it, it compares the candidate (HEAD) with the base:

1. Every directory under ``docs/engineering/`` other than this scope's, by its tree identity; C279's, C280's
   and C281's among them (REQ-003).
2. Every existing example directory under ``examples/authoring/``, by its tree identity (REQ-003).
3. ``pyproject.toml``'s ``dependencies = []`` at both revisions (REQ-037).
4. The changed files outside the scope's own directory, each with the requirement that it serves; product
   changes are expected only where the plan places them (DEC-006, DEC-008), and an unmapped one fails.
5. The ordinary limits and interface bounds (REQ-032, REQ-012): equal at both revisions.
6. ``git ls-files`` for binary outputs under the scope's paths (REQ-039).
7. The added lines outside the scope's records searched for words of excluded domains (REQ-040), every hit
   listed for reading.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[4]
SCOPE = "docs/engineering/stage3-static-exterior-c282"
KEPT_RECORDS = ("docs/engineering/stage3-first-shell-c279", "docs/engineering/stage3-shell-correction-c280",
                "docs/engineering/stage3-arch-correction-c281", "docs/engineering/direction-20261130",
                "docs/engineering/localized-repair-c275")
OTHER_PRESERVED = ("GOAL.md",)
NEW_EXAMPLES = ("static-exterior", "static-exterior-engineering", "exterior-material-set", "instrument-enclosure")
REQUIREMENT = [
    (r"^examples/authoring/static-exterior-engineering/", "REQ-026, REQ-032 (the host's assembled copy)"),
    (r"^examples/authoring/static-exterior/", "REQ-004, REQ-021 (the starting project with the prepared components)"),
    (r"^examples/authoring/exterior-material-set/", "REQ-007 (the material swatches)"),
    (r"^examples/authoring/instrument-enclosure/", "REQ-027 (the non-car project)"),
    (r"^ontokin/authoring/", "REQ-011, REQ-012, REQ-013, REQ-016 (the interface additions of DEC-008)"),
    (r"^docs/engineering/authoring-interface/", "REQ-013 (the interface's specification, DEC-008)"),
    (r"^docs/engineering/parametric-geometry/SPECIFICATION\.md$", "REQ-007 (the material subset, DEC-006)"),
    (r"^docs/user-guide/authoring-interface\.md$", "REQ-013 (the user guide of the interface)"),
    (r"^tests/test_authoring_", "REQ-013 (tests and protocol cases of the additions)"),
    (r"^tests/authoring_support\.py$", "REQ-012, REQ-013 (the test support of the additions: inspect's parameters group, TASK-010)"),
    (r"^ontokin/parametric/service\.py$", "DEC-016, REQ-037 (the owner's narrow repair: the candidate's compilation handed to the comparison, COMPILE-HANDOVER.md)"),
    (r"^tests/test_parametric_compile_handover\.py$", "DEC-016, REQ-037 (the tests of the narrow repair)"),
    (r"^tests/test_parametric_materials\.py$", "REQ-007 (TASK-015: the subset's factors in the help, the swatches and the exterior)"),
    (r"^docs/workflow/tasks/C282/|^docs/workflow/CURRENT\.json$|^STATUS\.md$", "REQ-001, REQ-039 (task and shared records)"),
    (r"^TRDs/|^Implementation_Plans/", "REQ-001 (the approved TRD and plan, committed unchanged, and their indexes)"),
    (r"^docs/workflow/(memory|knowledge)\.json$|^docs/workflow/KNOWLEDGE\.md$|^docs/workflow/CAPABILITIES\.md$",
     "REQ-039 (the learning closeout)"),
]
LIMITS = ((r"ontokin/parametric/__init__.py", r"^(MAX_[A-Z_]+|MIN_[A-Z_]+)\s*=\s*(.+)$"),
          (r"ontokin/agent_protocol.py", r'"(max_operations|max_elapsed_ms|max_objects|max_result_items)": (\d+)'),
          (r"ontokin/authoring/interface.py", r"^(MAX_RESULT_BYTES|PAGE|EDIT_DIAGNOSTICS|CALL_TIMEOUT_S)\s*=\s*(.+)$"),
          (r"ontokin/authoring/mcp_server.py", r"^(MAX_MESSAGE_BYTES|TOOL_TIMEOUT_S|RENDER_TIMEOUT_S)\s*=\s*(.+)$"))
TERMS = (r"\b(mass|inertia|damping|collision|physics|substep|interior|engine bay|opening door|door hinge|"
         r"texture library|normal map|emission|emissive|transmission|transparen\w*|animation clip|simulator)\b")
BINARY = ("*.glb", "*.png", "*.jpg", "*.uasset", "*.umap", "*.sqlite3", "*.tar.gz", "*.blend")


def git(*args) -> str:
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, check=True).stdout


def tree(rev: str, path: str):
    out = subprocess.run(["git", "rev-parse", f"{rev}:{path}"], cwd=ROOT, capture_output=True, text=True)
    return out.stdout.strip() if out.returncode == 0 else None


def dependencies(rev: str) -> str | None:
    text = git("show", f"{rev}:pyproject.toml")
    found = re.search(r"^dependencies\s*=\s*(\[.*?\])", text, re.MULTILINE | re.DOTALL)
    return found.group(1) if found else None


def subdirs(rev: str, path: str) -> list[str]:
    return sorted({p.split("/")[2] for p in git("ls-tree", "-r", "--name-only", rev, path).split()
                   if p.count("/") >= 3})


def limits_at(rev: str) -> dict:
    found_all = {}
    for path, pattern in LIMITS:
        shown = subprocess.run(["git", "show", f"{rev}:{path}"], cwd=ROOT, capture_output=True, text=True)
        found_all[path] = (dict((k, v.split("#")[0].strip()) for k, v in re.findall(pattern, shown.stdout, re.MULTILINE))
                           if shown.returncode == 0 else None)
    return found_all


def baseline(base: str, output: Path, regenerate: Path | None) -> int:
    record = {"schema": "ontokin.c282.baseline/1", "task": "C282", "step": "TASK-004", "requirement": "REQ-003",
              "base_revision": base,
              "command": f".venv/bin/python -I -B {SCOPE}/checks/preservation.py --baseline --base {base[:8]} --output {output.name}",
              "engineering_records_at_base": {f"docs/engineering/{n}": tree(base, f"docs/engineering/{n}")
                                              for n in subdirs(base, "docs/engineering")},
              "examples_at_base": {f"examples/authoring/{n}": tree(base, f"examples/authoring/{n}")
                                   for n in subdirs(base, "examples/authoring")},
              "other_preserved_at_base": {p: tree(base, p) for p in OTHER_PRESERVED},
              "dependencies_at_base": dependencies(base),
              "limits_at_base": limits_at(base)}
    record["kept_records"] = {p: record["engineering_records_at_base"].get(p) for p in KEPT_RECORDS}
    if regenerate is not None:
        result = json.loads(regenerate.read_text(encoding="utf-8"))
        record["c281_regenerate_record"] = result
    text = json.dumps(record, indent=1) + "\n"
    if "/Users/" in text:
        raise SystemExit("a home-directory path would be recorded")
    output.write_text(text, encoding="utf-8")
    print(json.dumps({"engineering_records": len(record["engineering_records_at_base"]),
                      "examples": len(record["examples_at_base"]), "kept_records": record["kept_records"]}))
    return 0 if all(record["kept_records"].values()) else 1


def compare(base: str, output: Path) -> int:
    head = git("rev-parse", "HEAD").strip()
    records = {}
    for name in subdirs(base, "docs/engineering"):
        path = f"docs/engineering/{name}"
        if path == SCOPE:
            continue
        a, b = tree(base, path), tree(head, path)
        records[path] = {"unchanged": a == b, "base_tree": a, "candidate_tree": b}
    example_trees = {f"examples/authoring/{e}": tree(base, f"examples/authoring/{e}") == tree(head, f"examples/authoring/{e}")
                     for e in subdirs(base, "examples/authoring")}
    other = {p: tree(base, p) == tree(head, p) for p in OTHER_PRESERVED}
    changed = [line.split("\t") for line in git("diff", "--name-status", f"{base}..{head}").splitlines()]
    mapped = []
    for status, *paths in changed:
        path = paths[-1]
        if path.startswith(SCOPE + "/"):
            continue
        req = next((r for pattern, r in REQUIREMENT if re.search(pattern, path)), None)
        mapped.append({"path": path, "status": status, "serves": req})
    added = [l[1:] for l in git("diff", "-U0", f"{base}..{head}", "--", ".", f":(exclude){SCOPE}", ":(exclude)TRDs",
                                    ":(exclude)Implementation_Plans", ":(exclude)docs/workflow/tasks/C282").splitlines()
             if l.startswith("+") and not l.startswith("+++")]
    hits = sorted({l.strip()[:200] for l in added if re.search(TERMS, l, re.IGNORECASE)})
    tracked = [p for p in git("ls-files", *BINARY).split()
               if p.startswith(SCOPE) or any(p.startswith(f"examples/authoring/{e}/") for e in NEW_EXAMPLES)]
    deps = {"base": dependencies(base), "candidate": dependencies(head)}
    limits = {"base": limits_at(base), "candidate": limits_at(head)}
    record = {"schema": "ontokin.c282.preservation/1", "base": base, "candidate": head,
              "command": f".venv/bin/python -I -B {SCOPE}/checks/preservation.py --base {base[:8]} --output {output.name}",
              "kept_records_unchanged": {p: records.get(p, {}).get("unchanged") for p in KEPT_RECORDS},
              "existing_examples_unchanged": example_trees,
              "other_preserved_unchanged": other,
              "dependencies": deps | {"empty_at_both": deps["base"] == "[]" and deps["candidate"] == "[]"},
              "limits": limits | {"equal_at_both": limits["base"] == limits["candidate"]},
              "engineering_records": records,
              "changed_engineering_records": sorted(k for k, v in records.items() if not v["unchanged"]
                                                    and k != "docs/engineering/authoring-interface"
                                                    and k != "docs/engineering/parametric-geometry"),
              "changed_files_outside_scope": mapped,
              "unmapped": [m["path"] for m in mapped if m["serves"] is None],
              "term_hits_in_added_lines_outside_scope_records": hits,
              "tracked_binary_outputs": tracked}
    record["passed"] = (all(record["kept_records_unchanged"].values()) and all(example_trees.values())
                        and all(other.values()) and record["dependencies"]["empty_at_both"]
                        and record["limits"]["equal_at_both"]
                        and not record["changed_engineering_records"] and not record["unmapped"] and not tracked)
    text = json.dumps(record, indent=1) + "\n"
    if "/Users/" in text:
        raise SystemExit("a home-directory path would be recorded")
    output.write_text(text, encoding="utf-8")
    print(json.dumps({k: record[k] for k in ("kept_records_unchanged", "changed_engineering_records", "unmapped",
                                             "tracked_binary_outputs", "passed")}
                     | {"dependencies": deps, "limits_equal": record["limits"]["equal_at_both"], "hits": len(hits)}))
    for h in hits:
        print("  hit:", h)
    return 0 if record["passed"] else 1


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--base", required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--baseline", action="store_true")
    parser.add_argument("--regenerate-record", type=Path)
    args = parser.parse_args(argv)
    base = git("rev-parse", args.base).strip()
    if args.baseline:
        return baseline(base, args.output, args.regenerate_record)
    return compare(base, args.output)


if __name__ == "__main__":
    raise SystemExit(main())
