# Design Review — V1 → V4 → Product (2026-12-01)

> Two passes merged: a walk-through by the design author and an independent
> adversarial review that read the repo cold. Numbers marked ≈ are rough
> estimates. Fixes adopted here are reflected in [`current-design.md`](current-design.md).
> Severity: **B** blocker, **M** major, **m** minor.

## Findings

| # | Sev | Bites in | Problem | Fix / test |
|---|---|---|---|---|
| 1 | B | V2 | **A parallelogram can't tip the tray.** D32 (constant angle) contradicts D27 (passive tip at the top of the lift). A plain stop can't rotate a fixed-angle linkage, and the dump (≈120–150°) goes over-centre so the tray wouldn't come back down. The tip latch would also have to resist the spade's push and 25° of uphill pitch, both of which push the tray toward its tip direction. | Replace "stop" with a **cam slot**: a fixed slotted plate plus a follower pin on the tray carrier, so the tilt is driven both ways as a function of lift height (passive, positive return). Settle by mockup: cardboard/wood with the real tray. |
| 2 | B | V2 | **Packaging doesn't fit.** Length ≈ spade zone 250–300 + tray 241 + hopper 150–200 ≈ 650–740 mm, more than the 600 mm box. The uncut 305 mm handle bar plus the tray sweeps ≈400–450 mm when tipping, and puts the lift ≈550–650 mm high (tall box, high centre of mass). Spade slides above the tray collide with the lift and tip (concept B's problem again). | Plug a **short 1 in tube stub with a push-pin hole** into the tray and spade sockets instead of the original bars (originals untouched, D2). Mount the spade slides outboard of the 229 mm tray. Do a 2D cardboard/CAD layout before V2. |
| 3 | B | V4 | **A rigid tray follows the body, not the ground.** A 20 mm bump under one wheel ≈2.3° pitch → ≈10 mm gap at the lip; the same in roll opens ≈10 mm at one corner. 2–4 cm fragments go under. V1/V2 stands hide this because they're level. D32 over-corrected: flipping only has to be stopped in one direction. | **Limited, sprung roll and pitch** at the tray carrier (rubber-bushed pivot, ±5°), biased lip-down. Test: shim one foot of the rig 20 mm and run the card test (T3). |
| 4 | B | V4 / product | **No credible unsupervised-safety plan.** A skirt reaching the ground contradicts ≥100 mm clearance and driving over waste; without one, fingers and paws fit underneath. Linkages are shear points. 40 kg on 25° pulls ≈166 N downhill (≈7 N·m per wheel to hold), and hoverboard motors have no holding brake (D17 vs. D20). High-pressure washing is an injection and eye hazard. | Operating rule **"nobody in the yard while it runs"** until mitigations exist: bumpers, e-stop, fail-safe brake, current-limited low-force mechanism motions, a pressure cap for washing. |
| 5 | M | V2 | **The spade parallelogram couples drag into vertical force** (≈F·tanφ). A 10 N push at 20° ≈ 3.6 N up vs. ≈4.4 N of spade weight → it rides over the pile, or digs in. Terrain float swings φ by ±11° on short links. | Links near horizontal and long, angled so drag pushes slightly down; or a **vertical guide (plastic bushings on rods, D28)**, which has no coupling. Compare both in the V2 mockup with a luggage scale. |
| 6 | M | V2 | **The passive rail needs a one-way gate,** which fouls with grit and ice. A fixed drop point removes the adjustable reach (brief §5). The spade drops blind from ≈100 mm onto whatever is there. | **Drop the rail. Give the spade lift its own small actuator** (servo or linear actuator): 3 motors, not 2, but fewer fragile passive parts, adjustable reach, controlled lowering. |
| 7 | M | V4 | **The rear hopper can open itself.** Hinged at its bottom rear, loaded, it tips at ≈34°; facing uphill is 25° before bumps and braking. At the station it goes over-centre and won't come back. | **Gravity latch** that the station bar releases, plus a positive return (a second bar or a spring). |
| 8 | M | V4 | **Wheels drive through the buildup,** smearing fragments (brief §5). Skid steer scrubs turf and infill on the slope. | Path planning so the wheels run on cleared ground; choose the drive layout with this in mind. Test with the V4 base. |
| 9 | M | V2+ | **The spade drags infill into the tray** — the same reason the vacuum was rejected. | Ask: does the turf have infill (sand/rubber)? Test: 50 strokes, weigh what collects. |
| 10 | M | V3 | **A cord winch goes slack** when the tray rests on the ground (lift-only), so it unwinds or tangles. The tip end needs a limit switch. | Use a **12 V linear actuator** (built-in limit switches) driving through a slotted lost-motion link instead of a cord. |
| 11 | M | V4 | **Mass and centre of mass vs. the box.** The tools take the whole floor, so the 40 kg payload stacks above them. Side-tip limit at 25° ≈ centre of mass below ≈470 mm. It's unclear whether the V2 frame becomes the V4 chassis (D24 says build once). | Battery and water low **beside** the pickup bay, between the wheels, not above it. Decide now: the V2 frame is a test fixture; the V4 chassis is designed separately around a module mount. |
| 12 | M | V4 | **Washing nozzle height drifts** with the body (±20–30 mm on bumps) against a 25–150 mm working distance; matching the owner's washer is ≈1.5 kW. D21 still refers to a "floating scraper arm". | Nozzle on its own ground-following carrier; size washing after tests W1–W7. |
| 13 | M | V4 | **Placement accuracy.** The camera can't see under the body; dead-reckoning ≈400 mm on slipping turf ≈20–40 mm error vs. ≈±40 mm of room. | **Add a cheap downward camera** under the body (behind a hose-cleanable window, with an LED). |
| 14 | M | product | **Consumer tools aren't machine parts.** Socket brackets, push-buttons and drawer slides would see ≈18k cycles a year. A product can't depend on an Amazon scooper; a custom tray needs tooling. Plus battery/washer certification, a vision dataset from one yard, natural grass. | Fine for the prototype. A product needs its own tray/spade design and a certification plan; out of scope for now. |
| 15 | M | all | **Budget.** The Phase 1 parts list ($104–180) breaks D23 (≤ $100) and lists parts for superseded concepts. A braked, slope-capable 40 kg robot with vision and washing will likely be ≈2× the brief's $405–610. | Superseded list withdrawn. Rebudget after the mockup. |
| 16 | M | V1 | **Test order.** V1 tests tray seal, which the owner already achieves by hand. The riskiest unknowns are tip/return, packaging, spade coupling, and compliance on uneven ground. | New **V0: cardboard/wood mockup** (≈$0) of tip, packaging and spade geometry before any purchase. |
| 17 | m | — | Across the slope ≈0.42 × weight acts sideways on single-plane links (use paired links). Sticky waste may stay in a passively tipped tray. Hopper needs a lid (rain, smell). A 135 mm spade leaves ≈47 mm each side of the tray unswept. Spade socket angle unmeasured. | Note for V2 design. |

## Process mistakes (design author)

- **Accepted contradictory decisions** (D27 passive tip, D32 rigid linkage) without
  checking them against each other.
- **Optimised motor count over reliability:** "2 motors" was bought with passive
  gates and cords that are worse for maintenance than one cheap servo.
- **Conceded "camera can't see under" too easily** instead of adding a camera.
- **Left superseded content in the docs,** which the CAD session then built from
  (it was still modelling concept A).
- **Priced and pushed purchases** before the geometry was checked.

## Stale / contradictory docs (fixed by banners and current-design.md)

phase1-collection-mechanism.md (concept A in §1, 2.2, 2.3, 4, 5, 6, 7; §3.2 vertical
slides and 3 actuators; §2.11 mixed 30°/25°), phase1-test-rig-bom.md (superseded parts,
over budget), phase1-build-and-test.md (concept A), decisions.md (D25 skirt vs.
clearance, D29 tray slide, D30 vs. D5 overlap, D32 vs. brief §4, D28 not applied, D17
vs. D20), project-brief.md §5 and §10 (rotate tray, 10 mm placement, budgets).
