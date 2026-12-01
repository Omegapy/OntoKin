<!-- Generated from ontokin/authoring/registry.py. -->

# parametric

Profile parametric-0.1 has curved geometry: revolve (a profile turned about the part's +Y axis), section_loft (cubic sections along +Z, with caps and window openings) and mirror, each with a material (base color, metallic, roughness). Dimensions, materials and quality are ordinary parameters. A part's values hold its whole geometry and can pass the result bound: inspect a part with fields ["identity"], then one property's path (e.g. {"path": "wheel_tire.tire.outer_radius"}) with fields ["values"], and edit the literal it names. The GLB is ontokin.parametric-glb/0.1, the sidecar ontokin.semantic-export/0.2. An edit making the geometry invalid (a self-crossing profile, an open closed solid, zero thickness) is refused. Tessellation has its own budget (4,000,000 units, 2,000,000 triangles). A knot's or a section's joint may be "bounded": no overshoot beyond its neighbours (sidecar 0.3).
