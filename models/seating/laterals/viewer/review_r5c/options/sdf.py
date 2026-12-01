# Local fine-SDF tools (copied from go-baby-go-core viewer/options/lib5.py: Grid, mt_mesh, smin, smax, sm)
import numpy as np, trimesh, manifold3d as mf
from scipy.ndimage import distance_transform_edt, gaussian_filter
from matplotlib.path import Path
class Grid:
    """voxel grid over the box lo..hi (S frame) with spacing h; .F = smoothed signed distance of the solid (positive inside)"""
    def __init__(self, solid, lo, hi, h=0.2, blur=1.5):
        self.lo = np.asarray(lo, float); self.h = h
        self.n = np.round((np.asarray(hi, float) - self.lo) / h).astype(int) + 1
        self.ax = [self.lo[i] + h * np.arange(self.n[i]) for i in range(3)]
        DD, TT = np.meshgrid(self.ax[0], self.ax[1], indexing='ij'); P2 = np.c_[DD.ravel(), TT.ravel()]
        ins = np.zeros(self.n, bool)
        for k, z in enumerate(self.ax[2]):
            wn = np.zeros(len(P2), np.int16)           # winding number: robust to overlapping or sliver contours
            for c in solid.slice(float(z)).to_polygons():
                if len(c) < 3: continue
                c = np.asarray(c); a = 0.5 * np.sum(c[:, 0] * np.roll(c[:, 1], -1) - np.roll(c[:, 0], -1) * c[:, 1])
                if abs(a) < 1e-6: continue
                wn += np.where(Path(c).contains_points(P2), 1 if a > 0 else -1, 0).astype(np.int16)
            ins[:, :, k] = (wn > 0).reshape(DD.shape)
        F = (distance_transform_edt(ins) - distance_transform_edt(~ins)) * h
        self.F = gaussian_filter(F, blur).astype(np.float32) if blur else F.astype(np.float32)
        self.D, self.T, self.Z = np.meshgrid(*[a.astype(np.float32) for a in self.ax], indexing='ij', sparse=True)
    def mesh(self, A, simp=0.004, smooth=12):
        """closed mesh of {A > 0} (vectorized marching tetrahedra on this grid, Taubin-smoothed); A is padded with an outside layer"""
        return mt_mesh(A, self.lo, self.h, simp, smooth)
