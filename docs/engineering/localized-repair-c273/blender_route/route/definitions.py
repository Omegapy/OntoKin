"""The reusable definitions of the keyed-rack assembly: a rack, a finger and a blade.

Each definition builds Blender objects from parameters in base units (metres, radians) and in
Blender's own axes, Z up. A rack is a box standing along Z with one finger at each of its mounts.
A finger is a sphere that follows its rack at the mount's offset; it has a pivot site, holds a
blade and owns the hinge "flex", which turns the blade about the pivot. A blade is a box that
extends along +X from its base site, and the hinge keeps that site on the finger's pivot. Every
mesh is centred on its object's origin and is made from explicit vertex and face lists in a
fixed order, so that a rebuild exports the same bytes.

Each object's record goes into its custom property "assembly", which the glTF exporter writes into
the node's extras: the key, the definition, the parameters with their units, the primitive, the
appearance, the authored sites and, on a rack, its placement, on a finger, the follow and the
hinge. Vectors in the records are in Blender's axes, as authored. The definitions hold no
occurrence parameter; the entry gives those.
"""
import math

import bpy
from mathutils import Quaternion, Vector

RECORD = "assembly"
IDENTITY_WXYZ = (1.0, 0.0, 0.0, 0.0)


def length_quantity(value):
    return {"value": value, "unit": "m"}


def vector_quantity(value):
    return {"value": list(value), "unit": "m"}


def box_lists(size):
    """A box centred on the origin with its edges ``size`` along X, Y and Z, faces wound outward."""
    hx, hy, hz = (edge / 2.0 for edge in size)
    vertices = [(-hx, -hy, -hz), (hx, -hy, -hz), (hx, hy, -hz), (-hx, hy, -hz),
                (-hx, -hy, hz), (hx, -hy, hz), (hx, hy, hz), (-hx, hy, hz)]
    faces = [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
    return vertices, faces


def sphere_lists(radius, segments=32, rings=16):
    """A UV sphere centred on the origin with its poles on Z, faces wound outward.

    Vertices in order: the top pole, the rings from top to bottom, the bottom pole.
    """
    vertices = [(0.0, 0.0, radius)]
    for ring in range(1, rings):
        polar = math.pi * ring / rings
        for segment in range(segments):
            azimuth = 2.0 * math.pi * segment / segments
            vertices.append((radius * math.sin(polar) * math.cos(azimuth),
                             radius * math.sin(polar) * math.sin(azimuth),
                             radius * math.cos(polar)))
    vertices.append((0.0, 0.0, -radius))
    bottom = len(vertices) - 1

    def first_of(ring):
        return 1 + (ring - 1) * segments

    faces = [(0, first_of(1) + s, first_of(1) + (s + 1) % segments) for s in range(segments)]
    for ring in range(1, rings - 1):
        upper, lower = first_of(ring), first_of(ring + 1)
        faces += [(upper + s, lower + s, lower + (s + 1) % segments, upper + (s + 1) % segments)
                  for s in range(segments)]
    last = first_of(rings - 1)
    faces += [(last + s, bottom, last + (s + 1) % segments) for s in range(segments)]
    return vertices, faces


def material(rgba):
    """The material of one appearance, shared by every object that has it."""
    name = "appearance " + " ".join(repr(component) for component in rgba)
    found = bpy.data.materials.get(name)
    if found is not None:
        return found
    created = bpy.data.materials.new(name)
    created.use_nodes = True
    created.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = rgba
    return created


def part(scene, name, lists, rgba, parent, smooth):
    """One object with its own mesh and its appearance, linked to the scene under ``parent``."""
    vertices, faces = lists
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces, shade_flat=not smooth)
    if mesh.validate():
        raise RuntimeError(f"Blender had to correct the mesh of {name}")
    mesh.materials.append(material(rgba))
    obj = bpy.data.objects.new(name, mesh)
    if obj.name != name or mesh.name != name:
        raise RuntimeError(f"Blender renamed {name}")
    scene.collection.objects.link(obj)
    obj.parent = parent
    return obj


