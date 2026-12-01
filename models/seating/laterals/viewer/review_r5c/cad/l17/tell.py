# lane 17 (reviewer finding 6 / item 7): the orange tell with the button in CHAIR colour (BOM / C1), only the tell sleeve orange.
# (a) visible orange area by ray casting (reviewer tell2.py method, 0.15 mm grid) for the button latched (flush, sunk 0) and
#     unlatched (sunk LIFT 3.36 along -x), views head-on (-x), above-outboard 45, rear-outboard 45, front-outboard 45;
# (b) close-up renders (orthographic z-buffer, cropped carrier + button + sleeve), latched / unlatched, head-on and 45 deg.
# usage: <venv>/python l17/tell.py <stl dir> <out dir> <tag>
import sys, os, numpy as np, trimesh
from PIL import Image
D, OUT, TAG = sys.argv[1], sys.argv[2], sys.argv[3]
def L(n):
    m = trimesh.load(os.path.join(D, n)); m.apply_scale(1000); return m
def crop(m, lo, hi):
    c = m.triangles_center; k = np.all((c > lo) & (c < hi), axis=1); return m.submesh([np.where(k)[0]], append=True)
bt = L('GBG-SP-BT-r5c button.stl'); sl = L('GBG-SP-TS-r5c tell sleeve (orange).stl')
c = np.array([163.0, (bt.bounds[0, 1] + bt.bounds[1, 1]) / 2, 244.0])
car = crop(L('GBG-SP-AR-L-L-LO-r5c carrier.stl'), c - 30, c + 30)
VIEWS = (('head-on', [-1., 0, 0]), ('above-outboard-45', [-0.7071, 0, -0.7071]), ('rear-outboard-45', [-0.7071, 0.7071, 0]), ('front-outboard-45', [-0.7071, -0.7071, 0]))
CHAIR = np.array([0.93, 0.93, 0.91]); ORANGE = np.array([1.0, 0.42, 0.16]); KIT = np.array([0.93, 0.93, 0.91])
print("view | sunk | orange seen mm2 | button seen mm2")
for view, dirv in VIEWS:
    dirv = np.array(dirv); dirv /= np.linalg.norm(dirv)
    u = np.cross(dirv, [0, 0, 1.0]); u /= np.linalg.norm(u); vv = np.cross(u, dirv)
    g = np.arange(-15, 15, 0.15); A, B = np.meshgrid(g, g); A = A.ravel(); B = B.ravel()
    O = c - dirv * 40 + np.outer(A, u) + np.outer(B, vv)
    for s in (0.0, 3.36):
        b = bt.copy(); b.apply_translation([-s, 0, 0])
        sc = trimesh.util.concatenate([car, b, sl]); lab = np.r_[np.zeros(len(car.faces)), np.ones(len(b.faces)), 2 * np.ones(len(sl.faces))]
        tri = sc.ray.intersects_first(O, np.tile(dirv, (len(O), 1)))
        h = np.where(tri >= 0, lab[np.maximum(tri, 0)], -1)
        print(f"{view:18s} | {s:4.2f} | {np.sum(h == 2) * 0.0225:7.2f} | {np.sum(h == 1) * 0.0225:6.1f}")
def render(meshes, V, fn, half=16.0, px=700):
    V = np.array(V, float); V /= np.linalg.norm(V); up = np.array([0, 0, 1.0]); R_ = np.cross(up, V); R_ /= np.linalg.norm(R_); U = np.cross(V, R_)
    Lt = V * 0.6 + U * 0.6 + R_ * 0.3; Lt /= np.linalg.norm(Lt)
    SS = 2; W2 = H2 = px * SS; sc = W2 / (2 * half); cu, cv = c @ R_, c @ U
    zb = np.full((H2, W2), -1e9); img = np.ones((H2, W2, 3)) * 0.97
    for m, col in meshes:
        tri = m.vertices[m.faces]; nrm = m.face_normals
        X = (tri @ R_ - cu) * sc + W2 / 2; Y = H2 / 2 - (tri @ U - cv) * sc; Z = tri @ V
        keep = (X.max(1) >= 0) & (X.min(1) < W2) & (Y.max(1) >= 0) & (Y.min(1) < H2)
        lam = np.clip(nrm @ Lt, 0, 1); shade = 0.35 + 0.65 * lam
        for k in np.where(keep)[0]:
            x, y, z = X[k], Y[k], Z[k]
            xa, xb = max(int(np.floor(x.min())), 0), min(int(np.ceil(x.max())), W2 - 1); ya, yb = max(int(np.floor(y.min())), 0), min(int(np.ceil(y.max())), H2 - 1)
            if xb < xa or yb < ya: continue
            gx, gy = np.meshgrid(np.arange(xa, xb + 1) + 0.5, np.arange(ya, yb + 1) + 0.5)
            d = (y[1] - y[2]) * (x[0] - x[2]) + (x[2] - x[1]) * (y[0] - y[2])
            if abs(d) < 1e-12: continue
            a = ((y[1] - y[2]) * (gx - x[2]) + (x[2] - x[1]) * (gy - y[2])) / d; b = ((y[2] - y[0]) * (gx - x[2]) + (x[0] - x[2]) * (gy - y[2])) / d
            g_ = 1 - a - b; ins = (a >= -1e-6) & (b >= -1e-6) & (g_ >= -1e-6)
            if not ins.any(): continue
            zz = a * z[0] + b * z[1] + g_ * z[2]; sub = zb[ya:yb + 1, xa:xb + 1]; upd = ins & (zz > sub)
            sub[upd] = zz[upd]; img[ya:yb + 1, xa:xb + 1][upd] = col * shade[k]
    dz = np.zeros_like(zb); dz[1:, :] = np.abs(np.diff(zb, axis=0)); dz[:, 1:] = np.maximum(dz[:, 1:], np.abs(np.diff(zb, axis=1))); img[dz > 0.6] *= 0.45
    Image.fromarray((np.clip(img, 0, 1) * 255).astype(np.uint8)).resize((px, px), Image.LANCZOS).save(fn); print('wrote', fn)
os.makedirs(OUT, exist_ok=True)
for st, s in (('latched', 0.0), ('unlatched', 3.36)):
    b = bt.copy(); b.apply_translation([-s, 0, 0])
    for vn, V in (('headon', [1.0, 0, 0]), ('45', [0.7071, -0.7071, 0])):
        render([(car, KIT), (b, CHAIR), (sl, ORANGE)], V, os.path.join(OUT, f'tell_{st}_{vn}_{TAG}.png'))
