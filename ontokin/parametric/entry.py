"""The targets of the gated hooks in ``ontokin/syntax02.py`` and ``ontokin/construction.py``.

ENTRY-BOUNDARY.md fixes them: ``declared_profile`` reads a 0.2 header, ``CALLS`` and ``builtin``
add the constructors inside a unit that names ``parametric-0.1``, and ``materialize`` turns each
object's evaluated recipe into its checked mesh at the end of object resolution, charged to the
compiler's ordinary work budget.
"""
from __future__ import annotations

import json

from ..validator import fail
from . import (BYTES_PER_TRIANGLE, BYTES_PER_VERTEX, MAX_TESSELLATION_MEMORY_BYTES, MAX_TESSELLATION_UNITS,
               MAX_TRIANGLES_PER_SCENE, POLL_UNITS, PROFILE, ParametricError)
from .recipe import CALLS, build

__all__ = ["CALLS", "PROFILE", "builtin", "declared_profile", "materialize"]

HEADER_TOKENS = 24


def declared_profile(tokens):
    """The profile string that a unit's header names, or None."""
    for i in range(min(len(tokens) - 1, HEADER_TOKENS)):
        if tokens[i].kind == "profile" and tokens[i + 1].kind == "STRING":
            return tokens[i + 1].value
    return None


def builtin(compiler, name, args, node, ctx):
    return build(compiler, name, args, node, ctx)


def _span(recipe):
    from ..syntax import Node
    where = recipe["location"]
    return Node("span", where["start"], where["end"], source_id=where["source_id"])


def recipe_key(recipe) -> str:
    """The recipe without its source locations: equal keys denote the same local mesh (C277, TASK-044)."""
    def strip(value):
        if isinstance(value, dict):
            return {k: strip(v) for k, v in value.items() if k != "location"}
        if isinstance(value, (list, tuple)):
            return [strip(v) for v in value]
        return value
    return json.dumps(strip(recipe), sort_keys=True, separators=(",", ":"), default=repr)


class TessellationBudget:
    """The request's tessellation budget (SPECIFICATION section 5): work, triangles and memory.

    It is separate from the ordinary operation ceiling. Every POLL_UNITS units it polls the
    request's deadline and cancellation through the compiler's budget, without a debit.
    """

    def __init__(self, compiler):
        self.compiler = compiler
        self.units = 0
        self.triangles = 0
        self.memory = 0
        self._since_poll = 0

    def _limit(self, name, limit, value, location):
        fail("OKL-E-RESOURCE", f"Tessellation exceeded its {name} limit.", location,
             details={"budget": name, "limit": limit, "consumed": value})

    def charge(self, location, amount: int) -> None:
        self.units += amount
        if self.units > MAX_TESSELLATION_UNITS:
            self._limit("tessellation_units", MAX_TESSELLATION_UNITS, self.units, location)
        self._since_poll += amount
        if self._since_poll >= POLL_UNITS:
            self._since_poll = 0
            self.compiler.budget.tick(location, amount=0)

    def hold(self, location, mesh) -> None:
        self.memory += BYTES_PER_VERTEX * mesh.vertex_count + BYTES_PER_TRIANGLE * mesh.triangle_count
        if self.memory > MAX_TESSELLATION_MEMORY_BYTES:
            self._limit("tessellation_memory_bytes", MAX_TESSELLATION_MEMORY_BYTES, self.memory, location)

    def deliver(self, location, mesh) -> None:
        self.triangles += mesh.triangle_count
        if self.triangles > MAX_TRIANGLES_PER_SCENE:
            self._limit("triangles", MAX_TRIANGLES_PER_SCENE, self.triangles, location)


class _Memo:
    """Meshes of recipes already tessellated in this process (SPECIFICATION section 5, C279).

    The key is the recipe without its source locations. An entry holds the mesh, its validity result and
    the exact sequence of tessellation charges that producing it made, so that a reuse charges the budget
    in the same steps. At most MAX_ENTRIES recipes and MAX_TRIANGLES triangles are kept, least recently
    used first out; nothing leaves the process and a failed tessellation is never kept.
    """
    MAX_ENTRIES = 64
    MAX_TRIANGLES = 2_000_000

    def __init__(self):
        import threading
        from collections import OrderedDict
        self._entries = OrderedDict()
        self._triangles = 0
        self._lock = threading.Lock()

    def get(self, key):
        with self._lock:
            entry = self._entries.get(key)
            if entry is not None:
                self._entries.move_to_end(key)
            return entry

    def put(self, key, mesh, check, charges):
        with self._lock:
            if key in self._entries or mesh.triangle_count > self.MAX_TRIANGLES:
                return
            self._entries[key] = (mesh, check, tuple(charges))
            self._triangles += mesh.triangle_count
            while len(self._entries) > self.MAX_ENTRIES or self._triangles > self.MAX_TRIANGLES:
                _, (old, _, _) = self._entries.popitem(last=False)
                self._triangles -= old.triangle_count

    def clear(self):
        with self._lock:
            self._entries.clear()
            self._triangles = 0


MEMO = _Memo()


def materialize(compiler) -> None:
    """Tessellate and check every parametric geometry of the scene, in canonical path order.

    Materializing an object charges one operation to the ordinary budget; tessellation and the
    validity check are charged to the request's tessellation budget (SPECIFICATION section 5). A
    recipe that an earlier object of the scene already has is not tessellated again: its local mesh
    and validity result are reused for one unit (TASK-044). Every instance's delivered triangles
    count toward the scene's triangle limit.
    """
    from .backend import tessellate
    from .validity import check_validity
    compiler.parametric_meshes = {}
    compiler.parametric_checks = {}
    compiler.parametric_reused = 0
    budget = compiler.tessellation_budget = TessellationBudget(compiler)
    done = {}
    for path in sorted(compiler.model.objects):
        recipe = compiler.model.objects[path].geometry
        if not isinstance(recipe, dict) or recipe.get("kind") != "parametric":
            continue
        location = _span(recipe)
        compiler.budget.tick(location, amount=1)
        key = recipe_key(recipe)
        try:
            kept = None
            if key in done:
                mesh, check = done[key]
                budget.charge(location, 1)
                compiler.parametric_reused += 1
            else:
                kept = MEMO.get(key)
                if kept is not None:
                    # Charged exactly as a fresh tessellation: the same steps, the same polling.
                    mesh, _, charges = kept
                    for amount in charges:
                        budget.charge(location, amount)
                else:
                    charges = []

                    def charge(amount, charges=charges):
                        charges.append(amount)
                        budget.charge(location, amount)
                    mesh = tessellate(recipe, charge=charge)
                check = None
            budget.deliver(location, mesh)
            if check is None:
                budget.hold(location, mesh)
                check = kept[1] if kept is not None else check_validity(mesh)
                budget.charge(location, mesh.vertex_count)
                done[key] = (mesh, check)
                if kept is None:
                    MEMO.put(key, mesh, check, charges)
            compiler.parametric_checks[path] = check
        except ParametricError as error:
            fail(error.code, error.message, location, details=dict(error.details, object=path))
        compiler.parametric_meshes[path] = mesh
