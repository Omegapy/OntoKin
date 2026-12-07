"""C286 TASK-002: assemble BEFORE.json from the breakdown outputs, the attempts records and the counts. Standard library only.

Run from the worktree's root, after breakdown.py (C285's, unchanged), count_calls.py and the tool-definition measure:
    .venv/bin/python -B ../../OntoKin-local/c286/baseline/tools/build_before.py OUT.json

It imports ontokin.authoring.registry from the worktree (which must equal the base revision's ontokin/authoring) to
measure 0.2's tool definitions, and parses C285's REPORT.md sections 2, 4 and 9 to compare its figures.
"""
import datetime
import hashlib
import json
import re
import statistics
import subprocess
import sys
from pathlib import Path

OUT = Path(sys.argv[1])
BASE = "7bba221489cf896628b412ff6853faf3c4770388"
RAW = Path("../../OntoKin-local/c286/baseline")
RAW_REL = "../OntoKin-local/c286/baseline"          # as written in committed records: relative to the clone's root
C285 = Path("docs/engineering/measured-pilot-c285")
C284 = Path("docs/engineering/route-comparison-c284")
KINDS = ("construction", "local-edit", "dependent-change", "replacement", "recovery")
REPORT_KIND = {"construction": "construction", "local edit": "local-edit", "dependent change": "dependent-change",
               "replacement": "replacement", "recovery": "recovery"}
ROUTE_NAME = {"OntoKin": "ontokin", "Blender/Python": "blender"}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def git(*args: str) -> str:
    return subprocess.run(("git",) + args, check=True, capture_output=True, text=True).stdout.strip()


def num(text: str):
    value = float(text.replace(",", "").replace("−", "-"))
    return value


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


# ---------------------------------------------------------------------------------------------- the two breakdowns
measured = load(RAW / "breakdown-c285-measured.json")
practice = load(RAW / "breakdown-c284-practice.json")
recorded_measured = load(C285 / "evidence/BREAKDOWN-MEASURED.json")
recorded_practice = load(C285 / "evidence/BREAKDOWN-PRACTICE.json")
attempts_c285 = {r["attempt"]: r for r in load(C285 / "evidence/ATTEMPTS.json")["rows"]}
attempts_c284 = {a["id"]: a for a in load(C284 / "evidence/ATTEMPTS.json")["attempts"]}


def success_of(set_name: str, row: dict) -> bool:
    if set_name == "measured":
        a = attempts_c285[row["attempt"]]
    else:
        a = attempts_c284[row["attempt"].split("-", 1)[0]]
    assert (a["route"], a["kind"], a["task"]) == (row["route"], row["task_kind"], row["task"]), (a, row)
    return bool(a["successful"])


def figures(rows: list[dict], set_name: str) -> dict:
    lower = [r["attempt"] for r in rows if r["usage_source"] != "result"]
    codes: dict = {}
    for r in rows:
        for k, n in r["errors_by_code"].items():
            codes[k] = codes.get(k, 0) + n
    kinds: dict = {}
    for r in rows:
        for k, n in r["calls_by_kind"].items():
            kinds[k] = kinds.get(k, 0) + n

    def med(key):
        values = [r[key] for r in rows if r[key] is not None]
        return statistics.median(values) if values else None

    successes = [r["attempt"] for r in rows if success_of(set_name, r)]
    return {
        "attempts": len(rows),
        "successful": len(successes),
        "success_count": f"{len(successes)}/{len(rows)}",
        "unsuccessful_attempts": [r["attempt"] for r in rows if r["attempt"] not in successes],
        "attempt_ids": [r["attempt"] for r in rows],
        "requests_sum": sum(r["model_requests"] for r in rows),
        "requests_median": med("model_requests"),
        "context_first_request_median": med("context_first_request"),
        "context_last_request_median": med("context_last_request"),
        "tool_calls_sum": sum(r["tool_calls"] for r in rows),
        "tool_calls_median": med("tool_calls"),
        "calls_that_read_sum": sum(r["calls_that_read"] for r in rows),
        "calls_that_change_or_submit_sum": sum(r["calls_that_change_or_submit"] for r in rows),
        "calls_of_another_kind_sum": sum(r["calls_of_another_kind"] for r in rows),
        "calls_by_kind": dict(sorted(kinds.items())),
        "refusals_sum": sum(r["refusals"] for r in rows),
        "errors_sum": sum(r["errors"] for r in rows),
        "errors_by_code": dict(sorted(codes.items())),
        "counted_tokens_sum": sum(r["counted_tokens"] or 0 for r in rows),
        "counted_tokens_median": med("counted_tokens"),
        "counted_tokens_lower_bound_attempts": lower,
        "counted_tokens_sum_is_lower_bound": bool(lower),
        "counted_tokens_median_is_lower_bound": median_affected(rows, lower),
    }


