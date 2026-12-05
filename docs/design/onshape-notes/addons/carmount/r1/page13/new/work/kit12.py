#!/usr/bin/env python3
"""carmount round 8 (D-cm-033 "Runner + Spine"): the converged baseline as APPROXIMATE smooth concept meshes (SDF -> sdf8).
Chair frame (chair_facts): mm, Z up, -Y front, underside z 0, front edge y -90, rear plane y = 110 + 0.0875 z, chair M6 at
x +-45, y -33.4 / +54.5. Car frame (page4): +y toward the dash, y 0 = seat-back face, z 0 = floor.
Every part here is a CONCEPT (no CAD yet). Numbers that set the shape are the frozen candidates for HANDOFF/constants.json.

Parts
  runner(theta, o, side)   one per side, full chair depth; chair M6 into captive nut + O20 washer (side slot, 6 mm PETG over);
                           its own 2 spool stations (y 16 / 92, ISO 7380 M6 + O20 washer spot-faced flush); pill keys up into
                           the chair; chin / ski-tip nose for overhang o (chair front past the seat edge); 0 deg = 14 tall with
                           an arched belly; 10/20/30 deg = wedge with pill-cornered windows. Prints on its inboard face.
  spool(...)               O40 boss, 45 deg self-centring cone at the root (centres it in the O41 hole-saw hole from below),
                           60x60 plate under the seat skin, pill key on top; the boss top is the hard stop (2.5 proud).
  key(theta)               dovetail tongue in the chair's back rail + a wedge to a vertical rear face (thin / thick +5.5);
                           front-lock M5 nut captive in its front face; the stack screw head in its tongue.
  layer(t)  t = 11/22/44   pill bar 40 x 66; domino code: pill keys / sockets at 4 positions -> only ascending order, each
                           size once (88, 44+22, 22+22 ... cannot seat). One M5 stack screw through all.
  foot()                   two-lobe bow, 90 tall, lobes at x +-60, 4 spot-faced 4.5 self-tappers, 2 pill zip slots,
                           captive M5 nut for the stack screw, sockets at all 4 domino positions.
Kit key everywhere: pill 26 x 10, 3.5 proud, 20 deg draft, 0.4 click dimple."""
import math, os, sys
import numpy as np
from shapely.geometry import Polygon, Point, box as sbox
from shapely.ops import unary_union
from scipy import ndimage
HERE = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../round8/work'))
sys.path.insert(0, HERE)
EXTRAS = True
import sdf8 as S
_ssub = S.ssub

def _ss(a, b, k): return _ssub(a, b, max(k, 1.5))


# ------------------------------------------------------------------ frozen candidates (-> HANDOFF/constants.json)
K = dict(
    key_L=26.0, key_W=10.0, key_H=3.5, key_draft=20.0, dimple=0.4, sock_c=0.2,
    R_gen=6.0, R_nose=10.0, R_child=8.0, R_min=1.5, bed_chamfer=1.0, bed_chamfer_deg=40.0,
    run_x=45.0, run_w=30.0, run_nose=-88.0, run_tail=118.0, run_h0=16.0, belly=1.0,
    chair_m6_y=(-33.4, 54.5), spool_y=(16.0, 96.0),
    nut_top=6.0, washer_t=1.6, washer_d=20.0, nut_h=5.2, nut_af=10.0,
    spot_d=21.0, spot_depth=5.2, m6_bore=6.6,
    chin_gap=3.0, chin_depth={22: 34.0, 44: 44.0, 66: 54.0},
    boss_d=40.0, boss_proud=2.5, cone_h=3.0, plate=60.0, plate_t=8.0, skin=2.5, hole_saw=41.0,
    spine_w=40.0, spine_h=66.0, layers=(11.0, 22.0, 44.0), key_t_min=12.0, key_thick_add=5.5, key_len=62.0,
    foot_t=14.0, foot_h=90.0, foot_lobe_x=60.0, foot_screw_z=(-30.0, 0.0, 30.0), tack_w=-16.0, cb_d=12.5,
    domino={'A': -15.0, 'B': -7.5, 'C': 7.5, 'F': 15.0}, lane_neck=3.0, lane_head=5.0, lane_h=2.5, lane_w0=-28.0,
    rail_mouth=20.0, rail_head=30.0, rail_depth=7.0, rail_dove=5.0, rail_c=0.3,
    lock_slot_w=5.0, rubber_t=3.0, rubber_squeeze=0.5,
)
STACK_CODE = {0: (None, 'ABCF'), 11: ('A', 'BCF'), 22: ('B', 'CF'), 44: ('C', 'F'), 'foot': ('F', None)}   # (front key, rear sockets)
SCREW_LEN = {0: 16, 11: 25, 22: 35, 33: 50, 44: 60, 55: 70, 66: 80}                                     # M5 stack screw per depth


