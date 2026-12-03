# -*- coding: utf-8 -*-
"""V1 tray module in a rolling 2x4 frame at robot heights (docs/current-design.md). Simple
boxes and cylinders; every unmeasured dimension is provisional.

Chain, stand to tray:
  rolling frame (2x4 rails, 2x2 uprights, 2x4 top crossbars, 4 wheels; the bay
  floor sits at ground_clear, the top clears the tray's whole tip sweep, and the
  front leaves spade_zone for the spade module) -> two side plates
  -> paired parallelogram links (upper + lower, one set each side)
  -> coupler plates, joined by the tip shaft (= lower coupler pivot)
  -> tip shaft carries the tip arm + follower pin (runs in the CAM SLOT cut in the
     left side plate) and a bracket
  -> rubber-bushed mount (about +/-5 deg pitch and roll)
  -> 1 in tube stub, plugged into the tray's own socket -> tray.

The links keep the tray level while it lifts. The cam slot turns the tray as a
function of lift height: no tip until `tip_start`, then up to `tip_max` at the top
(empties backward into the catch bin); lowering turns it back. Gravity (+ washers)
holds the tray on the ground; the lift only ever pulls up.

Params: `pose` 1 = down, 2 = lifted to where tipping starts, 3 = top, tipped.
Or type a link angle into `link_ang` (between link_down and link_up).
`comp_pitch` / `comp_roll` show the rubber mount deflected (keep within +/-5).
The cam slot and side-plate size are computed by this script: re-run it after
changing link, arm or tip values.

Run in the FreeCAD Python console:
    p = r"<repo>/cad/scripts/v1_tray_module.py"
    exec(open(p).read(), {"__file__": p, "__name__": "__main__"})
"""
import os
import sys

import FreeCAD as App
import Part

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
for _m in ("simplecad", "tray_cam"):
    sys.modules.pop(_m, None)
import simplecad as sc  # noqa: E402
import tray_cam as cam  # noqa: E402
from simplecad import box, cyl, part  # noqa: E402

V = App.Vector
REPO = os.path.dirname(os.path.dirname(HERE))
FCSTD = os.path.join(REPO, "cad", "v1-tray-module.FCStd")
IMG = os.path.join(REPO, "docs", "img")

