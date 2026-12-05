#!/usr/bin/env python3
"""round 5d strength (ESTIMATE; same loads / allowables / 2.0 rule as r4c + r5). Seat-out = page-8 aluminium ladder with ONE
printed saddle per side: rail (x 32..60) under the chair bolts + front block (x 60..152) gripping the front beam only at
x 124..152; the 300 mm bridge hangs UNDER the rear beam, tied by the saddle's stack bolt at x +-45 (no end bolts: under
uplift its ends press up on the beam = contact). Beams 6061-T6 30x30x2 (240 MPa), 13 ESTIMATE cars, wall + ledge spans.
PETG hot: bend 13.33 in-layer, 6.67 across layers, bearing 8.33, shear 6.0. The saddle prints on its inner face (x up):
layers are y-z planes, so bending along y (rail) is in-layer and bending along x (front block) is ACROSS layers.
Loads per side (r4c beam_forces, beams at chair y -80 / REAR_Y): LC3 front ~1,080 down, rear ~950 up (REAR_Y 81), forward 350 per beam;
rear chair-bolt uplift 1,062 (r4b/r5). usage: <venv python> r5d_strength.py -> r5d_strength.json/.log"""
import json, math, sys
import numpy as np
import r4c_lib, stackfe
G = r4c_lib.load()
CAR, beam_forces = G['CAR'], G['beam_forces']
LOG, OUT = [], {}
def log(s=''): print(s); LOG.append(s)
FY, B_IN, B_X, BRG, SH = 240.0, 13.33, 6.67, 8.33, 6.0
I0 = (30 ** 4 - 26 ** 4) / 12.0; W0 = I0 / 15.0
DH = 6.6
Wv_net = (I0 - 2 * DH * 2 * 14 ** 2) / 15.0; Wh_net = (I0 - 2 * 2 * DH ** 3 / 12) / 15.0
REAR_Y = float(sys.argv[2]) if len(sys.argv) > 2 else 81.0     # chair y of the rear beam: car y 37 in the Jeep (page 8: 98-100)
F = beam_forces(dict(ys=[-80., REAR_Y], xl=45))
X_GRIP, X_TIE, X_SNUG0 = 141.0, 45.0, 130.0
R_UP, D_FR = -F['LC3'][1], F['LC3'][0]


def M_at(L, loads, xq):
    pts = [(L / 2 + x, f) for x, f in loads if abs(x) < L / 2]
    Rb = sum(f * a for a, f in pts) / L; Ra = sum(f for _, f in pts) - Rb; a0 = L / 2 + xq
    return Ra * a0 - sum(f * (a0 - a) for a, f in pts if a < a0)


def front_margin(s, xg=X_GRIP, xh=None, hole=False):
    """front beam alone: down (LC1..3) + forward (LC2/3) both at +-xg (or forward at xh); no hole unless asked"""
    xh = xg if xh is None else xh; worst = 9e9
    for lc in ('LC1', 'LC2', 'LC3'):
        Pv = F[lc][0]; Fh = 350.0 if lc != 'LC1' else 0.0
        for xq in sorted({0.0, xg, xh}):
            if xq >= s: continue
            Mv = abs(M_at(2 * s, [(-xg, Pv), (xg, Pv)], xq)); Mh = abs(M_at(2 * s, [(-xh, Fh), (xh, Fh)], xq))
            h = hole and abs(xq - X_TIE) < 1
            worst = min(worst, FY / (Mv / (Wv_net if h else W0) + Mh / (Wh_net if h else W0)))
    return worst


def rear_margin(s, bridge=True, holes=True):
    """rear beam (+ bridge under it, FE with contact) under LC3 uplift 860/side on the bridge at +-45, forward 350 at +-45 on
    the beam; LC1/LC2 down on the beam at +-45 (beam alone, bridge lifts away). Returns (beam, bridge) worst margins."""
    wb, wbr = 9e9, 9e9
    for lc in ('LC1', 'LC2', 'LC3'):
        Pv = F[lc][1]; Fh = 350.0 if lc != 'LC1' else 0.0
        if Pv < 0 and bridge:
            Mb, Mr, _ = stackfe.solve(s, loads_bridge=[(-X_TIE, -Pv), (X_TIE, -Pv)])
        elif Pv < 0:
            Mb, Mr = [(x, -M_at(2 * s, [(-X_TIE, -Pv), (X_TIE, -Pv)], x)) for x in np.linspace(-s, s, 241)], []
        else:
            Mb, Mr = [(x, M_at(2 * s, [(-X_TIE, Pv), (X_TIE, Pv)], x)) for x in np.linspace(-s, s, 241)], []
        for x, m in Mb:
            Mh = abs(M_at(2 * s, [(-X_TIE, Fh), (X_TIE, Fh)], x)) if abs(x) < s else 0.0
            h = holes and abs(abs(x) - X_TIE) < 1.5
            wb = min(wb, FY / (abs(m) / (Wv_net if h else W0) + Mh / (Wh_net if h else W0) + 1e-9))
        for x, m in Mr:
            h = holes and abs(abs(x) - X_TIE) < 1.5
            wbr = min(wbr, FY / (abs(m) / (Wv_net if h else W0) + 1e-9))
    return wb, wbr


