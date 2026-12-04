"""Blender-side render script of the concise interface's preview (run by the pinned Blender only).

Usage (by ontokin.authoring.preview, never by a caller): Blender --background --factory-startup
--offline-mode --disable-autoexec --python-exit-code 1 --python blender_studio.py -- JOB.json

The job file names the GLB, the output directory, the committed settings and, when the project
already has one, the camera setup to reuse. The script builds a procedural studio (ground plane,
three area lights, a grey world), imports the GLB with the importer's options that keep the
delivered data (no vertex merge), checks the imported meshes against the GLB's own accessors
under the declared coordinate conversion, inspects the imported normals, renders four fixed
orthographic views with a stamped label, and composes them into a 2 by 2 contact sheet. A job that names
a comparable pair (C282) imports each of its two GLBs into a fresh scene with the same checks, frames the
union of their bounds by the same rule and renders one sheet of each under that one camera. It applies
no modifier, no merge, no normal recalculation and no other mesh edit to an imported object. It
writes only into the job's output directory, under temporary names until it has finished.

Blender's bundled Python and bpy only; nothing of OntoKin is imported here.
"""
from __future__ import annotations

import json
import math
import os
import struct
import sys
import time

import bpy  # noqa: provided by Blender
from mathutils import Vector


def job_from_argv():
    path = sys.argv[sys.argv.index("--") + 1]
    with open(path, encoding="utf-8") as stream:
        return json.load(stream)


# -- the GLB's own data (for the import check) ------------------------------------------------------
COMPONENTS = {5126: ("f", 4), 5123: ("H", 2), 5125: ("I", 4), 5121: ("B", 1)}
WIDTH = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4}


def read_glb(path):
    with open(path, "rb") as stream:
        data = stream.read()
    magic, _version, _length = struct.unpack_from("<III", data, 0)
    if magic != 0x46546C67:
        raise ValueError("not a GLB")
    offset, doc, binary = 12, None, b""
    while offset < len(data):
        size, kind = struct.unpack_from("<II", data, offset)
        chunk = data[offset + 8: offset + 8 + size]
        if kind == 0x4E4F534A:
            doc = json.loads(chunk)
        elif kind == 0x004E4942:
            binary = chunk
        offset += 8 + size
    return doc, binary


def accessor(doc, binary, index):
    acc = doc["accessors"][index]
    view = doc["bufferViews"][acc["bufferView"]]
    fmt, size = COMPONENTS[acc["componentType"]]
    width = WIDTH[acc["type"]]
    stride = view.get("byteStride") or size * width
    start = view.get("byteOffset", 0) + acc.get("byteOffset", 0)
    return [struct.unpack_from("<" + fmt * width, binary, start + i * stride) for i in range(acc["count"])]


def glb_meshes(doc, binary):
    """Per glTF mesh: the converted positions and normals of all its primitives (Y-up to Z-up)."""
    meshes = {}
    for index, mesh in enumerate(doc.get("meshes", [])):
        positions, normals = [], []
        for primitive in mesh["primitives"]:
            attributes = primitive["attributes"]
            positions += [(x, -z, y) for x, y, z in accessor(doc, binary, attributes["POSITION"])]
            if "NORMAL" in attributes:
                normals += [(x, -z, y) for x, y, z in accessor(doc, binary, attributes["NORMAL"])]
        meshes[index] = {"name": mesh.get("name"), "positions": positions, "normals": normals}
    return meshes


def glb_triangles(doc, binary, mesh_index):
    """The GLB mesh's triangles in primitive order: each as three converted positions and normals."""
    triangles = []
    for primitive in doc["meshes"][mesh_index]["primitives"]:
        attributes = primitive["attributes"]
        positions = [(x, -z, y) for x, y, z in accessor(doc, binary, attributes["POSITION"])]
        normals = ([(x, -z, y) for x, y, z in accessor(doc, binary, attributes["NORMAL"])]
                   if "NORMAL" in attributes else None)
        indices = ([i[0] for i in accessor(doc, binary, primitive["indices"])] if "indices" in primitive
                   else list(range(len(positions))))
        for t in range(0, len(indices) - 2, 3):
            corners = indices[t:t + 3]
            triangles.append(([positions[i] for i in corners], [normals[i] for i in corners] if normals else None))
    return triangles


