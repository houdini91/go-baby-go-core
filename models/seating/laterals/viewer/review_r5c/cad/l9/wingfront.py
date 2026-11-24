# sample the left wing's front face (smallest t' hit along +t') over the collar ring footprint
import numpy as np, sys
from sframe import *
w = loadS('left_wing.stl')
print('wing S bbox', np.round(w.bounds, 1))
ri = trimesh.ray.ray_triangle.RayMeshIntersector(w)
ds = np.arange(-3.0, 26.1, 1.5); zs = np.arange(200.0, 312.1, 4.0)
O = np.array([[d, -60.0, z] for z in zs for d in ds]); D = np.tile([0, 1.0, 0], (len(O), 1))
loc, idx, _ = ri.intersects_location(O, D, multiple_hits=True)
first = np.full(len(O), np.nan)
for p, i in zip(loc, idx):
    if np.isnan(first[i]) or p[1] < first[i]: first[i] = p[1]
T = first.reshape(len(zs), len(ds))
print('d\' cols:', ' '.join(f'{d:6.1f}' for d in ds))
for z, row in zip(zs, T): print(f'z {z:5.1f}', ' '.join('   ---' if np.isnan(v) else f'{v:6.1f}' for v in row))
