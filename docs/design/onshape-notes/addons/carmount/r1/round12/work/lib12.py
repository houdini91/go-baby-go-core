#!/usr/bin/env python3
"""page13/new (copy of page12/new) shared helpers: round 8 scene (build11, mesh_cache only) -> render items for gl12."""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
R1 = os.path.abspath(os.path.join(HERE, '../..'))
sys.path.insert(0, os.path.join(R1, 'round8/work')); sys.path.insert(0, HERE)
import numpy as np, trimesh
import build11 as B
B.CACHE = os.path.join(HERE, 'cache12')   # page13: never write into round8/mesh_cache (symlinks to it for reads)
import kit8 as KT
import gl12 as G
K = KT.K
P = B.P
T = B.T
IMG = os.path.abspath(os.path.join(HERE, '../img'))
CHAIR = B.CHAIR_SET


def deci(m, keep=0.3, min_faces=30000):
    if len(m.faces) < min_faces: return m
    import fast_simplification as fs
    v, f = fs.simplify(np.asarray(m.vertices, np.float32), np.asarray(m.faces, np.int64), 1 - keep)
    return trimesh.Trimesh(v, f, process=False)


def tf(m, M):
    m = m.copy(); m.apply_transform(M); return m


def chair(M, ghost=False, mod=True, skip=()):
    out = []
    for n in CHAIR:
        if n in skip: continue
        m = P.MESHES['chair_' + n]; k = P.KIND['chair_' + n]
        if not mod and k == 'mod': k = 'chair'
        out.append((tf(deci(m, 0.4, 60000), M), 'ghost' if ghost else k))
    return out


def car(key, seat=True):
    out = [(P.MESHES[f'car_{key}_body'], 'car')]
    if seat: out.append((P.MESHES[f'seat_{key}'], 'seat'))
    return out


def scene(key='M', theta=0, fwd=0.0, **kw):
    M, info, items = B.scene(key, theta, fwd, **kw)
    return M, info, items


def kit(items, groups=None, skip=(), kind_map=None):
    out = []
    for nm, m, kind, grp in items:
        if grp in skip or nm in skip: continue
        if groups and grp not in groups: continue
        k = (kind_map or {}).get(grp, kind)
        out.append((deci(m, 0.35) if kind == 'part' else m, k))
    return out


def runner_local(theta=0, o=0, side=1):
    """runner mesh in the CHAIR frame (x +-45, y -88..118, below z 0)"""
    return deci(B.runner_mesh(theta, o, side), 0.35)


def rbox(ext, center, r=1.5):
    """rounded-ish box: plain box with small bevel via convex hull of shrunken boxes"""
    ext = np.asarray(ext, float)
    if r <= 0: b = trimesh.creation.box(extents=ext)
    else:
        pts = []
        s = trimesh.creation.icosphere(1, radius=r).vertices
        for sx in (-1, 1):
            for sy in (-1, 1):
                for sz in (-1, 1):
                    c = np.array([sx, sy, sz]) * (ext / 2 - r)
                    pts.append(s + c)
        b = trimesh.convex.convex_hull(np.vstack(pts))
    b.apply_translation(center); return b


def cyl(r, h, center, axis=(0, 0, 1), sections=48):
    c = trimesh.creation.cylinder(radius=r, height=h, sections=sections)
    a = np.asarray(axis, float); a /= np.linalg.norm(a)
    if abs(a[2]) < 0.999:
        R = trimesh.geometry.align_vectors([0, 0, 1], a); c.apply_transform(R)
    c.apply_translation(center); return c


def extrude(poly_xy, h, z0=0.0):
    """shapely polygon or list of xy -> prism z0..z0+h"""
    from shapely.geometry import Polygon
    pg = poly_xy if hasattr(poly_xy, 'exterior') else Polygon(poly_xy)
    m = trimesh.creation.extrude_polygon(pg, h); m.apply_translation((0, 0, z0)); return m


def screw(d, L, origin, axis, washer=False):
    m = B.m_iso7380(6 if d >= 6 else 5, L, washer=washer)
    if d not in (5, 6): m.apply_scale((d / 5, d / 5, 1))
    return B.place_axis(m, origin, axis)


def countersunk(d, L, origin, axis):
    """flat head screw, head on +z above origin plane downwards cone, shank to -L"""
    head = trimesh.creation.cone(radius=d, height=d * 0.9, sections=32); head.apply_transform(trimesh.transformations.rotation_matrix(math.pi, (1, 0, 0)))
    head.apply_translation((0, 0, 0))
    top = trimesh.creation.cylinder(radius=d, height=0.4, sections=32); top.apply_translation((0, 0, 0.2))
    sh = trimesh.creation.cylinder(radius=d / 2 * 0.92, height=L, sections=20); sh.apply_translation((0, 0, -L / 2))
    m = trimesh.util.concatenate([head, top, sh])
    return B.place_axis(m, origin, axis)


def driver(tip, axis=(0, 0, 1), L=260):
    """screwdriver: steel shaft from tip along +axis, then a dark handle"""
    a = np.asarray(axis, float); a /= np.linalg.norm(a); tip = np.asarray(tip, float)
    shaft = cyl(2.6, L * 0.55, tip + a * L * 0.275, a, 24)
    handle = cyl(15, L * 0.45, tip + a * (L * 0.55 + L * 0.225), a, 32)
    return [(shaft, 'steel'), (handle, 'rubber')]


def arrow(p0, p1, r=2.5):
    p0, p1 = np.asarray(p0, float), np.asarray(p1, float); v = p1 - p0; L = np.linalg.norm(v); a = v / L
    s = cyl(r, L - 4 * r, p0 + a * (L - 4 * r) / 2, a, 20)
    h = trimesh.creation.cone(radius=r * 2.4, height=4 * r, sections=24)
    R = trimesh.geometry.align_vectors([0, 0, 1], a); h.apply_transform(R); h.apply_translation(p1 - a * 4 * r)
    return trimesh.util.concatenate([s, h])