def chin_depth(o):
    """section depth at the seat edge for 2x hot bending under the hard stop (mech: Ff 1189.5 N per runner, lever o + 10,
    30 wide, 13.33 MPa) + 2 mm; never below 30. o 22/44/66 -> 36/45/54 (mech picked 34/44/54)."""
    if o <= 0: return 0.0
    h = math.sqrt(6 * 1189.5 * (o + 10) * 2 / (30 * 13.33))
    return float(max(30.0, math.ceil(h + 2.0)))


# ------------------------------------------------------------------ 2D SDF of a shapely polygon (raster + EDT, bilinear)
def sdf2(poly, res=0.2, pad=12.0, thick=False):
    x0, y0, x1, y1 = poly.bounds
    x0 -= pad; y0 -= pad; x1 += pad; y1 += pad
    nx, ny = int((x1 - x0) / res) + 2, int((y1 - y0) / res) + 2
    xs = x0 + res * np.arange(nx); ys = y0 + res * np.arange(ny)
    from matplotlib.path import Path
    inside = np.zeros((nx, ny), bool)
    X, Y = np.meshgrid(xs, ys, indexing='ij'); P = np.c_[X.ravel(), Y.ravel()]
    geoms = [poly] if poly.geom_type == 'Polygon' else list(poly.geoms)
    for g in geoms:
        m = Path(np.asarray(g.exterior.coords)).contains_points(P)
        for h in g.interiors: m &= ~Path(np.asarray(h.coords)).contains_points(P)
        inside |= m.reshape(nx, ny)
    din = ndimage.distance_transform_edt(inside) * res; dout = ndimage.distance_transform_edt(~inside) * res
    G = np.where(inside, -din + res / 2, dout - res / 2)
    if thick:                                   # local half-thickness: largest inscribed radius within 12 mm (for safe rounds)
        Tl = ndimage.maximum_filter(din, size=int(24 / res) | 1)

    def f(u, v):
        fu = np.clip((u - x0) / res, 0, nx - 1.001); fv = np.clip((v - y0) / res, 0, ny - 1.001)
        i = fu.astype(int); j = fv.astype(int); tu = fu - i; tv = fv - j
        d = (G[i, j] * (1 - tu) * (1 - tv) + G[i + 1, j] * tu * (1 - tv) + G[i, j + 1] * (1 - tu) * tv + G[i + 1, j + 1] * tu * tv)
        out = np.maximum(np.maximum(x0 - u, u - x1), np.maximum(y0 - v, v - y1))
        return np.where(out > 0, d + np.maximum(out, 0), d)
    if thick:
        def ft(u, v):
            fu = np.clip((u - x0) / res, 0, nx - 1.001).astype(int); fv = np.clip((v - y0) / res, 0, ny - 1.001).astype(int)
            return Tl[fu, fv]
        return f, ft
    return f


def soften(poly, r):
    """round every corner of a polygon by r (convex and concave)"""
    return poly.buffer(-r, join_style=1).buffer(2 * r, join_style=1).buffer(-r, join_style=1)


def rint(d1, d2, r):
    """rounded intersection of two (orthogonal) extrusions: every edge between them rounded r (r may be an array)"""
    a = d1 + r; b = d2 + r
    return np.hypot(np.maximum(a, 0), np.maximum(b, 0)) + np.minimum(np.maximum(a, b), 0) - r


def stadium2(L, W, cx=0.0, cy=0.0, vertical=False):
    """obround L long, W wide (fixed 2026-12-03: it was a W-wide box buffered by W/2, i.e. 2W wide)"""
    from shapely.geometry import LineString
    h = (L - W) / 2
    seg = LineString([(cx, cy - h), (cx, cy + h)]) if vertical else LineString([(cx - h, cy), (cx + h, cy)])
    return seg.buffer(W / 2, 48)


# ------------------------------------------------------------------ the kit key (pill), along a local axis
def pill_key(q, c, z0, H=None, grow=0.0, long_axis='x', dimple=True):
    """q: local points (N,3); key stands on the plane z = z0 and points +z; c = (cx, cy) centre. grow > 0 -> socket."""
    H = K['key_H'] if H is None else H
    p = q.copy()
    if long_axis == 'y': p[:, [0, 1]] = p[:, [1, 0]]; c = (c[1], c[0])
    rk = 1.5 if grow == 0 else 0.0                     # key edges R1.5 (sockets keep crisp concave corners)
    d = S.stadium_z(p, c, K['key_L'] + 2 * grow - 2 * rk, K['key_W'] + 2 * grow - 2 * rk, z0 - 3.0, z0 + H + grow - rk, K['key_draft']) - rk
    if dimple and grow == 0:     # the click bump (0.4 proud, R1.6) on both long flanks, half-way up
        yh = (K['key_W'] / 2 - (H / 2) * math.tan(math.radians(K['key_draft'])))
        for sgn in (1, -1):
            b = np.linalg.norm(p - np.array([c[0], c[1] + sgn * (yh - 1.2), z0 + H / 2]), axis=1) - 1.6
            d = S.smin(d, b, 0.6)
    return d


