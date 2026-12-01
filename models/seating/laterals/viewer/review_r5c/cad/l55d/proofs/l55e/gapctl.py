import numpy as np, json
from scipy.spatial import cKDTree
import build_e as B
from load import tmof
cap = tmof(B.cap_mesh(step=0.15)); ring = tmof(B.ring_solid())
pts = ring.sample(150000); pts = pts[np.linalg.norm(pts[:, 1:] - [B.YC, 244.0], axis=1) < 22]
CP = cap.sample(150000); T = cKDTree(CP)
def g(shift): return round(float(cKDTree(CP + shift).query(pts)[0].min()), 3)
a = np.radians(10); Dt = np.array([B.D[0] * np.cos(a) - B.D[1] * np.sin(a), B.D[0] * np.sin(a) + B.D[1] * np.cos(a), 0])
out = dict(real={u: g(-B.D * u) for u in (0, 1, 2, 4, 8.3)}, CTL_path_10deg_off_dprime={u: g(-Dt * u) for u in (0, 1, 2, 4, 8.3)})
print(out); json.dump(out, open('gapctl.json', 'w'))