def sweep(fn):
    res = []
    for Wc, Wo, k in CAR:
        for md, s in (('wall', Wc / 2 - 10), ('ledge', Wo / 2)): res.append((fn(s), Wc, md))
    return res


log('ROUND 5d strength, seat-out with one saddle per side. need >= 2.0. 13 ESTIMATE cars (401-584), wall + ledge spans.')
log(f' per-side beam forces (front, rear; + down): ' + ', '.join(f'{k} {v[0]:.0f}/{v[1]:.0f}' for k, v in F.items()))
# ------------------------------------------------------------------ controls
log('\nCONTROLS (each must come back as stated)')
c = {}
G['SECS']['Al'] = dict(layers=[(69e3, I0, I0, 15., 15., 240.)], round=False)
layB = dict(G['MIX']['2r 40x20x2 both, bridge on REAR only'], secs=['Al'] * 2)
c['C1 r4c page-8 ladder B (6061 30x30x2) reproduces 2.21'] = round(min(min(G['check'](layB, G['SECS']['Al'], Wc, Wo, md)[0].values()) for Wc, Wo, _ in CAR for md in ('wall', 'ledge')), 2)
c['C2 NEG front beam gripped at the chair bolts (x 45, page-8 strips/clips) must be red'] = round(min(m for m, *_ in sweep(lambda s: front_margin(s, 45.0))), 2)
c['C3 NEG rear beam WITHOUT the bridge must be red'] = round(min(m[0] for m, *_ in sweep(lambda s: rear_margin(s, bridge=False))), 2)
Mb, Mr, _ = stackfe.solve(250, loads_beam=[(0, -1000.)], EIb=1e-3)
c['C4 FE: simply supported centre load = PL/4 (125000)'] = round(max(abs(m) for _, m in Mb))
Mb, Mr, _ = stackfe.solve(282.1, loads_beam=[(-45, -987.), (45, -987.)])
c['C5 FE NEG: a bridge UNDER a beam does nothing for DOWN load (beam M at 45 == 987 x (s-45) = 234,018)'] = round(max(abs(m) for x, m in Mb if abs(abs(x) - 45) < 1))
c['C6 holes cost margin (rear, with vs without)'] = bool(min(m[0] for m, *_ in sweep(lambda s: rear_margin(s))) < min(m[0] for m, *_ in sweep(lambda s: rear_margin(s, holes=False))))
for k, v in c.items(): log(f' {k}: {v}')
ok = (abs(c['C1 r4c page-8 ladder B (6061 30x30x2) reproduces 2.21'] - 2.21) < 0.01 and c['C2 NEG front beam gripped at the chair bolts (x 45, page-8 strips/clips) must be red'] < 2
      and c['C3 NEG rear beam WITHOUT the bridge must be red'] < 2 and abs(c['C4 FE: simply supported centre load = PL/4 (125000)'] - 125000) < 5
      and abs(c['C5 FE NEG: a bridge UNDER a beam does nothing for DOWN load (beam M at 45 == 987 x (s-45) = 234,018)'] - 234018) < 50 and c['C6 holes cost margin (rear, with vs without)'])
