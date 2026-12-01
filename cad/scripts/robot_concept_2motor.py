# -*- coding: utf-8 -*-
"""Model 2 - robot concept, 2 mechanism motors (concept only, simple boxes and cylinders).

Under-body layout (D25). Everything except the two motors is passive:

* Tray: its 12 in handle bar hangs from a tip pivot on the coupler of a
  parallelogram linkage (two equal flat-bar links, bolt pivots) on one side of the
  tray. Gravity lowers it; motor 1 lifts it with a cord (cord not modeled). At the
  top of the lift a fixed stop catches the tail lever and tips the tray back
  into the rear hopper.
* Spade: its 12 in handle bar is clamped rigidly to the coupler of a second
  parallelogram linkage, so it follows the ground but never changes angle. The
  linkage hangs from a carriage that bridges two parallel horizontal drawer slides
  under the roof (spaced apart to stop twisting), driven by motor 2. A follower pin
  on the coupler rides a fixed side rail on the way out (spade held up) and drops
  off its end beyond the waste; pulled back, the spade drags along the ground into
  the tray, and a ramp at the tray lifts the pin back onto the rail.
* Link direction: both linkages lean so a push from the waste presses the tool
  down, not up (spade links slope down toward the tray, tray links slope down
  toward the front).

Params `step`: 1 tray down / spade home, 2 spade out and dropped, 3 spade pulled
to the tray, 4 tray lifted and tipped into the hopper. Change it and Recompute.

Coordinates: X forward (robot front, tray lip faces +X), Z up, ground Z = 0,
X = 0 at the tray tip pivot (tray down).

Run in the FreeCAD Python console:
    p = r"<repo>/cad/scripts/robot_concept_2motor.py"
    exec(open(p).read(), {"__file__": p, "__name__": "__main__"})
"""
import os
import sys

import FreeCAD as App

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import simplecad as sc  # noqa: E402
from simplecad import box, cyl, part  # noqa: E402

REPO = os.path.dirname(os.path.dirname(HERE))
FCSTD = os.path.join(REPO, "cad", "robot-concept-2motor.FCStd")
IMG = os.path.join(REPO, "docs", "img")

