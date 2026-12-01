# lane 17 P2 option study (local, on an export): carrier surface points facing the wing (normal t' > 0.3) whose gap to the wing
# (or arm rest) passes from >= 5 to < 5 during the connect motion; per phase (push+rotate from (-15,12) to (-9,0); pure rotation
# -9 -> 0) and their seated gap / z / d'. Then: which of them a rear trim at t' = TF - G removes (points with t' > TF - G outside
# the mouth projection), for G 5.5 / 12 / 25, and how many points would sit in the 5-12 band during motion.
import sys, os, math, numpy as np, trimesh
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'l9')); import sframe
D = sys.argv[1]; CAR = sys.argv[2] if len(sys.argv) > 2 else 'GBG-SP-AR-L-L-LO-r5c carrier.stl'
def L(n):
    m = trimesh.load(os.path.join(D, n), force='mesh'); m.apply_scale(1000.); return trimesh.Trimesh(sframe.toS(m.vertices), m.faces, process=False)
w = L('left_wing.stl'); ar = L('left_arm_rest.stl'); c = L(CAR)
chair = trimesh.util.concatenate([w, ar])
TF = -14.27; PIV = (-15.27, 304.0)
def T(phi, sh):
    c_, s_ = math.cos(math.radians(phi)), math.sin(math.radians(phi))
    return np.array([[1, 0, 0, 0], [0, c_, -s_, PIV[0] - PIV[0] * c_ + PIV[1] * s_ - sh * c_], [0, s_, c_, PIV[1] - PIV[0] * s_ - PIV[1] * c_ - sh * s_], [0, 0, 0, 1]], float)
PR = [(-15.0 + 6.0 * k / 12, 12.0 * (1 - k / 12)) for k in range(0, 13)]          # push + rotate (k 0 = end of the straight push)
RO = [(-9.0 * (1 - k / 18), 0.0) for k in range(1, 19)]                          # pure rotation
pq = trimesh.proximity.ProximityQuery(chair)
UD = lambda q: np.concatenate([pq.on_surface(q[i:i + 4000])[1] for i in range(0, len(q), 4000)])
pts, fi = trimesh.sample.sample_surface_even(c, 60000); a_pt = c.area / len(pts); nr = c.face_normals[fi]
# outside the socket (t' < TF + 0.5), facing back (+t'), within 30 of the chair seated
g0 = UD(pts)
sel = (pts[:, 1] < TF + 0.5) & (nr[:, 1] > 0.3) & (g0 < 30)
P = pts[sel]; print(f"{CAR}: {sel.sum()} back-facing points within 30 of the chair seated (~{sel.sum() * a_pt:.0f} mm2)")
G = np.array([UD(P @ T(ph, sh)[:3, :3].T + T(ph, sh)[:3, 3]) for ph, sh in PR + RO]); n1 = len(PR)
seat = G[-1]
def thru(Gs, lo=5.0):
    ever = np.maximum.accumulate(Gs, axis=0) >= lo; return (ever[:-1] & (Gs[1:] < lo)).any(axis=0)
c_all = thru(G); c_rot = thru(G[n1 - 1:])
band = ((G >= 5) & (G < 12)).any(axis=0) & (np.max(G, axis=0) >= 12) & (seat < 12)
inmouth = (np.abs(P[:, 0] - 11.0) < 8.85) & (P[:, 2] > 210) & (P[:, 2] < 300)
print(f" closing through 5: whole turn {c_all.sum() * a_pt:.0f} mm2, pure rotation only {c_rot.sum() * a_pt:.0f} mm2")
print(f" closing through 12 -> <12 (5-12 band entered from > 12): {band.sum() * a_pt:.0f} mm2")
for lab, m in (('closing5 (turn)', c_all), ('closing5 (rotation)', c_rot)):
    if m.any():
        q = P[m]; print(f"  {lab}: z {q[:, 2].min():.0f}..{q[:, 2].max():.0f}, d' {q[:, 0].min():.1f}..{q[:, 0].max():.1f}, t' {q[:, 1].min():.1f}..{q[:, 1].max():.1f}, seated gap max {seat[m].max():.2f}; in the mouth projection {(m & inmouth).sum() * a_pt:.0f} mm2")
        for z0 in range(170, 310, 20):
            s = m & (P[:, 2] >= z0) & (P[:, 2] < z0 + 20)
            if s.any(): print(f"     z {z0}-{z0 + 20}: {s.sum() * a_pt:5.0f} mm2, seated gap {seat[s].min():.2f}..{seat[s].max():.2f}, t' {P[s, 1].min():.1f}..{P[s, 1].max():.1f}")
for Gt in (5.5, 12.0, 25.0):
    keep = ~((P[:, 1] > TF - Gt) & ~inmouth)
    print(f" rear trim at TF - {Gt}: closing5 left {(c_all & keep).sum() * a_pt:.0f} mm2 (rotation only {(c_rot & keep).sum() * a_pt:.0f}), 5-12 band left {(band & keep).sum() * a_pt:.0f} mm2")
