#!/usr/bin/env python3
"""ID expert r8: APPROXIMATE concept meshes of the proposed carmount family (SDF -> sdf8 -> manifold).
Chair frame: mm, z up, -y = front, underside z = 0, rear plane y = 110 + 0.0875 z.
Shared language: R6 visible rounds, R10 nose (leg zone), 8 deg side draft, the PILL key (26 x 10, 3.5 tall, 20 deg draft),
spot-faced flush screw heads, pill zip slots with soft mouths.  Concept only, not CAD."""
import os, sys, math
import numpy as np
from matplotlib.path import Path
from shapely.geometry import Polygon
sys.path.insert(0, os.path.expanduser('docs/design/onshape-notes/addons/carmount/r1/round8/work'))
import sdf8 as S

R_VIS, R_NOSE, DRAFT = 6.0, 10.0, 8.0
KEY_L, KEY_W, KEY_H, KEY_DRAFT = 26.0, 10.0, 3.5, 20.0
HOLES_Y = (-33.4, 54.5)


def poly_sdf(poly):
    """vectorised signed distance to a shapely polygon in a 2D plane (u, v)."""
    P = np.asarray(poly.exterior.coords)
    A, B = P[:-1], P[1:]
    path = Path(P)

    def f(u, v):
        Q = np.stack([u, v], -1)
        d = np.full(len(Q), np.inf)
        for a, b in zip(A, B):
            ab = b - a; t = np.clip(((Q - a) @ ab) / (ab @ ab + 1e-12), 0, 1)
            d = np.minimum(d, np.linalg.norm(Q - (a + t[:, None] * ab), axis=1))
        inside = path.contains_points(Q)
        return np.where(inside, -d, d)
    return f


def smooth(pts, r):
    p = Polygon(pts).buffer(-r, join_style=1).buffer(2 * r, join_style=1).buffer(-r, join_style=1)
    return p.simplify(0.15)


def extrude_x(prof, xc, half, r, draft=0.0, zref=0.0):
    """profile in (y, z) extruded along x (|x - xc| <= half, narrowing with z by draft) with every edge rounded r."""
    f2 = poly_sdf(prof)

    def f(p):
        d2 = f2(p[:, 1], p[:, 2]) + r
        hw = half - np.maximum(p[:, 2] - zref, 0) * math.tan(math.radians(draft)) * 0 - (p[:, 2] - zref) * math.tan(math.radians(draft))
        dx = np.abs(p[:, 0] - xc) - hw + r
        q = np.stack([d2, dx], -1)
        return np.linalg.norm(np.maximum(q, 0), axis=1) + np.minimum(q.max(1), 0) - r
    return f


def pill_key(p, c, z0, up=True, L=KEY_L, W=KEY_W, H=KEY_H, along='y'):
    q = p.copy()
    if along == 'y': q[:, [0, 1]] = q[:, [1, 0]]; c = (c[1], c[0])
    if up: return S.stadium_z(q, c, L, W, z0 - 1, z0 + H, KEY_DRAFT) - 0.0
    q[:, 2] = 2 * z0 - q[:, 2]
    return S.stadium_z(q, c, L, W, z0 - 1, z0 + H, KEY_DRAFT)


def cyl_x(p, c, r, x0, x1):
    q = p[:, [1, 2, 0]]; return S.cyl_z(q, c, r, x0, x1)


def pill_x(p, cy, cz, L, W, x0, x1):
    """pill tunnel along x, long axis along y."""
    q = np.stack([p[:, 1], p[:, 2], p[:, 0]], -1)
    return S.stadium_z(q, (cy, cz), L, W, x0, x1)


