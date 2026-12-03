# -*- coding: utf-8 -*-
"""V0 cardboard mockup template for the tray module: a 1:1 side view to print and cut.

Reads the Params of cad/v1-tray-module.FCStd (run v1_tray_module.py first) and the
cam math in tray_cam.py, so the template always matches the V1 model.

Writes:
  cad/v0/v0-tray-template_full-size.pdf    one page at true size (print shop / plotter)
  cad/v0/v0-tray-template_letter-tiles.pdf same drawing tiled on US Letter pages
  docs/img/v0-tray-template_preview.png    small preview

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
sys.modules.pop("tray_cam", None)
import tray_cam as cam  # noqa: E402

REPO = os.path.dirname(os.path.dirname(HERE))
FCSTD = os.path.join(REPO, "cad", "v1-tray-module.FCStd")
OUT = os.path.join(REPO, "cad", "v0")
PREVIEW = os.path.join(REPO, "docs", "img", "v0-tray-template_preview.png")
LETTER = (215.9, 279.4)
MARGIN = 10.0
INK, RED, GREY, BLUE = "black", "#c0392b", "#9a9a9a", "#2e6db4"


def read_params():
    doc = App.listDocuments().get("v1_tray_module")
    opened = doc is None
    if opened:
        doc = App.openDocument(FCSTD, hidden=True)
    sh = doc.getObject("Params")
    p, r = {}, 2
    while sh.getContents("A%d" % r):
        n = sh.getContents("A%d" % r).lstrip("'")
        v = sh.get("B%d" % r)
        p[n] = float(v.Value) if hasattr(v, "Value") else float(v)
        r += 1
    if opened:
        App.closeDocument(doc.Name)
    return p


def draw(ax, p):
    """Everything in drawing mm. Board = side view coordinates. Returns the extents."""
    lw = 0.7

    def poly(pts, closed=True, **kw):
        kw.setdefault("fill", False)
        kw.setdefault("lw", lw)
        kw.setdefault("ec", INK)
        ax.add_patch(Polygon(pts, closed=closed, **kw))

    def hole(c, label=None, d=None):
        d = d or p["pin_d"]
        ax.add_patch(Circle(c, d / 2, fill=False, lw=lw, ec=INK))
        ax.plot([c[0] - 6, c[0] + 6], [c[1], c[1]], lw=0.4, color=INK)
        ax.plot([c[0], c[0]], [c[1] - 6, c[1] + 6], lw=0.4, color=INK)
        if label:
            ax.text(c[0] + 6, c[1] + 4, label, fontsize=7)

    def text(x, z, s, size=8, **kw):
        ax.text(x, z, s, fontsize=size, va="top", **kw)

    fx, fz = cam.fixed_pivot(p)
    f2 = (fx, fz + p["link_gap"])
    ths = cam.angles(p, 601)
    top = cam.tray_profile_at(p, p["link_up"])
    bx0 = p["frame_x0"] - 20
    bx1 = cam.tray_profile(p)[1][0] + 30
    bz1 = max(max(z for _, z in top), p["top_z"]) + 30

    # ---------- BACKBOARD ----------
    poly([(bx0, -15), (bx1, -15), (bx1, bz1), (bx0, bz1)], ec=GREY, ls="--")
    text(bx0 + 4, bz1 - 4, "BACKBOARD (one big piece of cardboard) - side view, tray lip to the right", 9,
         weight="bold")
    ax.plot([bx0, bx1], [0, 0], lw=2, color=INK)
    text(bx1 - 120, -2, "GROUND (tray floor rests here)", 7)
    # rolling frame at robot heights (reference lines; draw them on the backboard)
    fx0, lt, lw_ = p["frame_x0"], p["lum_t"], p["lum_w"]
    for z0, z1, label in ((p["ground_clear"], p["ground_clear"] + lw_,
                           "bottom rail (bay floor %.0f mm)" % p["ground_clear"]),
                          (p["top_z"] - lw_, p["top_z"], "top rail / frame top %.0f mm" % p["top_z"])):
        poly([(fx0, z0), (bx1, z0), (bx1, z1), (fx0, z1)], ec="#8a6d3b", ls="--")
        text(bx1 - 150, z1 - 3, label, 6, color="#8a6d3b")
    poly([(fx0, p["wheel_d"] / 2 - 30), (fx0 + lt, p["wheel_d"] / 2 - 30), (fx0 + lt, p["top_z"]),
          (fx0, p["top_z"])], ec="#8a6d3b", ls="--")
    ax.add_patch(Circle((fx0 + lt / 2, p["wheel_d"] / 2), p["wheel_d"] / 2, fill=False, lw=0.6, ec="#8a6d3b",
                        ls="--"))
    text(fx0 + lt + 4, p["wheel_d"] / 2 + 10, "rear wheel", 6, color="#8a6d3b")
    poly([(p["plate_x0"], p["plate_z0"]), (p["plate_x1"], p["plate_z0"]), (p["plate_x1"], p["plate_z1"]),
          (p["plate_x0"], p["plate_z1"])], ec=GREY, ls="--")
    text(p["plate_x1"] + 3, p["plate_z1"], "V1 side plate\noutline\n(reference)", 6, color=GREY)
    bin_x0, bz = p["plate_x0"] + 10, p["ground_clear"]
    poly([(bin_x0, bz), (-25, bz), (-25, bz + p["bin_h"]), (bin_x0, bz + p["bin_h"])], ec=BLUE)
    text(bin_x0 + 4, bz + p["bin_h"] - 4, "hopper", 7, color=BLUE)
    # ghost trays along the motion
    for k in range(7):
        th = p["link_down"] + (p["link_up"] - p["link_down"]) * k / 6
        poly(cam.tray_profile_at(p, th), ec=BLUE if k in (0, 6) else GREY, lw=0.5 if 0 < k < 6 else 0.8,
             ls="-" if k in (0, 6) else "--")
    tx, tz = top[3]
    text(top[1][0] + 5, max(z for _, z in top) + 2, "tray at the top: tipped %.0f deg" % p["tip_max"], 7, color=BLUE)
    cx, cz = cam.contents_at(p, p["link_up"])
    ax.annotate("", xy=(cx, p["ground_clear"] + p["bin_h"] + 5), xytext=(cx, cz), arrowprops=dict(arrowstyle="->", color=BLUE, lw=0.7))
    text(cx + 4, cz - 30, "contents\nfall here", 6, color=BLUE)
    # tip axis path
    ap = [cam.axis_at(p, th) for th in ths]
    ax.plot([a[0] for a in ap], [a[1] for a in ap], ls=":", lw=0.6, color=GREY)
    # fixed pivots + cam slot
    hole((fx, fz), "F1 fixed pivot (lower link)")
    hole(f2, "F2 fixed pivot (upper link)")
    outline = cam.slot_outline(cam.cam_path(p, 601), p["pin_d"] / 2 + p["slot_clear"])
    poly(outline, ec=RED, lw=1.0)
    path = cam.cam_path(p, 601)
    ax.plot([q[0] for q in path], [q[1] for q in path], lw=0.3, color=RED, ls=":")
    lo, hi = p["link_down"] - p["float_down"], p["link_up"]
    for th in range(int(math.ceil(lo / 5.0)) * 5, int(hi) + 1, 5):
        q = cam.follower_at(p, th)
        ax.plot([q[0]], [q[1]], marker="+", ms=3, color=RED, mew=0.5)
    sx, sz = max(q[0] for q in path), max(q[1] for q in path)
    text(sx + 6, sz, "CAM SLOT - cut out\n(%.1f mm wide)" % (p["pin_d"] + 2 * p["slot_clear"]), 7, color=RED,
         weight="bold")
    # down-pose reference marks for assembly
    ax0, az0 = cam.axis_at(p, p["link_down"])
    ax.plot([ax0], [az0], marker="x", ms=5, color=INK)
    text(ax0 + 4, az0 - 3, "tip axis, tray down", 6)

    # ---------- CUT PIECES (to the right of the board) ----------
    ox = bx1 + 40
    oz = bz1
    text(ox, oz, "CUT PIECES - cut along the outer edge of the grey shapes", 9, weight="bold")
    r = p["link_w"] / 2
    # links x2
    for i in range(2):
        zc = oz - 30 - i * (p["link_w"] + 15)
        poly(cam.slot_outline([(ox + r, zc), (ox + r + p["link_len"], zc)], r, 8), fill=True, fc="#e6e6e6")
        hole((ox + r, zc))
        hole((ox + r + p["link_len"], zc))
        text(ox + r + 15, zc + 3, "LINK %d  (%.0f mm hole to hole)" % (i + 1, p["link_len"]), 6)
    # coupler
    cz0 = oz - 30 - 2 * (p["link_w"] + 15) - p["link_gap"] - 10
    poly(cam.slot_outline([(ox + r, cz0), (ox + r, cz0 + p["link_gap"])], r, 8), fill=True, fc="#e6e6e6")
    hole((ox + r, cz0))
    hole((ox + r, cz0 + p["link_gap"]))
    text(ox + 2 * r + 4, cz0 + p["link_gap"] + 3, "COUPLER\nupper hole: upper link\nlower hole: lower link\n"
         "+ TIP AXIS", 6)
    # tip piece = tray side profile + stub + follower arm (one rigid piece)
    tz0 = cz0 - 40
    dx, dz = ox + 25, tz0 - p["axis_z0"] - 10   # tip axis at (ox+25, tz0-10)
    a0 = (dx, dz + p["axis_z0"])

    def sh(pts):
        return [(x + dx, z + dz + 0) for x, z in pts]
    tray = cam.tray_profile(p)[:-1]
    shapes = [sh(tray),
              sh([(-p["stub_od"] / 2, p["socket_z"]), (p["stub_od"] / 2, p["socket_z"]),
                  (p["stub_od"] / 2, p["axis_z0"]), (-p["stub_od"] / 2, p["axis_z0"])]),
              sh([(p["stub_od"] / 2 - 1, p["socket_z"]), (p["tray_back_x"] + 1, p["socket_z"]),
                  (p["tray_back_x"] + 1, p["socket_z"] + 30), (p["stub_od"] / 2 - 1, p["socket_z"] + 30)])]
    fpt = (a0[0] + p["arm_r"] * math.cos(math.radians(p["arm_ang"])),
           a0[1] + p["arm_r"] * math.sin(math.radians(p["arm_ang"])))
    shapes.append(cam.slot_outline([a0, fpt], 9, 8))
    shapes.append([(a0[0] + 12 * math.cos(t / 12 * 2 * math.pi), a0[1] + 12 * math.sin(t / 12 * 2 * math.pi))
                   for t in range(12)])
    for s in shapes:
        ax.add_patch(Polygon(s, closed=True, fc="#e6e6e6", ec="#e6e6e6", lw=0.3))
    for s in shapes:   # outline on top, light, so overlaps read as one piece
        ax.add_patch(Polygon(s, closed=True, fill=False, ec=GREY, lw=0.3))
    hole(a0, "TIP AXIS")
    hole(fpt, "FOLLOWER")
    text(dx + p["tray_back_x"] + 20, dz + p["tray_back_h"] + 40,
         "TIP PIECE (tray side profile + tube stub + follower arm,\none rigid piece). Hold the real tray against "
         "it\nto check the real shape.", 6)
    ax.plot([dx - 10, dx + cam.tray_profile(p)[1][0] + 10], [dz, dz], lw=0.4, color=GREY, ls="--")
    text(dx + cam.tray_profile(p)[1][0] - 60, dz - 2, "tray floor", 6, color=GREY)

    # ---------- notes + scale bar ----------
    nz = tz0 - p["axis_z0"] - 40
    notes = [
        "V0 TRAY MODULE TEMPLATE - 1:1 SIDE VIEW.  Print at 100 % / Actual size.",
        "All dimensions provisional (cad/v1-tray-module.FCStd, Params). Generated by cad/scripts/v0_layout.py.",
        "",
        "Assembly, bottom to top: backboard, tip piece, coupler, links.",
        "1. Cut out the CAM SLOT in the backboard. Pin LINK 1 at F1 and LINK 2 at F2 (paper fasteners or 1/4 in",
        "   bolts + washers). Their free ends go to the COUPLER holes (lower link to the lower hole).",
        "2. Pin the TIP PIECE to the coupler's lower hole (TIP AXIS). Push the FOLLOWER pin through the tip",
        "   piece into the cam slot. Start with the tray floor on the ground line.",
        "3. Lift the coupler by hand. Check: tray stays level at first, tips as it rises, empties over the bin,",
        "   clears the frame lines and the ground the whole way, and turns back when lowered. Note where the",
        "   follower binds (steep parts of the slot) and the total height used.",
        "Cam slot ticks: every 5 deg of link angle.  Rest angle %.0f, tipping %.0f to %.0f, tip %.0f deg." % (
            p["link_down"], p["tip_start"], p["link_up"], p["tip_max"]),
    ]
    for i, s in enumerate(notes):
        ax.text(ox, nz - i * 5.5, s, fontsize=7, va="top", family="monospace")
    sbz = nz - len(notes) * 5.5 - 10
    ax.plot([ox, ox + 100], [sbz, sbz], lw=2, color=INK)
    for x in range(0, 101, 10):
        ax.plot([ox + x, ox + x], [sbz, sbz + (4 if x % 50 else 7)], lw=0.6, color=INK)
    ax.text(ox + 105, sbz, "100 mm - measure this before cutting", fontsize=7, va="center")
    xmax = max(ox + 300, dx + cam.tray_profile(p)[1][0] + 15)
    zmin = sbz - 15
    return bx0 - 5, -20, xmax, bz1 + 5, zmin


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
    # extents (draw once on a throwaway axis)
    probe = Figure()
    x0, z0, x1, z1, zmin = draw(probe.add_subplot(), p)
    z0 = min(z0, zmin)
    W, H = x1 - x0, z1 - z0
    # full size, one page
    full = os.path.join(OUT, "v0-tray-template_full-size.pdf")
    fig, ax = figure_for((x0, z0), (W + 2 * MARGIN, H + 2 * MARGIN), p)
    scale_bar(fig, (W + 2 * MARGIN, H + 2 * MARGIN))
    fig.savefig(full)
    fig.savefig(PREVIEW, dpi=40)
    # tiled on Letter
    tw, th = LETTER[0] - 2 * MARGIN, LETTER[1] - 2 * MARGIN
    cols, rows = int(math.ceil(W / tw)), int(math.ceil(H / th))
    tiles = os.path.join(OUT, "v0-tray-template_letter-tiles.pdf")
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
