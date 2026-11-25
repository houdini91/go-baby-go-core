# lane 20: the wing's front (first hit along +t' from t' -60) vs d' at several z (S frame, left wing): where the neck trim must sit.
import sys, os, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'l9')); import sframe
w = sframe.loadS('left_wing.stl')
for z in (205, 232, 244, 256, 290, 305):
    row = []
    for d in (-6, -2, 0, 2, 2.5, 19.5, 20, 22, 24, 26):
        loc, _, _ = w.ray.intersects_location([[d, -60, z]], [[0, 1, 0]])
        row.append(f"{d}:{loc[:,1].min():.2f}" if len(loc) else f"{d}:-")
    print(f"z {z}: " + "  ".join(row))
