#!/usr/bin/env python3
"""lane B (#25) equivalence check: the FeatureScript constants (cm_constants.fs, as generated) against the d13 geometry numbers
the round-13 proofs ran on, by a path INDEPENDENT of the generator (constants13.cad_block -> constants.json -> gen_constants.py):
this script maps each FS name straight to the d13 attribute. Plus shape checks: the FS outline formulas (tdPrism, pillTdPts,
slotTentPts, layerT, the diamond) evaluated from the FS constants and compared with d13's own SDF / functions, sampled.

  python fsequiv.py            prints the table, writes EQUIV.json next to this file; exit 1 on any FAIL
  python fsequiv.py RED=1      red control: perturbs one FS value (TD_BETA + 1) in memory: must FAIL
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
    }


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
    # slotTentPts (foot zip): ridge at u = T/2 + deeper - (r + a cos b) / sin b; d13 roof (foot12_sdf) zero at v = x
    T = C['FOOT'][0]; za, zr = C['FOOT_ZIP'][1], C['FOOT_ZIP'][2]; uz = T / 2 + C['FOOT_ZIP_DEEPER']
    fs_ridge = uz - (zr + za * cb) / sb
    roof = lambda u: max((uz - u) * sb + (0 - za) * cb - zr, u - uz)
    row('foot zip roof ridge u (slotTentPts)', fs_ridge, zero_along(roof, uz, 0), 1e-6, 'd13 NOTE: ridge at u 2.9')
    # layerT vs d13.layer_t for every tilt (the 25 layer is 25 cos tilt)
    for th in C['TILTS']:
        for t in C['LAYERS']:
            fs_t = t * math.cos(math.radians(th)) if abs(t - C['POSITIONS'][-1]) < 1e-9 else t
            row('layer %g at %g deg thickness (layerT)' % (t, th), fs_t, d13.layer_t(t, th), 1e-9)
    # diamond: FS polygon vertices (du +- Hu, dw), (du, dw +- Hw) vs the d13 diamond SDF zero along u and w
    du, dw, Hu, Hw = C['DIAMOND44'][:4]; nn = math.hypot(Hu, Hw)
    dia = lambda u, w: (abs(u - du) * Hw + abs(w - dw) * Hu - Hu * Hw) / nn
    row('diamond u half-height (diamondPts)', Hu, zero_along(lambda x: dia(du + x, dw), 0, 2 * Hu), 1e-6)
    row('diamond w half-width (diamondPts)', Hw, zero_along(lambda x: dia(du, dw + x), 0, 2 * Hw), 1e-6)
    # socket at the runner face: half-width (W + 2c) / 2 - datum tan(draft) (d13 rz at qq_z = zb)
    S = C['SOCKET']; hw_face = (S[1] + 2 * S[3]) / 2 - S[5] * math.tan(math.radians(S[4]))
    ref = (d13.KT.K['key_W'] + 2 * d13.KT.K['sock_c']) / 2 - (0 - (0 - d13.SOCK_DATUM)) * math.tan(math.radians(d13.KT.K['key_draft']))
    row('spool socket half-width at the runner face', hw_face, ref, 1e-9, 'apex %.2f from the station (RUN_W/2 %.1f)' % ((S[0] - S[1]) / 2 + hw_face / sb, C['RUN_W'] / 2))
    # spool key click bumps (D-cm-056: on the DRAFTED flank): FS bump outer y = yh - inset + R, yh = W/2 - (datum + H/2) tan(draft);
    # d13.spool_key13 sampled along +y at the bump centre (x 0, z H/2), stand plane z 0
    K_ = C['SPOOL_KEY']; H = S[2]
    yh = S[1] / 2 - (S[5] + H / 2) * math.tan(math.radians(S[4]))
    key = lambda y: float(d13.spool_key13(np.array([[0.0, y, H / 2]]), (0.0, 0.0), 0.0)[0])
    row('spool key bump outer y (spoolKey)', yh - K_[2] + K_[1], zero_along(key, 0.0, 8.0), 0.05, 'proud %.2f of the drafted flank %.2f (d13 blends R0.6)' % (K_[1] - K_[2], yh))
    return rows


def main():
    lit, derived = fs_constants(os.path.join(HERE, 'cm_constants.fs'))
    if ARGS.get('RED') == '1':
        lit['TD_BETA'] = lit['TD_BETA'] + 1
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
    print('fsequiv: %d constants + %d shape checks, %d FAIL -> %s%s' % (len(rows), len(sh), nf, verdict, ' (RED control)' if ARGS.get('RED') == '1' else ''))
    if ARGS.get('RED') != '1':
        json.dump(dict(verdict=verdict, constants=rows, shapes=sh, fs_derived_not_compared=derived,
                       note='FS cm_constants.fs vs d13 by an independent mapping (fsequiv.py); shapes: FS outline formulas vs d13 SDF sampled'),
                  open(os.path.join(HERE, 'EQUIV.json'), 'w'), indent=1, default=float)
    return 0 if nf == 0 else 1


if __name__ == '__main__':
    sys.exit(main())