L = "listing (references/pawler-listing-specs.md), not measured"
C = "concept placeholder"
ROWS = [
    ("step", 1, "-", "provisional", "view control: 1 down/home, 2 spade out, 3 spade at tray, 4 tray tipped"),
    # tray and bars
    ("tray_width", 228.6, "mm", "provisional", L + " (9 in)"),
    ("tray_depth", 241.3, "mm", "provisional", L + " (9.5 in)"),
    ("tray_back_h", 76.2, "mm", "provisional", L + " (3 in)"),
    ("tray_lip_h", 0, "mm", "provisional", L + ": sides slope to ~0 at the lip"),
    ("tray_sheet", 1.5, "mm", "provisional", "assumed sheet thickness"),
    ("socket_z", 38, "mm", "provisional", "bar bottom above tray floor (socket at centre of back wall per photos)"),
    ("bracket_t", 3, "mm", "provisional", "socket bracket between bar and back wall"),
    ("bar_len", 304.8, "mm", "measured", "measurements.md s3: first bar ~12 in (owner, approx.)"),
    ("bar_od", 25.4, "mm", "measured", "measurements.md s3: ~1 in (owner, approx.)"),
    ("spade_head_w", 135, "mm", "provisional", L + " (5.3 in)"),
    ("spade_head_h", 100, "mm", "provisional", "not in listing - measure (measurements.md s2)"),
    ("spade_head_t", 1.5, "mm", "provisional", "assumed sheet thickness"),
    # linkages
    ("link_w", 25.4, "mm", "provisional", "1 x 1/8 in aluminum flat bar"),
    ("link_t", 3.2, "mm", "provisional", "1 x 1/8 in aluminum flat bar"),
    ("pin_d", 6.35, "mm", "provisional", "1/4-20 bolt pivots"),
    ("tl_len", 200, "mm", "provisional", C + ": tray link length (pivot to pivot)"),
    ("tl_gap", 60, "mm", "provisional", C + ": vertical spacing of the two tray links"),
    ("tl_down", -25, "deg", "provisional", C + ": tray link angle, tray on ground (neg = below horizontal)"),
    ("tl_up", 5, "deg", "provisional", C + ": tray link angle at the top of the lift"),
    ("tip_max", 180, "deg", "provisional", "tip needed for a REAR hopper with the pivot at the bar top (D27)"),
    ("tail_len", 60, "mm", "provisional", C + ": tail lever that meets the tip stop"),
    ("sl_len", 170, "mm", "provisional", C + ": spade link length"),
    ("sl_gap", 50, "mm", "provisional", C + ": vertical spacing of the two spade links"),
    ("sl_down", -30, "deg", "provisional", C + ": spade link angle, head on ground"),
    ("sl_up", 0, "deg", "provisional", C + ": spade link angle when held up by the rail"),
    ("clamp_from_top", 30, "mm", "provisional", C + ": spade coupler pivot below the bar top"),
    ("fx", -15, "mm", "provisional", C + ": follower pin x from the spade coupler pivot"),
    ("fz", -30, "mm", "provisional", C + ": follower pin z from the spade coupler pivot"),
    # spade slides
    ("slide_len", 355.6, "mm", "provisional", "14 in slide pair (BOM item 1); check datasheet"),
    ("slide_h", 45, "mm", "provisional", "typical ball-bearing slide; check datasheet"),
    ("slide_t", 12.7, "mm", "provisional", "typical ball-bearing slide; check datasheet"),
    ("slide_sp", 300, "mm", "provisional", "owner: two parallel slides spaced apart (centre to centre)"),
    # process
    ("tray_gap", 15, "mm", "provisional", "D27: tray 1-2 cm behind the waste"),
    ("waste_len", 150, "mm", "provisional", "phase1 doc s2.5; measure (measurements.md s5)"),
    ("waste_h", 50, "mm", "provisional", "placeholder; measure (measurements.md s5)"),
    ("far_margin", 25, "mm", "provisional", "D27: spade 2-3 cm beyond the waste"),
    ("park_extra", 60, "mm", "provisional", C + ": spade parks this far past the drop point so the tray can tip"),
    ("ramp_lead", 40, "mm", "provisional", C + ": ramp starts this far in front of the lip stop"),
    ("ramp_over", 100, "mm", "provisional", C + ": ramp ends this far behind the lip stop"),
    ("rail_t", 8, "mm", "provisional", C),
    ("rail_h", 10, "mm", "provisional", C),
    # body
    ("ground_clear", 100, "mm", "provisional", "D25: >= ~100 mm"),
    ("hopper_len", 300, "mm", "provisional", C),
    ("hopper_w", 220, "mm", "provisional", C),
    ("hopper_gap", 30, "mm", "provisional", C + ": hopper front wall behind the tip pivot"),
    ("body_w", 400, "mm", "provisional", C),
    ("panel_t", 3, "mm", "provisional", C),
    ("wheel_d", 165.1, "mm", "provisional", "6.5 in hoverboard hub wheel (D17 candidate)"),
    ("wheel_w", 55, "mm", "provisional", "hoverboard hub wheel, typical"),
    ("wheel_inset", 100, "mm", "provisional", C),
    ("motor_l", 70, "mm", "provisional", "motor placeholder box"),
    ("motor_d", 40, "mm", "provisional", "motor placeholder box"),
    # derived: tray
    ("pivot_z0", "=socket_z + bar_len", "mm", "derived", "tray tip pivot height, tray down"),
    ("tl_h1x", "=-tl_len * cos(tl_down)", "mm", "derived", "tray lower link fixed pivot x"),
    ("tl_h1z", "=pivot_z0 - tl_len * sin(tl_down)", "mm", "derived", "tray lower link fixed pivot z"),
    ("tl_y", "=tray_width / 2 + 30", "mm", "derived", "tray linkage plane, outside the tray"),
    ("tray_lift_top", "=tl_len * (sin(tl_up) - sin(tl_down))", "mm", "derived", "tray lift at the top"),
    ("tray_ang", "=step == 4 ? tl_up : tl_down", "deg", "derived", "tray link angle in the shown step"),
    ("tray_tip", "=step == 4 ? tip_max : 0", "deg", "derived", "tray tip in the shown step"),
    ("tray_back_x", "=bar_od / 2 + bracket_t", "mm", "derived", "tray back wall x from the tip pivot"),
    ("lip_x", "=tray_back_x + tray_depth", "mm", "derived", "tray lip x, tray down"),
    ("swing_r", "=sqrt(lip_x ^ 2 + (bar_len + socket_z) ^ 2)", "mm", "derived",
     "tray swing radius about the tip pivot (lip corner)"),
    ("c1x_top", "=tl_h1x + tl_len * cos(tl_up)", "mm", "derived", "tip pivot x at the top of the lift"),
    ("roof_under", "=pivot_z0 + tray_lift_top + swing_r + slide_t + 30", "mm", "derived",
     "underside of roof: clears the tray's tip swing + spade slides"),
    # derived: spade
    ("x_in", "=lip_x + spade_head_t / 2 + 2", "mm", "derived", "spade bar x when it reaches the lip"),
    ("x_out", "=lip_x + tray_gap + waste_len + far_margin", "mm", "derived", "spade bar x beyond the waste"),
    ("sl_c1z_down", "=spade_head_h + bar_len - clamp_from_top", "mm", "derived", "spade coupler pivot z, head on ground"),
    ("sl_h1z", "=sl_c1z_down - sl_len * sin(sl_down)", "mm", "derived", "spade lower link pivot on the carriage"),
    ("spade_lift", "=sl_len * (sin(sl_up) - sin(sl_down))", "mm", "derived", "spade head height when on the rail"),
    ("cx_in", "=x_in + sl_len * cos(sl_down)", "mm", "derived", "carriage x, spade down at the lip"),
    ("cx_out", "=x_out + sl_len * cos(sl_down)", "mm", "derived", "carriage x, spade down beyond the waste"),
    ("rail_x0", "=x_in - ramp_over", "mm", "derived", "rail start (top of ramp)"),
    ("cx_home", "=rail_x0 + sl_len * cos(sl_up) - fx", "mm", "derived", "carriage x at home (pin at rail start)"),
    ("rail_x1", "=cx_out - sl_len * cos(sl_up) + fx", "mm", "derived", "rail end: the pin drops off here"),
    ("rail_top", "=sl_h1z + sl_len * sin(sl_up) + fz - pin_d / 2", "mm", "derived", "rail top surface"),
    ("ramp_z0", "=sl_c1z_down + fz - pin_d / 2 - 2", "mm", "derived", "ramp low end, just under the pin"),
    ("rail_y", "=tray_width / 2 + 15", "mm", "derived", "rail and ramp plane, outside the tray"),
    ("cx_park", "=cx_out + park_extra", "mm", "derived", "carriage x while the tray tips (out of its swing)"),
    ("spade_travel", "=cx_park - cx_home", "mm", "derived", "slide travel used (must be < slide_len)"),
    ("spade_cx", "=step == 1 ? cx_home : (step == 2 ? cx_out : (step == 3 ? cx_in : cx_park))", "mm", "derived", "carriage x in the shown step"),
    ("spade_ang", "=step == 1 ? sl_up : sl_down", "deg", "derived", "spade link angle in the shown step"),
    # derived: body
    ("body_x0", "=-hopper_gap - hopper_len - 40", "mm", "derived", "body rear"),
    ("body_x1", "=cx_park + 80", "mm", "derived", "body front"),
    ("body_len", "=body_x1 - body_x0", "mm", "derived", "body length"),
    ("body_h", "=roof_under + panel_t", "mm", "derived", "body height above ground"),
]

