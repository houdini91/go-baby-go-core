# lane 20: how far back (t') the carrier reaches outside the plug (mouth projection grown 0.5) and outside the collar outline
# (stadium d' 2.5-4.5..19.5+4.5, z 205.5..304.5): the arm; and the collar's rear t'. usage: <py> l20/armt.py <carriers dir>
import sys, os, glob, numpy as np, trimesh
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'l9')); import sframe
for f in sorted(glob.glob(os.path.join(sys.argv[1], 'GBG-SP-AR-*carrier.stl'))):
    m = trimesh.load(f, force='mesh'); m.apply_scale(1000.); v = sframe.toS(m.vertices)
    if v[:, 0].mean() < -50: continue
    p, _ = trimesh.sample.sample_surface_even(trimesh.Trimesh(v, m.faces, process=False), 80000)
    inm = (np.abs(p[:, 0] - 11.0) < 9.0) & (p[:, 2] > 209.5) & (p[:, 2] < 300.5)
    dd = np.maximum(np.abs(p[:, 0] - 11.0) - 8.5, 0); zz = np.maximum(np.abs(p[:, 2] - 255) - 45, 0)
    incol = np.hypot(dd, zz) <= 4.6
    arm = ~inm & ~incol
    col = ~inm & incol
    print(os.path.basename(f), f"arm t' max {p[arm,1].max():.2f} (at d' {p[arm][np.argmax(p[arm,1]),0]:.1f} z {p[arm][np.argmax(p[arm,1]),2]:.1f}); collar rear t' max {p[col,1].max():.2f}")
