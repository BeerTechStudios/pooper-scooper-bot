# Phase 1 — Manual Collection Mechanism: Review and Recommendation

> ⚠ **Partly superseded.** For the current design read [`current-design.md`](current-design.md) and the [`design-review.md`](design-review.md). This file is kept for history and reasoning.

> **Update 2026-12-01 — layout changed (D25).** At the owner's challenge, the
> recommended packaging is now the **center / under-body layout (concept E,
> §3.1)**. The physics principles below (gravity contact, lift-only actuation,
> floating hinged scraper, drawer-slide sweep, clamped handles) all still apply;
> the long over-the-top arm swing (concept A's packaging) does not.

> **Status: proposal.** Nothing here has been built, measured or tested. All
> dimensions are provisional until [`measurements.md`](measurements.md) is filled in.
> Covers brief §13 steps 1–5 and 10. CAD (step 6–7), BOM (step 8) and assembly
> instructions (step 9) come after measurements.

## 1. Summary

**Recommended concept: one floating "collection head" on a single pivot.**

- The tray hangs from an arm that pivots behind it. Lifting the arm tilts the tray
  back (waste stays in); continuing the swing up and over the top inverts the tray
  over a bin behind the pivot. **Lift and dump become one motion.**
- The scraper rides on a drawer slide mounted **on the tray arm**, so the whole
  head moves as one unit and never collides with itself during the dump.
- The scraper hangs from a hinge on the slide carriage and rests on the ground
  under its own weight.
- **Gravity supplies the ground pressure; actuators only lift.** Downforce is set
  with bolt-on weights, not springs. This is what gives terrain-following without
  a suspension or gimbal.

Three movements, as in the brief, but each is simple: arm angle (1 pivot),
scraper extension (1 drawer slide), scraper lift (1 hinge). The head attaches to
the future chassis at one pivot axis, so it stays a self-contained module.

## 2. Assumptions worth challenging

### 2.1 Don't push the tray down with the mechanism — let it rest

By hand, you push down. A motor that *positions* the tray can't copy that: where
the ground rises, it drives the edge into the turf; where it dips, the edge lifts
and waste goes underneath.

Instead, the arm is **free to fall** onto the ground and rests there under its own
weight plus adjustable weights (washers, a steel bar). The lift linkage has
**lost motion** (a slot or a cord) so it can pull the arm up but can never push it
down. Result:

- Ground pressure is constant and repeatable regardless of terrain height.
- Downforce is tuned with a wrench, no springs to size.
- A future motor can't damage the turf or stall against the ground.
- It satisfies the brief's "no complicated suspension" rule.

The handle's own flex still provides side-to-side compliance (one corner of the
tray lip higher than the other), which the pivot doesn't. **Keep it and test it.**

### 2.2 "Raise, lower and rotate the tray" is probably one motion, not two

With the pivot behind the tray, raising the arm tilts the tray backward, which
keeps waste in it while lifting. Swinging past vertical (roughly 150–180°, to be
confirmed in CAD) turns the open mouth downward over a bin behind the pivot. A
second, independent tray-tilt axis is only needed if testing shows the tray must
lift *without* tilting. Saving a degree of freedom saves a motor, a driver, a
sensor and a failure mode.

### 2.3 An overhead scraper rail collides with the dump

If the scraper slide is fixed to the frame above the tray, the tray swings
through it when dumping. Options are to mount the scraper elsewhere (complicated
geometry) or mount it **on the tray arm** so it travels with the tray. The second
is simpler and drives the recommendation. A side benefit: during the dump, the
scraper is right there and could later help scrape the tray clean.

### 2.4 The scraper should float too

300 mm out from the tray, the ground isn't at the same height as under the tray,
and the slide tilts a few degrees as the arm follows the terrain (3° at 300 mm ≈
16 mm). A scraper held at a fixed height would miss or dig. Hanging it from a hinge
so it rests on the ground under its own weight removes the problem; a cord lifts it.

### 2.5 Sweep direction

The tray's open lip faces **away** from the robot. The scraper reaches out over
the waste, drops on the far side and pulls back toward the tray — the same "rake
toward you" motion as by hand. The robot then approaches waste head-on. Two
consequences:

