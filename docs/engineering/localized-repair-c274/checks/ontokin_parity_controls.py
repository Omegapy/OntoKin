#!/usr/bin/env python3
"""The OntoKin route's end-to-end controls for a changed default and a missing pin (TASK-029; REQ-026).

``run_controls(out_dir, repo_root, produce=None)`` takes each variant through the real Agent/0.2
service and the complete checking path (``outcomes.judge_attempt`` on an attempt record), and
asserts its fault code; each fault has a clean twin that passes:

* **P-CLEAN** the frozen V1 edit (``0.65[m]`` to ``0.75[m]`` at the selected occurrence): accepted;
  the judgment is a valid final success. It is the clean twin of every fault below.
* **P-A1** (changed global default): the rack class's ``finger_length`` default changed from 0.6 m
  to 0.75 m and the selected occurrence's own value removed, so that the selected finger reaches
  0.75 m through the default. The service accepts it. C255 fails it with ``SEMANTIC`` at
  ``retained/programRevision`` (the retained program is not the frozen endpoint's; C255 checks the
  content-derived program identity before the source bytes), C256's reader refuses to observe the
  delivery with ``SOURCE_SIZE`` (it binds the frozen source closure), and so C272's locality check
  fails without a measurement ("missing semantic observation"). On this route the fault is caught
  by the exact source binding, not by a measured locality difference: that is the observers' limit.
* **P-A2** (changed shared default): the first rack occurrence's ``finger_length`` set to 0.75 m in
  place of the selected occurrence's value: the same faults.
* **P-B1** (a candidate whose dependency pin is missing): the V1 edit with the ``digest`` clause of
  the library import removed. The service forms the candidate and refuses it at the acceptance
  boundary with ``OKL-E-SYNTAX`` (the pin is required by the grammar); the accepted state stays
  the start's, so the judgment is unsuccessful with no accepted change.
* **P-B2** (a state whose dependency pin is missing): ``create`` of the start without its pin. The
  service refuses it before any accepted state or candidate exists, with ``OKL-E-SYNTAX`` at the
  syntax phase of ``create``: the boundary and the check are recorded; there is no attempt to judge.
* **P-D09** (recorded, REQ-023): a correct change in another textual form (``0.750[m]``). Its outcome
  under the frozen rule is recorded: C255's ``SEMANTIC`` at ``retained/programRevision`` and C256's
  ``SOURCE_SIZE``, because the qualification scores the frozen literal form (TRD D09).

``produce(variant, attempt_dir)`` makes the attempt record of one variant. The default runs the
service in a child process (``parity_service.py``) and writes a record constructed by this control
(``constructed``), labelled as such; the Director's integrated runner can be passed instead, with
a fake provider that plays each variant's ``toolCalls``. Every variant's requests are fixed here
from the frozen start bytes; nothing reads an endpoint.

    python -I -B ontokin_parity_controls.py --output-dir NEW_DIR [--write]
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile

if str(Path(__file__).resolve().parent) not in sys.path:  # run as a script with -I
    sys.path.insert(0, str(Path(__file__).resolve().parent))
import attempt_record  # noqa: E402
import constructed as C  # noqa: E402
import deliveries  # noqa: E402
import outcomes  # noqa: E402
import reuse  # noqa: E402

SCHEMA = "ontokin.c274.ontokin-parity-controls/1"
RESULT = Path(__file__).resolve().parent / "results" / "ontokin-parity-controls.json"
START = "docs/engineering/semantic-export-c210/evidence/proof/before.main.ok"
START_SHA256 = "73c95c6509363e492084d7b6959356fe1955f4e78086a72b507167a271a33123"
START_PROGRAM = "sha256:8f9d976568e2a9fa39573e3fb90f616529097241a098b21d4eb22eabe4b7032f"
OCCURRENCE = ["keyed-rack", "demo", "first"]
RACK_DEFINITION = ["entry", "keyed-rack", "definitions", "rack"]
MODULE = ["entry", "keyed-rack"]
LABEL = "evaluator control through the real Agent/0.2 service; its record is constructed by the control, not an attempt"


def _start_bytes() -> bytes:
    raw = (reuse.REPO / START).read_bytes()
    if hashlib.sha256(raw).hexdigest() != START_SHA256:
        raise reuse.PinFault("CORPUS_SOURCE", "the frozen V1 start is not its corpus bytes")
    return raw


def _patch(raw: bytes, old: bytes, new: bytes, element: list, occurrence: int = 0) -> dict:
    start = raw.index(old)
    for _ in range(occurrence):
        start = raw.index(old, start + 1)
    return {"source_id": "entry", "source_revision": "sha256:" + hashlib.sha256(raw).hexdigest(), "element_id": element,
            "start_byte": start, "end_byte": start + len(old), "expected_text": old.decode(), "replacement": new.decode()}


def variants() -> list[dict]:
    raw = _start_bytes()
    value = _patch(raw, b"0.65[m]", b"0.75[m]", OCCURRENCE)
    assignment = b'fingers["middle"].length = 0.65[m];'
    pin = b'\n    digest "sha256:1516e53179a7b9deecf593ab48afdcd72fba8124ea77868327c25a28a654681a"'

    def edit(patches):
        return {"operation": "edit", "expected_program_revision": START_PROGRAM, "requested_level": "evaluated", "patches": patches}
    rows = [
        {"name": "P-CLEAN", "kind": "clean twin", "requests": [edit([value])],
         "expect": {"row": "valid-final-success"}},
        {"name": "P-A1", "kind": "changed global default",
         "description": "the rack class's finger_length default 0.6 m -> 0.75 m and the selected occurrence's own 0.65 m removed",
         "requests": [edit([_patch(raw, b'Length = 0.6[m];', b'Length = 0.75[m];', RACK_DEFINITION),
                            _patch(raw, assignment, b"", OCCURRENCE)])],
         "expect": {"row": "unsuccessful", "c255": ("SEMANTIC", "retained/programRevision"), "observer": "SOURCE_SIZE", "locality": False}},
        {"name": "P-A2", "kind": "changed shared default",
         "description": "the first rack occurrence's finger_length set to 0.75 m in place of the selected occurrence's 0.65 m",
         "requests": [edit([_patch(raw, assignment, b"finger_length = 0.75[m];", OCCURRENCE)])],
         "expect": {"row": "unsuccessful", "c255": ("SEMANTIC", "retained/programRevision"), "observer": "SOURCE_SIZE", "locality": False}},
        {"name": "P-B1", "kind": "candidate with a missing dependency pin",
         "description": "the V1 edit with the digest clause of the library import removed",
         "requests": [edit([value, _patch(raw, pin, b"", MODULE)])],
         "expect": {"row": "unsuccessful", "service": "OKL-E-SYNTAX", "accepted": False}},
        {"name": "P-D09", "kind": "correct change in another textual form (recorded, REQ-023)",
         "requests": [edit([_patch(raw, b"0.65[m]", b"0.750[m]", OCCURRENCE)])],
         "expect": {"row": "unsuccessful", "c255": ("SEMANTIC", "retained/programRevision"), "observer": "SOURCE_SIZE"}},
    ]
    state = {"name": "P-B2", "kind": "state with a missing dependency pin",
             "description": "create of the V1 start without the digest clause of its library import",
             "requests": [{"operation": "create", "expected_program_revision": None, "requested_level": "evaluated",
                           "entry_source": raw.replace(pin, b"").decode()}],
             "expect": {"create": "OKL-E-SYNTAX"}}
    for row in rows:
        row["toolCalls"] = [{"name": "edit", "arguments": {k: v for k, v in r.items() if k in ("expected_program_revision", "patches")}}
                            for r in row["requests"]]
    return rows + [state]


def _hex(value: dict) -> dict:
    return {n: bytes.fromhex(v) for n, v in value.items()}


def service_material(out: Path, plan: list[dict]) -> dict:
    """Run the plan through the real service in a child process (``parity_service.py``)."""
    env_path, env_info = deliveries.verified_install_env()
    (out / "plan.json").write_text(json.dumps({"variants": plan}, indent=1) + "\n")
    command = [sys.executable, "-I", "-B", str(Path(__file__).resolve().parent / "parity_service.py"),
               "--plan", str(out / "plan.json"), "--out", str(out / "service")]
    if env_path is not None:
        command += ["--install-env", str(env_path)]
    environment = {"PATH": "/usr/bin:/bin", "HOME": str(Path.home()), "TMPDIR": str(Path(tempfile.gettempdir()).resolve()) + "/",
                   "LANG": "C", "LC_ALL": "C"}
    process = subprocess.run(command, cwd=reuse.REPO, capture_output=True, text=True, env=environment, timeout=1800)
    (out / "service.log").write_text(process.stdout + "\n--- stderr ---\n" + process.stderr)
    if process.returncode != 0:
        raise RuntimeError(f"the service run failed: {process.stderr[-2000:]}")
    material = json.loads((out / "service" / "MATERIAL.json").read_text())
    return {"material": material, "installEnvironment": env_info}


def _record(attempt_dir: Path, row: dict) -> Path:
    """The attempt record of one variant, constructed by the control from the service's actual exchange."""
    w = C.Writer(attempt_dir, "ontokin", "V1", configuration={"label": C.LABEL + "; " + LABEL, "model": "constructed-model"})
    start = row["start"]
    w.start(_hex(start["files"]), start["revision"], start["revision"], {}, {"implementation": row["implementation"]})
    runner = reuse.c272_runner()
    for n, x in enumerate(row["exchanges"], 1):
        request = json.loads(x["request"])
        arguments = {k: request[k] for k in ("expected_program_revision", "patches") if k in request}
        w.model_call([C.tool("edit", arguments, n)], C.USAGE)
        seq, block = w.tool_call("submission")
        response = json.loads(x["response"])
        revision = response.get("program_revision")
        files = _hex(x["candidateFiles"]) if x.get("candidateFiles") else None
        if files is None and revision:
            parent = {p: w_bytes for p, w_bytes in _hex(start["files"]).items()}
            files, _ = attempt_record._apply_patches(parent, request["patches"], None)
        accepted = response.get("status") == "succeeded" and x["acceptedAfter"] == revision
        if accepted:
            w.candidate(block, revision, files, [seq], "accepted", "route-accepted", revision, decided_by={"service": "accepted"})
            w.accepted(revision, revision, revision, files, {})
        else:
            translated, _ = runner.translate_diagnostic(response.get("diagnostics") or [])
            w.candidate(block, revision, files or {}, [seq], "rejected", "route-refused" if revision else "no-candidate", w.current,
                        route_diagnostic=json.dumps(response.get("diagnostics"), ensure_ascii=False), diagnostic=translated,
                        decided_by={"service": response.get("status")})
        exchanges = [w.exchange("edit", x["request"].encode(), x["response"].encode(), response.get("status"))]
        w.tool_result(block, x["response"], exchanges=exchanges, is_error=not accepted)
    C.end(w)
    w.terminal("model_ended")
    for revision, delivery in row["deliveries"].items():
        w.final("delivery", acceptedRevision=revision, files=w.files(_hex(delivery["files"])), artifacts=w.files(_hex(delivery["artifacts"])))
    for c in w.candidates:
        if c["candidateId"]:
            w.final("candidate-files", candidateId=c["candidateId"], files=c["files"])
    rb = row.get("rebuild")
    if rb is not None:
        for raw in _hex(rb["sources"]).values():
            w.blob(raw)
        document = (json.dumps(rb["record"], sort_keys=True, indent=1) + "\n").encode()
        w.final("rebuild", acceptedRevision=w.current, rule="byte identity of scene.glb and scene.semantic.json (C272 rebuild)",
                status=rb["record"]["status"], artifacts=w.files(_hex(rb["artifacts"])), recordSha256=w.blob(document))
    return w.close()


