# Project Brief — Autonomous Dog Waste Collection and Cleaning Robot

> **Status: working draft.** This brief came out of an early brainstorming
> conversation. Nothing in it is final; treat every number as provisional until
> it is measured or tested. Decisions that *have* been made are recorded in
> [`decisions.md`](decisions.md).

## 1. Project Overview

We are developing an affordable autonomous outdoor robot that collects dog waste
and cleans residual waste from the ground — an outdoor robotic vacuum and mop,
specifically designed for dog waste.

The primary objective is to automate a household chore. Commercialization is a
potential future opportunity, but the project must be worthwhile even if we
never sell a single unit.

The owner has a background in software engineering, computers, electronics, and
general engineering, but limited experience with robotics, mechanical
fabrication, and CAD.

We use FreeCAD for mechanical design and GitHub for version control,
documentation, CAD files, and software.

## 2. Development Philosophy and Constraints

- Keep costs as low as reasonably possible.
- Prioritize functionality over aesthetics.
- Reuse existing tools and components whenever possible.
- Use standard, readily available hardware.
- Avoid unnecessarily complicated mechanical systems.
- Introduce complexity only when testing demonstrates a need for it.
- Design modular components that can be repaired, replaced, and upgraded independently.
- Design prototypes that can become part of the finished robot rather than requiring complete reconstruction.

**3D printing:** the owner does not currently own a 3D printer, but is open to
buying one if it saves money overall. Do not design around 3D-printed parts by
default. Where a printed part would give a substantial cost or engineering
advantage, say so and explain why, so the purchase can be weighed.

Preferred construction materials and components:

- Aluminum tubing and flat stock.
- Sheet metal.
- Stainless steel.
- Standard nuts, bolts, and washers.
- Pipe clamps.
- Hinges and brackets.
- Drawer slides or inexpensive linear rails.
- Commercially available motors and mechanical components.
- Wood for temporary testing fixtures.

Custom components should be manufacturable with ordinary hand tools whenever possible.

## 3. Intended Operating Environment

Initial testing: the owner's residential backyard, with two dogs.

- Artificial turf.
- Uneven terrain.
- Landscaping rocks.
- Garden areas and plants.
- Hoses and other potential obstacles.
- Occasional snow and freezing temperatures.

### Operating conditions confirmed by the owner

- **Schedule:** the goal is a daily run. But if the robot is fussy or unreliable it
  will realistically run once or twice a week or less, so **a multi-day buildup is a
  normal operating condition, not an edge case** — see
  [`references/yard/turf-multiday-buildup-2026-12-01.webp`](../references/yard/turf-multiday-buildup-2026-12-01.webp).
- **Hoses:** garden hoses will lie across the turf and through the waste in normal
  use. Tidying them is not a realistic expectation, so the robot must cope with
  them: never snag, drag or damage a hose.
- **Slope:** the owner estimates the yard slopes at **about 25° (earlier ~30°), with no flat
  areas, and the surface is bumpy and uneven** (to be measured — 30° vs. 30 % grade ≈ 17° matters enormously). A level
  pad can be built for the base station.
- **Reliability and low maintenance are primary requirements.** Every failure makes
  the owner run it less often, which makes the next job harder.

The eventual robot should also support natural grass and potentially other common
residential landscaping surfaces. It should be compact enough to navigate around
landscaping without damaging plants or tearing up grass.

Stair climbing is excluded from the initial design (cost and complexity); it may
be considered for a future version.

## 4. Existing Collection Tools

Already owned:

**Pawler Dog Pooper Scooper — Rake, Spade & XL Tray set**
- Amazon ASIN B09TQ75L6R, model PWR-PET-PprScpr-RkeSpd
- https://www.amazon.com/dp/B09TQ75L6R

> Correction: the first brainstorm named the Misopily rake-and-tray set (Home
> Depot SA1128B677) by mistake. The tools actually owned are the Pawler set.

The set includes a larger metal collection tray, a rake and a spade. The handles
join with spring-loaded push-button ("push and click") tube connectors. We reuse
these tools rather than manufacture custom collection heads. Either the rake or
the spade can serve as the "scraper" in this document; which works better is a
Phase 1 test question.

