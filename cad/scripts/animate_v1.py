# -*- coding: utf-8 -*-
"""Animate the V1 tray module: play it live in FreeCAD and/or save GIFs.

Sweeps `link_ang` from the rest angle to the top and back. Only the spreadsheet
and the moving containers are recomputed per frame, so it's quick.

In the FreeCAD Python console (with cad/v1-tray-module.FCStd open or not):
    p = r"<repo>/cad/scripts/animate_v1.py"
    exec(open(p).read(), {"__file__": p, "__name__": "__main__"})   # play live + save GIFs

or, after exec'ing it once with a different __name__:
    play()              # live in the 3D view, ~6 s
    save_gifs()         # docs/img/v1-tray-module_motion_{side,angle}.gif
"""
import math
import os
import sys
import tempfile
import time

import FreeCAD as App

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.modules.pop("tray_cam", None)
import tray_cam as cam  # noqa: E402

REPO = os.path.dirname(os.path.dirname(HERE))
FCSTD = os.path.join(REPO, "cad", "v1-tray-module.FCStd")
IMG = os.path.join(REPO, "docs", "img")
FORMULA = "=pose == 1 ? link_down : (pose == 2 ? tip_start : link_up)"


def _doc():
    doc = App.listDocuments().get("v1_tray_module") or App.openDocument(FCSTD)
    App.setActiveDocument(doc.Name)
    return doc


def _params(sh):
    names = ["link_len", "link_down", "link_up", "tip_start", "tip_max", "arm_r", "arm_ang", "axis_z0",
             "float_down"]
    return {n: float(sh.get(n)) for n in names}


def _frames(p, n):
    """Rest -> top (eased), short hold, top -> rest."""
    lo, hi = p["link_down"], p["link_up"]
    up = [lo + (hi - lo) * (0.5 - 0.5 * math.cos(math.pi * i / n)) for i in range(n + 1)]
    return up + [hi] * (n // 6) + up[::-1] + [lo] * (n // 6)


def _set(doc, sh, movers, th):
    sh.set("link_ang", "%.4f" % th)
    doc.recompute([sh] + movers)


def _movers(doc):
    return [o for o in doc.Objects if o.TypeId == "App::Part" and o.ExpressionEngine]


def play(seconds=6.0, n=60, view="angle"):
    import FreeCADGui as Gui
    doc = _doc()
    sh = doc.getObject("Params")
    p, movers = _params(sh), _movers(doc)
    Gui.ActiveDocument = Gui.getDocument(doc.Name)
    v = Gui.ActiveDocument.ActiveView
    v.setAnimationEnabled(False)
    (v.viewFront if view == "side" else v.viewIsometric)()
    v.fitAll()
    frames = _frames(p, n)
    try:
        for th in frames:
            _set(doc, sh, movers, th)
            Gui.updateGui()
            time.sleep(seconds / len(frames))
    finally:
        sh.set("link_ang", FORMULA)
        doc.recompute()


def save_gifs(n=36, size=(900, 520), ms=70):
    import FreeCADGui as Gui
    from PIL import Image, ImageDraw
    doc = _doc()
    sh = doc.getObject("Params")
    p, movers = _params(sh), _movers(doc)
    Gui.ActiveDocument = Gui.getDocument(doc.Name)
    v = Gui.ActiveDocument.ActiveView
    v.setAnimationEnabled(False)
    v.setCameraType("Orthographic")
    frames = _frames(p, n)
    tmp = tempfile.mkdtemp(prefix="v1anim_")
    out = []
    try:
        for view in ("side", "angle"):
            (v.viewFront if view == "side" else v.viewIsometric)()
            # fit to the whole motion: show the top pose, fit, then keep the camera
            _set(doc, sh, movers, p["link_up"])
            Gui.updateGui()
            v.fitAll()
            imgs = []
            for i, th in enumerate(frames):
                _set(doc, sh, movers, th)
                Gui.updateGui()
                f = os.path.join(tmp, "%s_%03d.png" % (view, i))
                v.saveImage(f, size[0], size[1], "White")
                im = Image.open(f).convert("RGB")
                lift = p["link_len"] * (math.sin(math.radians(th)) - math.sin(math.radians(p["link_down"])))
                ImageDraw.Draw(im).text((12, 10), "V1 tray module   lift %3.0f mm   tip %3.0f deg   "
                                        "(provisional dimensions)" % (lift, cam.tip_at(p, th)), fill=(0, 0, 0))
                imgs.append(im.convert("P", palette=Image.ADAPTIVE, colors=128))
            path = os.path.join(IMG, "v1-tray-module_motion_%s.gif" % view)
            imgs[0].save(path, save_all=True, append_images=imgs[1:], duration=ms, loop=0, optimize=True)
            out.append(path)
    finally:
        sh.set("link_ang", FORMULA)
        doc.recompute()
    return out


if __name__ == "__main__":
    play()
    for f in save_gifs():
        print("saved", f)