def runner(theta=0.0, side=1, tail=0.0, h0=12.0, y_rear=100.0, y_nose=-82.0):
    """one runner under x = side*45. Top = chair underside (z 0). Bottom = car seat plane in chair frame for tilt theta
    (pivot at the rear landing). Arched belly (2.5 mm) between the front and rear lands, ski-tip nose, tail 0 / +40 / +80."""
    t = math.tan(math.radians(theta))
    yr = y_rear + tail
    zb = lambda y: -h0 - (yr - y) * t
    ys = np.linspace(y_nose + 18, yr, 40)
    belly = [(y, zb(y) + 2.5 * math.sin(math.pi * min(max((y - (y_nose + 40)) / (yr - 30 - (y_nose + 40)), 0), 1))) for y in ys]
    pts = [(y_nose, 0.0)] + [(yr + 4, 0.0), (yr + 4, zb(yr) * 0.25)] + [(yr, zb(yr))] + belly[::-1]
    # ski tip: <= 45 deg lift from the front land up to the nose
    zf = zb(y_nose + 18)
    pts += [(y_nose + 4, zf + 10), (y_nose, zf * 0.35)]
    prof = smooth(pts, min(R_NOSE, h0 / 2 - 1.5))
    xc = 45.0 * side
    body = extrude_x(prof, xc, 16.0, R_VIS * 0.66, draft=DRAFT * -0.0, zref=0)
    win = None
    if theta > 0:                                         # lightening window: the side profile inset 11, kept below z -14
        from shapely.geometry import box as sbox
        w = prof.buffer(-11, join_style=1).intersection(sbox(-500, -500, 500, -14)).buffer(-5, join_style=1).buffer(5, join_style=1)
        if not w.is_empty and w.geom_type == 'Polygon': win = poly_sdf(w.simplify(0.2))
    stations = list(HOLES_Y) + ([yr - 20] if tail > 0 else [])
    zmin = min(zb(y_nose + 18), zb(yr)) - 2

    def f(p):
        d = body(p)
        for y in HOLES_Y:                                    # keys up into the chair sockets
            d = S.smin(d, pill_key(p, (xc, y), 0.0), 1.2)
        for y in stations:                                   # M6 stations, soft mouths
            d = S.ssub(d, S.cyl_z(p, (xc, y), 3.3, zmin - 5, 10), 1.0)
        # extra points: nose + tail screw spot-faces (flush self-tapper), tail zip tunnel
        ys_ = [y_nose + 26, yr - 6]
        for y in ys_:
            d = S.ssub(d, S.cyl_z(p, (xc, y), 2.4, zmin - 5, 10), 0.6)
        if win is not None:
            q = np.stack([win(p[:, 1], p[:, 2]), np.abs(p[:, 0] - xc) - 40], -1)
            d = S.ssub(d, np.max(q, 1), 3.0)
        d = S.ssub(d, pill_x(p, yr - 45 if tail == 0 else yr - 48, zb(yr - 45) * 0.5, 12, 4.5, xc - 30, xc + 30), 1.2)
        return d
    bounds = (xc - 18, y_nose - 2, zmin - 6, xc + 18, yr + 8, KEY_H + 2)
    return f, bounds


def spool(c=(45, 54.5), ztop=-12.0):
    """Ø40 boss through the seat skin, 45 deg cone shoulder (self-centres in the hole-saw hole, prints boss-down), pill key up."""
    def f(p):
        boss = S.cyl_z(p, c, 19.5, ztop - 34, ztop - 6)
        rr = np.hypot(p[:, 0] - c[0], p[:, 1] - c[1])
        cone = np.maximum(np.maximum(rr - 19.5 - (p[:, 2] - (ztop - 14)), p[:, 2] - ztop), rr - 28) * 0.7
        d = S.smin(boss, cone, 2.0)
        d = S.smin(d, pill_key(p, c, ztop, up=True), 1.0)
        return S.ssub(d, S.cyl_z(p, c, 3.3, ztop - 40, ztop + 10), 1.0)
    return f, (c[0] - 29, c[1] - 29, ztop - 36, c[0] + 29, c[1] + 29, ztop + KEY_H + 1)


# ---------------- back spine: key (in the rail) + spacers + two-lobed foot.  y = depth behind the chair rear plane.
def foot_outline(z0=30, z1=118, w=150):
    """the foot seen from behind: a soft bow - two vertical pill lobes at x +-w/2 joined by a waist round the spine."""
    from shapely.geometry import Point
    from shapely.ops import unary_union
    lob = lambda x: Polygon([(x - 15, z0 + 15), (x + 15, z0 + 15), (x + 15, z1 - 15), (x - 15, z1 - 15)]).buffer(15, 24)
    waist = Polygon([(-w / 2 + 10, 50), (w / 2 - 10, 50), (w / 2 - 10, 98), (-w / 2 + 10, 98)])
    s = unary_union([lob(-w / 2 + 15), lob(w / 2 - 15), waist])
    return s.buffer(-14, join_style=1).buffer(14, join_style=1).buffer(12, join_style=1).buffer(-12, join_style=1).simplify(0.2)


