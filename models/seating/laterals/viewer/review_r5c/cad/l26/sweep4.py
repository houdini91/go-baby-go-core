# lane 26: the two-part layout with the REAL well floor (l26/floor.log: floor >= child face + 1.2 = 4.16 @ t' -29 ... -1.24 @ -21).
#   skirt bottom follows the floor (+ stop 8.9) -> front guide (t' -29) d' [13.06, 17.5], rear guide (t' -21) d' [7.66, 18.0];
#   button spring at TS, seat = max floor under its Ø6.6 bore, Lc <= 18.0 - seat.  Variants: lane 25 contacts (reference) vs real.
# usage: <py> l26/sweep4.py
import sys, os, numpy as np; sys.path.insert(0, os.path.dirname(__file__)); import twopart, sweep
FL = dict(zip(range(-29, -20), (4.16, 4.07, 3.66, 2.40, 0.94, -0.25, -0.85, -1.13, -1.24)))
def floor_at(t): ts = np.arange(-29, -20); return float(np.interp(t, ts, [FL[int(x)] for x in ts]))
def seat(ts): return max(floor_at(x) for x in np.linspace(ts - 3.3, min(ts + 3.3, -21.0), 15))
REAL = lambda: [(-29.0, d, +1.0) for d in np.linspace(13.06, 17.5, 5)] + [(-21.0, d, -1.0) for d in np.linspace(7.66, 18.0, 5)]
L25 = twopart.btn_contacts
GSS, GMW = 69000.0, 79000.0
def k_of(d, n, G): D = 6.0 - d; return G * d ** 4 / (8 * D ** 3 * n)
print("per 1 N, mu .2, thumb -22/-27/-17 | bolt spring (TC -2) | button spring at TS | return mu.3 latched per 1 N")
for nm, fn in (("lane 25 contacts", L25), ("REAL floor", REAL)):
    twopart.btn_contacts = fn
    for ts in (-25.0, -24.0, -23.5):
        print(f"  {nm:16s} TS {ts:5.1f}: bolt " + "/".join(twopart.F(twopart.solve('press', .2, t, 0, 1.0)) for t in twopart.TB3)
              + " | btn " + "/".join(twopart.F(twopart.solve('press', .2, t, 1.0, 0, ts=ts, engaged=False)) for t in twopart.TB3)
              + " | ret " + "/".join(twopart.F(twopart.solve('return', .3, t, 1.0, 0, ts=ts, engaged=False)) for t in twopart.TB3)
              + f" | seat {seat(ts):.2f} -> Lc max {18.0 - seat(ts):.2f}")
twopart.btn_contacts = REAL
# evaluate() in sweep uses ts default -25: patch a TS-aware evaluate
def evaluate(k, L0, Ls, Lb, Lc, ts, G=0.3):
    Sb = lambda u: k * (L0 - Lb + u); Sc = lambda s: k * (L0 - Lc + s); ub = twopart.REL + G; S = twopart.solve
    o = dict(press2=max((S('press', .2, t, Sc(ub), Sb(twopart.REL), ts=ts) or 99) for t in twopart.TB3),
             press3=max((S('press', .3, t, Sc(ub), Sb(twopart.REL), ts=ts) or 99) for t in twopart.TB3),
             press2c=S('press', .2, -22.0, Sc(ub), Sb(twopart.REL), ts=ts) or 99, press3c=S('press', .3, -22.0, Sc(ub), Sb(twopart.REL), ts=ts) or 99)
    rl = min((S('return', .3, t, Sc(0), 0, ts=ts, engaged=False) or -1) for t in twopart.TB3)
    re = min((S('return', .3, t, Sc(G + u), Sb(u), ts=ts, u=u) or -1) for t in twopart.TB3 for u in (0.05, 4.0, twopart.REL))
    o.update(ret3=min(rl, re), relatch=twopart.relatch(.3, Sb(0)) or -1, ins3=max((twopart.insert(.3, Sb(u), u) or 999) for u in (0, 4, twopart.REL)),
             mb=Lb - (twopart.STOP - G) - Ls, mc=Lc - twopart.STOP - Ls, sb=(Sb(0), Sb(twopart.REL)), sc=(Sc(0), Sc(ub)))
    return o
rows = []
for d in (0.3, 0.35, 0.4):
    for n in range(5, 15):
        for Gm, mat in ((GSS, 'SS'), (GMW, 'MW')):
            k = k_of(d, n, Gm); solid = (n + 2) * d
            for L0 in (30.0, 35.0, 40.0, 45.0, 50.0):
                for ts in (-25.0, -24.0, -23.5):
                    Lcmax = 18.0 - seat(ts)
                    for Lc in np.arange(8.9 + solid + 1.0, Lcmax + 0.01, 0.5):
                        for Lb in (20.0, 22.0):
                            o = evaluate(k, L0, solid, Lb, Lc, ts)
                            if o['ret3'] >= 1.5 and o['relatch'] >= 1.5 and o['mb'] >= 1: rows.append((o['press2'], d, n, mat, k, solid, L0, ts, Lc, Lb, o))
rows.sort(key=lambda r: r[0])
print("d    n  mat k      solid L0   TS    Lc    Lb  | Sb pre-rel  Sc pre-rel | press mu.2 max (ctr)  mu.3 max (ctr) | ret | relatch | ins mu.3 | margins")
for p, d, n, mat, k, solid, L0, ts, Lc, Lb, o in rows[:20]:
    print(f"{d:.2f} {n:2d} {mat} {k:.3f} {solid:5.2f} {L0:4.0f} {ts:5.1f} {Lc:5.2f} {Lb:4.1f} | {o['sb'][0]:4.2f}-{o['sb'][1]:4.2f} {o['sc'][0]:4.2f}-{o['sc'][1]:4.2f} |"
          f" {o['press2']:6.2f} ({o['press2c']:5.2f}) {o['press3']:6.2f} ({o['press3c']:5.2f}) | {o['ret3']:4.2f} | {o['relatch']:4.2f} | {o['ins3']:5.2f} | {o['mb']:4.1f}/{o['mc']:4.1f}")
print(f"{len(rows)} candidates meet return + relatch + margins; {sum(1 for r in rows if r[0] <= 12)} also press mu.2 <= 12 (thumb +-5); "
      f"{sum(1 for r in rows if r[0] <= 12 and r[10]['press3'] <= 15)} also mu.3 <= 15; centre-only mu.2 <= 12: {sum(1 for r in rows if r[10]['press2c'] <= 12)}")