BODY = (0.55, 0.6, 0.7)
STEEL = (0.35, 0.35, 0.4)
ALU = (0.8, 0.8, 0.84)
LINK = (0.85, 0.55, 0.15)
SPADE = (0.3, 0.5, 0.85)
MOTOR = (0.8, 0.15, 0.15)


def build():
    doc = sc.new_doc("robot_concept_2motor")
    sc.params(doc, ROWS)
    g = {"static": [], "tray": [], "spade": []}

    def S(o):
        g["static"].append(o)
        return o

    # --- fixed: ground, body, wheels, hopper, stops, rail, slides, motors ---
    S(box(doc, "Ground (reference)", 1600, 900, 10, (-700, -450, -10), color=(0.4, 0.65, 0.35), transparency=60))
    S(box(doc, "Waste stand-in", "waste_len", 80, "waste_h", ("lip_x + tray_gap", -40, 0), color=(0.4, 0.26, 0.12)))
    body = part(doc, "Body")
    S(box(doc, "Roof", "body_len", "body_w", "panel_t", ("body_x0", "-body_w / 2", "roof_under"),
          parent=body, color=BODY, transparency=80))
    for side, y in (("L", "body_w / 2 - panel_t"), ("R", "-body_w / 2")):
        S(box(doc, "Side panel " + side, "body_len", "panel_t", "roof_under - ground_clear",
              ("body_x0", y, "ground_clear"), parent=body, color=BODY, transparency=80))
    S(box(doc, "Front skirt", "panel_t", "body_w", "roof_under - ground_clear",
          ("body_x1 - panel_t", "-body_w / 2", "ground_clear"), parent=body, color=BODY, transparency=80))
    S(box(doc, "Rear wall", "panel_t", "body_w", "roof_under - ground_clear",
          ("body_x0", "-body_w / 2", "ground_clear"), parent=body, color=BODY, transparency=80))
    for name, x in (("rear", "body_x0 + wheel_inset"), ("front", "body_x1 - wheel_inset")):
        for side, y in (("L", "body_w / 2 + 5"), ("R", "-body_w / 2 - 5 - wheel_w")):
            cyl(doc, "Wheel %s %s (drive, hoverboard)" % (name, side), "wheel_d / 2", "wheel_w",
                (x, y, "wheel_d / 2"), axis="y", parent=body, color=(0.1, 0.1, 0.1), transparency=40)
    outer = box(doc, "hopper outer", "hopper_len", "hopper_w", "pivot_z0 - 20 - ground_clear",
                ("-hopper_gap - hopper_len", "-hopper_w / 2", "ground_clear"))
    inner = box(doc, "hopper inner", "hopper_len - 6", "hopper_w - 6", "pivot_z0 - ground_clear",
                ("-hopper_gap - hopper_len + 3", "-hopper_w / 2 + 3", "ground_clear + 3"))
    hop = doc.addObject("Part::Cut", "Hopper")
    hop.Label = "Hopper (open top)"
    hop.Base, hop.Tool = outer, inner
    body.addObject(hop)
    if App.GuiUp:
        outer.ViewObject.Visibility = inner.ViewObject.Visibility = False
        hop.ViewObject.ShapeColor = (0.95, 0.75, 0.2)
        hop.ViewObject.Transparency = 30
    S(hop)
    S(box(doc, "Tray link hanger (fixed)", 40, 6, "roof_under - tl_h1z + 20",
          ("tl_h1x - 20", "tl_y", "tl_h1z - 20"), color=STEEL))
    S(box(doc, "Tip stop (fixed)", 20, 10, "roof_under - (pivot_z0 + tray_lift_top + link_w / 4)",
          ("c1x_top - tail_len + 5", "tray_width / 2 + 6", "pivot_z0 + tray_lift_top + link_w / 4"),
          color=MOTOR))
    S(box(doc, "Spade rail (fixed)", "rail_x1 - rail_x0", "rail_t", "rail_h",
          ("rail_x0", "rail_y", "rail_top - rail_h"), color=STEEL))
    S(sc.wedge_xz(doc, "Spade ramp (fixed)", "x_in + ramp_lead - rail_x0", 0.5, "rail_top - ramp_z0", "rail_t",
                  ("x_in + ramp_lead", "rail_y", "ramp_z0"), toward_minus_x=True, color=STEEL))
    for side, y in (("L", "slide_sp / 2 - slide_h / 2"), ("R", "-slide_sp / 2 - slide_h / 2")):
        S(box(doc, "Spade slide 14in fixed " + side, "slide_len", "slide_h", "slide_t / 2",
              ("cx_home + 40 - slide_len", y, "roof_under - slide_t / 2"), color=STEEL))
    S(box(doc, "Motor 1 - tray lift (cord)", "motor_l", "motor_d", "motor_d",
          ("tl_h1x - 30 - motor_l", "tl_y - motor_d", "roof_under - motor_d"), color=MOTOR))
    S(box(doc, "Motor 2 - spade slide", "motor_l", "motor_d", "motor_d",
          ("cx_home + 40 - slide_len - motor_l - 10", "-motor_d / 2", "roof_under - motor_d"), color=MOTOR))

    # --- tray: parallelogram linkage, tip pivot, bar, tray ---
    T = g["tray"]
    for i, dz in ((1, "0"), (2, "tl_gap")):
        lk = part(doc, "Tray link %d" % i,
                  placement="placement(vector(tl_h1x; tl_y - link_t; tl_h1z + %s); "
                            "rotation(vector(0; 1; 0); -tray_ang))" % dz)
        T.append(box(doc, "Tray link bar %d" % i, "tl_len", "link_t", "link_w", (0, 0, "-link_w / 2"),
                     parent=lk, color=LINK))
    coup = part(doc, "Tray coupler",
                placement="placement(vector(tl_h1x + tl_len * cos(tray_ang); 0; tl_h1z + tl_len * sin(tray_ang)); "
                          "rotation(vector(0; 0; 1); 0))")
    T.append(box(doc, "Tray coupler plate", "link_w", "link_t", "tl_gap + link_w",
                 ("-link_w / 2", "tl_y - 2 * link_t", "-link_w / 2"), parent=coup, color=LINK))
    tip = part(doc, "Tray tip", coup, placement="placement(vector(0; 0; 0); rotation(vector(0; 1; 0); -tray_tip))")
    T.append(cyl(doc, "Tip pivot pin", "pin_d / 2", "tl_y - 2 * link_t", (0, 0, 0), axis="y",
                 parent=tip, color=STEEL))
    T.append(box(doc, "Tail lever", "tail_len", 10, "link_w / 2",
                 ("-tail_len", "tray_width / 2 + 6", "-link_w / 4"), parent=tip, color=MOTOR))
    T.append(cyl(doc, "Tray bar 1in x 12in", "bar_od / 2", "bar_len", (0, 0, "-bar_len"), parent=tip, color=ALU))
    tr = sc.tray(doc, tip)
    tr.setExpression("Placement", sc.E(
        "placement(vector(tray_back_x; 0; -bar_len - socket_z); rotation(vector(0; 0; 1); 0))"))
    T.extend(o for o in tr.OutList if o.isDerivedFrom("Part::Feature"))

    # --- spade: carriage on two slides, parallelogram linkage, rigid bar ---
    P = g["spade"]
    car = part(doc, "Spade carriage",
               placement="placement(vector(spade_cx; 0; 0); rotation(vector(0; 0; 1); 0))")
    for side, y in (("L", "slide_sp / 2 - slide_h / 2 + 2"), ("R", "-slide_sp / 2 - slide_h / 2 + 2")):
        P.append(box(doc, "Spade slide 14in moving " + side, "slide_len", "slide_h - 4", "slide_t / 2",
                     ("40 - slide_len", y, "roof_under - slide_t"), parent=car, color=ALU))
    P.append(box(doc, "Carriage cross plate", 80, "slide_sp + slide_h", 6,
                 (-40, "-(slide_sp + slide_h) / 2", "roof_under - slide_t - 6"), parent=car, color=STEEL))
    P.append(box(doc, "Spade link hanger", 30, 6, "roof_under - slide_t - 6 - sl_h1z + 15",
                 (-15, "bar_od / 2 + 2 * link_t", "sl_h1z - 15"), parent=car, color=STEEL))
    for i, dz in ((1, "0"), (2, "sl_gap")):
        lk = part(doc, "Spade link %d" % i, car,
                  placement="placement(vector(0; bar_od / 2 + link_t; sl_h1z + %s); "
                            "rotation(vector(0; 1; 0); spade_ang))" % dz)
        P.append(box(doc, "Spade link bar %d" % i, "sl_len", "link_t", "link_w", ("-sl_len", 0, "-link_w / 2"),
                     parent=lk, color=LINK))
    sc_ = part(doc, "Spade coupler", car,
               placement="placement(vector(-sl_len * cos(spade_ang); 0; sl_h1z + sl_len * sin(spade_ang)); "
                         "rotation(vector(0; 0; 1); 0))")
    P.append(box(doc, "Spade coupler plate", "link_w", "link_t", "sl_gap + link_w",
                 ("-link_w / 2", "bar_od / 2", "-link_w / 2"), parent=sc_, color=LINK))
    P.append(cyl(doc, "Spade bar 1in x 12in", "bar_od / 2", "bar_len", (0, 0, "clamp_from_top - bar_len"),
                 parent=sc_, color=ALU))
    P.append(box(doc, "Spade head", "spade_head_t", "spade_head_w", "spade_head_h",
                 ("-spade_head_t / 2", "-spade_head_w / 2", "clamp_from_top - bar_len - spade_head_h"),
                 parent=sc_, color=SPADE))
    P.append(cyl(doc, "Follower pin", "pin_d / 2", "rail_y + rail_t + 5 - bar_od / 2", ("fx", "bar_od / 2", "fz"),
                 axis="y", parent=sc_, color=MOTOR))
    doc.recompute()
    return doc, g


