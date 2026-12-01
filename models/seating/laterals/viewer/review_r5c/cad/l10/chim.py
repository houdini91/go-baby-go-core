# lane 10: probe a chimney under the shaft arm (t' tArm+-2, d' 3.8..13.7) from z 234 down: where does the carrier end?
import sys, numpy as np, trimesh; sys.path.insert(0, '../l9'); from sframe import *
car = loadS('GBG-SP-AR-L-L-LO-r5c carrier.stl')
print('carrier S bbox', car.bounds.round(1))
for t in [-33, -30, -27.4, -25.4, -23.4, -21]:
    row = []
    for d in [3.8, 6, 8.5, 11, 13.7, 16]:
        o = np.array([[d, t, 234.0]]); hits, _, _ = car.ray.intersects_location(o, np.array([[0, 0, -1.0]]))
        zs = sorted(hits[:, 2], reverse=True) if len(hits) else []
        row.append('%5.1f:%s' % (d, ','.join('%.1f' % z for z in zs[:4])))
    print('t', t, ' | '.join(row))
