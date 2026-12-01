# lane 26: targeted sweep. TC -2 (probe.log: any bolt tab is worse). Bolt spring latched Lb = min(22.0, L0 - SbPre/k) (bore top d' <= 25.7);
# button spring Lc = min(16.5, L0 - ScPre/k). Reports every target per candidate. usage: <py> l26/sweep2.py
import sys, os; sys.path.insert(0, os.path.dirname(__file__)); from sweep import evaluate
print("k     L0   solid |  Lb    Lc  | Sb pre-rel  Sc pre-rel | press mu.2 max (centre)  mu.3 max | ret mu.3 (lat/eng) | relatch | ins mu.2/.3 | margin b/c")
for k in (0.08, 0.10, 0.12, 0.14, 0.16, 0.20):
    for L0 in (30.0, 35.0, 40.0, 45.0):
        solid = 4.8 if L0 <= 40 else 5.6
        Lb = min(22.0, L0 - 1.8 / k); Lc = min(16.5, L0 - 2.6 / k)
        if Lc < 8.9 + solid + 1 or Lb < 8.6 + solid + 1: continue
        o = evaluate(k, L0, solid, Lb, Lc, -2.0, 0.3)
        flag = 'PASS' if (o['press2'] <= 12 and o['ret3'] >= 1.5 and o['relatch3'] >= 1.5 and o['ins3'] <= 25) else '    '
        print(f"{k:.2f} {L0:4.0f} {solid:4.1f} | {Lb:5.2f} {Lc:5.2f} | {o['Sbpre']:4.2f}-{o['Sbrel']:4.2f}  {o['Scpre']:4.2f}-{o['Screl']:4.2f} | {o['press2']:6.2f} ({o['press2_c']:5.2f}) {o['press3']:6.2f}"
              f" | {o['ret3']:4.2f} ({o['ret3_lat']:4.2f}/{o['ret3_eng']:4.2f}) | {o['relatch3']:4.2f} | {o['ins2']:5.2f}/{o['ins3']:5.2f} | {o['mb']:4.1f}/{o['mc']:4.1f} {flag}")
