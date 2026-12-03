# Parts list — V0 cardboard mockup and V1 motion rig

> **Generated** by `cad/scripts/v1_parts_list.py` from `cad/v1-motion-rig.FCStd` — re-run it after
> changing the model; don't edit by hand. **All sizes are provisional** (most come from listing
> values and design choices, not measurements). Per [`current-design.md`](current-design.md):
> **build V0 first and only buy the V1 parts once V0 has settled the geometry.** No prices: they
> would be guesses. Already owned: the Pawler tray and spade.

## V0 — cardboard mockup (≈ $0)

| Qty | Item | Notes |
|---|---|---|
| 1 | Template, printed at 100 % | `cad/v0/v0-template_letter-tiles.pdf` (21 Letter pages) or `v0-template_full-size.pdf` (one sheet, print shop) |
| 1 | Cardboard sheet ≥ 1200 × 800 mm | backboard (an appliance box opened flat) |
| 1 | Stiff cardboard ≈ 400 × 250 mm, 2 layers | tray piece; spade piece from scraps |
| 2 | 1/4 in bolts ≈ 1 in long + 4 washers + 2 nuts (or paper fasteners) | pivot and follower |
| — | Glue stick / tape, box cutter, ruler | |

## V1 — motion rig, by hand

### Frame (wood)

| Qty | Item | Cut length (mm) | Notes |
|---|---|---|---|
| 1 | 2×2 (1.5 × 1.5 in actual): Side rail R | 735 | |
| 1 | 2×2 (1.5 × 1.5 in actual): Side rail L, rear of the cam plate | 190 | |
| 1 | 2×2 (1.5 × 1.5 in actual): Side rail L, front of the cam plate | 425 | |
| 4 | 2×2 (1.5 × 1.5 in actual): Corner post | 540 | |
| 1 | 2×2 (1.5 × 1.5 in actual): Front cross member | 315 | |
| 2 | 2×2 (1.5 × 1.5 in actual): Cross member under the bin rails | 315 | |
| **2** | **2×2 × 8 ft boards** to cut the above | | first-fit with 3 mm kerf |
| 1 | ½ in plywood deck | 735 × 390 | lift rods, spade lift cord and lift cords pass through it (drill / slot on assembly) |
| 1 | ¼ in plywood (or 6 mm aluminum) **cam plate** | 130 × 660 | slot cut to the template: print the cam slot from V0 1:1 and glue it on |
| — | Corner brackets, wood screws | | |

### Lift, tilt and spade mechanism

| Qty | Item | Size (mm) | Notes |
|---|---|---|---|
| 2 | Stainless rod, 12 mm, **lift rods** | 690 long | D28 |
| 2 | Stainless rod, 12 mm, **spade rails** | 230 long | |
| 2 | Stainless rod, 8 mm, **spade vertical guides** | 120 long | |
| 4 | Plastic plain bushing for 12 mm rod (flanged) | | 2 lift carriage, 2 spade carriage (D28) |
| 2 | Plastic plain bushing for 8 mm rod | | spade lift |
| 2 + 2 | HDPE or hardwood blocks | 30 × 30 × 42; 30 × 24 × 24 | lift carriage blocks; spade rail blocks (drill for the bushings) |
| 1 | Aluminum flat bar 1 × ¼ in | 750 total | 2 yoke arms 110, yoke crossbar 260, cam arm 70, spade crossbar 160 |
| 1 | Aluminum tube 1 in OD | 200 total | tray stub 80 + spade stub 60. **Check the OD fits both tool sockets** (measurements.md §1, §3) |
| 2 | Spring snap buttons for 1 in tube | | push-pin into each tool socket; size to the socket hole |
| 1 | Rubber-bonded isolator mount ≈ 30 dia × 25, M6 studs | | ±5° compliance (D35) |
| 3 | ¼-20 shoulder bolts (or bolts + nylon spacers), nuts, washers | | 2 pivot pins, 1 follower pin |
| — | Assorted ¼-20 / M6 bolts, nuts, washers | | |

### Carrier bin

| Qty | Item | Size (mm) | Notes |
|---|---|---|---|
| 1 | Plastic tub, open top | ≈ 220 × 260 × 160 | any tub near this size; then put its real size in `bin_l/w/h` and re-run (height drives the robot's height ≈1:1) |
| 2 | Aluminum angle ¾ in | 230 long | bin rails |
| 1 | Small gravity gate latch | | holds the bin in; the station bar lifts it |

### Wheels

| Qty | Item | Notes |
|---|---|---|
| 2 | 10 in wheels (pneumatic or flat-free foam), ≈ 65 mm wide | **stub axles** bolted to the side rails — no through-axle, the tray passes between the wheels |
| 2 | Stub axle bolts + brackets to match the wheel hubs | |
| 4 | 3 in swivel plate casters | under the side rails |

### Hand inputs and measuring (where the motors will go)

| Qty | Item | Notes |
|---|---|---|
| 1 | Digital luggage scale (hanging) | reads the force each motor will need |
| ≈4 m | 2–3 mm braided cord | 2 lift cords, spade lift cord |
| 1 | 1 in dowel, 360 long | lift T-handle |
| 1 | 1 in dowel, 240 long + 2 rods | spade push handle |
| 1 | Knob or toggle | spade lift |
| ≈300 g | Gravel or kibble in a bag | stand-in load |

### Station (test by hand; wood for now)

| Qty | Item | Size (mm) | Notes |
|---|---|---|---|
| 2 | 2×4 posts | 1100 | sized for a cart rim at 1000 mm — **measure your cart** (`can_h`) |
| 2 | 2×4 feet | 400 | |
| 1 | ½ in plywood, fork carriage + forks | ≈ 260 × 320 | |
| 1 | Sheet aluminum or plastic, spill lip | 150 × 250 | |
| 2 | ½ in bolts + bushings | | tip pins |
| 1 | Rope + 2 pulleys | | lift the forks by hand (the mains actuator comes later) |

## Not yet (V3, after the rig has measured the forces)

Tray lift actuator, spade carriage drive, spade lift actuator, station actuator, battery, controls. Sized from the luggage-scale readings on the rig.