What the listings say (**not measured**, see [`measurements.md`](measurements.md)):
"9\" x 9.5\" tray" (≈229 × 241 mm, which side is which not stated), "36+\"
handle", "metal and aluminum build", 3.2 lb shipping weight for the set.
**Handle tube diameter, number of handle sections, rake/spade head sizes and tray
wall height are not published and must be measured.**

### Important mechanical characteristics

The tray and its handle have some natural flexibility. When collecting by hand,
the owner applies moderate downward pressure to the tray, compressing the turf and
keeping the collection edge flush with the ground. The flex lets the tools adapt
slightly to uneven terrain, which helps keep waste from being pushed under the
collection edge.

**Preserve this flexibility.** Do not engineer a complicated spring suspension,
multi-axis gimbal, or active leveling system. First test whether the existing
handle gives enough compliance when mounted mechanically. A section of the
original handle may be kept and attached to the mechanism with standard clamps.
Do not permanently modify or shorten the handles until we understand how that
affects their flexibility.

## 5. Collection Mechanism

The mechanism should replicate how the owner uses the manual scooper.

### Collection sequence (as currently envisioned)

1. Identify the position and approximate dimensions of the waste.
2. Position the tray about 10 mm from the nearest edge of the waste.
3. Lower the tray with enough downward pressure to keep its leading edge flush with the ground.
4. Position the scraper about 20 mm beyond the opposite edge of the waste.
5. Lower the scraper.
6. Move the scraper toward the tray, transferring the waste into it.
7. Lift the tray.
8. Rotate or tilt the tray to deposit the waste into an onboard container.
9. Retract the tools before moving the robot.

### Required movements (initial concept)

- Raising, lowering, and rotating the tray.
- Raising and lowering the scraper.
- Extending and retracting the scraper horizontally.

The scraper-to-tray distance must be adjustable because waste size varies. A
maximum travel of roughly 300 mm has been discussed (not final).

Candidate mechanisms: hinges, drawer slides, linear rails, belt drives, lead
screws, geared motors — to be evaluated on cost, simplicity, contamination
resistance, reliability, and ease of fabrication. No mechanism is final.

### Collection quality

Collect without smearing waste, compressing it into the turf, pushing it under the
tray, dragging it across the yard, or damaging turf or grass. **Collection quality
matters more than speed.**

## 6. Ground Cleaning System (later phase)

Today the owner pressure-washes residue from the turf after collecting. The
eventual robot should do targeted spot cleaning.

Proposed components: refillable water reservoir, compact DC pump, adjustable spray
nozzle, tubing and fittings, water filter, electrically controlled pump or valve,
splash guard if needed.

Proposed sequence: collect → inspect with camera → identify residue → targeted
spray → re-inspect → repeat if needed.

Pressure must remove residue without damaging turf fibers, backing, or infill. A
full-size pressure washer is not necessarily required. A ~2 L reservoir and a
compact DC pump have been discussed (not final). We still need to evaluate whether
spraying spreads contamination and whether wastewater recovery is needed.

The chassis should leave room for this system's weight, power and size.

**Owner confirmation (2026-12-01):** the owner currently pressure-washes smears off
the turf after scooping. A later version should do the same job on board: a
washer with soap and a splash guard that washes the scooped areas. The chassis
must therefore be designed from the start for a substantial payload (water,
pump, soap, hopper, collection module) while staying cheaper to build than
commercial alternatives. Design notes: water dominates the payload (1 L = 1 kg),
so plan for refilling at the base station rather than one large tank; test
low-pressure washing with an enzyme turf cleaner before committing to a pump.

## 7. Mobility System

No stair climbing initially. Priorities: low cost, adequate traction, precise
positioning, low ground pressure, maneuverability around plants and obstacles,
enough payload capacity, outdoor durability.

