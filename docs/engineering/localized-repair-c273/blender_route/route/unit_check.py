"""The route's own script-level unit check: every length in the entry is given in a length unit.

``route/build.py`` runs it on the entry's quantities before Blender builds any scene and before
anything is written. It walks the lengths that the rack, finger and blade definitions take from
the entry (each rack's location, box size, finger length and mounts, and a finger's own length)
and refuses the first one whose unit is not a length unit. The build prints the refusal as one
line, the marker ``C273-REFUSAL `` followed by the refusal as JSON, and stops with status 3. The
check covers that refusal and nothing more.

Pure Python: it imports no Blender module and runs with any CPython 3.11 or later.
"""
import json

from . import quantities

CHECK = "script-level unit check"
MARKER = "C273-REFUSAL "
REFUSED_STATUS = 3


def lengths(entry):
    """Each ``(display path, quantity)`` of the entry that a definition takes as a length."""
    for name, rack in entry["RACKS"].items():
        yield f"{name}.location", rack["location"]
        yield f"{name}.size", rack["size"]
        yield f"{name}.finger_length", rack["finger_length"]
        for mount, offset in rack["mounts"].items():
            yield f'{name}.mounts["{mount}"]', offset
        for mount, finger in rack.get("fingers", {}).items():
            if "length" in finger:
                yield f'{name}.fingers["{mount}"].length', finger["length"]


def check(entry):
    """None when every length of the entry has a length unit, else the refusal of the first other."""
    for path, quantity in lengths(entry):
        value, unit = quantities.split(quantity, path)
        received = quantities.dimension(unit, path)
        if received != "length":
            return {
                "code": "incompatible-dimension",
                "parameter": path,
                "expected_dimension": "length",
                "received_dimension": received,
                "received_unit": unit,
                "check": CHECK,
                "message": (f"{path} is a length, but the entry gives {value!r} {unit}, "
                            f"a quantity of {received}; nothing was built"),
            }
    return None


def refusal_line(refusal):
    """The one line that the build prints for a refusal."""
    return MARKER + json.dumps(refusal)
