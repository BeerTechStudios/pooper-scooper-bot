# Phase 1 Test Rig — Draft Parts List

> ⛔ **Withdrawn — do not buy from this list.** A new list follows the V0 mockup.
> ⚠ **Partly superseded.** For the current design read [`current-design.md`](../docs/current-design.md) and the [`design-review.md`](../docs/design-review.md). This file is kept for history and reasoning.

> **Status: draft, not final.** Prices are rough typical US big-box estimates,
> **not checked today** — verify in the cart. Sizes marked ⚠ depend on
> measurements not yet taken. The rig is deliberately adjustable (rows of holes,
> everything bolted) because its job is to *find* the right geometry; the
> parametric CAD model follows from what the rig proves.
>
> Scope: **pickup only** — no washing parts. The wooden frame is a temporary
> stand-in for the chassis; the arm, slide, hinge and clamps carry forward to the
> robot. The real chassis is designed separately for the full final payload (D24).
>
> Concept: [`docs/phase1-collection-mechanism.md`](../docs/phase1-collection-mechanism.md) — under-body layout (concept E, D25) with the motion spec in §3.2 (D27).

## Blocking measurements

1. ✅ ~~**Handle tube outer diameter**~~ ≈ 1 in across (owner confirmed) — assorted clamp pack covers 7/8–1-1/8 in either way.
   Original note: (tray handle and spade/rake handle) — sets the
   clamp size. No calipers? Wrap a strip of paper around the tube, mark the
   overlap, measure the length and divide by 3.14.
2. ✅ ~~Length of the bottom handle section~~ ≈ 12 in (owner approx.).
   Original note: length of the bottom handle section (the one attached to the tool) when the
   push-button joints are separated.
3. Where the tray flexes when pushed (tube, joints, or bracket) — sets how long a
   free handle section to keep below the clamp.

## Parts

Owner has tools but no hardware or lumber on hand. Split by store for speed and
price: **Home Depot / Lowe's same-day pickup** for stock, lumber and loose
fasteners (buy fasteners individually from the bins, not kits); **Amazon** for
items sold cheaply in multi-packs. Everything 1/4-20 where possible so one
wrench (7/16 in) fits all.

### Home Depot / Lowe's (pickup)

| # | Part | Qty | Purpose | Est. price |
|---|---|---|---|---|
| 1 | Full-extension ball-bearing drawer slide, 14 in, side mount | 1 pair | scraper horizontal travel (one used, one spare) | $10–18 |
| 1b | Full-extension ball-bearing drawer slide, **10 in**, side mount | 1 pair | **vertical** tray drop and vertical scraper drop (D27) | $8–14 |
| 2 | Aluminum square tube 1 × 1 in, 1/16 in wall, 48 in | 1 | tray arm spine | $18–25 |
| 3 | Aluminum flat bar 1 × 1/8 in, 36 in | 1 | scraper hanger, carriage plate, small brackets | $8–12 |
| 4 | Corner brace / angle bracket, ~3 in, steel | 4 | pivot bearings, slide and hinge mounts | $5–8 |
| 5 | Butt hinge, ~2 in, steel or stainless | 1 | tray dump pivot (the scraper hinge is replaced by a vertical slide) | $3–6 |
| 6 | Bolt 1/4-20 × 3 in | 4 | main pivot, weight stack, spares | $2–4 |
| 7 | Bolt 1/4-20 × 1-1/2 in | 8 | clamps to arm, brackets | $3–5 |
| 8 | Nylock nut 1/4-20 | 12 | | $2–4 |
| 9 | Flat washer 1/4 in | 20 | | $2–3 |
| 10 | Fender washer 1/4 × 1-1/4 in | 12 | load spreading; also downforce weights | $2–4 |
| 11 | Nylon washer 1/4 in | 4 | pivot bushings | $1–3 |
| 12a | Machine screw #8-32 × 1-1/4 in + nylock nuts | 6 | drawer slide through the 1 in tube (both walls) | $2–4 |
| 12b | Machine screw #8-32 × 3/4 in + nylock nuts | 10 | hinge and carriage plate to flat bar / slide | $2–4 |
| 13 | 2×4 × 8 ft | 1 | test frame | $4–6 |
| 14 | Plywood or OSB ~2 × 2 ft, 1/2 in (project panel) | 1 | frame base / pivot mount | $8–15 |
| 15 | Exterior wood screws 2-1/2 in, small box | 1 | frame | $6–9 |
| 16 | Paracord or nylon rope, ~50 ft | 1 | pull cords | $5–8 |
| 17 | Screw eyes, small | 4 | cord guides (instead of pulleys) | $2–3 |
| | **Subtotal** | | | **≈ $86–138** |

### Amazon

| # | Part | Qty | Purpose | Est. price |
|---|---|---|---|---|
| 18 | Rubber-cushioned loop clamps (P-clamps), stainless, **assorted pack covering ~3/4–1-1/4 in** | 1 pack (need 4 of the fitting size) | clamp tool handles without crushing them; handle OD ≈ 1 in (owner approx., could be 7/8 in) | $10–15 |
| 19 | Digital luggage scale | 1 | force tests for motor sizing (optional: bathroom scale works for some) | $8–12 |
| | **Subtotal** | | | **≈ $10–27** |

**Estimated total ≈ $104–180** (incl. the second pair of slides). To stay near $100: skip the luggage scale for now,
choose the 14 in slide, buy the smallest plywood project panel, and use any scrap
lumber you can find. Prices are rough estimates, not checked today.

### On hand (no purchase)

Downforce weights (extra fender washers, nuts, a bag of gravel), bucket as bin.

## Tools assumed

Drill and bits (1/4 in and 5/16 in), hacksaw (aluminum), file, screwdriver, wrench
or socket for 1/4-20 (7/16 in), tape measure, square, marker, C-clamps (helpful).

## Cut if over budget

- Items 7, 11, 15 — nice to have (cords can run through screw eyes; force tests can
  use the bathroom scale).
- Item 2 → replace with a straight 2×2 or ripped 2×4 for the first trial (the arm
  becomes heavier, which adds downforce — may be fine).
