# lane 14: S-frame sections of a carrier near the collar nose (t' fixed): d' extents per z band.
import sys, os, numpy as np, trimesh
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'l9')); import sframe
m = trimesh.load(sys.argv[1], force='mesh'); m.apply_scale(1000.0)
mS = trimesh.Trimesh(sframe.toS(m.vertices), m.faces, process=False)
for t in [float(x) for x in sys.argv[2].split(',')]:
    sec = mS.section(plane_origin=[0, t, 0], plane_normal=[0, 1, 0])
    if sec is None: print(t, 'none'); continue
    P = np.vstack([e for e in sec.discrete])
    print(f"t' {t}: d' {P[:,0].min():.2f}..{P[:,0].max():.2f}  z {P[:,2].min():.2f}..{P[:,2].max():.2f}")
    for z0 in np.arange(np.floor(P[:,2].min()), P[:,2].max(), 4):
        s = P[(P[:,2] >= z0) & (P[:,2] < z0 + 4)]
        if len(s): print(f"   z {z0:.0f}-{z0+4:.0f}: d' {s[:,0].min():6.2f}..{s[:,0].max():6.2f}")