def teardrop_z(p, cx, cy, r, z0, z1, peak=(1.0, 0.0), cap=None):
    """vertical (z) hole with a 45 deg teardrop peak toward `peak` (xy unit), for parts printed with that direction up"""
    d = S.cyl_z(p, (cx, cy), r, z0, z1)
    u = (p[:, 0] - cx) * peak[0] + (p[:, 1] - cy) * peak[1]; v = -(p[:, 0] - cx) * peak[1] + (p[:, 1] - cy) * peak[0]
    tri = np.maximum(np.maximum((u + np.abs(v)) / math.sqrt(2) - r * math.sqrt(2) * 0.999, -u), np.maximum(z0 - p[:, 2], p[:, 2] - z1))
    if cap is not None: tri = np.maximum(tri, u - cap)               # flat roof (a short bridge) instead of the sharp peak
    return np.minimum(d, tri)


# ------------------------------------------------------------------ RUNNER (chair frame, one side)
def runner_profile(theta, o):
    """side profile (y, z) polygon. Bottom = seat plane (thicker toward the front at tilt), arched belly at 0 deg,
    chin below the seat-top line in front of the seat edge when o > 0, ski-tip up into the nose."""
    t = math.tan(math.radians(theta)); yn, yt, h0 = K['run_nose'], K['run_tail'], K['run_h0']
    zb = lambda y: -h0 - (yt - y) * t
    ye = -90.0 + o                                        # seat edge (chair y)
    yc = ye - K['chin_gap']                               # chin back face
    pts = [(yt, 0.0)]
    ys = np.linspace(yt, max(ye, yn + 30) if o > 0 else yn + 30, 120)
    for y in ys:
        z = zb(y)
        if theta == 0:                                    # arched belly between the spool lands (and nose side of the front land)
            a, b = K['spool_y'][0] + 24, K['spool_y'][1] - 24
            if a < y < b: z += K['belly'] * math.sin(math.pi * (y - a) / (b - a))
            a2 = max(ye, yn + 30) if o > 0 else yn + 30; b2 = K['spool_y'][0] - 24
            if o <= 0 and a2 < y < b2: z += K['belly'] * math.sin(math.pi * (y - a2) / (b2 - a2)) * 0.8
        pts.append((y, z))
    if o > 0:
        dep = max(chin_depth(o), -zb(ye) + 6.0)
        if theta > 0: dep = max(chin_depth(o), -zb(ye))
        pts += [(ye, zb(ye)), (yc, zb(ye)), (yc, -dep)]
        L = yc - yn
        # chin underside: flat for a third, then a long ski-tip up to the nose (<= 45 deg in the side view is not needed:
        # the runner prints on its side, the whole profile lies in the bed plane)
        pts += [(yc - 0.35 * L, -dep), (yn + 6, -min(10.0, dep)), (yn, -6.0)]
    else:
        # o <= 0: the nose is a ski-tip over the seat (lifts 5 mm over the front 30 mm)
        zf = zb(yn + 30)
        pts += [(yn + 8, zf + 5.0), (yn, min(-5.0, zf + 7.0))]
    pts += [(yn, 0.0)]
    P = Polygon(pts).buffer(0)
    P = P.buffer(-4.0, join_style=1).buffer(4.0, join_style=1)          # convex corners >= R4 (more where the rint edge round adds)
    P = P.buffer(8.0, join_style=1).buffer(-8.0, join_style=1)          # concave corners R8
    return P


def runner_window(theta, o, prof):
    if theta == 0: return None
    w = prof.buffer(-10, join_style=1).intersection(sbox(-500, -500, 500, -18))
    for y, hw in [(y, 14.0) for y in K['chair_m6_y']] + [(y, 22.0) for y in K['spool_y']]:
        w = w.difference(sbox(y - hw, -500, y + hw, 500))
    w = w.buffer(-6, join_style=1).buffer(6, join_style=1)
    w = w.buffer(-0.1)
    if w.is_empty: return None
    geoms = [w] if w.geom_type == 'Polygon' else list(w.geoms)
    geoms = [g for g in geoms if g.area > 300]
    if not geoms: return None
    return unary_union([soften(g, 6.0) for g in geoms])


