# lane 26: fine sweep in the window found by sweep2 (soft, long spring; bolt cavity Lb <= 22 (bore top d' 25.7), button cavity Lc
# in [stop 8.9 + solid + 1, 16.5]). Spring = OD 6 x d x L0, n active; k = G d^4 / (8 D^3 n), D = 6 - d, solid = (n + 2) d.
# usage: <py> l26/sweep3.py
import sys, os, numpy as np; sys.path.insert(0, os.path.dirname(__file__)); from sweep import evaluate
GSS = 69000.0
def k_of(d, n, G=GSS): D = 6.0 - d; return G * d ** 4 / (8 * D ** 3 * n)
def tau(F, d): D = 6.0 - d; C = D / d; Kw = (4 * C - 1) / (4 * C - 4) + 0.615 / C; return Kw * 8 * F * D / (np.pi * d ** 3)
rows = []
for d in (0.35, 0.4, 0.45):
    for n in range(6, 17):
        k = k_of(d, n); solid = (n + 2) * d
        for L0 in (35.0, 40.0, 45.0, 50.0):
            for Lb in (20.0, 21.0, 22.0):
                for Lc in np.arange(8.9 + solid + 1.0, 16.51, 0.5):
                    o = evaluate(k, L0, solid, Lb, Lc, -2.0, 0.3)
                    if o['ret3'] < 1.5 or o['relatch3'] < 1.5: continue
                    rows.append((o['press2'], d, n, k, solid, L0, Lb, Lc, o, tau(k * (L0 - solid), d)))
rows.sort(key=lambda r: r[0])
print("d    n   k      solid L0   Lb   Lc   | Sb pre-rel   Sc pre-rel  | press mu.2 max (centre) mu.3 max | ret mu.3 | relatch | ins mu.3 | margins | tau@solid")
for p, d, n, k, solid, L0, Lb, Lc, o, ts in rows[:30]:
    print(f"{d:.2f} {n:2d} {k:.3f} {solid:5.2f} {L0:4.0f} {Lb:4.1f} {Lc:5.2f} | {o['Sbpre']:4.2f}-{o['Sbrel']:4.2f}  {o['Scpre']:4.2f}-{o['Screl']:4.2f} |"
          f" {o['press2']:6.2f} ({o['press2_c']:5.2f}) {o['press3']:6.2f} | {o['ret3']:4.2f} | {o['relatch3']:4.2f} | {o['ins3']:5.2f} | {o['mb']:4.1f}/{o['mc']:4.1f} | {ts:4.0f} MPa")
print(f"{len(rows)} candidates meet return + relatch; {sum(1 for r in rows if r[0] <= 12)} also press mu.2 <= 12; {sum(1 for r in rows if r[0] <= 12 and r[8]['press3'] <= 15)} also mu.3 <= 15")
