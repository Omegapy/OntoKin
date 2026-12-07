"""The one capability registry of the concise interface ``ontokin.author/0.3``.

The card, the help topics and the adapter's tool list are generated from the entries below and
from nothing else. Each operation is marked ``listed`` or not: the adapter lists and accepts by
default the listed operations only (the listing ``model``), and every operation when it is started
with ``--tools all`` (the listing ``all``, for hosts and scripted clients; C286, section D1). Every binding of an operation or a source feature to a service operation, a
store or an artifact contract is stated here explicitly; none is derived from the membership
sets of ``ontokin.profile_capabilities``. Every entry has exactly one state: ``experimental``,
``implemented`` or ``released``.

This registry covers what the concise interface exposes in C276 and C277 (stage 2: the
parametric-0.1 profile) and C282's three additions (the comparable pair, the field group
``parameters`` and ``replace``). It does not catalogue the 22
historical routes; ``NOT_COVERED`` names what it leaves out.
"""
from __future__ import annotations

import json

from . import INTERFACE_ID  # one identifier for the subpackage

STATES = ("experimental", "implemented", "released")
LISTINGS = ("model", "all")

INTERFACE = {
    "id": INTERFACE_ID,
    "state": "experimental",
    "service_binding": "ontokin.agent/0.2",
    "parametric_binding": "the parametric-0.1 binding of ontokin.agent/0.2 (ontokin/parametric/service.py)",
    "source_profile": "construction-0.1 or the experimental parametric-0.1, one for each project",
    "store": "program store of ontokin.agent/0.2",
    "artifact_contracts": ["ontokin.glb/0.2 and the semantic sidecar 0.1 (construction-0.1)",
                           "ontokin.parametric-glb/0.1 and ontokin.semantic-export/0.2 (parametric-0.1)"],
    "renderer": "Blender 5.2.5 LTS, external executable, pinned by hash",
}

# The pattern requires at least one character, so no minLength is needed (C286, TASK-009: shorter schemas).
REQUEST_ID = {"type": "string", "maxLength": 120, "pattern": "^[A-Za-z0-9._:-]+$"}
DETAIL = {"type": "boolean"}
REVISION = {"type": "string", "pattern": "^sha256:[0-9a-f]{64}$"}
LIMIT = {"type": "integer", "minimum": 1, "maximum": 20}
CURSOR = {"type": "string", "minLength": 1, "maxLength": 65536}
SELECTOR = {"type": "object", "additionalProperties": False, "properties": {
    "element_id": {"type": "array", "minItems": 1, "maxItems": 256, "items": {"type": "string", "maxLength": 200}},
    "kind": {"type": "string", "maxLength": 64}, "path": {"type": "string", "maxLength": 32768},
    "class_name": {"type": "string", "maxLength": 32768}, "role": {"type": "string", "maxLength": 32768},
    "relation": {"type": "string", "maxLength": 32768}, "source_id": {"type": "string", "maxLength": 200}}}
FIELDS = {"type": "array", "minItems": 1, "maxItems": 12, "items": {"type": "string", "maxLength": 64}}
PART_NAME = {"type": "string", "pattern": "^[a-z][a-z0-9_]{0,31}$"}
COMPONENT = {"type": "string", "pattern": "^[A-Z][A-Za-z0-9]{0,63}$"}
ASSEMBLY = {"type": "string", "pattern": "^[a-z][a-z0-9_]{0,63}$"}
PART_SET = {"type": "array", "maxItems": 8, "items": {
    "type": "object", "additionalProperties": False, "required": ["param", "value"],
    "properties": {"param": {"type": "string", "pattern": "^[a-z][a-z0-9_]{0,63}$"},
                   "value": {"type": "string", "minLength": 1, "maxLength": 96, "pattern": "^[^;{}\\n]*$"}}}}
# Three numbers in metres, or a source expression under the rules of a value of set (C286, section D4).
OFFSET = {"type": ["array", "string"], "minItems": 3, "maxItems": 3,
          "items": {"type": "number", "minimum": -8, "maximum": 8},
          "minLength": 1, "maxLength": 160, "pattern": "^[^;{}\\n]*$"}