def runner(theta=0.0, o=0.0, side=1, tail=None):
    """returns (f, bounds, meta). Built for side +1 (x > 0, inboard face x 30 = bed); side -1 is the mirror."""
    xc = K['run_x']; hw = K['run_w'] / 2; xb = xc - hw          # bed (inboard) face
    yn = K['run_nose']; yt = K['run_tail'] if tail is None else tail
    prof = runner_profile(theta, o)
    fP, fT = sdf2(prof, 0.2, thick=True)
    # plan: outboard nose round R15, inboard nose 45 deg teardrop (prints on the inboard face), tail round
    plan = Polygon([(xb, yn + 15), (xb + 15 - 15 * math.sqrt(0.5) * 0, yn), (xc + hw, yn), (xc + hw, yt), (xb, yt)])
    nose = Point(xc, yn + 15).buffer(15, 64).intersection(sbox(xc - 4, yn - 1, xc + hw + 1, yn + 15))
    pl = unary_union([sbox(xb, yn + 15, xc + hw, yt - 15), nose,
                      Polygon([(xb, yn + 15 + 0), (xc - 4, yn + 15 - (xc - 4 - xb)), (xc + 4, yn - 0.0001 + 1.5), (xc + 4, yn + 15)]),
                      Point(xc, yt - 15).buffer(15, 64).intersection(sbox(xb, yt - 15, xc + hw + 1, yt + 1)),
                      sbox(xb, yt - 15, xc, yt)]).buffer(0)
    pl = pl.union(sbox(xb - 7, yn - 0.5, xb + 0.5, yt + 0.5))                    # inboard extension (cut back to the bed: no round there)
    pl = soften(pl, 2.0)
    fQ = sdf2(pl, 0.2)
    win = runner_window(theta, o, prof)
    fW = sdf2(win, 0.2) if win is not None else None
    ye = -90.0 + o
    m6y, spy = K['chair_m6_y'], K['spool_y']
    zt_bot = lambda y: -K['run_h0'] - (yt - y) * math.tan(math.radians(theta))

    def f(P):
        q = P.copy()
        if side < 0: q[:, 0] = -q[:, 0]
        x, y, z = q[:, 0], q[:, 1], q[:, 2]
        dP = fP(y, z); dQ = fQ(x, y)
        r = np.where(y < ye - 3 + 10, K['R_nose'], K['R_gen']) if o > 0 else np.full(len(y), K['R_gen'])
        r = np.minimum(r, np.maximum(1.5, 0.88 * fT(y, z)))           # never more than the local half-thickness allows
        d = rint(dP, dQ, r)
        # bed face: planar cut at xb with a 1 mm 50 deg chamfer
        cut = xb - x
        ch = (cut * math.sin(math.radians(K['bed_chamfer_deg'])) + (np.maximum(dP, -50) + K['bed_chamfer']) * math.cos(math.radians(K['bed_chamfer_deg'])))
        d = np.maximum(d, np.maximum(cut, ch))
        if fW is not None:
            dw = fW(y, z)
            d = _ss(d, np.maximum(dw, np.abs(x - xc) - 40), 2.0)
        # pill keys up into the chair sockets (long axis x)
        for yy in m6y:
            d = S.smin(d, pill_key(q, (xc, yy), 0.0), 1.0)
        # chair M6: bore (teardrop toward +x = up in print), washer + nut side slot from the outboard face, 6 mm PETG over
        zt_n = -K['nut_top']; zb_n = zt_n - K['washer_t'] - K['nut_h']
        for yy in m6y:
            d = _ss(d, teardrop_z(q, xc, yy, K['m6_bore'] / 2, zb_n - 3, 8), 0.6)
            slot = np.maximum(np.maximum(np.abs(y - yy) - (K['washer_d'] / 2 + 0.3), np.maximum(z - zt_n, zb_n - z)),
                              np.maximum(xc - 10.6 - x, x - xc - hw - 5))
            ub = np.hypot(np.maximum(xc - x, 0), y - yy) - (K['washer_d'] / 2 + 0.3)        # round inner end
            slot = np.where(x < xc, np.maximum(ub, np.maximum(z - zt_n, zb_n - z)), slot)
            d = _ss(d, slot, 0.8)
        # spool stations: ISO 7380 M6 + O20 washer spot-faced flush in the top, bore, pill socket underneath
        for yy in spy:
            well = max(K['spot_depth'], -zt_bot(yy) - 9.8)        # tilt runners: a teardrop well so the bolt stays short
            d = _ss(d, teardrop_z(q, xc, yy, K['spot_d'] / 2, -well, 6, cap=12.0), 1.5)
            d = _ss(d, teardrop_z(q, xc, yy, K['m6_bore'] / 2, -200, 6), 0.5)
            zb_ = zt_bot(yy)
            sock = pill_key(np.c_[x, y, 2 * zb_ - z], (xc, yy), zb_, grow=K['sock_c'], dimple=False)
            d = _ss(d, sock, 0.6)
        # extras: tail pill zip slot (vertical), nose spare screw point (o <= 0) or a chin zip tunnel (o > 0)
        ytz = yt - 6.0
        zs = np.stack([x, y, z], -1)
        if EXTRAS: d = _ss(d, np.minimum(S.stadium_z(zs, (xc, ytz), 12.0, 4.5, -300, 10), teardrop_z(q, xc + 3.75, ytz, 2.25, -300, 10)), 1.2)
        if not EXTRAS: pass
        elif o > 0:
            yz = (ye - 3 + yn) / 2 + 4; zz = -0.55 * chin_depth(o) if theta == 0 else zt_bot(yz) * 0.5
            tq = np.stack([y, z, x], -1)
            d = _ss(d, S.stadium_z(tq, (yz, zz), 12.0, 4.5, xc - 40, xc + 40), 1.2)
        else:
            yy = yn + 26
            d = _ss(d, S.cyl_z(q, (xc, yy), 2.4, -300, 10), 0.6)
            d = _ss(d, teardrop_z(q, xc, yy, 4.8, -3.2, 10), 0.8)
        return d
    zmin = min(prof.bounds[1], -K['run_h0']) - 2
    b = (xb - 2, yn - 2, zmin - 2, xc + hw + 2, yt + 2, K['key_H'] + 2)
    if side < 0: b = (-b[3], b[1], b[2], -b[0], b[4], b[5])
    meta = dict(theta=theta, o=o, side=side, ye=ye, depth_at_edge=float(-prof.bounds[1]),
                section_at_edge=float(max(chin_depth(o), K['run_h0'] + (yt - ye) * math.tan(math.radians(theta))) if o > 0 else 0.0),
                prof=prof, window=win)
    return f, b, meta