def spine_outline(z0=40, z1=124, w=40):
    return Polygon([(-w / 2, z0), (w / 2, z0), (w / 2, z1), (-w / 2, z1)]).buffer(-w / 2 + 0.5, 1).buffer(w / 2 - 0.5, 24)


def slab_y(outline, y0, y1, r, rear_plane=True):
    """outline in (x, z) extruded along +y (behind the chair) from y0 to y1, both measured from the chair rear plane."""
    f2 = poly_sdf(outline)

    def f(p):
        yy = p[:, 1] - (110 + 0.0875 * p[:, 2])
        d2 = f2(p[:, 0], p[:, 2]) + r
        dy = np.abs(yy - (y0 + y1) / 2) - (y1 - y0) / 2 + r
        q = np.stack([d2, dy], -1)
        return np.linalg.norm(np.maximum(q, 0), axis=1) + np.minimum(q.max(1), 0) - r
    return f


def back_stack(layers, gap_key=4.0, explode=0.0):
    """layers: list of spacer thicknesses (15 / 30). Returns a list of (name, f, bounds) in the chair frame."""
    out = []
    sp, ft = spine_outline(), foot_outline()
    y = 0.0
    # key: T stem in the rail (concept) + a thin wedge plate behind the rear plane
    def key(p, y0=-7.0, y1=gap_key):
        d = slab_y(spine_outline(z0=56, z1=118, w=28), y0, y1, 2.0)(p)
        return S.ssub(d, S.cyl_z(np.stack([p[:, 0], p[:, 2], p[:, 1]], -1), (0, 87), 2.8, 60, 300), 0.8)
    out.append(('key', key, (-16, 95, 50, 16, 125 + gap_key, 128)))
    y = gap_key
    for i, t in enumerate(layers):
        y0 = y + explode * (i + 1); y1 = y0 + t
        f = slab_y(sp, y0 + 0.6, y1 - 0.6, 3.0)
        def g(p, f=f, y1=y1):
            d = f(p)
            q = p.copy(); q[:, 1] = p[:, 1] - (110 + 0.0875 * p[:, 2])
            for zz in (62, 102):                               # two pill keys on the back face -> next layer
                k = np.stack([q[:, 2], q[:, 0], q[:, 1]], -1)
                d = S.smin(d, S.stadium_z(k, (zz, 0), 20, 9, y1 - 1.2, y1 + 3.0, 20), 0.8)
            return S.ssub(d, S.cyl_z(np.stack([p[:, 0], p[:, 2], p[:, 1]], -1), (0, 82), 2.8, 0, 400), 0.8)
        out.append((f'spacer{t:.0f}', g, (-22, 105 + y0, 36, 22, 125 + y1 + 4, 128)))
        y = y1
    y0 = y + explode * (len(layers) + 1); y1 = y0 + 10
    ff = slab_y(ft, y0 + 0.6, y1, 4.0)

    def foot(p):
        d = ff(p)
        q = np.stack([p[:, 0], p[:, 2], p[:, 1]], -1)
        for x in (-60, 60):
            for zz in (52, 96):                                # self-tapper spot-faces in the lobes (from the front)
                d = S.ssub(d, S.cyl_z(q, (x, zz), 2.4, 0, 400), 0.6)
                d = S.ssub(d, S.cyl_z(q, (x, zz), 5.2, 0, 110 + 0.0875 * zz + y0 + 3.0), 1.0)
            pz = np.stack([p[:, 0], p[:, 2], p[:, 1]], -1)
            d = S.ssub(d, S.stadium_z(np.stack([p[:, 2], p[:, 0], p[:, 1]], -1), (74, x), 12, 4.5, 0, 400), 1.2)  # zip slot
        return d
    out.append(('foot', foot, (-80, 110 + y0, 20, 80, 125 + y1 + 2, 128)))
    return out


def build(f, b, h=0.9):
    return S.to_trimesh(S.mesh(f, b, h))


def build(f, b, h=0.9):                      # override: sanitise NaN/inf (level_set segfaults on NaN)
    g = lambda p: np.clip(np.nan_to_num(f(p), nan=50.0, posinf=50.0, neginf=-50.0), -50, 50)
    return S.to_trimesh(S.mesh(g, b, h))