class Rack:
    """A box standing along Z, placed in the world, with one finger at each of its mounts."""

    definition = "rack"
    appearance = (0.45, 0.45, 0.5, 1.0)

    def __init__(self, scene, scene_key, name, *, location, size, finger_length, mounts, fingers):
        strays = [mount for mount in fingers if mount not in mounts]
        if strays:
            raise ValueError(f"{name} has no mount for the fingers {strays}")
        self.key = [*scene_key, name]
        self.path = name
        self.obj = part(scene, self.path, box_lists(size), self.appearance, None, smooth=False)
        self.obj.location = location
        self.obj[RECORD] = {
            "key": self.key,
            "definition": self.definition,
            "parameters": {
                "finger_length": length_quantity(finger_length),
                "mounts": {mount: vector_quantity(offset) for mount, offset in mounts.items()},
            },
            "primitive": {"kind": "box", "size_m": list(size)},
            "placement": {"frame": "world", "position_m": list(location),
                          "rotation_wxyz": list(IDENTITY_WXYZ)},
            "appearance_rgba": list(self.appearance),
            "sites": [],
        }
        self.fingers = {}
        for mount, offset in mounts.items():
            own = fingers.get(mount, {})
            self.fingers[mount] = Finger(scene, self, mount, offset=offset,
                                         length=own.get("length", finger_length),
                                         tint=own.get("tint", Finger.tint))


class Finger:
    """A sphere that follows its rack at a mount and turns its blade about its pivot."""

    definition = "finger"
    radius = 0.06
    tint = (0.2, 0.6, 0.9, 1.0)
    pivot = (0.0, 0.0, 0.0)            # the pivot site, in the finger's frame
    hinge_axis = (0.0, -1.0, 0.0)      # in the pivot's frame: a positive angle turns +X towards +Z
    hinge_limits_deg = (-45.0, 45.0)
    hinge_initial_deg = 0.0

    def __init__(self, scene, rack, mount, *, offset, length, tint):
        self.key = [*rack.key, "fingers", mount]
        self.path = f'{rack.path}.fingers["{mount}"]'
        self.obj = part(scene, self.path, sphere_lists(self.radius), tint, rack.obj, smooth=True)
        self.obj.location = offset
        self.blade = Blade(scene, self, length=length, tint=tint)
        pivot_key = [*self.key, "pivot"]
        self.hinge_key = [*self.key, "flex"]
        self.obj[RECORD] = {
            "key": self.key,
            "definition": self.definition,
            "parameters": {"length": length_quantity(length), "tint": list(tint),
                           "mount_offset": vector_quantity(offset)},
            "primitive": {"kind": "sphere", "radius_m": self.radius},
            "appearance_rgba": list(tint),
            "sites": [{"key": pivot_key, "position_m": list(self.pivot),
                       "rotation_wxyz": list(IDENTITY_WXYZ)}],
            "follow": {"key": [*self.key, "mounting"], "parent": rack.key, "offset_m": list(offset),
                       "offset_rotation_wxyz": list(IDENTITY_WXYZ)},
            "hinge": {"key": self.hinge_key, "parent_site": pivot_key,
                      "child_site": self.blade.base_key, "axis": list(self.hinge_axis),
                      "limits": {"value": list(self.hinge_limits_deg), "unit": "deg"},
                      "initial": {"value": self.hinge_initial_deg, "unit": "deg"}},
        }
        self.angle = math.radians(self.hinge_initial_deg)
        self.pose(self.angle)

    def pose(self, angle):
        """Turn the blade by ``angle`` radians from rest about the hinge axis through the pivot."""
        low, high = (math.radians(limit) for limit in self.hinge_limits_deg)
        if not low <= angle <= high:
            raise ValueError(f"the hinge of {self.path} cannot reach {angle!r} rad")
        turn = Quaternion(self.hinge_axis, angle)
        self.blade.obj.rotation_quaternion = turn
        self.blade.obj.location = Vector(self.pivot) - turn @ Vector(self.blade.base)
        self.angle = angle

    def key_pose(self, frame):
        """Key the blade's current pose at ``frame``."""
        self.blade.obj.keyframe_insert("location", frame=frame)
        self.blade.obj.keyframe_insert("rotation_quaternion", frame=frame)


class Blade:
    """A box along +X of its finger from its base site; the finger's hinge places it."""

    definition = "blade"
    section = 0.08

    def __init__(self, scene, finger, *, length, tint):
        self.key = [*finger.key, "blade"]
        self.path = f"{finger.path}.blade"
        self.base = (-length / 2.0, 0.0, 0.0)   # the base site, in the blade's frame
        self.base_key = [*self.key, "base"]
        size = (length, self.section, self.section)
        self.obj = part(scene, self.path, box_lists(size), tint, finger.obj, smooth=False)
        self.obj.rotation_mode = "QUATERNION"
        self.obj[RECORD] = {
            "key": self.key,
            "definition": self.definition,
            "parameters": {"length": length_quantity(length), "tint": list(tint)},
            "primitive": {"kind": "box", "size_m": list(size)},
            "appearance_rgba": list(tint),
            "sites": [{"key": self.base_key, "position_m": list(self.base),
                       "rotation_wxyz": list(IDENTITY_WXYZ)}],
        }
