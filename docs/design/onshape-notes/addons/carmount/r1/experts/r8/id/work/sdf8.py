#!/usr/bin/env python3
"""round 8 smooth-mesh helper: numpy SDFs (vectorised) -> grid -> manifold3d level_set (trilinear lookup).
Convention: SDF < 0 inside (true-ish distance, mm). mesh(f, bounds, h) returns a manifold3d.Manifold.
Fillets: round(f, r) rounds convex edges by r; smin/smax(k) give concave fillets / soft cuts of radius ~k.
Needs: numpy, manifold3d >= 2.4 (l10venv has 5.2.2). APPROXIMATE concept meshes only."""
import numpy as np
import manifold3d as mf


# ---------------------------------------------------------------- primitives (p: (...,3) array)
def box(p, c, half):
    q = np.abs(p - np.asarray(c, float)) - np.asarray(half, float)
    return np.linalg.norm(np.maximum(q, 0), axis=-1) + np.minimum(q.max(-1), 0)


def rbox(p, c, half, r):
    """box with every edge rounded r (half = outer half sizes)"""
    return box(p, c, np.asarray(half, float) - r) - r


def cyl_z(p, c, r, z0, z1):
    d = np.stack([np.hypot(p[..., 0] - c[0], p[..., 1] - c[1]) - r, np.maximum(z0 - p[..., 2], p[..., 2] - z1)], -1)
    return np.linalg.norm(np.maximum(d, 0), axis=-1) + np.minimum(d.max(-1), 0)


def stadium_z(p, c, L, W, z0, z1, draft_deg=0.0):
    """obround (L along x, W along y) extruded z0..z1; draft narrows it toward z1"""
    r = W / 2 - (p[..., 2] - z0) * np.tan(np.radians(draft_deg))
    a = np.maximum(np.abs(p[..., 0] - c[0]) - (L - W) / 2, 0)
    d2 = np.hypot(a, p[..., 1] - c[1]) - r
    dz = np.maximum(z0 - p[..., 2], p[..., 2] - z1)
    d = np.stack([d2, dz], -1)
    return np.linalg.norm(np.maximum(d, 0), axis=-1) + np.minimum(d.max(-1), 0)


def plane(p, n, off):
    """half-space n.p <= off is inside"""
    n = np.asarray(n, float); n = n / np.linalg.norm(n)
    return p @ n - off


# ---------------------------------------------------------------- operators
def round_(d, r): return d - r                      # use on a shape built r smaller (e.g. box(half - r))
def union(a, b): return np.minimum(a, b)
def inter(a, b): return np.maximum(a, b)
def sub(a, b): return np.maximum(a, -b)


def smin(a, b, k):
    """smooth union: concave fillet of radius ~k where a meets b"""
    h = np.clip(0.5 + 0.5 * (b - a) / k, 0, 1)
    return b * (1 - h) + a * h - k * h * (1 - h)


def smax(a, b, k): return -smin(-a, -b, k)
def ssub(a, b, k): return smax(a, -b, k)             # soft cut: rounded mouth edge ~k


def to_local(p, M):
    """p world -> local of a 4x4 local->world transform M"""
    Mi = np.linalg.inv(M)
    return p @ Mi[:3, :3].T + Mi[:3, 3]


# ---------------------------------------------------------------- mesher
def mesh(f, bounds, h=0.6, pad=None):
    """f: vectorised SDF (N,3)->(N,) ; bounds (x0,y0,z0,x1,y1,z1). Samples a grid at h, meshes with level_set."""
    pad = 2 * h if pad is None else pad
    lo = np.asarray(bounds[:3], float) - pad; hi = np.asarray(bounds[3:], float) + pad
    n = np.ceil((hi - lo) / h).astype(int) + 1
    ax = [lo[i] + h * np.arange(n[i]) for i in range(3)]
    G = np.stack(np.meshgrid(*ax, indexing='ij'), -1).reshape(-1, 3)
    V = np.empty(len(G))
    for i in range(0, len(G), 2_000_000):
        V[i:i + 2_000_000] = f(G[i:i + 2_000_000])
    V = V.reshape(n)
    V[0, :, :] = V[-1, :, :] = V[:, 0, :] = V[:, -1, :] = V[:, :, 0] = V[:, :, -1] = np.maximum(V[[0]].max(), h)   # closed
    nx, ny, nz = n; Vf = V.ravel().tolist(); lx, ly, lz = lo.tolist(); inv = 1.0 / h
    syz, sz = ny * nz, nz

    def look(x, y, z):            # manifold wants POSITIVE inside -> return -sdf
        fx = (x - lx) * inv; fy = (y - ly) * inv; fz = (z - lz) * inv
        i = min(max(int(fx), 0), nx - 2); j = min(max(int(fy), 0), ny - 2); k = min(max(int(fz), 0), nz - 2)
        tx = fx - i; ty = fy - j; tz = fz - k
        b = i * syz + j * sz + k
        c00 = Vf[b] * (1 - tx) + Vf[b + syz] * tx
        c01 = Vf[b + 1] * (1 - tx) + Vf[b + syz + 1] * tx
        c10 = Vf[b + sz] * (1 - tx) + Vf[b + syz + sz] * tx
        c11 = Vf[b + sz + 1] * (1 - tx) + Vf[b + syz + sz + 1] * tx
        return -((c00 * (1 - ty) + c10 * ty) * (1 - tz) + (c01 * (1 - ty) + c11 * ty) * tz)
    return mf.Manifold.level_set(look, list(lo) + list(hi), h)


def to_trimesh(m):
    import trimesh
    me = m.to_mesh(); return trimesh.Trimesh(np.asarray(me.vert_properties)[:, :3], np.asarray(me.tri_verts), process=True)


if __name__ == '__main__':      # smoke test: filleted plate + boss with a soft-mouthed hole -> demo_spool.stl
    import time
    t = time.time()
    def f(p):
        plate = rbox(p, (0, 0, -7), (30, 30, 7), 3)
        boss = cyl_z(p, (0, 0), 20, -1, 20) - 0.0
        g = smin(plate, boss, 4)
        return ssub(g, cyl_z(p, (0, 0), 3.3, -30, 30), 1.0)
    m = mesh(f, (-31, -31, -15, 31, 31, 21), 0.8)
    tm = to_trimesh(m); tm.export('demo_spool.stl')
    print('ok', round(time.time() - t, 1), 's', len(tm.faces), 'tris, watertight', tm.is_watertight, 'vol', round(tm.volume))
