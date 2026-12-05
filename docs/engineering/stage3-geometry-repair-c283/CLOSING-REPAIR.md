# C283: the closing repair

The design note of TASK-008 (REQ-008, REQ-015, REQ-025; DEC-005, DEC-006, DEC-017), written on 2026-12-04
(America/Denver) before the criteria record and the scripted sequence. The probe that decided it is
[checks/closing_probes.py](checks/closing_probes.py); its record is
[evidence/CLOSING-PROBES.json](evidence/CLOSING-PROBES.json). The selected form's measures on the whole sequence are
[evidence/EARLY-MEASURES.json](evidence/EARLY-MEASURES.json).

## The defect

C282's exterior closes each end with a closure strip, a narrow loft between the two halves' closing sections. The strip
reaches from the crown down to the floor at the closing section, but each half's `floor-centre` knot sits 0.3 mm from
the centre plane over the bumper. Along the lower rounding, between the nose (or tail) section and the closing section,
the two halves' floor-centre curves therefore stand 0.6 mm apart, and nothing joins them. That slit runs down to the
closing section and is what C282's views showed as the faint light line at both closing ends (C282's DECISION.md,
blocker 1). C283's boundary check measures it on C282's judged GLB at 0.6 mm at the lower rounding of both ends, while
C282's closing sections close to 5 micrometres ([evidence/BOUNDARY-C282-JUDGED.json](evidence/BOUNDARY-C282-JUDGED.json)).

## What changed and why no opening remains

Each bumper component places, beside C282's unchanged closure strip, a **floor closure**: one part of a class shared
by both bumpers (`FloorClosure`). It is a section loft over the bumper's last four sections: the bumper section
(300 mm from the closing station), the nose or tail section (120 mm), the rounding section (50 mm) and the closing
section. Its profile is open and straight, from the left half's floor-centre knot to the right half's, at the halves'
own positions, with the halves' section joints (interior sections `knotwise`, the closing section `square`), knot joint
(`bounded`) and section divisions (29). Under section 4.7 of the parametric specification each end knot of an open
profile takes its column's own clamp, so the floor closure's two edges are the two halves' floor-centre iso-curves,
evaluated at the same stations and sampled at the same places. The slit between the halves is thereby covered from the
bumper section through the lower rounding to the closing section, where it meets the strip's floor knot. The front
bumper places the part at its closing station; the rear bumper places the same class turned half a turn about the
vertical axis (`turn = quat(0, 0, 1, 0)`). Both bind the bumper's ground clearance, closure gap and paint, so the part
follows the wheelbase, the ground clearance and the paint.

The repair is a part of the prepared construction, made with the present joints and without a product change. It does
not narrow a gap, change a camera or move a threshold: the geometric check measures the boundary at 5 micrometres
where C282 left 0.6 mm (below).

## The forms compared

