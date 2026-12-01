# Current Design — single source of truth

> **Read this first.** Where any other doc disagrees, this one wins. Updated
> 2026-12-01 after [`design-review.md`](design-review.md). Everything here is
> provisional until the V0 mockup and V1 tests confirm it. Requirements and
> history: [`project-brief.md`](project-brief.md), [`decisions.md`](decisions.md) (D35 adopts this design).
> The 2-motor CAD concept in [`cad-models.md`](cad-models.md) (D33) is superseded here;
> its CAD confirmed the tip-geometry problem (D34).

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
5. Tray lifts and tips back into the hopper, then comes back down.

## Layout

Under-body ("center") layout: tools work in a bay **between the wheels**, below a
low body. Battery and water tank sit **low, beside the bay**, not above it.
Hopper at the rear. Camera looking ahead **plus a downward camera over the bay**.

## Modules

### Tray module
- **Tool attachment:** a short 1 in aluminum tube stub with a push-pin hole plugs
  into the tray's own socket. The original handles stay untouched (D2) and the
  height stays low.
- **Lift:** parallelogram linkage with **paired links** (one each side), so the tray
  rises and falls without changing angle.
- **Compliance:** the tray carrier sits on a **rubber-bushed pivot** allowing about
  ±5° of roll and pitch, biased lip-down, so the lip follows the ground under the
  body instead of following the body.
- **Ground contact:** gravity plus washers for testing; constant-force spring later
  if weight matters. The actuator never pushes down.
- **Tip / return:** a fixed **cam slot** plus a follower pin drives the tray's tilt
  as a function of lift height, both ways. Near the top it tips ≈120–150° to
  empty; lowering brings it back. No latch.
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

### Hopper and station
Hopper at the rear with a lid, on a hinge with a **gravity latch**. The station's
fixed bar releases the latch and tips it into a can below the level pad's downhill
edge; a second bar or spring returns it.

### Chassis (V4) — separate design, built once
Target ≈40 kg gross, holds on 25°, **fail-safe brake** (worm drive or a brake that
engages when unpowered), wheels running on cleared ground where possible, low
centre of mass. The V2 frame is a test fixture, not the chassis; the modules bolt to
a standard mount that the V4 chassis provides.

## Build path

| Step | What | Cost | Proves |
|---|---|---|---|
| **V0** | Cardboard / scrap-wood 2D mockup with the real tray and spade | ≈ $0 | tip arc and return, packaging length and height, spade geometry and coupling |
| **V1** | Tray module in aluminum on a 2×4 stand; scoop by hand | small; parts list after V0 | lip seal on real turf incl. a 20 mm shimmed foot, downforce, compliance, cam tip |
| **V2** | Tray + spade modules on a test frame, operated by hand | after V1 | full pickup sequence, forces (luggage scale), infill pickup, hose behaviour |
| **V3** | V2 + 3 actuators + simple controls | after V2 | repeatability, motor sizing confirmed |
| **V4** | Chassis + drive + brake + cameras, remote control first | separate budget | mobility, slope holding, placement accuracy |

**Don't buy anything until V0 has settled the geometry.** The earlier parts list is
withdrawn.

## Open questions for the owner

1. Does the turf have **infill** (sand or rubber granules)?
2. **Where does the tray flex** when pushed by hand (tube, push-button joints, bracket,
   tray body)? This decides how much compliance the carrier needs.
3. Which tray dimension is the **width** (front lip): 229 or 241 mm?
4. Were the tool weights measured **with or without** handles?
5. The **spade's socket angle** to its blade.