L = "listing (references/pawler-listing-specs.md), not measured"
D = "design choice, settle with the V0 mockup"
ROWS = [
    ("pose", 1, "-", "provisional", "view control: 1 down, 2 at tip start, 3 top (tipped)"),
    # tray
    ("tray_width", 228.6, "mm", "provisional", L + " (9 in); which side is the lip still unconfirmed"),
    ("tray_depth", 241.3, "mm", "provisional", L + " (9.5 in)"),
    ("tray_back_h", 76.2, "mm", "provisional", L + " (3 in)"),
    ("tray_lip_h", 0, "mm", "provisional", L + ": sides slope to ~0 at the lip"),
    ("tray_sheet", 1.5, "mm", "provisional", "assumed sheet thickness"),
    ("socket_z", 20, "mm", "provisional", "socket (stub bottom) above tray floor - measure (measurements.md s1)"),
    ("bracket_t", 3, "mm", "provisional", "socket bracket between stub and back wall - measure"),
    # stub and compliant mount
    ("stub_od", 25.4, "mm", "provisional", "1 in Al tube; handle OD ~1 in (measurements.md s3) - check socket fit"),
    ("stub_len", 130, "mm", "provisional", D + ": short stub keeps the module low (review #2)"),
    ("rubber_d", 30, "mm", "provisional", "rubber-bonded isolator mount, typical size"),
    ("rubber_h", 25, "mm", "provisional", "rubber-bonded isolator mount, typical size"),
    ("mount_h", 15, "mm", "provisional", D + ": bracket from tip shaft to rubber mount"),
    ("comp_pitch", 0, "deg", "provisional", "view control: rubber mount pitch, keep within +/-5"),
    ("comp_roll", 0, "deg", "provisional", "view control: rubber mount roll, keep within +/-5"),
    # tip shaft, arm, follower
    ("shaft_d", 19.05, "mm", "provisional", "3/4 in Al tube"),
    ("arm_r", 25, "mm", "provisional", D + ": tip axis to follower pin (CAD search: no cusp, lowest pressure angle)"),
    ("arm_ang", 15, "deg", "provisional", D + ": follower direction from the tip axis, tray down (0 = forward, 90 = up)"),
    ("pin_d", 6.35, "mm", "provisional", "1/4-20 bolt as follower pin"),
    ("slot_clear", 0.5, "mm", "provisional", "slot clearance per side"),
    # links
    ("link_len", 200, "mm", "provisional", D + ": pivot to pivot"),
    ("link_gap", 60, "mm", "provisional", D + ": upper to lower link spacing"),
    ("link_w", 25.4, "mm", "provisional", "1 x 1/8 in Al flat bar"),
    ("link_t", 3.2, "mm", "provisional", "1 x 1/8 in Al flat bar"),
    ("link_down", -25, "deg", "provisional", D + ": link angle with the tray on flat ground"),
    ("tip_start", -20, "deg", "provisional", D + ": link angle where tipping starts (long tip zone keeps the cam easy)"),
    ("link_up", 35, "deg", "provisional", D + ": link angle at the top"),
    ("tip_max", 170, "deg", "provisional", "CAD: contents only fall behind the tip axis above ~150 deg (current-design said 120-150)"),
    ("float_down", 8, "deg", "provisional", D + ": slot continues below rest so the tray can follow dips"),
    # stand
    ("side_gap", 8, "mm", "provisional", D + ": tray side to coupler plate"),
    ("plate_t", 6.35, "mm", "provisional", "1/4 in plywood or aluminum side plates (V1 stand)"),
    ("lum_t", 38.1, "mm", "provisional", "2x4 / 2x2 actual 1.5 in"),
    ("lum_w", 88.9, "mm", "provisional", "2x4 actual 3.5 in"),
    ("ground_clear", 100, "mm", "provisional", "D25: underside of the body/bay >= ~100 mm"),
    ("wheel_d", 203.2, "mm", "provisional", "8 in wagon / lawn-mower wheel for the prototype; robot drive wheels open (D17)"),
    ("wheel_w", 50, "mm", "provisional", "8 in wagon / lawn-mower wheel, typical"),
    ("top_margin", 30, "mm", "provisional", D + ": frame top above the tray's highest point"),
    ("spade_zone", 300, "mm", "provisional", "design-review #2: 250-300 mm in front of the tray for the spade"),
    ("bin_w", 200, "mm", "provisional", "hopper stand-in (any small tub), rides in the frame"),
    ("bin_h", 120, "mm", "provisional", "hopper stand-in (any small tub), rides in the frame"),
    ("washer_od", 50, "mm", "provisional", "downforce washers (3/4 in ID) on the tip shaft"),
    ("washer_t", 2.5, "mm", "provisional", "typical"),
    ("washer_n", 6, "-", "provisional", "start value; tune to the measured 0.7-1.4 kgf (measurements.md s4)"),
    # derived
    ("axis_z0", "=socket_z + stub_len + rubber_h + mount_h + shaft_d / 2", "mm", "derived", "tip axis height, tray down"),
    ("rubber_z", "=socket_z + stub_len + rubber_h / 2", "mm", "derived", "rubber mount centre, tray down"),
    ("tray_back_x", "=stub_od / 2 + bracket_t", "mm", "derived", "tip axis to tray back wall"),
    ("lip_x", "=tray_back_x + tray_depth", "mm", "derived", "tip axis to tray lip"),
    ("fx", "=-link_len * cos(link_down)", "mm", "derived", "lower fixed pivot x"),
    ("fz", "=axis_z0 - link_len * sin(link_down)", "mm", "derived", "lower fixed pivot z"),
    ("link_ang", "=pose == 1 ? link_down : (pose == 2 ? tip_start : link_up)", "deg", "derived",
     "link angle shown (type a number to scrub)"),
    ("tip_u", "=(link_ang - tip_start) / (link_up - tip_start)", "-", "derived", "progress through the tip zone"),
    ("tip", "=link_ang <= tip_start ? 0 : (link_ang >= link_up ? tip_max : tip_max * (3 * tip_u ^ 2 - 2 * tip_u ^ 3))",
     "deg", "derived", "tray tip set by the cam slot (same curve as tray_cam.tip_at)"),
    ("lift_tip_start", "=link_len * (sin(tip_start) - sin(link_down))", "mm", "derived", "lift before tipping starts"),
    ("lift_total", "=link_len * (sin(link_up) - sin(link_down))", "mm", "derived", "lift at the top"),
    ("swing_r", "=sqrt(lip_x ^ 2 + axis_z0 ^ 2)", "mm", "derived", "tray swing radius about the tip axis"),
    ("y_c", "=tray_width / 2 + side_gap", "mm", "derived", "coupler plate inner face"),
    ("y_link", "=y_c + link_t + 0.5", "mm", "derived", "link plane"),
    ("y_arm", "=y_link + link_t + 0.5", "mm", "derived", "tip arm plane (left only)"),
    ("y_plate", "=y_arm + link_t + 0.5", "mm", "derived", "side plate inner face"),
    ("y_frame", "=y_plate + plate_t", "mm", "derived", "frame rail inner face (side plates bolt to it)"),
]

