# -*- coding: utf-8 -*-
"""V0 cardboard mockup template for the compact layout: a 1:1 side view to print and cut.

Reads the Params of cad/v1-motion-rig.FCStd (run v1_motion_rig.py first) and the cam
math in compact_geom.py, so the template always matches the V1 model.

The mockup is a 2D mechanism: a BACKBOARD with two slots cut in it (a straight LIFT SLOT
for the tray's pivot and the curved CAM SLOT for the follower), and one TRAY PIECE bolted
through both. Slide the pivot bolt up the lift slot by hand and the cam tips the tray
forward into the bin outline; let it down and it should come back level by itself.

Writes:
  cad/v0/v0-template_full-size.pdf     one page at true size (print shop / plotter)
  cad/v0/v0-template_letter-tiles.pdf  same drawing tiled on US Letter pages
  docs/img/v0-template_preview.png     small preview

Print at 100 % / "Actual size" and check the 100 mm scale bar on every page.

Run in the FreeCAD Python console:
    p = r"<repo>/cad/scripts/v0_layout.py"
    exec(open(p).read(), {"__file__": p, "__name__": "__main__"})
"""
import math
import os
import sys

import FreeCAD as App
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.figure import Figure
from matplotlib.patches import Polygon, Circle

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.modules.pop("compact_geom", None)
import compact_geom as cg  # noqa: E402

REPO = os.path.dirname(os.path.dirname(HERE))
FCSTD = os.path.join(REPO, "cad", "v1-motion-rig.FCStd")
OUT = os.path.join(REPO, "cad", "v0")
PREVIEW = os.path.join(REPO, "docs", "img", "v0-template_preview.png")
LETTER = (215.9, 279.4)
MARGIN = 10.0
INK, RED, GREY, BLUE, BROWN = "black", "#c0392b", "#9a9a9a", "#2e6db4", "#8a6d3b"
PIECE = "#e6e6e6"


def read_params():
    doc = App.listDocuments().get("v1_motion_rig")
    opened = doc is None
    if opened:
        doc = App.openDocument(FCSTD, hidden=True)
    sh = doc.getObject("Params")
    p, r = {}, 2
    while sh.getContents("A%d" % r):
        n = sh.getContents("A%d" % r).lstrip("'")
        try:
            v = sh.get("B%d" % r)
            p[n] = float(v.Value) if hasattr(v, "Value") else float(v)
        except Exception:
            pass
        r += 1
    if opened:
        App.closeDocument(doc.Name)
    return p


def tray_outline(p):
    """Tray side outline in the yoke frame (origin at the pivot)."""
    dx, ph, d = p["stub_od"] / 2 + p["bracket_t"], p["pivot_h"], p["tray_depth"]
    return [(dx, -ph), (dx + d, -ph), (dx + d, -ph + p["tray_lip_h"]), (dx, -ph + p["tray_back_h"])]


