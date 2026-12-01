# lane 15 D2: pinch points (left side, S frame, the mv 94c2 export).
# (1) Mouth during the connect motion (FS poses: straight push at -15 deg, push + rotate to -9, then the pure 9 deg rotation):
#     points on the carrier's collar back (carrier surface within 12 mm of the wing when seated, t' < T_FRONT + 2) -> distance to
#     the wing per pose. A finger (>= 5 mm) can enter a gap >= 5; a pinch = a gap that closes from >= 5 to < 5 during the motion.
#     Reported per pose: the largest gap among the points whose gap < 25 (the 'mouth ring' near the wing), and the area of the
#     collar back with gap in [5, 25) -> where a finger could be when the motion starts closing it.
# (2) Button: the gap between the button cap and the collar bore over the press stroke (button moved along its axis).
# (3) Release shaft + arm: line of sight from outside. 160 directions per sample point; a point is EXPOSED if a ray from it
#     escapes the assembled kit + wing (carrier, button, tell sleeve, rear key plug, catch, wing, depth piece) in some direction.
# usage: <venv>/python l15/d2_pinch.py <stl dir>
import sys, os, math, numpy as np, trimesh
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'l9')); import sframe
D = sys.argv[1]
def L(n):
    m = trimesh.load(os.path.join(D, n), force='mesh'); m.apply_scale(1000.); return trimesh.Trimesh(sframe.toS(m.vertices), m.faces, process=False)
w = L('left_wing.stl'); c = L('GBG-SP-AR-L-L-LO-r5c carrier.stl')
TF = -14.27; PIV = (-15.27, 304.0)
def T(phi, sh):
    c_, s_ = math.cos(math.radians(phi)), math.sin(math.radians(phi))
    return np.array([[1, 0, 0, 0], [0, c_, -s_, PIV[0] - PIV[0] * c_ + PIV[1] * s_ - sh * c_], [0, s_, c_, PIV[1] - PIV[0] * s_ - PIV[1] * c_ - sh * s_], [0, 0, 0, 1]], float)
POSES = [(-15.0, sh) for sh in (30.0, 24.0, 20.0, 16.0, 14.0, 12.0)] + [(-15.0 + 6.0 * k / 6, 12.0 * (1 - k / 6)) for k in range(1, 7)] + [(-9.0 * (1 - k / 9), 0.0) for k in range(1, 10)]
pq0 = trimesh.proximity.ProximityQuery(w)
class _PQ:
    def __init__(s, q): s.q = q
    def signed_distance(s, x): return np.concatenate([s.q.signed_distance(x[i:i + 3000]) for i in range(0, len(x), 3000)]) if len(x) else np.zeros(0)
pq = _PQ(pq0)
pts, fi = trimesh.sample.sample_surface_even(c, 40000); a_pt = c.area / len(pts)
UD = lambda q: np.concatenate([pq0.on_surface(q[i:i + 3000])[1] for i in range(0, len(q), 3000)])   # unsigned distance (the STLs are not all watertight)
d0 = UD(pts)
# the collar BACK: carrier faces in front of the wing face (t' < TF + 0.5) that face the wing (normal t' > 0.5), within 12 mm of it seated
sel = (pts[:, 1] < TF + 0.5) & (pts[:, 1] > TF - 15) & (c.face_normals[fi][:, 1] > 0.5) & (d0 < 12.0)
P = pts[sel]; print(f"(1) collar back sample: {sel.sum()} points (~{sel.sum() * a_pt:.0f} mm2) within 12 mm of the wing when seated")
print("pose (phi, sh) | gap min / p50 / max (of points < 25) | area with gap 5..25 (finger room) | area < 5")
rows = []
for phi, sh in POSES:
    M = T(phi, sh); q = P @ M[:3, :3].T + M[:3, 3]
    g = UD(q); near = g < 25
    rows.append((phi, sh, g))
    gn = g[near] if near.any() else np.array([np.nan])
    print(f"  {phi:6.2f} {sh:5.1f} | {np.nanmin(gn):6.2f} / {np.nanmedian(gn):6.2f} / {np.nanmax(gn):6.2f} | {((g >= 5) & near).sum() * a_pt:7.1f} mm2 | {(g < 5).sum() * a_pt:7.1f} mm2")
g_start = rows[0][2]; g_end = rows[-1][2]
closing = (g_start >= 5) & (g_end < 5)
print(f"points whose gap closes from >= 5 (at the first pose) to < 5 (seated): {closing.sum()} (~{closing.sum() * a_pt:.0f} mm2)")
# where along the motion does each closing point pass 5 mm?
if closing.any():
    passes = []
    for i in np.where(closing)[0]:
        for phi, sh, g in rows:
            if g[i] < 5: passes.append((phi, sh)); break
    from collections import Counter
    print("  the gap passes 5 mm at:", Counter(passes).most_common(8))
sys.exit(0) if os.environ.get('ONLY1') else None
# (2) button: gap cap <-> collar over the stroke
bt = L('GBG-SP-BT-r5c button.stl'); pqc = _PQ(trimesh.proximity.ProximityQuery(c))
bp, _ = trimesh.sample.sample_surface_even(bt, 6000)
# button axis: the button's press direction = from its crown toward the carrier = the principal axis of its points nearest the x-max (S d' max)
ax = np.array([-1.0, 0, 0])                                  # S d' toward the child side (the button presses inward, -d')
for s in (0.0, 1.0, 2.0, 3.0, 4.0):
    q = bp + ax * s; g = -pqc.signed_distance(q); rim = (g > -0.3) & (g < 3)
    print(f"(2) button pressed {s:.1f} mm: cap-to-collar gap over its rim: min {g[rim].min() if rim.any() else float('nan'):.2f}, max {g[rim].max() if rim.any() else float('nan'):.2f} (points {rim.sum()})")
# (3) line of sight
occ = trimesh.util.concatenate([c, bt, L('GBG-SP-TS-r5c tell sleeve (orange).stl'), L('GBG-SP-RK-r5c rear key plug.stl'), L('GBG-SP-CT-r5c catch.stl'), w, L('GBG-SP-DP-D1-T0-r5c depth piece.stl')])
rng = np.random.default_rng(1); dirs = rng.normal(size=(160, 3)); dirs /= np.linalg.norm(dirs, axis=1)[:, None]
for nm in ('GBG-SP-RD-r5c release shaft.stl', 'GBG-SP-RA-r5c release arm.stl'):
    m = L(nm); sp, sf = trimesh.sample.sample_surface_even(m, 300); sp = sp + m.face_normals[sf] * 0.05
    exposed = 0
    for p in sp:
        o = np.tile(p, (len(dirs), 1)); hit = occ.ray.intersects_any(o, dirs)
        if not hit.all(): exposed += 1
    print(f"(3) {nm}: {len(sp)} surface points, EXPOSED (a ray escapes) {exposed}")