WOOD, PLY = (0.82, 0.66, 0.44), (0.88, 0.76, 0.55)
STEEL, ALU, LINK = (0.35, 0.35, 0.4), (0.8, 0.8, 0.84), (0.85, 0.55, 0.15)
RUBBER, RED = (0.1, 0.1, 0.1), (0.8, 0.15, 0.15)


def values(sh, names):
    out = {}
    for n in names:
        v = sh.get(n)
        out[n] = float(v.Value) if hasattr(v, "Value") else float(v)
    return out


def build():
    doc = sc.new_doc("v1_tray_module")
    sh = sc.params(doc, ROWS)
    doc.recompute()
    p = values(sh, [r[0] for r in ROWS])

    # side-plate size from the cam path (computed here, written as derived rows)
    path = cam.cam_path(p)
    fx, fz = cam.fixed_pivot(p)
    px0 = fx - 30
    px1 = max(x for x, _ in path) + 25
    pz0 = max(0.0, min(z for _, z in path) - 25)
    pz1 = max(fz + p["link_gap"] + 30, max(z for _, z in path) + 25)
    # tray sweep over the whole motion -> frame size
    sweep = [q for th in cam.angles(p, 241) for q in cam.tray_profile_at(p, th)]
    s_top = max(z for _, z in sweep)
    s_front = max(x for x, _ in sweep)
    fx0 = px0 - p["lum_t"]
    fx1 = max(p["tray_back_x"] + p["tray_depth"] + p["spade_zone"], s_front + p["top_margin"])
    top_z = s_top + p["top_margin"] + p["lum_w"]
    r = len(ROWS) + 2
    for name, val, src in (("plate_x0", px0, "side plate rear edge (script, from cam path)"),
                           ("plate_x1", px1, "side plate front edge (script, from cam path)"),
                           ("plate_z0", pz0, "side plate bottom (script, from cam path)"),
                           ("plate_z1", pz1, "side plate top (script, from cam path)"),
                           ("sweep_top", s_top, "highest tray point over the whole motion (script)"),
                           ("sweep_front", s_front, "most forward tray point over the whole motion (script)"),
                           ("frame_x0", fx0, "frame rear (script: behind the side plates)"),
                           ("frame_x1", fx1, "frame front (script: lip + spade_zone, or the tray sweep)"),
                           ("top_z", top_z, "frame top (script: sweep_top + top_margin + top rail)")):
        sh.set("A%d" % r, name)
        sh.set("B%d" % r, "%.2f" % val)
        sh.setAlias("B%d" % r, name)
        sh.set("C%d" % r, "mm")
        sh.set("D%d" % r, "derived")
        sh.set("E%d" % r, "'" + src)
        sh.setBackground("D%d" % r, sc.STATUS_COLOR["derived"])
        r += 1
    doc.recompute()

    g = {"fixed": [], "tray": [], "links": [], "pin": [], "plateL": []}

    # --- rolling frame (fixed) ---
    F = g["fixed"]
    F.append(box(doc, "Ground (reference)", 1500, 800, 10, (-500, -400, -10),
                 color=(0.4, 0.65, 0.35), transparency=60))
    for side, y in (("L", "y_frame"), ("R", "-(y_frame + lum_t)")):
        F.append(box(doc, "Bottom rail 2x4 " + side, "frame_x1 - frame_x0", "lum_t", "lum_w",
                     ("frame_x0", y, "ground_clear"), color=WOOD))
        F.append(box(doc, "Top rail 2x4 " + side, "frame_x1 - frame_x0", "lum_t", "lum_w",
                     ("frame_x0", y, "top_z - lum_w"), color=WOOD))
        wy = "y_frame + lum_t + 3" if side == "L" else "-(y_frame + lum_t + 3 + wheel_w)"
        for end, x in (("rear", "frame_x0"), ("front", "frame_x1 - lum_t")):
            F.append(box(doc, "Upright 2x2 %s %s" % (end, side), "lum_t", "lum_t", "top_z - wheel_d / 2 + 30",
                         (x, y, "wheel_d / 2 - 30"), color=WOOD))
            F.append(cyl(doc, "Wheel 8in %s %s" % (end, side), "wheel_d / 2", "wheel_w",
                         ("%s + lum_t / 2" % x, wy, "wheel_d / 2"), axis="y", color=(0.12, 0.12, 0.12)))
    for end, x in (("rear", "frame_x0"), ("front", "frame_x1 - lum_t")):
        F.append(box(doc, "Top crossbar 2x4 " + end, "lum_t", "2 * y_frame", "lum_w",
                     (x, "-y_frame", "top_z - lum_w"), color=WOOD))
    plate_L = box(doc, "side plate L blank", "plate_x1 - plate_x0", "plate_t", "plate_z1 - plate_z0",
                  ("plate_x0", "y_plate", "plate_z0"))
    # cam slot: offset the follower path by the pin radius + clearance, extrude through the plate
    y0 = p["y_plate"] - 1
    outline = cam.slot_outline(cam.cam_path(p, 601), p["pin_d"] / 2 + p["slot_clear"])
    slot = doc.addObject("Part::Feature", "Cam_slot")
    slot.Label = "Cam slot (generated from tray_cam.py)"
    slot.Shape = Part.Face(Part.makePolygon([V(x, y0, z) for x, z in outline] + [V(outline[0][0], y0, outline[0][1])])
                           ).extrude(V(0, p["plate_t"] + 2, 0))
    cut = doc.addObject("Part::Cut", "Side_plate_L")
    cut.Label = "Side plate L (with cam slot)"
    cut.Base, cut.Tool = plate_L, slot
    if App.GuiUp:
        plate_L.ViewObject.Visibility = slot.ViewObject.Visibility = False
        cut.ViewObject.ShapeColor = PLY
        cut.ViewObject.Transparency = 35
    g["fixed"].append(cut)
    g["fixed"].append(box(doc, "Side plate R", "plate_x1 - plate_x0", "plate_t", "plate_z1 - plate_z0",
                          ("plate_x0", "-(y_plate + plate_t)", "plate_z0"), color=PLY, transparency=35))
    g["fixed"].append(box(doc, "Hopper stand-in", "-25 - (plate_x0 + 10)", "bin_w", "bin_h",
                          ("plate_x0 + 10", "-bin_w / 2", "ground_clear"), color=(0.95, 0.75, 0.2),
                          transparency=50))

    # --- paired parallelogram links (4 bars) ---
    for side, y in (("L", "y_link"), ("R", "-(y_link + link_t)")):
        for name, dz in (("lower", "0"), ("upper", "link_gap")):
            lk = part(doc, "Link %s %s" % (name, side),
                      placement="placement(vector(fx; %s; fz + %s); rotation(vector(0; 1; 0); -link_ang))" % (y, dz))
            g["links"].append(box(doc, "Link bar %s %s" % (name, side), "link_len + link_w", "link_t", "link_w",
                                  ("-link_w / 2", 0, "-link_w / 2"), parent=lk, color=LINK))

    # --- coupler (translates only) ---
    coup = part(doc, "Coupler",
                placement="placement(vector(fx + link_len * cos(link_ang); 0; fz + link_len * sin(link_ang)); "
                          "rotation(vector(0; 0; 1); 0))")
    for side, y in (("L", "y_c"), ("R", "-(y_c + link_t)")):
        g["links"].append(box(doc, "Coupler plate " + side, "link_w", "link_t", "link_gap + link_w",
                              ("-link_w / 2", y, "-link_w / 2"), parent=coup, color=LINK))

    # --- tip frame (turns with the cam) ---
    tip = part(doc, "Tip frame", coup, placement="placement(vector(0; 0; 0); rotation(vector(0; 1; 0); -tip))")
    T = g["tray"]
    T.append(cyl(doc, "Tip shaft 3-4in tube", "shaft_d / 2", "y_arm + link_t + y_c + link_t",
                 (0, "-(y_c + link_t)", 0), axis="y", parent=tip, color=ALU))
    T.append(box(doc, "Mount bracket", 40, 40, "mount_h", (-20, -20, "-shaft_d / 2 - mount_h"),
                 parent=tip, color=STEEL))
    T.append(cyl(doc, "Downforce washers", "washer_od / 2", "washer_n * washer_t", (0, 25, 0), axis="y",
                 parent=tip, color=STEEL))
    arm = part(doc, "Tip arm", tip, placement="placement(vector(0; 0; 0); rotation(vector(0; 1; 0); -arm_ang))")
    T.append(box(doc, "Tip arm bar", "arm_r + link_w / 2", "link_t", "link_w", (0, "y_arm", "-link_w / 2"),
                 parent=arm, color=LINK))
    pin = cyl(doc, "Follower pin", "pin_d / 2", "y_plate + plate_t + 3 - y_arm", ("arm_r", "y_arm", 0),
              axis="y", parent=arm, color=RED)
    g["pin"].append(pin)

    # --- rubber-bushed compliant mount, stub, tray ---
    pitch = part(doc, "Compliance pitch", tip,
                 placement="placement(vector(0; 0; rubber_z - axis_z0); rotation(vector(0; 1; 0); comp_pitch))")
    roll = part(doc, "Compliance roll", pitch,
                placement="placement(vector(0; 0; 0); rotation(vector(1; 0; 0); comp_roll))")
    T.append(cyl(doc, "Rubber mount", "rubber_d / 2", "rubber_h", (0, 0, "-rubber_h / 2"), parent=roll, color=RUBBER))
    T.append(cyl(doc, "Tube stub 1in (push-pin)", "stub_od / 2", "stub_len", (0, 0, "socket_z - rubber_z"),
                 parent=roll, color=ALU))
    tr = sc.tray(doc, roll)
    tr.setExpression("Placement", sc.E("placement(vector(tray_back_x; 0; -rubber_z); rotation(vector(0; 0; 1); 0))"))
    T.extend(o for o in tr.OutList if o.isDerivedFrom("Part::Feature"))
    doc.recompute()
    return doc, g, p


