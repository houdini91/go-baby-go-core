#!/usr/bin/env python3
"""carmount round 9 (D-cm-041 HINGE joint + lead additions: 3 stations, extras): APPROXIMATE smooth concept meshes (SDF, sdf8).
Chair frame as kit8: mm, z up, -y front, chair underside z 0. Runner frame = chair frame with the chair at station S0.

Runner (one per side, side +1 built, x 30..60 body):
  * nose = station rack y -150..-62: inner ear 6.5..14.4 | slot 14.4..30 | tongue 30..60 | slot 60..75.6 | outer ear 75.6..85.6
    3 pins M6x80 + nyloc (head pocket in the inner ear, nyloc hex pocket in the outer ear) at y -76 / -101 / -126 (S0/S1/S2,
    chair 0 / 25 / 50 mm forward), z -8. All three pins always fitted: no open holes, both runners offer the same stations.
  * 30 deg relief valley in the tongue top ahead of every pin (chair front dips when it swings), <= 9 deep (< 10: no trap).
  * hold-open holes O5.3 through the outer ear at (pin - 8.5, -8) per station (F4, M5 pin through ear + cheek at 30 deg).
  * rear: per station a latch notch in the INBOARD face (4 deep) + M6 lock bore with nut + washer side slot from outboard
    at y 54.5 / 29.5 / 4.5 (nut always fitted: an unused bore is a 7.6 mm blind dimple, < 10).
  * spools: front y -40 (was 16: moved clear of the lock stations), rear 96. Runner 20 tall at 0 deg (was 16: R11 hook).
  * extras: outboard tail flange (zip pill 8x3 + O4.5 countersunk spare screw), tail zip slot, chin zip tunnel.
Chair mods (purple): hook cheeks 15 wide (x 15..29.4 / 60.6..75) R11 about the pin, mouth down (6.4 throat 4 mm, flare 12);
  outer skirt x 87.6..90.6 and centre fin x +-3, pin to pin+80 (F5) with strap slots; inboard latch housing x 13..29.6,
  y 42..67 with a 12x5 release/flag window in the seat pan; U-rail 20x7 (F2); rear M6 counterbores only.
Pawl (orange) + red flag (mark): slides -x by 5.5 to release; red shows in the window only when unlatched (F3)."""
import math, os, sys
import numpy as np
from shapely.geometry import Polygon, Point, box as sbox
from shapely.ops import unary_union
HERE = os.path.dirname(os.path.abspath(__file__))
R8W = os.path.abspath(os.path.join(HERE, '../../round8/work'))
sys.path.insert(0, R8W)
import kit8 as KT
import sdf8 as S
K = KT.K
K.update(run_h0=20.0, run_nose=-150.0, spool_y=(-40.0, 96.0), chair_m6_y=(54.5, 29.5, 4.5), rail_head=20.0, rail_mouth=20.0)
H9 = dict(pin_y=(-76.0, -101.0, -126.0), pin_z=-8.0, pin_d=6.0, pin_bore=6.4, step=25.0, lock_y0=54.5,
          ear_in=(6.5, 14.4), slot_in=(14.4, 30.0), slot_out=(60.0, 75.6), ear_out=(75.6, 85.6), rack_y=(-150.0, -62.0),
          cheek_x=((15.0, 29.4), (60.6, 75.0)), cheek_R=11.0, throat=6.4, throat_len=4.0, flare=12.0,
          skirt_x=(87.6, 90.6), fin_x=3.0, skirt_len=80.0, skirt_bot=-18.0,
          hold_r=8.5, hold_d=5.3, hold_deg=30.0,
          latch_x=(13.0, 29.6), latch_y=(42.0, 67.0), latch_z=-15.0, notch=(4.0, 12.0, -5.0, -12.0), pawl_travel=5.5,
          window=(12.0, 5.0, 19.5), valley_len=16.0, valley_depth=9.0)
_ss = lambda a, b, k: S.ssub(a, b, max(k, 1.2))


def locks():
    return [H9['lock_y0'] - H9['step'] * s for s in range(3)]


