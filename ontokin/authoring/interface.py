"""The concise authoring interface ``ontokin.author/0.3`` around the program service at ``ontokin.agent/0.2``.

A project of profile ``construction-0.1`` uses the service's own binding; a project of profile
``parametric-0.1`` uses its parametric binding (``ontokin/parametric/service.py``), with the same
envelope, store, request identities and expected-revision check (C277, ENTRY-BOUNDARY.md).

Every effect goes through the existing service: its request identities and receipts, its
expected-revision check, its validation, its store and its exporter. The interface builds the
service's requests, waits for each within a declared time limit, and condenses the responses.
It keeps no request identities of its own: the derived identities ``REQUEST_ID#target<i>``,
``REQUEST_ID#base`` and ``REQUEST_ID#export`` are recorded by the service like any other.
"""
from __future__ import annotations

import base64
import json
import re
from pathlib import Path
import threading
import uuid

from . import INTERFACE_ID, bounds, interface_code_sha256, registry
from .handles import ArtifactFiles, sha256
from .schema import SchemaViolation, validate
from ..values import UNITS

SERVICE_PROTOCOL = "ontokin.agent/0.2"
SOURCE_PROFILE = "construction-0.1"
DESTINATION = "ontokin.glb/0.2"
PARAMETRIC_PROFILE = "parametric-0.1"
DESTINATIONS = {SOURCE_PROFILE: DESTINATION, PARAMETRIC_PROFILE: "ontokin.parametric-glb/0.1"}
EXPORT_OPTIONS = {"helpers": False}
SIDECAR_FEATURES = ("stable_identities", "dimensions_units_frames")

MAX_RESULT_BYTES = 16384
ONE_PART_RESULT_BYTES = 1000  # an accepted change of one part, without detail (section D10)
PAGE = 20
EDIT_DIAGNOSTICS = 3
CALL_TIMEOUT_S = 30.0
EDIT_GLB_WAIT_S = 10.0
CHUNK = 65536
TERMINAL = {"succeeded", "rejected", "failed", "cancelled", "unknown_outcome"}


class LostResponse(Exception):
    """Raised by a transport when the service's response did not reach the interface."""


class AuthoringError(Exception):
    def __init__(self, code: str, message: str, next_action: str, **details):
        super().__init__(message)
        self.code, self.message, self.next_action, self.details = code, message, next_action, details


def _together(errors: list) -> AuthoringError:
    """One refusal naming every problem found (C286, the specification's section D11): the first problem's code,
    message and details, and every problem in its diagnostics (``items``)."""
    if len(errors) == 1:
        return errors[0]
    first = errors[0]
    combined = AuthoringError(first.code, first.message, " ".join(dict.fromkeys(e.next_action for e in errors)),
                              **first.details)
    combined.items = [item for e in errors
                      for item in (getattr(e, "items", None) or [{"code": e.code, "message": e.message}])]
    return combined


class _Unknown(Exception):
    def __init__(self, request_id: str, why: str):
        super().__init__(why)
        self.request_id, self.why = request_id, why


def compact(value) -> bytes:
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"), allow_nan=False).encode("utf-8")


def source_profile(text: str) -> str:
    """The profile that an entry source names in its header (construction-0.1 when it names none).

    It reads the header as the parser does (``ontokin/syntax02.py``): the 0.2 lexer, the declared
    version and the profile line that ``parametric.entry.declared_profile`` finds, so a comment or
    a string that only looks like a profile line selects nothing (review 1, M2). A source that the
    lexer refuses keeps the default binding, whose service then reports the error.
    """
    from ..parametric.entry import declared_profile
    from ..syntax import lex
    from ..syntax02 import RESERVED_02, VERSION
    try:
        tokens = lex(text, reserved=RESERVED_02)
    except Exception:
        return SOURCE_PROFILE
    declared = (tokens[1].value if len(tokens) > 2 and tokens[0].kind == "ontokin"
                and tokens[1].kind == "STRING" else None)
    if declared == VERSION and declared_profile(tokens) == PARAMETRIC_PROFILE:
        return PARAMETRIC_PROFILE
    return SOURCE_PROFILE


def _stored_profile(store: Path, project: str) -> str | None:
    if not Path(store).exists():
        return None
    from ..program_agent import ProgramAgentService
    service = ProgramAgentService(Path(store), protocol=SERVICE_PROTOCOL)
    try:
        accepted = service.accepted_revision(project)
        if accepted is None:
            return None
        program = service.read_program(project, accepted)
        return source_profile(program.sources[program.entry.source_id].raw.decode("utf-8"))
    finally:
        service.close()


def _short(text, limit: int = 200):
    if not isinstance(text, str):
        return text
    return text if len(text) <= limit else text[: limit - 1] + "…"


PARAMETER_SOURCE_CHARS = 160
PARAMETER_DEPENDENCIES = 20
_NOT_PLAIN = object()
_ROOT_NAME = re.compile(r"[A-Za-z_][A-Za-z0-9_]*")


def _class_index(program) -> dict:
    """Every class of the entry and of the bundle's module units, by its definition identity as inspection
    names it, with the unit that declares it and the identity of its base class (None when it has none or
    when the base cannot be resolved in the bundle)."""
    from ..syntax02 import parse_source_unit
    trees, units = {}, {}
    for unit in (program.entry, *program.modules):
        units[unit.source_id] = unit
        try:
            trees[unit.source_id] = parse_source_unit(unit)
        except Exception:
            if unit is program.entry:
                raise
    packages = {(unit.package_id, unit.version): unit.source_id for unit in program.modules}
    index, by_name = {}, {}
    for source_id, tree in trees.items():
        unit = units[source_id]
        module_key = tree.data["module_key"]
        prefix = (f"entry/{module_key}/definitions/" if unit.package_id is None
                  else f"package/{unit.package_id}/{module_key}/definitions/")
        for node in tree.data["classes"]:
            class_id = prefix + node.data["key"]
            index[class_id] = {"node": node, "unit": unit, "base": None}
            by_name[(source_id, node.data["name"])] = class_id
    for record in index.values():
        parts = record["node"].data.get("base_parts") or ()
        source_id = record["unit"].source_id
        if len(parts) == 1:
            record["base"] = by_name.get((source_id, parts[0]))
        elif len(parts) == 2:
            imported = next((node for node in trees[source_id].data.get("imports", [])
                             if node.data["name"] == parts[0]), None)
            if imported is not None:
                target = packages.get((imported.data["package_id"], imported.data["version"]))
                record["base"] = by_name.get((target, parts[1]))
    return index


def _chain(index: dict, class_id: str) -> list[str]:
    """A class and its base classes, the class first; a cycle ends the chain."""
    chain = []
    while class_id in index and class_id not in chain:
        chain.append(class_id)
        class_id = index[class_id]["base"]
    return chain


def _members(index: dict, class_id: str, kinds=("param", "derive")) -> dict:
    """The members of the given kinds that a class declares or inherits, base classes' first in declaration
    order, each with the identity of the class that declares it; a member a derived class declares again
    keeps its place and takes the derived declaration."""
    members: dict[str, tuple] = {}
    for current in reversed(_chain(index, class_id)):
        for member in index[current]["node"].data["members"]:
            if member.kind in kinds:
                members[member.data["name"]] = (member, current)
    return members


def _declared_parameters(program) -> dict:
    """The param and derive members of every class in the bundle (its own and inherited, base classes
    included when they come from the bundle's packages), by the class's definition identity as inspection
    names it, and the byte span of each top-level object of the entry."""
    from ..syntax02 import parse_source_unit
    index = _class_index(program)
    declared = {class_id: [(name, owner != class_id) for name, (_, owner) in _members(index, class_id).items()]
                for class_id in index}
    tree = parse_source_unit(program.entry)
    scene = tree.data.get("scene")
    objects = {m.data["name"]: (m.start, m.end) for m in (scene.data["members"] if scene is not None else [])
               if m.kind == "object"}
    return {"classes": declared, "objects": objects, "entry": program.entry.source_id}


def _plain(value):
    """A scalar, a color or a vector of at most four numbers as plain JSON numbers; otherwise _NOT_PLAIN."""
    if isinstance(value, dict) and "value" in value:
        return _plain(value["value"])
    if isinstance(value, (bool, int, float)):
        return value
    if isinstance(value, list) and len(value) <= 4:
        numbers = [_plain(item) for item in value]
        if all(isinstance(n, (int, float)) and not isinstance(n, bool) for n in numbers):
            return numbers
    return _NOT_PLAIN


def _parameters_of(item: dict, program, declared: dict) -> dict:
    """One object's declared parameters, condensed from the service's values: no geometry, no recipe."""
    if item.get("kind") != "object":
        return {"parameters": None, "note": "Not an object; parameters belong to objects."}
    names = declared["classes"].get((item.get("identity") or {}).get("class_name"))
    if names is None:
        return {"parameters": None, "note": "Its class is not declared in the bundle."}
    values = item.get("values") or {}
    match = _ROOT_NAME.match(item.get("path") or "")
    root = declared["objects"].get(match.group(0) if match else None)
    out = []
    for name, inherited in names:
        record = values.get(name) or {}
        origin = record.get("origin") or {}
        span = origin.get("source")
        entry = {"name": name, "type": record.get("type")}
        plain = _plain(record.get("value"))
        if plain is _NOT_PLAIN or record.get("status") == "unresolved":
            entry.update(value=None, kind=record.get("type"))
        else:
            entry["value"] = plain
        if record.get("canonical_unit"):
            entry["unit"] = record["canonical_unit"]
        entry["origin"] = origin.get("category")
        if inherited:
            entry["inherited"] = True  # declared in a base class, which may come from a package
        text = None
        if span:
            unit = program.sources.get(span["source_id"])
            if unit is not None:
                text = unit.raw[span["start_byte"]:span["end_byte"]].decode("utf-8", errors="replace")
        if text is not None and len(text) > PARAMETER_SOURCE_CHARS:
            entry.update(source=text[:PARAMETER_SOURCE_CHARS - 1] + "…", source_truncated=True)
        else:
            entry["source"] = text
        # An edit replaces an authored initializer that the selected occurrence's top-level object owns
        # (the section "The edit and its result"); an initializer in a class definition is not its own.
        entry["editable"] = bool(origin.get("category") == "authored" and span and root is not None
                                 and span["source_id"] == declared["entry"]
                                 and root[0] <= span["start_byte"] and span["end_byte"] <= root[1])
        paths = [d.get("path") for d in record.get("dependencies", [])
                 if d.get("relationship") == "effective_value_dependency"]
        entry["depends_on"] = paths[:PARAMETER_DEPENDENCIES]
        entry["depends_on_total"] = len(paths)
        out.append(entry)
    return {"parameters": out}