def corner_correspondence(data, triangles, tolerance):
    """True when polygon k of the imported mesh is GLB triangle k with its corners in the same order."""
    if len(data.polygons) != len(triangles):
        return False
    for polygon, (positions, _) in zip(data.polygons, triangles):
        loops = list(polygon.loop_indices)
        if len(loops) != 3:
            return False
        for loop, want in zip(loops, positions):
            got = data.vertices[data.loops[loop].vertex_index].co
            if max(abs(a - b) for a, b in zip(got, want)) > tolerance:
                return False
    return True


def import_check(doc, binary, tolerance, normal_check=None):
    """Compare every imported mesh object's vertices with the GLB mesh of its node; compare its normals.

    The importer names each object after its glTF node; the node names its mesh. Positions are
    compared as sorted lists (the importer may reorder vertices but must not add, drop or move
    them beyond the declared tolerance). Normals are compared by face and corner correspondence
    (C277, REQ-018): polygon k with its corners in order is GLB triangle k, and each imported corner
    normal is compared with the GLB's NORMAL of that corner. Where the importer did not keep that
    order, the weaker comparison against the GLB normals at the same position is reported instead,
    and the report says so. For ``ontokin.parametric-glb/0.1`` a largest angle above the settings'
    tolerance fails the check; for other contracts the angle is reported only.
    """
    expected = glb_meshes(doc, binary)
    nodes = {node.get("name"): node for node in doc.get("nodes", []) if "mesh" in node}
    contract = (doc.get("extras") or {}).get("ontokin", {}).get("contract")
    rule = normal_check or {}
    enforced = contract in rule.get("enforced_for", [])
    limit = rule.get("tolerance_deg")
    meshes, worst, failures, normal_worst, corners = [], 0.0, [], 0.0, 0
    methods = set()
    for obj in bpy.data.objects:
        if obj.type != "MESH" or obj.name.startswith("studio-"):
            continue
        node = nodes.get(obj.name) or nodes.get(obj.name.rsplit(".", 1)[0])
        if node is None:
            failures.append(f"{obj.name}: no GLB node of this name")
            continue
        reference = expected[node["mesh"]]
        data = obj.data
        got = sorted(tuple(v.co) for v in data.vertices)
        want = sorted(reference["positions"])
        if len(got) != len(want):
            failures.append(f"{obj.name}: {len(got)} vertices imported, {len(want)} in the GLB")
            continue
        difference = max((abs(a - b) for g, w in zip(got, want) for a, b in zip(g, w)), default=0.0)
        if difference > tolerance:
            # The sorted comparison failed; report the largest distance from an imported vertex to
            # the nearest GLB vertex, which names the size of the actual displacement.
            difference = max(min(max(abs(a - b) for a, b in zip(g, w)) for w in want) for g in got)
            failures.append(f"{obj.name}: an imported vertex lies {difference:.3e} m from every GLB vertex")
        worst = max(worst, difference)
        object_worst = 0.0
        if reference["normals"]:
            normals = data.corner_normals if hasattr(data, "corner_normals") else None
            triangles = glb_triangles(doc, binary, node["mesh"])
            if corner_correspondence(data, triangles, tolerance):
                methods.add("correspondence")
                for polygon, (_, tri_normals) in zip(data.polygons, triangles):
                    for loop, want_normal in zip(polygon.loop_indices, tri_normals):
                        n = Vector(normals[loop].vector) if normals is not None else Vector(data.loops[loop].normal)
                        object_worst = max(object_worst, n.angle(Vector(want_normal), math.pi))
                        corners += 1
            else:
                methods.add("position")
                lookup = {}
                for position, normal in zip(reference["positions"], reference["normals"]):
                    lookup.setdefault(tuple(round(c, 6) for c in position), []).append(normal)
                for loop in data.loops:
                    options = lookup.get(tuple(round(c, 6) for c in data.vertices[loop.vertex_index].co))
                    if not options:
                        continue
                    n = Vector(normals[loop.index].vector) if normals is not None else Vector(loop.normal)
                    object_worst = max(object_worst, min(n.angle(Vector(o), math.pi) for o in options))
                    corners += 1
        normal_worst = max(normal_worst, object_worst)
        if enforced and limit is not None and math.degrees(object_worst) > limit:
            failures.append(f"{obj.name}: an imported corner normal differs by {math.degrees(object_worst):.6f} degrees "
                            f"from the GLB's (tolerance {limit})")
        meshes.append({"object": obj.name, "vertices": len(got), "max_coordinate_difference_m": difference,
                       "max_normal_angle_deg": round(math.degrees(object_worst), 6)})
    method = ("face and corner correspondence: each imported corner normal against the GLB NORMAL of the same "
              "triangle corner" if methods == {"correspondence"} else
              "the nearest GLB NORMAL at the same vertex position, because the importer did not keep the triangle and "
              "corner order for every object; this weaker comparison cannot see a normal moved to another corner at "
              "one position" if methods else "no normals to compare")
    return {"tolerance_m": tolerance, "objects_checked": len(meshes), "max_coordinate_difference_m": worst,
            "failures": failures, "passed": not failures and bool(meshes),
            "normals": {"method": method, "correspondence": methods == {"correspondence"},
                        "corners_compared": corners, "max_angle_deg": round(math.degrees(normal_worst), 6),
                        "tolerance_deg": limit, "enforced": enforced, "contract": contract},
            "detail": meshes}


