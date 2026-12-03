"""The preservation comparison of the scope (C281, TASK-017; REQ-003, REQ-004, REQ-012, REQ-018, REQ-020).

    .venv/bin/python -I -B docs/engineering/stage3-arch-correction-c281/checks/preservation.py --base a37914ca --output FILE

This scope's own copy of C280's ``checks/preservation.py``, which keeps its bytes. It compares the candidate
(HEAD) with the scope's base revision:

1. Every directory under ``docs/engineering/`` other than this scope's, by its Git tree identity at the two
   revisions; C279's and C280's directories among them, with their generators and scripts, must be
   unchanged (REQ-003). No adopted specification changes in this scope.
2. Every existing example directory under ``examples/authoring/``, by its tree identity; C280's
   ``corrected-shell`` and ``corrected-shell-engineering`` among them (REQ-003).
3. ``pyproject.toml``'s ``dependencies = []`` at both revisions, and no change at all under ``ontokin/``,
   ``tools/`` or ``tests/`` (REQ-004: the correction stays in the prepared components; the scope's own test
   and check files live in its own directory).
4. The changed files outside the scope's own directory, each with the requirement that it serves.
5. The added lines of the whole diff searched for physical values and simulation words and for
   out-of-scope detail (REQ-020), every hit listed for reading.
6. ``git ls-files`` for binary outputs (GLB, images, engine assets, stores, archives) under the scope's
   paths (REQ-018).
7. The ordinary limits named in the product (REQ-012): the source ceilings and the tessellation limits read
   at both revisions, which must be equal.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[4]
SCOPE = "docs/engineering/stage3-arch-correction-c281"
KEPT_RECORDS = ("docs/engineering/stage3-first-shell-c279", "docs/engineering/stage3-shell-correction-c280")
NEW_EXAMPLES = ("arch-corrected-shell", "arch-corrected-shell-engineering")
PRODUCT = ("ontokin/", "tools/", "tests/")
REQUIREMENT = [
    (r"^examples/authoring/arch-corrected-shell-engineering/", "REQ-005, REQ-007 (the host's engineering copy)"),
    (r"^examples/authoring/arch-corrected-shell/", "REQ-009 (the new starting project)"),
    (r"^docs/workflow/tasks/C281/|^docs/workflow/CURRENT\.json$|^STATUS\.md$", "REQ-001, REQ-019 (task and shared records)"),
    (r"^TRDs/|^Implementation_Plans/", "REQ-001 (the approved TRD and plan, committed unchanged, and their indexes)"),
    (r"^docs/workflow/(memory|knowledge)\.json$|^docs/workflow/KNOWLEDGE\.md$", "REQ-019 (the learning closeout)"),
]
LIMITS = ((r"ontokin/parametric/__init__.py", r"^(MAX_[A-Z_]+)\s*=\s*(.+)$"),
          (r"ontokin/agent_protocol.py", r'"(max_operations|max_elapsed_ms)": (\d+)'))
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
    mapped = []
    for status, path in changed:
        if path.startswith(SCOPE + "/"):
            continue
        req = next((r for pattern, r in REQUIREMENT if re.search(pattern, path)), None)
        mapped.append({"path": path, "status": status, "serves": req})
    product_changed = [m["path"] for m in mapped if m["path"].startswith(PRODUCT)]
    added = [l[1:] for l in git("diff", "-U0", f"{base}..{head}", "--", ".", f":(exclude){SCOPE}", ":(exclude)TRDs",
                                    ":(exclude)Implementation_Plans", ":(exclude)docs/workflow/tasks/C281").splitlines()
             if l.startswith("+") and not l.startswith("+++")]
    hits = sorted({l.strip()[:200] for l in added if re.search(TERMS, l, re.IGNORECASE)})
    tracked = [p for p in git("ls-files", *BINARY).split()
               if p.startswith(SCOPE) or any(p.startswith(f"examples/authoring/{e}") for e in
                                             NEW_EXAMPLES)]
    deps = {"base": dependencies(base), "candidate": dependencies(head)}
    limits = {}
    for path, pattern in LIMITS:
        for rev in (base, head):
            shown = subprocess.run(["git", "show", f"{rev}:{path}"], cwd=ROOT, capture_output=True, text=True)
            found = dict(re.findall(pattern, shown.stdout, re.MULTILINE)) if shown.returncode == 0 else None
            limits.setdefault(path, {})["base" if rev == base else "candidate"] = found
    record = {"schema": "ontokin.c281.preservation/1", "base": base, "candidate": head,
              "command": f".venv/bin/python -I -B {SCOPE}/checks/preservation.py --base {args.base} --output {args.output.name}",
              "kept_records_unchanged": {p: records.get(p, {}).get("unchanged") for p in KEPT_RECORDS},
              "existing_examples_unchanged": example_trees,
              "dependencies": deps | {"empty_at_both": deps["base"] == "[]" and deps["candidate"] == "[]"},
              "product_files_changed": product_changed,
              "limits": limits | {"equal_at_both": all(v["base"] == v["candidate"] for v in limits.values())},
              "engineering_records": records,
              "changed_engineering_records": sorted(k for k, v in records.items() if not v["unchanged"]),
              "changed_files_outside_scope": mapped,
              "unmapped": [m["path"] for m in mapped if m["serves"] is None],
              "term_hits_in_added_lines_outside_scope_records": hits,
              "tracked_binary_outputs": tracked}
    record["passed"] = (all(record["kept_records_unchanged"].values()) and all(example_trees.values())
                        and record["dependencies"]["empty_at_both"] and not product_changed
                        and record["limits"]["equal_at_both"]
                        and not record["changed_engineering_records"] and not record["unmapped"] and not tracked)
    text = json.dumps(record, indent=1) + "\n"
    if "/Users/" in text:
        raise SystemExit("a home-directory path would be recorded")
    args.output.write_text(text, encoding="utf-8")
    print(json.dumps({k: record[k] for k in ("kept_records_unchanged", "product_files_changed", "changed_engineering_records",
                                             "unmapped", "tracked_binary_outputs", "passed")}
                     | {"dependencies": deps, "limits_equal": record["limits"]["equal_at_both"], "hits": len(hits)}))
    for h in hits:
        print("  hit:", h)
    return 0 if record["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
