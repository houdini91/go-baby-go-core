#!/usr/bin/env python3
"""lane B (#25) equivalence check: the FeatureScript constants (cm_constants.fs, as generated) against the d13 geometry numbers
the round-13 proofs ran on, by a path INDEPENDENT of the generator (constants13.cad_block -> constants.json -> gen_constants.py):
this script maps each FS name straight to the d13 attribute. Plus shape checks: the FS outline formulas (tdPrism, pillTdPts,
slotTentPts, layerT, the diamond) evaluated from the FS constants and compared with d13's own SDF / functions, sampled.

  python fsequiv.py            prints the table, writes EQUIV.json next to this file; exit 1 on any FAIL
  python fsequiv.py RED=1      red control: perturbs one FS constant per module in memory (RED_PERTURB): each must FAIL
                               (exit 0 = every perturbation was caught)
Shape rows sample d13's OWN functions (teardrop13, layer12_sdf, foot12_sdf, runner_sdf, spool_key13, click_bump_centres,
layer_t), never a re-typed formula.
"""
import json, math, os, re, sys, types

HERE = os.path.dirname(os.path.abspath(__file__))
W13 = os.path.join(HERE, '..', '..', 'round13', 'work')
sys.path.insert(0, os.path.abspath(W13))
try:
    import gl12                              # EGL renderer (Linux); not needed here
except Exception:
    sys.modules['gl12'] = types.ModuleType('gl12')
ARGS = dict(a.split('=', 1) for a in sys.argv[1:] if '=' in a)
import numpy as np                           # noqa: E402
import d13                                   # noqa: E402

TOL = 1e-6


def fs_constants(path):
    """export const NAME = <literal>; -> {NAME: value}; expressions (derived) are listed apart"""
    lit, derived = {}, []
    for line in open(path, encoding='utf-8'):
        m = re.match(r'^export const (\w+) = (.*);\s*(//.*)?$', line.strip())
        if not m: continue
        try:
            lit[m.group(1)] = json.loads(m.group(2))
        except ValueError:
            derived.append(m.group(1))
    return lit, derived


def same(a, b):
    if isinstance(a, (list, tuple)) and isinstance(b, (list, tuple)):
        return len(a) == len(b) and all(same(x, y) for x, y in zip(a, b))
    if isinstance(a, (int, float)) and isinstance(b, (int, float)):
        return abs(float(a) - float(b)) <= TOL
    return a == b


def expected():
    """FS name -> the d13 value (attribute paths only; no number typed here)"""
    L, K = d13.L, d13.KT.K
    return {
        'RUN_X': d13.XR, 'RUN_W': K['run_w'], 'RUN_H0': K['run_h0'], 'RUN_NOSE_Y': K['run_nose'], 'RUN_TAIL_Y': K['run_tail'],
        'RAIL_HEADS_Y': [list(h) for h in L['heads']], 'TEETH_Y': [list(t) for t in L['teeth']], 'CLICK_Y': list(L['dimples']),
        'RAIL_LEADIN': L['leadin'], 'RAIL_C': L['rail_c'], 'CHANNEL_H': L['channel_h'], 'CHANNEL_Y': list(L['channel_y']),
        'SPOOL_Y': list(K['spool_y']), 'LOCK_CHAIR_Y': list(L['lock_chair']), 'LOCK_RUNNER_Y': list(L['lock_runner']), 'ACCESS_Y': list(L['access']),
        'PAN_TOP_Z': L['pan_top'], 'CB_D': L['cb_d'], 'CB_DEPTH': L['cb_depth'], 'WASHER_T': L['washer_t'], 'WASHERS': L['washers'],
        'FLARE': [L['flare_d'], L['flare_h']], 'NUT_TOP_Z': L['zt_n'], 'NUT_SLOT_Y': L['nut_slot_y'], 'WASHER_SLOT_Y': L['washer_slot_y'],
        'NUT_H': K['nut_h'], 'NUT_AF': K['nut_af'], 'M6_BORE': K['m6_bore'], 'SPOT_D': K['spot_d'], 'SPOT_DEPTH': K['spot_depth'],
        'ACCESS_D': L['access_d'], 'LAYERS': list(L['layers']), 'BED_CHAMFER': K['bed_chamfer'],
        'TD_BETA': d13.TD_BETA, 'BED_CHAMFER_DEG': d13.BED_CH_FIX, 'KIT_CHAMFER_DEG': K['bed_chamfer_deg'],
        'BORE_CAP': d13.BORE_CAP, 'BORE_CAP_Z': d13.BORE_CAP_Z, 'FLARE_CAP': d13.FLARE_CAP, 'FLARE_CAP_OPEN': d13.FLARE_CAP_OPEN,
        'SOCKET': [K['key_L'], K['key_W'], K['key_H'], K['sock_c'], K['key_draft'], d13.SOCK_DATUM],
        'SPOOL_KEY': list(d13.SPOOL_KEY_KIT), 'SPOOL_NUT_AF': K['nut_af'] + 2 * d13.SPOOL_NUT_C, 'CHIN_RELIEF': list(d13.CHIN_RELIEF),
        'FOOT_MEMBRANE': list(d13.FOOT_MEMBRANE_U) + [2 * d13.FOOT_MEMBRANE_R], 'FOOT_NUT_AF': d13.FOOT_NUT_AF, 'FOOT_NUT_U': list(d13.FOOT_NUT_U),
        'FOOT_BLIND_WALL': d13.FOOT_BLIND_WALL, 'FOOT_ZIP_DEEPER': d13.FOOT_ZIP_DEEPER,
        'BORE_FILL': list(d13.BORE_FILL_BOX) + [d13.BORE_BAND_HW], 'CHAIR_HOLE_TODAY_X': d13.TODAY_HOLE_X,
        'CHAIR_FILL': [2 * d13.TODAY_FILL[0], d13.TODAY_FILL[1], d13.TODAY_FILL[2]],
        'WIN_POST': list(d13.WIN_POST), 'CHIN_KEEP': list(d13.CHIN_KEEP),
        'VENT25': [list(d13.VENT25[0]), list(d13.VENT25[1])], 'DIAMOND44': list(d13.DIAMOND44),
        'TACK': [L['tack']['d'], L['tack']['L'], L['tack']['head_d'], L['tack']['head_h']],
        # #27 review: the formerly provisional constants that have a d13 source
        'NUT_HEX_END': d13.NUT_HEX_END, 'NUT_POCKET_OVERRUN': d13.NUT_POCKET_OVERRUN, 'BORE_BELOW_NUT': d13.BORE_BELOW_NUT,
        'SPOOL_GRIP': d13.SPOOL_GRIP, 'WELL_CAP': d13.WELL_CAP, 'WIN_NOSE_KEEP': d13.WIN_NOSE_KEEP, 'WIN_R': d13.WIN_R, 'NOSE_PLAN_R': d13.NOSE_PLAN_R,
        'WIN_MIN_AREA': d13.WIN_MIN_AREA, 'ZIP_TAIL': list(d13.ZIP_TAIL), 'STACK_SCREW': [L['stack_screw_w']] + list(d13.STACK_HEAD),
        'FOOT_SCREW': [list(K['foot_screw_z']), list(d13.FOOT_SCREW_D)], 'FOOT_ZIP': list(d13.FOOT_ZIP13),
        'MARK_Y': [L['marks'][k] for k in ('0', '25', 'DROP')],
        'CLICK_BUMP_H': L['click_bump'], 'RAIL_C': L['rail_c'], 'DIMPLE_R': d13.CLICK_BUMP_R,
        'CAR_O': [[d13.fwd0_for(k, t)[2]['o'] for t in (0, 15, 30)] for k in ('S', 'M', 'L')],
        'RUN_R_OUTER': [[d13.fs_outer_round(t, d13.fwd0_for(k, t)[2]['o']) for t in (0, 15, 30)] for k in ('S', 'M', 'L')],
        'CHIN_DEPTH': [[float(d13.KT.chin_depth(int(math.ceil(d13.fwd0_for(k, t)[2]['o'])) + 25)) if d13.fwd0_for(k, t)[2]['o'] > 0 else 0.0
                        for t in (0, 15, 30)] for k in ('S', 'M', 'L')],
    }


