# lane 29: close-ups of the LEFT button patch for the looks request. Orthographic z-buffer (l28/render.py core), plus EDGE LINES
# where the surface normal breaks by > 20 deg between neighbour pixels (what Onshape draws as edges) and depth jumps (silhouettes).
# usage: <py> l29/render_close.py <stl dir> <out.png> <view: threeq|facet|parent|standing> [--press U] [--kitoff] [--margin M]
#   threeq   = l28 'standing_parent_before' direction (0.75, -0.55, 0.35)
#   facet    = along the facet normal (+d'), tilted 20 deg up (l28/render_tell.py)
#   standing = parent standing beside the chair: from +x, 40 deg down, 15 deg from the front
#   --press U: the left button + bolt moved U along -d' (pressed); --kitoff: no GBG-SP parts (zoom on the mouth instead)
import sys, os, glob, numpy as np, trimesh
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'l9')); import sframe
D, OUT, VIEW = sys.argv[1], sys.argv[2], sys.argv[3]; A = sys.argv
U_ = float(A[A.index('--press') + 1]) if '--press' in A else 0.0; KITOFF = '--kitoff' in A
MG = float(A[A.index('--margin') + 1]) if '--margin' in A else 14.0
COL = [('button', (0.70, 0.76, 0.84)), ('tell', (1.0, 0.42, 0.16)), ('HW-', (0.62, 0.64, 0.67)), ('spring', (0.55, 0.55, 0.55)),
       ('carbon', (0.10, 0.10, 0.11)), ('foam', (0.98, 0.93, 0.62)), ('cover', (0.10, 0.16, 0.36)), ('GBG-SP', (0.70, 0.76, 0.84))]
def colour(n):
    for k, c in COL:
        if k in n: return c
    return (0.93, 0.93, 0.91)
dvec = sframe.QS(1.0, 0.0, 244.0) - sframe.QS(0.0, 0.0, 244.0); dvec /= np.linalg.norm(dvec)
V = {'threeq': np.array([0.75, -0.55, 0.35]), 'facet': dvec + np.array([0, 0, 0.36]),
     'standing': np.array([np.cos(np.radians(40)) * np.cos(np.radians(15)), -np.cos(np.radians(40)) * np.sin(np.radians(15)), np.sin(np.radians(40))]),
     'parent': np.array([1.0, 0, 0])}[VIEW]
V = V / np.linalg.norm(V); up = np.array([0, 0, 1.0]); R_ = np.cross(up, V); R_ /= np.linalg.norm(R_); U = np.cross(V, R_)
L = V * 0.6 + U * 0.6 + R_ * 0.3; L /= np.linalg.norm(L)
meshes = []
for f in sorted(glob.glob(os.path.join(D, '*.stl'))):
    n = os.path.basename(f)
    if KITOFF and n.startswith('GBG-SP'): continue
    m = trimesh.load(f, force='mesh'); m.apply_scale(1000.0)
    if m.bounds[1][2] < 150 or m.bounds[0][2] > 340: continue
    if U_ and m.vertices[:, 0].mean() > 0 and ('button' in n or 'bolt' in n): m.apply_translation(-U_ * dvec)
    meshes.append((n, m, colour(n)))
# zoom: the left button's latched box (kit-off: the same box)
c0 = np.array([sframe.QS(d, t, z) for d in (12, 19.5) for t in (-29.5, -10) for z in (230, 258)])
pu, pv = c0 @ R_, c0 @ U
u0, u1, v0, v1 = pu.min() - MG, pu.max() + MG, pv.min() - MG * 0.8, pv.max() + MG * 0.8
Wpx, Hpx, SS = 1400, 1050, 2
cu, cv = (u0 + u1) / 2, (v0 + v1) / 2; span = max((u1 - u0) / Wpx, (v1 - v0) / Hpx) * 1.04
W2, H2 = Wpx * SS, Hpx * SS; sc = 1.0 / (span / SS)
zb = np.full((H2, W2), -1e9); img = np.ones((H2, W2, 3)) * np.array([0.97, 0.97, 0.98]); nb = np.zeros((H2, W2, 3))
for n, m, c in meshes:
    tri = m.vertices[m.faces]; nrm = m.face_normals
    X = (tri @ R_ - cu) * sc + W2 / 2; Y = H2 / 2 - (tri @ U - cv) * sc; Z = tri @ V
    keep = (X.max(1) >= 0) & (X.min(1) < W2) & (Y.max(1) >= 0) & (Y.min(1) < H2) & (Z.max(1) > -1e8)
    lam = np.clip(nrm @ L, 0, 1); facing = nrm @ V
    shade = 0.35 + 0.65 * np.where(facing >= 0, lam, np.clip(-(nrm @ L), 0, 1) * 0.5)
    for k in np.where(keep)[0]:
        x, y, z = X[k], Y[k], Z[k]
        xa, xb = max(int(np.floor(x.min())), 0), min(int(np.ceil(x.max())), W2 - 1)
        ya, yb = max(int(np.floor(y.min())), 0), min(int(np.ceil(y.max())), H2 - 1)
        if xb < xa or yb < ya: continue
        gx, gy = np.meshgrid(np.arange(xa, xb + 1) + 0.5, np.arange(ya, yb + 1) + 0.5)
        d = (y[1] - y[2]) * (x[0] - x[2]) + (x[2] - x[1]) * (y[0] - y[2])
        if abs(d) < 1e-12: continue
        a = ((y[1] - y[2]) * (gx - x[2]) + (x[2] - x[1]) * (gy - y[2])) / d
        b = ((y[2] - y[0]) * (gx - x[2]) + (x[0] - x[2]) * (gy - y[2])) / d
        g = 1 - a - b; ins = (a >= -1e-6) & (b >= -1e-6) & (g >= -1e-6)
        if not ins.any(): continue
        zz = a * z[0] + b * z[1] + g * z[2]
        sub = zb[ya:yb + 1, xa:xb + 1]; upd = ins & (zz > sub)
        sub[upd] = zz[upd]; img[ya:yb + 1, xa:xb + 1][upd] = np.array(c) * shade[k]; nb[ya:yb + 1, xa:xb + 1][upd] = nrm[k]
dz = np.zeros_like(zb); dz[1:, :] = np.abs(np.diff(zb, axis=0)); dz[:, 1:] = np.maximum(dz[:, 1:], np.abs(np.diff(zb, axis=1)))
cn = np.ones_like(zb); cn[1:, :] = np.einsum('ijk,ijk->ij', nb[1:], nb[:-1]); cn[:, 1:] = np.minimum(cn[:, 1:], np.einsum('ijk,ijk->ij', nb[:, 1:], nb[:, :-1]))
img[(dz > 0.6) | (cn < np.cos(np.radians(20)))] *= 0.35
im = Image.fromarray((np.clip(img, 0, 1) * 255).astype(np.uint8)).resize((Wpx, Hpx), Image.LANCZOS)
im.save(OUT); print('wrote', OUT, VIEW, 'press', U_, 'kitoff' if KITOFF else 'kit on', 'px/mm', round(Wpx / (u1 - u0), 1))
