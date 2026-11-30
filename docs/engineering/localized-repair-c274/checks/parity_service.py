#!/usr/bin/env python3
"""The real Agent/0.2 service for the OntoKin parity controls (child process of ``ontokin_parity_controls``).

    python -I -B parity_service.py --plan PLAN.json --out NEW_DIR [--install-env ENV]

For each variant of the plan it opens a new store, creates the program from C253's frozen V1
start bundle (verified by C272's ``corpus_inputs``), sends the variant's Agent/0.2 requests one by
one exactly as the plan states them, and keeps every request and response as the service returned
it. As the trial's collector does after an attempt (TRIAL-CONTRACT.md section 9), it then reads
back the accepted pointer and every program, exports the GLB of every accepted revision through
the service with C272's ``Client.export``, builds its sidecar with C272's ``sidecar`` and rebuilds
the final accepted source with C272's ``rebuild_case`` in a new empty workspace. ``create``
requests of a variant (a state made without the pin) are sent to a project of their own.

This file is the only place where the checks' controls run the product, and only as the route
under test; nothing here judges anything. Each reused file is checked against its pin first.
"""
from __future__ import annotations

import argparse
import base64
import copy
import hashlib
import json
import os
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]


def emit(value) -> bytes:
    """The bytes the CLI binding writes for one response (``agent_cli._emit``)."""
    return (json.dumps(value, ensure_ascii=False, separators=(",", ":"), allow_nan=False) + "\n").encode("utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--plan", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--install-env", type=Path)
    args = parser.parse_args()
    sys.path.insert(0, str(HERE))
    import reuse  # noqa: E402  (pins only)
    for relative in ("runner.py", "rebuild.py", "rebuild_entry.py"):
        reuse.pinned_bytes("docs/engineering/localized-repair-c272/" + relative)
    sys.path.insert(0, str(REPO / "docs/engineering/localized-repair-c272"))
    import rebuild  # noqa: E402
    import runner  # noqa: E402
    sys.path.insert(0, str(REPO))
    from ontokin.program_agent import ProgramAgentService  # noqa: E402  (the route under test)
    plan = json.loads(args.plan.read_text())
    out = args.out.resolve()
    out.mkdir(parents=True, exist_ok=False)
    inputs = runner.corpus_inputs("V1")
    work = out / "rebuild-work"
    if args.install_env is not None:
        (work / "workspaces").mkdir(parents=True)
        (work / "home").mkdir()
        os.symlink(args.install_env, work / "install-env")
    results = {}
    for variant in plan["variants"]:
        name = variant["name"]
        base = out / name
        record = runner.Record(base / "service-record")
        row = {"name": name, "exchanges": [], "creates": []}
        with ProgramAgentService(base / "store", protocol=runner.PROTOCOL) as service:
            client = runner.Client(service, "c274-parity", record, base / "client", "V1")
            created, _ = client.call("create", bundle=inputs["bundle"], expected_program_revision=None, requested_level="evaluated")
            start = created["program_revision"]
            row["start"] = {"revision": start, "files": {n: b.hex() for n, b in runner.program_files(service.read_program("c274-parity", start)).items()}}
            row["implementation"] = copy.deepcopy(service.implementation)
            for k, request in enumerate(variant["requests"]):
                request = copy.deepcopy(request)
                if request["operation"] == "create":
                    bundle = copy.deepcopy(inputs["bundle"])
                    bundle["entry"]["source"] = request.pop("entry_source")
                    request["bundle"] = bundle
                    request["project_id"] = "c274-parity-create"
                else:
                    request["project_id"] = "c274-parity"
                request.update(schema_version=runner.PROTOCOL, request_id=f"c274-parity-{name}-{k + 1:03d}")
                response = service.handle(request)
                exchange = {"request": json.dumps(request, sort_keys=True), "response": emit(response).decode("utf-8"),
                            "status": response.get("status")}
                revision = response.get("program_revision")
                if request["operation"] == "edit" and revision:
                    try:
                        program = service.read_program("c274-parity", revision)
                        exchange["candidateFiles"] = {n: b.hex() for n, b in runner.program_files(program).items()}
                    except Exception as error:  # a candidate the service keeps but cannot read back
                        exchange["candidateFiles"] = None
                        exchange["candidateReadError"] = f"{type(error).__name__}: {error}"
                try:
                    exchange["acceptedAfter"] = service.accepted_revision(request["project_id"])
                except Exception as error:  # a project the service never accepted a state for
                    exchange["acceptedAfter"] = None
                    exchange["acceptedReadError"] = type(error).__name__
                (row["creates"] if request["operation"] == "create" else row["exchanges"]).append(exchange)
            final = service.accepted_revision("c274-parity")
            row["final"] = final
            deliveries = {}
            accepted = [start] + [x["acceptedAfter"] for x in row["exchanges"] if x["acceptedAfter"] != start]
            for revision in dict.fromkeys(accepted):
                program = service.read_program("c274-parity", revision)
                glb, export = client.export(revision, f"collector-{revision[7:19]}")
                deliveries[revision] = {"files": {n: b.hex() for n, b in runner.program_files(program).items()},
                                        "artifacts": {"scene.glb": glb.hex(), "scene.semantic.json": runner.sidecar(program, glb, revision).hex()}}
            row["deliveries"] = deliveries
            if args.install_env is not None:
                sources = {n: bytes.fromhex(v) for n, v in deliveries[final]["files"].items()}
                rb = rebuild.rebuild_case(work, {"install_python": str(work / "install-env/bin/python")}, name, sources)
                portable = {k: v for k, v in rb.items() if k not in ("artifacts", "sources_used")}
                portable["artifacts"] = {n: hashlib.sha256(b).hexdigest() for n, b in (rb.get("artifacts") or {}).items()}
                portable["sources_used"] = {n: hashlib.sha256(b).hexdigest() for n, b in (rb.get("sources_used") or {}).items()}
                row["rebuild"] = {"record": portable, "artifacts": {n: b.hex() for n, b in (rb.get("artifacts") or {}).items()},
                                  "sources": {n: b.hex() for n, b in (rb.get("sources_used") or {}).items()}}
        results[name] = row
    (out / "MATERIAL.json").write_text(json.dumps(results) + "\n")
    print(json.dumps({n: {"final": r["final"], "statuses": [x["status"] for x in r["exchanges"]],
                          "creates": [x["status"] for x in r["creates"]]} for n, r in results.items()}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