# red control: one constant per module perturbed in memory (each must FAIL its own row; most also fail a shape row)
RED_PERTURB = {'TD_BETA': ('cm_geom', 1.0), 'SOCKET': ('cm_runner', (1, 0.5)), 'WIN_R': ('cm_runner', 1.0), 'DIAMOND44': ('cm_back', (2, 0.5)),
               'SPOOL_KEY': ('cm_spool', (2, 0.2)), 'BORE_FILL': ('cm_chairmods', (4, 1.0)), 'CLICK_BUMP_H': ('cm_chairmods', 0.2),
               'NOSE_PLAN_R': ('cm_runner', 2.0)}


def perturb(lit):
    for k, (_, d) in RED_PERTURB.items():
        if isinstance(d, tuple):
            v = list(lit[k]); v[d[0]] = v[d[0]] + d[1]; lit[k] = v
        else:
            lit[k] = lit[k] + d


def zero_along(f, a, b, n=60):
    """bisection for the sign change of f on [a, b]"""
    fa = f(a)
    for _ in range(n):
        m = (a + b) / 2; fm = f(m)
        if (fm > 0) == (fa > 0): a, fa = m, fm
        else: b = m
    return (a + b) / 2


def td13(u, v, r, cap=None, beta=None):
    """d13.teardrop13 at one in-plane point (peak +u), sampled from the real function"""
    p = np.array([[u, v, 0.0]])
    return float(d13.teardrop13(p, 0.0, 0.0, r, -1.0, 1.0, cap=cap, beta=d13.TD_BETA if beta is None else beta)[0])


