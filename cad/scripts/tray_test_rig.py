# -*- coding: utf-8 -*-
"""Model 1 - tray test rig (first thing to build, ~$30). Simple boxes and cylinders.

A 2x4 post on a plywood base carries one 10 in drawer slide, mounted vertically.
The tray's first handle bar is held to the slide's moving member by two P-clamps
near the top of the bar, with most of the bar free below them (keeps the handle
flex). The tray rests on the ground by its own weight plus a washer stack on a bolt.

Params `pose`: 1 = tray down on the ground, 2 = lifted by `lift_up`.
Change it in the spreadsheet and Recompute. Every dimension that isn't measured
is marked provisional.

Coordinates: X forward (tray lip points +X, away from the post), Z up,
ground at Z = 0, post front face at X = 0.

Run in the FreeCAD Python console:
    p = r"<repo>/cad/scripts/tray_test_rig.py"
    exec(open(p).read(), {"__file__": p, "__name__": "__main__"})
"""
import os
import sys

import FreeCAD as App

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import simplecad as sc  # noqa: E402
from simplecad import box, cyl  # noqa: E402

REPO = os.path.dirname(os.path.dirname(HERE))
FCSTD = os.path.join(REPO, "cad", "tray-test-rig.FCStd")
IMG = os.path.join(REPO, "docs", "img")

L = "listing (references/pawler-listing-specs.md), not measured"
ROWS = [
    # name, value, unit, status, source
    ("pose", 1, "-", "provisional", "view control: 1 = tray down, 2 = lifted"),
    ("lift_up", 100, "mm", "provisional", "owner spec: lifted position"),
    ("tray_lift", "=pose == 2 ? lift_up : 0", "mm", "derived", "slide extension in the shown pose"),
    # base and post
    ("base_size", 400, "mm", "provisional", "owner spec 400 x 400"),
    ("base_t", 12.7, "mm", "provisional", "1/2 in plywood (BOM item 14)"),
    ("post_t", 38.1, "mm", "provisional", "2x4 actual 1.5 in (owner spec 38)"),
    ("post_w", 88.9, "mm", "provisional", "2x4 actual 3.5 in (owner spec 89); slide on this face"),
    ("post_h", 600, "mm", "provisional", "owner spec ~600"),
    # drawer slide (10 in, not bought yet)
    ("slide_len", 254, "mm", "provisional", "10 in slide, nominal (BOM item 1b); check datasheet"),
    ("slide_h", 45, "mm", "provisional", "typical ball-bearing slide height; check datasheet"),
    ("slide_t", 12.7, "mm", "provisional", "typical slide thickness; check datasheet"),
    # tray handle bar (owner-measured, approx.)
    ("bar_len", 304.8, "mm", "measured", "measurements.md s3: first bar ~12 in (owner, approx.)"),
    ("bar_od", 25.4, "mm", "measured", "measurements.md s3: ~1 in (owner, approx.)"),
    # P-clamps
    ("clamp_w", 12.7, "mm", "provisional", "P-clamp band width, typical 1/2 in"),
    ("clamp_t", 2, "mm", "provisional", "band + cushion thickness"),
    ("clamp_top_gap", 15, "mm", "provisional", "bar top to upper clamp"),
    ("clamp_spacing", 60, "mm", "provisional", "upper to lower clamp"),
    # tray (listing values)
    ("tray_width", 228.6, "mm", "provisional", L + " (9 in)"),
    ("tray_depth", 241.3, "mm", "provisional", L + " (9.5 in)"),
    ("tray_back_h", 76.2, "mm", "provisional", L + " (3 in)"),
    ("tray_lip_h", 0, "mm", "provisional", L + ": sides slope to ~0 at the lip"),
    ("tray_sheet", 1.5, "mm", "provisional", "assumed sheet thickness"),
    ("socket_z", 38, "mm", "provisional", "bar bottom above tray floor (socket at centre of back wall per photos)"),
    ("bracket_t", 3, "mm", "provisional", "socket bracket between bar and back wall"),
    # weight stack
    ("bolt_d", 6.35, "mm", "provisional", "bolt_1-4-20x3in (BOM item 6)"),
    ("bolt_len", 76.2, "mm", "provisional", "bolt_1-4-20x3in (BOM item 6)"),
    ("bolt_above_bar", 25, "mm", "provisional", "bolt height above the bar top"),
    ("washer_od", 31.75, "mm", "provisional", "fender washer 1/4 x 1-1/4 in (BOM item 10)"),
    ("washer_t", 1.6, "mm", "provisional", "typical fender washer thickness"),
    ("washer_n", 8, "-", "provisional", "start value; tune to ~3 lb downforce (measurements.md s4)"),
    # derived positions
    ("bar_x", "=slide_t + clamp_t + bar_od / 2", "mm", "derived", "bar axis, from post face"),
    ("tray_x", "=bar_x + bar_od / 2 + bracket_t", "mm", "derived", "tray back wall, from post face"),
    ("bar_top", "=socket_z + bar_len", "mm", "derived", "bar top above ground, tray down"),
    ("clamp1_z", "=bar_top - clamp_top_gap - clamp_w", "mm", "derived", "upper clamp bottom"),
    ("clamp2_z", "=clamp1_z - clamp_spacing", "mm", "derived", "lower clamp bottom"),
    ("bar_free", "=clamp2_z - socket_z", "mm", "derived", "free bar length below the lower clamp (flex)"),
    ("slide_z", "=clamp2_z - 30", "mm", "derived", "slide bottom (30 mm below the lower clamp)"),
    ("bolt_z", "=bar_top + bolt_above_bar", "mm", "derived", "weight bolt axis height, tray down"),
    ("weight_kg", "=washer_n * 0.0151 + 0.023", "kg", "derived",
     "approx: 15 g per fender washer + 23 g bolt/nut (typical, not weighed)"),
    ("top_margin", "=base_t + post_h - (slide_z + slide_len + lift_up)", "mm", "derived",
     "post above the slide's moving end when lifted (must be > 0)"),
    ("travel_margin", "=slide_len - lift_up", "mm", "derived", "slide extension left when lifted"),
]