# -- the studio --------------------------------------------------------------------------------------
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def bounds(objects):
    low, high = Vector((math.inf,) * 3), Vector((-math.inf,) * 3)
    for obj in objects:
        for corner in obj.bound_box:
            world = obj.matrix_world @ Vector(corner)
            low = Vector(map(min, low, world))
            high = Vector(map(max, high, world))
    return low, high


def _corners(low, high):
    return [Vector((x, y, z)) for x in (low.x, high.x) for y in (low.y, high.y) for z in (low.z, high.z)]


def _view_axes(view):
    """The camera's right and up axes for a view, as render_view orients the camera."""
    rotation = (-Vector(view["direction"]).normalized()).to_track_quat("-Z", "Y")
    return rotation @ Vector((1.0, 0.0, 0.0)), rotation @ Vector((0.0, 1.0, 0.0))


def projected_extents(low, high, center, settings):
    """For each view, the full width and height of the bounding box's projection about the frame centre."""
    out = []
    for view in settings["views"]:
        right, up = _view_axes(view)
        corners = [c - Vector(center) for c in _corners(low, high)]
        out.append({"view": view["name"], "width_m": 2 * max(abs(c.dot(right)) for c in corners),
                    "height_m": 2 * max(abs(c.dot(up)) for c in corners)})
    return out


def framing_from_bounds(low, high, settings):
    """The corrected fit (C277, REQ-030): the projected bounds against both image dimensions with the margin.

    Blender's orthographic scale is the image's horizontal extent for a landscape image, so the vertical
    extent is the scale times height / width. One scale serves all four views.
    """
    center = (low + high) / 2
    extent = high - low
    radius = max(extent.length / 2, 1e-3)
    width, height = settings["view_pixels"]
    margin = settings["framing_margin"]
    extents = projected_extents(low, high, center, settings)
    scale = max(max(e["width_m"], e["height_m"] * width / height) * margin for e in extents)
    # Rounded up to the micrometre, so that the stored scale never falls short of the fit.
    return {"center": list(center), "ortho_scale": math.ceil(max(scale, 1e-3) * 1e6) / 1e6, "distance": round(radius * 4, 6),
            "ground_z": low.z, "extent_m": list(extent), "rule": settings["framing_rule"],
            "source": "bounding box of the imported meshes at frame 0"}


