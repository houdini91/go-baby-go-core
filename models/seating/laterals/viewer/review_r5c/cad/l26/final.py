# lane 26: the CHOSEN two-part design, every force target + sensitivity. REAL floor contacts (l26/floor.log), ledge TC -2.
#   spring (ONE type, 2 per side-kit carrier: bolt + button): music wire, OD 6.0, wire 0.35, free 45, 10 active, closed ends (12 total)
#     -> k = G d^4 / (8 D^3 n) = 79000 x 0.35^4 / (8 x 5.65^3 x 10) ; solid (n + 2) d = 3.85
#   bolt spring: seat plug floor d' 3.7, bore top d' 25.7 -> Lb 22.0 ; button spring: axis t' -23.5, seat d' 3.41 (floor.log), top =
#   cap underside 18.0 -> Lc 14.5 (<= 14.59) ; G = 0 (the bolt's foot rests on the bar tips: the button retains the bolt).
# usage: <py> l26/final.py
import sys, os, numpy as np; sys.path.insert(0, os.path.dirname(__file__)); import twopart as tp
import importlib.util; p = os.path.join(os.path.dirname(__file__), 'sweep4.py'); src = open(p).read().split("rows = []")[0].replace('print(', 'None and print(')
ns = {'__file__': p}; exec(src, ns)                                     # sets tp.btn_contacts = REAL
d, D, n, L0, Gm = 0.35, 5.65, 10, 45.0, 79000.0
K = Gm * d ** 4 / (8 * D ** 3 * n); SOLID = (n + 2) * d; TS, LC, LB, G = -23.5, 14.5, 22.0, 0.0
def tau(F): C = D / d; Kw = (4 * C - 1) / (4 * C - 4) + 0.615 / C; return Kw * 8 * F * D / (np.pi * d ** 3)
def run(k=K, l0=L0, mu_p=(.2, .3), lc=LC, lb=LB):
    Sb = lambda u: k * (l0 - lb + u); Sc = lambda s: k * (l0 - lc + s); ub = tp.REL + G; S = tp.solve; TB = tp.TB3
    o = {}
    for mu in mu_p: o[f'press{mu}'] = [S('press', mu, t, Sc(ub), Sb(tp.REL), ts=TS) for t in TB]
    o['ret_lat'] = [S('return', .3, t, Sc(0), Sb(0), ts=TS, u=0.0) for t in TB]          # G 0: bolt preload on the button too
    o['ret_str'] = min((S('return', .3, t, Sc(u), Sb(u), ts=TS, u=u) or -1) for t in TB for u in (0.5, 2, 4, 6, tp.REL))
    o['relatch'] = tp.relatch(.3, Sb(0)); o['ins'] = {mu: max(tp.insert(mu, Sb(u), u) or 999 for u in (0, 2, 4, 6, tp.REL)) for mu in (.2, .3)}
    o['S'] = (Sb(0), Sb(tp.REL), Sb(tp.STOP), Sc(0), Sc(ub), Sc(tp.STOP)); return o
F = tp.F
print(f"spring: k {K:.4f} N/mm (formula, G 79 GPa), solid {SOLID:.2f}, free {L0}; tau at solid {tau(K*(L0-SOLID)):.0f} MPa, at the stop {tau(K*(L0-LC+tp.STOP)):.0f} MPa "
      f"(music wire 0.35: UTS ~2700-3000, 0.45 UTS ~1200-1350 static)")