def shape_rows(C):
    rows = []
    def row(name, fs, ref, tol, note=''):
        ok = abs(fs - ref) <= tol
        rows.append(dict(check=name, fs=round(fs, 4), d13=round(ref, 4), tol=tol, ok=ok, note=note))
    b = C['TD_BETA']; r = C['M6_BORE'] / 2; R = C['FLARE'][0] / 2
    sb, cb = math.sin(math.radians(b)), math.cos(math.radians(b))
    # tdPrism: apex r / sin b; capped flat half-width v = r cos b (1 - s), s = (cap - r sin b) / (r / sin b - r sin b)
    row('lock bore teardrop apex (tdPrism)', r / sb, zero_along(lambda u: td13(u, 0, r), 0, 3 * r), 1e-6)
    for nm, rr, cap in (('bore', r, C['BORE_CAP']), ('flare', R, C['FLARE_CAP']), ('flare open', R, C['FLARE_CAP_OPEN'])):
        tu, tv, pk = rr * sb, rr * cb, rr / sb
        v = tv * (1 - (cap - tu) / (pk - tu)) if cap < pk else 0.0
        ref = zero_along(lambda vv: td13(cap - 1e-9, vv, rr, cap=cap), 0, rr)
        row('%s cap %.2f: flat half-width (tdPrism)' % (nm, cap), v, ref, 1e-6, 'bridge %.2f wide' % (2 * v))
    # pillTdPts (vents: straight a, r): apex a + r / sin b from the pill centre; d13 vent = pill + teardrop13 at the end centre
    a, rv = C['VENT25'][0][1], C['VENT25'][0][2]
    row('vent teardrop apex from the end centre (pillTdPts)', (a + rv / sb) - a, zero_along(lambda u: td13(u, 0, rv), 0, 3 * rv), 1e-6)
    row('vent width (pillTdPts, tangent roof)', 2 * rv, 2 * zero_along(lambda vv: td13(0, vv, rv), 0, 2 * rv), 1e-6)
    # slotTentPts (foot zip): ridge at u = T/2 + deeper - (r + a cos b) / sin b; d13's OWN foot SDF (foot12_sdf, 0 deg) sampled
    # along u at the slot centre (v = FOOT_ZIP[0], w 0): from the slot air (u = uz) to the material in front of the ridge
    T = C['FOOT'][0]; za, zr = C['FOOT_ZIP'][1], C['FOOT_ZIP'][2]; uz = T / 2 + C['FOOT_ZIP_DEEPER']
    fs_ridge = uz - (zr + za * cb) / sb
    ff, _ = d13.foot12_sdf(0)
    foot = lambda u: float(ff(np.array([[u, C['FOOT_ZIP'][0], 0.0]]))[0])
    row('foot zip roof ridge u (slotTentPts vs d13 foot12_sdf)', fs_ridge, zero_along(foot, uz, 0.3), 0.02, 'd13 NOTE: ridge at u 2.9')
    # layerT vs d13.layer_t for every tilt (the 25 layer is 25 cos tilt)
    for th in C['TILTS']:
        for t in C['LAYERS']:
            fs_t = t * math.cos(math.radians(th)) if abs(t - C['POSITIONS'][-1]) < 1e-9 else t
            row('layer %g at %g deg thickness (layerT)' % (t, th), fs_t, d13.layer_t(t, th), 1e-9)
    # diamond (44 layer): the FS polygon's edge distance from its centre (Hu Hw / hypot) vs d13's OWN layer SDF (layer12_sdf 44 at
    # 15 deg) sampled at v 0 from the diamond centre along the edge normal (the body is ~20 deep there: no blend at the edge)
    du, dw, Hu, Hw = C['DIAMOND44'][:4]; nn = math.hypot(Hu, Hw); nu, nw = Hw / nn, Hu / nn
    fl, _ = d13.layer12_sdf(d13.layer_t(44.0, 15), 15, 44)
    lay = lambda s: float(fl(np.array([[du + s * nu, 0.0, dw + s * nw]]))[0])
    row('diamond edge distance (diamondPts vs d13 layer12_sdf 44)', Hu * Hw / nn, zero_along(lay, 0.0, 2 * Hu), 0.02)
    # vents (25 layer): FS pillTdPts apex at u = vu - (a + r / sin b) vs d13's layer12_sdf 25 at v 0, w = the first vent centre
    vu, a, rv = C['VENT25'][0]; wc = C['VENT25'][1][0]
    f25, _ = d13.layer12_sdf(d13.layer_t(25.0, 0), 0, 25)
    l25 = lambda u: float(f25(np.array([[u, 0.0, wc]]))[0])
    row('vent teardrop apex u (pillTdPts vs d13 layer12_sdf 25)', vu - (a + rv / sb), zero_along(l25, vu, 0.0), 0.02)
    # socket (15 deg runner, station SPOOL_Y[0]): FS half-width at height h above the bottom face, (W + 2c)/2 - (h + datum) tan(draft),
    # vs d13's OWN runner SDF (runner_sdf 15/0) sampled along the bottom face (tv) at x = station - 5 (straight part, no bore), h 2
    S = C['SOCKET']; h = 2.0; hw_h = (S[1] + 2 * S[3]) / 2 - (h + S[5]) * math.tan(math.radians(S[4]))
    fr, _, _ = d13.runner_sdf(15, 0)
    yy = C['SPOOL_Y'][0]; th = math.radians(15); zb = d13.ztb(15, yy)
    tv = np.array([0.0, math.cos(th), math.sin(th)]); nin = np.array([0.0, -math.sin(th), math.cos(th)])
    o = np.array([C['RUN_X'] - 5.0, yy, zb]) + h * nin
    run = lambda s: float(fr(np.array([o + s * tv]))[0])
    row('spool socket half-width at h 2 (spoolTools vs d13 runner_sdf 15)', hw_h, zero_along(run, 0.0, 8.0), 0.05,
        'apex at the face %.2f from the station (RUN_W/2 %.1f)' % ((S[0] - S[1]) / 2 + ((S[1] + 2 * S[3]) / 2 - S[5] * math.tan(math.radians(S[4]))) / sb, C['RUN_W'] / 2))
    # chair click bump (review #27 #1): FS clickBumpXZ (from RAIL_PROF, RAIL_C, CLICK_BUMP_H, DIMPLE_R) vs d13.click_bump_centres
    A, B_ = C['RAIL_PROF'][2], C['RAIL_PROF'][3]; dx, dz = B_[0] - A[0], B_[1] - A[1]; Ln = math.hypot(dx, dz)
    k = C['RAIL_C'] - C['CLICK_BUMP_H'] + C['DIMPLE_R']
    fx, fz = (A[0] + B_[0]) / 2 + k * dz / Ln, (A[1] + B_[1]) / 2 - k * dx / Ln
    cx, cz = d13.click_bump_centres(0.0, 'flank')[0]
    row('chair click bump centre x (clickBumpXZ vs d13)', fx, float(cx), 1e-6)
    row('chair click bump centre z (clickBumpXZ vs d13)', fz, float(cz), 1e-6, 'apex %.2f proud of the tooth face, %.2f into the flank' % (C['CLICK_BUMP_H'], C['CLICK_BUMP_H'] - C['RAIL_C']))
    # spool key click bumps (D-cm-056: on the DRAFTED flank): FS bump outer y = yh - inset + R, yh = W/2 - (datum + H/2) tan(draft);
    # d13.spool_key13 sampled along +y at the bump centre (x 0, z H/2), stand plane z 0
    K_ = C['SPOOL_KEY']; H = S[2]; S = C['SOCKET']
    yh = S[1] / 2 - (S[5] + H / 2) * math.tan(math.radians(S[4]))
    key = lambda y: float(d13.spool_key13(np.array([[0.0, y, H / 2]]), (0.0, 0.0), 0.0)[0])
    row('spool key bump outer y (spoolKey)', yh - K_[2] + K_[1], zero_along(key, 0.0, 8.0), 0.05, 'proud %.2f of the drafted flank %.2f (d13 blends R0.6)' % (K_[1] - K_[2], yh))
    return rows