Differential drive with two geared DC motors with encoders has been discussed;
2WD, 4WD and other inexpensive configurations should be evaluated first. Avoid
expensive commercial robotics platforms unless demonstrably cheaper than building.
Candidate to evaluate first: used hoverboard hub motors (strong, cheap, built-in
wheels and hall sensors; open-source FOC controller firmware). **Size the chassis once for the final payload (D24, target ≈ 40 kg gross on ~25°)** —
no throwaway first robot. Motor selection must account for loaded weight, wheel diameter, terrain, slopes,
collection forces, and water capacity.

## 8. Electronics and Software

Eventual hardware: onboard computer capable of computer vision, microcontroller
for low-level control if needed, cameras, motor controllers, wheel encoders,
obstacle sensors, physical emergency stop, rechargeable battery, power
distribution and protection, collection-mechanism position sensing, pump control.

Eventual software: waste detection; distinguishing waste from rocks, leaves,
sticks; estimating waste size and position; autonomous navigation; obstacle
avoidance; collection control; visual verification of pickup; residue detection;
targeted washing; battery monitoring; fault detection and recovery; safe
operation around children and pets.

The initial prototype does not need autonomous software.

## 9. Development Phases

1. **Manual mechanical collection module** — hand-operated assembly using the
   existing scoop and scraper, designed so motors can be added later without a
   redesign. Validate geometry, range of motion, ground pressure, handle
   flexibility, scraper angles, operating forces, collection quality, dumping,
   and uneven-terrain performance. Target budget ≈ $30–50.
2. **Motorized collection module** — measure real operating forces first, then
   add motors, manual electronic controls, position limits, basic safety.
3. **Mobile robot** — inexpensive chassis carrying the collection module, remote
   controlled. Validate mobility, stability, positioning, payload, collection.
4. **Autonomous operation** — cameras, sensors, vision, navigation; waste
   detection trained on real examples from this yard.
5. **Spot cleaning** — reservoir, pump, nozzle, residue detection.
6. **Advanced automation** — auto charging, auto refilling, self-cleaning,
   auto disposal, weatherproofing, stair climbing.

## 10. Budget (rough, cumulative, not commitments)

| Milestone | Estimate |
|---|---:|
| Manual collection mechanism | $30–50 |
| Motorized stationary collection mechanism | $80–150 |
| Remote-controlled mobile robot | $275–400 |
| Autonomous collection robot | $345–525 |
| Autonomous collection and washing robot | $405–610 |

Preferred suppliers: Home Depot, Lowe's, DFRobot, Pololu, RobotShop, Adafruit.
Avoid overpriced kits, counterfeit electronics, unnecessary specialty hardware.

## 11. CAD Requirements

FreeCAD, editable and parametric. The model should:

- Represent actual purchasable hardware.
- Use metric dimensions internally.
- Include the existing scoop and scraper.
- Include mounting hardware and fasteners.
- Show the full range of motion.
- Allow adjustment of important dimensions.
- Reveal collisions and interference.
- Provide for future motor mounting.
- Allow the collection module to attach to a future mobile chassis.
- Produce dimensioned drawings.
- Support generating a complete bill of materials.

**Never invent dimensions for existing physical components and present them as
measured.** Use clearly labeled provisional parameters until measurements exist.
No custom 3D-printed parts by default.

## 12. Repository Organization

See the [README](../README.md).

## 13. Immediate Assignment

Don't design the whole robot at once. Start with the manual collection mechanism:

1. Review the existing scooper design and collection requirements.
2. Identify the physical measurements needed.
3. Evaluate simple mechanical configurations using standard hardware.
4. Explain the pros and cons of each.
5. Recommend the simplest affordable configuration.
6. Create a parametric FreeCAD assembly.
7. Demonstrate the collection sequence and range of motion.
8. Generate a complete bill of materials with dimensions and quantities.
9. Provide assembly and testing instructions.
10. Identify how the mechanism can later be motorized.

Don't recommend buying components until the configuration and key dimensions are
established. Act as an engineering collaborator: challenge assumptions, flag
mechanical problems, avoid overengineering. The goal is a practical, affordable,
working robot — not just an attractive CAD model.

Steps 1–5 and 10 are drafted in
[`phase1-collection-mechanism.md`](phase1-collection-mechanism.md).
