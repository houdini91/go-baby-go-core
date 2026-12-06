#!/usr/bin/env python3
"""round 5b coverage: the sliding wedge pad + chair-back slots, over range.json (13 cars x A/B x 0/10/20/30).
Pad per angle: wedge, angle a = tilt + 5 deg to the (ESTIMATE, vertical) car seat-back face; thin end T0 = 3 mm at the top,
thick end TMAX; length L = min(LMAX, (TMAX - T0) / tan a). Pushed up from the front, it stops where the gap = T0 (s_top).
Screws (2, side by side, x +-30) can go at any s that is (1) inside a chair slot (end margin 4), (2) inside the pad's own slots
(end margin 8), (3) lands on the face >= 10 below the rim. Reports per config: covered?, screw s, pad thickness there,
screw length. Usage: coverage.py [slot set] ; slot sets: base | base+mid"""
import json, math, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(HERE, 'range.json'))); SS = np.array(D['SS'])
SLOTS = {'base': [(50.0, 142.0)], 'base+mid': [(50.0, 142.0), (172.0, 262.0)], 'none(ctl)': []}
WALL = {'base': 20.0, 'mid': 20.0}
SEATIN_FITS = {'pw_jeep_wrangler_12v', 'pw_barbie_jeep_wrangler_12v', 'pw_dune_racer_12v', 'pp_jd_gator_xuv_12v', 'pp_polaris_rzr900_12v',
               'costway_offroad_ty327424_12v', 'pw_lightning_mcqueen_12v', 'bcp_chevrolet_silverado_12v'}   # page 8 fit table, seat in 0/10
SEATOUT30 = {'pw_jeep_wrangler_12v', 'pw_barbie_jeep_wrangler_12v', 'pw_dune_racer_12v', 'pp_jd_gator_xuv_12v', 'pp_polaris_rzr900_12v',
             'costway_offroad_ty327424_12v', 'bcp_jumbo_jeep_truck_12v'}
T0 = 3.0
DELTA = 2.0          # chair stands 2 mm further forward than the page-8 pose (3 mm off the rim): the pad's thin end then reaches the rim


TMAX = {0: 25.0, 10: 25.0, 20: 35.0, 30: 35.0}      # chosen pad family (thick end, mm)


def pad(th, tmax=25.0, lmax=90.0):
    if tmax is None: tmax = TMAX[th]
    a = math.radians(th + 5); L = min(lmax, (tmax - T0) / math.tan(a)); return a, L


def one(r, slots, tmax, lmax):
    g = np.array([np.nan if v is None else v for v in r['gap']]) + DELTA; b = np.array([np.nan if v is None else v for v in r['below']])
    a, L = pad(r['deg'], tmax, lmax)
    ok = (~np.isnan(g)) & (b >= 10.0)
    face = (~np.isnan(g)) & (b > 0.5)
    idx = np.where(face)[0]
    if len(idx) == 0: return None
    # pushed up from below: it stops where the gap first narrows to T0 (scan upward on the face below the rim)
    s_top = None
    for i in idx:
        if g[i] < T0: break
        s_top = float(SS[i])
    if s_top is None: return None
    best = None; valid = []
    for s0, s1 in slots:
        for i, s in enumerate(SS):
            if not (s0 + 4 <= s <= s1 - 4): continue
            if not (s_top - L + 8 <= s <= s_top - 8): continue
            if not ok[i]: continue
            t = T0 + (s_top - s) * math.tan(a)
            if abs(t - g[i]) > 4.0: continue                     # pad face must meet the wall here (+-4 mm: bumps, rake)
            valid.append(float(s))
            if best is None or s > best[0]: best = (float(s), t, float(g[i]))
    if best is None: return dict(ok=False, s_top=s_top, L=round(L))
    s, t, gg = best
    pair2 = any(abs(v - s) >= 25 for v in valid)              # room for a 2nd pair of screws 25 mm away
    Ls = 3 + 20 + t + 2.5 + 3                                     # washer + chair wall + pad + skin + tip
    return dict(ok=True, pair2=bool(pair2), s=s, s_top=s_top, pad_t=round(t, 1), gap=gg, screw=int(5 * math.ceil(Ls / 5)), L=round(L))


def table(slots, tmax=25.0, lmax=90.0, quiet=False):
    res = {}
    for k, r in D['rows'].items():
        res[k] = one(r, SLOTS[slots] if isinstance(slots, str) else slots, tmax, lmax)
    cnt = {}
    for mode in 'AB':
        for th in (0, 10, 20, 30):
            ks = [k for k, r in D['rows'].items() if r['mode'] == mode and r['deg'] == th]
            rec = [k for k in ks if (mode == 'A' and th <= 10 and D['rows'][k]['car'] in SEATIN_FITS) or (mode == 'B' and (th < 30 or D['rows'][k]['car'] in SEATOUT30))]
            n = sum(1 for k in ks if res[k] and res[k]['ok']); nr = sum(1 for k in rec if res[k] and res[k]['ok'])
            ss = [res[k]['s'] for k in ks if res[k] and res[k]['ok']]; ts = [res[k]['pad_t'] for k in ks if res[k] and res[k]['ok']]
            sc = [res[k]['screw'] for k in ks if res[k] and res[k]['ok']]
            p2 = sum(1 for k in rec if res[k] and res[k]['ok'] and res[k]['pair2'])
            cnt[f'{mode}{th}'] = dict(all=f'{n}/{len(ks)}', used=f'{nr}/{len(rec)}', pair2=f'{p2}/{len(rec)}', s=[min(ss), max(ss)] if ss else None,
                                      pad_t=[min(ts), max(ts)] if ts else None, screw=[min(sc), max(sc)] if sc else None,
                                      miss=sorted(D['rows'][k]['car'] for k in rec if not (res[k] and res[k]['ok'])))
    if not quiet:
        print(f'--- slots {slots}, pad TMAX {tmax}, LMAX {lmax}')
        for k, v in cnt.items(): print(k, v)
    return res, cnt


if __name__ == '__main__':
    out = {}
    for sl in ('base', 'base+mid'):
        for tm in (25.0, 35.0, None):
            _, c = table(sl, tm, quiet=tm is not None); out[f'{sl}|{tm or "family"}'] = c
    res, _ = table('base+mid', None, quiet=True)
    json.dump({k: v for k, v in res.items()}, open(os.path.join(HERE, 'coverage_rows.json'), 'w'), indent=0)
    for th in (0, 10, 20, 30):
        a, L = pad(th, None); print(f'pad {th}: angle {th + 5} deg, {T0:.0f} -> {TMAX[th]:.0f} mm, length {L:.0f}')
    _, c = table('none(ctl)', None, quiet=True); out['CONTROL no slot'] = c
    _, c = table('base+mid', None, 10.0, quiet=True); out['CONTROL 10 mm pad'] = c
    json.dump(out, open(os.path.join(HERE, 'coverage.json'), 'w'), indent=1)
