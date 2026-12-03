# -*- coding: utf-8 -*-
"""Compact robot concept with a removable carrier bin and a station tipper, and the V1
motion rig (the same layout operated by hand). Simple boxes and cylinders; every
unmeasured dimension is provisional. Pure geometry (tilt curve, cam slot, checks) is in
compact_geom.py.

Idea (owner, 2026-12-02/03: small yard, tight places, stable; station option C):
  * Same pickup as now: tray down, spade reaches past the waste and pulls it in (D31).
  * After every pickup the tray lifts and tips FORWARD, lip down (`dump_tilt`), about a
    low pivot behind its back wall: it swings back over the carrier bin and the waste
    slides out of the open lip into it. The tray never carries waste, so no carry tilt.
  * The tilt comes from a fixed CAM SLOT and a follower pin on the yoke, as a function
    of lift: level up to `lift_d - tip_zone`, then the forward tip. The actuator only
    lifts; coming down, the tray turns back to level under its own weight.
  * Carrier bin = a drawer at the rear on two rails, held by a gravity latch.
  * Station (option C): the robot backs in, a fixed bar lifts the latch, the bin slides
    out onto the station's forks. One mains-powered linear actuator lifts the forks up
    two posts beside the (unmodified) trash can and tips the bin over its far top edge
    onto a spill lip that bridges the can rim.
  * Drive: two big wheels on one axle + four casters, round body about the axle.

Chain, body to tray:
  body -> two vertical guide rods (plastic bushings on stainless rods, D28)
  -> lift carriage -> pivot pins -> tilt yoke (+ cam arm and follower pin in the slot)
  -> rubber mount (+/-5 deg, as V1) -> 1 in tube stub -> tray socket -> tray.
Spade: two rails ahead of the lip -> carriage -> short vertical guide -> crossbar -> stub -> spade.

V1 motion rig (main(rig=True), cad/v1-motion-rig.FCStd): same mechanism on a 2x2 + plywood
frame on the real wheels and casters; every motor is replaced by a hand pull (lift handle,
spade push handle, spade lift knob) where a luggage scale reads the force the motor will need.

Params `pose`: 1 spade reaching, 2 spade pulled in, 3 travel (tray up, empty), 4 tray
tipped into the bin, 5 at the station: bin on the forks, 6 station tipping into the can.
Or type `lift` (tilt follows), `spade_x`, `spade_up`, `bin_out`, `st_lift`, `st_tip_now`.
Re-run the script after changing values: it recomputes the lifts, bin position, cam slot,
deck height and body size.

Run in the FreeCAD Python console:
    p = r"<repo>/cad/scripts/compact_concept.py"
    exec(open(p).read(), {"__file__": p, "__name__": "__main__"})   # concept
    v1_motion_rig.py does the same with rig=True.
"""
import math
import os
import sys
import tempfile

import FreeCAD as App

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
for _m in ("simplecad", "compact_geom"):
    sys.modules.pop(_m, None)
import compact_geom as cg  # noqa: E402
import simplecad as sc  # noqa: E402
import Part  # noqa: E402
from simplecad import box, cyl, part  # noqa: E402

V = App.Vector
REPO = os.path.dirname(os.path.dirname(HERE))
FCSTD = {False: os.path.join(REPO, "cad", "compact-concept.FCStd"),
         True: os.path.join(REPO, "cad", "v1-motion-rig.FCStd")}
STEM = {False: "compact-concept", True: "v1-motion-rig"}
IMG = os.path.join(REPO, "docs", "img")

