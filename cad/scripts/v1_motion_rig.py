# -*- coding: utf-8 -*-
"""V1 motion rig: the compact layout (compact_concept.py) built to be operated by hand.

Purpose (owner, 2026-12-03): not to prove pickup, but to run every motion the motors
will make, by hand, before buying motors: tray lift and the cam-driven tip into the bin,
the gravity return, the spade reach / pull / lift, the bin sliding out and back in,
and the station lift and tip. A luggage scale on each hand pull gives the force the
motor needs. Writes cad/v1-motion-rig.FCStd and docs/img/v1-motion-rig_*.

Run in the FreeCAD Python console:
    p = r"<repo>/cad/scripts/v1_motion_rig.py"
    exec(open(p).read(), {"__file__": p, "__name__": "__main__"})
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.modules.pop("compact_concept", None)
import compact_concept  # noqa: E402

if __name__ == "__main__":
    compact_concept.main(rig=True)