def draw(ax, p):
    """Everything in drawing mm (side view, x forward = right, z up). Returns the extents."""
    lw = 0.7

    def poly(pts, closed=True, **kw):
        kw.setdefault("fill", False)
        kw.setdefault("lw", lw)
        kw.setdefault("ec", INK)
        ax.add_patch(Polygon(pts, closed=closed, **kw))

    def hole(c, label=None, d=None, color=INK):
        d = d or p["pin_d"]
        ax.add_patch(Circle(c, d / 2, fill=False, lw=lw, ec=color))
        ax.plot([c[0] - 6, c[0] + 6], [c[1], c[1]], lw=0.4, color=color)
        ax.plot([c[0], c[0]], [c[1] - 6, c[1] + 6], lw=0.4, color=color)
        if label:
            ax.text(c[0] + 7, c[1] + 4, label, fontsize=7, color=color)

    def text(x, z, s, size=8, **kw):
        ax.text(x, z, s, fontsize=size, va="top", **kw)

    slot_r = p["pin_d"] / 2 + p["slot_clear"]
    lip = p["lip_x"]
    path = cg.cam_path(p, 601)
    trays = [cg.place(p, tray_outline(p), lf, cg.tilt_at(p, lf)) for lf in
             (0, p["lift_d"] - p["tip_zone"], p["lift_d"] - p["tip_zone"] / 2, p["lift_d"] - p["tip_zone"] / 5,
              p["lift_d"])]
    bx0 = p["bin_x0"] - 40
    bx1 = lip + p["spade_reach"] + 60
    bz1 = max(max(z for _, z in path), max(z for t in trays for _, z in t), p["deck_z"] + 12.7) + 40

    # ---------- BACKBOARD ----------
    poly([(bx0, -15), (bx1, -15), (bx1, bz1), (bx0, bz1)], ec=GREY, ls="--")
    text(bx0 + 4, bz1 - 4, "BACKBOARD (one big piece of cardboard) - side view, front (spade) to the right", 9,
         weight="bold")
    ax.plot([bx0, bx1], [0, 0], lw=2, color=INK)
    text(bx1 - 150, -2, "GROUND (tray floor rests here)", 7)
    # rig frame and wheels (reference lines)
    gc = p["ground_clear"]
    for z0, z1, label in ((gc, gc + 38.1, "side rail 2x2 (bay floor %.0f mm)" % gc),
                          (p["deck_z"], p["deck_z"] + 12.7, "deck %.0f mm" % p["deck_z"])):
        poly([(bx0 + 20, z0), (bx1 - 20, z0), (bx1 - 20, z1), (bx0 + 20, z1)], ec=BROWN, ls="--", lw=0.5)
        text(bx1 - 200, z1 + 10, label, 6, color=BROWN)
    ax.add_patch(Circle((p["axle_x"], p["wheel_d"] / 2), p["wheel_d"] / 2, fill=False, lw=0.5, ec=BROWN, ls="--"))
    text(p["axle_x"] - 30, p["wheel_d"] / 2 + 5, "drive wheel\n(beside the bay)", 6, color=BROWN)
    for cx in (p["axle_x"] + p["caster_x"], p["axle_x"] - p["caster_x"]):
        ax.add_patch(Circle((cx, p["caster_d"] / 2), p["caster_d"] / 2, fill=False, lw=0.5, ec=BROWN, ls="--"))
    # bin
    bz0, bzt = gc, gc + p["bin_h"]
    poly([(p["bin_x0"], bz0), (p["bin_x1"], bz0), (p["bin_x1"], bzt), (p["bin_x0"], bzt)], ec=BLUE, lw=1.0)
    text(p["bin_x0"] + 4, bzt - 4, "CARRIER BIN\n(draw it; or hold\na real tub here)", 7, color=BLUE)
    # spade: rails and the two positions
    ax.plot([lip + 5, lip + p["spade_reach"] + 40], [p["rail_z"]] * 2, lw=0.6, color=GREY)
    text(lip + 10, p["rail_z"] + 12, "spade rails", 6, color=GREY)
    for x, lab in ((lip + p["spade_reach"], "spade reaching\n(past the waste)"), (lip + p["spade_gap"], "pulled in")):
        poly([(x, 0), (x + 12, 0), (x + 12, p["spade_h"]), (x, p["spade_h"])], ec=GREY, ls="--", lw=0.5)
        text(x + 14, p["spade_h"] + 25, lab, 6, color=GREY)
    # ghost trays
    for k, t in enumerate(trays):
        last = k in (0, len(trays) - 1)
        poly(t, ec=BLUE if last else GREY, lw=0.8 if last else 0.5, ls="-" if last else "--")
    lx, lz = trays[-1][2]
    ax.annotate("", xy=(lx, bzt + 5), xytext=(lx, lz), arrowprops=dict(arrowstyle="->", color=BLUE, lw=0.7))
    text(lx + 5, lz - 5, "tipped %.0f deg:\nwaste slides out\nof the lip into the bin" % p["dump_tilt"], 6,
         color=BLUE)
    # LIFT SLOT (straight, vertical)
    lz0, lz1 = p["pivot_h"] - p["float_down"], p["pivot_h"] + p["lift_d"]
    px = p["pivot_x"]
    poly(cg.slot_outline([(px, lz0), (px, lz1)], slot_r, 12), ec=RED, lw=1.0)
    for lf in range(0, int(p["lift_d"]) + 1, 50):
        ax.plot([px - slot_r - 6, px - slot_r - 1], [p["pivot_h"] + lf] * 2, lw=0.5, color=RED)
        ax.text(px - slot_r - 8, p["pivot_h"] + lf, "%d" % lf, fontsize=5, color=RED, ha="right", va="center")
    text(px - 70, lz1 + 30, "LIFT SLOT - cut out\n(pivot bolt; ticks = lift mm)", 7, color=RED, weight="bold")
    # CAM SLOT
    poly(cg.slot_outline(path, slot_r), ec=RED, lw=1.0)
    for lf in range(0, int(p["lift_d"]) + 1, 50):
        q = cg.pin_at(p, lf)
        ax.plot([q[0]], [q[1]], marker="+", ms=4, color=RED, mew=0.5)
        ax.text(q[0] + 5, q[1], "%d" % lf, fontsize=5, color=RED, va="center")
    sx, sz = max(q[0] for q in path), max(q[1] for q in path)
    text(sx + 25, sz - 20, "CAM SLOT - cut out\n(%.1f mm wide; + = same lift\nas the lift slot ticks)"
         % (2 * slot_r), 7, color=RED, weight="bold")
    hole((px, p["pivot_h"]), None, color=INK)
    text(px + 8, p["pivot_h"] - 6, "pivot, tray down", 6)

    # ---------- CUT PIECES ----------
    ox, oz = bx1 + 40, bz1
    text(ox, oz, "CUT PIECES - cut along the outer edge of the grey shapes", 9, weight="bold")
    # TRAY PIECE: tray side + yoke strip + cam arm, one rigid piece
    a0 = (ox + 40, oz - 60 - p["yoke_h"])
    dx, dz = a0

    def sh(pts):
        return [(x + dx, z + dz) for x, z in pts]
    w = p["arm_w"] / 2
    pin = cg.pin_local(p)
    shapes = [sh(tray_outline(p)),
              sh([(-w, -p["pivot_h"]), (w, -p["pivot_h"]), (w, p["yoke_h"] + 10), (-w, p["yoke_h"] + 10)]),
              [(x + dx, z + dz) for x, z in cg.slot_outline([(0, 0), pin], 12, 8)]]
    for s in shapes:
        ax.add_patch(Polygon(s, closed=True, fc=PIECE, ec=PIECE, lw=0.3))
    for s in shapes:
        ax.add_patch(Polygon(s, closed=True, fill=False, ec=GREY, lw=0.3))
    hole(a0, "PIVOT (bolt through the LIFT SLOT)")
    hole((dx + pin[0], dz + pin[1]), "FOLLOWER (bolt through the CAM SLOT)")
    ax.plot([dx - 20, dx + tray_outline(p)[1][0] + 10], [dz - p["pivot_h"]] * 2, lw=0.4, color=GREY, ls="--")
    text(dx + 40, dz - p["pivot_h"] - 4, "tray floor (hold the real tray against it to compare)", 6, color=GREY)
    text(dx + 40, dz + p["tray_back_h"] - p["pivot_h"] + 40, "TRAY PIECE: tray side + yoke + cam arm, one piece", 7,
         weight="bold")
    # SPADE PIECE
    sx0, sz0 = ox + p["tray_depth"] + 80, oz - 60 - p["spade_mast"]
    spade = [[(sx0, sz0), (sx0 + 15, sz0), (sx0 + 15, sz0 + p["spade_h"]), (sx0, sz0 + p["spade_h"])],
             [(sx0 + 2, sz0 + p["spade_h"]), (sx0 + 2 + p["stub_od"], sz0 + p["spade_h"]),
              (sx0 + 2 + p["stub_od"], sz0 + p["spade_mast"] + 10), (sx0 + 2, sz0 + p["spade_mast"] + 10)]]
    for s in spade:
        ax.add_patch(Polygon(s, closed=True, fc=PIECE, ec=GREY, lw=0.3))
    text(sx0 + 35, sz0 + p["spade_mast"], "SPADE PIECE\n(blade + stub;\nmove by hand\nalong the rails)", 6)

    # ---------- notes + scale bar ----------
    nz = dz - p["pivot_h"] - 40
    notes = [
        "V0 COMPACT LAYOUT TEMPLATE - 1:1 SIDE VIEW.  Print at 100 % / Actual size.",
        "All dimensions provisional (cad/v1-motion-rig.FCStd, Params). Generated by cad/scripts/v0_layout.py.",
        "",
        "1. Glue the tiles to a big sheet of cardboard (backboard). Cut out the LIFT SLOT and the CAM SLOT.",
        "2. Cut the TRAY PIECE from stiff cardboard (or 2 layers). Bolt it to the backboard: PIVOT bolt",
        "   through the LIFT SLOT, FOLLOWER bolt through the CAM SLOT (1/4 in bolts, washers, nuts finger",
        "   tight). Start with the tray floor on the ground line.",
        "3. Push the pivot bolt up the lift slot by hand. Check: the tray stays level, then tips forward",
        "   over the bin and its lip ends over the bin; nothing hits the deck, wheel or bin lines.",
        "4. Let it down slowly: does the tray turn back to level BY ITSELF (weight only)? Add a coin or",
        "   washer on the tray piece as 'load'. Note where it sticks (the slot is steepest near the top).",
        "5. Hold the real tray and spade against the board: do the real shapes fit the lines?",
        "Numbers: tip %.0f deg over the last %.0f mm of %.0f mm lift; cam arm %.0f mm at %.0f deg." % (
            p["dump_tilt"], p["tip_zone"], p["lift_d"], p["cam_arm_r"], p["cam_arm_ang"]),
    ]
    for i, s in enumerate(notes):
        ax.text(ox, nz - i * 5.5, s, fontsize=7, va="top", family="monospace")
    sbz = nz - len(notes) * 5.5 - 10
    ax.plot([ox, ox + 100], [sbz, sbz], lw=2, color=INK)
    for x in range(0, 101, 10):
        ax.plot([ox + x, ox + x], [sbz, sbz + (4 if x % 50 else 7)], lw=0.6, color=INK)
    ax.text(ox + 105, sbz, "100 mm - measure this before cutting", fontsize=7, va="center")
    xmax = max(ox + 560, sx0 + 120)
    return bx0 - 5, -20, xmax, bz1 + 5, sbz - 15


