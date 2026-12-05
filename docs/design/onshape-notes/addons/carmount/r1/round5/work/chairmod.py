#!/usr/bin/env python3
"""carmount round 5: the "car-ready" chair features (APPROXIMATE CONCEPT, cut into the real l62 chair meshes).
Chair frame: mm, Z up, -Y front, rear plane y = 110 + 0.0875 z (5 deg recline).

1. BACK RAIL (base only): one recessed T-slot down the centre of the base's rear face, open at the bottom.
   mouth x +-10, lips 3 thick (d 0..3 from the rear face), cavity x +-15, d 3..7. z -1 (open through the underside) .. 146,
   45 deg roof at the top (no bridge). It stops below the base/mid_back lap joint (z 150-166: 5.4 mm skin over the tongue).
   Nothing sticks out behind the rear plane (flush zone kept). Rods (x +-59.3) and the side-pad / headrest interfaces untouched.
2. BOTTOM SOCKETS (base underside): 4 keyed slots 26 (x) x 10 (y) x 3.5 deep, one round each existing M6 hole A1-A4.
   10 wide = a 10 mm bridge when the base prints on its underside (rule: bridges <= 11). No new holes.
cut(grow) returns the tool; grow > 0 makes the highlight lining (1 mm skin of chair round each new feature)."""
import numpy as np
import manifold3d as mf

HOLES = [(-45, -33.4), (45, -33.4), (-45, 54.5), (45, 54.5)]
RAIL = dict(mouth=10.0, lip=3.0, cav=15.0, depth=7.0, z0=-1.0, z1=146.0)
SOCK = dict(wx=26.0, wy=10.0, h=3.5)
SHEAR = np.array([[1, 0, 0, 0], [0, -1, 0.0875, 110.0], [0, 0, 1, 0]], float)   # local (x, d, z) -> chair (x, y, z)


def _box(x0, x1, y0, y1, z0, z1):
    return mf.Manifold.cube((x1 - x0, y1 - y0, z1 - z0)).translate((x0, y0, z0))


def _roofbox(x0, x1, d0, d1, z0, z1):
    """box in local (x, d, z) whose top slopes 45 deg: top at z1 - d (self-supporting roof)"""
    pts = [(x, d, z) for x in (x0, x1) for d in (d0, d1) for z in (z0,)] + [(x, d, z1 - max(d, 0.0)) for x in (x0, x1) for d in (d0, d1)]
    return mf.Manifold.hull_points(np.array(pts, float))


def rail_tool(g=0.0, z1=None):
    R = RAIL; z1 = R['z1'] if z1 is None else z1
    loc = _roofbox(-R['mouth'] - g, R['mouth'] + g, -3, R['lip'] + 0.01, R['z0'] - 1, z1 + g) + \
        _roofbox(-R['cav'] - g, R['cav'] + g, R['lip'] - g, R['depth'] + g, R['z0'] - 1, z1 + g)
    return loc.transform(SHEAR)


def sock_tool(g=0.0):
    S = SOCK; t = None
    for x, y in HOLES:
        b = _box(x - S['wx'] / 2 - g, x + S['wx'] / 2 + g, y - S['wy'] / 2 - g, y + S['wy'] / 2 + g, -1, S['h'] + g)
        t = b if t is None else t + b
    return t


def key_rail(s0, s1, c=0.3):
    """the matching T key (wedge side), chair frame, between chair heights s0..s1; c = clearance per side"""
    R = RAIL
    loc = _box(-R['mouth'] + c, R['mouth'] - c, -0.5, R['lip'] + 0.01, s0, s1) + \
        _box(-R['cav'] + c, R['cav'] - c, R['lip'] + c, R['depth'] - c, s0, s1)
    return loc.transform(SHEAR)


def key_sock(x, y, c=0.2):
    S = SOCK
    return _box(x - S['wx'] / 2 + c, x + S['wx'] / 2 - c, y - S['wy'] / 2 + c, y + S['wy'] / 2 - c, 0, S['h'] - c)


def modify(base, mid=None):
    """base, mid: manifolds of the original parts. Returns dict of new manifolds:
    base_cr / mid_cr (chair parts with the features, lining removed), base_hl / mid_hl (1 mm highlight lining)."""
    out = {}
    tb = rail_tool() + sock_tool(); gb = rail_tool(1.0) + sock_tool(1.0)
    out['base_cr'] = base - gb; out['base_hl'] = (base ^ gb) - tb
    out['removed_base'] = base ^ tb
    return out