def profile9(theta, o0):
    """runner side profile: seat-parallel bottom, chin at the seat edge (sized for the S2 overhang o0 + 50), deep rack nose"""
    t = math.tan(math.radians(theta)); yn, yt, h0 = K['run_nose'], K['run_tail'], K['run_h0']
    zb = lambda y: -h0 - (yt - y) * t
    ye = -90.0 + o0
    pts = [(yt, 0.0)]
    if ye > yn + 20:                                   # seat edge under the runner: chin there
        dep = max(KT.chin_depth(o0 + 50.0), -zb(ye) + 6.0)
        for y in np.linspace(yt, ye, 80): pts.append((y, zb(y)))
        yc = ye - K['chin_gap']
        L = yc - yn
        pts += [(yc, zb(ye)), (yc, -dep), (yc - 0.4 * L, -dep), (yn + 16, -max(26.0, -zb(yn + 16) if theta else 26.0)), (yn, -18.0)]
    else:                                              # whole runner on the seat
        for y in np.linspace(yt, yn + 24, 80): pts.append((y, zb(y)))
        pts += [(yn + 6, zb(yn + 24) + 4), (yn, -12.0)]
    pts += [(yn, 0.0)]
    P = Polygon(pts).buffer(0)
    P = P.buffer(-5.0, join_style=1).buffer(5.0, join_style=1).buffer(8.0, join_style=1).buffer(-8.0, join_style=1)
    return P


