#!/usr/bin/env python3
"""Tiny z-buffer renderer (orthographic, smooth vertex normals, soft key + fill light, outline by depth/ID edges).
Good enough for concept sketches without a GPU or a browser."""
import numpy as np
import trimesh


def look(az, el):
    a, e = np.radians(az), np.radians(el)
    d = np.array([np.cos(e) * np.sin(a), -np.cos(e) * np.cos(a), np.sin(e)])   # from target to camera
    f = -d; up = np.array([0, 0, 1.0])
    r = np.cross(f, up); r /= np.linalg.norm(r); u = np.cross(r, f)
    return np.stack([r, u, -f])          # rows: screen x, screen y, depth toward camera


def render(items, az=-35, el=18, W=1400, Hh=900, margin=40, bg=(0.965, 0.96, 0.95), bounds=None):
    """items: list of (trimesh, rgb, id). Returns (image HxWx3 float, project(p)->(px,py))."""
    R = look(az, el)
    L1 = R.T @ np.array([-0.45, 0.65, 0.62]); L1 /= np.linalg.norm(L1)
    L2 = R.T @ np.array([0.6, -0.2, 0.75]); L2 /= np.linalg.norm(L2)
    allv = np.vstack([m.vertices for m, _, _ in items]) if bounds is None else bounds
    P = allv @ R.T
    lo, hi = P[:, :2].min(0), P[:, :2].max(0)
    s = min((W - 2 * margin) / (hi[0] - lo[0]), (Hh - 2 * margin) / (hi[1] - lo[1]))
    off = np.array([W / 2, Hh / 2]) - s * (lo + hi) / 2
    proj = lambda p: (np.asarray(p) @ R.T)[..., :2] * [s, -s] + [off[0], Hh - off[1]] * np.array([1, 1]) - [0, 0]

    def to_px(V):
        q = V @ R.T
        return np.stack([q[:, 0] * s + off[0], Hh - (q[:, 1] * s + off[1]), q[:, 2]], -1)
    Z = np.full((Hh, W), -1e9); C = np.zeros((Hh, W, 3)); I = np.full((Hh, W), -1, int)
    for m0, rgb, ident in items:
        try:
            m = trimesh.graph.smooth_shade(m0, angle=np.radians(35))
        except Exception:
            m = m0
        V = to_px(m.vertices); N = m.vertex_normals
        sh = 0.30 + 0.55 * np.clip(N @ L1, 0, 1) + 0.22 * np.clip(N @ L2, 0, 1)
        spec = np.clip(N @ ((L1 + R[2]) / np.linalg.norm(L1 + R[2])), 0, 1) ** 24 * 0.25
        col = np.clip(np.asarray(rgb)[None, :] * sh[:, None] + spec[:, None], 0, 1)
        F = m.faces
        T = V[F]
        x0 = np.floor(T[:, :, 0].min(1)).astype(int); x1 = np.ceil(T[:, :, 0].max(1)).astype(int)
        y0 = np.floor(T[:, :, 1].min(1)).astype(int); y1 = np.ceil(T[:, :, 1].max(1)).astype(int)
        for k in range(len(F)):
            a, b, c = T[k]
            xa, xb = max(x0[k], 0), min(x1[k], W - 1); ya, yb = max(y0[k], 0), min(y1[k], Hh - 1)
            if xa > xb or ya > yb: continue
            xs, ys = np.meshgrid(np.arange(xa, xb + 1) + 0.5, np.arange(ya, yb + 1) + 0.5)
            den = (b[1] - c[1]) * (a[0] - c[0]) + (c[0] - b[0]) * (a[1] - c[1])
            if abs(den) < 1e-9: continue
            w0 = ((b[1] - c[1]) * (xs - c[0]) + (c[0] - b[0]) * (ys - c[1])) / den
            w1 = ((c[1] - a[1]) * (xs - c[0]) + (a[0] - c[0]) * (ys - c[1])) / den
            w2 = 1 - w0 - w1
            ins = (w0 >= -1e-6) & (w1 >= -1e-6) & (w2 >= -1e-6)
            if not ins.any(): continue
            z = w0 * a[2] + w1 * b[2] + w2 * c[2]
            iy, ix = (ys[ins] - 0.5).astype(int), (xs[ins] - 0.5).astype(int)
            zz = z[ins]
            upd = zz > Z[iy, ix]
            if not upd.any(): continue
            iy, ix = iy[upd], ix[upd]
            Z[iy, ix] = zz[upd]; I[iy, ix] = ident
            cc = col[F[k]]
            C[iy, ix] = (w0[ins][upd, None] * cc[0] + w1[ins][upd, None] * cc[1] + w2[ins][upd, None] * cc[2])
    img = np.where((I >= 0)[..., None], C, np.array(bg))
    # outlines: id change or depth jump
    e = np.zeros((Hh, W), bool)
    e[:, 1:] |= I[:, 1:] != I[:, :-1]; e[1:, :] |= I[1:, :] != I[:-1, :]
    dz = np.zeros((Hh, W)); valid = I >= 0
    dz[:, 1:] = np.maximum(dz[:, 1:], np.abs(Z[:, 1:] - Z[:, :-1]) * (valid[:, 1:] & valid[:, :-1]))
    dz[1:, :] = np.maximum(dz[1:, :], np.abs(Z[1:, :] - Z[:-1, :]) * (valid[1:, :] & valid[:-1, :]))
    e |= dz > 6 * s
    img[e] = img[e] * 0.45
    return img, to_px


def load(path, scale=1.0, move=(0, 0, 0)):
    m = trimesh.load(path, force='mesh')
    m.apply_scale(scale); m.apply_translation(move)
    return m
