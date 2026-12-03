# -*- coding: utf-8 -*-
"""Tiny helpers for the simple box-and-cylinder models in cad/scripts/.

Every dimension is an expression on the `Params` spreadsheet, so editing a value
there and pressing Recompute updates the model. Expressions are written with bare
parameter names, e.g. E("bar_len + socket_z"); E() adds the `Params.` prefix.
"""
import os
import re

import FreeCAD as App

V = App.Vector

STATUS_COLOR = {"measured": (0.75, 0.95, 0.75), "provisional": (1.0, 0.95, 0.6),
                "derived": (0.8, 0.88, 1.0)}
_FUNCS = {"sqrt", "sin", "cos", "tan", "atan", "atan2", "abs", "min", "max",
          "placement", "rotation", "vector", "pi"}


def E(expr):
    """'a + b * 2' -> 'Params.a + Params.b * 2' (function names left alone)."""
    def sub(m):
        w = m.group(1)
        return w if w in _FUNCS else "Params." + w
    return re.sub(r"(?<![\w.])([a-z_][a-z0-9_]*)\b(?!\s*\()", sub, str(expr))


def new_doc(name):
    if name in App.listDocuments():
        App.closeDocument(name)
    return App.newDocument(name)


def params(doc, rows):
    """rows: (name, value or '=formula', unit, status, source). Values are unitless
    numbers in the unit column (mm or deg); formulas may use other names directly."""
    sh = doc.addObject("Spreadsheet::Sheet", "Params")
    for c, h in zip("ABCDE", ("name", "value", "unit", "status", "source")):
        sh.set(c + "1", h)
        sh.setStyle(c + "1", "bold")
    for r, (name, val, unit, status, src) in enumerate(rows, start=2):
        sh.set("A%d" % r, name)
        sh.set("B%d" % r, str(val))
        sh.setAlias("B%d" % r, name)
        sh.set("C%d" % r, unit)
        sh.set("D%d" % r, status)
        sh.set("E%d" % r, "'" + src)
        if status in STATUS_COLOR:
            sh.setBackground("D%d" % r, STATUS_COLOR[status])
    sh.setColumnWidth("A", 170)
    sh.setColumnWidth("E", 520)
    return sh


def _set(obj, prop, val):
    if isinstance(val, str):
        obj.setExpression(prop, E(val))
    elif prop.startswith("Placement.Base."):
        pl = obj.Placement
        setattr(pl.Base, prop[-1], val)
        obj.Placement = pl
    else:
        setattr(obj, prop, val)


def _style(obj, color, transparency):
    if App.GuiUp and color is not None:
        obj.ViewObject.ShapeColor = color
        obj.ViewObject.Transparency = transparency


def prim(doc, typ, label, props, pos, rot=None, parent=None, color=None, transparency=0):
    obj = doc.addObject(typ, re.sub(r"\W", "_", label))
    obj.Label = label
    if rot is not None:
        obj.Placement = App.Placement(V(0, 0, 0), rot)
    for k, v in props.items():
        _set(obj, k, v)
    for axis, v in zip("xyz", pos):
        _set(obj, "Placement.Base." + axis, v)
    if parent is not None:
        parent.addObject(obj)
    _style(obj, color, transparency)
    return obj


def box(doc, label, L, W, H, pos, **kw):
    """Box spanning [x, x+L] x [y, y+W] x [z, z+H] from corner pos."""
    return prim(doc, "Part::Box", label, {"Length": L, "Width": W, "Height": H}, pos, **kw)


AXIS_ROT = {"z": None, "x": App.Rotation(V(0, 1, 0), 90), "y": App.Rotation(V(1, 0, 0), -90)}


def cyl(doc, label, r, h, pos, axis="z", **kw):
    """Cylinder from pos along +axis."""
    return prim(doc, "Part::Cylinder", label, {"Radius": r, "Height": h}, pos,
                rot=AXIS_ROT[axis], **kw)


def wedge_xz(doc, label, length, h_start, h_end, thick, pos, toward_minus_x=False, **kw):
    """Plate in the XZ plane, `thick` along +Y, running `length` along +X (or -X)
    from pos, height h_start at pos sloping to h_end. Used for tray side walls and ramps."""
    rot = App.Rotation(V(0, 0, 1), 90 if toward_minus_x else -90)
    props = {"Xmin": 0, "Xmax": thick, "Ymin": 0, "Ymax": length, "Zmin": 0, "Zmax": h_start,
             "X2min": 0, "X2max": thick, "Z2min": 0, "Z2max": h_end}
    obj = prim(doc, "Part::Wedge", label, props, pos, rot=rot, **kw)
    # rotation about Z by -90 maps local +X to -Y, so shift by `thick` to keep +Y growth
    if not toward_minus_x:
        _set(obj, "Placement.Base.y", "(%s) + (%s)" % (pos[1], thick)
             if isinstance(pos[1], str) or isinstance(thick, str) else pos[1] + thick)
    return obj


def part(doc, label, parent=None, placement=None):
    p = doc.addObject("App::Part", re.sub(r"\W", "_", label))
    p.Label = label
    if placement:
        p.setExpression("Placement", E(placement))
    if parent is not None:
        parent.addObject(p)
    return p


TRAY_COLOR = (0.72, 0.72, 0.76)


def tray(doc, parent, color=TRAY_COLOR):
    """Pawler tray in its own frame: origin at the back wall's outer face, floor bottom,
    centre line; lip faces +X. Uses tray_width/depth/back_h/lip_h/sheet."""
    t = part(doc, "Tray", parent)
    box(doc, "Tray floor", "tray_depth", "tray_width", "tray_sheet", (0, "-tray_width / 2", 0),
        parent=t, color=color)
    box(doc, "Tray back wall", "tray_sheet", "tray_width", "tray_back_h", (0, "-tray_width / 2", 0),
        parent=t, color=color)
    wedge_xz(doc, "Tray side L", "tray_depth", "tray_back_h", "tray_lip_h", "tray_sheet",
             (0, "tray_width / 2 - tray_sheet", 0), parent=t, color=color)
    wedge_xz(doc, "Tray side R", "tray_depth", "tray_back_h", "tray_lip_h", "tray_sheet",
             (0, "-tray_width / 2", 0), parent=t, color=color)
    return t


def global_shape(obj):
    s = obj.Shape.copy()
    s.Placement = obj.getGlobalPlacement()
    return s


def overlap(a, b):
    if not a.BoundBox.intersect(b.BoundBox):
        return 0.0
    return a.common(b).Volume


def screenshots(doc, img_dir, stem, views=("side", "angle"), size=(1600, 900)):
    if not App.GuiUp:
        return []
    import FreeCADGui as Gui
    Gui.ActiveDocument = Gui.getDocument(doc.Name)
    v = Gui.ActiveDocument.ActiveView
    v.setAnimationEnabled(False)  # otherwise the image is taken mid-rotation
    v.setCameraType("Orthographic")
    out = []
    for name in views:
        {"side": v.viewFront, "top": v.viewTop}.get(name, v.viewIsometric)()
        v.fitAll()
        path = os.path.join(img_dir, "%s_%s.png" % (stem, name))
        v.saveImage(path, size[0], size[1], "White")
        out.append(path)
    return out
