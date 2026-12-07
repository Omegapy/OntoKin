"""Entry point of the concise interface: ``python -m ontokin.authoring COMMAND``.

Commands:
  create  Host command: create a project in a program store from a bundle JSON file.
  serve   Start the MCP adapter on standard input and output.
  card    Print the card.
  docs    Write or check the generated card and help topics.
"""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import sys
import time

from . import INTERFACE_ID, registry

FAULT_SWITCH = "ONTOKIN_AUTHOR_EXECUTED_CASES"


def fault_transport(service, plan: dict):
    """For executed protocol cases only: delay or lose the responses of named service requests.

    ``plan`` maps ``delay`` to {request_id_suffix: seconds}, ``lose`` to [request_id_suffix] (every answer lost),
    ``lose_once`` to [request_id_suffix] (the first answer lost, so that the same request sent again is
    answered: C286, TASK-009) and ``delay_once`` to {request_id_suffix: seconds} (the first answer, already
    applied by the service, arrives late, so that the same request sent again is answered: C286, TASK-013). It
    never changes a request or the service; it only changes when or whether an answer arrives.
    """
    from .interface import LostResponse
    delays, lose, once = plan.get("delay", {}), set(plan.get("lose", [])), set(plan.get("lose_once", []))
    late = dict(plan.get("delay_once", {}))

    def transport(request):
        rid = request.get("request_id", "")
        for suffix, seconds in delays.items():
            if rid.endswith(suffix):
                time.sleep(float(seconds))
        response = service.handle(request)
        for suffix in sorted(late):
            if rid.endswith(suffix):
                time.sleep(float(late.pop(suffix)))
        if any(rid.endswith(suffix) for suffix in lose):
            raise LostResponse(rid)
        for suffix in sorted(once):
            if rid.endswith(suffix):
                once.discard(suffix)
                raise LostResponse(rid)
        return response
    return transport


def make_previewer(args):
    if not getattr(args, "blender", None):
        return None
    from .preview import Previewer
    return Previewer(Path(args.blender), session_code=args.session_code, render_timeout=args.render_timeout,
                     fault=getattr(args, "render_fault", None))


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(prog="python -m ontokin.authoring", description=f"{INTERFACE_ID} (experimental)")
    sub = parser.add_subparsers(dest="command", required=True)
    create = sub.add_parser("create", help="create a project from a bundle (host command)")
    for p in (create,):
        p.add_argument("--store", required=True, type=Path)
        p.add_argument("--project", required=True)
        p.add_argument("--outputs", required=True, type=Path)
    create.add_argument("--bundle", required=True, type=Path)
    serve = sub.add_parser("serve", help="start the MCP adapter on standard input and output")
    serve.add_argument("--store", required=True, type=Path)
    serve.add_argument("--project", required=True)
    serve.add_argument("--outputs", required=True, type=Path)
    serve.add_argument("--blender", help="the pinned Blender executable; previews are unavailable without it")
    serve.add_argument("--session-code", help="a short code printed on every contact sheet (model sessions)")
    serve.add_argument("--render-timeout", type=float, default=180.0)
    serve.add_argument("--tool-timeout", type=float, default=30.0)
    serve.add_argument("--tools", choices=("model", "all"), default="model",
                       help="model: list and accept the operations marked for a model (default); "
                            "all: every operation, for hosts and scripted clients")
    serve.add_argument("--log", type=Path, help="also append the adapter's log lines to this file")
    serve.add_argument("--fault-plan", type=Path, help="for executed protocol cases only (see fault_transport)")
    serve.add_argument("--render-fault", choices=("abort",), help="for executed render cases only: the script aborts")
    smoke = sub.add_parser("smoke", help="first-use check: start the adapter, initialize, list tools, read state")
    smoke.add_argument("--store", required=True, type=Path)
    smoke.add_argument("--project", required=True)
    smoke.add_argument("--outputs", required=True, type=Path)
    highlight = sub.add_parser("highlight", help="render the highlight-line view of an accepted revision (host command)")
    highlight.add_argument("--store", required=True, type=Path)
    highlight.add_argument("--project", required=True)
    highlight.add_argument("--outputs", required=True, type=Path)
    highlight.add_argument("--blender", required=True, help="the pinned Blender executable")
    highlight.add_argument("--revision", help="an accepted revision; the accepted one by default")
    highlight.add_argument("--directory", required=True, type=Path, help="a host directory for the views, outside the adapter")
    highlight.add_argument("--framing-of", help="keep the framing of an earlier view (its image name) for a comparable pair")
    highlight.add_argument("--render-timeout", type=float, default=300.0)
    sub.add_parser("card", help="print the card")
    docs = sub.add_parser("docs", help="write or check the generated card and help topics")
    docs.add_argument("directory", type=Path)
    docs.add_argument("--check", action="store_true")
    args = parser.parse_args(argv)

    if args.command == "card":
        sys.stdout.write(registry.card_text())
        return 0
    if args.command == "docs":
        return docs_command(args.directory, check=args.check)
    if args.command == "smoke":
        return smoke_command(args)
    from .interface import AuthoringInterface
    if args.command == "create":
        bundle = json.loads(args.bundle.read_text(encoding="utf-8"))
        with AuthoringInterface.create_project(args.store, args.project, bundle, outputs=args.outputs) as interface:
            print(json.dumps({"project": args.project, "accepted_revision": interface.accepted()}))
        return 0
    if args.command == "highlight":
        return highlight_command(args)
    if (args.fault_plan or args.render_fault) and os.environ.get(FAULT_SWITCH) != "1":
        parser.error(f"--fault-plan and --render-fault are for executed protocol cases only; set {FAULT_SWITCH}=1")
    from .mcp_server import serve_stdio
    # Each service request inside a tool call waits less than the call's own limit, so that the
    # interface can still answer with a structured unknown outcome.
    interface = AuthoringInterface(args.store, args.project, args.outputs, previewer=make_previewer(args),
                                   call_timeout=max(0.1, args.tool_timeout - 2.0), listing=args.tools)
    if args.fault_plan:
        interface._transport = fault_transport(interface.service, json.loads(args.fault_plan.read_text(encoding="utf-8")))
    log = args.log.open("a", encoding="utf-8") if args.log else None
    try:
        serve_stdio(interface, log=log, tool_timeout=args.tool_timeout, render_timeout=args.render_timeout)
    finally:
        interface.close()
        if log is not None:
            log.close()
    return 0


