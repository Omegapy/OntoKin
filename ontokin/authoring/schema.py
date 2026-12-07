"""Validation of tool arguments against the registry's JSON Schema subset (standard library only).

Supported keywords: type (object, array, string, integer, number, boolean, or a list of them, whose
value's own type selects the keywords that apply), properties, required,
additionalProperties false, items, minItems, maxItems, minLength, maxLength, pattern, enum,
minimum, maximum. The first violation is reported with the argument's path and what is expected.
"""
from __future__ import annotations

import re


class SchemaViolation(Exception):
    def __init__(self, argument: str, expected: str):
        super().__init__(f"{argument}: expected {expected}")
        self.argument, self.expected = argument, expected


_TYPES = {"object": dict, "array": list, "string": str, "boolean": bool}


def _type_ok(value, name: str) -> bool:
    if name == "integer":
        return type(value) is int
    if name == "number":  # a finite JSON number; a boolean is not one (C277, instantiate's offset)
        return type(value) in (int, float) and value == value and value not in (float("inf"), float("-inf"))
    return type(value) is _TYPES[name]


def validate(value, schema: dict, path: str = "arguments") -> None:
    kind = schema.get("type")
    if isinstance(kind, list):  # a list of types (C286): the keywords of the value's own type apply
        matched = [name for name in kind if _type_ok(value, name)]
        if not matched:
            raise SchemaViolation(path, "a value of type " + " or ".join(kind))
        kind = matched[0]
    if kind is not None and not _type_ok(value, kind):
        raise SchemaViolation(path, f"a value of type {kind}")
    if "enum" in schema and value not in schema["enum"]:
        raise SchemaViolation(path, "one of " + ", ".join(map(str, schema["enum"])))
    if kind == "object":
        properties = schema.get("properties", {})
        for name in schema.get("required", []):
            if name not in value:
                raise SchemaViolation(f"{path}.{name}", "a required argument")
        if schema.get("additionalProperties") is False:
            for name in value:
                if name not in properties:
                    raise SchemaViolation(f"{path}.{name}", "no such argument; allowed: " + (", ".join(sorted(properties)) or "none"))
        for name, sub in properties.items():
            if name in value:
                validate(value[name], sub, f"{path}.{name}")
    elif kind == "array":
        if len(value) < schema.get("minItems", 0):
            raise SchemaViolation(path, f"at least {schema['minItems']} items")
        if "maxItems" in schema and len(value) > schema["maxItems"]:
            raise SchemaViolation(path, f"at most {schema['maxItems']} items")
        for index, item in enumerate(value):
            validate(item, schema.get("items", {}), f"{path}[{index}]")
    elif kind == "string":
        if len(value) < schema.get("minLength", 0):
            raise SchemaViolation(path, f"a string of at least {schema['minLength']} characters")
        if "maxLength" in schema and len(value) > schema["maxLength"]:
            raise SchemaViolation(path, f"a string of at most {schema['maxLength']} characters")
        if "pattern" in schema and re.fullmatch(schema["pattern"].strip("^$"), value) is None:
            raise SchemaViolation(path, f"a string matching {schema['pattern']}")
    elif kind in ("integer", "number"):
        noun = "an integer" if kind == "integer" else "a number"
        if "minimum" in schema and value < schema["minimum"]:
            raise SchemaViolation(path, f"{noun} of at least {schema['minimum']}")
        if "maximum" in schema and value > schema["maximum"]:
            raise SchemaViolation(path, f"{noun} of at most {schema['maximum']}")
