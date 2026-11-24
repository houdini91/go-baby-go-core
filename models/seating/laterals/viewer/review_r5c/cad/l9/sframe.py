# S-frame helpers mirroring gbg_sidepad_r5c.fs (Q, toS, shearS) for local checks on the exported STLs (metres -> mm).
import numpy as np, trimesh, os
P0 = np.array([131.3, 80.7]); AXH = np.array([0.79577626, 0.60559074]); TH = np.array([-0.6083053, 0.79370313])
D_SHIFT = 2.0; Z0 = 227.8; SHEAR = np.array([0.8 / 32.9, 2.7 / 32.9]); ZREF = 244.25; LD = 0.0565; LT = 0.069; ZC = 227.0
STL = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'stl')
def toS(p):
    p = np.atleast_2d(p); bx, by = P0 + D_SHIFT * AXH + (ZREF - Z0) * SHEAR
    rx, ry = p[:, 0] - bx, p[:, 1] - by; det = AXH[0] * TH[1] - TH[0] * AXH[1]
    d = (rx * TH[1] - TH[0] * ry) / det; t = (AXH[0] * ry - rx * AXH[1]) / det
    return np.c_[d - LD * (p[:, 2] - ZC), t - LT * (p[:, 2] - ZC), p[:, 2]]
def QS(d, t, z):
    d = d + LD * (z - ZC); t = t + LT * (z - ZC); dd = d + D_SHIFT
    xy = P0 + dd * AXH + t * TH + (ZREF - Z0) * SHEAR
    return np.array([xy[0], xy[1], z])
def load(name):
    m = trimesh.load(os.path.join(STL, name), force='mesh'); m.apply_scale(1000.0); return m
def loadS(name, mirror=False):
    m = load(name)
    if mirror: m.apply_transform(np.diag([-1, 1, 1, 1])); m.invert()
    v = toS(m.vertices); return trimesh.Trimesh(v, m.faces, process=False)
