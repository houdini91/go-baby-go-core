# lane 16 P2: map of the collar-back points whose gap to the wing closes from >= 5 to < 5 during the connect (d2_pinch.py method),
# scatter in (d', z) and (t', z) with the seated gap as colour. usage: <venv>/python l16/pinch_map.py <stl dir> <out.png> [carrier stl]
import sys, os, math, numpy as np, trimesh, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'l9')); import sframe
D = sys.argv[1]
def L(n):
    m = trimesh.load(os.path.join(D, n) if not os.path.isabs(n) else n, force='mesh'); m.apply_scale(1000.); return trimesh.Trimesh(sframe.toS(m.vertices), m.faces, process=False)
w = L('left_wing.stl'); c = L(sys.argv[3] if len(sys.argv) > 3 else 'GBG-SP-AR-L-L-LO-r5c carrier.stl')
TF = -14.27; PIV = (-15.27, 304.0)
def T(phi, sh):
    c_, s_ = math.cos(math.radians(phi)), math.sin(math.radians(phi))
    return np.array([[1, 0, 0, 0], [0, c_, -s_, PIV[0] - PIV[0] * c_ + PIV[1] * s_ - sh * c_], [0, s_, c_, PIV[1] - PIV[0] * s_ - PIV[1] * c_ - sh * s_], [0, 0, 0, 1]], float)
POSES = [(-15.0, sh) for sh in (30.0, 24.0, 20.0, 16.0, 14.0, 12.0)] + [(-15.0 + 6.0 * k / 6, 12.0 * (1 - k / 6)) for k in range(1, 7)] + [(-9.0 * (1 - k / 18), 0.0) for k in range(1, 19)]
pq0 = trimesh.proximity.ProximityQuery(w)
UD = lambda q: np.concatenate([pq0.on_surface(q[i:i + 3000])[1] for i in range(0, len(q), 3000)])
pts, fi = trimesh.sample.sample_surface_even(c, 40000); a_pt = c.area / len(pts)
d0 = UD(pts)
sel = (pts[:, 1] < TF + 0.5) & (pts[:, 1] > TF - 15) & (c.face_normals[fi][:, 1] > 0.5) & (d0 < 12.0)
P = pts[sel]; print(f"collar back sample: {sel.sum()} points (~{sel.sum() * a_pt:.0f} mm2)")
G = []
for phi, sh in POSES:
    M = T(phi, sh); q = P @ M[:3, :3].T + M[:3, 3]; G.append(UD(q))
G = np.array(G)
closing = (G[0] >= 5) & (G[-1] < 5)
# a stricter, physically right test: does the gap at ANY pose pass from >= 5 to < 5 later (monotone or not)
everopen = np.maximum.accumulate(G, axis=0) >= 5; clos2 = (everopen[:-1] & (G[1:] < 5)).any(axis=0)
print(f"closing (first >= 5, seated < 5): {closing.sum()} pts ~{closing.sum() * a_pt:.0f} mm2; ever >= 5 then < 5: {clos2.sum()} ~{clos2.sum() * a_pt:.0f} mm2")
print(f"max over poses of the seated-near gap at the closing points: seated gap min {G[-1][clos2].min() if clos2.any() else float('nan'):.2f}")
fig, ax = plt.subplots(1, 2, figsize=(14, 8))
sc = ax[0].scatter(P[:, 0], P[:, 2], c=np.where(clos2, 1, 0), s=2, cmap='coolwarm'); ax[0].set_xlabel("d'"); ax[0].set_ylabel('z'); ax[0].set_aspect('equal'); ax[0].set_title('collar back points (red = closing through 5 mm)')
ax[1].scatter(P[:, 1], P[:, 2], c=np.where(clos2, 1, 0), s=2, cmap='coolwarm'); ax[1].set_xlabel("t'"); ax[1].set_aspect('equal')
plt.tight_layout(); plt.savefig(sys.argv[2], dpi=80)
np.save(sys.argv[2] + '.npy', np.c_[P, G.T, clos2])
