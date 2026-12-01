# Washing (Phase 5) — Notes and Test Plan

> Status: early. No pump chosen. Results here decide pump type, tank size,
> battery size and therefore chassis payload.

## Baseline (owner, 2026-12-01)

| Method | Result |
|---|---|
| Garden hose + enzyme turf cleaner | **Does not remove dried smears.** May work while waste is still wet. |
| RYOBI RY141803 corded electric pressure washer (1800 psi, 1.2 GPM per product name), yellow nozzle (normally 15°) | **Works.** This is the current known-good method. |

Home Depot listing: https://www.homedepot.com/p/337573919

### Owner technique (2026-12-01)

- Normal working distance with the yellow nozzle: **4–6 in (100–150 mm)**.
- Stubborn, dried smears: **about 1 in (25 mm)**.
- **The spray must keep moving.** Held in one spot, it digs holes in the turf.

So the robot needs: close, **fixed** nozzle height, and **continuous motion** with a
minimum speed (no dwell). A robot can hold height and speed more consistently than
a person, which may let a smaller pump do the job.

### What the baseline implies

- 1.2 GPM ≈ 4.5 L/min. 5–10 s per smear ≈ 0.4–0.75 L per smear (estimate; to be
  timed). A 5 L tank ≈ 7–12 smears between refills.
- A corded washer of this class draws on the order of 1.5 kW. Running that from a
  battery is possible but drives battery size, cost and weight. Cheaper options
  must be ruled out first.

## Cheaper strategies to test

1. **Soak, then wash.** Rehydrate dried smears (water or enzyme cleaner), wait,
   then wash at low pressure. Costs only software: wet on the first pass, wash on
   a later pass.
2. **Wash while fresh.** Wash immediately after scooping; supports the daily-run
   goal.
3. **Close, fixed nozzle distance.** Impact pressure falls off quickly with
   distance; a robot can hold the nozzle close and consistent, so a lower-pressure
   pump may match a hand-held washer.

## Delivery options

| Option | How it meets "close, fixed height, always moving" | Concerns |
|---|---|---|
| Pressure-washer surface cleaner — **not for smear removal** (owner: doesn't help enough on dried smears) but **good at removing smell**: keep as a separate later attachment / compartment for a final deodorizing wash | Hood holds nozzles at a fixed height; water-driven spinning bar never dwells; hood + brush skirt is the splash guard; off the shelf | Needs pressure-washer pressure and flow → pressure-washer pump and larger battery; check nozzle height suits turf |
| **Single nozzle on the scraper slide carriage (leading option)** | Slide gives back-and-forth motion; floating scraper arm keeps height constant; no extra actuator | Water and grime on the slide; less proven; one nozzle covers a narrow band |
| Robot drives slowly with a fixed nozzle bar | Simple | Drive speed control at very low speed on a slope; uneven height over bumps |

## Tests (owner's existing equipment, no purchases)

| # | Test | Record |
|---|---|---|
| W1 | Soak a dried smear (water, then water + enzyme), wait 5 and 10 min, then garden-hose jet | clean? which soak time? |
| W2 | RYOBI with green (25°) and white (40°) nozzles at normal distance | clean? |
| W3 | RYOBI yellow nozzle: increase distance until it stops working | max working distance (cm) |
| W6 | At ~1 in, keep the spray moving: fastest speed that still cleans a stubborn smear, and slowest before turf damage | safe speed range (e.g. seconds to cross 30 cm) |
| W7 | Green (25°) and white (40°) nozzles at ~1 in, moving | does a gentler spray work close up? |
| W4 | Time trigger-on per typical smear with the working setup | seconds → litres (× 4.5 L/min) |
| W5 | Inspect turf fibers and infill after each test | any damage? |

## Pump options (decide after W1–W5)

| Option | When it fits |
|---|---|
| 12 V diaphragm pump (RV / sprayer type, low pressure) | W1 or W2 succeed |
| Cordless "power cleaner" / battery pressure-washer pump | moderate pressure needed |
| Battery-powered pressure-washer pump at ~1,000+ psi, bigger battery | only W3 at close range works |

Common to all: soap premixed in the tank, splash guard (hood with brush skirt),
wet components physically separated from battery and electronics.