def median_affected(rows: list[dict], lower: list[str]) -> bool:
    """True when a larger true value of a lower-bound attempt could change the median: that is, when such an attempt
    is not strictly above every value that the median is taken from."""
    if not lower:
        return False
    values = sorted(r["counted_tokens"] for r in rows)
    n = len(values)
    top_of_median = values[n // 2]                      # the upper middle value (even n) or the middle value (odd n)
    return any(r["counted_tokens"] <= top_of_median for r in rows if r["attempt"] in lower)


def grouped(result: dict, set_name: str) -> dict:
    rows = result["rows"]
    routes = sorted({r["route"] for r in rows})
    return {
        "by_route": {route: figures([r for r in rows if r["route"] == route], set_name) for route in routes},
        "by_route_and_task_kind": {f"{route}/{kind}": figures([r for r in rows if r["route"] == route
                                                                and r["task_kind"] == kind], set_name)
                                   for route in routes for kind in KINDS
                                   if any(r["route"] == route and r["task_kind"] == kind for r in rows)},
    }


def same_summaries(mine: dict, theirs: dict) -> dict:
    return {"by_route_equal": mine["by_route"] == theirs["by_route"],
            "by_route_and_task_kind_equal": mine["by_route_and_task_kind"] == theirs["by_route_and_task_kind"]}


measured_groups = grouped(measured, "measured")
practice_groups = grouped(practice, "practice")
# The figures derived here must agree with the breakdown's own summaries wherever both give one.
for groups, raw in ((measured_groups, measured), (practice_groups, practice)):
    for scope in ("by_route", "by_route_and_task_kind"):
        for key, mine in groups[scope].items():
            s = raw[scope][key]
            pairs = [("requests_sum", "sum_model_requests"), ("requests_median", "median_model_requests"),
                     ("context_first_request_median", "median_context_first_request"),
                     ("context_last_request_median", "median_context_last_request"),
                     ("tool_calls_sum", "sum_tool_calls"), ("tool_calls_median", "median_tool_calls"),
                     ("calls_that_read_sum", "sum_calls_that_read"),
                     ("calls_that_change_or_submit_sum", "sum_calls_that_change_or_submit"),
                     ("refusals_sum", "sum_refusals"), ("errors_sum", "sum_errors"),
                     ("counted_tokens_sum", "sum_counted_tokens"), ("counted_tokens_median", "median_counted_tokens"),
                     ("errors_by_code", "errors_by_code"), ("calls_by_kind", "calls_by_kind"), ("attempts", "attempts")]
            for a, b in pairs:
                assert mine[a] == s[b], (key, a, mine[a], s[b])

# ------------------------------------------------------------------------------------- the report's sections 2, 4, 9
report = (C285 / "REPORT.md").read_text(encoding="utf-8")


def section(number: int) -> str:
    start = report.index(f"\n## {number}. ")
    end = report.index("\n## ", start + 1)
    return report[start:end]


def table_rows(text: str) -> list[list[str]]:
    out = []
    for line in text.splitlines():
        if line.startswith("|") and not line.startswith("| ---"):
            out.append([c.strip() for c in line.strip().strip("|").split("|")])
    return out


checks: list[dict] = []


def check(section_name: str, figure: str, report_value, computed_value, source: str):
    checks.append({"section": section_name, "figure": figure, "report": report_value, "computed": computed_value,
                   "computed_from": source, "equal": report_value == computed_value})


mb = measured_groups["by_route"]
mk = measured_groups["by_route_and_task_kind"]

# Section 2: success counts.
s2 = section(2)
for cells in table_rows(s2)[1:]:
    route = ROUTE_NAME[cells[0]]
    got = re.fullmatch(r"(\d+) / (\d+)", cells[1])
    check("2", f"{cells[0]}: successful / started", f"{got.group(1)}/{got.group(2)}", mb[route]["success_count"],
          "evidence/ATTEMPTS.json rows[].successful")
flat2 = " ".join(s2.split())
assert "every kind succeeded 6 of 6 on both routes except the construction on the OntoKin route, 5 of 6" in flat2
for key, f in mk.items():
    expected = "5/6" if key == "ontokin/construction" else "6/6"
    check("2", f"{key}: successful / started (the sentence: every kind 6 of 6 except OntoKin construction, 5 of 6)",
          expected, f["success_count"], "evidence/ATTEMPTS.json rows[].successful")

# Section 4: medians by kind.
s4 = section(4)
rows4 = table_rows(s4)
header = rows4[0]
assert header[1].startswith("OntoKin: counted tokens") and header[4].startswith("Blender/Python: counted tokens"), header
seconds = {}
for r in attempts_c285.values():
    seconds.setdefault(f"{r['route']}/{r['kind']}", []).append(r["seconds"])
for cells in rows4[1:8]:
    if cells[0] not in REPORT_KIND:
        continue
    kind = REPORT_KIND[cells[0]]
    for route, offset in (("ontokin", 1), ("blender", 4)):
        f = mk[f"{route}/{kind}"]
        name = "OntoKin" if route == "ontokin" else "Blender/Python"
        check("4", f"{name} / {kind}: median counted tokens", num(cells[offset]), float(f["counted_tokens_median"]),
              "breakdown rows' counted_tokens")
        check("4", f"{name} / {kind}: median tool calls", num(cells[offset + 1]), float(f["tool_calls_median"]),
              "breakdown rows' tool_calls")
        check("4", f"{name} / {kind}: median seconds (rounded to 0.1 as the report gives it)", num(cells[offset + 2]),
              round(statistics.median(seconds[f"{route}/{kind}"]), 1), "evidence/ATTEMPTS.json rows[].seconds")
flat4 = " ".join(s4.split())
totals = re.search(r"at least ([\d,]+) counted tokens on OntoKin and ([\d,]+) on Blender/Python", flat4)
check("4", "OntoKin: total counted tokens (a lower bound, M01)", num(totals.group(1)),
      float(mb["ontokin"]["counted_tokens_sum"]), "breakdown rows' counted_tokens")
check("4", "Blender/Python: total counted tokens", num(totals.group(2)), float(mb["blender"]["counted_tokens_sum"]),
      "breakdown rows' counted_tokens")

# Section 9: the totals table, the table by route and kind, the calls by kind and the errors by code.
s9 = section(9)
tables9 = [t for t in re.split(r"\n\s*\n", s9) if t.lstrip().startswith("|")]
overall, by_kind = table_rows(tables9[0]), table_rows(tables9[1])
assert overall[0][1:] == ["OntoKin", "Blender/Python"], overall[0]
for cells in overall[1:]:
    label = cells[0]
    for route, value in (("ontokin", cells[1]), ("blender", cells[2])):
        f = mb[route]
        name = "OntoKin" if route == "ontokin" else "Blender/Python"
        if label.startswith("Model requests"):
            total, median = value.split(";")
            check("9", f"{name}: model requests, sum", num(total), float(f["requests_sum"]), "breakdown")
            check("9", f"{name}: model requests, median", num(median), float(f["requests_median"]), "breakdown")
        elif label.startswith("Tool calls"):
            total, median = value.split(";")
            check("9", f"{name}: tool calls, sum", num(total), float(f["tool_calls_sum"]), "breakdown")
            check("9", f"{name}: tool calls, median", num(median), float(f["tool_calls_median"]), "breakdown")
        elif label.startswith("Calls that read"):
            check("9", f"{name}: calls that read, sum", num(value), float(f["calls_that_read_sum"]), "breakdown")
        elif label.startswith("Calls that change"):
            check("9", f"{name}: calls that change or submit, sum", num(value),
                  float(f["calls_that_change_or_submit_sum"]), "breakdown")
        elif label.startswith("Context at the first request"):
            check("9", f"{name}: context at the first request, median", num(value),
                  float(f["context_first_request_median"]), "breakdown")
        elif label.startswith("Context at the last request"):
            check("9", f"{name}: context at the last request, median", num(value),
                  float(f["context_last_request_median"]), "breakdown")
        elif label.startswith("Refusals"):
            check("9", f"{name}: refusals, sum", num(value), float(f["refusals_sum"]), "breakdown")
        elif label.startswith("Tool errors"):
            check("9", f"{name}: errors, sum", num(value), float(f["errors_sum"]), "breakdown")
        else:
            raise SystemExit(f"unread row of section 9: {label}")
columns = ["requests_sum", "tool_calls_sum", "calls_that_read_sum", "calls_that_change_or_submit_sum",
           "context_first_request_median", "context_last_request_median", "refusals_sum", "errors_sum"]
assert by_kind[0] == ["Route / kind", "Requests", "Tool calls", "Reading", "Changing", "Context, first (median)",
                      "Context, last (median)", "Refusals", "Errors"], by_kind[0]
for cells in by_kind[1:]:
    route_name, kind = [x.strip() for x in cells[0].split(" / ")]
    key = f"{ROUTE_NAME[route_name]}/{kind}"
    for column, value in zip(columns, cells[1:]):
        check("9", f"{route_name} / {kind}: {column}", num(value), float(mk[key][column]), "breakdown")
flat9 = " ".join(s9.split())
for route_name, route in (("OntoKin", "ontokin"), ("Blender/Python", "blender")):
    line = re.search(rf"- {re.escape(route_name)}: ([a-z]+ \d+(?:, [a-z]+ \d+)*)\.", flat9).group(1)
    stated = {k: int(v) for k, v in (item.split() for item in line.split(", "))}
    check("9", f"{route_name}: calls by kind", stated, mb[route]["calls_by_kind"], "breakdown")
codes = dict((k, int(v)) for k, v in re.findall(r"- `([a-z_]+)`: (\d+);?", flat9))
check("9", "OntoKin: errors by code", codes, mb["ontokin"]["errors_by_code"], "breakdown")
check("9", "Blender/Python: errors by code (no list in the report: 0 tool errors)", {}, mb["blender"]["errors_by_code"],
      "breakdown")

# The Blender/Python medians by kind of R285 section 4, and the exit limits (twice each), against the TRD's table.
limits_trd = {"construction": (20329.5, 40659), "local-edit": (10263.5, 20527), "dependent-change": (13061, 26122),
              "replacement": (19003, 38006), "recovery": (14825.5, 29651)}
exit_limits = []
for kind, (median, limit) in limits_trd.items():
    computed = mk[f"blender/{kind}"]["counted_tokens_median"]
    exit_limits.append({"kind": kind, "blender_python_median_expected": median, "blender_python_median_computed": computed,
                        "median_equal": float(computed) == float(median), "limit_expected": limit,
                        "limit_computed": 2 * computed, "limit_equal": float(2 * computed) == float(limit)})

# ------------------------------------------------------------------------------------------- C285's OntoKin calls
counts = load(RAW / "counts-c285-ontokin-measured.json")
calls_record = {
    "set": "C285's 30 OntoKin measured attempts (ledger use 'measured', route 'ontokin'), each attempt's calls.json",
    "method": "Script count_calls.py beside the raw outputs. For each call of each attempt, C285's breakdown rule "
              "(checks/breakdown.py classify, imported unchanged) marks it a refusal (result JSON outcome 'refused') "
              "or an error with its code (is_error true; code from result.error.code). The literal-spelling count is "
              "the number of refusals and errors whose result text contains the substring \"found 'mm'\" (the "
              "diagnostic OKL-E-SYNTAX \"Expected ';'; found 'mm'.\"). preview calls are calls whose tool is "
              "'preview'. result_too_large is the number of calls that the rule marks error:result_too_large, checked "
              "against the number of results whose text names \"result_too_large\". A call carries a cursor when its "
              "arguments object has the key 'cursor'; the length is the number of characters of that string.",
    "script": f"{RAW_REL}/tools/count_calls.py",
    "script_sha256": sha256(RAW / "tools/count_calls.py"),
    "command": ".venv/bin/python -I -B ../../OntoKin-local/c286/baseline/tools/count_calls.py "
               "docs/engineering/measured-pilot-c285/evidence/LEDGER.json ../../OntoKin-local/c285/attempts "
               "../../OntoKin-local/c286/baseline/counts-c285-ontokin-measured.json (from the worktree's root)",
    "output": f"{RAW_REL}/counts-c285-ontokin-measured.json",
    "output_sha256": sha256(RAW / "counts-c285-ontokin-measured.json"),
    "attempts_read": counts["attempts_read"],
    "literal_spelling": {
        "refusals_and_errors": counts["literal_spelling"]["refusals_and_errors"],
        "refusals": counts["literal_spelling"]["refusals"], "errors": counts["literal_spelling"]["errors"],
        "attempts": counts["literal_spelling"]["attempts"],
        "attempt_count": len(counts["literal_spelling"]["attempts"]),
        "other_calls_with_substring": counts["literal_spelling"]["other_calls_with_substring"],
        "expected": {"count": 8, "attempts": ["M04", "M20", "M23", "M27", "M34", "M39", "M56", "M60"]},
        "calls": counts["literal_spelling"]["calls"]["refusals"] + counts["literal_spelling"]["calls"]["errors"],
    },
    "preview": {"calls": counts["preview"]["calls"], "attempts": counts["preview"]["attempts"],
                "attempt_count": len(counts["preview"]["attempts"]), "by_attempt": counts["preview"]["by_attempt"],
                "expected": {"calls": 15, "attempts": 9}},
    "result_too_large": {"errors": counts["result_too_large"]["errors_by_breakdown_rule"],
                         "results_naming_the_code": counts["result_too_large"]["results_naming_code_in_text"],
                         "attempts": counts["result_too_large"]["attempts"],
                         "attempt_count": len(counts["result_too_large"]["attempts"]), "expected": 33},
    "cursor_argument": {"calls": counts["cursor_argument"]["calls"], "by_tool": counts["cursor_argument"]["by_tool"],
                        "attempts": counts["cursor_argument"]["attempts"],
                        "attempt_count": len(counts["cursor_argument"]["attempts"]),
                        "length_min": counts["cursor_argument"]["length_min"],
                        "length_max": counts["cursor_argument"]["length_max"],
                        "expected": {"calls": 29, "length_range": [700, 800]}},
}
lit = calls_record["literal_spelling"]
lit["equal"] = (lit["refusals_and_errors"] == 8 and lit["attempts"] == lit["expected"]["attempts"])
pv = calls_record["preview"]
pv["equal"] = pv["calls"] == 15 and pv["attempt_count"] == 9
tl = calls_record["result_too_large"]
tl["equal"] = tl["errors"] == 33 == tl["results_naming_the_code"] == mb["ontokin"]["errors_by_code"].get("result_too_large")
cu = calls_record["cursor_argument"]
cu["equal"] = cu["calls"] == 29 and cu["length_min"] >= 700 and cu["length_max"] <= 800
cu["note"] = "All 29 cursors are between 700 and 800 characters long (shortest and longest as given)."

# -------------------------------------------------------------------------------------------- 0.2's tool definitions
sys.path.insert(0, ".")
from ontokin.authoring import registry  # noqa: E402

defs = registry.tool_definitions()
text_false = json.dumps(defs, separators=(",", ":"), ensure_ascii=False)
text_true = json.dumps(defs, separators=(",", ":"), ensure_ascii=True)
tools = {
    "interface": registry.INTERFACE_ID,
    "code": "ontokin/authoring/registry.py at the base revision (the worktree's file has the base's blob "
            f"{git('rev-parse', f'{BASE}:ontokin/authoring/registry.py')}; git diff --stat {BASE[:8]} -- ontokin is empty)",
    "registry_blob_at_base": git("rev-parse", f"{BASE}:ontokin/authoring/registry.py"),
    "registry_blob_in_worktree": git("hash-object", "ontokin/authoring/registry.py"),
    "tools": len(defs),
    "names": [d["name"] for d in defs],
    "method": "defs = ontokin.authoring.registry.tool_definitions(), the list that the adapter's tools/list returns "
              "(mcp_server.py: reply {'tools': registry.tool_definitions()}); length = "
              "len(json.dumps(defs, separators=(',', ':'), ensure_ascii=False)). The adapter serializes with "
              "interface.compact, which uses the same separators and ensure_ascii=False.",
    "compact_json_characters_ensure_ascii_false": len(text_false),
    "compact_json_characters_ensure_ascii_true": len(text_true),
    "compact_json_utf8_bytes": len(text_false.encode("utf-8")),
    "compact_json_sha256": hashlib.sha256(text_false.encode("utf-8")).hexdigest(),
    "tools_list_result_compact_characters": len(json.dumps({"tools": defs}, separators=(",", ":"), ensure_ascii=False)),
    "which_gives_6578": [name for name, n in (("ensure_ascii=False", len(text_false)), ("ensure_ascii=True", len(text_true)))
                         if n == 6578],
    "note": "Both settings give the same length because every definition is ASCII. The figure is the length of the "
            "list of definitions; the tools/list result object {\"tools\": [...]} adds 10 characters.",
    "expected": {"tools": 13, "compact_json_characters": 6578},
}
tools["equal"] = tools["tools"] == 13 and len(text_false) == 6578

# --------------------------------------------------------------------------------------------------------- the record
script = C285 / "checks/breakdown.py"
breakdown_script = {"path": str(script), "sha256": sha256(script),
                    "git_blob_at_base": git("rev-parse", f"{BASE}:{script}"),
                    "git_blob_in_worktree": git("hash-object", str(script))}
breakdown_script["unchanged"] = breakdown_script["git_blob_at_base"] == breakdown_script["git_blob_in_worktree"]


record = {
    "record": "C286 before figures (TASK-002; REQ-009, REQ-010, REQ-012, REQ-013)",
    "note": "Engineering measurement on development cases that the interface will be tuned on: the before side, read "
            "again from the kept raw records. No attempt was run. The figures describe; they state no advantage of "
            "either route and no outcome of the frozen rule.",
    "base_revision": BASE,
    "worktree_head": git("rev-parse", "HEAD"),
    "observed_at": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    "interface_code_identity": {"interface": "ontokin.author/0.2",
                                "ontokin_authoring_tree_at_base": git("rev-parse", f"{BASE}:ontokin/authoring"),
                                "note": "The tree of ontokin/authoring at the base revision, which both sets ran on "
                                        "as far as this scope reads them (C284's freeze and C285's freeze checks)."},
    "generator": {"script": f"{RAW_REL}/tools/build_before.py", "sha256": sha256(Path(__file__)),
                  "command": ".venv/bin/python -B ../../OntoKin-local/c286/baseline/tools/build_before.py "
                             "docs/engineering/authoring-repair-c286/evidence/BEFORE.json (from the worktree's root, "
                             "after the two breakdown runs and count_calls.py)",
                  "note": "Kept beside the raw outputs, outside every checkout, with breakdown outputs it reads."},
    "breakdown_script": breakdown_script,
    "kinds_of_task": list(KINDS),
    "measured_c285": {
        "set": "C285's 60 measured attempts (M01 to M60): 30 on each route, the ten spent variants WB-S1 to LP-S5, "
               "three repetitions each",
        "command": ".venv/bin/python -I -B docs/engineering/measured-pilot-c285/checks/breakdown.py --ledger "
                   "docs/engineering/measured-pilot-c285/evidence/LEDGER.json --attempts ../../OntoKin-local/c285/attempts "
                   "--use measured --output ../../OntoKin-local/c286/baseline/breakdown-c285-measured.json "
                   "(from the worktree's root)",
        "input": "../OntoKin-local/c285/attempts (kept outside Git)",
        "output": f"{RAW_REL}/breakdown-c285-measured.json",
        "output_sha256": sha256(RAW / "breakdown-c285-measured.json"),
        "success_from": "docs/engineering/measured-pilot-c285/evidence/ATTEMPTS.json rows[].successful",
        "compared_with_recorded": {
            "file": str(C285 / "evidence/BREAKDOWN-MEASURED.json"),
            "file_sha256": sha256(C285 / "evidence/BREAKDOWN-MEASURED.json"),
            "byte_identical": sha256(RAW / "breakdown-c285-measured.json") == sha256(C285 / "evidence/BREAKDOWN-MEASURED.json"),
            "rows_equal": measured["rows"] == recorded_measured["rows"],
            **same_summaries(measured, recorded_measured),
        },
        "lower_bounds": [{"attempt": r["attempt"], "usage_source": r["usage_source"], "counted_tokens": r["counted_tokens"],
                          "note": "Ended at the tool-call limit without a result event; its counted tokens come from "
                                  "the usage of its messages and are a lower bound (C285 REPORT section 11). Every "
                                  "sum that includes it is a lower bound; it is the largest of its group, so the "
                                  "medians of its groups do not change."}
                         for r in measured["rows"] if r["usage_source"] != "result"],
        **measured_groups,
    },
    "practice_c284": {
        "set": "C284's 20 practice attempts (P01 to P20): 10 on each route, the ten practice cases WB-P1 to LP-P5, "
               "one attempt each",
        "command": ".venv/bin/python -I -B docs/engineering/measured-pilot-c285/checks/breakdown.py --dirs "
                   "<the 20 directories ../../OntoKin-local/c284/attempts/P01-WB-P1-ontokin to P20-LP-P5-ontokin> "
                   "--output ../../OntoKin-local/c286/baseline/breakdown-c284-practice.json (from the worktree's root)",
        "input": "../OntoKin-local/c284/attempts/P01-* to P20-* (kept outside Git)",
        "output": f"{RAW_REL}/breakdown-c284-practice.json",
        "output_sha256": sha256(RAW / "breakdown-c284-practice.json"),
        "success_from": "docs/engineering/route-comparison-c284/evidence/ATTEMPTS.json attempts[].successful",
        "compared_with_recorded": {
            "file": str(C285 / "evidence/BREAKDOWN-PRACTICE.json"),
            "recorded_output_sha256": recorded_practice["output_sha256"],
            "output_sha256_equal": "sha256:" + sha256(RAW / "breakdown-c284-practice.json") == recorded_practice["output_sha256"],
            **same_summaries(practice, recorded_practice),
            "note": "BREAKDOWN-PRACTICE.json holds C285's summaries and the SHA-256 of its raw output, not the rows; "
                    "the output here has the same SHA-256, so its rows are the same.",
        },
        "lower_bounds": [r["attempt"] for r in practice["rows"] if r["usage_source"] != "result"],
        **practice_groups,
    },
    "comparison_with_report": {
        "file": str(C285 / "REPORT.md"),
        "file_sha256": sha256(C285 / "REPORT.md"),
        "method": "The report's tables and sentences of sections 2, 4 and 9 are parsed from its text and compared with "
                  "the figures above (numbers compared as numbers). Seconds come from ATTEMPTS.json, not the breakdown.",
        "figures_checked": len(checks),
        "all_equal": all(c["equal"] for c in checks),
        "not_equal": [c for c in checks if not c["equal"]],
        "figures": checks,
    },
    "c285_ontokin_calls": calls_record,
    "tool_definitions_0_2": tools,
    "exit_limits": {
        "source": "TRD's table of R285 section 4 (Blender/Python medians) and its column 'twice the Blender/Python "
                  "median'; computed from the breakdown's Blender/Python rows by kind (six attempts each)",
        "kinds": exit_limits,
        "all_equal": all(e["median_equal"] and e["limit_equal"] for e in exit_limits),
    },
}
record["summary"] = {
    "measured_breakdown_identical_to_recorded": record["measured_c285"]["compared_with_recorded"]["byte_identical"],
    "practice_breakdown_identical_to_recorded": record["practice_c284"]["compared_with_recorded"]["output_sha256_equal"],
    "report_figures_checked": len(checks), "report_figures_equal": sum(c["equal"] for c in checks),
    "success_measured": {r: f["success_count"] for r, f in measured_groups["by_route"].items()},
    "success_practice": {r: f["success_count"] for r, f in practice_groups["by_route"].items()},
    "literal_spelling_equal": lit["equal"], "preview_equal": pv["equal"], "result_too_large_equal": tl["equal"],
    "cursor_equal": cu["equal"], "tool_definitions_equal": tools["equal"],
    "exit_limits_equal": record["exit_limits"]["all_equal"],
}
OUT.write_text(json.dumps(record, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print(json.dumps(record["summary"], indent=1))
print("not equal:", json.dumps(record["comparison_with_report"]["not_equal"], indent=1))