def _clip(P, a, b, d):
    """cm_geom clipHalf (Sutherland-Hodgman, keep a u + b v <= d), sharp corners"""
    out, n = [], len(P)
    for i in range(n):
        p, q = P[i], P[(i + 1) % n]
        fp, fq = a * p[0] + b * p[1] - d, a * q[0] + b * q[1] - d
        if fp <= 1e-6: out.append(p)
        if (fp <= 1e-6) != (fq <= 1e-6):
            t = fp / (fp - fq); out.append((p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t))
    ded = []
    for p in out:
        if not ded or math.hypot(p[0] - ded[-1][0], p[1] - ded[-1][1]) >= 0.01: ded.append(p)
    while len(ded) > 2 and math.hypot(ded[0][0] - ded[-1][0], ded[0][1] - ded[-1][1]) < 0.01: ded.pop()
    return ded


def _open_inner(P, r):
    """cm_geom openConvex, its inner offset Q (the FS outline = Q grown by r, every corner R r)"""
    area = sum(P[i][0] * P[(i + 1) % len(P)][1] - P[(i + 1) % len(P)][0] * P[i][1] for i in range(len(P))) / 2
    s = 1 if area >= 0 else -1
    Q = list(P)
    for i in range(len(P)):
        a, b = P[i], P[(i + 1) % len(P)]
        L = math.hypot(b[0] - a[0], b[1] - a[1])
        if L < 0.01: continue
        dx, dy = (b[0] - a[0]) / L, (b[1] - a[1]) / L
        nx, ny = -dy * s, dx * s
        Q = _clip(Q, -nx, -ny, -(nx * a[0] + ny * a[1] + r))
        if len(Q) < 3: return []
    return Q


def fs_windows(C, tilt, car):
    """cm_runner windowPolys (before the opening), ported: [(y, z) convex polygon] per bay"""
    t = math.tan(math.radians(tilt)); zb0 = -C['RUN_H0'] - C['RUN_TAIL_Y'] * t
    fw = (0.0, -math.cos(math.radians(tilt)), -math.sin(math.radians(tilt)))
    noseD = -C['CHAIR_FRONT_Y'] * math.cos(math.radians(tilt)) - C['NOSE_MARGIN']
    o = C['CAR_O'][car][C['TILTS'].index(tilt)]
    S, K_ = C['SPOOL_Y'], C['WIN_SPOOL_KEEP']
    bays = [(-1000.0, S[0] - K_)] + [(S[i] + K_, S[i + 1] - K_) for i in range(len(S) - 1)]
    keeps = [tuple(C['WIN_POST'])] + ([(C['CHAIR_FRONT_Y'] + o - C['CHIN_KEEP'][0], C['CHAIR_FRONT_Y'] + o + C['CHIN_KEEP'][1])] if o > 0 else [])
    for k0, k1 in keeps:
        nb = []
        for b0, b1 in bays:
            if k1 <= b0 or k0 >= b1: nb.append((b0, b1)); continue
            if k0 > b0: nb.append((b0, k0))
            if k1 < b1: nb.append((k1, b1))
        bays = nb
    out = []
    for y0, y1 in bays:
        y1 = min(y1, C['WIN_TAIL_Y'])
        if y1 - y0 < 2 * C['WIN_R']: continue
        P = [(y0, -1000.0), (y1, -1000.0), (y1, C['WIN_BAND_Z']), (y0, C['WIN_BAND_Z'])]
        P = _clip(P, t, -1, -(zb0 + C['WIN_FLANGE']))
        P = _clip(P, fw[1], fw[2], noseD - C['WIN_NOSE_KEEP'])
        if len(P) >= 3: out.append(P)
    return out


def window_rows(C):
    """review #27 smoke (8 Dec): the M30 window corner. (a) the FS openConvex vs shapely's opening of the same FS region (the algorithm);
    (b) the FS window vs d13's OWN runner_window12 (Jeep, 30 deg): Hausdorff distance per window piece"""
    from shapely.geometry import Polygon
    rows = []
    r = C['WIN_R']
    for th in (15, 30):
        rows += _window_rows_at(C, r, th)
    return rows


