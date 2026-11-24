# lane 10, decision 2: gap between the wing's rolled mouth lip and the carrier (collar + plug), left side. Samples the wing
# surface in the lip zone (t' -14.6..-10.5, within 6 mm of the plug stadium) and reports the distance to the carrier.
import sys, numpy as np, trimesh; sys.path.insert(0, '../l9'); from sframe import *
D = sys.argv[1] if len(sys.argv) > 1 else None
if D: import sframe; sframe.STL = D
w = loadS('left_wing.stl'); c = loadS('GBG-SP-AR-L-L-LO-r5c carrier.stl')
p, fi = trimesh.sample.sample_surface_even(w, 400000)
XDC, XA, XZ = 11.0, 8.5, (210.0, 300.0)
zc = np.clip(p[:, 2], XZ[0] + XA, XZ[1] - XA); dd = np.hypot(p[:, 0] - XDC, p[:, 2] - zc) - XA   # distance outside the plug stadium
sel = (p[:, 1] > -14.8) & (p[:, 1] < -10.5) & (dd > -0.5) & (dd < 6.0)
P = p[sel]; q = trimesh.proximity.ProximityQuery(c); _, dist, _ = q.on_surface(P)
print('lip samples', len(P), 'gap to carrier: min %.2f p50 %.2f p95 %.2f max %.2f' % (dist.min(), *np.quantile(dist, [.5, .95]), dist.max()))
ang = np.degrees(np.arctan2(P[:, 2] - 255, P[:, 0] - XDC))
for a0 in range(-180, 180, 45):
    m = (ang >= a0) & (ang < a0 + 45)
    if m.any(): print(f'  sector {a0:4d}..{a0+45:4d} deg: max gap {dist[m].max():.2f}  (>0.5: {np.mean(dist[m] > 0.5)*100:.0f} % of samples)')