def runner9(theta=0.0, o0=10.0, side=1):
    xc = K['run_x']; hw = K['run_w'] / 2; xb = xc - hw
    yn, yt = K['run_nose'], K['run_tail']
    prof = profile9(theta, o0)
    fP, fT = KT.sdf2(prof, 0.25, thick=True)
    r0, r1 = H9['rack_y']
    body = unary_union([sbox(xb, yn + 12, xc + hw, yt - 15), Point(xc, yt - 15).buffer(15, 64).intersection(sbox(xb, yt - 15, xc + hw, yt + 1)),
                        sbox(H9['ear_in'][0], yn, H9['ear_out'][1], r1)])
    pl = KT.soften(body.buffer(0), 6.0)
    fQ = KT.sdf2(pl, 0.25)
    win = None
    if theta > 0:
        w = prof.buffer(-10, join_style=1).intersection(sbox(-40, -500, 500, -22))
        for y, hw_ in [(y, 15.0) for y in locks()] + [(y, 22.0) for y in K['spool_y']]:
            w = w.difference(sbox(y - hw_, -500, y + hw_, 500))
        w = w.buffer(-6, join_style=1).buffer(6, join_style=1)
        g = [w] if w.geom_type == 'Polygon' else list(w.geoms)
        g = [a for a in g if a.area > 300]
        if g: win = unary_union([KT.soften(a, 6.0) for a in g])
    fW = KT.sdf2(win, 0.25) if win is not None else None
    zt_bot = lambda y: -K['run_h0'] - (yt - y) * math.tan(math.radians(theta))
    pz = H9['pin_z']

    def f(Pt):
        q = Pt.copy()
        if side < 0: q[:, 0] = -q[:, 0]
        x, y, z = q[:, 0], q[:, 1], q[:, 2]
        dP = fP(y, z); dQ = fQ(x, y)
        r = np.minimum(np.full(len(y), K['R_gen']), np.maximum(1.5, 0.88 * fT(y, z)))
        r = np.where(y < r1, np.minimum(r, 3.0), r)
        d = KT.rint(dP, dQ, r)
        if fW is not None:
            d = _ss(d, np.maximum(fW(y, z), np.abs(x - xc) - 40), 2.0)
        # rack: the two cheek slots (open on top; through where the runner sits on the seat, floor at -21 in the chin)
        for a, b in (H9['slot_in'], H9['slot_out']):
            sl = np.maximum(np.maximum(a - x, x - b), np.maximum(np.maximum(r0 + 10 - y, y - (r1 + 0.5)), np.maximum(-21.0 - z, z - 30)))
            d = _ss(d, sl, 1.5)
        for py in H9['pin_y']:
            # pin bore along x through ears + tongue, head pocket inner ear, nyloc hex pocket outer ear
            rr = np.hypot(y - py, z - pz)
            d = _ss(d, np.maximum(rr - H9['pin_bore'] / 2, np.abs(x - 46) - 45), 0.5)
            d = _ss(d, np.maximum(rr - 6.0, np.maximum(x - (H9['ear_in'][0] + 3.6), H9['ear_in'][0] - 5 - x)), 0.6)
            a = np.arctan2(z - pz, y - py); hexr = (5.0 + 0.15) / np.cos(((a + np.pi / 6) % (np.pi / 3)) - np.pi / 6)
            d = _ss(d, np.maximum(rr - hexr, np.maximum(H9['ear_out'][1] - 8.0 - x, x - H9['ear_out'][1] - 5)), 0.3)
            # 30 deg relief valley in the tongue top ahead of the pin (chair front dips on the swing)
            dy = py - y
            val = np.maximum(np.maximum(-dy, dy - H9['valley_len']), (-0.5625 * np.clip(dy, 0, None)) - z)
            val = np.maximum(val, np.maximum(H9['slot_in'][1] - 1 - x, x - H9['slot_out'][0] - 1))
            d = _ss(d, val, 2.0)
            # hold-open hole O5.3 through the outer ear
            d = _ss(d, np.maximum(np.hypot(y - (py - H9['hold_r']), z - pz) - H9['hold_d'] / 2, np.abs(x - 80.6) - 8), 0.4)
        # rear stations: inboard latch notch + M6 lock bore + nut/washer side slot from outboard (nut always fitted)
        n_dep, n_len, n_z0, n_z1 = H9['notch']
        for ly in locks():
            nb = np.maximum(np.maximum(xb - 1 - x, x - (xb + n_dep)), np.maximum(np.abs(y - ly) - n_len / 2, np.maximum(z - n_z0, n_z1 - z)))
            d = _ss(d, nb, 1.0)
            d = _ss(d, S.cyl_z(q, (xc, ly), K['m6_bore'] / 2, -18, 8), 0.6)
            zt_n = -K['nut_top']; zb_n = zt_n - K['washer_t'] - K['nut_h']
            slot = np.maximum(np.maximum(np.abs(y - ly) - (K['washer_d'] / 2 + 0.3), np.maximum(z - zt_n, zb_n - z)), np.maximum(xc - x, x - xc - hw - 5))
            ub = np.hypot(np.maximum(xc - x, 0), y - ly) - (K['washer_d'] / 2 + 0.3)
            slot = np.where(x < xc, np.maximum(ub, np.maximum(z - zt_n, zb_n - z)), slot)
            d = _ss(d, slot, 0.8)
        # spool stations (ISO 7380 + washer flush) + pill socket underneath
        for yy in K['spool_y']:
            well = max(K['spot_depth'], -zt_bot(yy) - 9.8)
            d = _ss(d, KT.teardrop_z(q, xc, yy, K['spot_d'] / 2, -well, 6, cap=12.0), 1.5)
            d = _ss(d, KT.teardrop_z(q, xc, yy, K['m6_bore'] / 2, -300, 6), 0.5)
            zb_ = zt_bot(yy)
            sock = KT.pill_key(np.c_[x, y, 2 * zb_ - z], (xc, yy), zb_, grow=K['sock_c'], dimple=False)
            d = _ss(d, sock, 0.6)
        # extras: outboard tail flange (z -20..-14, y 74..116) with a zip pill 8x3 and a O4.5 countersunk spare screw
        zf0 = zt_bot(95.0)
        fl = np.maximum(KT.rint(np.hypot(np.maximum(np.abs(y - 95) - 15, 0), np.maximum(x - 70, 0)) - 6 + np.where(x < 60, -50, 0) * 0,
                                np.abs(z - (zf0 + 3)) - 3, 1.5), xc - x)
        d = S.smin(d, fl, 2.0)
        d = _ss(d, S.stadium_z(np.stack([x, y, z], -1), (70.5, 84.0), 8.0, 3.0, zf0 - 5, zf0 + 12), 0.8)
        d = _ss(d, S.cyl_z(q, (70.0, 104.0), 2.3, zf0 - 5, zf0 + 12), 0.4)
        cs = np.hypot(x - 70.0, y - 104.0) - (2.3 + np.maximum(z - (zf0 + 6 - 2.4), 0))
        d = _ss(d, np.maximum(cs, np.maximum(zf0 + 2 - z, z - (zf0 + 7))), 0.4)
        ytz = yt - 6.0
        d = _ss(d, S.stadium_z(np.stack([x, y, z], -1), (xc, ytz), 12.0, 4.5, -400, 10), 1.2)
        return d
    zmin = prof.bounds[1] - 2
    b = (H9['ear_in'][0] - 2, yn - 2, zmin - 2, H9['ear_out'][1] + 2, yt + 2, 4)
    if side < 0: b = (-b[3], b[1], b[2], -b[0], b[4], b[5])
    return f, b, dict(prof=prof, ye=-90 + o0)


