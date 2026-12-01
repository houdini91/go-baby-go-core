# lane 33: where does the wing's mouth lip start to overhang the cap plate's path? +d' rays from the facet (d' 19.5) over the button's
# z range; prints, per t', the nearest wing hit above (within 15) and how many z rows see one. usage: <py> l33/lip_start.py <stl dir>
import sys, os, numpy as np, trimesh
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'l9')); import sframe
D = sys.argv[1]
w = trimesh.load(os.path.join(D, 'left_wing.stl'), force='mesh'); w.apply_scale(1000.)
dv = sframe.QS(1, 0, 244) - sframe.QS(0, 0, 244); dv /= np.linalg.norm(dv)
for t in np.arange(-15.5, -11.9, 0.1):
    zs = np.arange(230.5, 257.6, 0.5); O = np.array([sframe.QS(10.6, t, z) for z in zs])
    loc, ri, _ = w.ray.intersects_location(O, np.tile(dv, (len(O), 1)), multiple_hits=False)
    dd = np.full(len(O), np.inf); dd[ri] = np.linalg.norm(loc - O[ri], axis=1) + 10.6
    k = dd < 19.5 + 15
    print(f"t' {t:6.2f}: rows with wing above {k.sum():3d}/{len(O)}  lowest wing d' {dd[k].min() if k.any() else float('nan'):6.2f}")
