# Current Design — single source of truth

> **Read this first.** Where any other doc disagrees, this one wins. Updated
> 2026-12-01 after [`design-review.md`](design-review.md). Everything here is
> provisional until the V0 mockup and V1 tests confirm it. Requirements and
> history: [`project-brief.md`](project-brief.md), [`decisions.md`](decisions.md) (D35 adopts this design).
> The 2-motor CAD concept in [`cad-models.md`](cad-models.md) (D33) is superseded here;
> its CAD confirmed the tip-geometry problem (D34). **Updated 2026-12-03 to the compact
> layout** (D37 tray tips forward into a carrier bin, D38 station tipper, D39 V1 = motion
> rig by hand); CAD in [`cad-models.md`](cad-models.md) §1–2.

## Operating assumptions

Artificial turf, ~25° slope, bumpy, hoses on the turf, gravel borders, two dogs,
multi-day buildup of small dry fragments is normal. Turf only (no gravel) for the
first robot. **Nobody in the yard while it runs** until bumpers, e-stop and a
fail-safe brake exist.

## Motion (owner's hand technique)

1. Tray lowers straight down ~1–2 cm behind the waste (mechanism tolerates more).
2. Spade lowers ~2–3 cm beyond the far side.
3. Spade pulls toward the tray, held upright (doesn't flip or tuck under).
4. Spade lifts, then retracts.
5. Tray lifts and tips forward into the carrier bin behind it, then comes back down
   (after every pickup; the tray never carries waste around).

## Layout

Compact round body (≈750 mm, ≈690 mm tall in CAD) that turns in place about its drive
axle, for a small yard and tight places. Tools work in a bay **ahead of the axle**, under
the body; the **removable carrier bin** sits behind the axle. Battery and water tank sit
**low**, in the corners beside the bin (space still to be checked). Camera looking ahead
**plus a downward camera over the bay**.

## Modules

### Tray module
- **Tool attachment:** a short 1 in aluminum tube stub with a push-pin hole plugs
  into the tray's own socket. The original handles stay untouched (D2) and the
  height stays low.
- **Lift:** straight up on **two vertical rods with plastic bushings** (D28), so the tray
  rises and falls without changing angle. Replaces the paired parallelogram, whose links
  cost length (D37).
- **Compliance:** the tray carrier sits on a **rubber-bushed pivot** allowing about
  ±5° of roll and pitch, biased lip-down, so the lip follows the ground under the
  body instead of following the body.
- **Ground contact:** gravity plus washers for testing; constant-force spring later
  if weight matters. The actuator never pushes down.
- **Tip / return:** a fixed **cam slot** plus a follower pin on the tilt yoke sets the
  tilt as a function of lift height, both ways. The tray stays level for most of the
  lift, then over the last ≈250 mm tips **forward, lip down ≈120°**, about a low pivot
  behind its back wall: it swings back over the carrier bin and the waste slides out of
  the lip (≈590 mm lift in CAD). No latch, no 170° tip over the top (D36 superseded).
  The actuator only lifts, so on the way down the tray must turn back to level under
  its own weight: CAD says the carriage must weigh more than ≈¼ of tray + load, and a
  shorter tip zone makes this worse. Slot ≈58–64° pressure angle (stiff). Both are
  what the V1 rig checks. No carry tilt: with one slot it would lock (D39).
- **Actuator (V3):** 12 V linear actuator (built-in limit switches) through a slotted
  lost-motion link, so it can only lift.

### Spade module
- **Tool attachment:** tube stub, as for the tray.
- **Horizontal travel:** two parallel guides spaced apart, mounted **outboard of the
  tray**, so the tray's lift and tip never hit them. Drawer slides for testing;
  plastic bushings on stainless rods later (D28).
- **Vertical:** either a long, near-horizontal paired parallelogram or a vertical
  rod guide — chosen by the V2 mockup (review #5). Gravity down, lift-only.
- **Actuators (V3):** spade carriage drive (belt or closed cord loop, force-limited
  so it can't drag a hose) and **a small spade-lift actuator** (servo or linear
  actuator). Adjustable reach; no passive rail or gate.

**Total: 3 actuators.** That's one more than the earlier "2-motor" idea, traded for
fewer fragile passive parts.

### Carrier bin and station (D38)
- **Carrier bin:** a ≈8.7 L drawer at the rear (220 × 260 × 160 mm in CAD) on two rails,
  held by a **gravity latch**. Lower bin = lower robot (about 1:1).
- **Station:** next to the household waste cart (unmodified). The robot backs in, a fixed
  bar lifts the latch, the bin slides out onto the station's forks, the robot pulls
  forward. One **mains-powered linear actuator** lifts the forks up two posts beside the
  cart and tips the bin ≈135° onto a spill lip over the rim, then brings it back; the
  robot reverses in and the bin latches. Still to solve: **opening the cart's lid** (e.g.
  a roller on the fork carriage that pushes the lid up as the bin rises and lets it fall
  shut on the way down) and letting the cart **roll out on collection day** and go back
  in the same place (wheel stops).

### Chassis (V4) — separate design, built once
Target ≈40 kg gross, holds on 25°, **fail-safe brake** (worm drive or a brake that
engages when unpowered), wheels running on cleared ground where possible, low
centre of mass. Proposed (D37, drive still open D17): two big (≈10 in) drive wheels on
one axle plus four casters, round body, turns in place. No mecanum/omni wheels (turf and
slope). The V2 frame is a test fixture, not the chassis; the modules bolt to
a standard mount that the V4 chassis provides.

## Build path

| Step | What | Cost | Proves |
|---|---|---|---|
| **V0** | Cardboard / scrap-wood 2D mockup with the real tray and spade | ≈ $0 | tip arc and return, packaging length and height, spade geometry and coupling |
| **V1** | **Motion rig, by hand** (D39): the compact layout on a 2×2 + plywood frame on the real wheels and casters; every motor replaced by a hand pull with a luggage scale | small; parts list after V0 | every motorized motion without a motor: tray lift, cam tip into the bin and gravity return, spade reach/pull/lift, bin out and back in, station lift and tip; force for each motor; clearances at real heights |
| **V2** | Pickup on real turf with the V1 rig, by hand (optional: the owner's hand technique already works) | ≈ $0 | lip seal incl. a 20 mm shimmed foot, downforce, compliance, infill, hoses |
| **V3** | V2 + 3 actuators + simple controls | after V2 | repeatability, motor sizing confirmed |
| **V4** | Chassis + drive + brake + cameras, remote control first | separate budget | mobility, slope holding, placement accuracy |

**Don't buy anything until V0 has settled the geometry.** Parts for V0 and the V1 rig,
generated from the model: [`v1-parts-list.md`](v1-parts-list.md). V0 template: `cad/v0/`.

## Open questions for the owner

1. Does the turf have **infill** (sand or rubber granules)?
2. **Where does the tray flex** when pushed by hand (tube, push-button joints, bracket,
   tray body)? This decides how much compliance the carrier needs.
3. Which tray dimension is the **width** (front lip): 229 or 241 mm?
4. Were the tool weights measured **with or without** handles?
5. The **spade's socket angle** to its blade.
6. The waste cart: **rim height, lid hinge side**, and where it stands (the station goes
   beside it).