# ------------------------------------------------------------------ chair-side parts (chair frame, side +1; mirror for -1)
def cheeks(side=1, station_pin=-76.0):
    """two hook cheeks + skirt + centre fin + latch housing, one side. Purple chair change (car-ready base)."""
    pz = H9['pin_z']; R = H9['cheek_R']

    def f(Pt):
        q = Pt.copy()
        if side < 0: q[:, 0] = -q[:, 0]
        x, y, z = q[:, 0], q[:, 1], q[:, 2]
        py = station_pin
        d = np.full(len(x), 1e9)
        for a, b in H9['cheek_x']:
            disk = np.hypot(y - py, z - pz) - R
            up = np.maximum(np.abs(y - py) - R, np.maximum(pz - z, z - 2.0))
            side2 = KT.rint(np.minimum(disk, up), np.abs(x - (a + b) / 2) - (b - a) / 2, 1.5)
            # hook throat: 6.4 for 4 mm below the pin, then a flare to 12 at the bottom (mouth down)
            dz = pz - z
            wth = np.where(dz < H9['throat_len'] + 3.2, H9['throat'] / 2, H9['throat'] / 2 + (dz - H9['throat_len'] - 3.2) * 1.2)
            thr = np.maximum(np.abs(y - py) - np.minimum(wth, H9['flare'] / 2), np.maximum(z - pz, -40 - z))
            thr = np.minimum(thr, np.hypot(y - py, z - pz) - 3.25)
            c = _ss(side2, np.maximum(thr, np.abs(x - (a + b) / 2) - 20), 0.6)
            # hold-open hole on the outer cheek: at pin + R(30 deg) back of (-8.5, 0) -> chair-frame position
            if a > 50:
                ang = math.radians(-H9['hold_deg'])
                hy, hz = -H9['hold_r'] * math.cos(ang), -H9['hold_r'] * math.sin(ang)
                c = _ss(c, np.maximum(np.hypot(y - (py + hy), z - (pz + hz)) - H9['hold_d'] / 2, np.abs(x - (a + b) / 2) - 20), 0.4)
            d = np.minimum(d, c)
        # outer skirt + centre fin (F5): thin walls pin..pin+80, bottom -18, rounded; 2 strap slots in the skirt
        y0, y1 = py - 2, py + H9['skirt_len']
        for xa, xb_ in (H9['skirt_x'], (-0.01, H9['fin_x'])):
            sk = np.maximum(KT.rint(np.hypot(np.maximum(np.abs(y - (y0 + y1) / 2) - (y1 - y0) / 2 + 8, 0),
                                             np.maximum(-(z - H9['skirt_bot']) - 0 + 0, 0)) * 0 + np.maximum(np.abs(y - (y0 + y1) / 2) - (y1 - y0) / 2, np.maximum(H9['skirt_bot'] - z, z - 1.0)),
                                    np.abs(x - (xa + xb_) / 2) - (xb_ - xa) / 2, 1.2), 0 * x - 1)
            if xa > 50:
                for sy in (py + 30, py + 58):
                    sk = _ss(sk, np.maximum(np.hypot(np.maximum(np.abs(y - sy) - 2.5, 0), z + 11) - 1.5 - 0.0, np.abs(x - (xa + xb_) / 2) - 5), 0.6)
            d = np.minimum(d, sk)
        # latch housing (inboard of the runner at the lock station) with a pawl channel
        (lx0, lx1), (ly0, ly1) = H9['latch_x'], H9['latch_y']
        ly = (ly0 + ly1) / 2 + (py + 76.0)
        hb = S.rbox(q, ((lx0 + lx1) / 2, ly, (H9['latch_z'] + 1) / 2), ((lx1 - lx0) / 2, (ly1 - ly0) / 2, (1 - H9['latch_z']) / 2), 3.0)
        ch = S.rbox(q, ((lx0 + lx1) / 2 + 3, ly, -7.5), ((lx1 - lx0) / 2 + 3, 6.2, 3.7), 0.8)
        hb = _ss(hb, ch, 0.6)
        wl, ww, wx = H9['window']
        hb = _ss(hb, S.stadium_z(np.stack([x, y, z], -1), (wx, ly), wl, ww, -4.5, 40) if False else np.maximum(np.hypot(np.maximum(np.abs(y - ly) - (wl - ww) / 2, 0), x - wx) - ww / 2, z + 4.5), 0.6)
        d = np.minimum(d, hb)
        return d
    b = (-4, station_pin - 14, -22, 92, station_pin + 150, 3)
    if side < 0: b = (-b[3], b[1], b[2], -b[0], b[4], b[5])
    return f, b