`checks/closing_probes.py` delivered each form through the concise interface at 2,600 mm and 2,700 mm and checked it
with the boundary check (DEC-006's declaration, `checks/boundary_declaration.py`; threshold 0.01 mm, DEC-007) and the
independent GLB checker. It counted each form's operations with C279's unchanged harness on its starting project and
its first five construction actions. The open control (the selected form without its closure strips and floor
closures) was delivered and checked as well.

| Form | What it is | Delivered | Boundary check (widest closed boundary) | GLB checker | Rear bumper's request (operations) |
| --- | --- | --- | --- | --- | ---: |
| `c282` | C282's strip alone | yes | fails: 0.6 mm at the lower rounding of both ends | passes | 69,715 |
| `floor-parts` | candidate A of DEC-005: the strip and a floor closure class of each bumper's own | yes | passes: 5 micrometres | passes | 74,189 |
| **`floor-shared`** | **the strip and one shared floor closure class (selected)** | yes | **passes: 5 micrometres** | passes | **72,835** |
| `solid` | one closed solid in place of the strip | refused | — | — | rejected at the front bumper |
| `long-strip` | candidate B of DEC-005, unreshaped: C282's strip from 120 mm before the closing station | yes | fails: 0.175 mm at the lower rounding of both ends | passes | 69,753 |
| open control | `floor-shared` without its strips and floor closures | yes | fails at both ends: 0.26 mm at the closing sections, 0.6 mm at the lower rounding | passes | — |

The results are the same at both wheelbases. The figures are the probe's, at code revision `daf26564`.

- **Candidate A** closes both ends, but its two classes cost about 1,350 operations more per request than the shared
  class. In an earlier probe of the whole sequence, A's edits reached 100,001 operations, over the ceiling (DEC-017).
  The shared class does the same with one class, and it was selected.
- **The solid** was a closed solid with sharp knots and a square closing section in place of the strip. The validity
  check refuses it: at a square end every face normal lies along the station axis, so the corner normals across a
  declared sharp edge differ by 0.0 degrees. It is kept in the probe as a form that the present joints cannot express.
- **Candidate B** without reshaping leaves 0.175 mm at the lower rounding, because a strip between the closing sections'
  knots cannot follow the halves' floor-centre curves through the rounding. Reshaping the end sections so that one
  strip covers the opening would remove the lower rounding, which is the exterior's shape and outside this repair.

## The intentional openings (DEC-006)

The declaration names both closing ends as intended to close over their whole height: each half's closing-section curve,
from the crown to the floor, and each half's floor-centre curve over the lower rounding, from the nose (tail) section to
the closing section. The rest of the floor's centre line, between the nose section and the tail section, is declared
an intentional opening of the open underside: the floor-centre curves of the hood, the cabin and the rear quarter, and
the bumpers' floor-centre curves from the bumper section to the nose or tail section. The selected form closes the last
of these too, over 180 mm at each end, but the declaration keeps DEC-006's division: the underside between the nose and
tail sections stays open by 0.6 mm in the hood, the cabin and the rear quarter, and the report names it as a limit of the
exterior. The check reports these openings in every delivery and counts none of them as a failure.

**The closing sections' distance.** In every form, C282's included, the closing sections of the two halves stand
5 micrometres apart at their widest (the strip's own closing knots, at the closure gap of 0.25 mm, against the halves'):
half the threshold of 0.01 mm. The check passes them; the record states the margin.

## The operations (DEC-017)

The ordinary ceiling of 100,000 operations per request is unchanged. On the selected form, the early measures of the
whole planned sequence ([evidence/EARLY-MEASURES.json](evidence/EARLY-MEASURES.json), measured at `daf26564`) give:

- the largest request 98,833 operations (the paint and height edits), against C282's 95,176 in its readiness run;
- the wheelbase edit 98,800, the first wheel's replacement 98,827, the last construction step 96,688, the export 64,232;
- every request within the ceiling: a margin of 1,167 operations (1.2%), against C282's 4,824 (4.8%).

EARLY-MEASURES.json measured the first of the four wheel replacements only. A later measure of all four with the same
harness (a host script outside Git; its log is `OntoKin-local/c283/replace-peak.log`) gives 98,827, 98,853, 98,865 and
98,870 operations: each replacement adds a little, and the fourth is the largest request measured, a margin of 1,130
operations (1.1%). The scripted sequence's row RS is the record of every request; this measure is only the reason to
expect the margin there.

The floor closure costs about 3,100 operations per request against C282's construction (the probe: 72,835 against
69,715 at the rear bumper's step). The margin is small; the scripted sequence measures every request of the planned
sequence at every configuration (row RS), and a request over the ceiling fails readiness. No limit is raised.

## The visual check's qualification (TASK-013)

The visual check of the closing ends (`checks/closing_views.py` with the measure `checks/line_visibility.py`) was
qualified on the probe's renders. Each changed setting below was changed before the criteria record, and the earlier
results are kept.

1. **First run** (2,600 mm; outside Git: `OntoKin-local/c283/probe/`): every view was inconclusive. Both defective
   controls showed **bright** lines in the preview's studio (the open slit shows the lit floor behind it), so a verdict
   that required C282's construction to be bright and the open exterior to be dark could never be conclusive. The
   verdict now counts a control as detected when it shows a line of either sign, and both signs are recorded. The
   threshold's floor was lowered from 3.0 to 1.0 grey levels; the threshold stays 1.5 times the noise of the
   neighbouring columns.
2. **Second run** (2,600 mm): the whole-car three-quarter views under the kept and the fresh framing stayed inconclusive
   (no control showed a line: at their scale a pixel is about 5 mm, and every image showed the nose's centre ridge
   equally). A detail camera in the three-quarter direction at the nose was added. In it both controls show **dark**
   lines (statistics −15 and −23), the bright and dark cases of REQ-010 on real renders.
3. **The probe** (2,600 mm and 2,700 mm; [evidence/CLOSING-PROBES.json](evidence/CLOSING-PROBES.json), judged on the
   front and rear views under both framings and the three detail views): at 2,600 mm the selected form passes every
   judged view. At 2,700 mm C282's construction showed no line in the fresh front view (statistic 1.03 against a
   threshold of 1.12), so that view was inconclusive, a chance of the pixel's phase on a slit a tenth of a pixel wide.
   Candidate B fails every detail view, as a defective candidate must.
