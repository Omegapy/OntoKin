"""Quantities as the entry writes them: a ``(value, "unit")`` pair.

The value is a number or a tuple of numbers (a vector). The table below names the units that the
keyed-rack entry uses, the dimension of each and its factor to the base unit of that dimension
(metre, kilogram, second, radian), so that the build can hand the definitions plain floats. An
unknown unit is an error; this is a table for one assembly, not a general system of quantities.

Pure Python: it imports no Blender module and runs with any CPython 3.11 or later.
"""
import math
from numbers import Real

UNITS = {
    "m": ("length", 1.0),
    "kg": ("mass", 1.0),
    "s": ("time", 1.0),
    "rad": ("angle", 1.0),
    "deg": ("angle", math.pi / 180.0),
    "m/s": ("velocity", 1.0),
    "m/s^2": ("acceleration", 1.0),
}


class EntryError(ValueError):
    """The entry gives something other than a quantity of this table where one is needed."""


def _is_number(value):
    return isinstance(value, Real) and not isinstance(value, bool) and math.isfinite(value)


def split(quantity, where):
    """The value and the unit of a ``(value, unit)`` pair; ``where`` names it in messages."""
    if not (isinstance(quantity, (tuple, list)) and len(quantity) == 2
            and isinstance(quantity[1], str)):
        raise EntryError(f"{where} must be a (value, unit) pair, not {quantity!r}")
    value, unit = quantity
    numbers = value if isinstance(value, (tuple, list)) else (value,)
    if not numbers or not all(_is_number(number) for number in numbers):
        raise EntryError(f"{where} must have a finite number or vector as its value, not {value!r}")
    return value, unit


def dimension(unit, where):
    """The dimension of a unit of the table."""
    try:
        return UNITS[unit][0]
    except KeyError:
        raise EntryError(f"{where} is given in {unit!r}, a unit that this route does not know") from None


def magnitude(quantity, expected, where):
    """The quantity in the base unit of its dimension: a float, or a tuple of floats for a vector.

    The dimension must be ``expected``; the build uses this to convert, after the unit check.
    """
    value, unit = split(quantity, where)
    found = dimension(unit, where)
    if found != expected:
        raise EntryError(f"{where} must be a {expected}, but {unit!r} is a unit of {found}")
    factor = UNITS[unit][1]
    if isinstance(value, (tuple, list)):
        return tuple(float(number) * factor for number in value)
    return float(value) * factor
