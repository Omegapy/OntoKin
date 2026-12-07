#!/usr/bin/env python3
"""C286 TASK-013: the record of the focused subset and of every changed expectation (REQ-014, REQ-003, REQ-002).

    .venv/bin/python -B docs/engineering/authoring-repair-c286/checks/focused_record.py \
        --log ../OntoKin-local/c286/runs/focused-REVISION.log --revision REVISION \
        --record docs/engineering/authoring-repair-c286/evidence/FOCUSED.json

It reads the log of ``tools/check_authoring.py`` (run with the pinned Blender) for each step's result and the
number of tests each step ran, and it reads ``git diff 7bba2214 -- tests/``: for every existing test file that changed,
the methods whose old lines changed (a test method, a helper of the tests by its name, or a class attribute that
holds an expectation), each of which must stand in ``CHANGED`` below beside the item of the specification's entry for
0.3 that names the change. A changed method that ``CHANGED`` does not name, or a named
method that did not change, fails the record. A test file that only gains methods changes no expectation. It also runs
the documents check of the committed card and help (``python -m ontokin.authoring docs ... --check``).
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import subprocess

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
BASE = "7bba2214"
D5 = "D5 (fitted pages and short cursors)"
D6 = "D6 (the short change result; 0.2's fields under detail: true)"
CHANGED = {  # (file, method): (item of the specification's entry, what changed)
    ("test_authoring_construction.py", "test_a_new_part_with_its_own_identity_and_the_others_unchanged"):
        (D6, "the changed part carries its bounds; the GLB handle is read with detail: true"),
    ("test_authoring_construction.py", "test_the_new_part_is_then_edited_like_any_part"):
        (D6, "the changed part carries its bounds"),
    ("test_authoring_construction.py", "test_a_repeated_request_is_applied_once"):
        (D6, "the base revision is the request's own expected_revision: the short result carries no base_revision "
             "(instantiate and replace)"),
    ("test_authoring_construction.py", "test_the_old_key_ends_and_the_new_part_has_its_own_key_and_class"):
        (D6 + "; D11 item 5 (the new part's bindings)", "the replace result is read with detail: true; the added part "
         "carries its bounds and the removed one none; replacement adds bindings, which the test reads apart"),
    ("test_authoring_handles.py", "test_the_handles_bytes_equal_the_agent02_artifact_bytes"):
        (D6, "the edit asks for detail: true to receive its handles"),
    ("test_authoring_interface.py", "test_no_result_is_cut_in_the_middle"):
        (D5, "a listing over the result bound is a fitted page with a cursor, not result_too_large"),
    ("test_authoring_interface.py", "test_same_bytes_revision_and_artifact_as_agent02"):
        (D6, "the edit asks for detail: true to receive its handles"),
    ("test_authoring_interface.py", "test_v1_result_is_at_most_2048_bytes_with_every_named_field"):
        (D6, "the routine result is the short one, within 2,048 bytes, its part with bounds; 0.2's fields come with "
             "detail: true, within the result bound"),
    ("test_authoring_mcp_cases.py", "test_a_tool_result_over_its_bound_is_an_error_naming_the_bound"):
        (D5, "the protocol case of a listing over the bound shows the fitted page; one item alone over the bound "
             "shows the refusal (test_authoring_paging.py)"),
    ("test_authoring_mcp_cases_large_assembly.py",
     "test_an_edit_of_a_delivered_dimension_then_a_follow_up_and_a_fresh_delivery"):
        (D6, "the handles are read with detail: true"),
    ("test_authoring_mcp_cases_parametric.py", "test_card_state_and_discovery_name_the_profile"):
        ("Version 0.3 (the identifier changes)", "the interface reports ontokin.author/0.3"),
    ("test_authoring_parameters.py", "test_identity_may_be_combined_and_paging_applies_to_objects"):
        (D5, "a cursor belongs to the arguments of the request that received it; another request's is invalid_cursor"),
    ("test_authoring_parametric.py", "test_state_names_the_profile_and_its_destination"):
        ("Version 0.3 (the identifier changes)", "the interface reports ontokin.author/0.3"),
    ("test_authoring_refusals.py", "test_a_reconcile_after_a_later_edit_names_the_edits_own_revision"):
        (D6, "reconcile asks for detail: true to receive the handles"),
    ("test_authoring_registry.py", "test_card_names_each_operation_with_its_purpose_and_required_arguments"):
        ("D1 (two listings)", "the card of --tools all names every operation; the default card names the listed ones"),
    ("test_authoring_registry.py", "test_every_entry_has_exactly_one_state_and_the_interface_is_experimental"):
        ("D1 (two listings)", "the card of --tools all is read"),
    ("test_authoring_registry.py", "test_one_tool_per_operation_each_with_an_input_schema"):
        ("D1 (two listings)", "the tool definitions of --tools all, one per operation"),
    ("test_authoring_registry.py", "test_materials_help_lists_the_material_subset"):
        ("D9 (help examples from the open project)", "the committed help names the project's paint color and the "
                                                     "placeholder path, not the car's"),
    ("test_authoring_scoping.py", "test_cursors_and_selectors_are_the_services_own"):
        (D5, "the interface gives a short cursor in place of the service's, which it keeps and sends back"),
    ("test_authoring_scoping.py", "test_the_same_one_part_edit_returns_no_unchanged_part_at_18_and_100"):
        (D6, "the short result carries no handles; the changed part's bounds may be ready for one size and not for "
             "the other"),
    ("test_parametric_budget.py", "test_the_output_size_limit_registers_no_artifact"):
        (D6, "the edit asks for detail: true to receive its handles"),
    ("test_parametric_identity_comparison.py", "instantiate_patches"):
        ("D4 (several parts in one change)", "a helper of the tests, not a test: it calls the internal construction "
                                             "patch with its new arguments, the assembly and the list of parts; no "
                                             "expectation changes"),
    ("test_parametric_materials.py", "HELP (a class attribute)"):
        ("D9 (help examples from the open project)", "the expectation of "
                                                     "test_the_help_lists_every_material_with_its_factors: the committed "
                                                     "help names the project's paint color, not the car's paint parameter"),
}
STEP = re.compile(r"^(\S+): (passed|FAILED) in ([\d.]+) s", re.M)
RAN = re.compile(r"^Ran (\d+) tests? in ([\d.]+)s", re.M)


def changed_methods() -> dict:
    files = subprocess.run(["git", "diff", "--name-only", "--diff-filter=M", BASE, "--", "tests/"], cwd=ROOT,
                           capture_output=True, text=True).stdout.split()
    out = {}
    for f in files:
        diff = subprocess.run(["git", "diff", "-U0", BASE, "--", f], cwd=ROOT, capture_output=True, text=True).stdout
        old = subprocess.run(["git", "show", f"{BASE}:{f}"], cwd=ROOT, capture_output=True, text=True).stdout.splitlines()
        methods = set()
        for m in re.finditer(r"^@@ -(\d+)(?:,(\d+))? \+\d+(?:,\d+)? @@", diff, re.M):
            start, n = int(m.group(1)), int(m.group(2) or 1)
            if n == 0:
                continue  # lines added only: no expectation of the old test changed
            for i in range(min(start - 1, len(old) - 1), -1, -1):
                if re.match(r"\s+def (\w+)", old[i]):  # a test method, or a helper of the tests, by its name
                    methods.add(re.match(r"\s+def (\w+)", old[i]).group(1))
                    break
                if re.match(r"    ([A-Z][A-Z0-9_]*) = ", old[i]):  # an expectation held in a class attribute
                    methods.add(re.match(r"    ([A-Z][A-Z0-9_]*) = ", old[i]).group(1) + " (a class attribute)")
                    break
                if re.match(r"(class |def )", old[i]):
                    methods.add("(outside a test method)")
                    break
        out[Path(f).name] = sorted(methods)
    return out


def git_head() -> str:
    return subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--log", type=Path, required=True)
    parser.add_argument("--revision", required=True)
    parser.add_argument("--record", type=Path)
    args = parser.parse_args(argv)
    log = args.log.read_text(encoding="utf-8")
    steps = [{"step": name, "result": result, "seconds": float(seconds)} for name, result, seconds in STEP.findall(log)]
    ran = [{"tests": int(n), "seconds": float(s)} for n, s in RAN.findall(log)]
    verdict = re.search(r"^Focused subset: (passed|FAILED) in ([\d.]+) s(.*)$", log, re.M)
    methods = changed_methods()
    docs = subprocess.run([str(ROOT / ".venv/bin/python"), "-B", "-m", "ontokin.authoring", "docs",
                           "docs/engineering/authoring-interface", "--check"], cwd=ROOT, capture_output=True, text=True)
    found = {(f, m) for f, ms in methods.items() for m in ms}
    unnamed = sorted(found - set(CHANGED))
    unchanged = sorted(set(CHANGED) - found)
    record = {
        "record": "C286 TASK-013: the focused subset with the pinned Blender, and every changed expectation",
        "command": "TMPDIR=... .venv/bin/python -B tools/check_authoring.py (the pinned Blender 5.2.5 beside the clone)",
        "revision": args.revision, "log": f"../OntoKin-local/c286/runs/{args.log.name} (outside every checkout)",
        "steps": steps, "tests_ran_per_step": ran,
        "render_steps_run": [s["step"] for s in steps if s["step"].startswith("render")],
        "render_steps_not_run": [] if "render checks not run" not in log else ["render", "render-framing", "render-normals"],
        "verdict": verdict.group(1) if verdict else None,
        "skips_and_failures": sorted(set(re.findall(r"^(?:FAIL|ERROR): (\S+ \([^)]+\))", log, re.M))),
        "skipped_lines": len(re.findall(r"skipped", log)),
        "changed_expectations": [{"file": f, "method": m, "item": CHANGED[(f, m)][0], "change": CHANGED[(f, m)][1]}
                                 for f, m in sorted(CHANGED)],
        "changed_methods_found_in_the_diff": methods,
        "changed_without_an_item": [list(x) for x in unnamed], "named_but_not_changed": [list(x) for x in unchanged],
        "diff_read": f"git diff {BASE} -- tests/ (existing files changed; new files add tests only)",
        "documents_check": {"command": ".venv/bin/python -B -m ontokin.authoring docs docs/engineering/authoring-interface "
                                       "--check", "revision": git_head(), "exit": docs.returncode,
                            "output": (docs.stdout + docs.stderr).strip()[-2000:]}}
    record["passed"] = (record["verdict"] == "passed" and not unnamed and not unchanged
                        and record["documents_check"]["exit"] == 0)
    text = json.dumps(record, indent=1, ensure_ascii=False) + "\n"
    for marker in ("/Users/", "/Volumes/", "/private/"):
        if marker in text:
            raise SystemExit(f"a machine path ({marker}) would be recorded")
    if args.record:
        args.record.write_text(text, encoding="utf-8")
    print(json.dumps({k: record[k] for k in ("verdict", "steps", "changed_without_an_item", "named_but_not_changed",
                                             "passed")}, indent=1))
    return 0 if record["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
