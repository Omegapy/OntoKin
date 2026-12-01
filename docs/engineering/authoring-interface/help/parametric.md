<!-- Generated from ontokin/authoring/registry.py. -->

# parametric

A project whose source names profile parametric-0.1 has curved geometry: revolve (a profile turned about the part's +Y axis), section_loft (cubic sections along +Z, with flat caps and window openings) and mirror, each with a material of base color, metallic and roughness. Its dimensions, materials and quality are ordinary parameters: inspect a part with fields ["values"] to find them, then edit their authored literals. state and artifact name the profile; the GLB is ontokin.parametric-glb/0.1 and the sidecar ontokin.semantic-export/0.2. An edit that would make the geometry invalid (a profile crossing itself, a closed solid that is not closed, a zero thickness) is refused like any invalid candidate.