L = "listing (references/pawler-listing-specs.md), not measured"
D = "design choice, settle with the V0 mockup"
G = "guess - not measured"
CAN = "typical large wheeled trash cart - MEASURE YOURS"
ROWS = [
    ("pose", 1, "-", "provisional", "view: 1 reach, 2 pull, 3 travel (tray up, empty), 4 tray tipped into bin, "
                                    "5 bin on station, 6 station tipping"),
    # tray (as V1)
    ("tray_width", 228.6, "mm", "provisional", L + " (9 in)"),
    ("tray_depth", 241.3, "mm", "provisional", L + " (9.5 in)"),
    ("tray_back_h", 76.2, "mm", "provisional", L + " (3 in)"),
    ("tray_lip_h", 0, "mm", "provisional", L + ": sides slope to ~0 at the lip"),
    ("tray_sheet", 1.5, "mm", "provisional", "assumed sheet thickness"),
    ("socket_z", 20, "mm", "provisional", "socket (stub bottom) above tray floor - measure (measurements.md s1)"),
    ("bracket_t", 3, "mm", "provisional", "socket bracket between stub and back wall - measure"),
    ("stub_od", 25.4, "mm", "provisional", "1 in Al tube; handle OD ~1 in (measurements.md s3) - check socket fit"),
    ("stub_len", 80, "mm", "provisional", D),
    ("rubber_d", 30, "mm", "provisional", "rubber-bonded isolator mount, typical size"),
    ("rubber_h", 25, "mm", "provisional", "rubber-bonded isolator mount, typical size"),
    # tilt yoke and lift
    ("pivot_h", 40, "mm", "provisional", D + ": tilt pivot above the tray floor, behind the back wall"),
    ("arm_w", 25.4, "mm", "provisional", "1 x 1/4 in Al flat bar (yoke arms)"),
    ("arm_t", 6.35, "mm", "provisional", "1 x 1/4 in Al flat bar (yoke arms)"),
    ("arm_below", 15, "mm", "provisional", D + ": yoke arm below the pivot"),
    ("side_gap", 8, "mm", "provisional", D + ": tray side to yoke arm"),
    ("rod_d", 12, "mm", "provisional", "stainless rod guide (D28)"),
    ("block", 30, "mm", "provisional", "lift carriage block with plastic bushing"),
    ("carry_tilt", 0, "deg", "provisional", D + ": 0 = level. The tray empties into the bin after every pickup, so it "
                                               "never carries waste. A lip-up carry tilt plus the forward tip makes one "
                                               "cam slot lock (CAD: ~80 deg pressure angle)"),
    ("tilt_dead", 20, "mm", "provisional", D + ": no tilt below this lift, so the tray rides bumps level"),
    ("carry_zone", 20, "mm", "provisional", D + ": travel lift above tilt_dead"),
    ("float_down", 20, "mm", "provisional", D + ": slot continues below rest so the tray can follow dips"),
    ("dump_tilt", 120, "deg", "provisional", D + ": lip down; at 120 the lip swings back over the middle of the "
                                                 "bin and the waste slides out of it"),
    ("tip_zone", 250, "mm", "provisional", D + ": the forward tip happens over the last tip_zone of lift. "
                                              "CAD: shorter and the tray can't swing back to level under its own "
                                              "weight on the way down (the actuator only lifts)"),
    ("cam_arm_r", 40, "mm", "provisional", D + ": tilt pivot to follower pin (CAD search: lowest pressure angle, "
                                               "no cusp)"),
    ("cam_arm_ang", 145, "deg", "provisional", D + ": follower direction from the pivot, tray level "
                                                   "(0 = forward, 90 = up)"),
    ("pin_d", 6.35, "mm", "provisional", "1/4-20 bolt as follower pin"),
    ("slot_clear", 0.5, "mm", "provisional", "slot clearance per side"),
    ("cam_plate_t", 6.35, "mm", "provisional", "1/4 in plywood (V0/V1) or aluminum plate"),
    ("carry_clear", 40, "mm", "provisional", D + ": lowest tray point above ground while travelling"),
    ("dump_clear", 30, "mm", "provisional", D + ": tray above the ground while tipping (outside the bin)"),
    ("bin_clear", 15, "mm", "provisional", D + ": tray above the bin rim while tipping"),
    # spade
    ("spade_w", 135, "mm", "provisional", L + " (5.3 in head)"),
    ("spade_h", 100, "mm", "provisional", G + ": blade height not in the listing"),
    ("spade_t", 2, "mm", "provisional", G),
    ("spade_stub", 60, "mm", "provisional", D + ": stub from the spade socket to the crossbar"),
    ("spade_reach", 150, "mm", "provisional", D + ": blade lowers this far beyond the lip"),
    ("spade_gap", 3, "mm", "provisional", D + ": blade to lip at the end of the pull"),
    ("spade_park_up", 60, "mm", "provisional", D + ": spade lift when parked"),
    ("rail_y", 90, "mm", "provisional", D + ": spade rails (ahead of the lip, so narrower than the tray)"),
    # carrier bin
    ("bin_l", 220, "mm", "provisional", D + ": carrier bin length (fore-aft)"),
    ("bin_w", 260, "mm", "provisional", D + ": carrier bin width"),
    ("bin_h", 160, "mm", "provisional", D + ": carrier bin height"),
    ("bin_wall", 2, "mm", "provisional", "sheet or plastic tub wall"),
    # body and drive
    ("axle_x", -40, "mm", "provisional", D + ": drive axle = turning centre, between tray and bin"),
    ("ground_clear", 100, "mm", "provisional", "D25: underside of the body (and bin) >= ~100 mm"),
    ("top_margin", 20, "mm", "provisional", D + ": deck above the highest moving part"),
    ("wheel_d", 254, "mm", "provisional", "10 in pneumatic/foam wheel, big for bumps and hoses; drive open (D17)"),
    ("wheel_w", 65, "mm", "provisional", "10 in wheel, typical"),
    ("track", 460, "mm", "provisional", D + ": drive wheel centres"),
    ("caster_d", 76.2, "mm", "provisional", "3 in caster"),
    ("caster_x", 215, "mm", "provisional", D + ": casters front and rear of the axle"),
    ("caster_y", 175, "mm", "provisional", D + ": casters outboard of the tray, spade and bin"),
    ("com_h", 180, "mm", "provisional", G + ": centre of mass height if battery, motors and tank sit low"),
    # station
    ("can_h", 1000, "mm", "provisional", CAN + " (rim height)"),
    ("can_w", 600, "mm", "provisional", CAN),
    ("can_d", 700, "mm", "provisional", CAN),
    ("dock_gap", 20, "mm", "provisional", D + ": bin clear of the robot when handed over"),
    ("rim_clear", 60, "mm", "provisional", D + ": tip pivot above the can rim"),
    ("can_gap", 30, "mm", "provisional", D + ": bin far end to the can front"),
    ("post_w", 38.1, "mm", "provisional", "1.5 in square steel tube posts"),
    ("st_tip", 135, "deg", "provisional", D + ": station tip angle"),
    # derived
    ("tray_back_dx", "=stub_od / 2 + bracket_t", "mm", "derived", "pivot (stub axis) to tray back wall"),
    ("tray_x0", "=-tray_depth / 2", "mm", "derived", "tray back wall (tray centred at x = 0)"),
    ("lip_x", "=tray_x0 + tray_depth", "mm", "derived", "tray lip"),
    ("pivot_x", "=tray_x0 - tray_back_dx", "mm", "derived", "tilt pivot and lift rods x"),
    ("yoke_h", "=socket_z + stub_len + rubber_h - pivot_h", "mm", "derived", "yoke crossbar above the pivot"),
    ("y_arm", "=tray_width / 2 + side_gap", "mm", "derived", "yoke arm inner face"),
    ("rod_y", "=y_arm + arm_t + block / 2 + 2", "mm", "derived", "lift rods"),
    ("y_cam", "=rod_y + block / 2 + 1", "mm", "derived", "cam arm plane (left, outside the carriage block)"),
    ("y_cplate", "=y_cam + arm_t + 0.5", "mm", "derived", "cam plate inner face"),
    ("spade_mast", "=spade_h + spade_stub", "mm", "derived", "spade crossbar above the blade bottom"),
    ("rail_z", "=spade_mast + spade_park_up + 30", "mm", "derived", "spade rails"),
    ("bin_x0", "=bin_x1 - bin_l", "mm", "derived", "bin rear wall"),
    ("bin_top", "=ground_clear + bin_h", "mm", "derived", "bin rim"),
    ("tip_side", "=atan(track / 2 / com_h)", "deg", "derived", "static tip-over slope, side-on (needs com_h)"),
    ("tip_fore", "=atan(caster_x / com_h)", "deg", "derived", "static tip-over slope, nose up/down (needs com_h)"),
]

