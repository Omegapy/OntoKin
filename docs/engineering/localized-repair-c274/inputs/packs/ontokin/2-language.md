# OntoKin source: the constructs this design uses

## Declarations and identity

- A file begins with `ontokin "0.2";`, `module Name @ "key";` and `profile "construction-0.1";`. `import mech @ "mechanics" from "example.hinges" version "1.0.0" digest "sha256:...";` binds the pinned library under the name `mech`.
- Every declaration carries a stable key after `@`: `public class Rack @ "rack" { ... }`, `scene Demo @ "demo" { ... }`, `object second @ "second": Rack { ... }`. An element's identity is its chain of keys, so the object `second` is `["keyed-rack", "demo", "second"]` and its generated finger at the key `"top"` is `["keyed-rack", "demo", "second", "fingers", "top"]`.
- In a class: `public param name @ "key": Type = default;` declares a parameter with its type and default; `geometry`, `appearance` and `placement` are built-in fields; `public site`, `public follow` and `public joint ... : hinge` declare sites and relationships; `public method` declares a pure method that returns a value such as an `Action`.
- `private part blade @ "blade": Blade { ... }` declares one owned part. `public parts fingers @ "fingers": mech.Finger for (key, offset) in self.mounts { ... }` generates one part for each key of a keyed input. In a part's initializer the left side of `=` names the part's parameter and `self` on the right is the owner.

## Occurrences and overrides

- An object's initializer `{ ... }` sets parameters of that one occurrence: `name = value;` for its own parameter, and `collection["key"].name = value;` for a parameter of one generated part (key steps are string literals). Display paths have the same form: `second.fingers["top"].blade`.
- Precedence: a class default is overridden by the initializer of the part declaration that creates the part, which is overridden by the assignments of an enclosing occurrence's initializer. An assignment to a key that does not exist is an error; it never creates a part.
- The scene sets `duration` and `gravity`, declares its objects and actions (`action name @ "key" = ...;`), and starts actions with `at TIME sequence { start a; start b; }`.

## Units

- A quantity is a number with its unit in brackets: `0.6[m]`, `2[s]`, `45[deg]`, `0.2[m/s]`, `0[m/s^2]`. A bare number has no dimension: write `0[m]`, not `0`, where a length is required.
- Unit symbols: `m`, `cm`, `mm`; `kg`, `g`; `s`, `ms`; `rad`, `deg`; `N`; and their products and quotients such as `m/s`, `m/s^2`, `kg*m^2`. Type aliases name dimensions: `Length` (m), `Mass` (kg), `Time` (s), `Angle` (rad), `Speed` (m/s), `Acceleration` (m/s^2), `Force` (N).
- Dimensions are checked before anything is evaluated: `+` and `-` need equal dimensions, `*` and `/` combine them, and every value must have the dimension its parameter or argument declares (`Length`, `Vec3<Length>`, `Time`, ...). Values are held in base units (m, kg, s, rad); `inspect` shows a `value` with its `canonical_unit`.
- `vec3(x, y, z)` is an unframed triple; `vector(world, x, y, z)` and `pose(frame, vec3(...), quat(w, x, y, z))` are framed. The world frame is right-handed with +Y up.
