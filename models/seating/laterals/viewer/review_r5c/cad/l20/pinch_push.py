# lane 20 (Concept A): STRAIGHT-PUSH pinch on a carrier export: carrier surface points facing back (+t' normal > 0.3), outside the
# socket, gap to the chair (wing + arm rest, nearest distance) along a pure push along +t' from sh = 60 to 0. A point "closes
# through 5" when its gap was >= 5 and ends < 5. Reported per region, + what a neck (every carrier point outside the mouth projection
# kept at t' <= TF - G) would leave, and where the remaining points are (arm vs collar).
# usage: <py> l20/pinch_push.py <stl dir> [carrier stl name] [neck G]
import sys, os, numpy as np, trimesh
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'l9')); import sframe
D = sys.argv[1]; CAR = sys.argv[2] if len(sys.argv) > 2 else 'GBG-SP-AR-L-L-LO-r5c carrier.stl'; G = float(sys.argv[3]) if len(sys.argv) > 3 else 5.5
def L(n, d=D):
    m = trimesh.load(os.path.join(d, n), force='mesh'); m.apply_scale(1000.); return trimesh.Trimesh(sframe.toS(m.vertices), m.faces, process=False)
SD = sframe.STL if os.path.exists(os.path.join(sframe.STL, 'left_wing.stl')) else D
w = L('left_wing.stl', D if os.path.exists(os.path.join(D, 'left_wing.stl')) else SD); ar = L('left_arm_rest.stl', D if os.path.exists(os.path.join(D, 'left_arm_rest.stl')) else SD)
c = L(CAR)
TF = -14.27
pq = trimesh.proximity.ProximityQuery(trimesh.util.concatenate([w, ar]))
UD = lambda q: np.concatenate([pq.on_surface(q[i:i + 5000])[1] for i in range(0, len(q), 5000)])
pts, fi = trimesh.sample.sample_surface_even(c, 50000); a_pt = c.area / len(pts); nr = c.face_normals[fi]
g0 = UD(pts); sel = (pts[:, 1] < TF + 0.5) & (nr[:, 1] > 0.3) & (g0 < 30); P = pts[sel]
SH = [60, 40, 30, 20, 15, 12, 10, 8, 6, 5, 4, 3, 2, 1, 0.5, 0]
Gs = np.array([UD(P - np.array([0, s, 0])) for s in SH]); seat = Gs[-1]
thru = (np.maximum.accumulate(Gs, axis=0)[:-1] >= 5) & (Gs[1:] < 5); thru = thru.any(axis=0)
inm = (np.abs(P[:, 0] - 11.0) < 8.85) & (P[:, 2] > 210) & (P[:, 2] < 300)
print(f"{CAR}: {sel.sum()} back-facing pts within 30 (~{sel.sum()*a_pt:.0f} mm2); straight push: closing through 5 {thru.sum()*a_pt:.0f} mm2 (in the mouth projection {(thru & inm).sum()*a_pt:.0f})")
m = thru & ~inm
if m.any():
    q = P[m]; print(f"  outside the mouth: z {q[:,2].min():.0f}..{q[:,2].max():.0f} d' {q[:,0].min():.1f}..{q[:,0].max():.1f} t' {q[:,1].min():.1f}..{q[:,1].max():.1f} seated gap {seat[m].min():.2f}..{seat[m].max():.2f}")
keep = ~((P[:, 1] > TF - G) & ~inm)
left = thru & keep & ~inm
print(f"  neck G {G}: closing5 left outside the mouth {left.sum()*a_pt:.0f} mm2" + (f" at z {P[left,2].min():.0f}..{P[left,2].max():.0f} d' {P[left,0].min():.1f}..{P[left,0].max():.1f} t' {P[left,1].min():.1f}..{P[left,1].max():.1f} (seated gap {seat[left].min():.2f}..{seat[left].max():.2f})" if left.any() else ""))
band = keep & ~inm & (seat < 12) & (seat >= 5)
print(f"  neck G {G}: seated 5-12 band outside the mouth {band.sum()*a_pt:.0f} mm2; min seated gap outside the mouth {seat[keep & ~inm].min():.2f}")
