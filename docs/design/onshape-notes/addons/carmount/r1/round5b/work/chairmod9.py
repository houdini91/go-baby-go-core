#!/usr/bin/env python3
"""round 5b chair change (APPROXIMATE CONCEPT cut into the real l62 meshes). Chair frame: mm, Z up, -Y front,
rear plane y = 110 + 0.0875 z (5 deg recline). Replaces round 5's T-slot rail (gone).
1. BACK SLOTS: 2 vertical through-slots, 5.3 wide (a 4.5 screw or M5 passes; a 5.5 finger probe does not), at x +-30,
   square to the back. Base: z 50..142 (as low as the pan fillet allows, stops below the base/mid_back lap z 150-166).
   mid_back: z 172..262 (runs through the existing M5 holes at x +-30, z 231, which keep working).
2. BOTTOM SOCKETS: unchanged from round 5 (4 keyed slots 26 x 10 x 3.5 round the M6 holes).
Nothing new behind the rear plane; nothing new on the child side except the slots (covered by the back cushion)."""
import numpy as np
import manifold3d as mf
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../round5/work'))
import chairmod as CM5
HOLES = CM5.HOLES; SOCK = CM5.SOCK; key_sock = CM5.key_sock; sock_tool = CM5.sock_tool
SLOT = dict(x=30.0, w=5.3, base=(50.0, 142.0), mid=(172.0, 262.0))
SHEAR = CM5.SHEAR


def _stadium(x, z0, z1, w, d0=-6.0, d1=42.0, seg=20):
    r = w / 2
    c = mf.Manifold.cylinder(d1 - d0, r, r, seg)          # along local z -> rotate to local d (y)
    c = c.rotate((-90, 0, 0)).translate((0, d0, 0))      # axis along +d
    a = c.translate((x, 0, z0 + r)); b = c.translate((x, 0, z1 - r))
    return mf.Manifold.hull(a + b)


def slot_tool(g=0.0, which=('base', 'mid'), x=None, d=(-6.0, 42.0)):
    """d: depth range from the rear plane (the wall is about 20 thick); use (0.5, 19.5) for in-wall checks"""
    t = None; X = SLOT['x'] if x is None else x
    for wname in which:
        z0, z1 = SLOT[wname]
        for sx in (-X, X):
            s = _stadium(sx, z0 - g, z1 + g, SLOT['w'] + 2 * g, d[0], d[1])
            t = s if t is None else t + s
    return t.transform(SHEAR)


def modify(base, mid):
    out = {}
    tb = slot_tool(which=('base',)) + sock_tool(); gb = slot_tool(1.0, ('base',)) + sock_tool(1.0)
    out['base_cr'] = base - gb; out['base_hl'] = (base ^ gb) - tb
    tm = slot_tool(which=('mid',)); gm = slot_tool(1.0, ('mid',))
    out['mid_cr'] = mid - gm; out['mid_hl'] = (mid ^ gm) - tm
    return out