BUDGETS = {"type": "object", "additionalProperties": False, "properties": {
    "max_operations": {"type": "integer", "minimum": 1, "maximum": 100000},
    "max_elapsed_ms": {"type": "integer", "minimum": 1, "maximum": 30000}}}


def _schema(required: dict, optional: dict | None = None) -> dict:
    properties = {**required, **(optional or {})}
    return {"type": "object", "additionalProperties": False, "properties": properties, "required": sorted(required)}


# name: listed for a model, purpose, state, input schema, service operations it uses, help topic
OPERATIONS = {
    "card": {"listed": True, "purpose": "The listed operations, limits and help topics.", "state": "experimental",
             "schema": _schema({}), "uses": [], "topic": "overview"},
    "help": {"listed": True, "purpose": "One help topic.", "state": "experimental",
             "schema": _schema({"topic": {"type": "string", "enum": []}}), "uses": [], "topic": "overview"},
    "design": {"listed": True, "purpose": "The whole design: values, derived values, parts with bindings and bounds.",
               "state": "experimental",
               "schema": _schema({}, {"revision": REVISION, "cursor": CURSOR, "detail": DETAIL}),
               "uses": ["inspect", "export"], "topic": "design"},
    "components": {"listed": True, "purpose": "Placeable components: parameters, defaults, placement rule, and the "
                                              "request form of instantiate.",
                   "state": "experimental", "schema": _schema({}, {"cursor": CURSOR}), "uses": [], "topic": "design"},
    "state": {"listed": False, "purpose": "The accepted revision, its part count, artifact and preview states.",
              "state": "experimental", "schema": _schema({}), "uses": ["inspect"], "topic": "overview"},
    "discover": {"listed": False, "purpose": "The profile's catalog, filtered and paged.", "state": "experimental",
                 "schema": _schema({}, {"filter": {"type": "string", "maxLength": 1024}, "limit": LIMIT, "cursor": CURSOR}),
                 "uses": ["discover"], "topic": "inspect"},
    "inspect": {"listed": True, "purpose": "Scoped, paged inspection of a revision.", "state": "experimental",
                "schema": _schema({"selector": SELECTOR, "fields": FIELDS},
                                  {"revision": REVISION, "limit": LIMIT, "cursor": CURSOR}),
                "uses": ["inspect"], "topic": "inspect"},
    "edit": {"listed": True, "purpose": "Set authored values in one edit.",
             "state": "experimental",
             "schema": _schema({"request_id": REQUEST_ID, "expected_revision": REVISION,
                                "set": {"type": "array", "minItems": 1, "maxItems": 20, "items": {
                                    "type": "object", "additionalProperties": False, "required": ["path", "value"],
                                    "properties": {"path": {"type": "string", "minLength": 1, "maxLength": 32768},
                                                   "value": {"type": "string", "minLength": 1, "maxLength": 4096}}}}},
                               {"budgets": BUDGETS, "detail": DETAIL}),
             "uses": ["inspect", "edit", "validate", "export"], "topic": "edit"},
    "instantiate": {"listed": True, "purpose": "Add one or several parts to an assembly in one edit; components gives "
                                               "the request form.",
                    "state": "experimental",
                    "schema": _schema({"request_id": REQUEST_ID, "expected_revision": REVISION, "assembly": ASSEMBLY},
                                      {"component": COMPONENT, "name": PART_NAME, "offset": OFFSET, "set": PART_SET,
                                       "detail": DETAIL,
                                       "parts": {"type": "array", "minItems": 1, "maxItems": 16, "items": {
                                           "type": "object", "additionalProperties": False,
                                           "required": ["component", "name", "offset"],
                                           "properties": {"component": COMPONENT, "name": PART_NAME, "offset": OFFSET,
                                                          "set": PART_SET}}}}),
                    "uses": ["inspect", "edit", "validate", "export"], "topic": "construction"},
    "replace": {"listed": True, "purpose": "Exchange an instantiated part for another component in one edit: name is "
                                           "new (not part); the old offset is kept (set takes no offset); values of "
                                           "the same name and type are carried.",
                "state": "experimental",
                "schema": _schema({"request_id": REQUEST_ID, "expected_revision": REVISION, "assembly": ASSEMBLY,
                                   "part": PART_NAME, "component": COMPONENT, "name": PART_NAME},
                                  {"set": PART_SET, "detail": DETAIL}),
                "uses": ["edit", "validate", "export"], "topic": "replace"},
    "changes": {"listed": False, "purpose": "A page of an accepted edit's changed parts.", "state": "experimental",
                "schema": _schema({"request_id": REQUEST_ID}, {"cursor": CURSOR}), "uses": ["status"], "topic": "edit"},
    "reconcile": {"listed": False, "purpose": "A request_id's recorded outcome or full diagnostics.", "state": "experimental",
                  "schema": _schema({"request_id": REQUEST_ID},
                                    {"view": {"type": "string", "enum": ["outcome", "diagnostics"]}, "cursor": CURSOR,
                                     "detail": DETAIL}),
                  "uses": ["status"], "topic": "refusals"},
    "cancel": {"listed": False, "purpose": "Ask the service to cancel a request_id.", "state": "experimental",
               "schema": _schema({"request_id": REQUEST_ID}), "uses": ["cancel"], "topic": "refusals"},
    "artifact": {"listed": False, "purpose": "A handle to a revision's GLB or semantic sidecar (no bytes).", "state": "experimental",
                 "schema": _schema({"kind": {"type": "string", "enum": ["glb", "semantic"]}}, {"revision": REVISION}),
                 "uses": ["export", "artifact"], "topic": "artifacts"},
    "preview": {"listed": True, "purpose": "Render a revision, or a before/after pair, to four-view images.",
                "state": "experimental",
                "schema": _schema({}, {"revision": REVISION, "fresh_framing": {"type": "boolean"},
                                       "compare_with": REVISION}),
                "uses": ["export", "artifact"], "topic": "preview"},
}

