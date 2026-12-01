# Fit the collar's rear plane t' = a + b d' + c z: >= 0.25 from the left wing's front everywhere on the collar footprint,
# least mean gap on the flat front (t' < -13). Footprint: stadium half-width 13 round d' 11, z 205.5..304.5, |x| <= 164.5.
import numpy as np
from sframe import *
w = loadS('left_wing.stl'); ri = trimesh.ray.ray_triangle.RayMeshIntersector(w)
pts = []
for z in np.arange(203.0, 307.1, 1.0):
    for d in np.arange(-3.0, 25.1, 0.5):
        dz = max(abs(z - 255.0) - 36.0, 0.0); dd = max(abs(d - 11.0) - 13.0 + 13.0, 0.0)
        # stadium: half-width 13 in d', straight part z 255 +- 36.5 (99/2 - 13), round ends
        zc = min(max(z, 255.0 - 36.5), 255.0 + 36.5)
        if np.hypot(d - 11.0, z - zc) > 13.0: continue
        if QS(d, -20.0, z)[0] > 164.5: continue
        pts.append((d, z))
pts = np.array(pts); O = np.c_[pts[:, 0], np.full(len(pts), -60.0), pts[:, 1]]
loc, idx, _ = ri.intersects_location(O, np.tile([0, 1.0, 0], (len(O), 1)), multiple_hits=True)
tw = np.full(len(O), np.inf)
for p, i in zip(loc, idx): tw[i] = min(tw[i], p[1])
ok = np.isfinite(tw); P = pts[ok]; T = tw[ok]
flat = T < -13.0
print('footprint pts', len(pts), 'hit', ok.sum(), 'flat', flat.sum(), 'wing front t range', T.min().round(2), T[flat].max().round(2))
best = None
for b in np.linspace(-0.05, 0.05, 101):
    for c in np.linspace(-0.01, 0.01, 81):
        a = np.min(T - 0.25 - b * P[:, 0] - c * P[:, 1])
        g = T - (a + b * P[:, 0] + c * P[:, 1])
        m = g[flat].mean()
        if best is None or m < best[0]: best = (m, a, b, c, g[flat].max(), g.min())
m, a, b, c, gmax, gmin = best
print(f"plane t' = {a:.4f} + {b:.5f} d' + {c:.6f} z : gap min {gmin:.3f}, flat-face gap mean {m:.3f} max {gmax:.3f}")
a0 = np.min(T - 0.25); g0 = T - a0
print(f"plain t' = {a0:.3f}: flat-face gap mean {g0[flat].mean():.3f} max {g0[flat].max():.3f}")
