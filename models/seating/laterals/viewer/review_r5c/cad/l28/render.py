# lane 28 copy: button chair-coloured, tell orange (owner colours)
# lane 11: headless review shots from the exported STLs (no GPU): orthographic numpy z-buffer, flat Lambert + ambient, 2x supersampled.
# usage: python3 render.py <stl dir> <out.png> <view: parent|front|threeq|childside> [kitoff] [--zoom x0 x1 z0 z1]
import sys, os, glob, numpy as np, trimesh
from PIL import Image
D, OUT, VIEW = sys.argv[1], sys.argv[2], sys.argv[3]; KITOFF = 'kitoff' in sys.argv
COL = [('button', (0.70, 0.76, 0.84)), ('tell', (1.0, 0.42, 0.16)), ('HW-', (0.62, 0.64, 0.67)), ('spring', (0.55, 0.55, 0.55)),
       ('carbon', (0.10, 0.10, 0.11)), ('foam', (0.98, 0.93, 0.62)), ('cover', (0.10, 0.16, 0.36)), ('GBG-SP', (0.70, 0.76, 0.84))]
CHAIR = (0.93, 0.93, 0.91)
def colour(n):
    for k, c in COL:
        if k in n: return c
    return CHAIR
meshes = []
for f in sorted(glob.glob(os.path.join(D, '*.stl'))):
    n = os.path.basename(f)
    if KITOFF and n.startswith('GBG-SP'): continue
    m = trimesh.load(f, force='mesh'); m.apply_scale(1000.0)
    meshes.append((n, m, colour(n)))
# view directions: camera looks along -V (V points from the scene to the camera); up = +z
V = {'parent': np.array([1.0, 0.0, 0.0]), 'front': np.array([0.0, -1.0, 0.0]), 'threeq': np.array([0.75, -0.55, 0.35]),
     'childside': np.array([-1.0, 0.0, 0.0])}[VIEW]
V = V / np.linalg.norm(V); up = np.array([0, 0, 1.0]); R_ = np.cross(up, V); R_ /= np.linalg.norm(R_); U = np.cross(V, R_)
L = V * 0.6 + U * 0.6 + R_ * 0.3; L /= np.linalg.norm(L)
# frame: the left pad region (x > 0) by default
lo = np.array([60.0, -10.0, 150.0]); hi = np.array([200.0, 150.0, 330.0])
if '--zoom' in sys.argv:
    i = sys.argv.index('--zoom'); a = [float(v) for v in sys.argv[i + 1:i + 5]]; zoomuv = a
else: zoomuv = None
Wpx, Hpx, SS = 1400, 1050, 2
# frame on the LEFT kit (x > 0) plus the left wing's top half; kit off: the left wing around the mouth
fr = [m.vertices for n, m, _ in meshes if n.startswith('GBG-SP') and m.vertices[:, 0].mean() > 0]
if not fr: fr = [m.vertices[(m.vertices[:, 2] > 180) & (m.vertices[:, 2] < 330)] for n, m, _ in meshes if n == 'left_wing.stl']
sel = np.vstack(fr); pu, pv = sel @ R_, sel @ U
if zoomuv: u0, u1, v0, v1 = zoomuv
else:
    u0, u1, v0, v1 = pu.min(), pu.max(), pv.min(), pv.max(); mu, mv = 0.12 * (u1 - u0), 0.12 * (v1 - v0)
    u0, u1, v0, v1 = u0 - mu, u1 + mu, v0 - mv, v1 + mv
cu, cv = (u0 + u1) / 2, (v0 + v1) / 2; span = max((u1 - u0) / Wpx, (v1 - v0) / Hpx) * 1.08
W2, H2 = Wpx * SS, Hpx * SS; sc = 1.0 / (span / SS)
zb = np.full((H2, W2), -1e9); img = np.ones((H2, W2, 3)) * np.array([0.97, 0.97, 0.98])
for n, m, c in meshes:
    tri = m.vertices[m.faces]; nrm = m.face_normals
    X = (tri @ R_ - cu) * sc + W2 / 2; Y = H2 / 2 - (tri @ U - cv) * sc; Z = tri @ V
    keep = (X.max(1) >= 0) & (X.min(1) < W2) & (Y.max(1) >= 0) & (Y.min(1) < H2)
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
        sub[upd] = zz[upd]; img[ya:yb + 1, xa:xb + 1][upd] = np.array(c) * shade[k]
# silhouette / crease lines from depth discontinuities
dz = np.zeros_like(zb); dz[1:, :] = np.abs(np.diff(zb, axis=0)); dz[:, 1:] = np.maximum(dz[:, 1:], np.abs(np.diff(zb, axis=1)))
img[dz > 1.5] *= 0.35
im = Image.fromarray((np.clip(img, 0, 1) * 255).astype(np.uint8)).resize((Wpx, Hpx), Image.LANCZOS)
im.save(OUT); print('wrote', OUT, 'view', VIEW, 'kitoff' if KITOFF else 'kit on', 'uv', round(u0, 1), round(u1, 1), round(v0, 1), round(v1, 1))