# Source features and bindings that the concise interface exposes in this scope.
FEATURES = {
    "authored-literal-set": {"state": "experimental", "summary": "Replace an authored literal initializer of a parameter, named by its inspection path.",
                             "source_profile": "construction-0.1", "service_operation": "ontokin.agent/0.2 edit (byte patch)",
                             "store": "program store", "artifact": None},
    "scoped-inspection": {"state": "implemented", "summary": "The service's selector, field groups and limit; pages fitted to the result bound, short cursors.",
                          "source_profile": "construction-0.1", "service_operation": "ontokin.agent/0.2 inspect",
                          "store": "program store", "artifact": None},
    "filtered-discovery": {"state": "implemented", "summary": "The service's catalog filter and limit; fitted pages, short cursors.",
                           "source_profile": "construction-0.1", "service_operation": "ontokin.agent/0.2 discover",
                           "store": None, "artifact": None},
    "glb-delivery": {"state": "released", "summary": "The GLB of an accepted revision, exported by the service.",
                     "source_profile": "construction-0.1", "service_operation": "ontokin.agent/0.2 export, artifact",
                     "store": "program store artifacts", "artifact": "ontokin.glb/0.2"},
    "semantic-sidecar": {"state": "implemented", "summary": "The sidecar built by build_semantic_manifest from the accepted program and its GLB.",
                         "source_profile": "construction-0.1", "service_operation": "ontokin.agent/0.2 artifact",
                         "store": "interface output directory", "artifact": "semantic sidecar"},
    "preview-render": {"state": "experimental", "summary": "A contact sheet rendered from the accepted revision's GLB by the pinned Blender.",
                       "source_profile": "construction-0.1", "service_operation": "ontokin.agent/0.2 export, artifact",
                       "store": "interface output directory", "artifact": "image/png contact sheet"},
    "parametric-geometry": {"state": "experimental",
                            "summary": ("Curved geometry of parametric-0.1 (revolutions, section lofts with caps and "
                                        "openings, mirror, three-factor materials) through the same operations; its "
                                        "dimensions are parameters with authored literals."),
                            "source_profile": "parametric-0.1",
                            "service_operation": "the parametric-0.1 binding of ontokin.agent/0.2 (inspect, edit, export, artifact)",
                            "store": "program store", "artifact": "ontokin.parametric-glb/0.1, ontokin.semantic-export/0.2"},
    "comparable-preview": {"state": "experimental",
                           "summary": ("preview with compare_with: two revisions' sheets in one renderer run under one "
                                       "camera fitted to both (C282)."),
                           "source_profile": "construction-0.1 or parametric-0.1",
                           "service_operation": "ontokin.agent/0.2 export, artifact (both revisions)",
                           "store": "interface output directory", "artifact": "two image/png contact sheets"},
    "focused-inspection": {"state": "experimental",
                           "summary": ("inspect with the field group parameters: an object's declared parameters, "
                                       "condensed from the service's values without geometry (C282)."),
                           "source_profile": "construction-0.1 or parametric-0.1",
                           "service_operation": "ontokin.agent/0.2 inspect (identity, values)",
                           "store": "program store", "artifact": None},
    "part-replacement": {"state": "experimental",
                         "summary": ("replace: one edit that exchanges a part instantiate added for another placeable "
                                     "component at the same place; the old key ends, the new name has its own (C282)."),
                         "source_profile": "construction-0.1 or parametric-0.1",
                         "service_operation": "ontokin.agent/0.2 validate, edit (byte patches), export",
                         "store": "program store", "artifact": None},
}

