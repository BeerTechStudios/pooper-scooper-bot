# -*- coding: utf-8 -*-
"""Parts list for the V0 cardboard mockup and the V1 motion rig, generated from the Params
of cad/v1-motion-rig.FCStd (run v1_motion_rig.py first), so cut lengths follow the model.
Writes docs/v1-parts-list.md.

Run in the FreeCAD Python console:
    p = r"<repo>/cad/scripts/v1_parts_list.py"
    exec(open(p).read(), {"__file__": p, "__name__": "__main__"})
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
for _m in ("compact_geom", "v0_layout"):
    sys.modules.pop(_m, None)
import compact_geom as cg  # noqa: E402
from v0_layout import read_params  # noqa: E402

REPO = os.path.dirname(os.path.dirname(HERE))
OUT = os.path.join(REPO, "docs", "v1-parts-list.md")
LUM = 38.1
BOARD = 2438.0  # 8 ft
KERF = 3.0


def up(x, step=10):
    return int(math.ceil(x / step) * step)


def boards(lengths):
    """First-fit cutting of lengths (mm) from 8 ft boards; returns the board count."""
    bins = []
    for L in sorted(lengths, reverse=True):
        for i, used in enumerate(bins):
            if used + L + KERF <= BOARD:
                bins[i] += L + KERF
                break
        else:
            bins.append(L + KERF)
    return len(bins)


def main():
    p = read_params()
    fx0, fx1 = p["bin_x0"] - 5, p["lip_x"] + p["spade_reach"] + 80
    flen = fx1 - fx0
    path = cg.cam_path(p, 601)
    cz0, cz1 = max(5.0, min(z for _, z in path) - 30), max(z for _, z in path) + 30
    cw, ch = p["cam_x1"] - p["cam_x0"], cz1 - cz0
    post = p["deck_z"] - p["ground_clear"] - LUM
    cross = 2 * p["caster_y"] - LUM
    deck_w = 2 * p["caster_y"] + LUM
    cuts_2x2 = ([("Side rail R", flen, 1), ("Side rail L, rear of the cam plate", p["cam_x0"] - fx0, 1),
                 ("Side rail L, front of the cam plate", fx1 - p["cam_x1"], 1), ("Corner post", post, 4),
                 ("Front cross member", cross, 1), ("Cross member under the bin rails", cross, 2)])
    n2x2 = boards([L for _, L, n in cuts_2x2 for _ in range(n)])
    lift_rod = p["deck_z"] - 15 + 12.7 + 10
    spade_rail = p["spade_reach"] + 35 + 40
    guide = p["rail_z"] - p["spade_mast"] + 10 + 20
    yoke_arm = p["arm_below"] + p["yoke_h"] + 10
    yoke_x = 2 * (p["y_arm"] + p["arm_t"])
    cam_arm = p["cam_arm_r"] + p["arm_w"]
    spade_x = 2 * (p["rail_y"] - 12)
    flat_total = 2 * yoke_arm + yoke_x + cam_arm + spade_x
    st_post = p["bin_top"] + p["st_lift_max"] + 40
    handle = 2 * p["rod_y"] + 60

    L = []
    w = L.append
    w("# Parts list — V0 cardboard mockup and V1 motion rig")
    w("")
    w("> **Generated** by `cad/scripts/v1_parts_list.py` from `cad/v1-motion-rig.FCStd` — re-run it after")
    w("> changing the model; don't edit by hand. **All sizes are provisional** (most come from listing")
    w("> values and design choices, not measurements). Per [`current-design.md`](current-design.md):")
    w("> **build V0 first and only buy the V1 parts once V0 has settled the geometry.** No prices: they")
    w("> would be guesses. Already owned: the Pawler tray and spade.")
    w("")
    w("## V0 — cardboard mockup (≈ $0)")
    w("")
    w("| Qty | Item | Notes |")
    w("|---|---|---|")
    w("| 1 | Template, printed at 100 % | `cad/v0/v0-template_letter-tiles.pdf` (21 Letter pages) or "
      "`v0-template_full-size.pdf` (one sheet, print shop) |")
    w("| 1 | Cardboard sheet ≥ 1200 × 800 mm | backboard (an appliance box opened flat) |")
    w("| 1 | Stiff cardboard ≈ 400 × 250 mm, 2 layers | tray piece; spade piece from scraps |")
    w("| 2 | 1/4 in bolts ≈ 1 in long + 4 washers + 2 nuts (or paper fasteners) | pivot and follower |")
    w("| — | Glue stick / tape, box cutter, ruler | |")
    w("")
    w("## V1 — motion rig, by hand")
    w("")
    w("### Frame (wood)")
    w("")
    w("| Qty | Item | Cut length (mm) | Notes |")
    w("|---|---|---|---|")
    for name, Ln, n in cuts_2x2:
        w("| %d | 2×2 (1.5 × 1.5 in actual): %s | %d | |" % (n, name, up(Ln, 5)))
    w("| **%d** | **2×2 × 8 ft boards** to cut the above | | first-fit with %d mm kerf |" % (n2x2, KERF))
    w("| 1 | ½ in plywood deck | %d × %d | lift rods, spade lift cord and lift cords pass through it "
      "(drill / slot on assembly) |" % (up(flen, 5), up(deck_w, 5)))
    w("| 1 | ¼ in plywood (or 6 mm aluminum) **cam plate** | %d × %d | slot cut to the template: print "
      "the cam slot from V0 1:1 and glue it on |" % (up(cw, 5), up(ch, 5)))
    w("| — | Corner brackets, wood screws | | |")
    w("")
    w("### Lift, tilt and spade mechanism")
    w("")
    w("| Qty | Item | Size (mm) | Notes |")
    w("|---|---|---|---|")
    w("| 2 | Stainless rod, %d mm, **lift rods** | %d long | D28 |" % (p["rod_d"], up(lift_rod)))
    w("| 2 | Stainless rod, %d mm, **spade rails** | %d long | |" % (p["rod_d"], up(spade_rail)))
    w("| 2 | Stainless rod, 8 mm, **spade vertical guides** | %d long | |" % up(guide))
    w("| 4 | Plastic plain bushing for %d mm rod (flanged) | | 2 lift carriage, 2 spade carriage (D28) |"
      % p["rod_d"])
    w("| 2 | Plastic plain bushing for 8 mm rod | | spade lift |")
    w("| 2 + 2 | HDPE or hardwood blocks | %d × %d × %d; 30 × 24 × 24 | lift carriage blocks; spade rail blocks "
      "(drill for the bushings) |" % (p["block"], p["block"], p["block"] * 1.4))
    w("| 1 | Aluminum flat bar 1 × ¼ in | %d total | 2 yoke arms %d, yoke crossbar %d, cam arm %d, "
      "spade crossbar %d |" % (up(flat_total + 50, 50), up(yoke_arm, 5), up(yoke_x, 5), up(cam_arm, 5),
                                up(spade_x, 5)))
    w("| 1 | Aluminum tube 1 in OD | %d total | tray stub %d + spade stub %d. **Check the OD fits both tool "
      "sockets** (measurements.md §1, §3) |" % (up(p["stub_len"] + p["spade_stub"] + 40, 50), p["stub_len"],
                                                 p["spade_stub"]))
    w("| 2 | Spring snap buttons for 1 in tube | | push-pin into each tool socket; size to the socket hole |")
    w("| 1 | Rubber-bonded isolator mount ≈ %d dia × %d, M6 studs | | ±5° compliance (D35) |"
      % (p["rubber_d"], p["rubber_h"]))
    w("| 3 | ¼-20 shoulder bolts (or bolts + nylon spacers), nuts, washers | | 2 pivot pins, 1 follower pin |")
    w("| — | Assorted ¼-20 / M6 bolts, nuts, washers | | |")
    w("")
    w("### Carrier bin")
    w("")
    w("| Qty | Item | Size (mm) | Notes |")
    w("|---|---|---|---|")
    w("| 1 | Plastic tub, open top | ≈ %d × %d × %d | any tub near this size; then put its real size in "
      "`bin_l/w/h` and re-run (height drives the robot's height ≈1:1) |" % (p["bin_l"], p["bin_w"], p["bin_h"]))
    w("| 2 | Aluminum angle ¾ in | %d long | bin rails |" % up(p["bin_l"] + 10))
    w("| 1 | Small gravity gate latch | | holds the bin in; the station bar lifts it |")
    w("")
    w("### Wheels")
    w("")
    w("| Qty | Item | Notes |")
    w("|---|---|---|")
    w("| 2 | %d in wheels (pneumatic or flat-free foam), ≈ %d mm wide | **stub axles** bolted to the side "
      "rails — no through-axle, the tray passes between the wheels |" % (round(p["wheel_d"] / 25.4),
                                                                     p["wheel_w"]))
    w("| 2 | Stub axle bolts + brackets to match the wheel hubs | |")
    w("| 4 | %d in swivel plate casters | under the side rails |" % round(p["caster_d"] / 25.4))
    w("")
    w("### Hand inputs and measuring (where the motors will go)")
    w("")
    w("| Qty | Item | Notes |")
    w("|---|---|---|")
    w("| 1 | Digital luggage scale (hanging) | reads the force each motor will need |")
    w("| ≈4 m | 2–3 mm braided cord | 2 lift cords, spade lift cord |")
    w("| 1 | 1 in dowel, %d long | lift T-handle |" % up(handle))
    w("| 1 | 1 in dowel, %d long + 2 rods | spade push handle |" % up(2 * p["rail_y"] + 60))
    w("| 1 | Knob or toggle | spade lift |")
    w("| ≈300 g | Gravel or kibble in a bag | stand-in load |")
    w("")
    w("### Station (test by hand; wood for now)")
    w("")
    w("| Qty | Item | Size (mm) | Notes |")
    w("|---|---|---|---|")
    w("| 2 | 2×4 posts | %d | sized for a cart rim at %d mm — **measure your cart** (`can_h`) |"
      % (up(st_post), p["can_h"]))
    w("| 2 | 2×4 feet | 400 | |")
    w("| 1 | ½ in plywood, fork carriage + forks | ≈ %d × %d | |" % (up(p["bin_l"] + 40), up(p["bin_w"] + 60)))
    w("| 1 | Sheet aluminum or plastic, spill lip | 150 × %d | |" % up(p["bin_w"] - 10))
    w("| 2 | ½ in bolts + bushings | | tip pins |")
    w("| 1 | Rope + 2 pulleys | | lift the forks by hand (the mains actuator comes later) |")
    w("")
    w("## Not yet (V3, after the rig has measured the forces)")
    w("")
    w("Tray lift actuator, spade carriage drive, spade lift actuator, station actuator, battery, "
      "controls. Sized from the luggage-scale readings on the rig.")
    open(OUT, "w", encoding="utf-8", newline="\n").write("\n".join(L) + "\n")
    print("wrote", OUT, "| 2x2 boards:", n2x2, "| frame", round(flen), "x", round(deck_w))


if __name__ == "__main__":
    main()
