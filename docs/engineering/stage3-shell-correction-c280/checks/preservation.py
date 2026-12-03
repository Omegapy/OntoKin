"""The preservation comparison of the scope (C280, TASK-043; REQ-004, REQ-005, REQ-036, REQ-038, REQ-040, REQ-042).

    .venv/bin/python -I -B docs/engineering/stage3-shell-correction-c280/checks/preservation.py --base 423be7ac --output FILE

The form of C279's ``checks/preservation.py``. It compares the candidate (HEAD) with the scope's base
revision:

1. Every directory under ``docs/engineering/`` other than this scope's, by its Git tree identity at the two
   revisions. The two adopted specifications that the scope changes on purpose (``parametric-geometry``
   and ``authoring-interface``) are listed apart with their changed files. C279's directory, the generator
   ``checks/body_source.py`` among its files, must be unchanged (REQ-004).
2. The sources ``examples/authoring/body-section`` and ``examples/authoring/compact-car-shell``, by their
   tree identity (REQ-004), and every other existing example directory (REQ-005).
3. ``pyproject.toml``'s ``dependencies = []`` at both revisions (REQ-036), and no Python file directly in
   ``ontokin/`` changed.
4. The changed files outside the scope's own directory, each with the requirement that it serves, and for
   each changed existing test the lines it removes, so that a reader sees that no test was removed or
   weakened (REQ-040).
5. The added lines of the whole diff searched for physical values and simulation words and for
   out-of-scope detail (REQ-042), every hit listed for reading.
6. ``git ls-files`` for binary outputs (GLB, images, engine assets, stores, archives) under the scope's
   paths (REQ-038).
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[4]
SCOPE = "docs/engineering/stage3-shell-correction-c280"
C279 = "docs/engineering/stage3-first-shell-c279"
SPECS = ("docs/engineering/parametric-geometry", "docs/engineering/authoring-interface")
KEPT_SOURCES = ("examples/authoring/body-section", "examples/authoring/compact-car-shell")
REQUIREMENT = [
    (r"^ontokin/parametric/(curves|recipe|backend|catalog|delivery|__init__)\.py$",
     "REQ-005, REQ-007, REQ-008, REQ-010 (the knotwise and square section joints; the 0.4 sidecar)"),
    (r"^ontokin/authoring/registry\.py$", "REQ-026 (accurate help on the new joints)"),
    (r"^tools/parametric_shape_check\.py$", "REQ-009, REQ-011 (rows O1, O2, G1, G2 and the closing span, computed independently)"),
    (r"^tools/parametric_deviation_bound\.py$", "REQ-013 (the bound for the new joints)"),
    (r"^tools/verify_parametric_glb\.py$", "REQ-008 (the 0.4 sidecar read by the GLB checker)"),
    (r"^tests/parametric_(check_controls|section_cases)\.py$|^tests/test_parametric_(section_option|shape_check)\.py$",
     "REQ-009, REQ-011, REQ-012 (controls and focused cases)"),
    (r"^tests/test_parametric_body_dimensions\.py$", "REQ-018, REQ-019 (the targets and the bindings of the corrected copy)"),
    (r"^examples/authoring/section-option-cover/", "REQ-015 (the non-car example of the option)"),
    (r"^examples/authoring/corrected-shell-engineering/", "REQ-016, REQ-017 (the host's engineering copy)"),
    (r"^examples/authoring/corrected-shell/", "REQ-022 (the minimal starting project)"),
    (r"^docs/engineering/parametric-geometry/", "REQ-006, REQ-013 (section 4.7, the deviation bound)"),
    (r"^docs/engineering/authoring-interface/", "REQ-026 (the help on the section joints)"),
    (r"^docs/workflow/tasks/C280/|^docs/workflow/CURRENT\.json$|^STATUS\.md$", "REQ-001, REQ-039 (task and shared records)"),
    (r"^TRDs/|^Implementation_Plans/", "REQ-001 (the approved TRD and plan, committed unchanged, and their indexes)"),
]
TERMS = r"\b(mass|inertia|damping|collision|physics|substep|capture|glazing|glass|lamp|interior|panel split|engine bay)\b"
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


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--base", required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args(argv)
    head = git("rev-parse", "HEAD").strip()
    base = git("rev-parse", args.base).strip()
    folders = sorted({p.split("/")[2] for p in git("ls-tree", "-r", "--name-only", base, "docs/engineering").split()
                      if p.count("/") >= 3})
    records = {}
    for name in folders:
        path = f"docs/engineering/{name}"
        if path == SCOPE:
            continue
        a, b = tree(base, path), tree(head, path)
        records[path] = {"unchanged": a == b, "base_tree": a, "candidate_tree": b}
    examples = sorted({p.split("/")[2] for p in git("ls-tree", "-r", "--name-only", base, "examples/authoring").split()
                       if p.count("/") >= 3})
    example_trees = {f"examples/authoring/{e}": tree(base, f"examples/authoring/{e}") == tree(head, f"examples/authoring/{e}")
                     for e in examples}
    changed = [line.split("\t") for line in git("diff", "--name-status", f"{base}..{head}").splitlines()]
    mapped, removed_test_lines = [], {}
    for status, path in changed:
        if path.startswith(SCOPE + "/"):
            continue
        req = next((r for pattern, r in REQUIREMENT if re.search(pattern, path)), None)
        mapped.append({"path": path, "status": status, "serves": req})
        if status == "M" and path.startswith("tests/"):
            removed_test_lines[path] = [l[1:].strip() for l in git("diff", "-U0", f"{base}..{head}", "--", path).splitlines()
                                        if l.startswith("-") and not l.startswith("---")]
    top_level = [m["path"] for m in mapped if re.fullmatch(r"ontokin/[^/]+\.py", m["path"])]
    added = [l[1:] for l in git("diff", "-U0", f"{base}..{head}", "--", ".", f":(exclude){SCOPE}", ":(exclude)TRDs",
                                    ":(exclude)Implementation_Plans", ":(exclude)docs/workflow/tasks/C280").splitlines()
             if l.startswith("+") and not l.startswith("+++")]
    hits = sorted({l.strip()[:200] for l in added if re.search(TERMS, l, re.IGNORECASE)})
    tracked = [p for p in git("ls-files", *BINARY).split()
               if p.startswith(SCOPE) or any(p.startswith(f"examples/authoring/{e}") for e in
                                             ("corrected-shell", "corrected-shell-engineering", "section-option-cover"))]
    deps = {"base": dependencies(base), "candidate": dependencies(head)}
    record = {"schema": "ontokin.c280.preservation/1", "base": base, "candidate": head,
              "command": f".venv/bin/python -I -B {SCOPE}/checks/preservation.py --base {args.base} --output {args.output.name}",
              "c279_records_unchanged": records.get(C279, {}).get("unchanged"),
              "c279_generator_unchanged": tree(base, f"{C279}/checks/body_source.py") == tree(head, f"{C279}/checks/body_source.py"),
              "kept_sources_unchanged": {p: example_trees.get(p) for p in KEPT_SOURCES},
              "existing_examples_unchanged": example_trees,
              "dependencies": deps | {"empty_at_both": deps["base"] == "[]" and deps["candidate"] == "[]"},
              "top_level_ontokin_python_changed": top_level,
              "engineering_records": records,
              "changed_engineering_records": sorted(k for k, v in records.items() if not v["unchanged"] and k not in SPECS),
              "adopted_specifications_changed": {k: [m["path"] for m in mapped if m["path"].startswith(k + "/")]
                                                 for k in SPECS if not records.get(k, {}).get("unchanged", True)},
              "changed_files_outside_scope": mapped,
              "unmapped": [m["path"] for m in mapped if m["serves"] is None],
              "lines_removed_from_existing_tests": removed_test_lines,
              "term_hits_in_added_lines_outside_scope_records": hits,
              "tracked_binary_outputs": tracked}
    record["passed"] = (record["c279_records_unchanged"] and record["c279_generator_unchanged"]
                        and all(record["kept_sources_unchanged"].values()) and all(example_trees.values())
                        and record["dependencies"]["empty_at_both"] and not top_level
                        and not record["changed_engineering_records"] and not record["unmapped"] and not tracked)
    text = json.dumps(record, indent=1) + "\n"
    if "/Users/" in text:
        raise SystemExit("a home-directory path would be recorded")
    args.output.write_text(text, encoding="utf-8")
    print(json.dumps({k: record[k] for k in ("c279_records_unchanged", "c279_generator_unchanged", "kept_sources_unchanged",
                                             "top_level_ontokin_python_changed", "changed_engineering_records", "unmapped",
                                             "tracked_binary_outputs", "passed")} | {"dependencies": deps, "hits": len(hits)}))
    for h in hits:
        print("  hit:", h)
    for path, lines in removed_test_lines.items():
        print("  removed from", path, lines)
    return 0 if record["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
