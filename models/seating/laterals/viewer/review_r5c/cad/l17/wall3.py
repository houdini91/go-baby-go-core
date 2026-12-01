# lane 17: the reviewer's wall3.py (mech review finding 6): parent-side socket wall thickness along +d' from the socket (d' 11 ray), S frame
import sys, numpy as np, trimesh; sys.path.insert(0, 'l9'); import sframe
m = trimesh.load((sys.argv[1] if len(sys.argv) > 1 else 'stl') + '/left_wing.stl', force='mesh'); m.apply_scale(1000.0)
w = trimesh.Trimesh(sframe.toS(m.vertices), m.faces, process=False)
ts = np.arange(-12, 10.1, 2.0); print("     " + "".join(f"{t:6.0f}" for t in ts))
for z in np.arange(286, 302.1, 1.0):
    row = []
    for t in ts:
        best = None
        for zz in [z]:
            o = np.array([[11.0, t, zz]]); loc, ri, _ = w.ray.intersects_location(o, np.array([[1, 0, 0.]]), multiple_hits=True)
            d = sorted(np.dot(loc - o[0], [1, 0, 0]))
            if len(d) >= 2: best = d[1] - d[0]
        # also nearest-surface thickness from the inner wall point: distance from wall point to the outer surface (normal-ish)
        row.append(f"{best:6.2f}" if best else "     -")
    print(f"{z:4.0f} " + "".join(row))
# true min distance: sample points on the socket wall at +d' and query nearest distance to other faces is hard; use proximity of outer hit points