def scale_bar(fig, size_mm):
    """100 mm bar in the bottom margin (figure coordinates), on every page."""
    from matplotlib.lines import Line2D
    W, H = size_mm
    y = 4.0 / H
    fig.add_artist(Line2D([MARGIN / W, (MARGIN + 100) / W], [y, y], lw=1.5, color=INK))
    for x in (0, 50, 100):
        fig.add_artist(Line2D([(MARGIN + x) / W] * 2, [y, y + 2.5 / H], lw=0.8, color=INK))
    fig.text((MARGIN + 104) / W, y, "100 mm - check before cutting (print at 100 %)", fontsize=6, va="center")


def figure_for(window, size_mm, p):
    W, H = size_mm
    fig = Figure(figsize=(W / 25.4, H / 25.4))
    x0, z0 = window
    m = MARGIN
    ax = fig.add_axes([m / W, m / H, (W - 2 * m) / W, (H - 2 * m) / H])
    ax.set_xlim(x0, x0 + W - 2 * m)
    ax.set_ylim(z0, z0 + H - 2 * m)
    ax.set_aspect("equal")
    ax.axis("off")
    draw(ax, p)
    return fig, ax


def main():
    p = read_params()
    os.makedirs(OUT, exist_ok=True)
    probe = Figure()
    x0, z0, x1, z1, zmin = draw(probe.add_subplot(), p)
    z0 = min(z0, zmin)
    W, H = x1 - x0, z1 - z0
    full = os.path.join(OUT, "v0-template_full-size.pdf")
    fig, ax = figure_for((x0, z0), (W + 2 * MARGIN, H + 2 * MARGIN), p)
    scale_bar(fig, (W + 2 * MARGIN, H + 2 * MARGIN))
    fig.savefig(full)
    fig.savefig(PREVIEW, dpi=40)
    tw, th = LETTER[0] - 2 * MARGIN, LETTER[1] - 2 * MARGIN
    cols, rows = int(math.ceil(W / tw)), int(math.ceil(H / th))
    tiles = os.path.join(OUT, "v0-template_letter-tiles.pdf")
    with PdfPages(tiles) as pdf:
        for r in range(rows):
            for c in range(cols):
                wx, wz = x0 + c * tw, z1 - (r + 1) * th
                fig, ax = figure_for((wx, wz), LETTER, p)
                ax.add_patch(Polygon([(wx, wz), (wx + tw, wz), (wx + tw, wz + th), (wx, wz + th)], closed=True,
                                     fill=False, ec=GREY, lw=0.4))
                label = "%s%d" % (chr(65 + r), c + 1)
                fig.text(0.5, 0.995, "tile %s  (row %s, column %d of %d x %d) - trim on the grey border, butt "
                         "edges, tape" % (label, chr(65 + r), c + 1, rows, cols), ha="center", va="top", fontsize=7)
                scale_bar(fig, LETTER)
                pdf.savefig(fig)
    print("full size: %s (%.0f x %.0f mm)" % (full, W + 2 * MARGIN, H + 2 * MARGIN))
    print("letter tiles: %s (%d x %d = %d pages)" % (tiles, rows, cols, rows * cols))
    print("preview:", PREVIEW)


if __name__ == "__main__":
    main()
