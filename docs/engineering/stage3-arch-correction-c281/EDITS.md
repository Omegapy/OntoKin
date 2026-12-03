# C281: the two declared edits, and how they are compared

This scope's rubric, [RUBRIC.md](RUBRIC.md), is C280's, byte for byte. Its check 4 compares the store
reads with `EDITS.md`, so this file says which declaration applies. It was written after the sessions, and
it declares nothing new.

**The declaration.** The two edits are C280's, unchanged:

- the wheelbase from 2,600 to 2,700 mm, with both overhangs kept;
- then the overall height from 1,450 to 1,500 mm.

C280's [EDITS.md](../stage3-shell-correction-c280/EDITS.md), committed before C280's first session and
unchanged since, gives the expected changes and what is preserved. Session 2's instructions
([sessions/INSTRUCTIONS-2-edits-and-refusals.md](sessions/INSTRUCTIONS-2-edits-and-refusals.md)) name the
same two values.

**What differs in this scope.** C280's tables are computed at a crown clearance of 45 mm, with the arch's
stations on the circle of radius `r`. This scope's arch places them as
[ARCH-CONSTRUCTION.md](ARCH-CONSTRUCTION.md) states:

- the legs at `∓ max(sin 72° r, R + m)`;
- the second and fourth sections at `∓ 0.65 r`.

The model's correction from its preview set the crown clearance to 60 mm, so the arch radius is 375.95 mm
and the legs stand at `sin 72° r`, 357.55 mm from the axle. So the numbers in C280's tables that depend on
the arch radius do not apply as written. These are the arch stations, the rear joint and the cowl, and the
cabin's inner sections.

Their dependencies do apply, and that is what check 4 uses:

- a wheelbase edit moves the front axle, the front arch, the front body and the cowl, and changes no part of
  the rear;
- a height edit changes only the greenhouse of the cabin and the rear body.

The checks compute every expected value from the judged revision's own expressions
(`checks/shell_declaration.py`), as C280's did.

## The store reads against the declaration

Read by `sessions/verify_session.py` from the store of sessions 1 and 2. The data is in
[evidence/SESSIONS.json](evidence/SESSIONS.json).

| Edit | Request | Changed in the store | Declared to change | Unchanged in the store |
| --- | --- | --- | --- | --- |
| Wheelbase, 2,700 mm | `wheelbase-2700` | the front body, the cabin, the two front wheel references with their tires and rims | the front body, the cabin (its length, from the cowl), the front wheel references | the rear body, the rear wheel references, `car`'s own node |
| Overall height, 1,500 mm | `height-1500` | the cabin, the rear body | the cabin, the rear body | the front body, every wheel reference, `car`'s own node |

Both edits match the declaration. Neither changed a component's identity or a material's factors. The
judged revision's shape rows are in [evidence/SHELL-CHECKS.json](evidence/SHELL-CHECKS.json).