- On the way out, the scraper must be lifted higher than the tallest waste.
  Lift height is a parameter (`scraper_clearance`), provisional 80 mm.
- Required slide travel ≈ tray gap + waste length + far margin + stop margin.
  With 10 + 150 + 20 + ~20 mm that is ~200 mm; the 300 mm figure leaves margin.
  Real waste sizes should be measured (see measurements.md §5).

### 2.6 10 mm placement accuracy is a Phase 4 problem — design for slop

A mobile robot guided by a camera will not reliably place the tray 10 mm from
anything. Since the scraper pushes the waste into the tray anyway, the mechanism
should tolerate a gap of 10–50 mm. Prefer stopping too far away over running the
tray into the waste. This doesn't change Phase 1 hardware, but test the larger
gaps in Phase 1 so we know the tolerance.

### 2.7 Cases this approach may not handle

Worth knowing now so they aren't surprises later:

- **Soft or loose waste**: the scraper will smear it. Phase 5 (washing) is the
  real answer; Phase 1 should note how bad it is.
- **Waste frozen to turf** in winter: the scraper may not dislodge it.
- **Waste on landscaping rocks**: the tray lip can't seal against rocks. Suggest
  limiting the first robot to turf areas.
- **Waste against walls, fences or plants**: the scraper needs room beyond the
  far edge.

### 2.8 Keep dirty parts low and moving parts high

Drawer slides and pivots hate grit and moisture. Mount the slide on top of the
arm, well above the tray; only the hinged scraper arm and the tools reach the
ground. Everything that touches waste should be aluminum or stainless and easy to
remove. The tools' push-button connectors are a gift here: keep them as
quick-release joints so the tray and scraper can come off for washing.

### 2.9 Budget sanity check

Phase 1 at $30–50 is realistic if wood is used for the test frame and the tools are
reused. Later phases look tight but plausible for DIY; the biggest risks are drive
motors with encoders (often $30–60 each from reputable suppliers) and the vision
computer. Revisit with real quotes after Phase 2.

### 2.10 Buildup and hoses are normal conditions

Reference photo: [`references/yard/turf-multiday-buildup-2026-12-01.webp`](../references/yard/turf-multiday-buildup-2026-12-01.webp).
The owner targets daily runs but expects scenes like this to be common, and hoses
will stay on the turf. Implications:

**Buildup**
- **Two modes, one mechanism.** Isolated piles: single-pile pickup. Dense areas:
  sweep in strips — lower the tray, run the scraper the full slide travel, dump,
  advance one *scraper* width (listing: rake ~152 mm, spade ~135 mm — narrower
  than the ~229 mm tray), repeat. Concept A does both; the difference is software.
- **Capacity.** One scene like the photo is many tray loads, so each dump must be
  quick and the bin must hold several days from two dogs. Bin volume should come
  from measurement (measurements.md §5), not a guess.
- **Fragments.** Many 2–4 cm pieces: the tool edge must not let small pieces slip
  under or between teeth. Another point for the spade (D9).
- **Reliability first (D12).** A robot that jams gets run less, which makes the
  next job harder. Favor fewer moving parts, open designs that shed debris, and
  parts that are easy to hose off.

- **Base station (D13).** The robot empties a small onboard hopper into a
  stationary bin instead of carrying a whole buildup. Size the hopper for a normal
  daily run; buildup days make extra trips. Preferred: the station has a fixed
  bar or ramp that tips the hopper as the robot backs in (no extra motor). Cost:
  the robot must find and align with the station, and each trip adds time and turf
  wear. In Phase 1 the "bin" behind the tray stands in for this hopper; the
  chassis (Phase 3) must leave room for it to tip.

**Hoses**
- **Lift-only actuation helps.** A tool that lands on a hose just rests on it rather
  than crushing it. But the tray can't seal over a hose, so the robot should not
  start a sweep with a hose under the tray or in the scraper's path.
- **Force-limit the scraper slide.** If the scraper catches a hose, the drive must
  stall or slip rather than drag it: a slip clutch or a cord drive that slips,
  plus motor-current sensing in Phase 2.
