# C273 applicability of the direct Blender/Python route

This record serves TASK-009 (REQ-006). For each property that C253 requires, it states how the
Blender route represents and delivers it, and the place in the delivery from which the reader
takes it. A property marked **unsupported** would make the affected case fail on this route; it
would not be dropped from the task (PROTOCOL: "Never remove that property from the task merely to
admit a route"). It was written under [contract version 1](CONTRACT.md) and committed before any
qualification run of the Blender route.

The rows cover the keys of C255's expected semantic state (`units`, `frame`, `scene`, `objects`,
`sites`, `follows`, `hinges`, `actions`, `events`), the geometry and the poses, and the invariants
of SCORING's "Exact semantic invariants". "Node extras" means `extras.assembly` of a GLB node,
"scene extras" means `extras.assembly` of scene 0; vectors there are in the Blender authoring
frame and are converted by the contract's fixed rule (section 4.2).

## Result

**No required property is unsupported.** Every property is delivered either as decoded data that
Blender's exporter writes into the GLB (mesh, hierarchy, animation, material) or as authored
metadata in the GLB's extras, which is a producer claim and is cross-checked against decoded data
where decoded data determine it. Four properties are claims without a decoded counterpart
(gravity, the event's sequence mode, the action kinds as names, the scene key); the OntoKin
route's sidecar carries them as claims in the same way. Where C255's records use a value that
belongs to OntoKin's syntax and that the requested meaning does not require, the contract's
mapping supplies it from a fact of the Blender delivery; those rows say so.

## Properties

| # | Property | Blender carrier | Place the reader takes it from | Decoded cross-check | Status |
| --- | --- | --- | --- | --- | --- |
| 1 | The 18 object identities (full stable occurrence keys), no missing, extra or duplicated object | Custom property `assembly.key` on each object, a list of strings | `/nodes/N/extras/assembly/key` | Exactly 18 mesh nodes; keys unique; each key one of the 18 admitted | represented |
| 2 | Display path of each object | The Blender object's name | `/nodes/N/name` | — | represented |
| 3 | Definition identity and component reuse, separately from occurrence identity | `assembly.definition` (`rack`, `finger`, `blade`): the reusable definition in `route/definitions.py` that built the object; the definitions' bytes in the route manifest | `/nodes/N/extras/assembly/definition`; the closure's `route/definitions.py` | All eight fingers name one definition, all eight blades one, both racks one; the definitions' bytes equal their frozen bytes (extension) | represented. C255's definition identities carry OntoKin's module and package segments (`entry`/`package`, `example.hinges`); the requested meaning does not require them, and the contract's table maps the three Blender definitions onto them |
| 4 | Units | Lengths in the source carry their unit (REQ-008); the scene record's `units`; every quantity's `unit`; glTF's own metres, seconds and radians | `/scenes/0/extras/assembly/units`; each `{"value", "unit"}` in extras; `asset.version` | Geometry and poses are decoded in glTF's metres and seconds | represented |
| 5 | Frame: right-handed, +Y up, world basis; quaternion order of the records | glTF 2.0's frame, reached by the exporter's +Y-up conversion of Blender's +Z-up world | `asset.version`; the reader reports quaternions as W, X, Y, Z | The 126 decoded poses in that frame | represented |
| 6 | Scene identity | Scene custom property `assembly.key` | `/scenes/0/extras/assembly/key` | — | represented as a claim |
| 7 | Scene duration, 2 s | `assembly.duration_s`; the recorded clip | `/scenes/0/extras/assembly/duration_s`; the animation's sampler inputs | The clip's last stored time equals the duration | represented |
| 8 | Gravity `(0, 0, 0)` in the world | `assembly.gravity_mps2`, `gravity_frame` | `/scenes/0/extras/assembly/gravity_mps2`, `/gravity_frame` | None: the delivery is recorded kinematic motion, not a simulation | represented as a claim |
| 9 | Ownership map (racks own fingers, fingers own blades) | Blender parenting, exported as the glTF node hierarchy | `/nodes/N/children` | The hierarchy is the observation itself | represented |
| 10 | Primitive kind and source dimensions (box sizes, sphere radius 0.06 m, selected blade `(L, 0.08, 0.08)`) | `assembly.primitive`, double precision | `/nodes/N/extras/assembly/primitive` | The decoded mesh: box corners at ± half the converted size, sphere radius and envelope | represented |
| 11 | Delivered geometry of the 18 objects | The meshes that the design builds and the exporter writes | POSITION and indices accessors of each node's primitive | C255's `geometry_check` against the expected primitives (corners, 12 or 960 triangles, 482 sphere positions, closed outward surface) | represented |
| 12 | Typed parameters: rack `finger_length`, `mounts`; finger `length`, `tint`, `mount_offset`; blade `length`, `tint` | `assembly.parameters`, each length with its unit, double precision | `/nodes/N/extras/assembly/parameters` | The finger's `mount_offset` against the decoded follow offset; each blade's `length` against its decoded mesh | represented |
| 13 | The finger's mounting frame (`parent_frame`) | Blender parenting | The finger node's parent in `/nodes/*/children` | — | represented. C255 names it a parameter; the contract's mapping takes it from the hierarchy, which is how Blender expresses it |
| 14 | Appearances | `assembly.appearance_rgba`; the material's base color | `/nodes/N/extras/assembly/appearance_rgba`; `/materials/M/pbrMetallicRoughness/baseColorFactor` | The claim rounded to float32 equals the material's stored color | represented |
| 15 | Placement: the racks declared in the world at `(-1, 0, 0)` and `(1, 0, 0)` without rotation; the others placed by their relationships | The racks' locations as root objects; the other objects' parenting | Root nodes' poses at 0 s; children's parent links | Decoded directly | represented. C255's `declared`/`undeclared` labels are OntoKin's; the mapping takes them from whether a node is a root or a child |
| 16 | Zero matter: no body, own and aggregate mass 0 | No rigid body, mass or physics in the design; nothing in the delivery declares any | The absence of a physics extension in `extensionsUsed` and of any mass or body key in extras | The absence is the observation | represented. C255's `no_body` label is OntoKin's; the mapping gives it to a delivery that declares no body |
| 17 | Initial linear and angular velocities zero | As for matter: nothing declares a velocity | As for matter | — | represented, by the same absence |
| 18 | 16 authored sites (8 `pivot`, 8 `base`), each in its owner's frame; the selected blade's base at `(-L/2, 0, 0)`; every other site unchanged | `assembly.sites` on each finger and blade | `/nodes/N/extras/assembly/sites` | Each hinge's child site, carried by the blade's decoded transform, lies on its parent site, carried by the finger's, at all seven times; the base lies on the blade's decoded −X face | represented. C255's interface name `hinged.part` is OntoKin's; the mapping gives it to a site that a delivered hinge names |
| 19 | 18 origin sites, one for each object | Each object's own origin | Each object node | The node's decoded origin | represented. C255's `@system`/`origin` key segments and the `rigid.origin` interface are OntoKin's; the mapping derives the site from the node |
| 20 | Eight follows (finger on rack) with their offsets and no rotation | `assembly.follow` on each finger; Blender parenting | `/nodes/N/extras/assembly/follow`; the hierarchy | The finger's decoded position relative to its rack equals the offset at all seven times | represented |
| 21 | Eight hinges, separate from follows: parent and child site, axis, limits −45 to 45 deg, initial angle 0 | `assembly.hinge` on each finger | `/nodes/N/extras/assembly/hinge` | The blade's decoded rotation relative to its finger: about the declared axis, initial angle at 0 s, within the limits; its base stays on the pivot | represented. Live constraint solving is outside the claim (SCORING); the hinge is a declaration plus the recorded motion |
| 22 | Action `flex`: tween of `first.fingers["middle"]`'s hinge to 45 deg over 1 s, at a constant rate | `assembly.actions[0]`; the recorded keyframes of the selected blade | `/scenes/0/extras/assembly/actions`; the animation channels | The decoded hinge angle at the seven times: 0 at 0 s, 45 deg from 1 s | represented |
| 23 | Action `travel`: move of `first` at `(0, 0.2, 0)` m/s in the world for 2 s | `assembly.actions[1]`; the recorded keyframes of the first rack | As above | The first rack's decoded displacement equals velocity × time | represented |
| 24 | The event block: at 0 s, in sequence, start `flex` then `travel` | `assembly.events` | `/scenes/0/extras/assembly/events` | Both motions start at 0 s in the decoded animation; the order and the word `sequence` have no decoded counterpart | represented; the mode is a claim |
| 25 | The 126 delivered poses (18 objects at seven times), raw matrices and decomposition, no scale, shear or reflection | The recorded animation in one clip, a stored keyframe at every frame | Animation samplers and node transforms, composed through the hierarchy | C255's `pose_check` against `pose_for` | represented |
| 26 | Locality of V1 and V2: only the selected finger's length and the selected blade's consequences change; the 16 unrelated objects, the shared definitions, `finger_length` and every other parameter stay | The entry's one changed literal; the unchanged definitions; the rebuilt delivery | The closure (extension) and the delivery (reader) | Start and accepted deliveries compared through the same checks | represented |
| 27 | N1: refusal of 0.75 kg as a length at the acceptance decision, before any accepted replacement, with every accepted byte kept | The route's own script-level unit check in `route/build.py`'s first step, recorded as `script_unit_validator` | The build's `C273-REFUSAL` line and exit status; the harness's decision and accepted-state records | The accepted bytes before and after | represented. It is a script-level check, not type checking |
| 28 | Clean rebuild, byte identity | The build command on the accepted closure in an empty workspace | The rebuild record | The rebuilt GLB through the same checks | represented, subject to the design building its mesh data in a fixed order (contract 3.6) |

## Note of 2026-11-29: what contract version 3 changed in three rows

This record was written under contract version 1 and keeps its rows as they were. The
independent review (review 1, observation O5) noted that version 3 judges three of them
differently. The routes, the properties and their carriers are unchanged; only the observation
named in the fourth column changed.

- **Row 15, placement.** Version 3 takes each rack's placement from its `placement` claim in
  the object record. It cross-checks the claim against the rack's decoded pose at 0 s and
  requires that a node with a placement claim is a root node, and each root node has one
  (contract sections 4.2 and 4.3). The placement is no longer taken from the root nodes' poses
  alone.
- **Rows 16 and 17, matter and initial velocities.** Version 3 observes them in two places: in
  the delivery, as this record says, and in the closure's source scan for Blender's rigid-body
  and physics interface (contract section 4.2).

## What this record does not claim

It states how each property is carried; whether the delivery actually carries it is shown only
by the runs of PHASE-006. A claim in extras is never its own proof. The recorded motion is checked
at seven sampled times; it establishes neither continuous motion nor live physics or constraint
solving in any destination.