# Pairs that touch by design (contact, joints) and are not collisions.
CONTACT = {("Follower pin", "Spade rail (fixed)"), ("Follower pin", "Spade ramp (fixed)"),
           ("Tail lever", "Tip stop (fixed)")}


def collisions(g, include_waste):
    shapes = {k: [(o.Label, sc.global_shape(o)) for o in v] for k, v in g.items()}
    stat = [s for s in shapes["static"] if include_waste or s[0] != "Waste stand-in"]
    hits = []
    for a, b in ((shapes["tray"], stat), (shapes["spade"], stat), (shapes["tray"], shapes["spade"])):
        for na, sa in a:
            for nb, sb in b:
                if (na, nb) in CONTACT:
                    continue
                if sc.overlap(sa, sb) > 1.0:
                    hits.append("%s/%s" % (na, nb))
    return hits


def main():
    doc, g = build()
    sh = doc.getObject("Params")
    for step in (1, 2, 3, 4):
        sh.set("step", str(step))
        doc.recompute()
        hits = collisions(g, include_waste=step in (1, 2))
        print("step %d collisions: %s" % (step, ", ".join(hits) if hits else "none"))
    # tip sweep at the top of the lift (spade parked out of the swing)
    swept = []
    for ang in range(0, 181, 15):
        sh.set("tray_tip", str(ang))
        doc.recompute()
        swept += ["%d deg %s" % (ang, h) for h in collisions({"static": g["static"], "tray": g["tray"],
                                                              "spade": g["spade"]}, False)]
    sh.set("tray_tip", "=step == 4 ? tip_max : 0")
    print("tip sweep 0-180 collisions:", ", ".join(swept) if swept else "none")
    for k in ("tray_lift_top", "spade_lift", "spade_travel", "swing_r", "body_len", "body_h"):
        print("%-14s %.0f" % (k, sh.get(k)))
    sh.set("step", "1")
    doc.recompute()
    doc.saveAs(FCSTD)
    if App.GuiUp:
        os.makedirs(IMG, exist_ok=True)
        waste = doc.getObjectsByLabel("Waste stand-in")[0]
        for step in (1, 2, 3, 4):
            sh.set("step", str(step))
            doc.recompute()
            waste.ViewObject.Visibility = step in (1, 2)
            sc.screenshots(doc, IMG, "robot-concept-2motor_step%d" % step)
        sh.set("step", "1")
        waste.ViewObject.Visibility = True
        doc.recompute()
        doc.save()
    print("Saved", FCSTD)


if __name__ == "__main__":
    main()