- **Rake teeth snag hoses; a solid spade slides over them.** Another point for the
  spade.
- **Phase 3 chassis requirement:** wheels must drive over a hose without kinking or
  dragging it. Wheel diameter and ground clearance depend on hose diameter
  (measurements.md §5).
- **Phase 4 vision requirement:** detect hoses as obstacles and as "don't sweep
  here" zones. Accept leaving waste that sits on top of a hose.

**Also seen in the photo**
- Mostly dry, crumbly waste (easy to sweep) plus a few soft, smeared piles
  (washing phase).
- Waste on gravel and against the wall: low contrast on gravel and the tray can't
  seal on rock, which supports "turf only" for the first robot.
- Snow patches: waste on snow is easy to see, but snow under the tray changes
  ground contact.

### 2.11 Slope (working estimate ~25°, bumpy surface)

Owner update: design for ~25° (earlier ~30°); the surface has bumps, dips and
blemishes everywhere. At 25°: holding still needs grip ≥ tan 25° ≈ 0.47;
side-tip needs center of mass height < half-track ÷ tan 25° (≈ 2.1 × half-track)
before any margin for bumps — keep a generous margin because a bump under one
wheel adds to the slope. Downforce ≈ weight × cos 25° ≈ 91 %.

**Bumps matter for the tray seal.** The ~229 mm tray lip must sit flush across
uneven turf. Handle flex gives some side-to-side (roll) compliance; if T3/T6 show
it's not enough, the cheapest fix is a single bolt pivot letting the tray roll a
few degrees about the arm's axis — one bolt, not a gimbal. Don't add it unless the
test shows the need. The narrower scraper (135–152 mm) conforms more easily.

**Downforce needed (owner, T2):** ≈2 lb (≈9 N), 1.5–3 lb (≈7–13 N) depending on
the spot, to make the tray flex into the local slope.

- Gravity gives a *constant* force, so set it near the top of the range (~3 lb)
  and check in T3/T6 that this doesn't dig in or crush turf where 1.5 lb suffices.
  If it doesn't, one setting covers the yard: no adjustment mechanism needed.
- In concept A the arm, slide and scraper also bear on the tray through the pivot;
  they may supply most of the 3 lb, or too much (then counterweight behind the
  pivot). The CAD model should report tray contact force vs. slide extension.
- **Where the compliance comes from decides the mount.** By hand the force acts at
  the end of a ~960 mm handle. A short clamped handle section is far stiffer
  (bending stiffness ∝ 1/L³: half the length ≈ 8× the force for the same
  deflection). If the flex is in the tube, keep a long free section between clamp
  and tray; if it's in the socket bracket, joint play or the tray body, clamp length
  doesn't matter. Find out before designing the mount (measurements.md §4).

**Measured tool weights (owner, ±0.1 lb):** tray ≈ 0.68 kg (1.5 lb), rake and
spade ≈ 0.45 kg (1.0 lb) each. The tray's own weight presses ≈ 6 N on the ground —
far less than a hand push, so bolt-on weight is certain (D5); T2 tells us how much.

The rest of this section was written for ~30° and applies with slightly more
margin:


- **Gravity-based contact still works,** but gravity no longer points "down" relative
  to the mechanism. Downforce becomes weight × cos(slope) (~87% at 30°), and the
  hanging scraper is pulled 30° off its flat-ground angle — toward or away from
  the ground depending on which way the robot faces. It may lift off facing uphill
  or dig in facing downhill.
- **The slide carriage** feels up to half its weight along the slide; the drive (or
  hand cord in Phase 1) must hold it in both directions.
- **Preferred working direction:** robot faces uphill, scraper reaches uphill past
  the waste and pulls it downhill into the tray, so gravity helps the sweep and
  waste rolls toward the tray, not away.
- **Phase 1 tests T3–T6 must be run on the actual slope, facing uphill, downhill
  and across** — not on flat ground.
