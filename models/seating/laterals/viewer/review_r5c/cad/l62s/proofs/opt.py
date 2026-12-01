"""For a spring (d, OD, n, L0, G): pick the bolt installed length LB (max that keeps re-latch >= 1.5 at -15 %) and the button
installed length BI (max <= BI_MAX that keeps return >= 1.5 at -15 %), then check press <= 13.3 at +15 % and the solid margins."""
import sys, json, math
from ev import ev
LB_MAX, BI_MAX, STOP = 19.4, 14.3, 8.9
def spring(d, od, n, L0, G, sid=None):
    D = od - d; return dict(sid=sid or f'{d}x{od}x{L0} n{n} G{G//1000}k', d=d, od=od, n=n, L0=L0, G=G, solid=round((n + 2) * d, 3),
                            k=G * d**4 / (8 * D**3 * n))
def bis(f, lo, hi, it=18):
    # largest x in [lo,hi] with f(x) True, f decreasing-true; None if f(lo) False
    if not f(lo): return None
    if f(hi): return hi
    for _ in range(it):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if f(m) else (lo, m)
    return lo
def design(sp, lo_ks=0.85, hi_ks=1.15, tgt=1.5, pmax=13.3, solid_tol=0.0):
    smin = sp['solid'] + solid_tol + 1.0 + STOP
    LB = bis(lambda L: ev(sp, L, BI_MAX, lo_ks)['relatch'] >= tgt, smin, LB_MAX)
    if LB is None: return dict(sp=sp, ok=False, why=f're-latch < {tgt} at KS {lo_ks} even at LB = solid limit {smin:.2f}')
    LB = math.floor(LB * 10) / 10
    BI = bis(lambda L: ev(sp, LB, L, lo_ks)['ret'] >= tgt, min(smin, BI_MAX), BI_MAX)
    if smin > BI_MAX: return dict(sp=sp, ok=False, why=f'button: solid + 1 + stroke = {smin:.2f} > {BI_MAX} (no room)', LB=LB)
    BI = math.floor(BI * 10) / 10
    r = {ks: ev(sp, LB, BI, ks) for ks in (lo_ks, 1.0, hi_ks)}
    ok = r[hi_ks]['press'] <= pmax and r[lo_ks]['relatch'] >= tgt and r[lo_ks]['ret'] >= tgt and r[1.0]['solidm'] - solid_tol >= 1.0
    return dict(sp=sp, ok=ok, LB=LB, BI=BI, r=r)
if __name__ == '__main__':
    sp = spring(0.30, 5.54, 10.14, 44.45, 79000 * 0.061 / spring(0.30, 5.54, 10.14, 44.45, 79000)['k'], 'Lee'); sp['solid'] = 4.01
    out = design(sp); print(out['LB'], out['BI'], {k: {a: round(float(b), 2) for a, b in v.items()} for k, v in out['r'].items()}, out['ok'])