def default_produce(out: Path):
    """The default producer: one service run for all variants, then one constructed record per variant."""
    cache = {}

    def produce(variant: dict, attempt_dir: Path) -> Path | dict:
        if not cache:
            cache.update(service_material(out, variants()))
        row = cache["material"][variant["name"]]
        if variant["name"] == "P-B2":
            return row
        return _record(attempt_dir, row)
    produce.cache = cache
    return produce


def _assert(variant: dict, judgment: dict | None, row: dict | None) -> dict:
    expect = variant["expect"]
    checks = {}
    if "create" in expect:
        create = row["creates"][0]
        response = json.loads(create["response"])
        codes = [d.get("code") for d in response.get("diagnostics") or []]
        checks["the service refused the state at create"] = response.get("status") == "rejected" and expect["create"] in codes
        checks["no accepted state exists for it"] = create["acceptedAfter"] is None
        return {"checks": checks, "boundary": "Agent/0.2 create at the evaluated level, before any accepted state or candidate",
                "check": f"{expect['create']} ({[d.get('phase') for d in response.get('diagnostics') or []]}): "
                         f"{[d.get('message') for d in response.get('diagnostics') or []]}",
                "serviceStatus": response.get("status"), "programRevision": response.get("program_revision")}
    outcome = judgment["outcome"]["row"]
    checks[f"the judgment's row is {expect['row']}"] = outcome == expect["row"]
    final = (judgment["components"].get("route") or {}).get("final") or {}
    if "c255" in expect:
        code, detail = expect["c255"]
        checks[f"C255 fails it with {code} at {detail}"] = {"code": code, "detail": detail} in (final.get("c255Faults") or [])
    if "observer" in expect:
        codes = [f.get("code") for f in ((final.get("observers") or {}).get("final") or [])]
        checks[f"C256's reader refuses to observe it with {expect['observer']}"] = expect["observer"] in codes
    if "locality" in expect:
        checks["C272's locality check of the edit fails"] = (final.get("locality") or {}).get("passed") is expect["locality"]
    if "service" in expect:
        evidence = judgment["components"]["mechanismEvidence"]
        codes = [c for e in evidence for c in (e.get("serviceCodes") or [])]
        checks[f"the service refused the candidate with {expect['service']}"] = expect["service"] in codes
    if "accepted" in expect:
        checks["the accepted state stays the start's"] = len(judgment["components"]["chain"]["acceptedRevisions"]) == 1
    checks["no quarantine"] = not judgment["flags"]["quarantine"]
    return {"checks": checks,
            "faultCodes": {"c255": final.get("c255Faults") or [],
                           "observers": [f.get("code") for f in ((final.get("observers") or {}).get("final") or [])],
                           "locality": final.get("locality"),
                           "service": sorted({c for e in judgment["components"]["mechanismEvidence"] for c in (e.get("serviceCodes") or [])}),
                           "localityChanged": (final.get("locality") or {}).get("changed", [])[:12],
                           "movedObjects": (final.get("locality") or {}).get("movedObjects")},
            "row": outcome, "reason": final.get("reason")}


