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
        'SPOOL_GRIP': d13.SPOOL_GRIP, 'WELL_CAP': d13.WELL_CAP, 'WIN_NOSE_KEEP': d13.WIN_NOSE_KEEP, 'WIN_R': d13.WIN_R,
        'WIN_MIN_AREA': d13.WIN_MIN_AREA, 'ZIP_TAIL': list(d13.ZIP_TAIL), 'STACK_SCREW': [L['stack_screw_w']] + list(d13.STACK_HEAD),
        'FOOT_SCREW': [list(K['foot_screw_z']), list(d13.FOOT_SCREW_D)], 'FOOT_ZIP': list(d13.FOOT_ZIP13),
        'MARK_Y': [L['marks'][k] for k in ('0', '25', 'DROP')],
        'CLICK_BUMP_H': L['click_bump'], 'RAIL_C': L['rail_c'], 'DIMPLE_R': d13.CLICK_BUMP_R,
        'CAR_O': [[d13.fwd0_for(k, t)[2]['o'] for t in (0, 15, 30)] for k in ('S', 'M', 'L')],
        'CHIN_DEPTH': [[float(d13.KT.chin_depth(int(math.ceil(d13.fwd0_for(k, t)[2]['o'])) + 25)) if d13.fwd0_for(k, t)[2]['o'] > 0 else 0.0
                        for t in (0, 15, 30)] for k in ('S', 'M', 'L')],
    }


# red control: one constant per module perturbed in memory (each must FAIL its own row; most also fail a shape row)
RED_PERTURB = {'TD_BETA': ('cm_geom', 1.0), 'SOCKET': ('cm_runner', (1, 0.5)), 'WIN_R': ('cm_runner', 1.0), 'DIAMOND44': ('cm_back', (2, 0.5)),
               'SPOOL_KEY': ('cm_spool', (2, 0.2)), 'BORE_FILL': ('cm_chairmods', (4, 1.0)), 'CLICK_BUMP_H': ('cm_chairmods', 0.2)}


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


def main():
    lit, derived = fs_constants(os.path.join(HERE, 'cm_constants.fs'))
    red = ARGS.get('RED') == '1'
    if red: perturb(lit)
    exp = expected()
    rows = []
    for k, v in exp.items():
        got = lit.get(k, 'MISSING')
        rows.append(dict(name=k, fs=got, d13=v, ok=same(got, v)))
    sh = shape_rows(lit)
    nf = sum(not r['ok'] for r in rows) + sum(not r['ok'] for r in sh)
    for r in rows:
        print('%-4s %-20s fs %-40s d13 %s' % ('ok' if r['ok'] else 'FAIL', r['name'], json.dumps(r['fs'])[:40], json.dumps(r['d13'], default=float)[:60]))
    for r in sh:
        print('%-4s %-52s fs %9.4f  d13 %9.4f  %s' % ('ok' if r['ok'] else 'FAIL', r['check'], r['fs'], r['d13'], r['note']))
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
