# lane 15, lead decision 2: the HI carriers' collar nose (1.7 fuller toward the child side) must not reach the child-side zone.
# Per carrier (cad/stl/carriers, both sides; right side mirrored into the left S frame): the collar/nose in front of the wing
# (t' < T_FRONT) -> its min d' (child side = -d') per z band, vs the wing's inner (child-side) face d' at the leading edge (the
# min d' of the wing over t' -14.3..-4 in the same z band), and the carrier's |x| max. The child-side zone = d' below the wing's
# inner face; margin = carrier min d' - wing inner d' (> 0: the nose stays outboard of the wing's child-side face).
# usage: <venv>/python l15/hi_nose.py
import os, sys, glob, numpy as np, trimesh
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'l9')); import sframe
C = os.path.join(H, '..', 'stl', 'carriers'); R = os.path.join(H, '..', 'stl'); TF = -14.27
def L(p, mirror=False):
    m = trimesh.load(p, force='mesh'); m.apply_scale(1000.)
    if mirror: m.apply_transform(np.diag([-1, 1, 1, 1]))
    return m
w = L(os.path.join(R, 'left_wing.stl')); ws = sframe.toS(w.vertices)
print("carrier | |x| max | z band: nose min d' / wing inner d' / margin")
for f in sorted(glob.glob(os.path.join(C, 'GBG-SP-AR-*carrier.stl'))):
    nm = os.path.basename(f).split(' ')[0].replace('GBG-SP-', ''); right = '-R-' in nm
    m = L(f); xmax = np.abs(m.vertices[:, 0]).max()
    if right: m = L(f, True)
    s = sframe.toS(m.vertices); out = []
    for z0 in range(215, 270, 10):
        k = (s[:, 1] < TF) & (s[:, 2] >= z0) & (s[:, 2] < z0 + 10)
        kw = (ws[:, 1] > TF - 0.5) & (ws[:, 1] < -4) & (ws[:, 2] >= z0) & (ws[:, 2] < z0 + 10)
        if k.any() and kw.any(): out.append(f"z{z0}: {s[k, 0].min():6.2f} / {ws[kw, 0].min():6.2f} / {s[k, 0].min() - ws[kw, 0].min():+6.2f}")
    print(f"{nm:14s} | {xmax:6.2f} | " + "  ".join(out))
