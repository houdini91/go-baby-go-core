# lane 18: room around the release shaft axis (Q d' 6.7, z 237.5) in the 9f8f/8cb5 export: per t' station, the distance from the
# axis to the nearest carrier boundary that is NOT the shaft bore (r > 2.05), split by direction; plus the other parts.
import sys, numpy as np, trimesh
sys.path.insert(0, '../l9'); from sframe import loadS
AX = np.array([6.7, 237.5]); side = sys.argv[1] if len(sys.argv) > 1 else 'L'
suf = '' if side == 'L' else ' (1)'; mir = side == 'R'
names = {'car': 'GBG-SP-AR-%s-L-LO-r5c carrier.stl' % side, 'arm': 'GBG-SP-RA-r5c release arm%s.stl' % suf,
         'shaft': 'GBG-SP-RD-r5c release shaft%s.stl' % suf, 'catch': 'GBG-SP-CT-r5c catch%s.stl' % suf,
         'btn': 'GBG-SP-BT-r5c button%s.stl' % suf, 'key': 'GBG-SP-RK-r5c rear key plug%s.stl' % suf,
         'ret1': 'GBG-SP-SP-r5c spring OD 6 x 0.6 x 16 (return 1, reference, bought)%s.stl' % suf}
M = {k: loadS(v, mirror=mir) for k, v in names.items()}
for k, m in M.items():
    b = m.bounds; print(f"{k:6s} d' {b[0,0]:7.2f}..{b[1,0]:7.2f}  t' {b[0,1]:7.2f}..{b[1,1]:7.2f}  z {b[0,2]:7.2f}..{b[1,2]:7.2f}")
for t in np.arange(-30.0, 8.01, 1.0):
    out = [f"t' {t:6.1f}"]
    for k in ('car', 'arm', 'catch', 'btn', 'key', 'ret1'):
        s = M[k].section(plane_origin=[0, t, 0], plane_normal=[0, 1, 0])
        if s is None: continue
        P = np.vstack([seg for seg in s.discrete]) if hasattr(s, 'discrete') else None
        pts = np.vstack([np.c_[e[:, 0], e[:, 2]] for e in s.discrete])
        # densify
        r = np.hypot(pts[:, 0] - AX[0], pts[:, 1] - AX[1])
        r2 = r[r > 2.05] if k == 'car' else r
        if len(r2) == 0: continue
        i = np.argmin(np.where(r > 2.05, r, 1e9)) if k == 'car' else np.argmin(r)
        ang = np.degrees(np.arctan2(pts[i, 1] - AX[1], pts[i, 0] - AX[0]))
        out.append(f"{k} {r2.min():5.2f}@{ang:4.0f}")
    print('  '.join(out))