SHOWN_SOURCE_CHARS = 160
CURSORS_HELD = 256


def _text(raw: bytes, node) -> str:
    return raw[node.start:node.end].decode("utf-8", errors="replace")


def _shown(text: str) -> dict:
    """Source text as the design and component views show it: cut at 160 characters with a mark."""
    if len(text) > SHOWN_SOURCE_CHARS:
        return {"source": text[:SHOWN_SOURCE_CHARS - 1] + "…", "truncated": True}
    return {"source": text}


def _binding_text(text: str) -> str:
    """A binding's source text as design shows it (section D2): cut at 160 characters with a mark."""
    return text if len(text) <= SHOWN_SOURCE_CHARS else text[:SHOWN_SOURCE_CHARS - 1] + "…"


def _number_text(value: float) -> str:
    text = f"{value:.6f}".rstrip("0").rstrip(".")
    return "0" if text in ("-0", "") else text


def _shown_value(record: dict | None):
    """An evaluated value: a length as a source literal in millimetres, another quantity as a number with its unit."""
    record = record or {}
    plain = _plain(record.get("value"))
    if plain is _NOT_PLAIN or record.get("status") == "unresolved":
        return {"value": None}
    unit = record.get("canonical_unit")
    if unit == "m" and isinstance(plain, (int, float)) and not isinstance(plain, bool):
        return {"value": _number_text(plain * 1000.0) + "[mm]"}
    return {"value": plain, **({"unit": unit} if unit else {})}


def _design_model(program) -> list[dict]:
    """Each top-level object of the entry's scene with its class's parameters and derived members (own and
    inherited, as the field group parameters reads them), its own initializers and its parts, from the parsed
    entry alone (C286, the specification's section D2)."""
    from ..syntax02 import parse_source_unit
    tree = parse_source_unit(program.entry)
    raw = program.entry.raw
    index = _class_index(program)
    prefix = f"entry/{tree.data['module_key']}/definitions/"
    by_name = {node.data["name"]: prefix + node.data["key"] for node in tree.data["classes"]}
    scene = tree.data.get("scene")
    model = []
    for member in (scene.data["members"] if scene is not None else []):
        if member.kind != "object":
            continue
        name, class_id = member.data["name"], by_name.get(member.data.get("class_name"))
        own, bound = {}, {}
        for assignment in member.data.get("assignments") or []:
            steps = assignment.data["path"]
            text = _text(raw, assignment.data["value"])
            if len(steps) == 1:
                own[steps[0].value] = text
            elif len(steps) == 2:
                bound.setdefault(steps[0].value, {})[steps[1].value] = text
        values, derived, parts = [], [], []
        if class_id is not None:
            for param, (node, owner) in _members(index, class_id, kinds=("param",)).items():
                if param in ("parent_frame", "offset"):
                    continue
                unit_raw = index[owner]["unit"].raw
                default = node.data.get("value")
                text = own.get(param, _text(unit_raw, default) if default is not None else None)
                entry = {"name": param, "path": f"{name}.{param}", **_shown(text or ""), "editable": param in own}
                if text is None:
                    entry["source"] = None
                if owner != class_id:
                    entry["inherited"] = True
                values.append(entry)
            for derive, (node, owner) in _members(index, class_id, kinds=("derive",)).items():
                # Its path, by which a part's value or offset names it (section D12, item 2).
                derived.append({"name": derive, "path": f"{name}.{derive}",
                                **_shown(_text(index[owner]["unit"].raw, node.data["value"]))})
            for part, (node, owner) in _members(index, class_id, kinds=("part", "parts")).items():
                unit_raw = index[owner]["unit"].raw
                bindings = {}
                for assignment in node.data.get("assignments") or []:
                    steps = assignment.data["path"]
                    if len(steps) == 1 and steps[0].value != "parent_frame":
                        bindings[steps[0].value] = _text(unit_raw, assignment.data["value"])
                bindings.update(bound.get(part, {}))
                # A keyed collection (parts NAME: C for (key, ...) in ...) has its instances listed by inspection.
                parts.append({"member": part, "collection": node.kind == "parts", "path": f"{name}.{part}",
                              "component": node.data.get("class_name"),
                              "bindings": {k: _binding_text(v) for k, v in bindings.items()}})
        model.append({"name": name, "class": member.data.get("class_name"), "values": values, "derived": derived,
                      "parts": parts})
    return model


def _placeable(node) -> bool:
    """instantiate's structural rule: a public class with public parent_frame (FrameRef) and offset (Vec3<Length>)."""
    params = {m.data["name"]: m for m in node.data["members"] if m.kind == "param"}

    def typed(name, type_name, arg=None):
        member = params.get(name)
        if member is None or member.data.get("visibility") != "public":
            return False
        kind = member.data["type"].data
        return kind["name"] == type_name and (arg is None or [a.data["name"] for a in kind["args"]] == [arg])
    return (node.data.get("visibility") == "public" and typed("parent_frame", "FrameRef")
            and typed("offset", "Vec3", "Length"))


def _components(program) -> list[dict]:
    """Each placeable component of the entry with its public parameters, derived members and placement rule: the
    offset expression of its one follow member (C286, the specification's section D3)."""
    from ..syntax02 import parse_source_unit
    tree = parse_source_unit(program.entry)
    index = _class_index(program)
    prefix = f"entry/{tree.data['module_key']}/definitions/"
    out = []
    for node in tree.data["classes"]:
        if not _placeable(node):
            continue
        class_id = prefix + node.data["key"]
        params = []
        for name, (member, owner) in _members(index, class_id, kinds=("param",)).items():
            if name == "parent_frame" or member.data.get("visibility") != "public":
                continue
            unit_raw = index[owner]["unit"].raw
            default = member.data.get("value")
            entry = {"name": name, "type": re.sub(r"\s+", "", _text(unit_raw, member.data["type"]))}
            entry["default"] = None if default is None else _shown(_text(unit_raw, default))["source"]
            if owner != class_id:
                entry["inherited"] = True
            params.append(entry)
        item = {"name": node.data["name"], "params": params}
        derived = [{"name": name, **_shown(_text(index[owner]["unit"].raw, member.data["value"]))}
                   for name, (member, owner) in _members(index, class_id, kinds=("derive",)).items()]
        if derived:
            item["derived"] = derived
        follows = list(_members(index, class_id, kinds=("follow",)).items())
        offsets = [] if len(follows) != 1 else [
            a for a in follows[0][1][0].data.get("assignments") or []
            if [s.value for s in a.data["path"]] == ["offset"]]
        if len(follows) == 1 and len(offsets) == 1:
            shown = _shown(_text(index[follows[0][1][1]]["unit"].raw, offsets[0].data["value"]))
            item["placement"] = shown["source"]
            if shown.get("truncated"):
                item["placement_truncated"] = True
        else:
            item["placement"] = None
            item["placement_note"] = (f"{len(follows)} follow members" if len(follows) != 1
                                      else f"the follow member {follows[0][0]!r} sets no single offset")
        out.append(item)
    return out


def _trailing_comment(raw: bytes, end: int) -> bool:
    """Whether the rest of a statement's line after ``end`` is a // comment."""
    line_end = raw.find(b"\n", end)
    return line_end != -1 and raw[end:line_end].strip().startswith(b"//")


def _whole_line(raw: bytes, start: int, end: int) -> tuple[int, int]:
    """A statement's span with its whole line when nothing else stands on that line but, at most, a trailing
    // comment, which goes with the statement."""
    line_start = raw.rfind(b"\n", 0, start) + 1
    line_end = raw.find(b"\n", end)
    if not raw[line_start:start].strip() and line_end != -1 and (not raw[end:line_end].strip()
                                                                  or _trailing_comment(raw, end)):
        return line_start, line_end + 1
    return start, end