def fits(framing, low, high, settings) -> bool:
    """Whether an object's projected bounds fit a stored framing with the margin, above its ground plane."""
    width, height = settings["view_pixels"]
    margin = settings["framing_margin"]
    scale = framing["ortho_scale"]
    for e in projected_extents(low, high, framing["center"], settings):
        if e["width_m"] * margin > scale + 1e-9 or e["height_m"] * margin > scale * height / width + 1e-9:
            return False
    return low.z >= framing["ground_z"] - 1e-6


def frame_report(framing, low, high, settings):
    """For each view, the object's projected extent against the frame's extent (the record's evidence)."""
    width, height = settings["view_pixels"]
    scale = framing["ortho_scale"]
    return [{**e, "frame_width_m": scale, "frame_height_m": scale * height / width,
             "inside_with_margin": (e["width_m"] * settings["framing_margin"] <= scale + 1e-9 and
                                    e["height_m"] * settings["framing_margin"] <= scale * height / width + 1e-9)}
            for e in projected_extents(low, high, framing["center"], settings)]


def studio(settings, framing):
    scene = bpy.context.scene
    world = bpy.data.worlds.new("studio-world")
    if hasattr(world, 'use_nodes') and not world.use_nodes:
        world.use_nodes = True
    world.node_tree.nodes["Background"].inputs[0].default_value = settings["world_rgba"]
    world.node_tree.nodes["Background"].inputs[1].default_value = settings["world_strength"]
    scene.world = world
    size = max(framing["ortho_scale"] * 4, 1.0)
    bpy.ops.mesh.primitive_plane_add(size=size, location=(framing["center"][0], framing["center"][1], framing["ground_z"] - 0.001))
    ground = bpy.context.object
    ground.name = "studio-ground"
    material = bpy.data.materials.new("studio-ground")
    if hasattr(material, 'use_nodes') and not material.use_nodes:
        material.use_nodes = True
    bsdf = material.node_tree.nodes["Principled BSDF"]
    bsdf.inputs["Base Color"].default_value = settings["ground_rgba"]
    bsdf.inputs["Roughness"].default_value = settings["ground_roughness"]
    ground.data.materials.append(material)
    center = Vector(framing["center"])
    for light in settings["lights"]:
        direction = Vector(light["direction"]).normalized()
        data = bpy.data.lights.new(light["name"], type="AREA")
        data.energy = light["watts"] * (framing["distance"] ** 2) / 16.0
        data.size = framing["ortho_scale"] * light["size_factor"]
        obj = bpy.data.objects.new(light["name"], data)
        obj.location = center + direction * framing["distance"]
        obj.rotation_euler = (-direction).to_track_quat("-Z", "Y").to_euler()
        scene.collection.objects.link(obj)