def _window_rows_at(C, r, th):
    from shapely.geometry import Polygon
    rows = []
    prof = d13.KT.runner_profile(th, 0)
    ref = d13.runner_window12(th, prof, 0)
    refs = [ref] if ref is not None and ref.geom_type == 'Polygon' else list(getattr(ref, 'geoms', []))
    kept = 0
    for k, P in enumerate(fs_windows(C, th, C['CAR_KEYS'].index('M'))):
        Q = _open_inner(P, r)
        if not Q or Polygon(Q).area < 0.01:
            rows.append(dict(check='window %d (M%d) dropped: no R%g disc fits' % (k, th, r), fs=0.0, d13=0.0, tol=0.0, ok=True, note='y %.1f..%.1f' % (min(p[0] for p in P), max(p[0] for p in P)))); continue
        fsw = Polygon(Q).buffer(r, 64)
        opened = Polygon(P).buffer(-r, 64).buffer(r, 64)
        ha = fsw.hausdorff_distance(opened)
        rows.append(dict(check='window %d (M%d): openConvex vs opening of the same region' % (k, th), fs=round(ha, 4), d13=0.0, tol=0.05, ok=ha <= 0.05))
        best = max(refs, key=lambda g: g.intersection(fsw).area) if refs else None
        hb = fsw.hausdorff_distance(best) if best is not None else 999.0
        b = fsw.bounds; bd = best.bounds if best is not None else (0, 0, 0, 0)
        kept += 1
        rows.append(dict(check='window %d (M%d): FS vs d13 runner_window12, Hausdorff' % (k, th), fs=round(hb, 3), d13=0.0, tol=0.1, ok=hb <= 0.1,
                         note='FS y %.1f..%.1f z %.1f..%.1f | d13 y %.1f..%.1f z %.1f..%.1f' % (b[0], b[2], b[1], b[3], bd[0], bd[2], bd[1], bd[3])))
    rows.append(dict(check='window count (M%d): FS kept vs d13 pieces' % th, fs=float(kept), d13=float(len(refs)), tol=0.0, ok=kept == len(refs)))
    return rows


def _fs_plan(C, cut=True):
    """cm_runner plan outline (x, y) seen from above, side +1: the profile box minus noseCutter (port; cut=False = the old square
    front, the red control)"""
    from shapely.geometry import Polygon, box
    xc = C['RUN_X']; xo = xc + C['RUN_W'] / 2; xb = xc - C['RUN_W'] / 2; yn = C['RUN_NOSE_Y']; yt = C['RUN_TAIL_Y']
    body = box(xb, yn, xo, yt)
    if not cut:
        return body
    R = C['NOSE_PLAN_R']; b = math.radians(C['TD_BETA']); s = C['NOSE_PLAN_SET']; y0 = yn + s
    T = (xc - R * math.sin(b), y0 + R - R * math.cos(b))
    xe = xb - 1.0; ye = T[1] + (T[0] - xe) * math.tan(b)
    arc = [(xc + R * math.cos(a), y0 + R + R * math.sin(a)) for a in np.linspace(0, -math.pi / 2 - b, 200)]
    cutter = Polygon([(xo + 1, y0 - 1), (xo + 1, y0 + R)] + arc + [(xe, ye), (xe, y0 - 1)]).buffer(0)
    return body.difference(cutter)


def _dedupe(P, tol=0.01):
    """cm_geom dedupe"""
    out = []
    for p in P:
        if out and math.hypot(p[0] - out[-1][0], p[1] - out[-1][1]) < tol:
            q = out[-1]; out[-1] = [q[0], q[1], max(q[2], p[2]), p[3]]; continue
        out.append(list(p))
    while len(out) > 2 and math.hypot(out[0][0] - out[-1][0], out[0][1] - out[-1][1]) < tol:
        out.pop()
    return out


def _clip_r(P, a, b, d, rnew, eps=1e-6):
    """cm_geom clipHalf with corner radii (new corners get rnew)"""
    out, n = [], len(P)
    for i in range(n):
        p, q = P[i], P[(i + 1) % n]
        fp = a * p[0] + b * p[1] - d; fq = a * q[0] + b * q[1] - d
        if fp <= eps: out.append(list(p))
        if (fp <= eps) != (fq <= eps):
            if abs(p[3]) > eps: raise ValueError('clipHalf crosses a curved edge')
            t = fp / (fp - fq); out.append([p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t, rnew, 0.0])
    return _dedupe(out)