ALU, STEEL, RUBBER, RED = (0.8, 0.8, 0.84), (0.35, 0.35, 0.4), (0.1, 0.1, 0.1), (0.8, 0.15, 0.15)
BODY, DARK, BIN = (0.3, 0.55, 0.85), (0.12, 0.12, 0.12), (0.3, 0.7, 0.35)
STN = (0.95, 0.6, 0.2)
WOOD, PLY, HAND, CORD = (0.82, 0.66, 0.44), (0.88, 0.76, 0.55), (0.9, 0.2, 0.6), (0.2, 0.2, 0.2)
LUM = 38.1  # 2x2 actual 1.5 in


def rig_frame(doc, g):
    """V1 motion rig: 2x2 side rails over the casters, corner posts, plywood deck, cross
    members under the bin rails and at the front. The left rail stops at the cam plate,
    which bolts in as part of the frame side."""
    F = g["fixed"]
    x0, x1 = "bin_x0 - 5", "lip_x + spade_reach + 80"
    for side, s in (("L", ""), ("R", "-")):
        y = "%scaster_y - %s" % (s, LUM / 2)
        if side == "L":
            F.append(box(doc, "Side rail 2x2 L rear", "cam_x0 - (%s)" % x0, LUM, LUM, (x0, y, "ground_clear"),
                         color=WOOD))
            F.append(box(doc, "Side rail 2x2 L front", "(%s) - cam_x1" % x1, LUM, LUM, ("cam_x1", y, "ground_clear"),
                         color=WOOD))
        else:
            F.append(box(doc, "Side rail 2x2 R", "(%s) - (%s)" % (x1, x0), LUM, LUM, (x0, y, "ground_clear"),
                         color=WOOD))
        for end, x in (("rear", x0), ("front", "%s - %s" % (x1, LUM))):
            F.append(box(doc, "Post 2x2 %s %s" % (end, side), LUM, LUM, "deck_z - ground_clear - %s" % LUM,
                         (x, y, "ground_clear + %s" % LUM), color=WOOD))
    span = "2 * caster_y - %s" % LUM
    F.append(box(doc, "Front cross 2x2", LUM, span, LUM, ("%s - %s" % (x1, LUM), "-caster_y + %s" % (LUM / 2),
                                                           "ground_clear"), color=WOOD))
    for nm, x in (("rear", "bin_x0"), ("front", "bin_x1 - %s" % LUM)):
        F.append(box(doc, "Bin cross 2x2 " + nm, LUM, span, LUM,
                     (x, "-caster_y + %s" % (LUM / 2), "ground_clear - 6 - %s" % LUM), color=WOOD))
    F.append(box(doc, "Deck plywood 1-2in", "(%s) - (%s)" % (x1, x0), "2 * caster_y + %s" % LUM, 12.7,
                 (x0, "-caster_y - %s" % (LUM / 2), "deck_z"), color=PLY, transparency=40))


def hand_inputs(doc, g, car):
    """Where the motors will go, a hand pull instead (measure each with a luggage scale)."""
    H = g["hand"]
    for side, s in (("L", ""), ("R", "-")):
        H.append(cyl(doc, "Lift cord " + side, 1.5, "deck_z + 30 - pivot_h - block * 0.7", (20, "%srod_y" % s,
                                                                                            "block * 0.7"),
                     parent=car, color=CORD))
    H.append(box(doc, "Lift handle (pull up; luggage scale here)", 30, "2 * rod_y + 60", 25,
                 (5, "-rod_y - 30", "deck_z + 30 - pivot_h"), parent=car, color=HAND))


# pure geometry lives in compact_geom.py (no FreeCAD, used for parameter searches too)
smooth, tilt_at, place, solve_lifts = cg.smooth, cg.tilt_at, cg.place, cg.solve_lifts


# ---------------------------------------------------------------- model
FORMULAS = {
    "lift": "=pose <= 2 ? 0 : (pose == 3 ? lift_c : (pose == 4 ? lift_d : 0))",
    "spade_x": "=pose == 2 ? lip_x + spade_gap : lip_x + spade_reach",
    "spade_up": "=pose <= 2 ? 0 : spade_park_up",
    "bin_out": "=pose >= 5 ? handoff : 0",
    "st_lift": "=pose == 6 ? st_lift_max : 0",
    "st_tip_now": "=pose == 6 ? st_tip : 0",
}