- **Chassis (Phase 3) consequences:** traction (holding still needs grip coefficient ≥ tan 30° ≈ 0.58,
  wet or snowy turf may not provide it), tip-over (low, wide, heavy items low),
  and a **fail-safe brake** so loss of power never lets the robot roll downhill
  (worm-gear drive or a brake that engages when power is off; hoverboard hub motors
  alone don't hold position).

### 2.12 What the listing tells us (provisional)

From [`references/pawler-listing-specs.md`](../references/pawler-listing-specs.md):

- **Light tools.** The whole set with handles is ~1.36 kg, so the tray alone is
  light. Its own weight won't give the downforce you apply by hand: plan on
  bolt-on weights from the start (D5).
- **Tray handle socket is roughly vertical** when the tray sits flat, on the
  center of the back wall. The tray mount clamps a near-vertical handle section,
  which affects arm geometry and the dump swing. Measure the angle.
- **Scraper narrower than tray** (152 / 135 mm vs. ~229 mm): good, the tool fits
  inside the lip with margin, but strip width is set by the scraper, not the tray.
- **Open front, sides sloping to the lip:** waste can roll out sideways near the
  lip; sweep toward the tray's centerline.

## 3. Configurations evaluated

| | A. Floating head, slide on arm (recommended) | B. Tray arm + frame-mounted scraper slide | C. Clamshell (two pivot arms close) | D. Gantry (both tools on one rail) |
|---|---|---|---|---|
| Movements | arm pivot, slide, scraper hinge | same, separated | 2 pivots | 2 carriages + tray lift/dump |
| Dump | swing over the top, clear | **tray hits the scraper rail** unless dumped sideways | must lift whole clamshell | needs a separate dump axis |
| Terrain following | both tools float | tray floats; scraper height fixed to frame | arcs dig or lift at ends of travel | rail must be parallel to ground |
| Adjustable gap | yes (slide travel) | yes | limited by arc geometry | yes |
| Contamination | slide high above tray | slide high above tray | pivots high, simple | rail near ground |
| Parts / cost | 1 slide, 2 hinges, 1 pivot | 1 slide, 2 pivots, bigger frame | 2 pivots — cheapest | long rail, 2 carriages — most |
| Fabrication | flat bar, bolts, clamps | same + taller frame | flat bar, bolts | precise rail alignment |
| Becomes part of robot | yes, one bolt-on module | frame becomes chassis-dependent | yes | awkward |

**Why not C?** A clamshell is the simplest mechanism, but each tool moves on an
arc, so it can't keep a flat edge on the ground through a long sweep and can't
easily adapt to waste size. It's worth a 15-minute cardboard or wood mockup: if
it works better than expected on turf, it wins on cost.

**Why not B?** It's the easiest to build for a *manual* rig (tools are independent),
but the dump collision means rebuilding for Phase 2. That violates "prototypes
should become part of the finished robot."

### 3.1 Concept E — center / under-body layout (recommended, D25)

Owner challenge: a ~1 m arm sweeping 180° over the top is a poor fit for an
unsupervised robot near children and pets. Agreed. Concept E keeps concept A's
mechanism but packages it **under the robot body, between the wheels, inside a
skirt**, like a robot vacuum:

```
 side view, robot facing right (not to scale)
            ____________________________________
           |  hopper  |   electronics / water   |    camera ->
           |__________|__o pivot___[==slide==]__|  (looks ahead)
    rear   |  tips    |   \ short    |  hinge   |   front
   wheel ( O )  back  |    \ arm   spade        |  ( O ) wheel
           |__________|   [tray]<--  |  <-pull  |
 ==========================================================  turf
```

Pickup: camera sees waste ahead → robot drives over it (waste passes between the
wheels) until it lies between spade and tray → spade drops beyond it and pulls it
back into the forward-facing tray → tray lifts on a **short** arm and tips back
into an internal hopper (≈120–150°, small radius, enclosed). Dense buildup: repeat
strip by strip.

| | Concept A (arm out front, over-the-top dump) | Concept E (under-body) |
|---|---|---|
| Safety, unsupervised | large exposed swing; hard to guard | enclosed; skirt guards pinch points |
| Slope stability | mass swings high and back during dump | mass stays low and central |
| Footprint | needs clearance for the swing | compact |
| Weather / debris | exposed | sheltered |
| Seeing the waste during pickup | camera can watch | camera can't see under the body; relies on seeing it ahead + wheel odometry |
| Wheels vs. waste | wheels behind the pickup | wheels straddle the pickup strip; turning near piles needs care |
| Ground clearance | not critical | body must clear waste, hoses, bumps (~100 mm+) |
| Service access | easy | needs a removable panel or lift-off top |

Concept E is recommended for the robot. Its weaknesses are software and
packaging problems, not safety problems.

**Station emptying (D13) with concept E:** the hopper sits at the rear, hinged at
its bottom rear edge. The robot backs onto the level pad; a fixed bar on the
station catches a tab or roller on the hopper and tips it backward. Put the trash
can **below the downhill edge of the pad** (the pad is built out from the slope, so
that edge is naturally a drop) and the hopper tips over the edge into it. Driving
away lets the hopper fall back.

### 3.2 Motion model: copy the human sequence (D27)

Owner's hand technique, adopted as the motion spec:

1. Tray drops **straight down** ~1–2 cm behind the waste.
2. Scraper drops **straight down** ~2–3 cm beyond the far side.
3. Scraper pinches toward the tray, **staying vertical** (no tilting).
4. Scraper **lifts, then retreats** (lifting first avoids dragging waste back out).
5. Tray lifts and dumps by pivoting about its pole attachment into the hopper.

Hardware (all under the body, concept E):

| Motion | Hardware | Actuator (Phase 2) |
|---|---|---|
| Tray down/up | vertical drawer slide; tray handle bar (~12 in) clamped to its carriage with free length below the clamp to keep the flex; gravity + bolt-on weight down, lift-only | 1 |
| Tray dump | pivot at the top of the tray bar on the carriage; at the top of the lift a fixed stop tips the tray back into the hopper | passive — none |
| Scraper toward/away | horizontal drawer slide | 1 |
| Scraper down/up, vertical | second vertical drawer slide on the horizontal carriage (replaces the hinge); gravity down, lift-only | 1 |

Notes:
- A vertical slide keeps the scraper vertical, as specified. Over a bump it rises
  straight up instead of changing angle.
- **Test variant:** lift the tray while the scraper still presses against the lip
  (acts as a lid so nothing rolls out on a slope), then lift the scraper.
- Placement tolerance: test 1–2 / 2–3 cm (owner technique) and also 3–5 cm (T8);
  the robot will not always hit the tight numbers.
- Robot faces uphill when possible so the tray's open front faces uphill.
- **Center of mass (owner priority):** the moving tools are light and travel a few
  inches, so they barely shift the center of mass. The loads that do — hopper fill
  and water level — go low and between the wheels; battery low and central.
- **Maintenance (owner priority: fewer moving parts):** wear comes from parts that
  move under load in dirt. Keep slides high inside the body, away from splash; make
  wear parts cheap and quick to swap (drawer slides, bolted). Later option: replace
  the scraper's two slides and two actuators with **one crank-driven loop** (down →
  pinch → up → back) of fixed reach, with the robot repositioning for each pile —
  decide after Phase 1 shows the needed reach.

