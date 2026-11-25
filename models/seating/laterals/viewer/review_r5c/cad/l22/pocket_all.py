# lane 22: D1T bolt pocket, skin in EVERY direction + the local bulge growth it needs (owner 2026-11-25: up to ~16 locally, parent
# side only, faired, D3b 0). Wing = cad/stl/left_wing.stl (8cb5 export = 9f8f geometry), S frame (l9/sframe), left side.
# Pocket box (D mode, bolt square to the wall): d' WALL 19.85 .. tip 19.85 + e + 0.35; t' T_F .. T_F + 11.5; z band +- 0.25.
# Skin per face = distance along the face's outward normal to the first wing surface (ray cast), on a grid over the face:
#   tip (+d') -> the outer (parent) face: the ONLY face the bulge growth helps;  top (+z) / bottom (-z) / front (-t') / rear (+t').
# Plus a closest-point check from the 5 faces (all directions, incl. diagonals) to wing triangles NOT on the socket's own wall
# (triangle centroid d' > 20.3, i.e. excludes the socket cavity surfaces the pocket opens onto).
# Growth needed G = max(0, 2.5 + 0.1 margin - raw tip skin), outer face pushed along +d'. World |x| of the grown face via QS.
# usage: <py> l22/pocket_all.py   (py = ~/go-baby-go-core/models/seating/laterals/viewer/.venv/bin/python)
import sys, os, numpy as np, trimesh
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'l9')); import sframe
w = sframe.loadS('left_wing.stl')
WALL = 19.85; BULGE0 = 13.5; SKIN = 2.5; MARG = 0.1
cen = w.triangles_center; far = w.submesh([np.where(cen[:, 0] > 20.3)[0]], append=True)
pq = trimesh.proximity.ProximityQuery(far)
def first_hit(o, d):
    loc, ir, _ = w.ray.intersects_location([o], [d])
    if len(loc) == 0: return 99.0
    return float(np.min((loc - o) @ d))
def outer(t, z):   # outer (parent) face d' along +d' from the socket cavity (2nd hit from d' 11)
    loc, _, _ = w.ray.intersects_location([[11.0, t, z]], [[1, 0, 0]])
    h = sorted(x for x in loc[:, 0] if x > 11); return h[1] if len(h) > 1 else 99
def run(tag, e, z0, z1, tf):
    tip = WALL + e + 0.35; za, zb = z0 - 0.25, z1 + 0.25; ta, tb = tf, tf + 11.5
    res = {}
    T = np.linspace(ta, tb, 13); Z = np.linspace(za, zb, 13); D = np.linspace(WALL + 0.3, tip, 7)
    sk = [(outer(t, z) - tip, t, z) for t in T for z in Z]; res['tip(+d) raw'] = min(sk)
    res['top(+z)'] = min((first_hit(np.array([d, t, zb]), np.array([0, 0, 1.])), d, t) for d in D for t in T)
    res['bottom(-z)'] = min((first_hit(np.array([d, t, za]), np.array([0, 0, -1.])), d, t) for d in D for t in T)
    res['front(-t)'] = min((first_hit(np.array([d, ta, z]), np.array([0, -1., 0])), d, z) for d in D for z in Z)
    res['rear(+t)'] = min((first_hit(np.array([d, tb, z]), np.array([0, 1., 0])), d, z) for d in D for z in Z)
    pts = [[d, t, za] for d in D for t in T] + [[d, t, zb] for d in D for t in T] + [[d, ta, z] for d in D for z in Z] + \
          [[d, tb, z] for d in D for z in Z] + [[tip, t, z] for t in T for z in Z]
    pts = np.array(pts); _, dist, _ = pq.on_surface(pts); i = int(np.argmin(dist))
    res['closest any dir (raw)'] = (float(dist[i]), *pts[i])
    G = max(0.0, SKIN + MARG - res['tip(+d) raw'][0])
    # world |x| of the grown outer face over the pocket (+ the fade is lower than the peak, so the peak bounds it)
    xs = [sframe.QS(outer(t, z) + G, t, z)[0] for t in T for z in Z]
    x0 = [sframe.QS(outer(t, z), t, z)[0] for t in T for z in Z]
    print(f"{tag}: e {e} z {z0}-{z1} t' {ta:.1f}..{tb:.1f}, tip d' {tip:.2f}, flat {(e - 3) * (z1 - z0 - 3):.1f} mm2")
    for k, v in res.items(): print(f"   {k:22s} {v[0]:6.2f}  at {tuple(round(float(a), 1) for a in v[1:])}")
    print(f"   -> growth over the pocket G {G:.2f} (bulge {BULGE0} -> {BULGE0 + G:.2f}); non-tip faces >= 2.5: "
          f"{all(res[k][0] >= SKIN for k in ('top(+z)', 'bottom(-z)', 'front(-t)', 'rear(+t)'))}; "
          f"world x of the outer face over the pocket {min(x0):.1f}..{max(x0):.1f} -> grown max {max(xs):.2f} (<= 165: {max(xs) <= 165})", flush=True)
    return G
for tag, e, z0, z1, tf in (('D1T e7 (96)', 7.0, 230.5, 257.5, -2.2), ('E8 8x27 (120)', 8.0, 230.5, 257.5, -2.2),
                           ('E7.5H30 7.5x30 (121.5)', 7.5, 229.0, 259.0, -2.2),
                           ('E8 tf -1.5', 8.0, 230.5, 257.5, -1.5), ('E8 tf -1.0', 8.0, 230.5, 257.5, -1.0), ('E8 tf -3.0', 8.0, 230.5, 257.5, -3.0)):
    run(tag, e, z0, z1, tf)
