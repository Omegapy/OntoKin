<!-- Generated from ontokin/authoring/registry.py. -->

# materials

In a parametric-0.1 project each material is opaque with three factors: a base color rgba(r, g, b, 1), metallic and roughness from 0 to 1; open surfaces are double-sided. The set (color; metallic, roughness): paint (the car's paint parameter; 0, 0.35), glass (rgba(0.04, 0.06, 0.08, 1); 0, 0.05; the glazing is opaque), lamp-clear (rgba(0.92, 0.92, 0.86, 1); 0, 0.1), lamp-red (rgba(0.7, 0.05, 0.04, 1); 0, 0.15), rubber (rgba(0.05, 0.05, 0.05, 1); 0, 0.9), chrome (rgba(0.9, 0.9, 0.92, 1); 1, 0.15). Inspect and edit them like any parameter where the source authors them (e.g. {"path": "wheel_tire.tire_roughness"} or {"path": "panel.color"}). The GLB's material carries the same numbers; a value outside 0 to 1 is refused and changes nothing. No texture, clearcoat, transparency, transmission or emission exists; a preview shows the factors under the studio's fixed lighting, not as a destination would.