# ------------------------------------------------------------------ SPOOL (car frame, at (X, Y))
def spool(X, Y, z_skin_in, z_top, key_axis='x'):
    """z_skin_in: underside of the seat skin over the plate (min); z_top: runner underside = boss top (hard stop)."""
    pz1 = z_skin_in - 0.3; pz0 = pz1 - K['plate_t']; rb = K['boss_d'] / 2 - 0.25

    def f(P):
        x, y, z = P[:, 0], P[:, 1], P[:, 2]
        q = np.stack([x - X, y - Y, z], -1)
        plan = np.hypot(np.maximum(np.abs(q[:, 0]) - 18, 0), np.maximum(np.abs(q[:, 1]) - 18, 0)) - 12
        plate = rint(plan, np.abs(z - (pz0 + pz1 - 3) / 2) - (K['plate_t'] + 3) / 2, 2.5)            # top edges R2.5 ...
        ch = (pz0 - z) * math.sin(math.radians(40)) + (np.maximum(plan, -50) + 1.0) * math.cos(math.radians(40))
        plate = np.maximum(plate, np.maximum(pz0 - z, ch))                                             # ... flat bed + chamfer
        rr = np.hypot(q[:, 0], q[:, 1])
        cone = np.maximum(rr - (rb + K['cone_h']) + (z - pz1), np.maximum(pz1 - 1 - z, z - (pz1 + K['cone_h'])))
        boss = S.cyl_z(P, (X, Y), rb, pz1 - 1, z_top)
        d = S.smin(S.smin(plate, cone * 0.7071, 1.0), boss, 1.5)
        d = np.maximum(d, np.where((rr > rb - 2.0) & (z > z_top - 2.0), np.hypot(rr - (rb - 2.0), z - (z_top - 2.0)) - 2.0, -1e9))   # R2 boss top edge
        d = S.smin(d, pill_key(P, (X, Y), z_top, long_axis=key_axis), 0.8)
        d = _ss(d, S.cyl_z(P, (X, Y), K['m6_bore'] / 2, pz0 - 5, z_top + 10), 0.5)
        # hex nut pocket in the plate underside (hidden), nut flush
        a = np.arctan2(q[:, 1], q[:, 0]); hexr = (K['nut_af'] / 2 + 0.15) / np.cos(((a + np.pi / 6) % (np.pi / 3)) - np.pi / 6)
        d = _ssub(d, np.maximum(rr - hexr, np.maximum(pz0 - 1 - z, z - (pz0 + K['nut_h']))), 0.3)   # at the bed: no mouth round
        return d
    b = (X - 31, Y - 31, pz0 - 1, X + 31, Y + 31, z_top + K['key_H'] + 1)
    return f, b, dict(pz0=pz0, pz1=pz1)


# ------------------------------------------------------------------ BACK SPINE (stack frame: u = toward the seat back, v = x, w = up)
def spine_outline():
    return stadium2(K['spine_h'], K['spine_w'], vertical=True)


