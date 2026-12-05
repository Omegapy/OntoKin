"""The controls of the decisive rows on the assembled copy (C283, TASK-016; REQ-023; CRITERIA.md, section 4).

    TMPDIR="$(cd "$TMPDIR" && pwd -P)/" .venv/bin/python -B docs/engineering/stage3-geometry-repair-c283/checks/controls.py \
        --output-dir NEW_DIR --record docs/engineering/stage3-geometry-repair-c283/evidence/CONTROLS.json \
        [--views SEQUENCE_DIR/views/CLOSING-VIEWS.json --set ex3] [--bundle FILE]

C283's copy of C282's ``checks/controls.py``, which keeps its bytes. C283 changes: row SL and ``--slot`` are gone (CB
and CV replace SL); each control carries ``result``, ``"passed"`` when the row passes its unviolated copy and its
violated control fails as declared, ``"failed"`` otherwise (``checks/coverage.py`` reads it). CB's control is the
exterior without its floor closures (C282's construction) at every configuration
(``checks/readiness_sequence.py``). **CV's control**
(``--views``, ``--set``): in the compared set of CV at the named configuration (``checks/closing_views.py``'s record),
both controls, the open exterior and C282's construction, must show a line along the closing path in every judged view
(``line_visibility.measure``'s ``shows_line``); CV's own verdict is then decided by the candidate. Without ``--views``
CV's control is recorded as not run, which the coverage evaluation reads as missing. C282's description follows.

For each decisive row (B2, G1, SB, GZ, LP, SL, PR), a deliberately violated value must make the row fail as
declared, on the assembled copy (``exterior_source.engineering()``: the host's copy of ``examples/authoring/
static-exterior-engineering`` at the starting dimensions). The same row is first run on the unviolated copy, which
must pass, so that a failure is the violation's and not the check's. Each violated copy is written from the
generator's text with one change inside one class (``violate``), and delivered fresh through the concise interface.

| Row | Violated value | Declared outcome |
| --- | --- | --- |
| B2 | the hood's five arch sections 1 mm forward of the front axle (``Hood``) | the front arch's centre row fails (departure 1 mm > 0.5 mm) |
| G1 | the nose's closure declared at a half gap of 0.30 mm against the source's 0.125 mm (C281's form) | G1 fails |
| SB | the hood's cowl section 0.05 mm forward (``Hood``), the cabin's in place | SB fails at the cowl, on the delivered mesh and on the sidecar's curves |
| GZ | the windshield's outset moved inside the panel: ``+ 2[mm]`` to ``- 2[mm]`` (``Windshield``) | GZ fails for the windshield: outset below 0, edge not covered from outside |
| LP | each head lamp set back 85 mm in place of 30 mm (``HeadLamp``), behind the bumper's face | LP fails for both head lamps: not proud of the face, centre off its place |
| PR | exercise 1's edit with the rear overhang also moved, 850 to 860 mm, judged against exercise 1's declaration | PR fails: parts that must stay (the rear quarter, the rear window, the rear wheels) change |
| SL | the copy without its two closure strips (``--slot``), measured at the slot's column under both framings | its mean dip exceeds its noise in both framings (``control_fails``) |

PR's run also judges the plain exercise 1 on the assembled copy, which must pass.

``--bundle FILE`` runs the controls on that bundle instead of the assembled copy (TASK-033: the judged revision, read
from the session store). Each violation is then made in the bundle's own entry source, and its modules are kept.
PR's control stays on the assembled copy, because exercise 1's declaration starts from the starting dimensions.
"""
from __future__ import annotations

import argparse
import copy
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
for path in (str(ROOT), str(HERE)):
    if path not in sys.path:
        sys.path.insert(0, path)
import compare_revisions  # noqa: E402
import configurations  # noqa: E402
import exercise_declarations  # noqa: E402
import exterior_declaration  # noqa: E402
import exterior_source  # noqa: E402
import mesh_rows  # noqa: E402

VIOLATIONS = {
    "B2": ("Hood", r'(section\("front-arch-\d", )self\.front_axle_station', r"\1self.front_axle_station + 1[mm]", 5),
    "SB": ("Hood", r'(section\("cowl", self\.front_axle_station - self\.arch_radius - 120\[mm\])', r"\1 + 0.05[mm]", 1),
    "GZ": ("Windshield", r" \+ 2\[mm\]", " - 2[mm]", 10),
    "LP": ("HeadLamp", r"self\.front_overhang - 30\[mm\]", "self.front_overhang - 85[mm]", 1),
}


