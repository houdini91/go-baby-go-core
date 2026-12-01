# lane 20: measure the socket's parent (+d') wall, the bulge outer face and its world x, on the cad/stl export (S frame, left side).
# usage: <venv>/python l20/measure.py [stl dir]
import sys, os, numpy as np, trimesh
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'l9')); import sframe
if len(sys.argv) > 1: sframe.STL = sys.argv[1]
w = sframe.loadS('left_wing.stl'); wq = sframe.load('left_wing.stl')
def hits(m, o, d):
    loc, _, _ = m.ray.intersects_location([o], [d]);
    return sorted(set(np.round(loc @ np.array(d, float), 2))) if len(loc) else []
print("ray along +d' from d' 0 (inside the socket): wall hits (socket wall, bulge outer face) and the outer face's world x")
for z in (222, 230, 236, 244, 250, 258, 266):
    row = []
    for t in (-14, -10, -6, -2, 0, 2, 4, 6, 8, 9.5):
        h = [x for x in hits(w, [11.0, t, z], [1, 0, 0]) if x > 11]
        if len(h) >= 2:
            X = sframe.QS(h[1], t, z)[0]; row.append(f"t{t:+5.1f}:{h[0]:5.2f}/{h[1]:5.2f} x{X:6.1f}")
        else: row.append(f"t{t:+5.1f}:{h}")
    print(f"z {z}: " + " | ".join(row))
print("socket floor / roof at d' 11 and back wall along t'")
for t in (-12, -4, 4, 9):
    print(" t", t, "z hits", [x for x in hits(w, [11, t, 150], [0, 0, 1]) if 190 < x < 320])
for z in (230, 244, 258):
    print(" z", z, "t hits at d' 11", [x for x in hits(w, [11, -60, z], [0, 1, 0]) if -40 < x < 60], " at d' 18", [x for x in hits(w, [18, -60, z], [0, 1, 0]) if -40 < x < 60])
