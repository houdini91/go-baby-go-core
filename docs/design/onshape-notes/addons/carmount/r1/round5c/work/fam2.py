#!/usr/bin/env python3
"""round 5c: best TWO wedges per angle (thin / thick top), seat in 0/10 + seat out 0-30 used configs; a config is covered by a
wedge when it works with the chair <= FWD mm forward of the page-8 pose (+2). Exhaustive over T0 pairs 3..60."""
import json, os, numpy as np, itertools
import coverage5c as C
import family5c as F
D = C.D; FWD = 6.0
out = {}
for th in (0, 10, 20, 30):
    ks = [k for k, r in D['rows'].items() if r['deg'] == th and C.used(r)]
    T = np.arange(3.0, 61.0, 1.0)
    ok = {}
    for k in ks:
        r = D['rows'][k]; row = {}
        for T0 in T:
            sh, o = F.shift_for(r, float(T0))
            if sh is not None and sh <= FWD: row[float(T0)] = (sh, o['lift'])
        ok[k] = row
    best = None
    for a, b in itertools.combinations(T, 2):
        cov = [k for k in ks if a in ok[k] or b in ok[k]]
        sc = (len(cov), -b)
        if best is None or sc > best[0]: best = (sc, a, b, cov)
    _, a, b, cov = best
    miss = sorted(k for k in ks if k not in cov)
    lifts = [min((ok[k][t][1] for t in (a, b) if t in ok[k])) for k in cov]
    out[th] = dict(thin=a, thick=b, covered=f'{len(cov)}/{len(ks)}', miss=miss, lift=[min(lifts), max(lifts)],
                   uses_thick=sum(1 for k in cov if a not in ok[k]),
                   bottom_mm=[round(a + 62 * np.tan(np.radians(th + 5)), 1), round(b + 62 * np.tan(np.radians(th + 5)), 1)])
    print(th, out[th])
json.dump(out, open(os.path.join(C.HERE, 'fam2.json'), 'w'), indent=1)