def violate(text: str, cls: str, pattern: str, replacement: str, count: int) -> str:
    """One change inside one class's block of the source, made exactly ``count`` times."""
    start = re.search(rf"^(public )?class {cls} @ ", text, re.MULTILINE)
    if start is None:
        raise ValueError(f"no class {cls}")
    end = text.index("\n}\n", start.start()) + 3
    block, n = re.subn(pattern, replacement, text[start.start():end])
    if n != count:
        raise ValueError(f"{cls}: expected {count} changes, made {n}")
    return text[:start.start()] + block + text[end:]


def delivered(text: str, work: Path, base_bundle: dict | None = None) -> dict:
    if base_bundle is None:
        _, bundle = exterior_source.bundle(text)
    else:
        bundle = copy.deepcopy(base_bundle)
        bundle["entry"]["source"] = text
    d = configurations.deliver(bundle, work)
    d["values"]["closure_gap"] = d["gaps"]["front_bumper"]
    d["sidecar_json"] = json.loads(d["sidecar"])
    d["bundle"] = bundle
    return d


def rows_of(row: str, d: dict) -> list:
    glb, sidecar, values = d["glb"], d["sidecar_json"], d["values"]
    shape = configurations.tool("parametric_shape_check")
    if row == "B2":
        decl = exterior_declaration.declaration(sidecar, values)
        return [configurations.compact_row(r) for r in shape.check(sidecar, {"arches": decl["arches"]})["rows"] if r["row"] == "B2"]
    if row == "SB":
        return mesh_rows.shared_boundary_rows(glb) + mesh_rows.shared_boundary_sidecar_rows(sidecar)
    if row == "GZ":
        return [r for r in mesh_rows.glazing_rows(glb, sidecar, exterior_source.OUTSET) if r["name"].startswith("windshield")]
    if row == "LP":
        return [r for r in mesh_rows.lamp_rows(glb, values) if "head_lamps" in r["name"]]
    raise ValueError(row)


def summary(rows: list) -> list:
    keep = ("name", "passed", "departure", "largest_distance_m", "proud_of_face_m", "centre_departure_m")
    out = []
    for r in rows:
        s = {k: r[k] for k in keep if k in r}
        if "outset" in r:
            s.update(outset=r["outset"], coverage={k: r["coverage"][k] for k in ("edge_vertices", "uncovered", "passed")})
        out.append(s)
    return out


