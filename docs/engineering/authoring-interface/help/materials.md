<!-- Generated from ontokin/authoring/registry.py. -->

# materials

In a parametric-0.1 project the materials rubber, paint and chrome are three opaque factors each: a base color rgba(r, g, b, 1) and metallic and roughness between 0 and 1. Inspect and edit them like any parameter, where the source authors them (for example {"path": "wheel_tire.tire_roughness"} or {"path": "panel.color"}). The GLB's material carries the same numbers; a value outside 0 to 1 is refused and changes nothing. No texture, clearcoat or transparency exists, and a preview shows the factors under the studio's fixed lighting, not as a destination would.
