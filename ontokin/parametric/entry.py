"""The targets of the gated hooks in ``ontokin/syntax02.py`` and ``ontokin/construction.py``.

ENTRY-BOUNDARY.md fixes them: ``declared_profile`` reads a 0.2 header, ``CALLS`` and ``builtin``
add the constructors inside a unit that names ``parametric-0.1``, and ``materialize`` turns each
object's evaluated recipe into its checked mesh at the end of object resolution, charged to the
compiler's ordinary work budget.
"""
from __future__ import annotations

from ..validator import fail
from . import MAX_TRIANGLES_PER_SCENE, PROFILE, ParametricError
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


def materialize(compiler) -> None:
    """Tessellate and check every parametric geometry of the scene, in canonical path order."""
    from .backend import tessellate
    from .validity import check_validity
    compiler.parametric_meshes = {}
    compiler.parametric_checks = {}
    total = 0
    for path in sorted(compiler.model.objects):
        recipe = compiler.model.objects[path].geometry
        if not isinstance(recipe, dict) or recipe.get("kind") != "parametric":
            continue
        location = _span(recipe)
        try:
            mesh = tessellate(recipe, charge=lambda amount: compiler.budget.tick(location, amount=amount))
            total += mesh.triangle_count
            if total > MAX_TRIANGLES_PER_SCENE:
                fail("OKL-E-RESOURCE", f"The scene's parametric meshes pass {MAX_TRIANGLES_PER_SCENE} triangles.",
                     location, details={"triangles": total, "limit": MAX_TRIANGLES_PER_SCENE})
            compiler.parametric_checks[path] = check_validity(mesh)
            compiler.budget.tick(location, amount=mesh.vertex_count)
        except ParametricError as error:
            fail(error.code, error.message, location, details=dict(error.details, object=path))
        compiler.parametric_meshes[path] = mesh