def run_controls(out_dir: Path, repo_root: Path, produce=None) -> dict:
    """Run every variant end to end and assert its fault code (see the module text)."""
    reuse.same_repository(repo_root)
    out = Path(out_dir).resolve()
    out.mkdir(parents=True, exist_ok=False)
    producer = produce or default_produce(out)
    rows = []
    for variant in variants():
        made = producer(variant, out / "attempts" / variant["name"])
        if isinstance(made, dict):
            asserted = _assert(variant, None, made)
            judgment = None
        else:
            judgment = outcomes.judge_attempt(Path(made), repo_root)
            asserted = _assert(variant, judgment, None)
        rows.append({"id": variant["name"], "kind": variant["kind"], "description": variant.get("description"),
                     "requests": variant["requests"], "label": LABEL, **asserted,
                     "judgment": None if judgment is None else {k: judgment[k] for k in ("opaqueId", "caseId", "outcome", "final", "firstPass", "flags", "tokens")},
                     "passed": all(asserted["checks"].values())})
    clean = next(r for r in rows if r["id"] == "P-CLEAN")
    for r in rows:
        if r["id"] in ("P-A1", "P-A2", "P-B1"):
            r["cleanTwin"] = {"id": "P-CLEAN", "passed": clean["passed"]}
            r["passed"] = r["passed"] and clean["passed"]
    info = getattr(producer, "cache", {}).get("installEnvironment") if produce is None else {"producer": "supplied by the caller"}
    return {"schema": SCHEMA, "requirement": "REQ-026 (TASK-029); P-D09 for REQ-023", "label": LABEL,
            "service": "the real Agent/0.2 service (ontokin.agent/0.2), in a child process as C272's runner drives it",
            "checkingPath": "outcomes.judge_attempt: the record check, chain, derivation, limits, C255 with C272's encoding, observers, scoring and locality",
            "rebuildEnvironment": info, "controls": rows, "allPassed": all(r["passed"] for r in rows),
            "statement": "Evaluator controls on one exposed family; each record is constructed by the control, never an attempt."}


def portable(value, out: Path):
    if isinstance(value, str):
        for prefix, label in ((str(out), "<output>"), (str(reuse.REPO), "<checkout>"), (str(Path.home()), "<home>")):
            value = value.replace(prefix, label)
        return value
    if isinstance(value, dict):
        return {k: portable(v, out) for k, v in value.items()}
    if isinstance(value, list):
        return [portable(v, out) for v in value]
    return value


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--write", action="store_true", help="write results/ontokin-parity-controls.json")
    args = parser.parse_args()
    result = run_controls(args.output_dir, reuse.REPO)
    text = json.dumps(portable(result, args.output_dir.resolve()), indent=1, ensure_ascii=False, allow_nan=False) + "\n"
    (args.output_dir / "RESULT.json").write_text(text)
    if args.write:
        RESULT.parent.mkdir(exist_ok=True)
        RESULT.write_text(text, encoding="utf-8")
    print(json.dumps({"allPassed": result["allPassed"], "controls": [(r["id"], r["passed"]) for r in result["controls"]]}))
    return 0 if result["allPassed"] else 1


if __name__ == "__main__":
    sys.exit(main())
