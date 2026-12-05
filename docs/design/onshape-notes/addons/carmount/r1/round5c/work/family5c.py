#!/usr/bin/env python3
"""round 5c: one wedge per angle? For each used config: the T0 range that works with the chair in the page-8 pose (+2), and,
for ONE wedge per angle (T0 = the largest needed), how far forward the chair must sit in the other cars (legroom cost).
Same model as coverage5c.py (imported)."""
import json, os, numpy as np
import coverage5c as C
D = C.D


def need(r):
    oks = [T0 for T0 in np.arange(3.0, 61.0, 1.0) if (lambda o: o and o['ok'])(C.one(r, float(T0)))]
    return (min(oks), max(oks)) if oks else None


def shift_for(r, T0):
    for sh in np.arange(0.0, 41.0, 1.0):
        rr = dict(r, gap=[None if v is None else v + sh for v in r['gap']])
        o = C.one(rr, T0)
        if o and o['ok']: return float(sh), o
    return None, None


out = {}
for mode in 'AB':
    for th in (0, 10, 20, 30):
        ks = [k for k, r in D['rows'].items() if r['mode'] == mode and r['deg'] == th and C.used(r)]
        if not ks: continue
        nd = {D['rows'][k]['car']: need(D['rows'][k]) for k in ks}
        lows = [v[0] for v in nd.values() if v]
        T0 = max(lows) if lows else None
        sh = {}; lifts = []; tmax = None
        for k in ks:
            s, o = shift_for(D['rows'][k], T0) if T0 else (None, None)
            sh[D['rows'][k]['car']] = s
            if o: lifts.append(o['lift']); tmax = o['tmax']
        cov = sum(1 for v in sh.values() if v is not None)
        out[f'{mode}{th}'] = dict(T0_one_wedge=T0, wedge_bottom=tmax, covered=f'{cov}/{len(ks)}', no_T0=[c for c, v in nd.items() if not v],
                                  forward_mm=dict(max=max([v for v in sh.values() if v is not None], default=None),
                                                  median=float(np.median([v for v in sh.values() if v is not None])) if cov else None),
                                  lift=[min(lifts), max(lifts)] if lifts else None, need=nd, shift=sh)
        print(mode, th, {k: v for k, v in out[f'{mode}{th}'].items() if k not in ('need', 'shift')})
json.dump(out, open(os.path.join(C.HERE, 'family5c.json'), 'w'), indent=1)