def highlight_studio(settings, framing, imported):
    """The highlight-line studio (C279, DEC-014): a band world, no ground, no lamps, one polished surface."""
    scene = bpy.context.scene
    h = settings["highlight"]
    world = bpy.data.worlds.new("highlight-world")
    if hasattr(world, 'use_nodes') and not world.use_nodes:
        world.use_nodes = True
    nodes, links = world.node_tree.nodes, world.node_tree.links
    background = nodes["Background"]
    coords = nodes.new("ShaderNodeTexCoord")
    separate = nodes.new("ShaderNodeSeparateXYZ")
    scale = nodes.new("ShaderNodeMath")
    scale.operation = "MULTIPLY"
    scale.inputs[1].default_value = 2 * math.pi * h["bands"]
    wave = nodes.new("ShaderNodeMath")
    wave.operation = "SINE"
    step = nodes.new("ShaderNodeMath")
    step.operation = "GREATER_THAN"
    step.inputs[1].default_value = h["threshold"]
    mix = nodes.new("ShaderNodeMix")
    mix.data_type = "RGBA"
    mix.inputs[6].default_value = h["dark_rgba"]
    mix.inputs[7].default_value = h["bright_rgba"]
    links.new(coords.outputs["Generated"], separate.inputs[0])
    links.new(separate.outputs["Z"], scale.inputs[0])
    links.new(scale.outputs[0], wave.inputs[0])
    links.new(wave.outputs[0], step.inputs[0])
    links.new(step.outputs[0], mix.inputs[0])
    links.new(mix.outputs[2], background.inputs[0])
    background.inputs[1].default_value = h["strength"]
    scene.world = world
    surface = bpy.data.materials.new("highlight-surface")
    if hasattr(surface, 'use_nodes') and not surface.use_nodes:
        surface.use_nodes = True
    bsdf = surface.node_tree.nodes["Principled BSDF"]
    bsdf.inputs["Base Color"].default_value = h["surface"]["base_rgba"]
    bsdf.inputs["Metallic"].default_value = h["surface"]["metallic"]
    bsdf.inputs["Roughness"].default_value = h["surface"]["roughness"]
    for obj in imported:
        for slot in obj.material_slots:
            slot.material = surface
        if not obj.material_slots:
            obj.data.materials.append(surface)


def render_view(view, settings, framing, job, index):
    scene = bpy.context.scene
    camera_data = bpy.data.cameras.new("camera-" + view["name"])
    camera_data.type = "ORTHO"
    camera_data.ortho_scale = framing["ortho_scale"]
    camera_data.clip_end = framing["distance"] * 10
    camera = bpy.data.objects.new("camera-" + view["name"], camera_data)
    direction = Vector(view["direction"]).normalized()
    camera.location = Vector(framing["center"]) + direction * framing["distance"]
    camera.rotation_euler = (-direction).to_track_quat("-Z", "Y").to_euler()
    scene.collection.objects.link(camera)
    scene.camera = camera
    render = scene.render
    render.resolution_x, render.resolution_y = settings["view_pixels"]
    render.resolution_percentage = 100
    render.use_stamp = True
    for flag in ("use_stamp_date", "use_stamp_time", "use_stamp_render_time", "use_stamp_frame", "use_stamp_frame_range",
                 "use_stamp_memory", "use_stamp_hostname", "use_stamp_camera", "use_stamp_lens", "use_stamp_scene",
                 "use_stamp_marker", "use_stamp_filename", "use_stamp_sequencer_strip", "use_stamp_compositing_time"):
        if hasattr(render, flag):
            setattr(render, flag, False)
    render.use_stamp_note = True
    note = f"{view['label']}  rev {job['revision_label']}"
    if job.get("session_code"):
        note += f"  code {job['session_code']}"
    render.stamp_note_text = note
    render.stamp_font_size = settings["stamp_font_size"]
    target = os.path.join(job["output_dir"], f".view-{index}.partial.png")
    render.filepath = target
    bpy.ops.render.render(write_still=True)
    bpy.data.objects.remove(camera)
    return target, {"name": view["name"], "direction": list(direction), "location": list(camera.location) if False else None}


def compose(paths, settings, job):
    """A 2 by 2 sheet: front, side / rear, three-quarter. Pixels are copied, not resampled."""
    import numpy
    vw, vh = settings["view_pixels"]
    sheet = numpy.zeros((vh * 2, vw * 2, 4), dtype=numpy.float32)
    for index, path in enumerate(paths):
        image = bpy.data.images.load(path)
        pixels = numpy.array(image.pixels[:], dtype=numpy.float32).reshape(vh, vw, 4)
        row, col = divmod(index, 2)
        # Blender stores pixels bottom-up: the first row of the sheet is its bottom.
        sheet[(1 - row) * vh:(2 - row) * vh, col * vw:(col + 1) * vw] = pixels
        bpy.data.images.remove(image)
    large = bpy.data.images.new("sheet-large", vw * 2, vh * 2, alpha=True)
    large.pixels.foreach_set(sheet.ravel())
    return large