def fs_runner_profile(C, tilt, car, nose_pt=True):
    """cm_runner runnerProfile, ported line by line: [[y, z, r, bulge], ...] (nose_pt False = without CHIN_NOSE, the red control)"""
    j = C['TILTS'].index(tilt)
    o = C['CAR_O'][car][j]; yn, yt = C['RUN_NOSE_Y'], C['RUN_TAIL_Y']
    rv, rc = C['R_PROF_CONVEX'], C['R_PROF_CONCAVE']; flat = abs(tilt) < 1e-6
    zb = lambda y: -C['RUN_H0'] - (yt - y) * math.tan(math.radians(tilt))
    P = [[yt, 0.0, rv, 0.0], [yt, zb(yt), rv, 0.0]]
    if flat:
        a = C['SPOOL_Y'][0] + C['BELLY_LAND']; b = C['SPOOL_Y'][1] - C['BELLY_LAND']
        P += [[b, zb(b), 0.0, C['BELLY']], [a, zb(a), 0.0, 0.0]]
    if o <= 0:
        ns = C['NOSE_SKI']; ys = yn + ns[0]; zf = zb(ys)
        if flat:
            b2 = C['SPOOL_Y'][0] - C['BELLY_LAND']
            P += [[b2, zb(b2), 0.0, C['BELLY_FRONT']], [ys + C['BELLY_LAND'], zb(ys + C['BELLY_LAND']), 0.0, 0.0]]
        P += [[ys, zf, C['R_PROF_SKI'], 0.0], [yn + ns[2], zf + ns[1], rv, 0.0], [yn, min(-ns[1], zf + ns[3]), rv, 0.0]]
    else:
        ye = C['CHAIR_FRONT_Y'] + o; yc = ye - C['CHIN_GAP']; zeb = zb(ye)
        dep = max(C['CHIN_DEPTH'][car][j], -zeb + (C['R_GEN'] if flat else 0))
        P += [[yc, zeb, rc, 0.0], [yc, -dep, rv, 0.0], [yc - C['CHIN_SHAPE'][0] * (yc - yn), -dep, rv, 0.0]]
        if nose_pt:
            P.append([yn + C['CHIN_NOSE'][0], -min(C['CHIN_NOSE'][1], dep), rv, 0.0])
        P.append([yn, -C['CHIN_SHAPE'][1], C.get('CHIN_NOSE_R', rv), 0.0])
    P.append([yn, 0.0, rv, 0.0])
    fw = (-math.cos(math.radians(tilt)), -math.sin(math.radians(tilt)))
    nd = -C['CHAIR_FRONT_Y'] * math.cos(math.radians(tilt)) - C['NOSE_MARGIN']
    return _clip_r(_dedupe(P), fw[0], fw[1], nd, rv)


def corner_fit(P, tol=0.01, min_turn=1.0):
    """cm_geom cornerData's fit test, ported: [] when every corner fits, else the messages the FS would throw"""
    n = len(P); T = [0.0] * n; bad = []
    for i in range(n):
        pp, p, pn = P[i - 1], P[i], P[(i + 1) % n]
        if p[2] <= 0: continue
        if abs(pp[3]) > 1e-6 or abs(p[3]) > 1e-6: bad.append('rounded corner %d touches a bulged edge' % i); continue
        A = (p[0] - pp[0], p[1] - pp[1]); Cv = (pn[0] - p[0], pn[1] - p[1])
        la, lc = math.hypot(*A), math.hypot(*Cv)
        if la < 1e-6 or lc < 1e-6: bad.append('zero-length edge at %d' % i); continue
        ph = math.acos(max(-1.0, min(1.0, (A[0] * Cv[0] + A[1] * Cv[1]) / (la * lc))))
        if ph < math.radians(min_turn): continue
        T[i] = p[2] * math.tan(ph / 2)
    for i in range(n):
        j = (i + 1) % n; L = math.hypot(P[j][0] - P[i][0], P[j][1] - P[i][1])
        if T[i] + T[j] > L + tol:
            bad.append('radii R%g + R%g do not fit on edge %d (%.1f long) at (%.1f, %.1f)' % (P[i][2], P[j][2], i, L, P[i][0], P[i][1]))
    return bad


def profile_fit_rows(C):
    """#27 smoke 5: every runnerProfile (S/M/L x 0/15/30) through cornerData's fit test, offline; red control = the S0 nose corner
    at R_PROF_CONVEX (the smoke-5 failure)"""
    rows = []
    built = {k: tuple(C['FIT_TILTS'][i]) for i, k in enumerate(C['CAR_KEYS'])}   # D-cm-056 fit table: the runners that get built
    for car, k in enumerate(C['CAR_KEYS']):
        for th in C['TILTS']:
            bad = corner_fit(fs_runner_profile(C, th, car))
            inb = th in built[k]
            rows.append(dict(check='profile corners fit (cornerData): %s%d%s' % (k, th, '' if inb else ' (INFO: not in the fit table)'),
                             fs=float(len(bad)), d13=0.0, tol=0.0, ok=(not bad) or not inb,
                             note=('; '.join(bad)[:90]) + (' -> would throw if built' if bad and not inb else '')))
    C2 = dict(C); C2['CHIN_NOSE_R'] = C['R_PROF_CONVEX']
    bad = corner_fit(fs_runner_profile(C2, 0, 0))
    rows.append(dict(check='RED control: S0 nose corner at R%g (smoke 5)' % C['R_PROF_CONVEX'], fs=float(len(bad)), d13=0.0, tol=0.0, ok=bool(bad),
                     note=('; '.join(bad)[:90] or 'NOT red') + ' (must not fit)'))
    return rows


def _fit_owner():
    """the owner's fit table as recorded by the proofs (proofs13_l.json p13 fit_table, D-cm-056)"""
    p = os.path.join(HERE, '..', '..', 'round13', 'proofs13_l.json')
    return json.load(open(p))['p13']['fit_table']['allowed_tilts']


def fit_guard_rows(C):
    """cm_features fitGuard / inFitTable, ported: every car x tilt refused iff the owner's fit table leaves it out. Red control:
    FIT_TILTS with S 15 added must make the S15 row fail (the guard would let a refused runner through)."""
    own = _fit_owner()
    def accepted(FT, car, th):
        return any(abs(t - th) < 1e-6 for t in FT[car])
    rows = []
    for car, k in enumerate(C['CAR_KEYS']):
        for th in C['TILTS']:
            want = th in own[k]; got = accepted(C['FIT_TILTS'], car, th)
            rows.append(dict(check='fit-table guard: %s%d %s' % (k, th, 'builds' if got else 'refused (kit error)'), fs=float(got), d13=float(want),
                             tol=0.0, ok=got == want, note='owner fit table %s %s' % (k, own[k])))
    FT = [list(v) for v in C['FIT_TILTS']]; FT[0] = FT[0] + [15]
    leak = accepted(FT, 0, 15) != (15 in own['S'])
    rows.append(dict(check='RED control: FIT_TILTS with S15 added', fs=1.0 if leak else 0.0, d13=0.0, tol=0.0, ok=leak,
                     note='guard lets S15 through -> caught' if leak else 'NOT red'))
    return rows