class AuthoringInterface:
    """One project in one program store, reached only through the service."""

    def __init__(self, store: Path, project: str, outputs: Path, *, transport=None, call_timeout: float = CALL_TIMEOUT_S,
                 previewer=None, profile: str | None = None, listing: str = "all"):
        if listing not in registry.LISTINGS:
            raise ValueError(f"unknown listing {listing!r}")
        # The listing the adapter serves (C286, section D1): "model" lists the marked operations only; the
        # Python interface itself can always call every operation.
        self.listing = listing
        self._example_cache: dict = {}
        self.profile = profile or _stored_profile(Path(store), project) or SOURCE_PROFILE
        if self.profile not in DESTINATIONS:
            raise AuthoringError("unsupported_profile", f"The interface does not serve profile {self.profile!r}.",
                                 "Use a source of profile construction-0.1 or parametric-0.1.")
        self.destination = DESTINATIONS[self.profile]
        if self.profile == PARAMETRIC_PROFILE:
            from ..parametric.service import ParametricService
            self.service = ParametricService(Path(store))
        else:
            from ..program_agent import ProgramAgentService
            self.service = ProgramAgentService(Path(store), protocol=SERVICE_PROTOCOL)
        self.project = project
        self.outputs = Path(outputs).resolve()
        self.files = ArtifactFiles(self.outputs, project)
        self.call_timeout = call_timeout
        self._transport = transport or self.service.handle
        self.previewer = previewer
        self._states: dict[str, dict] = {}
        self._bounds: dict[str, list] = {}  # revision -> mesh nodes of that revision's own GLB (section D8)
        self._cursors: dict[str, dict] = {}  # short cursor -> its operation, request and position (section D5)

    # -- lifecycle -------------------------------------------------------------------------
    @classmethod
    def create_project(cls, store: Path, project: str, bundle: dict, outputs: Path | None = None, **options):
        """Host command: create the project from a bundle (not an operation of the interface)."""
        outputs = Path(outputs) if outputs is not None else Path(store).parent / "outputs"
        entry = bundle.get("entry", {}) if isinstance(bundle, dict) else {}
        options.setdefault("profile", _stored_profile(Path(store), project) or source_profile(entry.get("source", "")))
        interface = cls(store, project, outputs, **options)
        if interface.accepted() is None:
            response = interface.service.handle({"schema_version": SERVICE_PROTOCOL, "project_id": project,
                                                 "request_id": "author-create", "operation": "create", "bundle": bundle,
                                                 "expected_program_revision": None, "requested_level": "evaluated"})
            if response["status"] != "succeeded":
                interface.close()
                raise AuthoringError("service_error", "The project could not be created from the bundle.",
                                     "Check the bundle with the service.", diagnostics=response.get("diagnostics"))
        return interface

    def close(self) -> None:
        self.service.close()

    def __enter__(self):
        return self

    def __exit__(self, *_):
        self.close()

    def accepted(self) -> str | None:
        return self.service.accepted_revision(self.project)

    def identity(self) -> dict:
        return {"interface": INTERFACE_ID, "interface_code_sha256": interface_code_sha256(),
                "service": SERVICE_PROTOCOL, "profile": self.profile, "destination": self.destination,
                "service_implementation": self.service.implementation}

    # -- the service, with a time limit ------------------------------------------------------
    def _send(self, operation: str, request_id: str, timeout: float | None = None, **fields) -> dict:
        request = {"schema_version": SERVICE_PROTOCOL, "project_id": self.project, "request_id": request_id,
                   "operation": operation, **fields}
        box: dict = {}

        def run():
            try:
                box["response"] = self._transport(request)
            except BaseException as exc:  # carried to the caller below
                box["error"] = exc

        worker = threading.Thread(target=run, name=f"author-{operation}", daemon=True)
        worker.start()
        worker.join(self.call_timeout if timeout is None else timeout)
        if worker.is_alive():
            raise _Unknown(request_id, "timeout")
        if isinstance(box.get("error"), LostResponse):
            raise _Unknown(request_id, "lost")
        if "error" in box:
            raise box["error"]
        return box["response"]

    def _status(self, request_id: str) -> dict:
        response = self._send("status", f"status:{uuid.uuid4().hex}", target_request_id=request_id)
        return response["result"]

    # -- entry -------------------------------------------------------------------------------
    def call(self, operation: str, arguments: dict | None = None) -> dict:
        arguments = {} if arguments is None else arguments
        try:
            if operation not in registry.OPERATIONS:
                raise AuthoringError("unknown_operation", f"There is no operation {operation!r}.",
                                     "Call card for the list of operations.", operations=sorted(registry.OPERATIONS))
            try:
                validate(arguments, registry.OPERATIONS[operation]["schema"])
            except SchemaViolation as exc:
                raise AuthoringError("invalid_arguments", str(exc), "Correct the argument and call again.",
                                     argument=exc.argument, expected=exc.expected)
            if operation != "card" and operation != "help" and self.accepted() is None:
                raise AuthoringError("no_project", "The project has no accepted revision.",
                                     "Ask the host to create the project.")
            result = getattr(self, "_op_" + operation)(arguments)
            if operation in self.CHANGES:
                result = self._finish_change(operation, arguments, result)
        except AuthoringError as exc:
            result = {"error": {"code": exc.code, "message": exc.message, **exc.details,
                                "accepted_revision": self._safe_accepted(), "next": exc.next_action}}
        result = {"interface": INTERFACE_ID, "operation": operation, **result}
        size = len(compact(result))
        if size > MAX_RESULT_BYTES:
            error = {"code": "result_too_large", "message": f"The result would be {size} bytes.",
                     "bound": MAX_RESULT_BYTES, "accepted_revision": self._safe_accepted(),
                     "next": "Ask for fewer items or field groups, or a narrower selector."}
            items = result.get("items")
            if isinstance(items, list) and items:
                per_item = max(len(compact(item)) for item in items)
                error["suggested_limit"] = max(1, (MAX_RESULT_BYTES - 2048) // per_item)
            result = {"interface": INTERFACE_ID, "operation": operation, "error": error}
        return result

    def _safe_accepted(self):
        try:
            return self.accepted()
        except Exception:
            return None

    # -- short cursors (C286, the specification's section D5) -----------------------------------------
    @staticmethod
    def _binding(args: dict) -> str:
        return json.dumps({k: v for k, v in args.items() if k not in ("cursor", "limit")}, sort_keys=True,
                          separators=(",", ":"))

    def _issue_cursor(self, operation: str, args: dict, position: dict) -> str:
        key = "c" + uuid.uuid4().hex[:8]
        while key in self._cursors:
            key = "c" + uuid.uuid4().hex[:8]
        self._cursors[key] = {"operation": operation, "binding": self._binding(args), "position": position}
        while len(self._cursors) > CURSORS_HELD:
            self._cursors.pop(next(iter(self._cursors)))
        return key

    def _take_cursor(self, operation: str, args: dict) -> dict | None:
        """The position that a request's cursor names, or None without one; an invalid cursor is its own error."""
        cursor = args.get("cursor")
        if cursor is None:
            return None
        entry = self._cursors.get(cursor)
        if entry is None:
            raise AuthoringError("invalid_cursor", "This cursor was not issued by this adapter, or it is no longer held.",
                                 "Call again without cursor to start the listing again.", cause="unknown_cursor")
        if entry["operation"] != operation or entry["binding"] != self._binding(args):
            raise AuthoringError("invalid_cursor", f"This cursor belongs to another request ({entry['operation']} with "
                                 "other arguments).", "Send the cursor with the request that received it, or call "
                                 "again without cursor to start the listing again.", cause="other_request")
        return entry["position"]

    def _fit(self, operation: str, head: dict, key: str, items: list, limit: int | None = None) -> int:
        """The number of whole items, at most limit, that fit the result bound beside the head."""
        reserve = len(compact({"interface": INTERFACE_ID, "operation": operation, "next_cursor": "c" + "0" * 15}))
        size = len(compact({**head, key: []})) + reserve
        count = 0
        for item in items[:limit]:
            size += len(compact(item)) + (1 if count else 0)
            if size > MAX_RESULT_BYTES:
                break
            count += 1
        return count

    def _service_list(self, operation: str, args: dict, head: dict, ask, narrower) -> dict:
        """A fitted page of a list that the service pages (section D5): ask(limit, service_cursor) returns the
        items, the total and the service's cursor. When the page passes the result bound, the service is asked
        again with the number of whole items that fit, from the same cursor, so that no item is skipped; the
        service's cursor is kept and a short cursor is given in its place."""
        position = self._take_cursor(operation, args)
        cursor = position["service"] if position else None
        limit = args.get("limit", 10)
        items, total, following = ask(limit, cursor)
        count = self._fit(operation, {**head, "total": total}, "items", items, limit)
        if items and count == 0:
            raise AuthoringError("result_too_large", f"One item alone passes the result bound of {MAX_RESULT_BYTES} "
                                 "bytes.", narrower(items[0]), bound=MAX_RESULT_BYTES,
                                 **({"path": items[0]["path"]} if items[0].get("path") else {}))
        if count < len(items):
            items, total, following = ask(count, cursor)
            items = items[:count]
        result = {**head, "items": items, "total": total, "next_cursor": None}
        if following is not None:
            result["next_cursor"] = self._issue_cursor(operation, args, {"service": following,
                                                                         "revision": head.get("revision")})
        return result

    def _local_page(self, operation: str, args: dict, head: dict, key: str, items: list, cursor_key: str) -> dict:
        """A fitted page, of at most PAGE items, of a list the interface holds whole (section D5)."""
        position = self._take_cursor(operation, args)
        offset = position["offset"] if position else 0
        rest = items[offset:]
        count = self._fit(operation, {**head, "total": len(items)}, key, rest, PAGE)
        if rest and count == 0:
            raise AuthoringError("result_too_large", f"One item alone passes the result bound of {MAX_RESULT_BYTES} "
                                 "bytes.", "Read the revision with design or inspect one path.", bound=MAX_RESULT_BYTES)
        result = {**head, key: rest[:count], "total": len(items), cursor_key: None}
        if offset + count < len(items):
            result[cursor_key] = self._issue_cursor(operation, args, {"offset": offset + count})
        return result

    # -- operations: reading ------------------------------------------------------------------
    # What a result tells its reader to do next names only operations of the listing (C286, section D1).
    NEXT = {
        "settle": ("Call reconcile with request_id {request_id} before any other edit.",
                   "Send the same request again with request_id {request_id} before any other change: the recorded "
                   "outcome returns and nothing is applied twice."),
        "settle_again": ("Call reconcile with request_id {request_id} again.",
                         "Send the same request again with request_id {request_id}."),
        "settle_later": ("Call reconcile with request_id {request_id}.",
                         "Send the same request again with request_id {request_id}."),
        "glb_running": ("The export is running; call artifact with kind glb.",
                        "The export is running; call design with detail: true for the GLB handle."),
        "glb_again": ("Call artifact again.", "Call design with detail: true again."),
        "catalog": ("Use discover for the catalog.", "Call design to read the revision."),
        "accepted": ("Call preview to look at the result, or inspect a changed part.",  # sections D11 and D12
                     "Applied: changed_parts holds each changed part's bounds and each added part's bindings; preview "
                     "renders the result."),
    }

    def _next(self, key: str, **values) -> str:
        hosts, model = self.NEXT[key]
        return (hosts if self.listing == "all" else model).format(**values)

    def _op_card(self, _args):
        return {"card": registry.with_examples(registry.card_text(self.listing), self._examples()), **self.identity()}

    def _op_help(self, args):
        text = registry.with_examples(registry.help_text(args["topic"], self.listing), self._examples())
        return {"topic": args["topic"], "text": text}

    def _examples(self) -> dict:
        """The open project's examples for the card's and help's placeholders (section D9): the first editable
        value of the first top-level object with its path and source, the object, a part and a component. A
        placeholder without an example in the project stays as it is."""
        try:
            revision = self.accepted()
            if self._example_cache.get("revision") == revision:
                return self._example_cache["examples"]
            program = self.service.read_program(self.project, revision)
            model, components = _design_model(program), _components(program)
        except Exception:
            return {}
        examples = {}
        if model:
            examples["‹object›"] = model[0]["name"]
            value = next((v for v in model[0]["values"] if v.get("editable")), None)
            if value is not None:
                examples["‹object›.‹parameter›"], examples["‹value›"] = value["path"], value["source"]
            part = next((p["path"] for o in model for p in o["parts"] if not p["collection"]), None)
            if part is not None:
                examples["‹part›"] = part
        if components:
            examples["‹Component›"] = components[0]["name"]
        self._example_cache = {"revision": revision, "examples": examples}
        return examples

    def _op_state(self, _args):
        accepted = self.accepted()
        counted = self._send("inspect", f"read:{uuid.uuid4().hex}", program_revision=accepted,
                             selector={"kind": "object"}, fields=["identity"], limit=1)
        parts = counted["result"].get("total") if counted["status"] == "succeeded" else None
        result = {"project": self.project, "accepted_revision": accepted, "parts": parts}
        if self.previewer is not None:
            result["latest_preview"] = self.previewer.latest_summary(self, accepted)
        return {**result, **self.identity()}

    def _op_discover(self, args):
        keep = ("id", "kind", "name", "signature", "description")
        revision = self._listing_revision("discover", args)

        def ask(limit, cursor):
            fields = {"profile": self.profile, "limit": limit, "program_revision": revision}
            if "filter" in args:
                fields["filter"] = args["filter"]
            if cursor is not None:
                fields["cursor"] = cursor
            response = self._send("discover", f"read:{uuid.uuid4().hex}", **fields)
            self._raise_unless_succeeded(response, "discovery")
            result = response["result"]
            return ([{k: item.get(k) for k in keep if k in item} for item in result["items"]], result.get("total"),
                    response.get("next_cursor"))
        head = {"interface_state": {"id": INTERFACE_ID, "state": registry.INTERFACE["state"], **registry.STANDING},
                "revision": revision}
        result = self._service_list("discover", args, head, ask,
                                    lambda item: "Use a narrower filter.")
        result.pop("revision")
        return result

    # The field groups of inspect: the service's (ontokin.agent/0.2), in its order, and the interface's parameters.
    FIELD_GROUPS = ("identity", "source", "values", "geometry", "matter", "relations", "actions", "state", "support",
                    "parameters")

    def _check_field_groups(self, fields: list) -> None:
        """A group that the service does not support, or one named twice, is the interface's own refusal, which names
        the groups (C286, the specification's section D11); 0.2 passed the service's refusal on as service_error."""
        unknown = [field for field in fields if field not in self.FIELD_GROUPS]
        twice = [field for field in dict.fromkeys(fields) if fields.count(field) > 1]
        if unknown or twice:
            groups = ", ".join(self.FIELD_GROUPS)
            raise AuthoringError("invalid_arguments", (f"{unknown[0]!r} is not a field group of inspect" if unknown else
                                                       f"The field group {twice[0]!r} is named twice")
                                 + f"; the groups are {groups}.",
                                 "Name each field group once; design gives each part's bindings and bounds.",
                                 argument="arguments.fields", expected=f"distinct field groups of: {groups}")

    def _op_inspect(self, args):
        self._check_field_groups(args["fields"])
        if "parameters" in args["fields"]:
            return self._inspect_parameters(args)
        revision = self._listing_revision("inspect", args)

        def ask(limit, cursor):
            fields = {"program_revision": revision, "selector": args["selector"], "fields": args["fields"],
                      "limit": limit}
            if cursor is not None:
                fields["cursor"] = cursor
            response = self._send("inspect", f"read:{uuid.uuid4().hex}", **fields)
            self._raise_unless_succeeded(response, "inspection")
            result = response["result"]
            return result.get("items", []), result.get("total"), response.get("next_cursor")
        return self._service_list("inspect", args, {"revision": revision, "accepted_revision": self.accepted()},
                                  ask, self._narrower)

    def _listing_revision(self, operation: str, args: dict) -> str:
        """The revision of a paged listing: a following page keeps the first page's revision (section D5)."""
        entry = self._cursors.get(args.get("cursor"))
        if entry is not None and entry["operation"] == operation and entry["binding"] == self._binding(args):
            return entry["position"]["revision"]
        return args.get("revision", self.accepted())

    @staticmethod
    def _narrower(item: dict) -> str:
        path = item.get("path") or "the item's path"
        return (f"Inspect one property of {path} with fields [\"values\"], for example the selector "
                f"{{\"path\": \"{path}.<parameter>\"}}; design gives every authored and derived value.")

    # -- the design view (C286, the specification's section D2) ---------------------------------------
    def _program(self, revision: str):
        try:
            return self.service.read_program(self.project, revision)
        except Exception:
            raise AuthoringError("not_found", f"The revision {revision} is not in this project.",
                                 "Use accepted_revision.")

    def _object_values(self, revision: str, name: str) -> dict:
        response = self._send("inspect", f"read:{uuid.uuid4().hex}", program_revision=revision,
                              selector={"path": name}, fields=["values"], limit=1)
        self._raise_unless_succeeded(response, "inspection")
        items = response["result"].get("items") or []
        return (items[0].get("values") or {}) if items else {}

    _PART_PATH = re.compile(r"^([A-Za-z_][A-Za-z0-9_]*)(\[[^\]]*\])?$")

    def _object_paths(self, revision: str) -> list[str]:
        """The path of every object of a revision, in the service's order, from inspection's identities."""
        paths, cursor = [], None
        while True:
            fields = {"program_revision": revision, "selector": {"kind": "object"}, "fields": ["identity"], "limit": 1000}
            if cursor is not None:
                fields["cursor"] = cursor
            response = self._send("inspect", f"read:{uuid.uuid4().hex}", **fields)
            self._raise_unless_succeeded(response, "inspection")
            paths += [item.get("path") for item in response["result"].get("items", [])]
            cursor = response.get("next_cursor")
            if cursor is None:
                return paths

    def _part_instances(self, revision: str, model: list[dict]) -> list[dict]:
        """Each part of each top-level object: a part member as the source declares it, and each instance of a
        keyed collection as inspection lists it, with the collection's component and bindings."""
        if not any(p["collection"] for o in model for p in o["parts"]):
            return [{k: v for k, v in p.items() if k not in ("member", "collection")} for o in model for p in o["parts"]]
        members = {(o["name"], p["member"]): p for o in model for p in o["parts"]}
        out = []
        for path in self._object_paths(revision):
            head, _, rest = (path or "").partition(".")
            match = self._PART_PATH.match(rest)
            part = members.get((head, match.group(1))) if match else None
            if part is None or bool(match.group(2)) != part["collection"]:
                continue
            out.append({"path": path, "component": part["component"], "bindings": part["bindings"]})
        return out

    def _op_design(self, args):
        position = self._take_cursor("design", args)
        revision = position["revision"] if position else args.get("revision", self.accepted())
        program = self._program(revision)
        try:
            model = _design_model(program)
        except Exception as exc:
            raise AuthoringError("service_error", f"The entry of {revision} cannot be read as a design: {exc}",
                                 "Use inspect for this revision.")
        state, nodes = self._bounds_nodes(revision)
        head = {"project": self.project, "revision": revision, "accepted_revision": self.accepted(),
                "profile": self.profile, "parts_total": sum(len(o["parts"]) for o in model)}
        if position is None:
            objects = []
            for o in model:
                evaluated = self._object_values(revision, o["name"]) if o["derived"] else {}
                objects.append({"name": o["name"], "class": o["class"], "values": o["values"],
                                "derived": [{**d, **_shown_value(evaluated.get(d["name"]))} for d in o["derived"]]})
            head["objects"] = objects
        head["bounds"] = {"unit": bounds.UNIT, "frame": bounds.FRAME, "state": state}
        if args.get("detail"):
            head["handles"] = {kind: self._op_artifact({"kind": kind, "revision": revision})["handle"]
                               for kind in ("glb", "semantic")}
        parts = []
        for part in self._part_instances(revision, model):
            if state == "ready":
                part = {**part, "bounds": bounds.part_bounds(nodes, part["path"])}
            parts.append(part)
        head["parts_total"] = len(parts)
        offset = position["offset"] if position else 0
        rest = parts[offset:]
        count = self._fit("design", head, "parts", rest)
        if rest and count == 0:
            raise AuthoringError("result_too_large", f"The part {rest[0]['path']} alone passes the result bound.",
                                 f"Inspect it alone: inspect with selector {{\"path\": \"{rest[0]['path']}\"}} and "
                                 "fields [\"identity\"].", bound=MAX_RESULT_BYTES)
        result = {**head, "parts": rest[:count]}
        if count < len(rest):
            result["next_cursor"] = self._issue_cursor("design", args, {"revision": revision, "offset": offset + count})
        return result

    # -- the component view (C286, the specification's section D3) ------------------------------------
    def _op_components(self, args):
        position = self._take_cursor("components", args)
        revision = position["revision"] if position else self.accepted()
        try:
            items = _components(self._program(revision))
        except AuthoringError:
            raise
        except Exception as exc:
            raise AuthoringError("service_error", f"The entry of {revision} cannot be read for components: {exc}",
                                 self._next("catalog"))
        head = {"revision": revision, "total": len(items),
                "instantiate": registry.with_examples(registry.COMPONENTS_INSTANTIATE, self._examples())}  # D12, 1
        offset = position["offset"] if position else 0
        rest = items[offset:]
        count = self._fit("components", head, "components", rest)
        if rest and count == 0:
            raise AuthoringError("result_too_large", f"The component {rest[0]['name']} alone passes the result bound.",
                                 f"Inspect it alone: inspect with selector {{\"class_name\": \"{rest[0]['name']}\"}}.",
                                 bound=MAX_RESULT_BYTES)
        result = {**head, "components": rest[:count]}
        if count < len(rest):
            result["next_cursor"] = self._issue_cursor("components", args, {"revision": revision,
                                                                            "offset": offset + count})
        return result

    def _raise_unless_succeeded(self, response: dict, what: str):
        if response["status"] == "succeeded":
            return
        diagnostics = [self._diagnostic(d) for d in response.get("diagnostics", [])[:EDIT_DIAGNOSTICS]]
        error = response.get("protocol_error") or {}
        raise AuthoringError("service_error", f"The service refused the {what}: " + (
            error.get("message") or (diagnostics[0]["message"] if diagnostics else response["status"])),
            "Correct the request (see diagnostics) and call again.", diagnostics=diagnostics,
            service_code=error.get("code"))

    # -- focused inspection: the field group parameters (C282, the specification's section B) ----------
    def _inspect_parameters(self, args):
        fields = args["fields"]
        if set(fields) - {"identity", "parameters"} or len(fields) != len(set(fields)):
            raise AuthoringError("invalid_arguments", "The field group parameters can be combined with identity only.",
                                 "Ask for [\"parameters\"] or [\"identity\", \"parameters\"]; ask for other groups in "
                                 "a separate call.", argument="arguments.fields",
                                 expected="[\"parameters\"] or [\"identity\", \"parameters\"]")
        revision = self._listing_revision("inspect", args)
        program = self.service.read_program(self.project, revision)
        declared = _declared_parameters(program)

        def ask(limit, cursor):
            request = {"program_revision": revision, "selector": args["selector"], "fields": ["identity", "values"],
                       "limit": limit}
            if cursor is not None:
                request["cursor"] = cursor
            # One inspection of the service; its values are condensed here and never passed on whole.
            response = self._send("inspect", f"read:{uuid.uuid4().hex}", **request)
            self._raise_unless_succeeded(response, "inspection")
            result = response["result"]
            items = []
            for item in result.get("items", []):
                out = {key: item.get(key) for key in ("element_id", "kind", "path")}
                if "identity" in fields:
                    out["identity"] = item.get("identity")
                out.update(_parameters_of(item, program, declared))
                items.append(out)
            return items, result.get("total"), response.get("next_cursor")
        return self._service_list("inspect", args, {"revision": revision, "accepted_revision": self.accepted()},
                                  ask, self._narrower)

    # -- the edit --------------------------------------------------------------------------
    def _target(self, request_id: str, index: int, base: str, path: str, value: str) -> tuple[dict, dict]:
        response = self._send("inspect", f"{request_id}#target{index}", program_revision=base,
                              selector={"path": path}, fields=["source", "values"], limit=1)
        if (response.get("protocol_error") or {}).get("code") == "OKL-E-REQUEST-ID":
            raise AuthoringError("request_id_reused", "This request_id already names a different request.",
                                 "Use a new request_id for a new edit; reuse one only to repeat the same edit.")
        if response["status"] != "succeeded" or not response["result"].get("items"):
            raise AuthoringError("not_editable", f"No parameter is found at {path!r} in revision {base}.",
                                 "Inspect the revision to find the parameter's path.", path=path)
        item = response["result"]["items"][0]
        values = item.get("values") or {}
        if len(values) != 1:
            raise AuthoringError("not_editable", f"{path!r} does not name one parameter.",
                                 "Name one parameter, as inspection reports its path.", path=path)
        origin = next(iter(values.values())).get("origin") or {}
        span, target = origin.get("source"), (item.get("source") or {}).get("initializer_target") or {}
        if origin.get("category") != "authored" or not span or not target.get("available"):
            raise AuthoringError("not_editable", f"{path!r} has no authored literal that an edit can replace.",
                                 "Edit a parameter whose value is written in the source.", path=path,
                                 origin=origin.get("category"))
        program = self.service.read_program(self.project, base)
        unit = program.sources[span["source_id"]]
        expected = unit.raw[span["start_byte"]:span["end_byte"]].decode("utf-8")
        patch = {"source_id": span["source_id"], "source_revision": span["source_revision"],
                 "element_id": target["element_id"], "start_byte": span["start_byte"], "end_byte": span["end_byte"],
                 "expected_text": expected, "replacement": value}
        return patch, {"path": path, "from": expected, "to": value}

    def _op_edit(self, args):
        request_id, base = args["request_id"], args["expected_revision"]
        try:
            self.service.read_program(self.project, base)
        except Exception:
            raise AuthoringError("not_found", f"The revision {base} is not in this project.",
                                 "Edit against accepted_revision.")
        patches, changes = [], []
        for index, entry in enumerate(args["set"]):
            try:
                patch, change = self._target(request_id, index, base, entry["path"], entry["value"])
            except AuthoringError as exc:
                return self._refused_before_submission(request_id, base, exc)
            except _Unknown as unknown:
                return self._unknown(request_id, base, unknown, submitted=False)
            patches.append(patch)
            changes.append(change)
        try:
            self._send("validate", f"{request_id}#base", program_revision=base, requested_level="evaluated")
            fields = {"expected_program_revision": base, "requested_level": "evaluated", "patches": patches}
            if "budgets" in args:
                fields["budgets"] = args["budgets"]
            response = self._send("edit", request_id, **fields)
        except _Unknown as unknown:
            return self._unknown(request_id, base, unknown, submitted=True)
        return self._edit_result(request_id, base, response, changes)

    # -- the construction action (C277, DEC-012; the specification's section on instantiate) -------
    @staticmethod
    def _instantiate_parts(args) -> list[dict]:
        """The parts of a request: parts, or the one-part form of 0.2; exactly one form (section D4)."""
        single = [key for key in ("component", "name", "offset", "set") if key in args]
        if "parts" in args:
            if single:
                raise AuthoringError("invalid_arguments", f"Give parts, or component, name and offset, not both "
                                     f"({single[0]} beside parts).", "Move each part's component, name, offset and set "
                                     "into parts, or leave out parts.", argument=f"arguments.{single[0]}",
                                     expected=f"no {single[0]} beside parts")
            return [dict(part) for part in args["parts"]]
        missing = [key for key in ("component", "name", "offset") if key not in args]
        if missing:
            raise AuthoringError("invalid_arguments", f"{missing[0]} is required when parts is not given.",
                                 "Give component, name and offset, or parts.", argument=f"arguments.{missing[0]}",
                                 expected="a required argument (or parts)")
        return [{key: args[key] for key in ("component", "name", "offset", "set") if key in args}]

    def _op_instantiate(self, args):
        request_id, base = args["request_id"], args["expected_revision"]
        specs = self._instantiate_parts(args)
        try:
            program = self.service.read_program(self.project, base)
        except Exception:
            raise AuthoringError("not_found", f"The revision {base} is not in this project.",
                                 "Instantiate against accepted_revision.")
        try:
            patches, paths, spans = self._construction_patch(program, args["assembly"], specs, several="parts" in args)
        except AuthoringError as exc:
            return self._refused_before_submission(request_id, base, exc)
        changes = [{"path": path, "from": None, "to": f"part {spec['name']}: {spec['component']}"}
                   for path, spec in zip(paths, specs)]
        try:
            self._send("validate", f"{request_id}#base", program_revision=base, requested_level="evaluated")
            response = self._send("edit", request_id, expected_program_revision=base, requested_level="evaluated",
                                  patches=patches)
        except _Unknown as unknown:
            return self._unknown(request_id, base, unknown, submitted=True)
        result = self._edit_result(request_id, base, response, changes, part_spans=spans)
        if result.get("outcome") == "accepted":
            self._add_bindings(result, args["assembly"])
        return result

    def _add_bindings(self, result: dict, assembly: str) -> None:
        """Each added part's bindings in the design view's form, read from the edit revision's entry (section D12,
        item 3); the bounds of the result are kept by _fit_bindings."""
        items = [i for i in (result.get("changed_parts") or {}).get("items", []) if i.get("fields") == ["added"]]
        if not items:
            return
        try:
            model = _design_model(self._program(result["edit_revision"]))
        except Exception:
            result["changed_parts"]["bindings"] = "left_out"
            return
        shown = {p["path"]: p["bindings"] for o in model if o["name"] == assembly for p in o["parts"]}
        for item in items:
            if item["part"] in shown:
                bindings = shown[item["part"]]
                ordered = {"offset": bindings["offset"]} if "offset" in bindings else {}
                item["bindings"] = {**ordered, **bindings}

    def _fit_bindings(self, operation: str, args: dict, result: dict) -> dict:
        """Section D12, item 3: the added parts' bindings are left out of a result that they would make pass D10's
        1,000 bytes (a change of one part, without detail) or the result bound; design then gives them."""
        changed = result.get("changed_parts") or {}
        items = changed.get("items") or []
        if not any("bindings" in item for item in items):
            return result
        one_part = len(self._instantiate_parts(args)) == 1 and not args.get("detail")
        limit = ONE_PART_RESULT_BYTES if one_part else MAX_RESULT_BYTES
        if len(compact({"interface": INTERFACE_ID, "operation": operation, **result})) > limit:
            for item in items:
                item.pop("bindings", None)
            changed["bindings"] = "left_out"
        return result

    @staticmethod
    def _placement(program, args, action: str = "instantiate") -> dict:
        """The checks that instantiate and replace share: the assembly, the placeable component and set."""
        from ..syntax02 import parse_source_unit
        entry = program.entry
        tree = parse_source_unit(entry)
        classes = {node.data["name"]: node for node in tree.data["classes"]}
        scene = tree.data.get("scene")
        objects = [m for m in (scene.data["members"] if scene is not None else []) if m.kind == "object"]
        found = [o for o in objects if o.data["name"] == args["assembly"]]
        if len(found) != 1 or found[0].data.get("class_name") not in classes:
            raise AuthoringError("not_instantiable", f"{args['assembly']!r} is no top-level object whose class the entry "
                                 "declares.", "Name a top-level object of the entry as the assembly.")
        assembly_class = classes[found[0].data["class_name"]]
        if sum(1 for o in objects if o.data.get("class_name") == found[0].data["class_name"]) != 1:
            raise AuthoringError("not_instantiable", f"The class of {args['assembly']!r} has more than one object.",
                                 "Name an assembly whose class has one object.")
        component = classes.get(args["component"])
        params = {m.data["name"]: m for m in (component.data["members"] if component is not None else [])
                  if m.kind == "param"}

        def typed(name, type_name, arg=None):
            node = params.get(name)
            if node is None or node.data.get("visibility") != "public":
                return False
            kind = node.data["type"].data
            return kind["name"] == type_name and (arg is None or [a.data["name"] for a in kind["args"]] == [arg])
        if (component is None or component.data.get("visibility") != "public"
                or not typed("parent_frame", "FrameRef") or not typed("offset", "Vec3", "Length")):
            raise AuthoringError("not_instantiable", f"{args['component']!r} is no placeable component of the entry.",
                                 "Name a public class of the entry with parameters parent_frame (FrameRef) and offset "
                                 "(Vec3<Length>).")
        values, seen, cannot = [], set(), []
        for item in args.get("set", []):  # every parameter that cannot be set, not only the first (section D11)
            name = item["param"]
            if name in ("parent_frame", "offset") or name in seen or params.get(name) is None \
                    or params[name].data.get("visibility") != "public":
                cannot.append(AuthoringError("not_instantiable", f"{name!r} is not a parameter that {action} can set "
                                             f"on {args['component']!r}.", "Set public parameters of the component, "
                                             "each once, other than parent_frame and offset.", param=name))
            seen.add(name)
        if cannot:
            raise _together(cannot)
        for item in args.get("set", []):
            name = item["param"]
            if any(marker in item["value"] for marker in ("//", "/*", "*/")):
                raise AuthoringError("invalid_arguments", f"The value of {name!r} contains a comment marker.",
                                     "Give a source expression without // or /* */.", param=name)
            values.append((name, item["value"]))
        return {"entry": entry, "tree": tree, "classes": classes, "scene": scene, "object": found[0],
                "assembly_class": assembly_class, "params": params, "values": values}

    @staticmethod
    def _construction_patch(program, assembly: str, specs: list[dict], several: bool = False) -> tuple[list, list, dict]:
        """One edit that adds every part of the request: one insertion of all declarations before the closing brace
        of the assembly's class and one of all initializers before that of its object (C277; C286, section D4).

        Returns the two patches, each part's path and, by name, the byte spans that each part's inserted text
        takes in the candidate entry, by which a diagnostic of the service is given its part."""
        names, checked = set(), []
        for index, spec in enumerate(specs):
            label = f"Part {index} ({spec.get('name')}): " if several else ""
            try:
                context = AuthoringInterface._placement(program, {"assembly": assembly, **spec})
                members = {m.data.get("name") for m in context["assembly_class"].data["members"]}
                if spec["name"] in members or spec["name"] in names:
                    raise AuthoringError("duplicate_name", (f"The assembly's class already has a member {spec['name']!r}."
                                         if spec["name"] in members else f"The name {spec['name']!r} is given twice."),
                                         "Choose a new name.", name=spec["name"])
                offset = spec["offset"]
                if isinstance(offset, str) and any(marker in offset for marker in ("//", "/*", "*/")):
                    raise AuthoringError("invalid_arguments", "The offset contains a comment marker.",
                                         "Give a source expression without // or /* */.", param="offset")
            except AuthoringError as exc:
                if several:
                    exc.message = label + exc.message
                    exc.details.update(part=index, part_name=spec.get("name"))
                    if getattr(exc, "items", None):
                        exc.items = [{**item, "message": label + item["message"]} for item in exc.items]
                raise
            names.add(spec["name"])
            checked.append((spec, context))
        context = checked[0][1]
        entry, tree, scene = context["entry"], context["tree"], context["scene"]
        assembly_class, found = context["assembly_class"], context["object"]
        class_end, object_end = assembly_class.end, found.end
        if entry.raw[class_end - 1:class_end] != b"}" or entry.raw[object_end - 1:object_end] != b"}":
            raise AuthoringError("not_instantiable", "The assembly's class or object does not end with its closing brace.",
                                 "Ask the host to check the source.")
        # Each part's declaration goes into the assembly's class; its placement and values go into the
        # assembly's object as occurrence initializers, which an edit can change afterwards.
        declarations, assignments = [], []
        for spec, part_context in checked:
            name = spec["name"]
            declarations.append("\n".join([f'    public part {name} @ "{name.replace("_", "-")}": {spec["component"]} {{',
                                            "        parent_frame = self.frame;", "    }", ""]))
            offset = spec["offset"]
            if isinstance(offset, str):
                placed = offset
            else:
                x, y, z = (repr(float(v)) for v in offset)
                placed = f"vec3({x}[m], {y}[m], {z}[m])"
            assignments.append([f"{name}.offset = {placed};"] + [f"{name}.{p} = {v};" for p, v in part_context["values"]])
        declaration = "".join(declarations)
        lines = [line for block in assignments for line in block]
        initializers = "    " + "\n        ".join(lines) + "\n    "
        # Where each part's text lands in the candidate: the declarations at class_end - 1, the initializers at
        # object_end - 1, shifted by the declarations when the object follows the class.
        spans, at = {}, class_end - 1
        for spec, text in zip((s for s, _ in checked), declarations):
            spans.setdefault(spec["name"], []).append((at, at + len(text.encode("utf-8"))))
            at += len(text.encode("utf-8"))
        shift = len(declaration.encode("utf-8")) if object_end > class_end else 0
        at = object_end - 1 + shift + len("    ".encode("utf-8"))
        for (spec, _), block in zip(checked, assignments):
            size = len("\n        ".join(block).encode("utf-8"))
            spans[spec["name"]].append((at, at + size))
            at += size + len("\n        ".encode("utf-8"))
        base = {"source_id": entry.source_id, "source_revision": entry.revision, "expected_text": ""}
        patches = [
            {**base, "element_id": ["entry", tree.data["module_key"], "definitions", assembly_class.data["key"]],
             "start_byte": class_end - 1, "end_byte": class_end - 1, "replacement": declaration},
            {**base, "element_id": [tree.data["module_key"], scene.data["key"], found.data["key"]],
             "start_byte": object_end - 1, "end_byte": object_end - 1, "replacement": initializers}]
        return patches, [f"{assembly}.{spec['name']}" for spec, _ in checked], {"file": entry.filename, "parts": spans}

    # -- the replacement (C282, the specification's section C) ------------------------------------
    def _op_replace(self, args):
        request_id, base = args["request_id"], args["expected_revision"]
        try:
            program = self.service.read_program(self.project, base)
        except Exception:
            raise AuthoringError("not_found", f"The revision {base} is not in this project.",
                                 "Replace against accepted_revision.")
        try:
            patches, replacement, old_component = self._replacement_patch(program, args)
        except AuthoringError as exc:
            return self._refused_before_submission(request_id, base, exc)
        changes = [{"path": replacement["removed"], "from": f"part {args['part']}: {old_component}", "to": None},
                   {"path": replacement["added"], "from": None, "to": f"part {args['name']}: {args['component']}"}]
        try:
            self._send("validate", f"{request_id}#base", program_revision=base, requested_level="evaluated")
            response = self._send("edit", request_id, expected_program_revision=base, requested_level="evaluated",
                                  patches=patches)
        except _Unknown as unknown:
            return {**self._unknown(request_id, base, unknown, submitted=True), "replacement": replacement}
        result = self._edit_result(request_id, base, response, changes)
        if "inspect" in result.get("handles", {}):
            result["handles"]["inspect"]["selector"] = {"path": replacement["added"]}
        return {**result, "replacement": replacement}

    @staticmethod
    def _replacement_patch(program, args) -> tuple[list, dict, str]:
        """The one edit of a replacement: the old part's declaration and initializers become the new part's.

        Only a part in exactly the form that instantiate writes (its key is its name with - for _),
        whose initializers in the assembly's object are ``PART.PARAM = EXPR;`` statements and which the
        entry names nowhere else, not even in those initializers' values, is replaceable; the old key ends
        and the new name has its own key.
        """
        from ..syntax import lex
        from ..syntax02 import RESERVED_02
        problems = []  # every problem of the arguments in one refusal (section D11)
        if args["name"] == args["part"]:
            problems.append(AuthoringError("invalid_arguments", "The new part's name must differ from the replaced "
                                           "part's.", "Choose a new name; the old part's key ends with the replacement.",
                                           argument="arguments.name", expected="a name other than part"))
        try:
            context = AuthoringInterface._placement(program, args, action="replace")
        except AuthoringError as exc:
            raise _together(problems + [exc])
        if problems:
            raise _together(problems)
        entry, tree, scene = context["entry"], context["tree"], context["scene"]
        assembly_class, assembly = context["assembly_class"], context["object"]
        raw, part, name = entry.raw, args["part"], args["name"]
        members = {m.data.get("name"): m for m in assembly_class.data["members"]}
        if name in members:
            raise AuthoringError("duplicate_name", f"The assembly's class already has a member {name!r}.",
                                 "Choose a new name.", name=name)

        def refuse(why: str):
            raise AuthoringError("not_replaceable", f"{part!r} is not replaceable: {why}.",
                                 "Replace a part that instantiate added and that nothing else names; inspect the "
                                 "assembly to find one.", part=part)
        declaration = members.get(part)
        if declaration is None or declaration.kind != "part":
            refuse(f"the class of {args['assembly']!r} has no part of this name")
        old_component = declaration.data.get("class_name")
        written = (f'public part {part} @ "{declaration.data.get("key")}": {old_component} {{\n'
                   "        parent_frame = self.frame;\n    }").encode("utf-8")
        if raw[declaration.start:declaration.end] != written:
            refuse("its declaration is not in the form that instantiate writes")
        if declaration.data.get("key") != part.replace("_", "-"):
            refuse("its key is not its name with - for _, as instantiate writes it")
        old_class = context["classes"].get(old_component)
        if old_class is None:
            refuse(f"its class {old_component!r} is not declared in the entry")
        statements = []
        for assignment in assembly.data["assignments"]:
            steps = assignment.data["path"]
            if steps[0].value != part:
                continue
            if len(steps) != 2 or steps[0].kind != "member" or steps[1].kind != "member":
                refuse("an initializer in the assembly's object is not of the form PART.PARAM = EXPR;")
            statements.append(assignment)
        # Its own names: the declaration and each initializer's target; a value that names the part
        # (dial.height = housing.dial.outer_radius / 2;) would name a part that no longer exists.
        own = [(declaration.start, declaration.end)] + [(s.data["path"][0].start, s.data["path"][0].end)
                                                        for s in statements]
        for token in lex(entry.text, reserved=RESERVED_02):
            if token.kind == "IDENT" and token.value == part and not any(a <= token.start < b for a, b in own):
                refuse("the entry names it outside its declaration and the targets of its initializers")

        # Carrying considers inherited parameters too, by the rule of the field group parameters: base
        # classes are followed into the bundle's packages, and each type is read in its own unit.
        bundle_classes = _class_index(program)
        prefix = f"entry/{tree.data['module_key']}/definitions/"

        def param_types(cls) -> dict:
            out = {}
            for param, (node, owner) in _members(bundle_classes, prefix + cls.data["key"], kinds=("param",)).items():
                unit_raw = bundle_classes[owner]["unit"].raw
                out[param] = (node.data.get("visibility"), re.sub(
                    r"\s+", "", unit_raw[node.data["type"].start:node.data["type"].end].decode("utf-8")))
            return out
        old_params, new_params = param_types(old_class), param_types(context["classes"][args["component"]])
        set_values = dict(context["values"])
        lines, carried, dropped, bound = [], [], [], []
        for statement in statements:
            param = statement.data["path"][1].value
            text = raw[statement.data["value"].start:statement.data["value"].end].decode("utf-8")
            new = new_params.get(param)
            if param == "offset":
                lines.insert(0, f"{name}.offset = {text};")  # the same place, its source text unchanged
                bound.insert(0, (param, text))
            elif param in set_values:
                continue  # set replaces a carried value of the same parameter
            elif (new is not None and new[0] == "public" and param in old_params
                    and new[1] == old_params[param][1]):
                lines.append(f"{name}.{param} = {text};")
                carried.append(param)
                bound.append((param, text))
            else:
                dropped.append(param)
        lines += [f"{name}.{param} = {value};" for param, value in context["values"]]
        bound += list(context["values"])
        key = name.replace("_", "-")
        base = {"source_id": entry.source_id, "source_revision": entry.revision}
        class_id = ["entry", tree.data["module_key"], "definitions", assembly_class.data["key"]]
        object_id = [tree.data["module_key"], scene.data["key"], assembly.data["key"]]
        patches = [{**base, "element_id": class_id, "start_byte": declaration.start, "end_byte": declaration.end,
                    "expected_text": written.decode("utf-8"),
                    "replacement": f'public part {name} @ "{key}": {args["component"]} {{\n'
                                   "        parent_frame = self.frame;\n    }"}]
        ordered = sorted(statements, key=lambda s: s.start)
        if ordered:
            first = ordered[0]
            line_start = raw.rfind(b"\n", 0, first.start) + 1
            indent = raw[line_start:first.start].decode("utf-8")
            if indent.strip():
                indent = "        "
            removed = []
            for index, statement in enumerate(ordered):
                start, end = statement.start, statement.end
                if index == 0 and lines:
                    if not raw[raw.rfind(b"\n", 0, start) + 1:start].strip() and _trailing_comment(raw, end):
                        end = raw.find(b"\n", end)  # the old statement's trailing comment goes with it
                    patches.append({**base, "element_id": object_id, "start_byte": start, "end_byte": end,
                                    "expected_text": raw[start:end].decode("utf-8"),
                                    "replacement": ("\n" + indent).join(lines)})
                elif removed and b"\n" not in raw[removed[-1][1]:start] and not raw[removed[-1][1]:start].strip():
                    removed[-1][1] = end  # removed statements side by side on one line are removed together
                else:
                    removed.append([start, end])
            for first_start, last_end in removed:
                start, end = _whole_line(raw, first_start, last_end)
                line_start = raw.rfind(b"\n", 0, start) + 1
                if (start, end) == (first_start, last_end) and raw[line_start:start].strip():
                    start = line_start + len(raw[line_start:start].rstrip(b" \t"))  # the space before it
                patches.append({**base, "element_id": object_id, "start_byte": start, "end_byte": end,
                                "expected_text": raw[start:end].decode("utf-8"), "replacement": ""})
        elif lines:
            object_end = assembly.end
            patches.append({**base, "element_id": object_id, "start_byte": object_end - 1, "end_byte": object_end - 1,
                            "expected_text": "", "replacement": "    " + "\n        ".join(lines) + "\n    "})
        # The new part's bindings in the design view's form (section D11, item 5), as design shows them for it.
        replacement = {"removed": f"{args['assembly']}.{part}", "added": f"{args['assembly']}.{name}",
                       "carried": carried, "set": [param for param, _ in context["values"]], "dropped": dropped,
                       "bindings": {param: _binding_text(text) for param, text in bound}}
        return patches, replacement, old_component

    def _refused_before_submission(self, request_id, base, error: AuthoringError) -> dict:
        items = getattr(error, "items", None) or [{"code": error.code, "message": error.message}]
        return {"request_id": request_id, "outcome": "refused", "reason": error.code, "base_revision": base,
                "accepted_revision": self.accepted(), "submitted": False,
                "diagnostics": {"items": items, "total": len(items), "complete": True}, "next": error.next_action}

    def _unknown(self, request_id, base, unknown: _Unknown, *, submitted: bool) -> dict:
        return {"request_id": request_id, "outcome": "unknown", "reason": unknown.why, "base_revision": base,
                "accepted_revision_before": base, "submitted": submitted,
                "note": "The answer did not arrive in time; the edit may or may not have committed.",
                "next": self._next("settle", request_id=request_id)}

    @staticmethod
    def _part_of(d: dict, part_spans: dict | None):
        """The part whose inserted text holds a diagnostic's primary span (C286, section D4), or None."""
        primary = d.get("primary") or {}
        if not part_spans or primary.get("file") != part_spans["file"] or not isinstance(primary.get("start_byte"), int):
            return None
        start = primary["start_byte"]
        for name, ranges in part_spans["parts"].items():
            if any(a <= start < b for a, b in ranges):
                return name
        return None

    def _edit_result(self, request_id: str, base: str | None, response: dict, changes: list | None,
                     glb_wait: float = EDIT_GLB_WAIT_S, part_spans: dict | None = None) -> dict:
        status = response["status"]
        accepted = self.accepted()
        candidate = response.get("program_revision")
        all_diagnostics = response.get("diagnostics", [])
        result = {"request_id": request_id, "base_revision": base, "accepted_revision": accepted}
        if status == "succeeded" and response.get("accepted_program_revision") == candidate:
            # The revision this edit produced; accepted_revision is the project's revision now,
            # which differs when a later edit was accepted before this answer (review 1, M1).
            result.update(outcome="accepted", reason=None, edit_revision=candidate)
        elif status in ("queued", "running"):
            result.update(outcome="unknown", reason="in_progress",
                          note="The service is still working on this request.",
                          next=self._next("settle_again", request_id=request_id))
            return result
        elif status == "cancelled":
            result.update(outcome="cancelled", reason=None)
        elif status == "unknown_outcome":
            result.update(outcome="unknown", reason="service_unknown_outcome")
        else:
            stale = any(d.get("category") == "stale" for d in all_diagnostics)
            limit = any(d.get("category") == "resource_limit" for d in all_diagnostics)
            reused = (response.get("protocol_error") or {}).get("code") == "OKL-E-REQUEST-ID"
            reason = ("request_id_reused" if reused else "stale_revision" if stale else "limit" if limit else
                      "invalid_candidate" if status == "rejected" and all_diagnostics else "service_error")
            result.update(outcome="failed" if status == "failed" else "refused", reason=reason)
            if candidate and candidate not in (base, accepted):
                result["candidate_revision"] = candidate
        stages = (response.get("result") or {}).get("stages")
        result["validation"] = {"level": response.get("achieved_level"),
                                **({"stages": {k: v for k, v in stages.items() if k in ("represented", "constructed", "evaluated")}}
                                   if stages else {})}
        if changes is not None:
            result["source_changes"] = changes
        items = []
        for d in all_diagnostics:
            item, part = self._diagnostic(d), self._part_of(d, part_spans)
            items.append({**item, "part": part} if part else item)
        protocol_error = response.get("protocol_error")
        if protocol_error:
            items.append({"code": protocol_error.get("code"), "message": _short(protocol_error.get("message"))})
        result["diagnostics"] = {"items": items[:EDIT_DIAGNOSTICS], "total": len(items),
                                 "complete": len(items) <= EDIT_DIAGNOSTICS}
        if len(items) > EDIT_DIAGNOSTICS:
            result["diagnostics"]["more"] = {"operation": "reconcile", "request_id": request_id, "view": "diagnostics"}
        if result["outcome"] == "accepted":
            if base is None:
                result["changed_parts"] = {"items": [], "total": None,
                                           "note": "The base revision of this request is not recorded."}
            else:
                parts = self._changed_parts(request_id, base, response)
                result["changed_parts"] = {"items": parts[:PAGE], "total": len(parts), "cursor": None}
                if len(parts) > PAGE:  # the next page through changes, by a short cursor (section D5)
                    result["changed_parts"]["cursor"] = self._issue_cursor("changes", {"request_id": request_id},
                                                                           {"offset": PAGE})
            result["handles"] = {"glb": self._edit_glb(candidate, glb_wait)}
            if base is not None:
                self._add_bounds(result["changed_parts"], candidate, result["handles"]["glb"])
            if changes:
                result["handles"]["inspect"] = {"operation": "inspect", "selector": {"path": changes[0]["path"]},
                                                "fields": ["values"]}
            result["next"] = (self._next("accepted") if candidate == accepted else
                              "This edit was accepted as edit_revision; a later edit is now accepted_revision.")
        elif result["outcome"] == "refused" and result["reason"] == "stale_revision":
            result["next"] = "Inspect the accepted revision and edit against accepted_revision."
        elif result["outcome"] == "refused":
            result["next"] = "Read the diagnostics; the accepted revision is unchanged."
        else:
            result.setdefault("next", self._next("settle_later", request_id=request_id))
        return result

    def _add_bounds(self, changed: dict, revision: str, handle: dict) -> None:
        """Each changed part's bounds from the revision's own GLB (sections D6 and D8), or bounds: not_ready."""
        state, nodes = self._bounds_nodes(revision, wait=0, handle=handle)
        if state != "ready":
            changed["bounds"] = "not_ready"
            return
        for item in changed["items"]:
            if item["fields"] != ["removed"]:
                item["bounds"] = bounds.part_bounds(nodes, item["part"])

    # -- the short change result and the literal form (C286, sections D6 and D7) ---------------------------
    CHANGES = ("edit", "instantiate", "replace", "reconcile")
    SHORT_FIELDS = ("request_id", "outcome", "edit_revision", "accepted_revision", "source_changes", "changed_parts",
                    "diagnostics", "replacement", "reconciled", "next")
    _SPACED = re.compile(r"(?<![\w.\[\]])(-?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?)[ \t]+(" +
                         "|".join(sorted(UNITS, key=len, reverse=True)) + r")\b")

    def _finish_change(self, operation: str, args: dict, result: dict) -> dict:
        outcome = result.get("outcome")
        if outcome in ("refused", "failed"):
            return self._with_literal_form(operation, args, result)
        if operation == "instantiate" and outcome == "accepted":
            return self._fit_bindings(operation, args, self._short_or_detailed(operation, args, result))
        return self._short_or_detailed(operation, args, result)

    def _short_or_detailed(self, operation: str, args: dict, result: dict) -> dict:
        outcome = result.get("outcome")
        if outcome != "accepted" or args.get("detail"):
            if outcome == "accepted" and "handles" in result and "semantic" not in result["handles"]:
                revision = result.get("edit_revision")
                try:
                    result["handles"]["semantic"] = self._op_artifact({"kind": "semantic", "revision": revision})["handle"]
                except AuthoringError as exc:
                    result["handles"]["semantic"] = {"kind": "semantic", "revision": revision, "state": "failed",
                                                     "message": exc.message}
            return result
        short = {key: result[key] for key in self.SHORT_FIELDS if key in result}
        if not (short.get("diagnostics") or {}).get("total"):
            short.pop("diagnostics", None)
        if short.get("edit_revision") == short.get("accepted_revision"):
            short.pop("next", None)
        return short

    def _submitted_values(self, operation: str, args: dict) -> list[tuple[str, dict]]:
        """The values and offsets a change submitted as source text, each with the path or part it was given for."""
        if operation == "edit":
            return [(entry["value"], {"path": entry["path"]}) for entry in args.get("set", [])]
        if operation == "instantiate":
            out = []
            for spec in self._instantiate_parts(args):
                if isinstance(spec.get("offset"), str):
                    out.append((spec["offset"], {"part": spec["name"], "argument": "offset"}))
                out += [(entry["value"], {"part": spec["name"], "param": entry["param"]}) for entry in spec.get("set", [])]
            return out
        if operation == "replace":
            return [(entry["value"], {"part": args["name"], "param": entry["param"]}) for entry in args.get("set", [])]
        return []

    def _with_literal_form(self, operation: str, args: dict, result: dict) -> dict:
        """Section D7: a refused change whose value writes a number, a space and a unit is told the accepted form
        first; the value is not rewritten and the service's diagnostics follow unchanged."""
        found = []
        for value, where in self._submitted_values(operation, args):
            if self._SPACED.search(value):
                accepted = self._SPACED.sub(lambda m: f"{m.group(1)}[{m.group(2)}]", value)
                found.append({"code": "literal_form", "message": f"{value!r} writes a unit after a space; the "
                              f"literal form is {accepted!r}: the number and its unit in square brackets.",
                              "value": value, "accepted_form": accepted, **where})
        if not found:
            return result
        diagnostics = result.get("diagnostics") or {"items": [], "total": 0, "complete": True}
        items = found + list(diagnostics.get("items", []))
        result["diagnostics"] = {**diagnostics, "items": items[:EDIT_DIAGNOSTICS], "total": diagnostics.get("total", 0)
                                 + len(found), "complete": diagnostics.get("total", 0) + len(found) <= EDIT_DIAGNOSTICS}
        return result

    @staticmethod
    def _diagnostic(d: dict) -> dict:
        out = {"code": d.get("code"), "message": _short(d.get("message"))}
        primary = d.get("primary") or {}
        if primary.get("file"):
            out["at"] = f"{primary['file']}:{primary.get('start_byte')}-{primary.get('end_byte')}"
        repair = (d.get("repair") or {}).get("summary")
        if repair:
            out["repair"] = _short(repair)
        if d.get("details"):
            detail = json.dumps(d["details"], ensure_ascii=False, separators=(",", ":"))
            if len(detail) <= 120:
                out["details"] = d["details"]
        return out

    @staticmethod
    def _objects(response: dict) -> dict:
        run = (response.get("result") or {}).get("run_state") or {}
        return ((run.get("last_valid_state") or {}).get("objects")) or {}

    def _changed_parts(self, request_id: str, base: str | None, response: dict) -> list[dict]:
        before_response = self._send("validate", f"{request_id}#base", program_revision=base, requested_level="evaluated")
        before, after = self._objects(before_response), self._objects(response)
        parts = []
        for name in sorted(set(before) | set(after)):
            a, b = before.get(name), after.get(name)
            if a == b:
                continue
            if a is None or b is None:
                parts.append({"part": name, "fields": ["added" if a is None else "removed"]})
            else:
                parts.append({"part": name, "fields": sorted(k for k in set(a) | set(b) if a.get(k) != b.get(k))})
        return parts

    def _edit_glb(self, revision: str, wait: float = EDIT_GLB_WAIT_S) -> dict:
        """Wait a short, declared time for the accepted revision's GLB; the export continues if it is slower."""
        try:
            exported = self.export(revision, timeout=wait)
        except _Unknown:
            return {"kind": "glb", "revision": revision, "state": "not_ready",
                    "next": self._next("glb_running")}
        return self._glb_handle(revision, exported)

    def _glb_handle(self, revision: str, exported: dict) -> dict:
        if exported["status"] != "succeeded":
            return {"kind": "glb", "revision": revision, "state": "failed",
                    "diagnostics": [self._diagnostic(d) for d in exported.get("diagnostics", [])[:EDIT_DIAGNOSTICS]]}
        result = exported["result"]
        digest = result["sha256"].split(":", 1)[1]
        if not self.files.path("glb", digest).is_file():
            raw = self._retrieve(result["artifact_id"])
            if sha256(raw) != digest or len(raw) != result["total_bytes"]:
                raise AuthoringError("service_error", "The retrieved GLB does not match its recorded hash.",
                                     self._next("glb_again"))
            self.files.write("glb", raw)
        return self.files.handle("glb", digest, revision, self.accepted())

    # -- bounds of parts (C286, the specification's section D8) ----------------------------------------
    BOUNDS_CACHE = 32

    def _bounds_nodes(self, revision: str, wait: float = EDIT_GLB_WAIT_S, handle: dict | None = None):
        """("ready", nodes) from the revision's own GLB, or ("not_ready", None) when that GLB is not available
        within the wait. The nodes of another revision are never returned."""
        if revision in self._bounds:
            return "ready", self._bounds[revision]
        if handle is None:
            try:
                handle = self._glb_handle(revision, self.export(revision, timeout=wait))
            except _Unknown:
                return "not_ready", None
        if handle.get("state") not in ("ready", "stale") or handle.get("revision") != revision:
            return "not_ready", None
        nodes = bounds.read_nodes(Path(handle["path"]).read_bytes())
        if len(self._bounds) >= self.BOUNDS_CACHE:
            self._bounds.pop(next(iter(self._bounds)))
        self._bounds[revision] = nodes
        return "ready", nodes

    def _retrieve(self, artifact_id: str) -> bytes:
        data, offset = bytearray(), 0
        while offset is not None:
            chunk = self._send("artifact", f"bytes:{uuid.uuid4().hex}", artifact_id=artifact_id, offset=offset,
                               max_bytes=CHUNK)
            self._raise_unless_succeeded(chunk, "artifact retrieval")
            data.extend(base64.b64decode(chunk["result"]["data_base64"], validate=True))
            offset = chunk["result"]["next_offset"]
        return bytes(data)

    # -- reconciliation ----------------------------------------------------------------------
    def _base_of(self, request_id: str) -> str | None:
        status = self._status(f"{request_id}#base")
        if status["disposition"] == "unknown_identity":
            return None
        return status["target"].get("program_revision")

    def _op_reconcile(self, args):
        request_id = args["request_id"]
        status = self._status(request_id)
        if status["disposition"] == "unknown_identity":
            return {"request_id": request_id, "outcome": "not_found", "accepted_revision": self.accepted(),
                    "note": "No request with this identity reached the store; nothing was committed under it.",
                    "next": "Sending the same edit again with this request_id is safe."}
        target = status["target"]
        if args.get("view") == "diagnostics":
            items = [self._diagnostic(d) for d in target.get("diagnostics", [])]
            if target.get("protocol_error"):
                items.append({"code": target["protocol_error"].get("code"),
                              "message": _short(target["protocol_error"].get("message"))})
            page = self._local_page("reconcile", args, {"request_id": request_id}, "diagnostics", items, "cursor")
            return {**page, "accepted_revision": self.accepted()}
        if target.get("operation") != "edit":
            return {"request_id": request_id, "operation_reconciled": target.get("operation"),
                    "status": target.get("status"), "accepted_revision": self.accepted()}
        return {**self._edit_result(request_id, self._base_of(request_id), target, None, glb_wait=0.5),
                "reconciled": True}

    def _op_changes(self, args):
        request_id = args["request_id"]
        status = self._status(request_id)
        target = status["target"]
        if status["disposition"] == "unknown_identity" or target.get("operation") != "edit" or target["status"] != "succeeded":
            raise AuthoringError("not_found", "No accepted edit has this request_id.",
                                 "Call reconcile with the request_id.")
        base = self._base_of(request_id)
        parts = self._changed_parts(request_id, base, target)
        return self._local_page("changes", args, {"request_id": request_id, "base_revision": base,
                                                  "revision": target.get("program_revision")}, "items", parts, "cursor")

    def _op_cancel(self, args):
        request_id = args["request_id"]
        response = self._send("cancel", f"cancel:{uuid.uuid4().hex}", target_request_id=request_id)
        result = response["result"]
        out = {"request_id": request_id, "disposition": result["disposition"], "accepted_revision": self.accepted()}
        if result["disposition"] != "unknown_identity" and result["target"].get("operation") == "edit":
            out["target"] = self._edit_result(request_id, self._base_of(request_id), result["target"], None,
                                              glb_wait=0.5)
        return out

    # -- artifacts ---------------------------------------------------------------------------
    def export(self, revision: str, timeout: float | None = None) -> dict:
        """Export through the service under one identity per revision, shared by edit, artifact and preview.

        A repeated call returns the service's recorded response or waits on the running request. An
        export whose outcome the service recorded as unknown (its process closed) is sent once more
        under a new identity.
        """
        request_id = f"export:{revision.split(':', 1)[1][:40]}"
        fields = {"program_revision": revision, "destination": self.destination}
        if self.profile == SOURCE_PROFILE:
            fields["options"] = dict(EXPORT_OPTIONS)
        response = self._send("export", request_id, timeout=timeout, **fields)
        if response["status"] == "unknown_outcome":
            response = self._send("export", f"{request_id}:{uuid.uuid4().hex[:8]}", timeout=timeout, **fields)
        return response

    def glb_bytes(self, revision: str, timeout: float | None = None) -> tuple[bytes, dict]:
        """The GLB of an accepted revision through the service (exported once, then read from its file)."""
        try:
            handle = self._glb_handle(revision, self.export(revision, timeout=timeout))
        except _Unknown:
            handle = {"kind": "glb", "revision": revision, "state": "not_ready"}
        if handle["state"] not in ("ready", "stale"):
            raise AuthoringError("not_found", "The GLB of this revision is not available.", self._next("glb_again"),
                                 handle=handle)
        return Path(handle["path"]).read_bytes(), handle

    def _op_artifact(self, args):
        revision = args.get("revision", self.accepted())
        try:
            self.service.read_program(self.project, revision)
        except Exception:
            raise AuthoringError("not_found", f"The revision {revision} is not in this project.",
                                 "Use accepted_revision.")
        try:
            exported = self.export(revision)
        except _Unknown:
            return {"handle": {"kind": args["kind"], "revision": revision, "state": "not_ready",
                               "next": "The export is still running; call artifact again."}}
        glb = self._glb_handle(revision, exported)
        if args["kind"] == "glb" or glb["state"] not in ("ready", "stale"):
            return {"handle": glb}
        program = self.service.read_program(self.project, revision)
        raw_glb = Path(glb["path"]).read_bytes()
        if self.profile == PARAMETRIC_PROFILE:
            from ..parametric.delivery import build_sidecar
            compiler = self.service._runtime.compile_program(program)
            sidecar = build_sidecar(compiler, program_revision=revision, glb_sha256=sha256(raw_glb))
        else:
            from ..semantic_export import build_semantic_manifest, canonical_bytes
            sidecar = canonical_bytes(build_semantic_manifest(program, raw_glb, accepted_program_revision=revision,
                                                              required_features=list(SIDECAR_FEATURES)))
        digest = self.files.write("semantic", sidecar)
        return {"handle": self.files.handle("semantic", digest, revision, self.accepted())}

    def read_uri(self, uri: str) -> tuple[str, bytes]:
        try:
            return self.files.resolve(uri)
        except KeyError:
            raise AuthoringError("not_found", f"No artifact of this project has the URI {uri}.",
                                 "Use a uri from a handle.")

    # -- preview -----------------------------------------------------------------------------
    def _op_preview(self, args):
        if "compare_with" in args and args.get("fresh_framing") is True:
            raise AuthoringError("invalid_arguments", "A comparable pair is framed on both revisions; it takes no "
                                 "fresh_framing.", "Leave out fresh_framing, or leave out compare_with for a single "
                                 "preview.", argument="arguments.fresh_framing", expected="no fresh_framing with compare_with")
        if self.previewer is None:
            raise AuthoringError("renderer_unavailable", "No renderer is configured for this interface.",
                                 "Ask the host to start the adapter with the pinned Blender.")
        if "compare_with" in args:
            # The comparable pair (C282, the specification's section A): revision is the after image.
            return self.previewer.preview_pair(self, args.get("revision", self.accepted()), args["compare_with"])
        return self.previewer.preview(self, args.get("revision", self.accepted()), bool(args.get("fresh_framing", False)))
