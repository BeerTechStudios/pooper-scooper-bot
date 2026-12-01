# Washing (Phase 5) — Notes and Test Plan

> Status: early. No pump chosen. Results here decide pump type, tank size,
> battery size and therefore chassis payload.

## Baseline (owner, 2026-12-01)

| Method | Result |
|---|---|
| Garden hose + enzyme turf cleaner | **Does not remove dried smears.** May work while waste is still wet. |
| RYOBI RY141803 corded electric pressure washer (1800 psi, 1.2 GPM per product name), yellow nozzle (normally 15°) | **Works.** This is the current known-good method. |

Home Depot listing: https://www.homedepot.com/p/337573919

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

## Tests (owner's existing equipment, no purchases)

| # | Test | Record |
|---|---|---|
| W1 | Soak a dried smear (water, then water + enzyme), wait 5 and 10 min, then garden-hose jet | clean? which soak time? |
| W2 | RYOBI with green (25°) and white (40°) nozzles at normal distance | clean? |
| W3 | RYOBI yellow nozzle: increase distance until it stops working | max working distance (cm) |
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
