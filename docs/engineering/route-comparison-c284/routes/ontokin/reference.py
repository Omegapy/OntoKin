"""The OntoKin route's scripted reference: the concise interface's actions that solve a task (C284, TASK-011 and
TASK-018; REQ-015).

The actions are derived from a task's declaration alone (its kind and its request), with the specification's
bindings (``geometry.BINDINGS``); no task identifier occurs here. A construction instantiates each occurrence to add,
binding its parameters to the assembly's values; a local or dependent change edits the named dimension of the
assembly object; a recovery edits it to the preferred value, which must be refused, and then to the fallback; a
replacement replaces the occurrence with the new component, carrying the parameters of the same name and setting the
new component's own values. ``act`` performs one action and records its outcome against its expectation.
"""
from __future__ import annotations

import time

import geometry as G

OBJECT = {"workbench": "workbench", "lamp-post": "lamp_post"}
CLASS = {"top": "Top", "leg": "Leg", "leg-tapered": "LegTapered", "rail-long": "RailLong", "rail-short": "RailShort",
         "shelf": "Shelf", "base": "Base", "pole": "Pole", "crossbar": "Crossbar", "lantern": "Lantern",
         "lantern-cone": "LanternCone"}


def mm(value: float) -> str:
    return f"{value:g}[mm]"


def instantiate(assembly: str, role: str) -> dict:
    cls, fixed = G.ROLES[assembly][role]
    obj = OBJECT[assembly]
    values = [{"param": p, "value": f"{obj}.{a}"} for p, a in G.BINDINGS[assembly][cls]]
    values += [{"param": k, "value": f"{v:g}"} for k, v in fixed.items()]
    return {"label": f"instantiate {role}", "operation": "instantiate", "expect": "accepted",
            "arguments": {"assembly": obj, "component": CLASS[cls], "name": role, "offset": [0, 0, 0], "set": values}}


def construction_actions(assembly: str, roles: list) -> list:
    return [instantiate(assembly, r) for r in roles]


def edit(assembly: str, name: str, value: float, expect: str) -> dict:
    return {"label": f"{name} = {value:g} mm", "operation": "edit", "expect": expect,
            "arguments": {"set": [{"path": f"{OBJECT[assembly]}.{name}", "value": mm(value)}]}}


def task_actions(declaration: dict) -> list:
    assembly, kind, request = declaration["assembly"], declaration["kind"], declaration["request"]
    if kind == "construction":
        return construction_actions(assembly, request["add"])
    if kind in ("local-edit", "dependent-change"):
        return [edit(assembly, request["set"], request["preferred_mm"], "accepted")]
    if kind == "recovery":
        return [edit(assembly, request["set"], request["preferred_mm"], "refused"),
                edit(assembly, request["set"], request["fallback_mm"], "accepted")]
    if kind == "replacement":
        role, new = request["replace"], request["with"]
        values = [{"param": k, "value": mm(v)} for k, v in request.get("values", {}).items()]
        return [{"label": f"replace {role} by {new}", "operation": "replace", "expect": "accepted",
                 "arguments": {"assembly": OBJECT[assembly], "part": role, "component": CLASS[new],
                               "name": f"{role}_{new.split('-')[-1]}", "set": values}}]
    raise ValueError(kind)


def act(ui, step: dict, request_id: str | None = None) -> dict:
    before = ui.accepted()
    started = time.monotonic()
    result = ui.call(step["operation"], {"request_id": request_id or f"ref-{time.monotonic_ns()}",
                                         "expected_revision": before, **step["arguments"]})
    elapsed = round(time.monotonic() - started, 3)
    after = ui.accepted()
    accepted = "error" not in result and after != before
    error = result.get("error") or {}
    codes = sorted({d.get("code") for d in (error.get("diagnostics") or result.get("diagnostics") or []) if isinstance(d, dict)}
                   - {None})
    outcome = "accepted" if accepted else "refused"
    return {"label": step["label"], "operation": step["operation"], "arguments": step["arguments"], "expect": step["expect"],
            "outcome": outcome, "as_expected": outcome == step["expect"] and (accepted or after == before),
            "error": error.get("code"), "diagnostic_codes": codes, "elapsed_s": elapsed,
            "revision_before": before, "revision_after": after}