### 3.3 Vacuum — rejected (D26)

Strips artificial-turf infill (sand / rubber granules); soft waste clogs and smears
inside hose and fan (high maintenance); exhaust aerosolizes contamination; high
power draw; picks up gravel, needles, leaves; rocks damage the fan. Possible later
role: a small crumb pickup, only if tests show fragments are left behind, and only
if the infill problem can be solved.

## 4. Concept A in detail (superseded packaging, kept for reference)

```
           side view, tray lowered (not to scale)

     lift cord                 slide carriage (moves along arm)
         \                     |  hinge
          \    ===============[=]==============   <- drawer slide on top of arm
   pivot o----------------------------------\
   (on frame)     tray arm (flat bar)       \  <- clamped handle section
       |                                  ___\____
   bin |                    scraper ->   |        \_   tray, lip facing away
  [___]|                    (hangs)      |          \
 ======================================================  ground
```

Major parts (all sizes TBD after measurements):

| Item | Purpose | Likely hardware |
|---|---|---|
| Test frame | stands in for the chassis; holds the pivot at chassis height | 2×4 / plywood, later replaced by the chassis |
| Main pivot | arm rotation | 1/4" or 5/16" bolt, nylon or bronze bushings, nylock nut, 2 steel angle brackets |
| Tray arm | carries tray, slide, weights | aluminum flat bar or 3/4"–1" square tube |
| Tray mount | attaches the tool without modifying it | short section of the original handle clamped with 2 conduit/pipe clamps or U-bolts |
| Scraper slide | adjustable sweep | 1 full-extension ball-bearing drawer slide, ≥300 mm travel (e.g. 14"/350 mm) |
| Scraper hinge | lets scraper rest on ground / lift | small steel door or butt hinge on a carriage plate |
| Scraper mount | same as tray mount | handle section + clamps |
| Downforce weights | tune ground pressure | large fender washers or steel bar on a bolt |
| Manual controls | Phase 1 operation | lever extension on arm, pull cords for scraper lift and slide |
| Bin | catch dump | bucket behind the pivot |

### Key parameters (provisional, to be driven by measurements)

`pivot_height`, `arm_length`, `arm_angle_down` (when tray is flat on ground),
`handle_section_length` (sets compliance), `slide_travel`, `slide_mount_offset`,
`scraper_arm_length`, `scraper_clearance`, `downforce_mass`, `dump_angle`,
`bin_position`. These go in the FreeCAD parameter spreadsheet with a status column
(`measured` / `provisional` / `derived`).

## 5. Path to motorization (Phase 2)

Each Phase 1 motion maps to one actuator, and none need the frame redesigned:

| Motion | Phase 1 (manual) | Phase 2 candidate | Notes |
|---|---|---|---|
| Arm lift + dump (~180°) | lever / handle | 12 V worm-gear motor at the pivot (self-locking, holds without power) driving through a lost-motion coupling; pot or limit switches for position | A linear actuator is simpler but can't easily give ~180°; fine if the dump can be done in ≤110° |
| Scraper extend/retract | pull cords | small gearmotor with a cord loop over two pulleys, or a GT2 belt; limit switches at both ends | Cord loop is cheapest and tolerates dirt |
| Scraper lift | pull cord | waterproof hobby servo pulling the cord (lift only) | Lost motion keeps the servo from pushing down |

**Measure before buying motors:** during Phase 1, use a luggage scale on each cord
or lever to record the peak force for each motion. Motor torque = force × lever
arm × safety factor (≈2).

### Where a 3D printer would actually pay off

Not needed for Phase 1. Later candidates, in order of value:

1. Cord pulleys and idlers for the slide drive (bought ones are cheap, but
   printed ones can integrate the mount).
2. Sensor and limit-switch brackets, encoder mounts, cable guides.
3. Camera mounts and small electronics enclosures.

Each of these also has a hand-tool alternative (bent aluminum, project boxes,
off-the-shelf pulleys). Revisit after Phase 2, when there's a real count of custom
brackets to compare against a printer's cost.

## 6. Phase 1 test plan (draft)

| # | Test | How | Records |
|---|---|---|---|
| T1 | Handle flex | clamp a handle section horizontally, hang a known weight at the end | deflection vs. length and load |
| T2 | Manual downforce | press the tray onto a bathroom scale on turf the way you normally do | typical and max force (kg) |
| T3 | Floating tray seal | rig only, tray resting with different weights, on flat and uneven turf | gap under lip (feeler/card test) |
| T4 | Sweep quality | stand-ins first (modeling clay, wet sand balls), then real waste with gloves | angle, weight, gap that work; smearing |
| T5 | Dump | swing the arm through the dump | does everything fall out? at what angle? |
| T6 | Uneven terrain | repeat T3–T4 on the worst patches | failure cases |
| T7 | Operating forces | luggage scale on each control cord/lever | peak forces for motor sizing |
| T8 | Placement tolerance | T4 with tray gaps of 10, 30, 50 mm | largest gap that still works |

## 7. Next steps

1. Fill in [`measurements.md`](measurements.md) and add photos to `references/`.
2. Do tests T1 and T2 (no rig needed).
3. Build a quick parametric FreeCAD model of concept A with provisional
   parameters, check the dump swing for collisions, and update with real numbers.
4. Then: BOM, purchase list, assembly instructions.
