# lane 39: button cap skin = top surface -> the first cavity under it, rays along -d' (S frame), L side button, over (a) the spring
# end-coil grip (bore r 2.66 at t' -21, z 244) and (b) the snap-arm slots (the gap z zo+1.0..zo+1.8 between each arm and the cap
# body, zo = the stadium end at the arm). usage: cap_skin.py <stl dir> [gate] [low=t0,t1] [high=t0,t1]
# EXIT 1 = a zone under the gate; 2 = UNDETERMINED (no ray entered material in a zone).
import sys, numpy as np, trimesh
import os; sys.path.insert(0, os.path.join(os.environ.get('GBG_SKILLS', os.path.expanduser('~/.claude/skills')), 'gobabygo-onshape-cad/scripts/checks')); import sframe as S
d = sys.argv[1]; gate = float(sys.argv[2]) if len(sys.argv) > 2 else 1.2
args = dict(a.split('=') for a in sys.argv[3:])
f, m = S.left(d, 'GBG-SP-BT-r5c button')
p0 = np.array([150., 80., 244.]); A = np.array([(S.toS(p0 + e)[0] - S.toS(p0)[0]) for e in np.eye(3)]).T; b = S.toS(p0)[0] - A @ p0
W = lambda q: np.linalg.solve(A, np.asarray(q, float) - b)
dd = W([1, 0, 0]) - W([0, 0, 0]); dd /= np.linalg.norm(dd)
I = trimesh.ray.ray_triangle.RayMeshIntersector(m)
def skin(t, z):
    L, _, _ = I.intersects_location([W([40, t, z])], [-dd])
    ds = []
    for v in sorted(S.toS(L)[:, 0])[::-1] if len(L) else []:
        if not ds or ds[-1] - v > 0.03: ds.append(v)
    return (ds[0] - ds[1], ds[0], ds[1]) if len(ds) >= 2 else None
def stadz(t0, t1, k):
    w = max(abs(t0 + 21), abs(t1 + 21)); h = np.sqrt(36 - w * w); return 238 - h if k == 0 else 250 + h
zones = {'spring grip (t -21, z 244, r <= 2.6)': [(-21 + r * np.cos(a), 244 + r * np.sin(a)) for r in (0.3, 1.0, 1.8, 2.6) for a in np.linspace(0, 2 * np.pi, 16, endpoint=False)]}
for k, key, dflt in [(0, 'low', '-21.9,-18.9'), (1, 'high', '-21.0,-18.0')]:
    t0, t1 = map(float, args.get(key, dflt).split(',')); zo = stadz(t0, t1, k); sg = 1 if k == 0 else -1
    zs = np.linspace(zo + sg * 1.05, zo + sg * 1.75, 5)
    zones[f"{key} snap arm slot (t' {t0}..{t1}, z {min(zs):.1f}..{max(zs):.1f})"] = [(t, z) for t in np.linspace(t0, t1, 7) for z in zs]
bad = und = False
for name, pts in zones.items():
    got = [(t, z) + s for t, z in pts if (s := skin(t, z)) is not None]
    if not got: print(f"{name}: no ray entered the button: UNDETERMINED"); und = True; continue
    w = min(got, key=lambda r: r[2])
    print(f"{name}: min skin {w[2]:.2f} at t' {w[0]:.2f} z {w[1]:.2f} (top d' {w[3]:.2f} -> cavity {w[4]:.2f}); median {np.median([g[2] for g in got]):.2f}; {len(got)}/{len(pts)} rays")
    bad |= w[2] < gate
print('RESULT', 'FAIL' if bad else ('UNDETERMINED' if und else 'PASS'), f'(gate {gate})'); sys.exit(1 if bad else (2 if und else 0))