def foot_outline():
    h, w, lx = K['foot_h'], 2 * K['foot_lobe_x'] + 30, K['foot_lobe_x']
    lob = lambda x: stadium2(h, 30, cx=x, vertical=True)
    waist = sbox(-lx, -h / 2 + 18, lx, h / 2 - 18)
    s = unary_union([lob(-lx), lob(lx), waist, spine_outline()])
    return soften(s, 10.0)


_SP = {}


def _o(name, fn):
    if name not in _SP: _SP[name] = fn()
    return _SP[name]


def slab(q, f2, u0, u1, r):
    """outline f2(v, w) extruded along u (u0..u1), edges rounded r"""
    return rint(f2(q[:, 1], q[:, 2]), np.abs(q[:, 0] - (u0 + u1) / 2) - (u1 - u0) / 2, r)


def domino(q, face_u, which, keys):
    """D-cm-036 (stacking counts as a pinch): layers join by SLIDING DOWN on vertical dovetail lanes, like the chair over
    the key, so the mating faces never close on each other. Front faces carry ONE tongue (its lane = the part's code),
    rear faces carry grooves open at the top and closed at the bottom (w -28: the stop is inside the groove).
    Lanes v -15 / -7.5 / 7.5 / 15 (A/B/C/F). keys=True: tongue on the face u = face_u pointing -u; keys=False: grooves
    cut from the face u = face_u into -u. A 0.4 click bump near the tongue's bottom end."""
    d = np.full(len(q), 1e9)
    if not which: return d
    u, v, w = q[:, 0], q[:, 1], q[:, 2]
    out = face_u - u
    for k in which:
        cv = K['domino'][k]
        g = 0.0 if keys else K['sock_c']
        hw = K['lane_neck'] / 2 + g + np.clip(out, 0, K['lane_h']) * (K['lane_head'] - K['lane_neck']) / (2 * K['lane_h'])
        rt = 0.6 if keys else 0.0
        a = np.abs(v - cv) - hw + rt
        bb = np.maximum(-out - (3.0 if keys else 0.01), out - K['lane_h'] - g) + rt
        c = K['lane_w0'] - g - w + rt
        Qm = np.stack([a, bb, c], -1)
        dl = np.linalg.norm(np.maximum(Qm, 0), axis=1) + np.minimum(Qm.max(1), 0) - rt
        if keys:
            bump = np.linalg.norm(np.stack([v - cv - (K['lane_neck'] / 2 + 0.3), out - 1.2, w - (K['lane_w0'] + 6)], -1), axis=1) - 0.7
            dl = np.minimum(dl, bump)
        d = np.minimum(d, dl)
    return d


def layer(t):
    """layer t thick, front face u 0 (toward the chair), rear face u t. Front sockets per STACK_CODE, rear key."""
    fS = _o('spine', lambda: sdf2(spine_outline(), 0.2))
    front, rear = STACK_CODE[int(t)]

    def f(q):
        d = slab(q, fS, 0.0, t, 1.5)
        d = S.smin(d, np.maximum(domino(q, 0.0, front, True), fS(q[:, 1], q[:, 2]) + 1.5), 0.6)
        d = _ssub(d, domino(q, t, rear, False), 0.5)                              # sockets: crisp, hidden when stacked
        p = np.stack([q[:, 1], q[:, 2], q[:, 0]], -1)
        d = _ss(d, S.cyl_z(p, (0, 0), 2.75, -5, t + 5), 0.6)                    # stack screw clearance
        d = _ss(d, S.cyl_z(p, (0, K['tack_w']), 2.6, -5, t + 5), 0.6)           # tack screw clearance
        return d
    b = (-2, -K['spine_w'] / 2 - 2, -K['spine_h'] / 2 - 2, t + K['key_H'] + 2, K['spine_w'] / 2 + 2, K['spine_h'] / 2 + 2)
    return f, b