def downsample(large, settings):
    """The compact sheet: the large sheet averaged over 2 by 2 pixel blocks."""
    import numpy
    width, height = large.size
    cw, ch = settings["compact_pixels"]
    if (width, height) != (cw * 2, ch * 2):
        raise SystemExit("the compact size must be half the large size")
    pixels = numpy.array(large.pixels[:], dtype=numpy.float32).reshape(height, width, 4)
    small = pixels.reshape(ch, 2, cw, 2, 4).mean(axis=(1, 3))
    compact = bpy.data.images.new("sheet-compact", cw, ch, alpha=True)
    compact.pixels.foreach_set(small.ravel())
    return compact


def save_png(image, path, settings):
    scene = bpy.context.scene
    image.filepath_raw = path
    image.file_format = "PNG"
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGB"
    scene.render.image_settings.compression = settings["png_compression"]
    image.save_render(path, scene=scene)


def load(settings, glb, check=True):
    """A fresh scene with one GLB imported at frame 0: its meshes, its import check and its bounds."""
    reset()
    scene = bpy.context.scene
    scene.render.engine = settings["engine"]
    if settings["engine"] == "CYCLES":
        scene.cycles.device = "CPU"
        scene.cycles.samples = settings["samples"]
        scene.cycles.seed = settings["seed"]
        scene.cycles.use_denoising = settings["denoise"]
    scene.view_settings.view_transform = settings["view_transform"]
    bpy.ops.import_scene.gltf(filepath=glb, merge_vertices=False, import_shading="NORMALS")
    scene.frame_set(0)
    imported = [obj for obj in scene.objects if obj.type == "MESH"]
    result = None
    if check:
        doc, binary = read_glb(glb)
        result = import_check(doc, binary, settings["import_tolerance_m"], settings.get("normal_check"))
    low, high = bounds(imported)
    return imported, result, low, high


def sheet(settings, framing, job, role):
    """Render the four views of the loaded scene under ``framing`` and write the role's two sheets."""
    studio(settings, framing)
    paths = []
    for index, view in enumerate(settings["views"]):
        path, _ = render_view(view, settings, framing, job, index)
        paths.append(path)
    large = compose(paths, settings, job)
    save_png(large, os.path.join(job["output_dir"], f".{role}-sheet-large.partial.png"), settings)
    compact = downsample(large, settings)
    save_png(compact, os.path.join(job["output_dir"], f".{role}-sheet-compact.partial.png"), settings)
    for path in paths:
        os.remove(path)
    return [view["name"] for view in settings["views"]]


def main_pair(job, settings, started):
    """The comparable pair (C282): one camera fitted to the union of both revisions' bounds, two sheets.

    Each GLB is imported into a fresh scene and checked as a single preview's is; the union of the two
    bounding boxes at frame 0 is framed by the same rule; then the after sheet is rendered with the after
    GLB alone and the before sheet with the before GLB alone. No stored framing is read.
    """
    halves = {}
    for role in ("before", "after"):
        imported, check, low, high = load(settings, job["pair"][role]["glb"])
        halves[role] = {"import_check": check, "low": low, "high": high, "objects": len(imported)}
    low = Vector(map(min, halves["before"]["low"], halves["after"]["low"]))
    high = Vector(map(max, halves["before"]["high"], halves["after"]["high"]))
    framing = framing_from_bounds(low, high, settings)
    framing["source"] = "union of the bounding boxes of the imported meshes of both revisions at frame 0"
    record = {"blender_version": bpy.app.version_string, "engine": settings["engine"], "framing": framing,
              "framing_state": "pair", "pair": {}}
    for role in ("before", "after"):
        half = halves[role]
        record["pair"][role] = {"import_check": half["import_check"], "objects_rendered": half["objects"],
                                "frame_report": frame_report(framing, half["low"], half["high"], settings)}
    failed = [role for role in ("before", "after") if not halves[role]["import_check"]["passed"]]
    if not failed:
        for role in ("after", "before"):  # the after GLB is the scene now; the before GLB is imported again
            if role == "before":
                load(settings, job["pair"]["before"]["glb"], check=False)
            record["pair"][role]["views"] = sheet(settings, framing, {**job, "revision_label":
                                                                      job["pair"][role]["revision_label"]}, role)
    record["seconds"] = round(time.monotonic() - started, 3)
    with open(os.path.join(job["output_dir"], ".record.partial.json"), "w", encoding="utf-8") as stream:
        json.dump(record, stream, indent=1)
    if failed:
        raise SystemExit("the import check failed for " + " and ".join(failed) + ": "
                         + "; ".join(halves[failed[0]]["import_check"]["failures"][:3]))


