"""Sideways tip at 15 deg (offshelf §5, legs restricted) with the chair at 30 deg tilt, per car class and geometry family.
Conservative: chair + 5y P95 child (25.6 kg) only; the car's own mass (15-30 kg, low CG) is IGNORED, which only helps.
CG z per pose from fit_legroom.json (deck frame). Ledge height above ground S/M/L 180/220/260, mode A adds a 55 mm seat
cushion, mount stack 35 (rails + wedge base); half-track (tyre contact) = (overall W - 90)/2 with W 580/700/880. ALL ESTIMATE.
Margin = half_track / (h_cg * tan 15). Control: a 600 mm high CG on a 300 W toy must FAIL (margin < 1)."""
import json, math
rows = json.load(open('fit_legroom.json'))['rows']
LEDGE = dict(S=180, M=220, L=260); W = dict(S=580, M=700, L=880); t15 = math.tan(math.radians(15))
print(f"{'car':3s} {'family':12s} {'mode':4s} {'h_cg':>5s} {'half_tr':>7s} {'margin':>6s}")
worst = 9
for r in rows:
    if r['deg'] != 30: continue
    for mode, add in (('B', 0), ('A', 55)):
        h = LEDGE[r['car']] + add + 35 + r['cg'][1]; ht = (W[r['car']] - 90) / 2; m = ht / (h * t15); worst = min(worst, m)
        print(f"{r['car']:3s} {r['fam']:12s} {mode:4s} {h:5.0f} {ht:7.0f} {m:6.2f}")
ctl = ((300 - 90) / 2) / (600 * t15)
print(f"WORST margin {worst:.2f} -> {'PASS' if worst >= 1 else 'FAIL'} (limit >= 1.0, no tip at 15 deg)")
print(f"CONTROL 600 CG on 300 W: margin {ctl:.2f} -> {'RED (ok)' if ctl < 1 else 'NOT RED: UNDETERMINED'}")
