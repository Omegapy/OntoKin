"""One Agent/0.2 operation of the OntoKin route, run as a child process (TASK-020).

The runner starts this file with the checkout's interpreter for every service request, so that
it can end the request at the limit for one tool call. It drives the product's own
ProgramAgentService through its request handler, as C272's runner does, and reads the accepted
pointer, a program's files, or a revision's delivery (C272's export and sidecar). It judges
nothing. Its only output is one JSON object on standard output.
"""
from __future__ import annotations

import argparse
import base64
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from common import C272, ROOT, load, sha256  # noqa: E402

sys.path.insert(0, str(ROOT))
PROTOCOL = "ontokin.agent/0.2"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("operation", choices=["request", "accepted", "program", "export", "implementation"])
    parser.add_argument("--store", required=True)
    parser.add_argument("--project", required=True)
    parser.add_argument("--request")
    parser.add_argument("--revision")
    parser.add_argument("--out")
    args = parser.parse_args()
    from ontokin.program_agent import ProgramAgentService  # the product under test
    with ProgramAgentService(Path(args.store), protocol=PROTOCOL) as service:
        if args.operation == "implementation":
            result = {"implementation": service.implementation}
        elif args.operation == "accepted":
            result = {"accepted": service.accepted_revision(args.project)}
        elif args.operation == "request":
            request = json.loads(Path(args.request).read_text(encoding="utf-8"))
            response = service.handle(request)
            result = {"response": response, "accepted": service.accepted_revision(args.project)}
        elif args.operation == "program":
            program = service.read_program(args.project, args.revision)
            files = {program.entry.filename: program.entry.raw}
            for module in program.modules:
                files[module.filename] = module.raw
            result = {"files": {n: base64.b64encode(b).decode() for n, b in files.items()}}
        else:  # export: the collector's delivery of one accepted revision, as C272's runner makes it
            c272 = load("c272_runner", C272 / "runner.py")
            request_id = f"c274-export-{args.revision[-12:]}"
            response = service.handle({"schema_version": PROTOCOL, "project_id": args.project, "request_id": request_id,
                                       "operation": "export", "program_revision": args.revision,
                                       "destination": c272.DESTINATION, "options": dict(c272.EXPORT_OPTIONS)})
            if response["status"] != "succeeded":
                print(json.dumps({"error": "export failed", "response": c272.summarize(response)}))
                return 3
            data, offset, n = bytearray(), 0, 0
            while offset is not None:
                n += 1
                chunk = service.handle({"schema_version": PROTOCOL, "project_id": args.project,
                                        "request_id": f"{request_id}-artifact-{n}", "operation": "artifact",
                                        "artifact_id": response["result"]["artifact_id"], "offset": offset,
                                        "max_bytes": c272.CHUNK})
                data.extend(base64.b64decode(chunk["result"]["data_base64"], validate=True))
                offset = chunk["result"]["next_offset"]
            program = service.read_program(args.project, args.revision)
            glb = bytes(data)
            semantic = c272.sidecar(program, glb, args.revision)
            out = Path(args.out)
            out.mkdir(parents=True, exist_ok=True)
            (out / c272.GLB_NAME).write_bytes(glb)
            (out / c272.SIDECAR_NAME).write_bytes(semantic)
            result = {"artifacts": {c272.GLB_NAME: sha256(glb), c272.SIDECAR_NAME: sha256(semantic)},
                      "report": response["result"].get("report")}
    print(json.dumps(result, ensure_ascii=False, allow_nan=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