def mt_mesh(A, lo, h, simp=0.004, smooth=12):
    A = np.pad(np.asarray(A, np.float32), 1, constant_values=-1.0); lo = np.asarray(lo, float) - h
    A[A == 0] = 1e-6
    nx, ny, nz = A.shape
    c = [A[dx:nx - 1 + dx, dy:ny - 1 + dy, dz:nz - 1 + dz] for dz in (0, 1) for dy in (0, 1) for dx in (0, 1)]    # corner v = dx + 2dy + 4dz
    pos = np.zeros(c[0].shape, np.int8)
    for q in c: pos += (q > 0)
    I, J, K = np.nonzero((pos > 0) & (pos < 8)); del pos, c
    gid = lambda dx, dy, dz: ((I + dx).astype(np.int64) * ny + (J + dy)) * nz + (K + dz)
    corner = [(v & 1, (v >> 1) & 1, (v >> 2) & 1) for v in range(8)]
    cid = np.stack([gid(*corner[v]) for v in range(8)], 1)
    cval = np.stack([A[I + corner[v][0], J + corner[v][1], K + corner[v][2]] for v in range(8)], 1)
    tets = [[0, 1 << a, (1 << a) | (1 << b), 7] for a, b in ((0, 1), (0, 2), (1, 0), (1, 2), (2, 0), (2, 1))]
    def pt(ids):
        k = ids % nz; j = (ids // nz) % ny; i = ids // (ny * nz); return np.stack([i, j, k], -1) * h + lo
    keys, ea, eb, va, vb, tri_e, inc, outc = [], [], [], [], [], [], [], []
    TRI = []; EA = []; EB = []; VA = []; VB = []; INC = []; OUTC = []
    for t in tets:
        ids = cid[:, t]; vals = cval[:, t]; s = vals > 0; n = s.sum(1)
        for case in (1, 3):
            m = n == case
            if not m.any(): continue
            lone_mask = s[m] if case == 1 else ~s[m]
            L = np.argmax(lone_mask, 1); others = np.argsort(lone_mask, 1, kind='stable')[:, :3]
            ii, vv = ids[m], vals[m]; r = np.arange(len(L))
            for o in range(3):
                EA.append(ii[r, L]); EB.append(ii[r, others[:, o]]); VA.append(vv[r, L]); VB.append(vv[r, others[:, o]])
            TRI.append(('t', len(L)))
            inside = np.where(s[m][:, :, None], pt(ii), 0).sum(1) / np.maximum(s[m].sum(1), 1)[:, None]
            outside = np.where(~s[m][:, :, None], pt(ii), 0).sum(1) / np.maximum((~s[m]).sum(1), 1)[:, None]
            INC.append(inside); OUTC.append(outside)
        m = n == 2
        if m.any():
            ii, vv, ss = ids[m], vals[m], s[m]; order = np.argsort(~ss, 1, kind='stable'); r = np.arange(len(ii))
            a_, b_, c_, d_ = (order[:, q] for q in range(4))
            for (x, y) in ((a_, c_), (a_, d_), (b_, d_), (a_, c_), (b_, d_), (b_, c_)):
                EA.append(ii[r, x]); EB.append(ii[r, y]); VA.append(vv[r, x]); VB.append(vv[r, y])
            TRI.append(('q', len(ii)))
            inside = (pt(ii[r, a_]) + pt(ii[r, b_])) / 2; outside = (pt(ii[r, c_]) + pt(ii[r, d_])) / 2
            INC += [inside, inside]; OUTC += [outside, outside]
    # assemble triangles: each 't' block contributed 3 edge arrays, each 'q' block 6 (two triangles)
    tri_pts_a, tri_pts_b, tri_va, tri_vb = [], [], [], []
    p = 0; tris = []
    for kind, cnt in TRI:
        if kind == 't':
            tris.append(np.stack([np.stack([EA[p + o], EB[p + o], VA[p + o], VB[p + o]], 1) for o in range(3)], 1)); p += 3
        else:
            e = [np.stack([EA[p + o], EB[p + o], VA[p + o], VB[p + o]], 1) for o in range(6)]
            tris.append(np.stack(e[:3], 1)); tris.append(np.stack(e[3:], 1)); p += 6
    T = np.concatenate(tris)                     # (m, 3, 4): ida, idb, va, vb (float array)
    ida = T[:, :, 0].astype(np.int64); idb = T[:, :, 1].astype(np.int64); fa = T[:, :, 2]; fb = T[:, :, 3]
    lo_id = np.minimum(ida, idb); hi_id = np.maximum(ida, idb)
    key = lo_id * (nx * ny * nz) + hi_id
    uk, inv = np.unique(key.ravel(), return_inverse=True)
    wa = fa / (fa - fb)
    P = pt(ida.ravel()) + (pt(idb.ravel()) - pt(ida.ravel())) * wa.ravel()[:, None]
    Vt = np.zeros((len(uk), 3)); Vt[inv] = P
    F = inv.reshape(-1, 3)
    INC = np.concatenate(INC); OUTC = np.concatenate(OUTC)
    nrm = np.cross(Vt[F[:, 1]] - Vt[F[:, 0]], Vt[F[:, 2]] - Vt[F[:, 0]])
    flip = (nrm * (OUTC - INC)).sum(1) < 0
    F[flip] = F[flip][:, ::-1]
    good = (F[:, 0] != F[:, 1]) & (F[:, 1] != F[:, 2]) & (F[:, 0] != F[:, 2])
    F = F[good]
    if smooth:                                    # Taubin smoothing removes the tetrahedral facet noise without shrinking
        tt = trimesh.Trimesh(Vt, F, process=False); tt.merge_vertices()
        trimesh.smoothing.filter_taubin(tt, lamb=0.5, nu=-0.53, iterations=smooth); Vt, F = np.asarray(tt.vertices), np.asarray(tt.faces)
    m = mf.Manifold(mf.Mesh(vert_properties=Vt.astype(np.float32), tri_verts=F.astype(np.uint32)))
    if m.status().name != 'NoError':
        mm = mf.Mesh(vert_properties=Vt.astype(np.float32), tri_verts=F.astype(np.uint32)); mm.merge(); m = mf.Manifold(mm)
    return m.simplify(simp) if simp else m
def smin(a, b, k): hh = np.maximum(k - np.abs(a - b), 0.0); return np.minimum(a, b) - hh * hh / (4 * k)
def smax(a, b, k): hh = np.maximum(k - np.abs(a - b), 0.0); return np.maximum(a, b) + hh * hh / (4 * k)
def sm(x): x = np.clip(x, 0.0, 1.0); return x * x * (3 - 2 * x)