def foot():
    fF = _o('foot', lambda: sdf2(foot_outline(), 0.2))
    T = K['foot_t']

    def f(q):
        p = np.stack([q[:, 1], q[:, 2], q[:, 0]], -1)
        # front edges R8 (child / cockpit side), rear (seat-back) edges R2 + flat
        fo = fF(q[:, 1], q[:, 2])
        d = rint(fo, np.abs(q[:, 0] - (T + 4) / 2) - (T + 4) / 2, K['R_child'] * 0.75)      # front edges R6, rear extended ...
        ch = (q[:, 0] - T) * math.sin(math.radians(40)) + (np.maximum(fo, -50) + 1.0) * math.cos(math.radians(40))
        d = np.maximum(d, np.maximum(q[:, 0] - T, ch))                                         # ... cut flat (bed) + 1 mm chamfer
        d = S.smin(d, np.maximum(domino(q, 0.0, 'F', True), _o('spine', lambda: sdf2(spine_outline(), 0.2))(q[:, 1], q[:, 2]) + 1.5), 0.6)
        # stack screw: blind hole + captive M5 nut (inserted from the front, under the last layer)
        d = _ss(d, S.cyl_z(p, (0, 0), 2.6, -5, T - 2.0), 0.5)
        rr = np.hypot(p[:, 0], p[:, 1]); a = np.arctan2(p[:, 1], p[:, 0])
        hexr = (4.05 + 0.1) / np.cos(((a + np.pi / 6) % (np.pi / 3)) - np.pi / 6)
        d = _ss(d, np.maximum(rr - hexr, np.maximum(1.5 - p[:, 2], p[:, 2] - 6.0)), 0.3)
        d = _ss(d, S.cyl_z(p, (0, K['tack_w']), 2.6, -5, T - 3.0), 0.5)                  # tack screw clearance ...
        d = _ss(d, S.cyl_z(p, (0, K['tack_w']), 2.0, -5, T + 5), 0.5)                    # ... Ø4.0 last 3 mm: threads bite, captive
        # 4 x 4.5 self-tappers, countersunk heads in 0.5 mm spot-faces; 2 vertical pill zip slots (one per lobe)
        for x in (-K['foot_lobe_x'], K['foot_lobe_x']):
            for zz in (K['foot_screw_z'] if EXTRAS else (-30.0, 30.0)):
                d = _ss(d, S.cyl_z(p, (x, zz), 2.4, -5, T + 5), 0.4)
                cs = np.hypot(p[:, 0] - x, p[:, 1] - zz) - (4.9 - np.maximum(p[:, 2] - 0.5, 0))   # 90 deg countersink below a spot-face
                d = _ss(d, np.maximum(cs, np.maximum(-5 - p[:, 2], p[:, 2] - 3.4)), 0.4)
                d = _ss(d, S.cyl_z(p, (x, zz), 5.6, -5, 0.5), 0.6)
            # vertical pill zip slot through the lobe (12 along x, 4.5 along u), between the two screws
        for x in ((-47.0, 47.0) if EXTRAS else ()):
            zslot = np.hypot(np.maximum(np.abs(q[:, 1] - x) - 1.75, 0), q[:, 0] - T / 2) - 2.25
            roof = np.maximum((T / 2 - q[:, 0]) * 0.7071 + (np.abs(q[:, 1] - x) - 1.75) * 0.7071 - 2.25 * 1.0, q[:, 0] - T / 2)   # 45 deg roof (print up = -u)
            zslot = np.minimum(zslot, np.maximum(roof, np.abs(q[:, 1] - x) - 4.0))
            d = _ss(d, zslot, 1.2)
        return d
    hw = K['foot_lobe_x'] + 15 + 2
    b = (-2, -hw, -K['foot_h'] / 2 - 2, T + 2, hw, K['foot_h'] / 2 + 2)
    return f, b


