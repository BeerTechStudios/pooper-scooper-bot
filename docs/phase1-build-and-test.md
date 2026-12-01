# Phase 1 — Test Rig Build and Test Guide

> ⚠ **Partly superseded.** For the current design read [`current-design.md`](current-design.md) and the [`design-review.md`](design-review.md). This file is kept for history and reasoning.

> ⚠ **On hold — do not build from this version.** The layout changed to the
> under-body concept (D25). This guide will be rewritten for a compact box-frame
> stand with the tray and spade underneath. The parts list is mostly unchanged.

> **Status: draft, written before the parts arrived.** Geometry is deliberately
> adjustable; numbers below are starting points, not measured values. Parts list:
> [`hardware/phase1-test-rig-bom.md`](../hardware/phase1-test-rig-bom.md).
> Concept: [`phase1-collection-mechanism.md`](phase1-collection-mechanism.md) (concept A).
> Scope: **pickup only**, operated by hand.

## What you're building

```
 side view (not to scale)          cord guides (screw eyes)
                                     o          o
 counterweight   pivot bolt   =====[slide]=======[carriage]
   stub  ---------o-------------------------------+ hinge
          |       |            tray plate         |  hanger arm
          | post  |              |                |
          | (2x4) |           tray bar          spade bar
          |       |              |                |
  bucket  |_______|________ [tray, lip ->]     [spade]
 ========= plywood base ==========================================
```

- A **post** on a plywood base stands in for the robot body.
- The **arm** (48 in aluminum tube) pivots on one bolt through the post, with a
  short stub behind the pivot for counterweight and as a hand lever.
- The **tray** hangs from the arm by its first handle bar, clamped to a short
  **tray plate** bolted to the arm.
- The **drawer slide** runs along the front part of the arm. A **carriage plate**
  on the slide carries a **hinge** and a **hanger arm**; the **spade** bar clamps
  to the hanger, so the spade hangs and rests on the ground.
- Lifting the arm swings the tray up and over the pivot to dump into a **bucket**
  behind the post.

## Safety

- Deburr every cut and hole in aluminum (file or a larger drill bit twisted by hand).
- **Pinch points:** the pivot, hinge and slide. Keep fingers clear when the arm drops.
- Weigh the base down (bricks, sandbag) before swinging the arm; the dump swing
  shifts the weight backward and can tip the stand on a slope.
- Gloves when testing with real waste.

## Cut list

| From | Piece | Length (start) |
|---|---|---|
| 2×4 | post | 24 in |
| 2×4 | 2 base cleats (stiffen the post) | 10 in each |
| Flat bar 36 in | tray plate | 10 in |
| Flat bar | carriage plate | 6 in |
| Flat bar | hanger arm | 8 in |
| Flat bar | spare | remainder |
| Square tube 48 in | arm | leave full length for now |

## Build steps

1. **Base and post.** Screw the post upright to the middle of one edge of the
   plywood, from below, plus the two cleats on either side of it. Add two corner
   braces between post and base so it doesn't rock.
2. **Pivot holes in the post.** Drill 1/4 in holes through the post's 1.5 in
   thickness at **10, 12, 14 and 16 in** above the base. These let you try different
   pivot heights.
3. **Arm pivot.** Drill a 1/4 in hole through both walls of the tube, **6 in from
   one end** (the stub). Bolt the arm to the side of the post: 3 in bolt → washer →
   nylon washer → tube → nylon washer → post → washer → nylock nut. Tighten until
   the arm swings freely without wobble. Start at the 12 in hole.
4. **Tray plate.** Drill a 1/4 in hole near one end of the tray plate and a row of
   1/4 in holes every 1 in along the arm from ~14 in to ~24 in past the pivot.
   Bolt the plate to the side of the arm with two 1-1/2 in bolts (one at the end
   of the plate as a hinge point, one through a second hole as the angle lock; drill
   that second hole where it puts the tray flat on the ground — mark it in place).
5. **Tray.** Separate the tray's first handle bar (~12 in) at its push-button
   joint. Clamp the bar to the tray plate with two cushioned P-clamps, 1-1/2 in bolts
   through the plate. Leave **as much bar as possible free** between the lower clamp
   and the tray so it keeps its flex. The tray's open lip faces **away** from the post.
6. **Drawer slide.** Separate the slide (most have a release lever). Screw the
   fixed member to the side of the arm opposite the tray plate, on the front part
   of the arm, with #8-32 × 1-1/4 in screws through both walls of the tube. Position
   it so that when **retracted**, the carriage end is just in front of the tray lip;
   **extended**, it reaches ~14 in beyond. Re-attach the moving member.
7. **Carriage and hinge.** Screw the carriage plate to the front end of the
   slide's moving member (#8-32 × 3/4 in). Screw the hinge to the bottom of the
   carriage plate with its pin running across the arm, then the hanger arm to the
   hinge's other leaf.
8. **Spade.** Separate the spade's first bar and clamp it to the hanger arm with
   two P-clamps so the spade hangs down with its blade facing **back toward the
   tray**. Adjust the clamps along the bar so the blade rests on the ground when
   the tray is down. Swap in the rake the same way for comparison tests.
9. **Cords.** Screw eyes along the top of the arm.
   - **Scraper lift:** cord from the hanger arm, up through a screw eye, back toward
     you. Pull = spade lifts.
   - **Slide:** cord from the carriage back through a screw eye near the pivot.
     Pull = spade sweeps toward the tray. Push the carriage out by hand (or add a
     second cord forward around a screw eye at the front of the arm).
   - **Arm:** lift by the stub/lever or by hand.
10. **Weights.** A 3 in bolt through the arm just behind the tray plate holds a
    stack of fender washers (downforce). A second on the stub holds counterweight if
    the tray presses too hard.
11. **Bucket** behind the post, where the tray lands when inverted.

## First adjustments (flat ground, no waste)

- Tray lip sits flush with the ground; set with the tray-plate angle hole and the
  pivot height.
- Spade rests on the ground across its full sweep and stops just at the tray lip.
- The arm swings up and over to the bucket without hitting anything. Note the
  angle where the tray empties.
- Downforce: press a bathroom scale under the tray lip; add washers until it reads
  ~3 lb (your measured range is 1.5–3 lb).

## Tests (run on the real slope)

Record results in `tests/phase1/` (one short note per session: date, setup, what
happened, photos). Run each test facing **uphill, downhill and across** the slope.

| # | Test | Pass when |
|---|---|---|
| T1 | Handle flex: clamp a bar horizontally, hang a known weight, measure droop | recorded |
| T3 | Tray seal on flat, bumpy and sloped turf at ~3 lb | no gap a card slides under |
| T4 | Sweep with stand-ins (modeling clay, wet sand balls), then real waste; spade vs. rake | ≥ 90 % into the tray, no smearing on dry waste |
| T5 | Dump | everything leaves the tray; note angle |
| T6 | Worst bumps and slopes, repeat T3–T4 | failures noted with photos |
| T7 | Luggage/bathroom scale on each cord and on the arm lever | peak force for each motion |
| T8 | Tray gap of 10, 30, 50 mm from the waste | largest gap that still works |
| T9 | Hose under the spade / under the tray | does it snag, drag, or ride over? |
| T10 | Many small fragments (buildup scene) | do pieces slip under the blade or between rake teeth? |

## What to send back

After a test session: pivot height used, tray-plate hole, downforce weight, which
tool, and the results table above. Photos of failures are the most useful thing.
