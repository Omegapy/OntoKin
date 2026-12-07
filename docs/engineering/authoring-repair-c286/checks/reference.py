"""C286 TASK-014: the OntoKin route's scripted reference through ``ontokin.author/0.3`` (REQ-012).

A scripted client, which is no model, solves a development case from its declaration alone (its assembly, kind and
request), through the tools of 0.3's default listing only. It first reads the design (``design``); a construction
or a replacement then reads the component view (``components``) and takes each component and the parameters it sets
from it; the change is one request: one ``instantiate`` with ``parts`` for a construction, one ``edit`` for a local
or dependent change (its path taken from the design view), one ``replace``, or, for a recovery, the preferred value
(which must be refused) and then the fallback. No ``discover``, ``state`` or ``preview`` call is made.

The roles, their classes, fixed values and bindings are C284's (``assemblies/geometry.py``, and the class names of
``routes/ontokin/reference.py``), imported read-only. No case identifier occurs here.
"""
from __future__ import annotations

import json

import geometry as G  # C284's assembly specification, read only
import reference as C284  # C284's OntoKin reference: OBJECT, CLASS and mm, read only

READS = ("card", "help", "design", "components", "inspect", "preview")
CHANGES = ("edit", "instantiate", "replace")


class Steps:
    """The steps of one case over a client whose ``call(tool, arguments)`` returns (text, is_error)."""

    def __init__(self, client, declaration: dict):
        self.c, self.d = client, declaration
        self.assembly = declaration["assembly"]
        self.obj = C284.OBJECT[self.assembly]
        self.ids = 0
        self.design = self.read("design", {})
        self.revision = self.design["accepted_revision"]
        self.answers: list[dict] = []

    def read(self, tool: str, arguments: dict) -> dict:
        text, error = self.c.call(tool, arguments)
        answer = json.loads(text)
        if error or "error" in answer:
            raise RuntimeError(f"{tool} answered an error: {text[:300]}")
        return answer

    def change(self, tool: str, arguments: dict) -> dict:
        self.ids += 1
        text, _ = self.c.call(tool, {"request_id": f"ref-{self.ids}", "expected_revision": self.revision, **arguments})
        answer = json.loads(text)
        self.revision = answer.get("accepted_revision") or self.revision
        self.answers.append({"tool": tool, "answer": answer, "bytes": len(text.encode("utf-8"))})
        return answer

    def components(self) -> dict:
        return {c["name"]: c for c in self.read("components", {})["components"]}

    def part(self, role: str, components: dict, offset=(0, 0, 0), name: str | None = None) -> dict:
        """A part of the role, its component and parameters taken from the component view."""
        cls, fixed = G.ROLES[self.assembly][role]
        component = C284.CLASS[cls]
        if component not in components:
            raise RuntimeError(f"the component view does not list {component}")
        params = {p["name"] for p in components[component]["params"]}
        values = [{"param": p, "value": f"{self.obj}.{a}"} for p, a in G.BINDINGS[self.assembly][cls]]
        values += [{"param": k, "value": f"{v:g}"} for k, v in fixed.items()]
        missing = [v["param"] for v in values if v["param"] not in params]
        if missing:
            raise RuntimeError(f"{component} lists no parameter {missing}")
        return {"component": component, "name": name or role, "offset": list(offset), "set": values}

    def value_path(self, name: str) -> str:
        values = {v["name"]: v for o in self.design["objects"] for v in o["values"]}
        return values[name]["path"]

    def edit(self, name: str, value_mm: float) -> dict:
        return self.change("edit", {"set": [{"path": self.value_path(name), "value": C284.mm(value_mm)}]})

    def run(self) -> list[dict]:
        """The case's changes; each entry gives the expected and the observed outcome."""
        kind, request = self.d["kind"], self.d["request"]
        out = []
        if kind == "construction":
            components = self.components()
            answer = self.change("instantiate", {"assembly": self.obj,
                                                 "parts": [self.part(r, components) for r in request["add"]]})
            out.append(("accepted", answer))
        elif kind in ("local-edit", "dependent-change"):
            out.append(("accepted", self.edit(request["set"], request["preferred_mm"])))
        elif kind == "recovery":
            out.append(("refused", self.edit(request["set"], request["preferred_mm"])))
            out.append(("accepted", self.edit(request["set"], request["fallback_mm"])))
        elif kind == "replacement":
            components = self.components()
            role, new = request["replace"], request["with"]
            component = C284.CLASS[new]
            if component not in components:
                raise RuntimeError(f"the component view does not list {component}")
            values = [{"param": k, "value": C284.mm(v)} for k, v in request.get("values", {}).items()]
            out.append(("accepted", self.change("replace", {"assembly": self.obj, "part": role, "component": component,
                                                            "name": f"{role}_{new.split('-')[-1]}", "set": values})))
        else:
            raise ValueError(kind)
        return [{"expected": expected, "outcome": answer.get("outcome"), "as_expected": answer.get("outcome") == expected}
                for expected, answer in out]