def key_back(theta, rp_u, rp_w, thick=False):
    """the back key in the stack frame (u toward the seat back, rear face u = 0 at the TOP is the reference).
    rp(w) = u of the chair's rear plane at height w (the key's front face hugs it): rp_u + w * rp_w (chair leans back).
    Tongue (dovetail) forward of the rear plane by the rail depth. Returns (f, b, info)."""
    fS = _o('spine', lambda: sdf2(spine_outline(), 0.2))
    tmin = K['key_t_min'] + (K['key_thick_add'] if thick else 0.0)
    H = K['spine_h']
    # key body between the chair rear plane (front, u = rp(w)) and the rear face u = 0; thickness at the top = tmin
    # rp(w) is negative (in front of the rear face). rp at top: -tmin.
    c0 = -tmin - rp_w * (H / 2)                                    # so that rp(+H/2) = -tmin
    rp = lambda w: c0 + rp_w * w

    def f(q):
        u, v, w = q[:, 0], q[:, 1], q[:, 2]
        outl = fS(v, w)
        body = rint(outl, np.maximum(rp(w) - u, u - 0.0), 1.5)
        # dovetail tongue into the rail: neck (mouth 20 - 2c) then 45 deg flare to the head (30 - 2c), depth 7 - c
        lean = math.atan(rp_w)
        dn = (rp(w) - u) * math.cos(lean)                         # depth into the rail, square to the (tilted) rail face
        hw = np.where(dn < K['rail_dove'] - (K['rail_head'] - K['rail_mouth']) / 2, K['rail_mouth'] / 2,
                      K['rail_mouth'] / 2 + (dn - (K['rail_dove'] - (K['rail_head'] - K['rail_mouth']) / 2)))
        hw = np.minimum(hw, K['rail_head'] / 2) - K['rail_c']
        rt = 1.5                                                 # tongue edges R1.5
        qa = np.abs(v) - hw + rt; qb = np.maximum(-dn - 0.5, dn - (K['rail_depth'] - K['rail_c'])) + rt; qc = np.abs(w) - K['key_len'] / 2 + rt
        Q = np.stack([qa, qb, qc], -1)
        tong = np.linalg.norm(np.maximum(Q, 0), axis=1) + np.minimum(Q.max(1), 0) - rt
        d = S.smin(body, tong, 0.8)
        d = _ssub(d, domino(q, 0.0, 'ABCF', False), 0.5)
        p = np.stack([v, w, u], -1)
        # stack screw: head seat 6 mm in front of the rear face, counterbore from the tongue face
        for ww in (0.0, K['tack_w']):                     # stack screw (w 0) and tack screw (w -16): head seat 6 mm in front of the rear face
            d = _ss(d, S.cyl_z(p, (0, ww), 2.75, -6.0, 5), 0.5)
            d = _ss(d, S.cyl_z(p, (0, ww), K['cb_d'] / 2, -200, -6.0), 0.6)
        # front-lock M5 nut, captive in the tongue face, 20 mm above the centre
        rr = np.hypot(p[:, 0], p[:, 1] - 20); a = np.arctan2(p[:, 1] - 20, p[:, 0])
        hexr = (4.05 + 0.1) / np.cos(((a + np.pi / 6) % (np.pi / 3)) - np.pi / 6)
        tip = rp(20.0) - (K['rail_depth'] - K['rail_c'])
        d = _ss(d, np.maximum(rr - hexr, np.maximum(tip - 1 - u, u - (tip + 4.4))), 0.3)
        d = _ss(d, S.cyl_z(p, (0, 20), 2.6, tip - 1, tip + 12), 0.3)
        return d
    umin = rp(-H / 2) - K['rail_depth'] - 2
    b = (umin - 1, -K['spine_w'] / 2 - 2, -K['key_len'] / 2 - 2, K['key_H'] + 2, K['spine_w'] / 2 + 2, max(H, K['key_len']) / 2 + 2)
    t_bot = -rp(-H / 2)
    return f, b, dict(t_top=tmin, t_bot=round(float(t_bot), 1), t_mid=round(float(-rp(0)), 1))


def build(f, b, h=0.6, margin=4.0):
    """SDF -> padded grid -> marching cubes (skimage) -> watertight trimesh. (manifold level_set segfaulted on grids
    above ~2 M voxels in this venv; marching cubes on the same grid is closed by the positive border.)"""
    import trimesh
    from skimage.measure import marching_cubes
    pad = 2 * h + margin                          # never let a part touch the sampling box (a flat clipped face)
    lo = np.asarray(b[:3], float) - pad; hi = np.asarray(b[3:], float) + pad
    n = np.ceil((hi - lo) / h).astype(int) + 1
    ax = [lo[i] + h * np.arange(n[i]) for i in range(3)]
    V = np.empty(n[0] * n[1] * n[2], np.float32)
    G0 = np.stack(np.meshgrid(ax[1], ax[2], indexing='ij'), -1).reshape(-1, 2)
    k = len(G0)
    for i in range(n[0]):
        P = np.c_[np.full(k, ax[0][i]), G0]
        V[i * k:(i + 1) * k] = np.clip(np.nan_to_num(f(P), nan=50.0, posinf=50.0, neginf=-50.0), -50, 50)
    V = V.reshape(n)
    V[0], V[-1], V[:, 0], V[:, -1], V[:, :, 0], V[:, :, -1] = h, h, h, h, h, h
    V = np.where(np.abs(V) < 1e-4, np.float32(1e-4), V)          # no grid value exactly on the level (degenerate faces)
    v, fc, _, _ = marching_cubes(V, 0.0, spacing=(h, h, h))
    m = trimesh.Trimesh(v + lo, fc, process=True)
    m.update_faces(m.nondegenerate_faces(height=1e-9)); m.update_faces(m.unique_faces()); m.remove_unreferenced_vertices()
    if m.volume < 0: m.invert()
    return m


if __name__ == '__main__':
    import time, trimesh
    out = os.path.join(HERE, 'smoke'); os.makedirs(out, exist_ok=True)
    for nm, (f, b) in {'runner_0_0': runner(0, 0, 1)[:2], 'runner_0_66': runner(0, 66, 1)[:2], 'runner_30_0': runner(30, 0, 1)[:2],
                      'spool': spool(45, 0, -20, -10)[:2], 'layer22': layer(22), 'foot': foot(), 'key10': key_back(10, 0, 0.268)[:2]}.items():
        if len(sys.argv) > 1 and nm not in sys.argv[1:]: continue
        t = time.time(); m = build(f, b, 0.6); m.export(os.path.join(out, nm + '.stl'))
        print(nm, len(m.faces), 'watertight', m.is_watertight, 'vol', round(m.volume), round(time.time() - t, 1), 's')