# What discovery and the card report about the interface itself (REQ-010).
STANDING = {
    "supported": ("Edit authored literals; add (instantiate) and replace placeable parts; paged inspection (also "
                  "fields [\"parameters\"]) and discovery; GLB and sidecar handles; previews and before/after pairs "
                  "(compare_with) in the pinned Blender 5.2.5."),
    "limits": ("One project and one source profile; edits replace authored literals; pages of whole items fitted to "
               "16,384 bytes per result (at most 20 items); 30 s per call, 180 s per render; the service's ordinary "
               "ceilings."),
    "known_failures": ["The animated 100-part rack's GLB export passes the 30,000 ms ceiling (stage 4).",
                       "A parametric part's whole values can pass the result bound; inspect one property's path.",
                       "Smooth knots can overshoot (the curved panel: about 14 mm).",
                       "Large curved scenes can exceed the tessellation budget."],
}

NOT_COVERED = ("The 21 other historical routes (ontokin.agent/0.1 and 0.3 to 0.22) and their profiles; "
               "creating a project (a host command); module changes; runs, evaluation steps and resets; "
               "surface mesh pages.")

HELP = {
    "overview": (
        "ontokin.author/0.3 is an experimental, concise interface to one OntoKin project. Accepted .ok source is "
        "authoritative; every change names the revision it expects. Start with design (the whole design: the "
        "accepted revision, values, parts and their bounds) and components (what instantiate can place). An "
        "accepted change returns its revisions, source changes and changed parts with bounds; detail: true adds "
        "the base revision, validation and GLB and sidecar handles. An outcome that did not arrive is settled by "
        "sending the same request again with the same request_id: the recorded outcome returns and nothing is "
        "applied twice. Cancelling a running call cancels its change. preview renders images. Hosts and scripted "
        "clients can list every operation (serve --tools all): state, discover, changes, reconcile, cancel and "
        "artifact."),
    "design": (
        "design gives the whole design: each top-level object's values {name, path, source, editable} (edit takes path "
        "and a source in the same form) and derived values {name, source, value}, and each part's path, component, "
        "bindings (source text) and bounds [min x, min y, min z, max x, max y, max z] in mm, Y up, from the "
        "revision's GLB (bounds.state not_ready: none given). A long answer gives next_cursor: call again with the "
        "same arguments and cursor. detail: true adds GLB and sidecar handles. components lists what instantiate can "
        "place: params {name, type, default} and placement, the expression by which the component places itself "
        "from offset and its other params (null with placement_note when it has no single follow member)."),
    "inspect": (
        "inspect takes the service's selector (for example {\"path\": \"‹object›.‹parameter›\"} or "
        "{\"kind\": \"object\"}) and field groups (for example [\"identity\", \"values\"]). It returns the largest page of "
        "whole items that fits the result bound, at most limit (10 unless given, at most 20), with total and a short "
        "next_cursor: send it with the same arguments for the next page. Use a narrow selector; the full state is available page by page. components "
        "lists what instantiate can place (hosts: discover lists the language catalog). fields [\"parameters\"] (alone "
        "or with \"identity\") lists each selected object's parameters, inherited ones too (inherited: true): name, "
        "type, value, unit, origin, source text, editable and depends_on, without geometry. If one object's answer passes the result bound, "
        "inspect one property's path with [\"values\"]."),
    "edit": (
        "edit sets authored values: {\"request_id\": \"your-unique-id\", \"expected_revision\": <accepted_revision>, "
        "\"set\": [{\"path\": \"‹object›.‹parameter›\", \"value\": \"‹value›\"}]}. The path must name a parameter " "whose value is an authored literal; design lists each with its path and source. A value is source text: a " "length is a number and its unit in square brackets, 220[mm], never 220 mm (refused as literal_form). The result gives the outcome, the two revisions, the "
        "source changes and each changed part with its bounds in mm; detail: true adds the base revision, validation "
        "and GLB and sidecar handles. Use a new request_id for every new edit; send the same request again only to "
        "settle it."),
    "refusals": (
        "A refused change leaves the accepted revision and its artifacts unchanged and names that revision: "
        "stale_revision means another change was accepted first (call design and change against accepted_revision); "
        "invalid_candidate means the new source is not valid (read the diagnostics). outcome unknown means the "
        "answer did not arrive in time: the change may or may not have committed; send the same request again with "
        "the same request_id before anything else (hosts: reconcile). Cancelling the call asks the service to stop "
        "its change."),
    "artifacts": (
        "detail: true on design or on a change returns handles {kind, uri, path, revision, sha256, media_type, "
        "bytes, state} of the revision's GLB and semantic sidecar (hosts: artifact). state is ready, not_ready, "
        "failed or stale. Read the bytes from path if you share the filesystem, otherwise read uri as a resource."),
    "preview": (
        "preview renders the accepted revision (or a named one) with Blender: one contact sheet with the front, side, "
        "rear and three-quarter views, each labelled with its revision. The image is returned; a larger copy stays on "
        "disk. The framing fits the object's projected bounds with a margin and is kept while the object fits it, so a "
        "change of size stays visible; otherwise the result says framing: changed and why. fresh_framing: true frames "
        "again. compare_with: <earlier revision> renders a pair in one run, it and the named revision under one camera "
        "fitted to both (not the stored framing): two images, before first; pair.frame_report says per view whether "
        "each lies inside. An older revision's preview is stale. A preview is for looking, not proof of geometry."),
    "limits": (
        "Bounds: pages of whole items fitted to 16,384 bytes per result (at most 20 items, cursors of at most 16 "
        "characters), 20 set entries per edit, 30 s per call, 180 s per render, "
        "100,000 operations and 30,000 ms per service request. One source profile for each project (construction-0.1 "
        "or parametric-0.1); edits change authored literals only."),
    "parametric": (
        "Profile parametric-0.1 has curved geometry: revolve (a profile turned about the part's +Y axis), section_loft "
        "(cubic sections along +Z, with caps and window openings) and mirror, each with a material (base color, "
        "metallic, roughness). Dimensions, materials and quality are ordinary parameters. A part's values hold its "
        "whole geometry and can pass the result bound: inspect a part with fields [\"identity\"], then one property's "
        "path (e.g. {\"path\": \"‹object›.‹parameter›\"}) with fields [\"values\"], and edit the literal it "
        "names. The GLB is ontokin.parametric-glb/0.1, the sidecar ontokin.semantic-export/0.2. An edit making the "
        "geometry invalid (a self-crossing profile, an open closed solid, zero thickness) is refused. Tessellation has "
        "its own budget (4,000,000 units, 2,000,000 triangles). Joints: \"bounded\", knot or section (no overshoot; "
        "sidecar 0.3); \"knotwise\", inner section (each knot bounded by its own handles; 0.4); \"square\", end "
        "section (meets the mirror plane smoothly; 0.4)."),
    "construction": (
        "instantiate adds parts to an assembly as one edit: {\"request_id\", \"expected_revision\", \"assembly\": \"‹object›\", \"parts\": [{\"component\": \"‹Component›\", \"name\", \"offset\", \"set\"}] (1 to 16)}, or one part "
        "with component, name, offset and set at the top. offset is [x, y, z] in metres or a source expression; a set "
        "value is source text (at most 8 per part). Either may name a parameter of the assembly's object, "
        "\"<object>.<parameter>\", so the part follows its edits. A component is placeable when it is a public class "
        "of the entry with parent_frame (FrameRef) and offset (Vec3<Length>); components lists them with their "
        "placement rule. Each new part is \"<assembly>.<name>\" with its own identity. One invalid part (a duplicate "
        "name, a component that is not placeable, a wrong unit, invalid geometry) refuses the whole request, names "
        "the part and changes nothing."),
    "materials": (
        "In a parametric-0.1 project each material is opaque with three factors: a base color rgba(r, g, b, 1), "
        "metallic and roughness from 0 to 1; open surfaces are double-sided. The set (color; metallic, roughness): "
        "paint (the project's paint color; 0, 0.35), glass (rgba(0.04, 0.06, 0.08, 1); 0, 0.05; the glazing is "
        "opaque), lamp-clear (rgba(0.92, 0.92, 0.86, 1); 0, 0.1), lamp-red (rgba(0.7, 0.05, 0.04, 1); 0, 0.15), rubber "
        "(rgba(0.05, 0.05, 0.05, 1); 0, 0.9), chrome (rgba(0.9, 0.9, 0.92, 1); 1, 0.15). Inspect and edit them like "
        "any parameter where the source authors them (e.g. {\"path\": \"‹object›.‹parameter›\"}). The GLB's material carries the same numbers; a value outside 0 to 1 is refused "
        "and changes nothing. No texture, clearcoat, transparency, transmission or emission exists; a preview shows the "
        "factors under the studio's fixed lighting, not as a destination would."),
    "replace": (
        "replace exchanges a part that instantiate added for another placeable component at the same place, as one "
        "edit: {\"request_id\": ..., \"expected_revision\": ..., \"assembly\": <top-level object>, \"part\": <part "
        "to replace>, \"component\": <placeable class>, \"name\": <new name, not part>, \"set\": [{\"param\": ..., "
        "\"value\": ...}] (at most 8)}. The new part keeps the old offset; other values are carried where the new "
        "component has a public parameter of the same type, set overrides them, the rest are dropped "
        "(replacement.carried, set, dropped; replacement.bindings gives the new part's values as source text). The old "
        "part's identity ends; the new name has its own. Only a part in "
        "instantiate's form (key = name with - for _) that nothing else in the entry names, its own values included, is "
        "replaceable (else not_replaceable). A refusal changes nothing."),
}
OPERATIONS["help"]["schema"]["properties"]["topic"]["enum"] = sorted(HELP)