4. **The judged views.** Under REQ-010 a declared framing at which a defective control is not detected makes the check
   inconclusive. The views that can resolve the defects at every configuration are the three detail views, at about a
   quarter of a millimetre per pixel. CV's verdict is therefore taken on them: `detail-front`, `detail-rear` and
   `detail-three-quarter`. The six whole-car views are still rendered and measured for every compared set; they are
   kept for the reading of the views (REQ-023) and decide nothing in CV. Measured again with this setting, the probe's
   images give: the selected form and candidate A pass at both wheelbases, with both controls detected in every judged
   view (bright statistics of 85 and 93 at the ends' details, dark of −15 and −23 in the three-quarter detail, against
   candidate statistics within ±0.5); candidate B fails at both. The first verdicts stay in CLOSING-PROBES.json; the
   images and both measurements are outside Git (`OntoKin-local/c283/closing-probes/views/`).
5. **C282's judged exterior, and the path's visibility.** As a further qualification, C282's judged GLB (its judged
   revision at 2,700 mm) was rendered as the candidate. In the three-quarter detail it was first inconclusive: the
   measured path kept only the points that the ray reached within 2 mm, and on a candidate with an open slit the ray
   passes through the slit and reaches the floor behind it, so the slit's own points were dropped from the path. The
   rule was changed before the criteria record: a path point counts unless the scene occludes it, that is unless the
   ray meets a surface more than 2 mm before the point (`VISIBLE_M` in `checks/closing_views.py`). Requalified with this
   rule (outside Git: `OntoKin-local/c283/qualify-occlusion/`):

   | Compared set (2,700 mm) | `detail-front` | `detail-rear` | `detail-three-quarter` | Verdict |
   | --- | --- | --- | --- | --- |
   | C282's judged GLB as the candidate | bright line, 91.7 (threshold 10.4) | bright line, 97.7 (10.7) | dark line, −13.7 (5.9) | fails |
   | `floor-shared` (selected) | none, 0.45 (1.13) | none, 0.40 (1.19) | none, 0.47 (6.46) | passes |
   | `long-strip` (candidate B) | bright line, 2.70 (1.00) | bright line, 1.24 (1.12) | dark line, −9.6 (8.0) | fails |

   In every set and judged view both controls show their line (C282's construction 84.9 and 92.6 bright at the ends'
   details and −15.0 dark in the three-quarter detail; the open exterior 84.9, 92.6 and −23.3). The verdicts are those
   of step 4; only the inconclusive view of C282's judged GLB became decisive, and it fails as a defective candidate
   must. Candidate B's rear detail fails by a small margin (1.24 against 1.12); it fails clearly in the other two.
6. **The two-sided contrast** (after readiness run 2; the owner's decision of 2026-12-05 in
   [OWNER-DECISIONS.md](OWNER-DECISIONS.md)). At configuration `ex5` the three-quarter detail's path ran along the
   silhouette's edge for its last rows, and the first measure read the step edge as a bright line (4.89 against 4.72),
   while CB passed. The measure now counts a column only when it is brighter, or darker, than both of its sides
   (CRITERIA.md, section 8). Every compared set of this note was measured again from its own images, in copies (no new
   render; outside Git: `OntoKin-local/c283/requalify-twosided/`;
   [evidence/CLOSING-REQUALIFY-TWOSIDED.json](evidence/CLOSING-REQUALIFY-TWOSIDED.json) holds both measures):

   | Compared set | `detail-front` | `detail-rear` | `detail-three-quarter` | Verdict |
   | --- | --- | --- | --- | --- |
   | C282's judged GLB as the candidate (2,700 mm) | bright line, 91.1 (threshold 1.89) | bright line, 97.5 (1.36) | dark line, −11.9 (1.00) | fails |
   | `floor-shared` (selected), 2,600 and 2,700 mm | none, −0.49 and 0.35 (1.00) | none, 0.32 and 0.31 (1.00) | none, −0.33 and 0.31 (1.00) | passes |
   | `floor-parts` (candidate A), 2,600 and 2,700 mm | as `floor-shared` | as `floor-shared` | as `floor-shared` | passes |
   | `long-strip` (candidate B), 2,600 and 2,700 mm | bright line, 2.02 and 1.96 (1.00) | none, 0.93 and 0.98 (1.00) | dark line, −7.8 and −7.8 (1.99 and 2.00) | fails |

   Both controls show their line in every judged view of every set. Each set's verdict is the first measure's; candidate
   B's rear detail, which failed narrowly, now passes narrowly, and the set fails in its other two judged views.

The measure's synthetic tests ([checks/test_line_visibility.py](checks/test_line_visibility.py)) fail a candidate with
a bright line and one with a dark line of the declared strength (12 grey levels), at widths of one to three pixels, and
report a set with an undetected control as inconclusive.

## What the criteria record takes from this note

- Row **CB**: the boundary check with this declaration and threshold, at every configuration; its control, the exterior
  with the repair removed (without its floor closures, which is C282's construction), must fail at both closing ends.
- Row **CV**: the compared set (the candidate, C282's construction and the open exterior) with the cameras, path and
  measure above, judged on the three detail views; inconclusive when a control shows no line in a judged view.
- The intentional openings as declared above.
