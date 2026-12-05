#!/usr/bin/env python3
"""round 5c COVERAGE: lip-less back key in the page-8 T-slot rail, over round5b/work/range.json
(13 cars x seat in/out x 0/10/20/30; ESTIMATE car shells; page-8 poses; gap = chair rear face -> car along the normal).
Key: 62 long, T key in the rail, wedge behind it with taper a = tilt + 5 deg (seat back taken as vertical, chair 5 deg recline,
as round 5b), thickness T0 at its top. Front lock: M5 through a slot in the rail floor (head centre s 62..122), nut 52 mm up
the key -> key top k1 in [72, 132] (rail roof 138). Self-locating: pushed UP the rail by the front screw until the wedge
touches the seat back (where gap = wedge thickness), as long as k1 stays in range; else it sits at the range end and the
mismatch is |offset| (foam tape takes <= 3 mm). 3 self-tappers at key +8 / +22 / +36 must land on the face >= 8 below the rim
and on a wedge that touches (|t - gap| <= 3). Chair 2 mm forward of the page-8 pose (DELTA, as 5b).
Lift-off = k1 + 2 (rail open at the bottom only). CONTROLS: (1) no slot (one fixed hole at s 62 -> k1 = 72 only) must lose
cases; (2) the OLD lip key (key top = rim) with the rail top 138 must lose tall seat backs without a tongue."""
import json, math, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(HERE, '../../round5b/work/range.json'))); SS = np.array(D['SS'])
SEATIN_FITS = {'pw_jeep_wrangler_12v', 'pw_barbie_jeep_wrangler_12v', 'pw_dune_racer_12v', 'pp_jd_gator_xuv_12v', 'pp_polaris_rzr900_12v',
               'costway_offroad_ty327424_12v', 'pw_lightning_mcqueen_12v', 'bcp_chevrolet_silverado_12v'}
SEATOUT30 = {'pw_jeep_wrangler_12v', 'pw_barbie_jeep_wrangler_12v', 'pw_dune_racer_12v', 'pp_jd_gator_xuv_12v', 'pp_polaris_rzr900_12v',
             'costway_offroad_ty327424_12v', 'bcp_jumbo_jeep_truck_12v'}
DELTA, KL, NUT, SCREWS, TAPE = 2.0, 62.0, 52.0, (8.0, 22.0, 36.0), 3.0


def used(r): return (r['mode'] == 'A' and r['deg'] <= 10 and r['car'] in SEATIN_FITS) or (r['mode'] == 'B' and (r['deg'] < 30 or r['car'] in SEATOUT30))


def one(r, T0, k1_range=(72.0, 132.0)):
    g = np.array([np.nan if v is None else v for v in r['gap']]) + DELTA
    b = np.array([np.nan if v is None else v for v in r['below']])
    ta = math.tan(math.radians(r['deg'] + 5))
    face = (~np.isnan(g)) & (b > 0.5)
    idx = np.where(face)[0]
    if len(idx) == 0: return None
    gi = lambda s: float(np.interp(s, SS, g))
    # pushed UP the rail from the slot bottom: it stops where the wedge top first meets the seat back (gap <= T0)
    k1 = k1_range[1]
    for s in np.arange(k1_range[0], k1_range[1] + 0.1, 2.0):
        if not np.isnan(gi(s)) and gi(s) <= T0: k1 = float(s); break
    k0 = k1 - KL
    off = gi(k1) - T0
    if not (-1.0 <= off <= TAPE): return dict(ok=False, why=f'offset {off:.1f}', k1=k1)
    for dz in SCREWS:
        s = k0 + dz; i = int(round(s / 2))
        if not (face[i] and b[i] >= 8.0): return dict(ok=False, why=f'screw s{s:.0f} off the face', k1=k1)
        t = T0 + (k1 - s) * ta
        if abs(t - g[i]) > TAPE: return dict(ok=False, why=f'wedge gap {t - g[i]:.1f} at s{s:.0f}', k1=k1)
    return dict(ok=True, k1=k1, lift=k1 + 2, T0=T0, tmax=round(T0 + KL * ta, 1))


def best(r, T0s, **kw):
    for T0 in T0s:
        o = one(r, T0, **kw)
        if o and o['ok']: return o
    return None


FAM = {0: (3.0, 12.0), 10: (3.0, 12.0), 20: (3.0, 15.0), 30: (3.0, 15.0)}     # two wedges per angle: thin / thick top


def table(fam, label, **kw):
    out = {}
    for mode in 'AB':
        for th in (0, 10, 20, 30):
            ks = [k for k, r in D['rows'].items() if r['mode'] == mode and r['deg'] == th and used(r)]
            res = {k: best(D['rows'][k], fam[th], **kw) for k in ks}
            ok = [v for v in res.values() if v]
            out[f'{mode}{th}'] = dict(covered=f'{len(ok)}/{len(ks)}', lift=[min(v['lift'] for v in ok), max(v['lift'] for v in ok)] if ok else None,
                                      thick_used=sum(1 for v in ok if v['T0'] > 3), miss=sorted(D['rows'][k]['car'] for k, v in res.items() if not v))
    print('---', label)
    for k, v in out.items(): print(k, v)
    return out


if __name__ == '__main__':
    R = {}
    R['design: slot, 2 wedges per angle'] = table(FAM, 'design: slot (key top 72..132), wedge tops ' + str(FAM))
    R['thin wedge only'] = table({k: (3.0,) for k in FAM}, 'thin wedge only (T0 3)')
    R['CONTROL one fixed hole (key top 72 only), must lose cases'] = table(FAM, 'CONTROL fixed hole', k1_range=(72.0, 72.0))
    # Jeep detail for the renders
    jeep = {k: best(r, FAM[r['deg']]) for k, r in D['rows'].items() if r['car'] == 'pw_jeep_wrangler_12v'}
    print('Jeep', json.dumps(jeep))
    R['jeep'] = jeep
    json.dump(R, open(os.path.join(HERE, 'coverage5c.json'), 'w'), indent=1)