def highlight_command(args) -> int:
    """The highlight-line view (C279, DEC-014): a host diagnostic; the adapter's tool list is unchanged."""
    from .highlight import HighlightRenderer
    from .interface import AuthoringInterface
    from .preview import RenderFailure
    renderer = HighlightRenderer(Path(args.blender), args.directory, render_timeout=args.render_timeout)
    framing = None
    if args.framing_of:
        earlier = next((e for e in renderer.index() if e["image"] == args.framing_of), None)
        if earlier is None:
            print(json.dumps({"outcome": "refused", "reason": f"no earlier view named {args.framing_of}"}))
            return 2
        framing = earlier["camera"]
    with AuthoringInterface(args.store, args.project, args.outputs) as interface:
        revision = args.revision or interface.accepted()
        try:
            entry = renderer.render(interface, revision, framing)
        except RenderFailure as failure:
            print(json.dumps({"outcome": "failed", "reason": failure.reason, "message": failure.message,
                              "registered": False}))
            return 1
    print(json.dumps({"outcome": "rendered", **{k: entry[k] for k in ("revision", "glb_sha256", "image", "image_sha256",
                                                                       "state", "framing_state", "settings_sha256")}}))
    return 0


def smoke_command(args) -> int:
    """Start the adapter as a client would, and print what it answers (no model, no effect)."""
    import os
    from .mcp_client import StdioClient
    client = StdioClient.start(store=args.store, project=args.project, outputs=args.outputs,
                               env={"PATH": os.environ.get("PATH", "/usr/bin:/bin")}, cwd=Path.cwd())
    try:
        version = client.initialize()["result"]["protocolVersion"]
        tools = [tool["name"] for tool in client.request("tools/list")[0]["result"]["tools"]]
        state = client.tool("state", {})["structured"]
        print(json.dumps({"protocolVersion": version, "tools": tools, "accepted_revision": state.get("accepted_revision"),
                          "parts": state.get("parts"), "interface": state.get("interface")}, indent=2))
        ok = version == "2025-11-25" and state.get("accepted_revision") is not None
    finally:
        client.close()
    return 0 if ok else 1


def generated_docs() -> dict[str, str]:
    note = registry.PLACEHOLDER_NOTE
    files = {"CARD.md": f"<!-- Generated from ontokin/authoring/registry.py by `python -m ontokin.authoring docs`. {note} -->\n\n"
             + registry.card_text()}
    for topic in sorted(registry.HELP):
        files[f"help/{topic}.md"] = (f"<!-- Generated from ontokin/authoring/registry.py. {note} -->\n\n"
                                     + registry.help_text(topic))
    return files


def docs_command(directory: Path, *, check: bool) -> int:
    differing = []
    for name, text in generated_docs().items():
        path = directory / name
        if check:
            if not path.is_file() or path.read_text(encoding="utf-8") != text:
                differing.append(name)
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
    if check and differing:
        print("differs from the registry: " + ", ".join(differing), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