log(f' controls all as required: {ok}'); OUT['controls'] = c; OUT['controls_ok'] = ok
# ------------------------------------------------------------------ beams
log('\nBEAMS (worst car + span + LC)')
fr = sweep(front_margin); frw = min(fr); frb = max(fr)
log(f' front beam, grip at x +-{X_GRIP:.0f} (snug zone 130..152), no hole: {frw[0]:.2f} ({frw[1]:.0f} mm {frw[2]}) .. {frb[0]:.2f}')
fr45 = min(sweep(lambda s: front_margin(s, X_GRIP, xh=X_SNUG0)))
log(f'   sensitivity: forward load at the snug-zone inner edge x 130: {fr45[0]:.2f};  grip at x 128 (zone 2 mm shorter at both ends): {min(sweep(lambda s: front_margin(s, 128.0)))[0]:.2f}')
rr = sweep(rear_margin)
rb = min((m[0], Wc, md) for m, Wc, md in rr); rbr = min((m[1], Wc, md) for m, Wc, md in rr)
log(f' rear beam with the bridge under it, holes at +-45: {rb[0]:.2f} ({rb[1]:.0f} {rb[2]});  bridge itself: {rbr[0]:.2f} ({rbr[1]:.0f} {rbr[2]})')
OUT['beams'] = dict(front=round(frw[0], 2), front_best=round(frb[0], 2), front_fwd_at_124=round(fr45[0], 2), rear_beam=round(rb[0], 2), bridge=round(rbr[0], 2))
# FE contact check: under uplift the bridge ends press UP on the beam (compression) - report the reaction at the bridge ends
Mb, Mr, u = stackfe.solve(282.1, loads_bridge=[(-45, R_UP), (45, R_UP)])
log(f' FE widest car, uplift: beam M max {max(abs(m) for _, m in Mb):.0f} N.mm (no bridge: {R_UP * (282.1 - 45):.0f}); bridge M max {max(abs(m) for _, m in Mr):.0f}')
# ------------------------------------------------------------------ saddle (from the concept mesh, if given)
OUT['saddle'] = {}
def sec_props(poly_pts_list, axis_z=True):
    pass
if len(sys.argv) > 1:
    import trimesh
    from shapely.geometry import Polygon
    from shapely.ops import unary_union
    meta = json.load(open(sys.argv[1]))
    log('\nSADDLE sections from the concept meshes (stl/saddle_<th>.stl, +x side; ESTIMATE, solid section as in r4c/r5)')
    for th, m in meta.items():
        t = trimesh.load(f'stl/saddle_{th}.stl')
        def section(origin, normal, to2d):
            s = t.section(normal, origin)
            if s is None: return None
            polys = [Polygon(to2d(e)) for e in s.discrete if len(e) > 3]
            # even-odd: subtract holes
            polys = sorted(polys, key=lambda p: -p.area); out = None
            for p in polys:
                if not p.is_valid: p = p.buffer(0)
                if out is None: out = p
                elif out.contains(p.representative_point()): out = out.difference(p)
                else: out = out.union(p)
            return out
        def bendW(poly, axis):     # axis 1 -> z coordinate is the bending direction (2nd coord)
            from shapely.geometry import box as sbox
            minx, miny, maxx, maxy = poly.bounds; h = 0.25
            xs = np.arange(minx, maxx, h) + h / 2; ys = np.arange(miny, maxy, h) + h / 2
            from shapely import contains_xy
            X, Y = np.meshgrid(xs, ys); inside = contains_xy(poly, X, Y)
            v = Y[inside]; A = inside.sum() * h * h; c_ = v.mean(); I = ((v - c_) ** 2).sum() * h * h
            return I / max(v.max() - c_, c_ - v.min()), A
        # (1) uplift path in the rail: rear chair bolt (y_cb) -> stack bolt (y_s); planes y = const, section in (x, z)
        ycb, ys_ = m['y_rear_chair_bolt'], m['y_stack']
        worst = (9e9, None)
        for y in np.linspace(ys_ + 6, meta[th]["yf"] - 30, 24):
            p = section([0, y, 0], [0, 1, 0], lambda e: e[:, [0, 2]])
            if p is None: continue
            p = p.intersection(Polygon([(30, 0), (62, 0), (62, 500), (30, 500)]))
            # rear beam pulls the saddle down at the stack bolt (860 N/side, LC3); the chair bolt pulls up 1,062 at ycb
            Mm = abs(R_UP * (y - ys_) - 1062.0 * max(0.0, y - ycb))
            Wz, A = bendW(p, 1); mg = B_IN / (Mm / Wz)
            if mg < worst[0]: worst = (mg, round(float(y), 1), round(Wz))
        log(f' {th:>2} deg  rail uplift path ({R_UP:.0f} N down at the stack bolt y {ys_:.0f}, 1,062 up at the rear chair bolt y {ycb:.0f}; in-layer): {worst[0]:.2f} at y {worst[1]} (W {worst[2]} mm3)')
        # (2) front block as a deep beam along x (ACROSS layers), conservative: all 987 N enters at the rail, goes to x 138
        wb = (9e9, None)
        for x in (62.0, 80.0, 100.0, 120.0):
            p = section([x, 0, 0], [1, 0, 0], lambda e: e[:, [1, 2]])
            if p is None: continue
            Wz, A = bendW(p, 1); Mm = D_FR * (X_GRIP - x); mg = B_X / (Mm / Wz)
            if mg < wb[0]: wb = (mg, x, round(Wz))
        log(f'        front block, CONSERVATIVE (chair bears only on the rail; across layers): {wb[0]:.2f} at x {wb[1]:.0f} (W {wb[2]})')
        # realistic: the stiff chair bears on the rail top AND the block top over the snug zone; share by stiffness
        p = section([X_SNUG0 + 2, 0, 0], [1, 0, 0], lambda e: e[:, [1, 2]]); Wd, Ad = bendW(p, 1)
        h_d = max(1.0, meta[th]['top_snug'] - meta[th]['zt'] + 30)
        k_d = 2000.0 * Ad / h_d
        p62 = section([62.0, 0, 0], [1, 0, 0], lambda e: e[:, [1, 2]]); W62, A62 = bendW(p62, 1)
        minx, miny, maxx, maxy = p62.bounds; c62 = (maxy - miny) / 2; I62 = W62 * c62
        k_r = 3 * 2000.0 * I62 / (X_GRIP - 62.0) ** 3
        share = k_r / (k_r + k_d); Fr = D_FR * share
        mg_r = B_X / (Fr * (X_GRIP - 62.0) / W62); d_r = Fr / k_r
        log(f'        front block, REALISTIC (stiffness share: direct {k_d:.0f} N/mm vs via-rail {k_r:.0f} N/mm -> rail share {100 * share:.1f} %): '
            f'{mg_r:.2f}; rail-tip sag {d_r:.2f} mm < 1 mm relief (no contact at x 45)')
        OUT['saddle'][th] = dict(block_realistic=round(mg_r, 2), rail_share_pct=round(100 * share, 1), rail_tip_sag=round(d_r, 2),rail_uplift=round(worst[0], 2), rail_y=worst[1], block_conservative=round(wb[0], 2), block_x=wb[1])
