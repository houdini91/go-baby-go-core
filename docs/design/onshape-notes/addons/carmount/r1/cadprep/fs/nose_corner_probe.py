#!/usr/bin/env python3
"""#27 smoke 5: S0 nose-front corner (nose, -6) radius. For each candidate: does the FS profile pass cornerData's fit test, and how
far is the FS outline (as drawn) from kit8's runner_profile in the chin window. Usage: python nose_corner_probe.py"""
import sys, os, math, types
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..', 'round13', 'work')))
try:
    import gl12  # noqa: F401
except Exception:
    sys.modules['gl12'] = types.ModuleType('gl12')
from shapely.geometry import box
import fsequiv as F
import d13

lit, _ = F.fs_constants(os.path.join(HERE, 'cm_constants.fs'))
o = lit['CAR_O'][0][0]; yn = lit['RUN_NOSE_Y']; yc = lit['CHAIR_FRONT_Y'] + o - lit['CHIN_GAP']
_cd = d13.KT.chin_depth
d13.KT.chin_depth = (lambda o_: _cd(o_ + 25) if o_ > 0 else _cd(o_))
kp = d13.KT.runner_profile(0, int(math.ceil(o)))
d13.KT.chin_depth = _cd
W = box(yn - 2.0, -70.0, yc - 1.0, 1.0)
Wn = box(yn - 2.0, -14.0, yn + 10.0, 1.0)                           # the nose alone
for r in (4.0, 3.5, 3.0, 2.5, 2.0):
    C = dict(lit); C['CHIN_NOSE_R'] = r
    P = F.fs_runner_profile(C, 0, 0)
    bad = F.corner_fit(P)
    fp = F.fs_outline(P)
    h = fp.intersection(W).boundary.hausdorff_distance(kp.intersection(W).boundary)
    hn = fp.intersection(Wn).boundary.hausdorff_distance(kp.intersection(Wn).boundary)
    print('nose corner R%.1f: fit %s | chin window Hausdorff %.3f, nose window %.3f' % (r, 'OK' if not bad else bad[0], h, hn))