JOINED = {"Tip shaft 3-4in tube"}  # passes through the coupler plates and lower links by design


def collisions(g):
    S = {k: [(o.Label, sc.global_shape(o)) for o in v] for k, v in g.items()}
    hits = []
    for a, b in ((S["tray"], S["fixed"]), (S["links"], S["fixed"]), (S["tray"], S["links"]),
                 (S["pin"], [s for s in S["fixed"] if not s[0].startswith("Side plate L")])):
        for na, sa in a:
            for nb, sb in b:
                if na in JOINED and b is S["links"]:
                    continue
                if sc.overlap(sa, sb) > 1.0:
                    hits.append("%s/%s" % (na, nb))
    plate = [s for s in S["fixed"] if s[0].startswith("Side plate L")][0][1]
    pin_in_slot = sc.overlap(S["pin"][0][1], plate)
    return hits, pin_in_slot


def main():
    doc, g, p = build()
    sh = doc.getObject("Params")
    report = []
    worst_pin = 0.0
    th = p["link_down"]
    while th <= p["link_up"] + 1e-6:
        sh.set("link_ang", "%.3f" % th)
        doc.recompute()
        hits, pin_vol = collisions(g)
        worst_pin = max(worst_pin, pin_vol)
        report += ["%.0f deg: %s" % (th, h) for h in hits]
        th += 2.5
    sh.set("link_ang", "=pose == 1 ? link_down : (pose == 2 ? tip_start : link_up)")
    doc.recompute()
    print("collisions over the full lift + tip:", "; ".join(report) if report else "none")
    print("follower pin vs slotted plate (should be 0): %.2f mm3" % worst_pin)
    pa = cam.pressure_angles(p)
    worst = max(pa, key=lambda t: t[1])
    print("cam pressure angle: max %.0f deg at link angle %.1f (aim < ~50)" % (worst[1], worst[0]))
    print("cam: slowest follower speed = %.2f x lift speed (0 = cusp, the pin would wedge)"
          % cam.min_follower_speed(p))
    top = cam.tray_profile_at(p, p["link_up"])
    cx, cz = cam.contents_at(p, p["link_up"])
    bx0 = sh.get("plate_x0") + 10
    print("tipped: contents centroid x %.0f, z %.0f -> falls %s the hopper (x %.0f to -25, top %.0f)"
          % (cx, cz, "into" if bx0 < cx < -25 else "OUTSIDE", bx0, p["ground_clear"] + p["bin_h"]))
    print("frame: %.0f long x %.0f wide x %.0f tall (incl. wheels); bay floor %.0f mm; "
          "side plates reach down to %.0f mm"
          % (sh.get("frame_x1") - sh.get("frame_x0") + p["wheel_d"],
             2 * (sh.get("y_frame") + p["lum_t"] + 3 + p["wheel_w"]), sh.get("top_z"),
             p["ground_clear"], sh.get("plate_z0")))
    for k in ("lift_tip_start", "lift_total", "swing_r", "axis_z0"):
        print("%-15s %.0f" % (k, sh.get(k)))
    print("highest tray point at the top: %.0f mm" % max(z for _, z in top))
    doc.saveAs(FCSTD)
    if App.GuiUp:
        os.makedirs(IMG, exist_ok=True)
        for pose, name in ((1, "down"), (2, "tip-start"), (3, "tipped")):
            sh.set("pose", str(pose))
            doc.recompute()
            sc.screenshots(doc, IMG, "v1-tray-module_%s" % name)
        sh.set("pose", "1")
        doc.recompute()
        doc.save()
    print("Saved", FCSTD)
    return p


if __name__ == "__main__":
    main()