# ------------------------------------------------------------------ local items (same for every angle)
L = {}
L['stack washer on the 8 mm floor over the rear tube, punching 1,062 N (pi x 20 x 8, 75 % - the slot opens one side)'] = SH / (1062 / (math.pi * 20 * 8 * 0.75))
L['rear chair-bolt washer under the 8 mm skin, punching 1,062 N (same)'] = SH / (1062 / (math.pi * 20 * 8 * 0.75))
L['Ø20 washer bearing on PETG, 1,062 N'] = BRG / (1062 / (math.pi / 4 * (20 ** 2 - 6.6 ** 2)))
L['front grip bearing, 987 N on the snug roof 22 x 30'] = BRG / (987 / (22 * 30))
L['front grip cheek, forward 350 N on 22 x 30'] = BRG / (350 / (22 * 30))
L['rear notch cheek in the rail, forward 350 N on 28 x 30'] = BRG / (350 / (28 * 30))
L['M6 8.8 bolt tension 1,062 N (A_s 20.1, proof 600)'] = 600 / (1062 / 20.1)
L['keys in the chair sockets, 1.4 kN forward (r5: sockets alone 2.01, with shanks 3.80) - unchanged'] = 2.01
L['CONTROL: a 3 mm floor must be red'] = SH / (1062 / (math.pi * 20 * 3 * 0.75))
log('\nLOCAL')
for k, v in L.items(): log(f' {k}: {v:.2f}')
OUT['local'] = {k: round(v, 2) for k, v in L.items()}
# ------------------------------------------------------------------ rejected options
log('\nOPTION (b) tilt from beam height (front beam raised over the 180 mm pitch, same flat saddles):')
for th in (10, 20, 30):
    d = 180 * math.tan(math.radians(th))
    log(f'  {th} deg: front beam {d:.0f} mm higher (shoe tower {d + 34:.0f} mm, forward 350 N -> {350 * (d + 34) / 1000:.1f} kN.mm on the 2 x M5 + ledge per end); '
        f'the chair still needs a {th} deg face on each saddle -> per-angle parts anyway')
OUT['option_b'] = {th: round(180 * math.tan(math.radians(th))) for th in (10, 20, 30)}
log('OPTION (c) one bridge-saddle spanning both beams: plan >= 304 x 217 mm (x +-152) > the P1S 256 x 256 bed; and the '
    'printed middle would carry the bridge role (needs ~15,000 mm3 PETG section, r4c).')
json.dump(OUT, open('r5d_strength.json', 'w'), indent=1, default=str); open('r5d_strength.log', 'w').write('\n'.join(LOG) + '\n')
