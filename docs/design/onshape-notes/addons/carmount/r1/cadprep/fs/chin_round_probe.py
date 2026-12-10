#!/usr/bin/env python3
"""#27 must-fix (8 Dec): the small-car chin edge round. For the d13 S0 runner profile (kit8 runner_profile, chin sized for +25)
report, per part of the leg-band outline (ahead of the seat edge): the local half-thickness and the round d13 applies there
(R_nose clamped to 0.88 x half-thickness). Then the same for chin variants with a longer flat bottom (CHIN_FLAT = the 0.35 L
fraction in kit8) to find the smallest change that lets an R8 round fit (half-thickness >= 8 / 0.88 = 9.1 everywhere on the
chin). Usage: python chin_round_probe.py"""
import sys, os, math, types
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..', 'round13', 'work')))
try:
    import gl12  # noqa: F401
except Exception:
    sys.modules['gl12'] = types.ModuleType('gl12')
import numpy as np
from shapely.geometry import Polygon
import d13

KT = d13.KT
K = KT.K
TARGET = 8.0


def chin_profile(o, flat):
    """kit8 runner_profile at tilt 0 with the chin flat-bottom fraction `flat` (kit8: 0.35); chin sized for +25 as d13 does"""
    yn, yt, h0 = K['run_nose'], K['run_tail'], K['run_h0']
    o = int(math.ceil(o)); ye = -90.0 + o; yc = ye - K['chin_gap']
    _cd = KT.chin_depth                          # the real d13 profile: chin sized for +25 (as d13.runner_sdf patches it)
    KT.chin_depth = (lambda o_: _cd(o_ + 25) if o_ > 0 else _cd(o_))
    try:
        base = KT.runner_profile(0, int(math.ceil(o)))
    finally:
        KT.chin_depth = _cd
    dep = max(KT.chin_depth(o + 25), h0 + 6.0)
    L = yc - yn
    chin = [(yc, -h0), (yc, -dep), (yc - flat * L, -dep), (yn + 6, -min(10.0, dep)), (yn, -6.0), (yn, 0.0), (yc, 0.0)]
    P = Polygon(chin).buffer(0)
    P = P.buffer(-4.0, join_style=1).buffer(4.0, join_style=1)
    P = base.union(P).buffer(8.0, join_style=1).buffer(-8.0, join_style=1) if flat != 0.35 else base
    return P, ye, yc, dep


def parts(P, ye, yc, dep):
    fP, fT = KT.sdf2(P, 0.2, thick=True)
    ring = P.exterior
    s = np.arange(0, ring.length, 0.25)
    pts = np.array([[ring.interpolate(v).x, ring.interpolate(v).y] for v in s])
    band = pts[:, 0] < ye                                    # ahead of the seat edge = the leg band
    pts = pts[band]
    y, z = pts[:, 0], pts[:, 1]
    t = fT(y, z)
    r = np.minimum(K['R_nose'], np.maximum(1.5, 0.88 * t))
    names = np.where(z < -dep + 2.0, 'bottom', np.where(y > yc - 1.0, 'back face', np.where(z > -1.0, 'top', np.where(y < K['run_nose'] + 7, 'nose', 'front slant'))))
    out = {}
    for n in ('back face', 'bottom', 'front slant', 'nose', 'top'):
        m = names == n
        if m.any():
            out[n] = (float(t[m].min()), float(r[m].min()), float(y[m].min()), float(y[m].max()), float(z[m].min()), float(z[m].max()))
    return out


o = d13.fwd0_for('S', 0)[2]['o']
print('S0: o %.1f, seat edge y %.1f; leg band = y < seat edge; d13 round = min(R_nose %g, 0.88 x half-thickness)' % (o, -90 + o, K['R_nose']))
for flat in (0.35, 0.45, 0.50, 0.55, 0.60, 0.70):
    P, ye, yc, dep = chin_profile(o, flat)
    res = parts(P, ye, yc, dep)
    worst = min(v[1] for v in res.values())
    xs = '  '.join('%s: half-t %.2f r %.2f' % (k, v[0], v[1]) for k, v in res.items())
    print('flat %.2f (bottom %.1f long, area +%.0f mm2): min r %.2f %s | %s' % (flat, flat * (yc - K['run_nose']), P.area - chin_profile(o, 0.35)[0].area,
                                                                                worst, 'R8 FITS' if worst >= TARGET else 'R8 does not fit', xs))