def _check() -> None:
    for name, entry in {**OPERATIONS, **FEATURES}.items():
        if entry["state"] not in STATES:
            raise ValueError(f"registry entry {name} has state {entry['state']!r}")
    for name, entry in OPERATIONS.items():
        if entry["topic"] not in HELP:
            raise ValueError(f"operation {name} names an unknown help topic")
        if not isinstance(entry.get("listed"), bool):
            raise ValueError(f"operation {name} is not marked listed or not")


_check()


def operations(listing: str = "model") -> list[str]:
    """The operations of a listing: the listed ones for a model, every one for hosts and scripted clients."""
    if listing not in LISTINGS:
        raise ValueError(f"unknown listing {listing!r}")
    return [name for name, entry in OPERATIONS.items() if listing == "all" or entry["listed"]]


def card_text(listing: str = "model") -> str:
    """The card, generated from the registry only; it names the operations of its listing and no other."""
    lines = [f"# {INTERFACE_ID} ({INTERFACE['state']})", "",
             f"One OntoKin project through {INTERFACE['service_binding']} ({INTERFACE['source_profile']}). "
             "Accepted source is authoritative; results are short; artifacts are handles.", "",
             "| operation | state | purpose | required arguments |", "| --- | --- | --- | --- |"]
    for name in operations(listing):
        entry = OPERATIONS[name]
        required = ", ".join(entry["schema"]["required"]) or "none"
        lines.append(f"| {name} | {entry['state']} | {entry['purpose']} | {required} |")
    lines += ["", "Supported: " + STANDING["supported"], "", "Limits: " + STANDING["limits"], "",
              "Known failures: " + " ".join(STANDING["known_failures"]), "",
              "Help topics: " + ", ".join(sorted(HELP)) + ". Call help with one topic.", ""]
    return "\n".join(lines)