def fs_outline(P, seg=24):
    """the FS outline as drawn (skRoundPoly): tangent arcs at rounded corners, bulge arcs on edges -> shapely polygon"""
    from shapely.geometry import Polygon
    n = len(P); S, E, Cc = [None] * n, [None] * n, [None] * n
    area = sum(P[i][0] * P[(i + 1) % n][1] - P[(i + 1) % n][0] * P[i][1] for i in range(n)); ori = 1 if area >= 0 else -1
    for i in range(n):
        pp, p, pn = P[i - 1], P[i], P[(i + 1) % n]
        S[i] = E[i] = (p[0], p[1])
        if p[2] <= 0: continue
        A = np.array([p[0] - pp[0], p[1] - pp[1]], float); A /= np.linalg.norm(A)
        Cv = np.array([pn[0] - p[0], pn[1] - p[1]], float); Cv /= np.linalg.norm(Cv)
        ph = math.acos(max(-1.0, min(1.0, float(A @ Cv))))
        if ph < math.radians(1.0): continue
        t = p[2] * math.tan(ph / 2); cur = np.array(p[:2], float)
        S[i] = tuple(cur - A * t); E[i] = tuple(cur + Cv * t)
        bis = (Cv - A) / np.linalg.norm(Cv - A); Cc[i] = (cur + bis * (p[2] / math.cos(ph / 2)), p[2])
    pts = []
    for i in range(n):
        if Cc[i] is not None:
            c, r = np.array(Cc[i][0]), Cc[i][1]
            a0 = math.atan2(S[i][1] - c[1], S[i][0] - c[0]); a1 = math.atan2(E[i][1] - c[1], E[i][0] - c[0])
            da = (a1 - a0 + math.pi) % (2 * math.pi) - math.pi
            pts += [(c[0] + r * math.cos(a0 + da * s), c[1] + r * math.sin(a0 + da * s)) for s in np.linspace(0, 1, seg)]
        else:
            pts.append(E[i])
        j = (i + 1) % n
        if abs(P[i][3]) > 1e-6:                                    # bulge arc from E[i] to S[j], sagitta INTO the polygon
            a0, a1 = np.array(E[i], float), np.array(S[j], float); d = a1 - a0; L = np.linalg.norm(d); nrm = np.array([-d[1], d[0]]) / L * ori
            h = P[i][3]; R = (L * L / 4 + h * h) / (2 * h); mid = (a0 + a1) / 2; c = mid + nrm * (h - R) * 1.0
            th0 = math.atan2(a0[1] - c[1], a0[0] - c[0]); th1 = math.atan2(a1[1] - c[1], a1[0] - c[0])
            da = (th1 - th0 + math.pi) % (2 * math.pi) - math.pi
            pts += [(c[0] + R * math.cos(th0 + da * s), c[1] + R * math.sin(th0 + da * s)) for s in np.linspace(0, 1, seg)][1:-1]
    return Polygon(pts).buffer(0)


def _fs_chin_profile(C, car, j, nose_pt=True):
    """cm_runner runnerProfile, tilt 0, chin branch (sharp vertices), then kit8's corner buffers (convex R4, concave R8)"""
    from shapely.geometry import Polygon
    yn, yt, h0 = C['RUN_NOSE_Y'], C['RUN_TAIL_Y'], C['RUN_H0']
    o = C['CAR_O'][car][j]; ye = -90.0 + o; yc = ye - C['CHIN_GAP']
    dep = max(C['CHIN_DEPTH'][car][j], h0 + C['R_GEN'])
    P = [(yt, 0.0), (yt, -h0), (yc, -h0), (yc, -dep), (yc - C['CHIN_SHAPE'][0] * (yc - yn), -dep)]
    if nose_pt:
        P.append((yn + C['CHIN_NOSE'][0], -min(C['CHIN_NOSE'][1], dep)))
    P += [(yn, -C['CHIN_SHAPE'][1]), (yn, 0.0)]
    Q = Polygon(P).buffer(0)
    return Q.buffer(-4.0, join_style=1).buffer(4.0, join_style=1).buffer(8.0, join_style=1).buffer(-8.0, join_style=1), yc


