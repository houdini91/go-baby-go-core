# lane 26: the same spring type, BUTTON = 2 springs (t' -24.0 seat 3.78 -> top 18.0, L <= 14.22; t' -19.0 seat -0.4 -> top in a bar
# pocket <= 17.5, L <= 17.9) + BOLT = 1 spring (Lb 22). Two button springs at one L act as 2 S at the mid line -21.5 (resultant).
# REAL floor contacts (l26/sweep4.py). usage: <py> l26/twin.py
import sys, os, numpy as np; sys.path.insert(0, os.path.dirname(__file__)); import twopart
import importlib.util; p = os.path.join(os.path.dirname(__file__), 'sweep4.py'); src = open(p).read().split("rows = []")[0].replace('print(', 'None and print(')
ns = {'__file__': p}; exec(src, ns); ev = ns['evaluate']
print("per 1 N total button force at the resultant line, mu .2 press thumb -22/-27/-17 | return mu.3 latched:")
for ts in (-23.5, -21.5):
    print(f"  TS {ts}: press " + "/".join(twopart.F(twopart.solve('press', .2, t, 1.0, 0, ts=ts, engaged=False)) for t in twopart.TB3)
          + " | ret " + "/".join(twopart.F(twopart.solve('return', .3, t, 1.0, 0, ts=ts, engaged=False)) for t in twopart.TB3))
def ev2(k, L0, solid, Lb, Lc):   # 2 button springs at Lc: k_total 2k at -21.5; bolt 1 x k
    o = ev(k, L0, solid, Lb, Lc, -21.5)   # evaluate uses one k for both; rebuild with 2x on the button
    S = twopart.solve; Sb = lambda u: k * (L0 - Lb + u); Sc = lambda s: 2 * k * (L0 - Lc + s); ub = twopart.REL + 0.3; TB = twopart.TB3
    r = dict(press2=max((S('press', .2, t, Sc(ub), Sb(twopart.REL), ts=-21.5) or 99) for t in TB),
             press3=max((S('press', .3, t, Sc(ub), Sb(twopart.REL), ts=-21.5) or 99) for t in TB),
             press2c=S('press', .2, -22.0, Sc(ub), Sb(twopart.REL), ts=-21.5) or 99,
             ret=min(min((S('return', .3, t, Sc(0), 0, ts=-21.5, engaged=False) or -1) for t in TB),
                     min((S('return', .3, t, Sc(0.3 + u), Sb(u), ts=-21.5, u=u) or -1) for t in TB for u in (0.05, 4.0, twopart.REL))),
             relatch=twopart.relatch(.3, Sb(0)) or -1, sb=(Sb(0), Sb(twopart.REL)), sc=(Sc(0), Sc(ub)), mc=Lc - 8.9 - solid, mb=Lb - 8.6 - solid)
    return r
def k_of(d, n, G=79000.0): D = 6.0 - d; return G * d ** 4 / (8 * D ** 3 * n)
def tau(F, d): D = 6.0 - d; C = D / d; Kw = (4 * C - 1) / (4 * C - 4) + 0.615 / C; return Kw * 8 * F * D / (np.pi * d ** 3)
rows = []
for d in (0.3, 0.35, 0.4):
    for n in range(4, 16):
        k = k_of(d, n); solid = (n + 2) * d
        for L0 in (20.0, 25.0, 30.0, 35.0):
            for Lc in np.arange(8.9 + solid + 1.0, 14.21, 0.5):
                for Lb in (16.0, 18.0, 20.0, 22.0):
                    if Lb - 8.6 - solid < 1: continue
                    o = ev2(k, L0, solid, Lb, Lc)
                    if o['ret'] >= 1.5 and o['relatch'] >= 1.5:
                        m = min((12 - o['press2']) / 12, (15 - o['press3']) / 15, (o['ret'] - 1.5) / 1.5, (o['relatch'] - 1.5) / 1.5)
                        rows.append((m, d, n, k, solid, L0, Lc, Lb, o, tau(k * (L0 - solid), d)))
rows.sort(key=lambda r: -r[0])
print("MUSIC WIRE (G 79). best min relative margin over {press mu.2 +-5 <= 12, mu.3 <= 15, return >= 1.5, relatch >= 1.5}:")
for m, d, n, k, solid, L0, Lc, Lb, o, ts in rows[:12]:
    print(f"  OD6 x {d} x {L0:.0f}, {n} active: k {k:.3f} solid {solid:.2f} | Lc {Lc:5.2f} Lb {Lb:4.1f} | margin {100*m:5.1f} % | press mu.2 {o['press2']:5.2f} ({o['press2c']:5.2f})"
          f" mu.3 {o['press3']:5.2f} | ret {o['ret']:4.2f} | relatch {o['relatch']:4.2f} | Sb {o['sb'][0]:.2f}-{o['sb'][1]:.2f} Sc(2x) {o['sc'][0]:.2f}-{o['sc'][1]:.2f} | margins {o['mb']:.1f}/{o['mc']:.1f} | tau@solid {ts:.0f} MPa")