def build(rig=False):
    p = {r[0]: float(r[1]) for r in ROWS if not str(r[1]).startswith("=")}
    solve_lifts(p)
    doc = sc.new_doc("v1_motion_rig" if rig else "compact_concept")
    rows = ROWS + [
        ("bin_x1", round(p["bin_x1"], 1), "mm", "derived", "script: bin front wall, behind the lift rods and "
                                                          "anything that swings back below the rim"),
        ("lift_c", round(p["lift_c"], 1), "mm", "derived", "script: travel lift"),
        ("lift_d", round(p["lift_d"], 1), "mm", "derived", "script: tip lift (path clears ground and bin)"),
        ("deck_z", 600, "mm", "derived", "script: deck above the highest moving part + top_margin"),
        ("body_d", 760, "mm", "derived", "script: round body about the axle = turning circle"),
        ("rear_x", "=axle_x - body_d / 2", "mm", "derived", "robot rear"),
        ("handoff", "=bin_x1 - rear_x + dock_gap", "mm", "derived", "bin travel onto the station forks"),
        ("st_lift_max", "=can_h + rim_clear - bin_top", "mm", "derived", "station lift: bin rim to above the can rim"),
        ("st_px", "=bin_x0 - handoff", "mm", "derived", "station tip pivot x (bin far top edge, handed over)"),
        ("can_x1", "=st_px - can_gap", "mm", "derived", "can front face"),
        ("post_y", "=can_w / 2 + post_w / 2 + 20", "mm", "derived", "station posts, beside the can"),
        ("lift", FORMULAS["lift"], "mm", "derived", "tray lift shown (type a number to scrub; tilt follows)"),
        ("tilt_u1", "=max(0; min(1; (lift - tilt_dead) / (lift_c - tilt_dead)))", "-", "derived", "progress to carry"),
        ("tilt_u2", "=max(0; min(1; (lift - lift_c) / (lift_d - tip_zone - lift_c)))", "-", "derived",
         "progress back to level"),
        ("tilt_u3", "=max(0; min(1; (lift - lift_d + tip_zone) / tip_zone))", "-", "derived", "progress of the tip"),
        ("tilt", "=lift <= lift_c ? carry_tilt * (3 * tilt_u1 ^ 2 - 2 * tilt_u1 ^ 3) : "
                 "(lift <= lift_d - tip_zone ? carry_tilt * (1 - 3 * tilt_u2 ^ 2 + 2 * tilt_u2 ^ 3) : "
                 "-dump_tilt * (3 * tilt_u3 ^ 2 - 2 * tilt_u3 ^ 3))",
         "deg", "derived", "tray tilt, + = lip up (cam slot or small actuator)"),
        ("spade_x", FORMULAS["spade_x"], "mm", "derived", "spade blade (tray side face) shown"),
        ("spade_up", FORMULAS["spade_up"], "mm", "derived", "spade lift shown"),
        ("bin_out", FORMULAS["bin_out"], "mm", "derived", "bin slid out of the robot (station)"),
        ("st_lift", FORMULAS["st_lift"], "mm", "derived", "station fork lift shown"),
        ("st_tip_now", FORMULAS["st_tip_now"], "deg", "derived", "station tip shown"),
    ]
    sh = sc.params(doc, rows)
    doc.recompute()
    g = {k: [] for k in ("fixed", "skirt", "tray", "carriage", "spade", "spade_car", "bin",
                         "st_fixed", "st_move", "st_show", "hand", "pin", "cplate")}
    F = g["fixed"]

    # --- body and drive (fixed) ---
    box(doc, "Ground (reference)", 1000, 1000, 10, ("axle_x - 500", -500, -10), color=(0.4, 0.65, 0.35),
        transparency=60)
    if not rig:
        cyl(doc, "Turning circle (ground)", "body_d / 2", 1, ("axle_x", 0, 0), color=(0.95, 0.8, 0.2),
            transparency=60)
    if not rig:
        F.append(cyl(doc, "Deck", "body_d / 2", 6, ("axle_x", 0, "deck_z"), color=BODY, transparency=70))
        outer = cyl(doc, "skirt outer", "body_d / 2", "deck_z - ground_clear", ("axle_x", 0, "ground_clear"))
        inner = cyl(doc, "skirt inner", "body_d / 2 - 3", "deck_z - ground_clear + 2", ("axle_x", 0, "ground_clear - 1"))
        skirt = doc.addObject("Part::Cut", "Body_skirt")
        skirt.Label = "Body skirt (wheels poke through; door for the bin at the rear)"
        skirt.Base, skirt.Tool = outer, inner
        if App.GuiUp:
            outer.ViewObject.Visibility = inner.ViewObject.Visibility = False
            skirt.ViewObject.ShapeColor = BODY
            skirt.ViewObject.Transparency = 82
        g["skirt"].append(skirt)
    for side, s in (("L", ""), ("R", "-")):
        y = "track / 2 - wheel_w / 2" if not s else "-track / 2 - wheel_w / 2"
        F.append(cyl(doc, "Drive wheel 10in " + side, "wheel_d / 2", "wheel_w", ("axle_x", y, "wheel_d / 2"),
                     axis="y", color=DARK))
        for end, x in (("front", "axle_x + caster_x"), ("rear", "axle_x - caster_x")):
            F.append(cyl(doc, "Caster 3in %s %s" % (end, side), "caster_d / 2", 25,
                         (x, "%scaster_y - 12.5" % s, "caster_d / 2"), axis="y", color=DARK))
            F.append(box(doc, "Caster fork %s %s" % (end, side), 30, 35, "ground_clear - caster_d / 2 + 5",
                         ("%s - 15" % x, "%scaster_y - 17.5" % s, "caster_d / 2"), color=STEEL))
        F.append(cyl(doc, "Lift rod " + side, "rod_d / 2", "deck_z - 15", ("pivot_x", "%srod_y" % s, 15),
                     color=STEEL))
        F.append(cyl(doc, "Spade rail " + side, "rod_d / 2", "spade_reach + 35",
                     ("lip_x + 5", "%srail_y" % s, "rail_z"), axis="x", color=STEEL))  # starts past the lip
        F.append(box(doc, "Bin rail " + side, "bin_l + 10", 20, 6,
                     ("bin_x0 - 5", "%s(bin_w / 2) - 10" % s if s else "bin_w / 2 - 10", "ground_clear - 6"),
                     color=STEEL))

    # --- lift carriage -> tilt yoke -> rubber -> stub -> tray ---
    car = part(doc, "Lift carriage",
               placement="placement(vector(pivot_x; 0; pivot_h + lift); rotation(vector(0; 0; 1); 0))")
    for side, y in (("L", "rod_y - block / 2"), ("R", "-rod_y - block / 2")):
        g["carriage"].append(box(doc, "Carriage block " + side, "block", "block", "block * 1.4",
                                 ("-block / 2", y, "-block * 0.7"), parent=car, color=(0.9, 0.9, 0.9)))
    yoke = part(doc, "Tilt yoke", car, placement="placement(vector(0; 0; 0); rotation(vector(0; 1; 0); -tilt))")
    T = g["tray"]
    for side, y in (("L", "y_arm"), ("R", "-y_arm - arm_t")):
        T.append(box(doc, "Yoke arm " + side, "arm_w", "arm_t", "arm_below + yoke_h + 10",
                     ("-arm_w / 2", y, "-arm_below"), parent=yoke, color=(0.85, 0.55, 0.15)))
    T.append(box(doc, "Yoke crossbar", "arm_w", "2 * (y_arm + arm_t)", 10, ("-arm_w / 2", "-y_arm - arm_t", "yoke_h"),
                 parent=yoke, color=(0.85, 0.55, 0.15)))
    for side, y in (("L", "y_arm"), ("R", "-rod_y - block / 2")):  # short pins, clear of the stub
        g["carriage"].append(cyl(doc, "Pivot pin " + side, 4, "rod_y + block / 2 - y_arm", (0, y, 0),
                                 axis="y", parent=yoke, color=RED))
    cam_arm = part(doc, "Cam arm", yoke, placement="placement(vector(0; 0; 0); rotation(vector(0; 1; 0); -cam_arm_ang))")
    T.append(box(doc, "Cam arm bar", "cam_arm_r + arm_w / 2", "arm_t", "arm_w", ("-arm_w / 2", "y_cam", "-arm_w / 2"),
                 parent=cam_arm, color=(0.85, 0.55, 0.15)))
    g["pin"].append(cyl(doc, "Follower pin", "pin_d / 2", "y_cplate + cam_plate_t + 3 - y_cam",
                        ("cam_arm_r", "y_cam", 0), axis="y", parent=cam_arm, color=RED))
    T.append(cyl(doc, "Rubber mount", "rubber_d / 2", "rubber_h", (0, 0, "yoke_h - rubber_h"), parent=yoke,
                 color=RUBBER))
    T.append(cyl(doc, "Tube stub 1in (push-pin)", "stub_od / 2", "stub_len", (0, 0, "socket_z - pivot_h"),
                 parent=yoke, color=ALU))
    tr = sc.tray(doc, yoke)
    tr.setExpression("Placement", sc.E("placement(vector(tray_back_dx; 0; -pivot_h); rotation(vector(0; 0; 1); 0))"))
    T.extend(o for o in tr.OutList if o.isDerivedFrom("Part::Feature"))

    # --- cam plate with the tilt slot (left side, fixed) ---
    path = cg.cam_path(p, 601)
    xs, zs = [x for x, _ in path], [z for _, z in path]
    cx0, cx1, cz0, cz1 = min(xs) - 30, max(xs) + 30, max(5.0, min(zs) - 30), max(zs) + 30
    blank = box(doc, "cam plate blank", cx1 - cx0, "cam_plate_t", cz1 - cz0, (cx0, "y_cplate", cz0))
    y0 = sh.get("y_cplate") - 1
    outline = cg.slot_outline(path, p["pin_d"] / 2 + p["slot_clear"])
    slot = doc.addObject("Part::Feature", "Cam_slot")
    slot.Label = "Tilt cam slot (generated by compact_geom.py)"
    slot.Shape = Part.Face(Part.makePolygon([V(x, y0, z) for x, z in outline] + [V(outline[0][0], y0, outline[0][1])])
                           ).extrude(V(0, p["cam_plate_t"] + 2, 0))
    cplate = doc.addObject("Part::Cut", "Cam_plate")
    cplate.Label = "Cam plate (with tilt slot)"
    cplate.Base, cplate.Tool = blank, slot
    if App.GuiUp:
        blank.ViewObject.Visibility = slot.ViewObject.Visibility = False
        cplate.ViewObject.ShapeColor = (0.88, 0.76, 0.55)
        cplate.ViewObject.Transparency = 35
    g["cplate"].append(cplate)
    p["cam_plate"] = (cx0, cx1, cz0, cz1)
    for nm, val in (("cam_x0", cx0), ("cam_x1", cx1)):
        r = 2
        while sh.getContents("A%d" % r):
            r += 1
        sh.set("A%d" % r, nm)
        sh.set("B%d" % r, "%.2f" % val)
        sh.setAlias("B%d" % r, nm)
        sh.set("C%d" % r, "mm")
        sh.set("D%d" % r, "derived")
        sh.set("E%d" % r, "'script: cam plate %s edge (from the slot path)" % ("rear" if nm == "cam_x0" else "front"))
        sh.setBackground("D%d" % r, sc.STATUS_COLOR["derived"])
    doc.recompute()
    if rig:
        rig_frame(doc, g)
        hand_inputs(doc, g, car)

    # --- spade ---
    spc = part(doc, "Spade carriage", placement="placement(vector(spade_x; 0; 0); rotation(vector(0; 0; 1); 0))")
    for side, s in (("L", ""), ("R", "-")):
        g["spade_car"].append(box(doc, "Spade rail block " + side, 30, 24, 24,
                                  (2, "%srail_y - 12" % s, "rail_z - 12"), parent=spc, color=(0.9, 0.9, 0.9)))
        g["spade_car"].append(cyl(doc, "Spade guide rod " + side, 4, "rail_z - spade_mast + 10",
                                  (1, "%s(rail_y - 18)" % s, "spade_mast - 10"), parent=spc, color=STEEL))
    sp = part(doc, "Spade", spc, placement="placement(vector(0; 0; spade_up); rotation(vector(0; 0; 1); 0))")
    if rig:
        H = g["hand"]
        for side, s_ in (("L", ""), ("R", "-")):
            H.append(cyl(doc, "Spade push rod " + side, 5, 120, (32, "%srail_y" % s_, "rail_z"), axis="x", parent=spc,
                         color=STEEL))
        H.append(box(doc, "Spade push handle (luggage scale here)", 25, "2 * rail_y + 60", 25,
                     (152, "-rail_y - 30", "rail_z - 12"), parent=spc, color=HAND))
        H.append(cyl(doc, "Spade lift cord", 1.5, "deck_z - spade_mast - 10 - spade_up", (-1, 0, "spade_mast + 10"),
                     parent=sp, color=CORD))
        H.append(cyl(doc, "Spade lift knob (luggage scale here)", 15, 30, (-1, 0, "deck_z + 30"), parent=sp,
                     color=HAND))
    S = g["spade"]
    S.append(box(doc, "Spade blade", "spade_t", "spade_w", "spade_h", (0, "-spade_w / 2", 0), parent=sp,
                 color=(0.72, 0.72, 0.76)))
    S.append(cyl(doc, "Spade stub 1in", "stub_od / 2", "spade_stub", ("spade_t + stub_od / 2", 0, "spade_h"),
                 parent=sp, color=ALU))
    S.append(box(doc, "Spade crossbar", 25.4, "2 * (rail_y - 12)", 10, (-11, "-(rail_y - 12)", "spade_mast"),
                 parent=sp, color=(0.85, 0.55, 0.15)))

    # --- carrier bin: slides out (bin_out), rides the station forks up (st_lift), tips (st_tip_now)
    #     about its far top edge. Built relative to that edge. ---
    bo = part(doc, "Bin travel", placement="placement(vector(-bin_out; 0; st_lift); rotation(vector(0; 0; 1); 0))")
    bt = part(doc, "Bin tip", bo, placement="placement(vector(bin_x0; 0; bin_top); "
                                            "rotation(vector(0; 1; 0); -st_tip_now))")
    B = g["bin"]
    B.append(box(doc, "Bin floor", "bin_l", "bin_w", "bin_wall", (0, "-bin_w / 2", "-bin_h"), parent=bt, color=BIN))
    for nm, pos, dims in (("Bin rear wall", (0, "-bin_w / 2", "-bin_h"), ("bin_wall", "bin_w", "bin_h")),
                          ("Bin front wall", ("bin_l - bin_wall", "-bin_w / 2", "-bin_h"), ("bin_wall", "bin_w", "bin_h")),
                          ("Bin side L", (0, "bin_w / 2 - bin_wall", "-bin_h"), ("bin_l", "bin_wall", "bin_h")),
                          ("Bin side R", (0, "-bin_w / 2", "-bin_h"), ("bin_l", "bin_wall", "bin_h"))):
        B.append(box(doc, nm, dims[0], dims[1], dims[2], pos, parent=bt, color=BIN, transparency=30))

    # --- station: can, posts, carriage + forks (tip with the bin), spill lip ---
    SF, SM, SS = g["st_fixed"], g["st_move"], g["st_show"]
    SS.append(box(doc, "Station ground", 1400, 1200, 10, ("can_x1 - can_d - 100", -600, -10),
                  color=(0.4, 0.65, 0.35), transparency=60))
    cout = box(doc, "can outer", "can_d", "can_w", "can_h", ("can_x1 - can_d", "-can_w / 2", 0))
    cin = box(doc, "can inner", "can_d - 8", "can_w - 8", "can_h", ("can_x1 - can_d + 4", "-can_w / 2 + 4", 20))
    can = doc.addObject("Part::Cut", "Trash_can")
    can.Label = "Trash can (stand-in, unmodified)"
    can.Base, can.Tool = cout, cin
    if App.GuiUp:
        cout.ViewObject.Visibility = cin.ViewObject.Visibility = False
        can.ViewObject.ShapeColor = (0.25, 0.3, 0.3)
        can.ViewObject.Transparency = 40
    SF.append(can)
    for side, s in (("L", ""), ("R", "-")):
        SF.append(box(doc, "Station post " + side, "post_w", "post_w", "bin_top + st_lift_max + 40",
                      ("st_px - post_w / 2", "%spost_y - post_w / 2" % s, 0), color=STEEL))
        SF.append(box(doc, "Station foot " + side, 400, "post_w", "post_w",
                      ("st_px - 200", "%spost_y - post_w / 2" % s, 0), color=STEEL))
    # spill lip: 150 mm plate sloping 20 deg down into the can from just under the tip edge
    SF.append(sc.prim(doc, "Part::Box", "Spill lip (bridges the can rim)",
                      {"Length": 150, "Width": "bin_w - 10", "Height": 3},
                      ("st_px - 144", "-(bin_w - 10) / 2", "can_h - 11"),
                      rot=App.Rotation(V(0, 1, 0), -20), color=STN))
    stc = part(doc, "Station carriage", placement="placement(vector(0; 0; st_lift); rotation(vector(0; 0; 1); 0))")
    for side, s in (("L", ""), ("R", "-")):
        SM.append(box(doc, "Station slide " + side, "post_w + 16", "post_w + 16", 60,
                      ("st_px - post_w / 2 - 8", "%spost_y - post_w / 2 - 8" % s, "bin_top - 30"),
                      parent=stc, color=(0.9, 0.9, 0.9)))
    stt = part(doc, "Station tip", stc, placement="placement(vector(st_px; 0; bin_top); "
                                                  "rotation(vector(0; 1; 0); -st_tip_now))")
    for side, y in (("L", "bin_w / 2 + 12"), ("R", "-post_y")):  # side pins only: the bin and spill lip pass between
        SM.append(cyl(doc, "Station tip pin " + side, 10, "post_y - bin_w / 2 - 12", (0, y, 0), axis="y", parent=stt,
                      color=RED))
    for side, s in (("L", ""), ("R", "-")):
        SM.append(box(doc, "Fork " + side, "bin_l - 10", 25, 8, (5, "%s(bin_w / 4) - 12.5" % s if s else "bin_w / 4 - 12.5",
                                                               "-bin_h - 8"), parent=stt, color=STN))
        SM.append(box(doc, "Fork arm " + side, 25, 12, "bin_h + 8", (-25, "%s(bin_w / 2 + 6) - 6" % s if s else
                                                                    "bin_w / 2 + 6 - 6", "-bin_h - 8"),
                      parent=stt, color=STN))
    SM.append(box(doc, "Fork crossbar", 25, "bin_w + 24", 8, (-25, "-bin_w / 2 - 12", "-bin_h - 8"), parent=stt,
                  color=STN))
    doc.recompute()
    g["_station_parts"] = [stc] + [o for o in (SF + SS)]
    return doc, sh, g, p


