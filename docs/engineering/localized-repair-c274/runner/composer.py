"""The request composer (TASK-018, trial contract section 2).

Everything a thread receives is composed from four frozen sources bound in inputs/INPUTS.json:
the task sheet, the route's reference pack, the route's starting design and the route's tool
definitions. Each is verified by SHA-256 before use, and composing is refused on any difference.
Only the attempt's own route and case are read, so that a trial attempt opens no file of
another case. The composer keeps no state between attempts.
"""
from __future__ import annotations

import dataclasses
import json
import re
from pathlib import Path

from common import EXPOSURE, INPUTS, ROOT, file_set_digest, sha256

ROUTE_KEYS = {"ontokin": "ontokin", "blender_python": "blender-python"}
ENTRY = {"ontokin": "main.ok", "blender_python": "assembly.py"}
OK_WORKSPACE = {"before.main.ok": "main.ok", "after.main.ok": "main.ok", "hinges.ok": "hinges.ok"}


class InputMismatch(RuntimeError):
    """A frozen input differs from its binding; nothing is composed."""


@dataclasses.dataclass
class Composition:
    route: str
    case: str
    system: str
    first_message: str
    tools: list                       # [{"name", "description", "input_schema"}] as sent
    definitions: dict                 # the route's full tool-definition document
    workspace_files: dict             # workspace path -> bytes
    digests: dict                     # what attempt-start records under "inputs"


def section(text: str, name: str) -> str:
    match = re.search(rf"<!-- begin: {re.escape(name)} -->\n(.*?)\n<!-- end: {re.escape(name)} -->", text, re.S)
    if not match:
        raise InputMismatch(f"the task sheet has no section {name}")
    return match.group(1).strip("\n")


def starting_files(route: str, case: str, exposure_path: Path = EXPOSURE) -> dict[str, bytes]:
    """The case's trialWorkspace files of C273's exposure manifest, verified, by workspace path."""
    manifest = json.loads(Path(exposure_path).read_bytes())
    routes = manifest["routes"]
    entries = routes["ontokin" if route == "ontokin" else "blender-python"]["cases"][case]["trialWorkspace"]
    files = {}
    for entry in entries:
        raw = (ROOT / entry["path"]).read_bytes()
        if sha256(raw) != entry["sha256"]:
            raise InputMismatch(f"{entry['path']} differs from the exposure manifest")
        target = entry.get("asInClosure") or OK_WORKSPACE[Path(entry["path"]).name]
        files[target] = raw
    return files


def compose(route: str, case: str, inputs_path: Path = INPUTS, exposure_path: Path = EXPOSURE) -> Composition:
    if route not in ROUTE_KEYS:
        raise InputMismatch(f"unknown route {route}")
    raw_inputs = Path(inputs_path).read_bytes()
    inputs = json.loads(raw_inputs)
    sheet_binding = inputs["taskSheet"]
    sheet_raw = (ROOT / sheet_binding["path"]).read_bytes()
    if sha256(sheet_raw) != sheet_binding["sha256"]:
        raise InputMismatch("the task sheet differs from INPUTS.json")
    sheet = sheet_raw.decode("utf-8")
    rules = section(sheet, sheet_binding["workingRulesSection"])
    request_name = sheet_binding["requestSections"][case]
    request = section(sheet, request_name)

    pack_binding = inputs["packs"][route]
    pack_files, pack_text = {}, []
    for entry in pack_binding["files"]:
        raw = (ROOT / pack_binding["directory"] / entry["path"]).read_bytes()
        if sha256(raw) != entry["sha256"]:
            raise InputMismatch(f"pack file {entry['path']} differs from INPUTS.json")
        pack_files[entry["path"]] = entry["sha256"]
        pack_text.append(f"=== {Path(entry['path']).name} ===\n{raw.decode('utf-8').strip()}")
    if file_set_digest(pack_files) != pack_binding["sha256"]:
        raise InputMismatch("the pack's digest differs from INPUTS.json")

    tools_binding = inputs["toolDefinitions"][route]
    tools_raw = (ROOT / tools_binding["path"]).read_bytes()
    if sha256(tools_raw) != tools_binding["sha256"]:
        raise InputMismatch("the tool definitions differ from INPUTS.json")
    definitions = json.loads(tools_raw)
    tools = [{"name": t["name"], "description": t["description"], "input_schema": t["input_schema"]}
             for t in definitions["tools"]]

    files = starting_files(route, case, exposure_path)
    bound = inputs["startingDesigns"][route][case]
    if {p: sha256(b) for p, b in files.items()} != bound:
        raise InputMismatch("the starting design differs from INPUTS.json")

    system = rules + "\n\n" + "\n\n".join(pack_text) + "\n"
    listing = "\n".join(f"- {path} ({len(raw)} bytes)" for path, raw in sorted(files.items()))
    entry = ENTRY[route]
    first = (f"{request}\n\nYour workspace holds these files:\n{listing}\n\n"
             f"=== {entry} ===\n{files[entry].decode('utf-8')}")
    digests = {"inputsSha256": sha256(raw_inputs), "taskSheetSha256": sheet_binding["sha256"],
               "requestSection": request_name, "packSha256": pack_binding["sha256"],
               "toolDefinitionsSha256": tools_binding["sha256"],
               "startingFiles": {p: sha256(b) for p, b in sorted(files.items())},
               "systemSha256": sha256(system.encode("utf-8")), "firstMessageSha256": sha256(first.encode("utf-8"))}
    return Composition(route, case, system, first, tools, definitions, files, digests)
