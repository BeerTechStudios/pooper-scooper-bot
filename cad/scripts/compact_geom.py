# -*- coding: utf-8 -*-
"""Pure-Python geometry for the compact layout (no FreeCAD): tray tilt vs lift, where the
tray swings, the lift heights, and the tilt cam slot. Used by compact_concept.py and
v1_motion_rig.py, and runnable on its own for parameter searches.

Frame: x forward, z up, y left; tray centred at x = 0 on the ground.
Tilt: + = lip up. The tray hangs from a pivot just behind its back wall, `pivot_h`
above its floor; the pivot rides a carriage that moves straight up (`lift`).
"""
import math


def smooth(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


def tilt_at(p, lift):
    """Tray tilt (deg) vs lift (mm), same curve as the Params `tilt` row:
      lift <= tilt_dead          level (the tray can ride bumps and dips without tilting)
      tilt_dead .. lift_c        up to carry_tilt (lip up)
      lift_c .. lift_d-tip_zone  back to level
      last tip_zone              forward to -dump_tilt (lip down, into the bin)"""
    z0, lc, ld = p["tilt_dead"], p["lift_c"], p["lift_d"]
    lt = ld - p["tip_zone"]
    if lift <= z0:
        return 0.0
    if lift <= lc:
        return p["carry_tilt"] * smooth((lift - z0) / (lc - z0))
    if lift <= lt:
        return p["carry_tilt"] * (1 - smooth((lift - lc) / (lt - lc)))
    return -p["dump_tilt"] * smooth((lift - lt) / (ld - lt))


def derived(p):
    p["pivot_x"] = -p["tray_depth"] / 2 - p["stub_od"] / 2 - p["bracket_t"]
    p.setdefault("bin_x1", p["pivot_x"] - p["block"] / 2 - 8)
    p["bin_x0"] = p["bin_x1"] - p["bin_l"]
    p["bin_top"] = p["ground_clear"] + p["bin_h"]


def hanging_points(p):
    """Tray and yoke outline in the yoke frame (origin at the pivot), x forward, z up."""
    dx, ph, d = p["stub_od"] / 2 + p["bracket_t"], p["pivot_h"], p["tray_depth"]
    yoke_h = p["socket_z"] + p["stub_len"] + p["rubber_h"] - ph
    pts = [(dx + d * i / 10, -ph) for i in range(11)]
    pts += [(dx, -ph + p["tray_back_h"]), (dx + d, -ph + p["tray_lip_h"])]
    w = p["arm_w"] / 2
    pts += [(-w, -p["arm_below"]), (w, -p["arm_below"]), (-w, yoke_h + 10), (w, yoke_h + 10)]
    return pts


def place(p, pts, lift, tilt):
    a = math.radians(-tilt)
    px, pz = p["pivot_x"], p["pivot_h"] + lift
    return [(px + x * math.cos(a) + z * math.sin(a), pz - x * math.sin(a) + z * math.cos(a)) for x, z in pts]


def clear_ok(p, lift):
    """Every tray point clears the bin (when over it) or the ground (elsewhere)."""
    for x, z in place(p, hanging_points(p), lift, tilt_at(p, lift)):
        floor = p["bin_top"] + p["bin_clear"] if x < p["bin_x1"] + 10 else p["dump_clear"]
        if z < floor - 1e-6:
            return False
    return True


def solve_lifts(p):
    """lift_c: carry lift (lowest point at carry_clear, and at least tilt_dead + carry_zone).
    bin_x1: bin front wall behind everything that swings back below the rim while carrying.
    lift_d: smallest lift that keeps the carry -> tip path clear of the ground and the bin."""
    p.pop("bin_x1", None)
    derived(p)
    pts = hanging_points(p)
    p["lift_c"] = max(p["tilt_dead"] + p["carry_zone"],
                      p["carry_clear"] - min(z for _, z in place(p, pts, 0, p["carry_tilt"])))
    p["lift_d"] = 1e6  # placeholder; only the carry part of the curve is used next
    back = min(x for i in range(41) for x, z in place(p, pts, p["lift_c"] * i / 40, tilt_at(p, p["lift_c"] * i / 40))
               if z < p["bin_top"] + p["bin_clear"])
    p["bin_x1"] = min(p["pivot_x"] - p["block"] / 2 - 8, back - 10)
    derived(p)
    ld = p["lift_c"] + p["tip_zone"] + 20
    while ld < 1500:
        p["lift_d"] = ld
        if all(clear_ok(p, p["lift_c"] + (ld - p["lift_c"]) * i / 200) for i in range(201)):
            return p
        ld += 2
    raise RuntimeError("no dump lift found")


# ---------------------------------------------------------------- tilt cam slot
def pin_local(p):
    a = math.radians(p["cam_arm_ang"])
    return (p["cam_arm_r"] * math.cos(a), p["cam_arm_r"] * math.sin(a))


def pin_at(p, lift):
    return place(p, [pin_local(p)], lift, tilt_at(p, lift))[0]


def lifts(p, n=601):
    lo, hi = -p["float_down"], p["lift_d"]
    return [lo + (hi - lo) * i / (n - 1) for i in range(n)]


def cam_path(p, n=601):
    return [pin_at(p, lf) for lf in lifts(p, n)]


def cam_check(p, n=1201):
    """(worst pressure angle deg, at lift; slowest pin speed / lift speed).
    Pressure angle: between the slot normal and the pin's arc direction, only where the
    tilt is changing. 0 = ideal, near 90 = locks. Pin speed near 0 = cusp (wedges)."""
    ls = lifts(p, n)
    worst, at, slow = 0.0, 0.0, float("inf")
    pin = pin_local(p)
    for i in range(1, n - 1):
        lf = ls[i]
        (x0, z0), (x1, z1) = pin_at(p, ls[i - 1]), pin_at(p, ls[i + 1])
        tx, tz = x1 - x0, z1 - z0
        L = math.hypot(tx, tz)
        slow = min(slow, L / (ls[i + 1] - ls[i - 1]))
        dtilt = abs(tilt_at(p, ls[i + 1]) - tilt_at(p, ls[i - 1])) / (ls[i + 1] - ls[i - 1])
        if dtilt < 0.02 or L < 1e-9:
            continue
        nx, nz = -tz / L, tx / L
        t = tilt_at(p, lf)
        (ax, az), (bx, bz) = place(p, [pin], lf, t)[0], place(p, [pin], lf, t + 0.5)[0]
        ux, uz = bx - ax, bz - az
        U = math.hypot(ux, uz)
        pa = math.degrees(math.acos(min(1.0, abs(nx * ux + nz * uz) / U)))
        if pa > worst:
            worst, at = pa, lf
    return worst, at, slow


def slot_outline(path, r, cap=12):
    """Closed outline of a slot of half-width r along `path` (offsets + round ends)."""
    def normal(i):
        a, b = path[max(i - 1, 0)], path[min(i + 1, len(path) - 1)]
        tx, tz = b[0] - a[0], b[1] - a[1]
        L = math.hypot(tx, tz) or 1.0
        return -tz / L, tx / L
    nrm = [normal(i) for i in range(len(path))]
    left = [(x + r * nx, z + r * nz) for (x, z), (nx, nz) in zip(path, nrm)]
    right = [(x - r * nx, z - r * nz) for (x, z), (nx, nz) in zip(path, nrm)]

    def capped(c, start):
        a0 = math.atan2(start[1], start[0])
        return [(c[0] + r * math.cos(a0 - math.pi * k / cap), c[1] + r * math.sin(a0 - math.pi * k / cap))
                for k in range(1, cap)]
    return left + capped(path[-1], nrm[-1]) + right[::-1] + capped(path[0], (-nrm[0][0], -nrm[0][1]))


def cg_local(p):
    """Rough centre of mass of the tray + load in the yoke frame (floor centre, 25 mm up)."""
    return (p["stub_od"] / 2 + p["bracket_t"] + p["tray_depth"] / 2, -p["pivot_h"] + 25)


def gravity_return(p, n=801):
    """Smallest d(tray CoM height)/d(lift) over the motion. The actuator only lifts, so the
    tray comes back down and turns back to level under its own weight: this must stay
    > 0 everywhere (the carriage's own weight adds margin). Returns (min, at lift)."""
    ls = lifts(p, n)
    worst, at = float("inf"), 0.0
    c = cg_local(p)
    for i in range(1, n - 1):
        z0 = place(p, [c], ls[i - 1], tilt_at(p, ls[i - 1]))[0][1]
        z1 = place(p, [c], ls[i + 1], tilt_at(p, ls[i + 1]))[0][1]
        d = (z1 - z0) / (ls[i + 1] - ls[i - 1])
        if d < worst:
            worst, at = d, ls[i]
    return worst, at


def cam_check_active(p, frac=0.3, n=1201):
    """Worst pressure angle where the tilt rate is at least `frac` of its maximum."""
    ls = lifts(p, n)
    rates = [abs(tilt_at(p, ls[i + 1]) - tilt_at(p, ls[i - 1])) for i in range(1, n - 1)]
    top = max(rates) or 1.0
    q = dict(p)
    worst, at = 0.0, 0.0
    pin = pin_local(p)
    for i in range(1, n - 1):
        if rates[i - 1] < frac * top:
            continue
        lf = ls[i]
        (x0, z0), (x1, z1) = pin_at(p, ls[i - 1]), pin_at(p, ls[i + 1])
        tx, tz = x1 - x0, z1 - z0
        L = math.hypot(tx, tz)
        nx, nz = -tz / L, tx / L
        t = tilt_at(p, lf)
        (ax, az), (bx, bz) = place(p, [pin], lf, t)[0], place(p, [pin], lf, t + 0.5)[0]
        ux, uz = bx - ax, bz - az
        pa = math.degrees(math.acos(min(1.0, abs(nx * ux + nz * uz) / math.hypot(ux, uz))))
        if pa > worst:
            worst, at = pa, lf
    return worst, at