def pr_controls(work: Path) -> dict:
    """Exercise 1 on the assembled copy, then the same with the rear overhang moved, each judged against exercise 1."""
    declaration = next(e for e in exercise_declarations.declarations()["exercises"] if e["exercise"] == 1)
    _, bundle = exterior_source.bundle(exterior_source.engineering())
    out = {}
    for label, change in (("exercise 1 as declared", [{"path": "car.wheelbase", "value": "2700[mm]"}]),
                          ("exercise 1 with the rear overhang also moved to 860 mm",
                           [{"path": "car.wheelbase", "value": "2700[mm]"}, {"path": "car.rear_overhang", "value": "860[mm]"}])):
        client = configurations.Client(work / label.replace(" ", "-") / "store", work / label.replace(" ", "-") / "outputs", bundle)
        try:
            before = compare_revisions.snapshot(client.ui, client.accepted())
            revision = configurations._accept(client.act("pr", "edit", {"set": change}), label)
            after = compare_revisions.snapshot(client.ui, revision)
        finally:
            client.close()
        result = compare_revisions.judge(before, after, declaration)
        out[label] = {"passed": result["passed"], "summary": result["summary"],
                      "not_as_declared": sorted(p for p, r in result["objects"].items() if not r["matches"])}
    return out


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--record", type=Path, required=True)
    parser.add_argument("--views", type=Path, help="checks/closing_views.py's record (CLOSING-VIEWS.json), for CV's control")
    parser.add_argument("--set", default="ex3", help="the compared set of --views whose controls are read (default ex3)")
    parser.add_argument("--bundle", type=Path, help="run on this bundle (the judged revision) instead of the assembled copy")
    args = parser.parse_args(argv)
    args.output_dir.mkdir(parents=True, exist_ok=False)
    began = time.time()
    base_bundle = json.loads(args.bundle.read_text(encoding="utf-8")) if args.bundle else None
    text = base_bundle["entry"]["source"] if base_bundle else exterior_source.engineering()
    record = {"schema": "ontokin.c283.controls/1", "task": "TASK-031" if base_bundle else "TASK-019",
              "code_revision": subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip(),
              "subject": "the bundle given (--bundle)" if base_bundle else "the assembled copy",
              "pr_subject": "the assembled copy", "controls": {}}
    if base_bundle:
        record["bundle_sha256"] = configurations.sha(json.dumps(base_bundle, indent=1, ensure_ascii=False).encode("utf-8") + b"\n")
    else:
        record["assembled_copy_sha256"] = configurations.sha(exterior_source.bundle(text)[0].encode("utf-8"))
    with tempfile.TemporaryDirectory(prefix="c283-controls-") as tmp:
        tmp = Path(tmp)
        base = delivered(text, tmp / "base", base_bundle)
        (args.output_dir / "assembled.glb").write_bytes(base["glb"])
        (args.output_dir / "assembled.semantic.json").write_bytes(base["sidecar"])
        for row, (cls, pattern, replacement, count) in VIOLATIONS.items():
            violated = violate(text, cls, pattern, replacement, count)
            d = delivered(violated, tmp / row, base_bundle)
            before, after = rows_of(row, base), rows_of(row, d)
            if row == "SB":   # the cowl's rows are the decisive ones; the other boundaries stay as they were
                before = [r for r in before if r["name"].startswith("cowl")]
                after = [r for r in after if r["name"].startswith("cowl")]
            if row == "B2":
                after_decisive = [r for r in after if r["name"].startswith("front arch: centre")]
            else:
                after_decisive = after
            record["controls"][row] = {
                "violation": {"class": cls, "pattern": pattern, "replacement": replacement, "changes": count},
                "unviolated_passes": all(r["passed"] for r in before), "unviolated": summary(before),
                "violated": summary(after), "failed": bool(after_decisive) and not all(r["passed"] for r in after_decisive)}
            print(row, "unviolated passes:", record["controls"][row]["unviolated_passes"], "violated fails:",
                  record["controls"][row]["failed"], flush=True)
        shape = configurations.tool("parametric_shape_check")
        decl = exterior_declaration.declaration(base["sidecar_json"], base["values"])
        nose = next(c for c in decl["closures"] if c["name"] == "nose closure")
        g1 = lambda c: [r for r in shape.check(base["sidecar_json"], {"closures": [c]})["rows"] if r["row"] == "G1"]  # noqa: E731
        plain, moved = g1(nose), g1(dict(copy.deepcopy(nose), half_gap_m=0.0003))
        record["controls"]["G1"] = {"violation": "the nose's closure declared at a half gap of 0.30 mm",
                                    "unviolated_passes": all(r["passed"] for r in plain),
                                    "unviolated": [configurations.compact_row(r) for r in plain],
                                    "violated": [configurations.compact_row(r) for r in moved],
                                    "failed": not all(r["passed"] for r in moved)}
        print("G1", record["controls"]["G1"]["unviolated_passes"], record["controls"]["G1"]["failed"], flush=True)
        pr = pr_controls(tmp / "pr")
        record["controls"]["PR"] = {"runs": pr, "unviolated_passes": pr["exercise 1 as declared"]["passed"],
                                    "failed": not pr["exercise 1 with the rear overhang also moved to 860 mm"]["passed"]}
        print("PR", record["controls"]["PR"]["unviolated_passes"], record["controls"]["PR"]["failed"], flush=True)
    if args.views:
        views = json.loads(args.views.read_text(encoding="utf-8"))
        s = views["sets"][args.set]
        shown = {v: {role: bool(e["measures"][role].get("shows_line")) for role in ("open", "c282")}
                 for v, e in s["views"].items() if e["judged"]}
        record["controls"]["CV"] = {"violation": "the exterior without its closing parts (open) and C282's construction, "
                                                 f"rendered with the candidate in CV's compared set {args.set!r}",
                                    "views_record_sha256": configurations.sha(args.views.read_bytes()),
                                    "set_result": s["result"], "controls_show_a_line": shown,
                                    "unviolated_passes": s["result"] == "passed",
                                    "failed": bool(shown) and all(all(v.values()) for v in shown.values())}
        print("CV", record["controls"]["CV"]["unviolated_passes"], record["controls"]["CV"]["failed"], flush=True)
    else:
        record["controls"]["CV"] = {"not_run": "no --views record given", "failed": False, "unviolated_passes": None}
    for c in record["controls"].values():
        c["result"] = "passed" if c.get("unviolated_passes") and c["failed"] else "failed"
    record["all_controls_fail_as_declared"] = all(c["failed"] for c in record["controls"].values())
    record["seconds"] = round(time.time() - began, 1)
    text_out = json.dumps(record, indent=1, default=str) + "\n"
    if "/Users/" in text_out:
        raise SystemExit("a home-directory path would be recorded")
    args.record.write_text(text_out, encoding="utf-8")
    print(json.dumps({k: {"unviolated_passes": v.get("unviolated_passes"), "failed": v["failed"]}
                      for k, v in record["controls"].items()}, indent=1))
    return 0 if record["all_controls_fail_as_declared"] else 1


if __name__ == "__main__":
    sys.exit(main())
