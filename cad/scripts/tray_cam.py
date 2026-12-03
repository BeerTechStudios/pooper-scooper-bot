# -*- coding: utf-8 -*-
"""Side-view kinematics of the V1 tray module (pure Python, no FreeCAD).

Shared by v1_tray_module.py (3D model and cam slot) and v0_layout.py (printable
cardboard template), so both always use the same cam path.

Side view: x forward (tray lip direction), z up, ground z = 0, x = 0 at the tip
axis with the tray down. Angles in degrees, counter-clockwise positive (a positive
tip turns the lip up and back toward the hopper).

p is a dict of the Params values (see v1_tray_module.ROWS).
"""
import math


def _rad(d):
    return math.radians(d)


def fixed_pivot(p):
    """Lower fixed link pivot (x, z); the upper one is link_gap above it."""
    return (-p["link_len"] * math.cos(_rad(p["link_down"])),
            p["axis_z0"] - p["link_len"] * math.sin(_rad(p["link_down"])))


def axis_at(p, th):
    """Tip axis (= lower coupler pivot) for link angle th."""
    fx, fz = fixed_pivot(p)
    return (fx + p["link_len"] * math.cos(_rad(th)), fz + p["link_len"] * math.sin(_rad(th)))


def tip_at(p, th):
    """Tray tip angle for link angle th: 0 until tip_start, then a smooth S-curve to
    tip_max at link_up. Must match the `tip` formula in the Params sheet."""
    if th <= p["tip_start"]:
        return 0.0
    if th >= p["link_up"]:
        return p["tip_max"]
    u = (th - p["tip_start"]) / (p["link_up"] - p["tip_start"])
    return p["tip_max"] * (3 * u * u - 2 * u ** 3)


def follower_at(p, th):
    ax, az = axis_at(p, th)
    a = _rad(p["arm_ang"] + tip_at(p, th))
    return (ax + p["arm_r"] * math.cos(a), az + p["arm_r"] * math.sin(a))


def angles(p, n=121):
    lo = p["link_down"] - p["float_down"]
    return [lo + (p["link_up"] - lo) * i / (n - 1) for i in range(n)]


def cam_path(p, n=121):
    """Follower centre line from the lowest float position to the top."""
    return [follower_at(p, th) for th in angles(p, n)]


def pressure_angles(p, n=241):
    """Cam pressure angle along the tipping part of the slot, in degrees.
    0 = the slot pushes the follower straight along its arc (ideal);
    near 90 = the slot pushes through the tip axis and the cam locks."""
    out = []
    ths = angles(p, n)
    for i in range(1, n - 1):
        th = ths[i]
        if th <= p["tip_start"]:
            continue
        (x0, z0), (x1, z1) = follower_at(p, ths[i - 1]), follower_at(p, ths[i + 1])
        tx, tz = x1 - x0, z1 - z0
        L = math.hypot(tx, tz)
        if L < 1e-9:
            continue
        nx, nz = -tz / L, tx / L                       # slot normal
        a = _rad(p["arm_ang"] + tip_at(p, th))
        ex, ez = -math.sin(a), math.cos(a)            # follower's tangential direction
        out.append((th, math.degrees(math.acos(min(1.0, abs(nx * ex + nz * ez))))))
    return out


def rotate(pt, centre, deg):
    c, s = math.cos(_rad(deg)), math.sin(_rad(deg))
    x, z = pt[0] - centre[0], pt[1] - centre[1]
    return (centre[0] + c * x - s * z, centre[1] + s * x + c * z)


def tray_profile(p):
    """Tray side outline (x, z) with the tray down: floor, back wall, sloping side."""
    xb, xl = p["tray_back_x"], p["tray_back_x"] + p["tray_depth"]
    return [(xb, 0), (xl, 0), (xl, p["tray_lip_h"]), (xb, p["tray_back_h"]), (xb, 0)]


def tray_profile_at(p, th):
    ax, az = axis_at(p, th)
    dx, dz = ax - 0.0, az - p["axis_z0"]
    pts = [(x + dx, z + dz) for x, z in tray_profile(p)]
    return [rotate(q, (ax, az), tip_at(p, th)) for q in pts]


def contents_at(p, th):
    """Rough centre of a load lying in the tray (middle of the floor, 25 mm up),
    for link angle th. Behind the tip axis (x < axis) = falls toward the hopper."""
    ax, az = axis_at(p, th)
    pt = (ax + p["tray_back_x"] + p["tray_depth"] / 2, az - p["axis_z0"] + 25)
    return rotate(pt, (ax, az), tip_at(p, th))


def slot_outline(path, r, cap=12):
    """Closed outline (list of (x, z)) of a slot of half-width r along `path`:
    offset to both sides plus half-circle end caps. Used for the 3D cut and the
    printed template."""
    def normal(i):
        a = path[max(i - 1, 0)]
        b = path[min(i + 1, len(path) - 1)]
        tx, tz = b[0] - a[0], b[1] - a[1]
        L = math.hypot(tx, tz) or 1.0
        return -tz / L, tx / L
    left = [(x + r * nx, z + r * nz) for (x, z), (nx, nz) in ((path[i], normal(i)) for i in range(len(path)))]
    right = [(x - r * nx, z - r * nz) for (x, z), (nx, nz) in ((path[i], normal(i)) for i in range(len(path)))]

    def capped(centre, start, end_sign):
        nx, nz = start
        a0 = math.atan2(nz, nx)
        return [(centre[0] + r * math.cos(a0 + end_sign * math.pi * k / cap),
                 centre[1] + r * math.sin(a0 + end_sign * math.pi * k / cap)) for k in range(1, cap)]
    end_cap = capped(path[-1], normal(len(path) - 1), -1)
    start_cap = capped(path[0], tuple(-c for c in normal(0)), -1)
    return left + end_cap + right[::-1] + start_cap


def min_follower_speed(p, n=481):
    """Slowest follower speed relative to the tip-axis speed over the tip zone.
    Near 0 means the slot has a cusp (the follower stops and reverses)."""
    ths = angles(p, n)
    worst = float("inf")
    for i in range(1, n - 1):
        if ths[i] <= p["tip_start"]:
            continue
        f0, f1 = follower_at(p, ths[i - 1]), follower_at(p, ths[i + 1])
        a0, a1 = axis_at(p, ths[i - 1]), axis_at(p, ths[i + 1])
        worst = min(worst, math.hypot(f1[0] - f0[0], f1[1] - f0[1]) / math.hypot(a1[0] - a0[0], a1[1] - a0[1]))
    return worst
