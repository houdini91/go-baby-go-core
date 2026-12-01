# lane 11: carrier wall between its OUTER skin and its inner cavities in a box region (default: the jaw travel near x 151 at full
# press; x <= 154.8: beyond it the fp cavity faces see out through the button gaps and read as skin). Outer skin = carrier triangles whose normal ray sees open space (misses carrier/button/sleeve/arm/shaft/wing); inner =
# the other carrier triangles. Wall = min distance from skin samples to inner triangles (+ the button moved to full press).
# usage: python l11/wall_skin.py <stl dir> [x0 x1 y0 y1 z0 z1 (world mm)]
import sys, numpy as np, trimesh
S = sys.argv[1] + '/'; box = [float(v) for v in sys.argv[2:8]] if len(sys.argv) > 7 else [146, 154.8, 62, 76, 232, 255]
def L(n): m = trimesh.load(S + n, force='mesh'); m.apply_scale(1000.); return m
car = L('GBG-SP-AR-L-L-LO-r5c carrier.stl')
oth = [L(n) for n in ['GBG-SP-BT-r5c button.stl', 'GBG-SP-TS-r5c tell sleeve (orange).stl', 'GBG-SP-RA-r5c release arm.stl', 'GBG-SP-RD-r5c release shaft.stl', 'left_wing.stl']]
c = car.triangles_center
inb = np.all((c >= [box[0], box[2], box[4]]) & (c <= [box[1], box[3], box[5]]), axis=1)
near = np.where(np.all((c >= np.array([box[0], box[2], box[4]]) - 4) & (c <= np.array([box[1], box[3], box[5]]) + 4), axis=1))[0]
allm = trimesh.util.concatenate([car] + oth)
hit = allm.ray.intersects_any(c[near] + car.face_normals[near] * 0.01, car.face_normals[near])
outer = near[~hit]; inner = near[hit]
sk_in_box = outer[inb[outer]]
print('carrier tris in box', inb.sum(), 'outer skin in box', len(sk_in_box), 'inner near', len(inner))
pts = []
for f in sk_in_box:
    t = car.triangles[f]; w = np.random.dirichlet([1, 1, 1], 20); pts.append(w @ t)
P = np.vstack(pts)
inm = car.submesh([inner], append=True)
_, d, _ = trimesh.proximity.closest_point(inm, P)
bt = oth[0].copy(); bt.apply_translation([-3.5, 0, 0])
_, db, _ = trimesh.proximity.closest_point(bt, P)
i = np.argmin(d); print('min wall skin -> carrier cavity %.2f at' % d[i], P[i].round(2))
i = np.argmin(db); print('min skin -> button at full press %.2f at' % db[i], P[i].round(2))
