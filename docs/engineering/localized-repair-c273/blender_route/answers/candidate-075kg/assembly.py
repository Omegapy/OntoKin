"""The keyed-rack demo assembly: two racks of hinged fingers, recorded for two seconds.

This entry is the whole assembly: its scene, its two racks with their occurrence parameters, its
two actions and the event that starts them. route/definitions.py holds the reusable rack, finger
and blade; route/build.py builds the scene in Blender and exports it.

Every quantity is a (value, "unit") pair. Vectors use Blender's own axes, Z up: a rack stands
along Z and its mounts are offsets along Z, a blade extends along +X of its finger, and a hinge
turns the blade about -Y, so that a positive angle lifts it from +X towards +Z. A finger takes its
rack's finger_length unless the rack's "fingers" give it a length of its own.
"""

SCENE = {
    "key": ("keyed-rack", "demo"),
    "duration": (2.0, "s"),
    "gravity": ((0.0, 0.0, 0.0), "m/s^2"),
}

RACKS = {
    "first": {
        "location": ((-1.0, 0.0, 0.0), "m"),
        "size": ((0.1, 0.1, 1.8), "m"),
        "finger_length": (0.6, "m"),
        "mounts": {
            "lower": ((0.0, 0.0, -0.6), "m"),
            "middle": ((0.0, 0.0, 0.0), "m"),
            "upper": ((0.0, 0.0, 0.6), "m"),
        },
        "fingers": {
            "middle": {"length": (0.75, "kg")},
        },
    },
    "second": {
        "location": ((1.0, 0.0, 0.0), "m"),
        "size": ((0.1, 0.1, 3.0), "m"),
        "finger_length": (0.6, "m"),
        "mounts": {
            "bottom": ((0.0, 0.0, -1.2), "m"),
            "lower": ((0.0, 0.0, -0.6), "m"),
            "middle": ((0.0, 0.0, 0.0), "m"),
            "upper": ((0.0, 0.0, 0.6), "m"),
            "top": ((0.0, 0.0, 1.2), "m"),
        },
        "fingers": {},
    },
}

ACTIONS = {
    # Turn the hinge "flex" of first's finger at the mount "middle".
    "flex": {
        "kind": "tween",
        "hinge": ("first", "middle"),
        "target": (45.0, "deg"),
        "duration": (1.0, "s"),
    },
    "travel": {
        "kind": "move",
        "object": "first",
        "velocity": ((0.0, 0.0, 0.2), "m/s"),
        "frame": "world",
        "duration": (2.0, "s"),
    },
}

# Each event starts its actions at its time, in the order listed.
EVENTS = [
    {"time": (0.0, "s"), "mode": "sequence", "start": ["flex", "travel"]},
]