def main():
    started = time.monotonic()
    job = job_from_argv()
    settings = job["settings"]
    if job.get("fault") == "abort":
        raise SystemExit("render aborted by the job's declared fault (executed failure case)")
    if job.get("pair"):
        main_pair(job, settings, started)
        return
    reset()
    scene = bpy.context.scene
    scene.render.engine = settings["engine"]
    if settings["engine"] == "CYCLES":
        scene.cycles.device = "CPU"
        scene.cycles.samples = settings["samples"]
        scene.cycles.seed = settings["seed"]
        scene.cycles.use_denoising = settings["denoise"]
    scene.view_settings.view_transform = settings["view_transform"]
    bpy.ops.import_scene.gltf(filepath=job["glb"], merge_vertices=False, import_shading="NORMALS")
    scene.frame_set(0)
    imported = [obj for obj in scene.objects if obj.type == "MESH"]
    # The import check compares with the delivered GLB; only the import control names another reference.
    doc, binary = read_glb(job.get("reference_glb") or job["glb"])
    check = import_check(doc, binary, settings["import_tolerance_m"], settings.get("normal_check"))
    low, high = bounds(imported)
    stored = job.get("framing")
    framing_reason = None
    if stored is not None and fits(stored, low, high, settings):
        framing, framing_state = stored, "kept"
    elif stored is not None:
        framing, framing_state = framing_from_bounds(low, high, settings), "changed"
        framing_reason = ("The object no longer fits the stored framing with the margin "
                          f"{settings['framing_margin']}; this image frames the whole object afresh.")
    else:
        framing, framing_state = framing_from_bounds(low, high, settings), "new"
    if settings.get("studio") == "highlight":
        highlight_studio(settings, framing, imported)
    else:
        studio(settings, framing)
    paths, views = [], []
    for index, view in enumerate(settings["views"]):
        path, record = render_view(view, settings, framing, job, index)
        paths.append(path)
        views.append(record)
    large = compose(paths, settings, job)
    large_path = os.path.join(job["output_dir"], ".sheet-large.partial.png")
    save_png(large, large_path, settings)
    compact = downsample(large, settings)
    compact_path = os.path.join(job["output_dir"], ".sheet-compact.partial.png")
    save_png(compact, compact_path, settings)
    for path in paths:
        os.remove(path)
    record = {"blender_version": bpy.app.version_string, "engine": settings["engine"], "framing": framing,
              "framing_state": framing_state, "framing_reason": framing_reason,
              "frame_report": frame_report(framing, low, high, settings),
              "views": [v["name"] for v in views], "import_check": check,
              "objects_rendered": len(imported), "seconds": round(time.monotonic() - started, 3)}
    with open(os.path.join(job["output_dir"], ".record.partial.json"), "w", encoding="utf-8") as stream:
        json.dump(record, stream, indent=1)
    if not check["passed"]:
        raise SystemExit("the import check failed: " + "; ".join(check["failures"][:3]))


main()