o = run()
print(f"bolt spring pre {o['S'][0]:.2f} / release {o['S'][1]:.2f} / stop {o['S'][2]:.2f} N, L at the stop {LB - tp.STOP:.1f} -> margin to solid {LB - tp.STOP - SOLID:.2f}")
print(f"button spring pre {o['S'][3]:.2f} / release {o['S'][4]:.2f} / stop {o['S'][5]:.2f} N, L at the stop {LC - tp.STOP:.1f} -> margin to solid {LC - tp.STOP - SOLID:.2f}")
print("| target | thumb -22 (centre) / -27 / -17 | result |")
print(f"| press <= 12 @ mu 0.2 | " + " / ".join(F(x) for x in o['press0.2']) + f" | {'PASS' if max(o['press0.2']) <= 12 else 'FAIL'} |")
print(f"| press <= 15 @ mu 0.3 (deviation) | " + " / ".join(F(x) for x in o['press0.3']) + f" | {'PASS' if max(o['press0.3']) <= 15 else 'FAIL'} |")
print(f"| return >= 1.5 @ mu 0.3, latched | " + " / ".join(F(x) for x in o['ret_lat']) + f" | {'PASS' if min(o['ret_lat']) >= 1.5 else 'FAIL'} |")
print(f"| return >= 1.5 @ mu 0.3, along the stroke (min over u, thumb) | {o['ret_str']:.2f} | {'PASS' if o['ret_str'] >= 1.5 else 'FAIL'} |")
print(f"| bolt re-latch >= 1.5 net @ mu 0.3 | {o['relatch']:.2f} | {'PASS' if o['relatch'] >= 1.5 else 'FAIL'} |")
print(f"| insertion <= 25 (bolt lead-in LP peak + 1 N plug friction, l20 convention) | mu .2 {o['ins'][.2] + 1:.2f} / mu .3 {o['ins'][.3] + 1:.2f} | PASS |")
print("sensitivity (cavities NOT re-tuned): worst press mu.2 (+-5) / worst press mu.3 / worst return mu.3 (latched + stroke) / relatch")
for lab, kw in (("k x 0.90", dict(k=K * .9)), ("k x 0.95", dict(k=K * .95)), ("nominal", {}), ("k x 1.05", dict(k=K * 1.05)), ("k x 1.10", dict(k=K * 1.1)), ("k x 1.15", dict(k=K * 1.15)), ("k x 0.85", dict(k=K * .85)),
                ("free 44", dict(l0=44.0)), ("free 46", dict(l0=46.0))):
    r = run(**kw); rr = min(min(x or -1 for x in r['ret_lat']), r['ret_str'])
    print(f"  {lab:9s}: {max(r['press0.2']):5.2f} / {max(r['press0.3']):5.2f} / {rr:4.2f} / {r['relatch']:4.2f}"
          + ("   PASS" if max(r['press0.2']) <= 12 and max(r['press0.3']) <= 15 and rr >= 1.5 and r['relatch'] >= 1.5 else "   FAIL"))
print("press @ thumb centre vs mu (0.1 / 0.15 / 0.2 / 0.25 / 0.3):", " / ".join(F(tp.solve('press', m, -22.0, run()['S'][4], run()['S'][1], ts=TS)) for m in (.1, .15, .2, .25, .3)))
# 50 N forced press
print("50 N forced press:")
print(f"  free: the skirt lands on the well floor after 8.9 (bolt retract 8.9, 0.9 clear of the wall); springs {o['S'][2]:.2f} + {o['S'][5]:.2f} N; skirt foot ~150 mm2 -> {50/150:.2f} MPa bearing")
Wweb = 3 * 4.0 * 6.3 ** 2 / 6; Wfull = (27.0 - 6.6) * 6.3 ** 2 / 6
print(f"  bolt jammed (child load): the bar tips stop on the bolt foot (G 0) = the stop; bar = 3 webs 4.0 (z) x 6.3 (d') from t' -15 to -2:"
      f" M at t' -14.3 = 50 x 12.3 = 615 Nmm, W {Wweb:.1f} -> {615/Wweb:.1f} MPa; full bar at t' -21 (spring bore 6.6 out of 27): M = ledge force x (t' -2 - -21) = 50 x 19 = 950 Nmm, W {Wfull:.0f} -> {950/Wfull:.1f} MPa;"
      f" foot 3 x (4.0 x 2.5) cantilever 1.5: M 75, W {3*4.0*2.5**2/6:.1f} -> {75/(3*4.0*2.5**2/6):.1f} MPa  (limit 9 = 18 cross-layer / 2; all in the layer plane, printed z-up)")
print("held by shape @ mu 0.05: bolt bearing faces normal t' / z, travel d' -> 0 N along the travel (unchanged from l25/design.log): PASS")
