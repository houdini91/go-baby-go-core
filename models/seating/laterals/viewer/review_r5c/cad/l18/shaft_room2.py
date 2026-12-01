import sys, numpy as np
sys.path.insert(0, '../l9'); from sframe import loadS
AX = np.array([6.7, 237.5])
car = loadS('GBG-SP-AR-L-L-LO-r5c carrier.stl')
for t in [float(a) for a in sys.argv[1:]]:
    s = car.section(plane_origin=[0, t, 0], plane_normal=[0, 1, 0])
    pts = np.vstack([np.c_[e[:, 0], e[:, 2]] for e in s.discrete])
    # densify segments
    segs = []
    for e in s.discrete:
        for a, b in zip(e[:-1], e[1:]):
            n = max(2, int(np.hypot(*(b[[0, 2]] - a[[0, 2]])) / 0.05))
            segs.append(np.linspace(a[[0, 2]], b[[0, 2]], n))
    P = np.vstack(segs); r = np.hypot(*(P - AX).T); ang = np.degrees(np.arctan2(P[:, 1] - AX[1], P[:, 0] - AX[0]))
    row = [f"t' {t:5.1f}:"]
    for a0 in range(-180, 180, 30):
        m = (ang >= a0) & (ang < a0 + 30) & (r > 2.05)
        row.append(f"{a0:4d}:{r[m].min():5.2f}" if m.any() else f"{a0:4d}:  -  ")
    print(' '.join(row))