def movers(doc):
    return [o for o in doc.Objects if o.TypeId == "App::Part" and o.ExpressionEngine]


def set_vals(doc, sh, mv, **kw):
    for k, v in kw.items():
        sh.set(k, "%.3f" % v)
    doc.recompute([sh] + mv)


def restore(doc, sh):
    for k, f in FORMULAS.items():
        sh.set(k, f)
    doc.recompute()


def show_station(g, on):
    if App.GuiUp:
        for o in g["_station_parts"]:
            o.ViewObject.Visibility = on


def sequence(p, sh, n=24):
    """Robot cycle as dicts: reach -> pull -> spade up/out -> carry -> tip into bin -> down."""
    lip = sh.get("lip_x")
    far, near, up = lip + p["spade_reach"], lip + p["spade_gap"], p["spade_park_up"]
    lc, ld = p["lift_c"], p["lift_d"]

    def ramp(a, b, k=n):
        return [a + (b - a) * smooth(i / k) for i in range(k + 1)]
    seq = [(0, far, 0)] * 4
    seq += [(0, x, 0) for x in ramp(far, near)]
    seq += [(0, near, u) for u in ramp(0, up, n // 3)]
    seq += [(0, x, up) for x in ramp(near, far, n // 2)]
    seq += [(lf, far, up) for lf in ramp(0, lc, n // 2)] + [(lc, far, up)] * 6
    seq += [(lf, far, up) for lf in ramp(lc, ld, n * 2)] + [(ld, far, up)] * 8
    seq += [(lf, far, up) for lf in ramp(ld, 0, n * 2)] + [(0, far, 0)] * 2
    return [dict(lift=a, spade_x=b, spade_up=c) for a, b, c in seq]


def station_sequence(sh, n=24):
    ho, sl, tip = sh.get("handoff"), sh.get("st_lift_max"), sh.get("st_tip")

    def ramp(a, b, k=n):
        return [a + (b - a) * smooth(i / k) for i in range(k + 1)]
    seq = [(0, 0, 0)] * 4 + [(x, 0, 0) for x in ramp(0, ho, n // 2)]
    seq += [(ho, z, 0) for z in ramp(0, sl, n * 2)] + [(ho, sl, t) for t in ramp(0, tip)] + [(ho, sl, tip)] * 8
    seq += [(ho, sl, t) for t in ramp(tip, 0)] + [(ho, z, 0) for z in ramp(sl, 0, n * 2)]
    seq += [(x, 0, 0) for x in ramp(ho, 0, n // 2)] + [(0, 0, 0)] * 2
    return [dict(bin_out=a, st_lift=b, st_tip_now=c) for a, b, c in seq]


def _shapes(g, keys):
    return {k: [(o.Label, sc.global_shape(o)) for o in g[k]] for k in keys}


def _hits(S, pairs, skip=()):
    out = set()
    for a, b in pairs:
        for na, sa in S[a]:
            for nb, sb in S[b]:
                if (na, nb) not in skip and sc.overlap(sa, sb) > 1.0:
                    out.add("%s/%s" % (na, nb))
    return out


def sweep_checks(doc, sh, g, p):
    mv = movers(doc)
    pairs = (("tray", "fixed"), ("tray", "spade"), ("tray", "spade_car"), ("carriage", "spade"), ("tray", "bin"),
             ("carriage", "bin"), ("spade", "fixed"), ("spade_car", "fixed"), ("bin", "fixed"), ("spade", "bin"),
             ("tray", "skirt"), ("spade", "skirt"), ("tray", "cplate"), ("carriage", "cplate"), ("pin", "fixed"),
             ("pin", "bin"), ("cplate", "fixed"), ("cplate", "bin"))
    skip = {("Spade rail block L", "Spade rail L"), ("Spade rail block R", "Spade rail R")}
    hits, top, rmax, pin_in = set(), 0.0, 0.0, 0.0
    ax = sh.get("axle_x")
    keys = ("fixed", "skirt", "tray", "carriage", "spade", "spade_car", "bin", "pin", "cplate")
    for st in sequence(p, sh, 12):
        set_vals(doc, sh, mv, **st)
        S = _shapes(g, keys)
        hits |= _hits(S, pairs, skip)
        pin_in = max(pin_in, sc.overlap(S["pin"][0][1], S["cplate"][0][1]))
        for k in ("tray", "carriage", "spade", "spade_car", "pin"):
            top = max([top] + [s.BoundBox.ZMax for _, s in S[k]])
        for k in ("tray", "carriage", "spade", "spade_car", "fixed", "bin", "cplate"):
            for nm, s in S[k]:
                if nm.startswith("Deck"):
                    continue
                for e in s.Edges:
                    for v in e.discretize(12):
                        rmax = max(rmax, math.hypot(v.x - ax, v.y))
    # where the tray's lip ends up at the tip (waste exits there)
    set_vals(doc, sh, mv, lift=p["lift_d"], spade_x=sh.get("lip_x") + p["spade_reach"], spade_up=p["spade_park_up"])
    lip = [x for x, _ in place(p, [(p["stub_od"] / 2 + p["bracket_t"] + p["tray_depth"], -p["pivot_h"])],
                               p["lift_d"], -p["dump_tilt"])][0]
    restore(doc, sh)
    return sorted(hits), top, rmax, lip, pin_in


def station_checks(doc, sh, g):
    mv = movers(doc)
    hits = set()
    for st in station_sequence(sh, 8):
        set_vals(doc, sh, mv, **st)
        S = _shapes(g, ("bin", "st_fixed", "st_move", "fixed", "skirt"))
        moving = st["bin_out"] > 0
        pairs = [("bin", "st_fixed"), ("st_move", "st_fixed")]
        if moving:
            pairs += [("bin", "fixed")]
        hits |= _hits(S, pairs, skip={("Station slide L", "Station post L"), ("Station slide R", "Station post R"),
                                     ("Station tip pin L", "Station post L"), ("Station tip pin R", "Station post R")})
        hits |= {h for h in _hits(S, [("st_move", "fixed"), ("st_move", "skirt")])}
    restore(doc, sh)
    return sorted(hits)


def save_gifs(doc, sh, g, p, rig=False, size=(900, 560), ms=70):
    import FreeCADGui as Gui
    from PIL import Image, ImageDraw
    mv = movers(doc)
    Gui.ActiveDocument = Gui.getDocument(doc.Name)
    v = Gui.ActiveDocument.ActiveView
    v.setAnimationEnabled(False)
    v.setCameraType("Orthographic")
    tmp = tempfile.mkdtemp(prefix="compact_")
    out = []
    jobs = (("motion", False, sequence(p, sh)), ("station", True, station_sequence(sh)))
    try:
        for stem, station, seq in jobs:
            show_station(g, station)
            for view in ("side", "angle"):
                (v.viewFront if view == "side" else v.viewIsometric)()
                set_vals(doc, sh, mv, **(seq[len(seq) // 2]))
                Gui.updateGui()
                v.fitAll()
                imgs = []
                for i, st in enumerate(seq):
                    set_vals(doc, sh, mv, **st)
                    Gui.updateGui()
                    f = os.path.join(tmp, "%s_%s_%03d.png" % (stem, view, i))
                    v.saveImage(f, size[0], size[1], "White")
                    im = Image.open(f).convert("RGB")
                    if station:
                        txt = "Station: bin out %3.0f mm   lift %3.0f mm   tip %3.0f deg" % (
                            st["bin_out"], st["st_lift"], st["st_tip_now"])
                    else:
                        lf = st["lift"]
                        step = ("pick up" if lf == 0 and st["spade_up"] == 0 else "spade parks" if lf == 0 else
                                "travel" if lf <= p["lift_c"] + 0.5 else "tip into bin")
                        txt = "%s   %-12s lift %3.0f mm   tilt %+4.0f deg" % (
                            "V1 motion rig (by hand)" if rig else "Compact concept", step, lf, tilt_at(p, lf))
                    ImageDraw.Draw(im).text((12, 10), txt + "   (provisional dimensions)", fill=(0, 0, 0))
                    imgs.append(im.convert("P", palette=Image.ADAPTIVE, colors=128))
                path = os.path.join(IMG, "%s_%s_%s.gif" % (STEM[rig], stem, view))
                imgs[0].save(path, save_all=True, append_images=imgs[1:], duration=ms, loop=0, optimize=True)
                out.append(path)
    finally:
        restore(doc, sh)
        show_station(g, False)
    return out


def main(gif=True, rig=False):
    doc, sh, g, p = build(rig)
    # deck height and body size from the whole motion, then re-check
    _, top, rmax, _, _ = sweep_checks(doc, sh, g, p)
    sh.set("deck_z", "%.1f" % math.ceil(top + p["top_margin"]))
    sh.set("body_d", "%.1f" % (2 * math.ceil(rmax + 5)))
    doc.recompute()
    hits, top, rmax, lip, pin_in = sweep_checks(doc, sh, g, p)
    st_hits = station_checks(doc, sh, g)
    deck, bd = sh.get("deck_z"), sh.get("body_d")
    vol = (p["bin_l"] - 4) * (p["bin_w"] - 4) * (p["bin_h"] - 2) / 1e6
    pa, pa_at, slow = cg.cam_check(p)
    pa_act, _ = cg.cam_check_active(p)
    gr, gr_at = cg.gravity_return(p)
    print("collisions over the whole cycle:", "; ".join(hits) if hits else "none")
    print("follower pin vs slotted plate (should be 0): %.2f mm3" % pin_in)
    print("station collisions:", "; ".join(st_hits) if st_hits else "none")
    print("lift: travel %.0f mm, tip into bin %.0f mm (tilt -%.0f over the last %.0f mm)"
          % (p["lift_c"], p["lift_d"], p["dump_tilt"], p["tip_zone"]))
    print("cam: worst pressure angle %.0f deg (%.0f where the tilt is moving fast); slowest pin %.2f x lift"
          % (pa, pa_act, slow))
    print("gravity return: tray CoM rises at most %.2f mm per mm the carriage drops (at lift %.0f); the carriage "
          "must weigh > %.2f x (tray + load)" % (-gr, gr_at, max(0.0, -gr)))
    print("tray lip at the tip: x %.0f -> %s the bin (x %.0f to %.0f)"
          % (lip, "over" if p["bin_x0"] < lip < p["bin_x1"] else "OUTSIDE", p["bin_x0"], p["bin_x1"]))
    print("carrier bin: %.1f L" % vol)
    if rig:
        x0, x1 = p["bin_x0"] - 5, sh.get("lip_x") + p["spade_reach"] + 80
        print("rig frame: %.0f long x %.0f wide (incl. wheels) x %.0f tall (deck top); handles above"
              % (x1 - x0, p["track"] + p["wheel_w"], deck + 12.7))
    else:
        print("robot: %.0f mm round (turning circle), deck top %.0f mm" % (bd, deck + 6))
        print("static tip-over (com_h %.0f mm, a guess): side-on %.0f deg, nose up/down %.0f deg"
              % (p["com_h"], sh.get("tip_side"), sh.get("tip_fore")))
    print("station: lift %.0f mm, posts %.0f mm tall, bin handed over %.0f mm"
          % (sh.get("st_lift_max"), sh.get("bin_top") + sh.get("st_lift_max") + 40, sh.get("handoff")))
    doc.saveAs(FCSTD[rig])
    if App.GuiUp:
        os.makedirs(IMG, exist_ok=True)
        for pose, name in ((1, "reach"), (2, "pull"), (3, "travel"), (4, "tip"), (5, "station-handoff"),
                           (6, "station-dump")):
            show_station(g, pose >= 5)
            sh.set("pose", str(pose))
            doc.recompute()
            views = ("side", "angle", "top") if pose == 1 else ("side", "angle")
            sc.screenshots(doc, IMG, "%s_%s" % (STEM[rig], name), views=views)
        show_station(g, False)
        sh.set("pose", "1")
        doc.recompute()
        if gif:
            for f in save_gifs(doc, sh, g, p, rig):
                print("saved", f)
        doc.save()
    print("Saved", FCSTD[rig])
    return p


if __name__ == "__main__":
    main()