PLACEHOLDERS = ("‹object›.‹parameter›", "‹object›", "‹value›", "‹part›", "‹Component›")

# The request form of instantiate that components gives on every page (section D12, item 1), with the open
# project's examples in place of the placeholders.
COMPONENTS_INSTANTIATE = (
    "instantiate {\"request_id\", \"expected_revision\", \"assembly\": \"‹object›\", \"parts\": [{\"component\": "
    "\"‹Component›\", \"name\", \"offset\": [0, 0, 0], \"set\": [{\"param\", \"value\"}]}]} adds 1 to 16 parts in one "
    "edit. offset is [x, y, z] in metres or a source expression; each value is source text (e.g. \"‹value›\"). A "
    "value or offset may name a value or derived value of the assembly by its path as design gives it (e.g. "
    "\"‹object›.‹parameter›\"; self. is not valid here), and the part then follows its edits. The result gives each added part's "
    "bindings and bounds. Refusals: help construction.")
PLACEHOLDER_NOTE = ("Examples are placeholders: ‹object›, ‹object›.‹parameter›, ‹value›, ‹part› and ‹Component› stand for "
                    "names of the open project, which the served card and help give (section D9).")


def with_examples(text: str, examples: dict | None) -> str:
    """The text with each placeholder replaced by the open project's example where it has one (section D9)."""
    for placeholder in PLACEHOLDERS:
        if examples and examples.get(placeholder):
            text = text.replace(placeholder, examples[placeholder])
    return text


