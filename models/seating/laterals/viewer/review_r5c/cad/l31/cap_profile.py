# lane 31: the button cap's top height d' vs t' at a few z (crease band = where the top dips below the facet d' 19.5), LEFT button.
import sys, os, glob, numpy as np, trimesh
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'l9')); import sframe
D = sys.argv[1]
for f in glob.glob(os.path.join(D, 'GBG-SP-BT-r5c button*.stl')):
    m = trimesh.load(f, force='mesh'); m.apply_scale(1000.0)
    if m.vertices[:, 0].mean() < 0: continue
    S = sframe.toS(m.vertices); mS = trimesh.Trimesh(S, m.faces, process=False)
    for z in (231.0, 233.0, 244.0, 255.0, 257.0):
        row = []
        for t in np.arange(-29.0, -11.9, 1.0):
            o = np.array([[40.0, t, z]]); hit, _, _ = mS.ray.intersects_location(o, np.array([[-1.0, 0, 0]]))
            row.append(f"{hit[:, 0].max():5.2f}" if len(hit) else '  -  ')
        print(f"z {z}: " + ' '.join(row))
    print('t:     ' + ' '.join(f"{t:5.0f}" for t in np.arange(-29.0, -11.9, 1.0)))