def nose_rows(C):
    """#27 (8 Dec): the leg-band front end. (a) the plan-view nose (R15 bullet + inboard tangent line) vs d13 runner_plan, in the
    front window clear of d13's 0.5 bed strip; red control = the old square FS front. (b) the small-car chin profile vs kit8
    runner_profile (chin sized for +25) in the chin window; red control = the FS profile without kit8's (nose + 6, -10) point."""
    from shapely.geometry import box
    rows = []
    xc = C['RUN_X']; xo = xc + C['RUN_W'] / 2; xb = xc - C['RUN_W'] / 2; yn = C['RUN_NOSE_Y']; R = C['NOSE_PLAN_R']
    W = box(xb + 3.0, yn - 2.0, xo + 1.0, yn + R + 5.0)
    ref = d13.runner_plan().intersection(W).boundary
    for cut, what in ((True, 'plan nose (from above): FS vs d13 runner_plan, Hausdorff'), (False, 'RED control: square FS front vs d13 runner_plan')):
        h = _fs_plan(C, cut).intersection(W).boundary.hausdorff_distance(ref)
        ok = h <= 0.15 if cut else h > 0.15
        rows.append(dict(check=what, fs=round(h, 3), d13=0.0, tol=0.15, ok=ok, note='window x %.1f..%.1f, y %.1f..%.1f' % (xb + 3, xo, yn - 2, yn + R + 5)
                         + ('' if cut else ' (must be > tol)')))
    _cd = d13.KT.chin_depth
    for j, th in enumerate((0,)):
        o = C['CAR_O'][0][j]
        d13.KT.chin_depth = (lambda o_: _cd(o_ + 25) if o_ > 0 else _cd(o_))
        try:
            kp = d13.KT.runner_profile(th, int(math.ceil(o)))
        finally:
            d13.KT.chin_depth = _cd
        yc = C['CHAIR_FRONT_Y'] + o - C['CHIN_GAP']
        for np_, what in ((True, 'S%d chin profile: FS (as drawn) vs kit8 runner_profile, Hausdorff' % th), (False, 'RED control: S%d chin without the (nose + 6, -10) point' % th)):
            fp = fs_outline(fs_runner_profile(C, th, 0, np_))
            Wc = box(yn - 2.0, -70.0, yc - 1.0, 1.0)            # the chin ahead of its back face
            h = fp.intersection(Wc).boundary.hausdorff_distance(kp.intersection(Wc).boundary)
            ok = h <= 0.5 if np_ else h > 0.5
            rows.append(dict(check=what, fs=round(h, 3), d13=0.0, tol=0.5, ok=ok,
                             note='FS o %.1f vs d13 ceil(o) %d' % (o, int(math.ceil(o))) + ('' if np_ else ' (must be > tol)')))
    return rows


def chin_round_rows(C):
    """#27 smokes 1-3: on chin runners the FS rounds the WHOLE outer loop at RUN_R_OUTER = 4 (Onshape: one radius per tangent
    chain, a split set is refused; R6 / R5.5 failed, R4 built). DEVIATION from d13, which clamps per location: rest of the loop R6,
    chin R10 clamped (min 5.68 on S0). Reported per part; it must stay SMALLER than d13 (rounder than d13 is never promised)."""
    rows = []
    for j, th in enumerate((0, 15, 30)):
        o = C['CAR_O'][0][j]
        if o <= 0:
            continue
        od = d13.fwd0_for('S', th)[2]['o']
        fs = float(C['RUN_R_OUTER'][0][j])
        for part, what in (('rest', 'rest of the loop (d13 R_GEN)'), ('chin', 'chin (d13 R_NOSE clamped)')):
            ref = d13.outer_round_min(th, od, part)
            rows.append(dict(check='S%d outer round, %s: DEVIATION, FS <= d13' % (th, what), fs=round(fs, 4), d13=round(ref, 4), tol=0.0,
                             ok=C['R_MIN'] <= fs <= ref, note='FS one radius for the loop (Onshape smokes 1-3); FS smaller by %.2f%s' % (
                                 ref - fs, '; LEG BAND, rule R8-10: DEV-6 (owner), chin_round_probe.py' if part == 'chin' else '')))
    return rows


def main():
    lit, derived = fs_constants(os.path.join(HERE, 'cm_constants.fs'))
    red = ARGS.get('RED') == '1'
    if red: perturb(lit)
    exp = expected()
    rows = []
    for k, v in exp.items():
        got = lit.get(k, 'MISSING')
        rows.append(dict(name=k, fs=got, d13=v, ok=same(got, v)))
    sh = shape_rows(lit) + window_rows(lit) + chin_round_rows(lit) + nose_rows(lit) + profile_fit_rows(lit) + fit_guard_rows(lit)
    nf = sum(not r['ok'] for r in rows) + sum(not r['ok'] for r in sh)
    for r in rows:
        print('%-4s %-20s fs %-40s d13 %s' % ('ok' if r['ok'] else 'FAIL', r['name'], json.dumps(r['fs'])[:40], json.dumps(r['d13'], default=float)[:60]))
    for r in sh:
        print('%-4s %-52s fs %9.4f  d13 %9.4f  %s' % ('ok' if r['ok'] else 'FAIL', r['check'], r['fs'], r['d13'], r.get('note', '')))
    verdict = 'PASS' if nf == 0 else 'FAIL'
    print('fsequiv: %d constants + %d shape checks, %d FAIL -> %s%s' % (len(rows), len(sh), nf, verdict, ' (RED control)' if red else ''))
    if red:
        bad = {r['name'] for r in rows if not r['ok']}
        per = {}
        for k, (mod, _) in RED_PERTURB.items(): per.setdefault(mod, []).append(k in bad)
        missed = [k for k in RED_PERTURB if k not in bad]
        print('RED per module: ' + ', '.join('%s %s' % (m, 'red' if all(v) else 'NOT red') for m, v in per.items()) + ('; MISSED %s' % missed if missed else ''))
        return 0 if not missed else 1
    if not red:
        json.dump(dict(verdict=verdict, constants=rows, shapes=sh, fs_derived_not_compared=derived,
                       note='FS cm_constants.fs vs d13 by an independent mapping (fsequiv.py); shapes: FS outline formulas vs d13 SDF sampled'),
                  open(os.path.join(HERE, 'EQUIV.json'), 'w'), indent=1, default=float)
    return 0 if nf == 0 else 1


if __name__ == '__main__':
    sys.exit(main())
