# lane 26: design sweep for the two-part layout. Spring = ONE type (k, free L0, solid Ls); bolt spring latched length Lb, button
# spring latched length Lc (<= 16.5: seat 1.5 -> cap underside 18.0; shorter = a seat boss), ledge t' TC, lost motion G.
# usage: <py> l26/sweep.py
import sys, os, itertools, numpy as np
sys.path.insert(0, os.path.dirname(__file__)); from twopart import solve, insert, relatch, TB3, REL, STOP, F
def evaluate(k, L0, Ls, Lb, Lc, tc, G=0.3, quiet=True):
    Sb = lambda u: k * (L0 - Lb + u); Sc = lambda s: k * (L0 - Lc + s)
    ub = REL + G                                                      # button travel at bolt release
    out = {}
    out['press2'] = max((solve('press', .2, t, Sc(ub), Sb(REL), tc=tc) or 99) for t in TB3)
    out['press3'] = max((solve('press', .3, t, Sc(ub), Sb(REL), tc=tc) or 99) for t in TB3)
    out['press2_c'] = solve('press', .2, -22.0, Sc(ub), Sb(REL), tc=tc) or 99
    # return: latched (ledge open, Sc preload) and engaged along the stroke (bolt pushes the button through the ledge)
    r_lat = min((solve('return', .3, t, Sc(0), 0, engaged=False) or -1) for t in TB3)
    r_eng = min((solve('return', .3, t, Sc(G + u), Sb(u), tc=tc, u=u) or -1) for t in TB3 for u in (0.05, 2.0, 4.0, 6.0, REL))
    out['ret3'] = min(r_lat, r_eng); out['ret3_lat'] = r_lat; out['ret3_eng'] = r_eng
    out['relatch3'] = relatch(.3, Sb(0.0)) or -1
    out['ins3'] = max((insert(.3, Sb(u), u) or 999) for u in (0.0, 2.0, 4.0, 6.0, REL))
    out['ins2'] = max((insert(.2, Sb(u), u) or 999) for u in (0.0, 2.0, 4.0, 6.0, REL))
    out['mb'] = Lb - (STOP - G) - Ls; out['mc'] = Lc - STOP - Ls
    out['Sbpre'], out['Sbrel'], out['Scpre'], out['Screl'] = Sb(0), Sb(REL), Sc(0), Sc(ub)
    out['stop_b'], out['stop_c'] = Sb(STOP - G), Sc(STOP)
    return out
def ok(o, Pmax=12.0):
    return o['press2'] <= Pmax and o['ret3'] >= 1.5 and o['relatch3'] >= 1.5 and o['ins3'] + 0 <= 25 and o['mb'] >= 1 and o['mc'] >= 1
if __name__ == '__main__':
    G = 0.3
    # candidate spring types (OD 6): (name, d, n_active, L0); rate k = G d^4 / (8 D^3 n), D = 6 - d, solid = (n + 2) d (closed ends)
    def k_of(d, n, Gm): D = 6.0 - d; return Gm * d ** 4 / (8 * D ** 3 * n)
    types = []
    for d in (0.4, 0.45, 0.5):
        for n in (6, 8, 10, 12):
            for L0 in (20.0, 25.0, 30.0):
                Ls = (n + 2) * d
                if L0 / (n) < d * 1.3: continue
                types.append((f"OD6 x {d} x {L0:.0f}, {n} active", k_of(d, n, 69000.0), L0, Ls))
    print(f"{len(types)} spring types (stainless G 69 GPa); per type: best (Lb, Lc, TC) by press mu.2 subject to the other targets")
    res = []
    for nm, k, L0, Ls in types:
        best = None
        for Lb in np.arange(10.0, 22.01, 1.0):
            for Lc in np.arange(10.5, 16.51, 1.0):
                for tc in (-2.0, -6.0, -10.0, -14.0, -18.0, -21.0):
                    o = evaluate(k, L0, Ls, Lb, Lc, tc, G)
                    if o['mb'] < 1 or o['mc'] < 1: continue
                    if ok(o, 99) and (best is None or o['press2'] < best[1]['press2']): best = ((Lb, Lc, tc), o)
        if best: res.append((best[1]['press2'], nm, k, L0, Ls, best))
    res.sort()
    for p, nm, k, L0, Ls, ((Lb, Lc, tc), o) in res[:25]:
        print(f"{nm:28s} k {k:.3f} solid {Ls:4.1f} | Lb {Lb:4.1f} Lc {Lc:4.1f} TC {tc:5.1f} | press mu.2 {o['press2']:5.2f} (centre {o['press2_c']:5.2f}) mu.3 {o['press3']:5.2f}"
              f" | ret mu.3 {o['ret3']:4.2f} (lat {o['ret3_lat']:4.2f} eng {o['ret3_eng']:4.2f}) | relatch {o['relatch3']:4.2f} | ins mu.2/.3 {o['ins2']:5.2f}/{o['ins3']:5.2f}"
              f" | margin b/c {o['mb']:4.1f}/{o['mc']:4.1f} | Sb {o['Sbpre']:.2f}-{o['Sbrel']:.2f} Sc {o['Scpre']:.2f}-{o['Screl']:.2f}")
    if not res: print("NO spring type meets return/relatch/insert/margin at any (Lb, Lc, TC)")
