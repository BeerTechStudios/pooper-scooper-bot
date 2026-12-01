# Decision Log

Record decisions here as they are made, with the reason. Mark each as
**Decided**, **Provisional** (working assumption, revisit after testing) or
**Open**.

| # | Date | Status | Decision | Reason |
|---|---|---|---|---|
| D1 | 2026-12-01 | Decided | Start with Phase 1 (manual collection module) only | Brief §13 |
| D2 | 2026-12-01 | Decided | Reuse the owned Pawler tray, rake and spade (ASIN B09TQ75L6R); do not cut handles yet. (Brief originally named the Misopily set by mistake.) | Brief §4, owner |
| D3 | 2026-12-01 | Decided | No 3D printer for now; owner open to buying one if it saves money. Flag where printing helps, with reasons | Owner |
| D4 | 2026-12-01 | Superseded by D25 | Concept A: floating head on one pivot, scraper slide mounted on the tray arm | Avoids dump collision; one module; see phase1 doc §3 |
| D5 | 2026-12-01 | Provisional | Ground pressure from gravity + bolt-on weights; actuators lift only (lost motion) | Terrain following without springs or suspension |
| D6 | 2026-12-01 | Provisional (revised by D25) | Tray lift and dump are one rotation — now a short-radius tip back into an internal hopper, not an over-the-top swing | Saves an actuator |
| D7 | 2026-12-01 | Open | Clamshell (concept C) worth a quick mockup before committing | Cheapest if it works on turf |
| D8 | 2026-12-01 | Decided | FreeCAD for CAD, metric internally; real hardware modeled at its actual size (inch hardware converted to mm) | Brief §11 |
| D9 | 2026-12-01 | Open | Rake vs. spade as the scraper tool | Yard photo shows many 2–4 cm fragments that may slip between rake teeth; test both in Phase 1 (T4) |
| D10 | 2026-12-01 | Provisional | Support both strip sweeping (dense buildup) and single-pile pickup (isolated piles) with the same mechanism | Owner targets daily runs but expects multi-day buildup to be common. See phase1 doc §2.10 |
| D11 | 2026-12-01 | Decided | Hoses on the turf are a permanent operating condition; the robot must tolerate them | Owner: tidying hoses is not a realistic expectation |
| D12 | 2026-12-01 | Decided | Reliability and low maintenance rank above speed and features | An unreliable robot gets run less often, so it faces harder buildup |
| D13 | 2026-12-01 | Provisional | Robot carries a small onboard hopper and empties it into a stationary bin (base station); hopper sized for a typical daily run, buildup days make extra trips | Lighter, smaller robot; owner empties one bin occasionally; station can later host charging and water refill. Candidate: passive tipping (fixed bar at the station tips the hopper when the robot backs in), no extra actuator |
| D14 | 2026-12-01 | Decided | Later version includes on-board washing (water, pump, soap, splash guard); chassis must carry that payload from the start | Owner pressure-washes smears today; wants the robot to do it |
| D15 | 2026-12-01 | Open | Washing approach: cordless power cleaner, 12 V diaphragm pump, or higher-pressure pump; premixed soap in tank | Owner test: garden hose + enzyme does NOT remove dried smears; RYOBI 1800 psi / 1.2 GPM with 15° nozzle does. Next: soak-then-wash, wider nozzles, distance tests — see washing-notes.md |
| D16 | 2026-12-01 | Open | Water supply: small tank refilled at the base station vs. one large tank | Water dominates payload; station already planned (D13) |
| D17 | 2026-12-01 | Open | Drive: used hoverboard hub motors (first candidate) vs. geared DC motors vs. wheelchair motors | Hoverboard motors are cheap and carry an adult's weight; concerns: small wheels vs. hoses, coarse encoders, used battery safety |
| D18 | 2026-12-01 | Provisional | Design for ~25° slope (owner working estimate; earlier ~30°) on a bumpy, uneven surface, no flat areas | Drives traction, tip stability, braking, drive choice and every Phase 1 test |
| D19 | 2026-12-01 | Provisional | Base station sits on a level pad the robot drives fully onto, with a gentle ramp edge; hopper empties while level | Simpler and more reliable than a hopper that must dump at any slope angle |
| D20 | 2026-12-01 | Decided | Loss of power must never let the robot roll: drive must hold or brake when unpowered | Safety on a steep slope with children and pets |
| D21 | 2026-12-01 | Open | Wash delivery: targeted single nozzle (leading: on the scraper slide carriage) vs. fixed nozzle bar. Surface cleaner ruled out — owner has used one and it doesn't help enough | Owner: 4–6 in normally, ~1 in for stubborn smears, spray must keep moving or it holes the turf. See washing-notes.md |
| D22 | 2026-12-01 | Decided | Surface cleaner = later accessory (own compartment) for smell removal, not primary smear removal | Owner experience |
| D23 | 2026-12-01 | Decided | Buy Phase 1 test-rig parts before CAD, if ≤ $100; rig is adjustable (rows of holes, bolted) so it can find the geometry | Owner request; parts are cheap and generic; only handle OD blocks the order |
| D24 | 2026-12-01 | Provisional | Build the chassis once, sized for the final payload (washing, soap, surface cleaner, hopper, collection module, larger battery). Design target ≈ 40 kg gross, climbing and holding on ~25° bumpy slope | Owner: don't build a first robot that's too weak and have to buy a second. Rough budget: frame 8–10, collection 3–4, waste ≤3, water 5, pump/soap/surface cleaner 3–4, battery/electronics 4–6 kg ≈ 26–32 kg (estimates) |
| D25 | 2026-12-01 | Provisional | Center / under-body layout (concept E): tray, spade and slide under the body between the wheels, inside a skirt; tray tips back into an internal rear hopper; hopper tips into the station trash can via a fixed bar, can placed below the pad's downhill edge | Owner: large sweeping motions are unsafe unsupervised. Safer, lower center of mass on the slope, compact, sheltered. Costs: no camera view during pickup, ≥ ~100 mm ground clearance, service access |
| D26 | 2026-12-01 | Decided | No vacuum for primary pickup | Removes turf infill, clogs/smears with soft waste, contaminated exhaust, power-hungry, picks up gravel and debris |
| D27 | 2026-12-01 | Provisional | Motion spec copies the owner's hand technique: tray and scraper drop straight down on vertical drawer slides (gravity, lift-only), scraper stays vertical while pinching on a horizontal slide, scraper lifts then retreats, tray dump is a passive tip at the top of its lift. 3 actuators | Owner technique; vertical slides give straight-down motion and constant angles cheaply; keeps handle flex |
| D28 | 2026-12-01 | Provisional | Drawer slides for testing only; permanent linear guides = plastic plain bushings on stainless rods | Ball-bearing slides trap grit and lose grease when hosed; plain bushings tolerate dirt and washing |
| D29 | 2026-12-01 | Provisional | Scraper uses two parallel slides spaced apart; tray test uses one | Scraper contact force acts far below the slide → twisting moment → racking/binding on a single slide. Slides come in pairs, so no added cost |
| D30 | 2026-12-01 | Provisional | Downforce: washers for testing (to measure the exact force), then a constant-force spring if weight matters; the actuator never pushes down | Actuated push-down defeats terrain following unless force-controlled; 0.7–1.4 kg is ~2–3 % of a ~40 kg robot; constant-force spring gives near-constant force over the stroke at almost no weight. Handle flex is compliance, not a force source |