WOOD = (0.82, 0.66, 0.44)
PLY = (0.88, 0.76, 0.55)
STEEL = (0.35, 0.35, 0.4)
ALU = (0.8, 0.8, 0.84)
BLACK = (0.15, 0.15, 0.15)


def build():
    doc = sc.new_doc("tray_test_rig")
    sc.params(doc, ROWS)
    box(doc, "Ground (reference)", 900, 600, 10, (-450, -300, -10), color=(0.4, 0.65, 0.35), transparency=60)
    box(doc, "Base plywood 1-2in", "base_size", "base_size", "base_t",
        ("-base_size", "-base_size / 2", 0), color=PLY)
    box(doc, "Post 2x4", "post_t", "post_w", "post_h", ("-post_t", "-post_w / 2", "base_t"), color=WOOD)
    box(doc, "Slide 10in fixed", "slide_t / 2", "slide_h", "slide_len", (0, "-slide_h / 2", "slide_z"),
        color=STEEL)

    lift = sc.part(doc, "Lift (moves with the slide)",
                   placement="placement(vector(0; 0; tray_lift); rotation(vector(0; 0; 1); 0))")
    box(doc, "Slide 10in moving", "slide_t / 2", "slide_h - 4", "slide_len",
        ("slide_t / 2", "-(slide_h - 4) / 2", "slide_z"), parent=lift, color=ALU)
    cyl(doc, "Tray bar 1in x 12in", "bar_od / 2", "bar_len", ("bar_x", 0, "socket_z"), parent=lift, color=ALU)
    for i in (1, 2):
        cyl(doc, "P-clamp %d" % i, "bar_od / 2 + clamp_t", "clamp_w", ("bar_x", 0, "clamp%d_z" % i),
            parent=lift, color=BLACK)
    t = sc.tray(doc, lift)
    t.setExpression("Placement", sc.E("placement(vector(tray_x; 0; 0); rotation(vector(0; 0; 1); 0))"))
    cyl(doc, "bolt_1-4-20x3in weight", "bolt_d / 2", "bolt_len", ("slide_t", 0, "bolt_z"), axis="x",
        parent=lift, color=STEEL)
    cyl(doc, "Fender washers 1-4x1-1-4in", "washer_od / 2", "washer_n * washer_t",
        ("slide_t + bolt_len - 10 - washer_n * washer_t", 0, "bolt_z"), axis="x", parent=lift, color=STEEL)
    doc.recompute()
    return doc


def check(doc):
    """Moving parts vs. fixed parts in both poses."""
    sh = doc.getObject("Params")
    fixed = [o for o in doc.Objects if o.isDerivedFrom("Part::Feature") and o.Label in
             ("Ground (reference)", "Base plywood 1-2in", "Post 2x4")]
    lift = doc.getObject("Lift__moves_with_the_slide_")
    moving = [o for o in lift.OutListRecursive if o.isDerivedFrom("Part::Feature")]
    out = []
    for pose in (1, 2):
        sh.set("pose", str(pose))
        doc.recompute()
        hits = ["%s/%s" % (m.Label, f.Label) for m in moving for f in fixed
                if sc.overlap(sc.global_shape(m), sc.global_shape(f)) > 1.0]
        out.append((pose, hits))
    sh.set("pose", "1")
    doc.recompute()
    return out


def main():
    doc = build()
    sh = doc.getObject("Params")
    for pose, hits in check(doc):
        print("pose %d collisions: %s" % (pose, ", ".join(hits) if hits else "none"))
    for k in ("bar_free", "top_margin", "travel_margin", "weight_kg"):
        print("%-14s %.1f" % (k, sh.get(k)))
    doc.saveAs(FCSTD)
    if App.GuiUp:
        os.makedirs(IMG, exist_ok=True)
        for pose, name in ((1, "down"), (2, "lifted")):
            sh.set("pose", str(pose))
            doc.recompute()
            sc.screenshots(doc, IMG, "tray-test-rig_%s" % name)
        sh.set("pose", "1")
        doc.recompute()
        doc.save()
    print("Saved", FCSTD)


if __name__ == "__main__":
    main()
