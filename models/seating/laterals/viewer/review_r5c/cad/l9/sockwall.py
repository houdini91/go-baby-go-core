# socket wall d' (inner / outer) by rays from the socket centre line, left wing, S frame
import numpy as np
from sframe import *
w = loadS('left_wing.stl'); R = trimesh.ray.ray_triangle.RayMeshIntersector(w)
ts = [-1.0, 1.0, 3.0, 5.0, 7.0, 8.5]; zs = list(range(212, 300, 4))
for sgn, nm in ((-1, 'inner (plug side 2.5)'), (1, 'outer (plug side 19.5)')):
    print(nm, "t' cols", ts)
    for z in zs:
        row = []
        for t in ts:
            loc, idx, _ = R.intersects_location([[11.0, t, z]], [[sgn, 0, 0]])
            row.append(min((abs(p[0] - 11.0) for p in loc), default=np.nan))
        print(f' z {z}', ' '.join(f'{11 + sgn * v:6.2f}' for v in row))