def help_text(topic: str, listing: str = "model") -> str:
    """One help topic; its closing line names the topic's operations of the listing and no other (section D1)."""
    if topic not in HELP:
        raise KeyError(topic)
    shown = operations(listing)
    related = sorted(name for name, entry in OPERATIONS.items() if entry["topic"] == topic and name in shown)
    tail = f"\n\nOperations: {', '.join(related)}." if related else ""
    return f"# {topic}\n\n{HELP[topic]}{tail}\n"


LEAN_KEYWORDS = ("type", "properties", "items", "enum", "required")


def lean_schema(schema):
    """A schema's lean form (section D1): its types, properties, items, enumerations and non-empty required
    arguments. The interface still checks every call against the whole schema."""
    if not isinstance(schema, dict):
        return schema
    out = {}
    for key in LEAN_KEYWORDS:
        if key not in schema or (key == "required" and not schema[key]):
            continue
        value = schema[key]
        if key == "properties":
            value = {name: lean_schema(entry) for name, entry in value.items()}
        elif key == "items":
            value = lean_schema(value)
        out[key] = json.loads(json.dumps(value))
    return out


def tool_definitions(listing: str = "model") -> list[dict]:
    """The adapter's tools, one per operation of the listing: the model's listing shows lean schemas, the
    listing of every operation the whole schemas (section D1)."""
    shown = lean_schema if listing == "model" else (lambda schema: json.loads(json.dumps(schema)))
    return [{"name": name, "description": OPERATIONS[name]["purpose"], "inputSchema": shown(OPERATIONS[name]["schema"])}
            for name in operations(listing)]


def registry_document() -> dict:
    return {"interface": INTERFACE, "operations": {k: {x: v[x] for x in ("listed", "purpose", "state", "uses", "topic")}
                                                  for k, v in OPERATIONS.items()},
            "features": FEATURES, "not_covered": NOT_COVERED}