def pawl(side=1, open_=False, station_pin=-76.0):
    """latch pawl: 6 x 12 bar in the housing channel, tip into the runner notch (45 deg lead-in underneath),
    45 deg cam under the window (push the 4 mm key down = release). Returns (f_body, f_flag, bounds)."""
    dx = -H9['pawl_travel'] if open_ else 0.0
    ly = 54.5 + (station_pin + 76.0)

    def body(Pt):
        q = Pt.copy()
        if side < 0: q[:, 0] = -q[:, 0]
        x = q[:, 0] - dx; y, z = q[:, 1], q[:, 2]
        d = S.rbox(np.c_[x, y, z], (25.0, ly, -7.5), (8.5, 6.0, 3.5), 1.0)
        lead = (x - 30.5) * 0.7071 + (-11.0 - z) * -0.7071 * -1
        d = np.maximum(d, (x - 33.5) * 0.7071 - (z + 4.0) * 0.7071 - 0.0)
        return d

    def flag(Pt):
        q = Pt.copy()
        if side < 0: q[:, 0] = -q[:, 0]
        x = q[:, 0] - dx; y, z = q[:, 1], q[:, 2]
        return S.rbox(np.c_[x, y, z], (25.5, ly, -4.2), (2.8, 5.0, 0.45), 0.3)
    b = (8, ly - 8, -13, 36, ly + 8, -1)
    if side < 0: b = (-b[3], b[1], b[2], -b[0], b[4], b[5])
    return body, flag, b


_layer8 = KT.layer


def layer9(t):
    """layer t with a side-to-side zip pill slot (8 x 3) through v at w +22 (clear of the screws and lanes)"""
    f0, b = _layer8(t)

    def f(q):
        d = f0(q)
        p = np.stack([q[:, 0], q[:, 2], q[:, 1]], -1)            # slot axis = v
        if t >= 11:
            d = _ss(d, S.stadium_z(p, (t / 2, 22.0), 8.0, 3.0, -30, 30) if False else
                    np.maximum(np.hypot(np.maximum(np.abs(q[:, 2] - 22.0) - 2.5, 0), q[:, 0] - t / 2) - 1.5, np.abs(q[:, 1]) - 30), 0.8)
        return d
    return f, b
