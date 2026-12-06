#!/usr/bin/env python3
"""carmount ROUND 3 fit/legroom: the review-2 model (../../review2/proofs/fit_review2.py, unchanged code) re-run with the
round-3 stack heights (no 2020 rails). ESTIMATE cars, 5y P95 child, 2D rigid chair.
  R3 stack: printed base 10 + wedge floor 10 -> chair underside 20 above the seat top (mode A, was 28)
            mode B: base keel ribs hang into the opening, base top = ledge + 10, wedge floor 10 -> 20 above the ledge (was 32)
Families: R2A = per-car wedge, back rests on the seat back / body top at every angle ("rim-rest")
          R2B = generic wedge (same 4 wedges for every car), chair rear edge on the base, slid forward until the back clears
Also: ADOPT = the chair back laid flat on a raked car seat back (rotation about the rear-bottom edge, no slide), for
      seat-back rakes 5..35 deg (tilt = rake - 5). Unknown per car, so shown as a function of rake.
Controls: the review-2 C1..C4 (must be red) + C5: re-running with the review-2 stack reproduces review 2's mode-B 30 deg
hip_back range (+14..+57) exactly.
usage: python3 r3_fit.py   (writes r3_fit.json, prints tables)"""
import json, math, os, sys, io, contextlib
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../review2/proofs'))
import fit_review2 as F

def run(deck_a, deck_b):
    F.DECK_A, F.DECK_B = deck_a, deck_b
    return F.sweep(40.0)

# C5: review-2 stack reproduces review 2
r2 = run(28.0, 32.0)
sel = [r for r in r2 if r['fam'] == 'R2A' and r['mode'] == 'B' and r['deg'] == 30]
c5 = (round(min(r['hip_back'] for r in sel)), round(max(r['hip_back'] for r in sel)))
# controls C1..C4 via the review-2 main (with the R3 stack), output captured
F.DECK_A, F.DECK_B = 20.0, 20.0
buf = io.StringIO()
with contextlib.redirect_stdout(buf): F.main.__globals__['sys'].argv = ['x', '<tmp>/_r3_ctl.json'] if False else ['x', os.devnull]; F.main()
ctl_txt = [l for l in buf.getvalue().splitlines() if l.startswith('C') or 'controls red' in l]
rows = run(20.0, 20.0)
# reference stays the R3 mode-A 0 deg pose; also give delta vs review-2 R2-A (same car/mode/deg)
r2i = {(r['car'], r['mode'], r['fam'], r['deg']): r for r in r2}
# re-reference r2 rows to the R3 mode-A 0 reference so deltas are like for like (absolute hip_y / hip_z)
out = {'status': 'ESTIMATE', 'stack': dict(DECK_A=20, DECK_B=20, review2=dict(DECK_A=28, DECK_B=32)),
       'C5_review2_modeB30_hip_back': c5, 'controls_txt': ctl_txt, 'rows': rows}
print('\n'.join(ctl_txt)); print('C5 review-2 stack, mode B R2A 30 deg hip_back', c5, '(review 2: +14..+57)')
print('\nPer car, 30 deg. hip_back / seat_rise vs R3 mode-A 0 deg; legs wheel OFF; knee-wheel wheel ON (need >=25)')
print(f"{'car':36s} {'mode':4s} {'fam':4s} {'hip':>5s} {'rise':>5s} {'legs':>6s} {'knee':>5s} | dHip vs R2  dRise vs R2")
for r in rows:
    if r['deg'] != 30: continue
    o = r2i[(r['car'], r['mode'], r['fam'], 30)]
    print(f"{r['car']:36s} {r['mode']:4s} {r['fam']:4s} {r['hip_back']:+5.0f} {r['seat_rise']:+5.0f} {('clear' if r['leg']>=300 else '%+.0f'%r['leg']):>6s} {r['knee_wheel']:+5.0f} | {r['hip_y']-o['hip_y']:+5.0f}      {r['hip_z']-o['hip_z']:+5.0f}")
print('\nSummary per family/mode/angle: hip_back range, seat_rise range, legs clear (wheel off), knee<25 count (wheel on)')
summ = {}
for fam in ('R2A', 'R2B'):
    for mode in 'AB':
        for deg in (0, 10, 20, 30):
            s = [r for r in rows if r['fam'] == fam and r['mode'] == mode and r['deg'] == deg]
            d = dict(hip=(round(min(r['hip_back'] for r in s)), round(max(r['hip_back'] for r in s))),
                     rise=(round(min(r['seat_rise'] for r in s)), round(max(r['seat_rise'] for r in s))),
                     legs_clear=sum(r['leg'] >= 300 for r in s), knee_lt25=sum(r['knee_wheel'] < 25 for r in s),
                     head_min=round(min(r['head_clr'] for r in s)))
            summ[f'{fam}_{mode}_{deg}'] = d
            print(fam, mode, f'{deg:2d}', d)
out['summary'] = summ
# S/M/L picks
print('\nS/M/L (CLA45 / PW Jeep / Dune Racer), hip_back / seat_rise / legs / knee')
sml = {}
for k, cid in F.PICK.items():
    for fam in ('R2A', 'R2B'):
        for mode in 'AB':
            s = [r for r in rows if r['car'] == cid and r['fam'] == fam and r['mode'] == mode]
            sml[f'{k}_{fam}_{mode}'] = [(r['deg'], round(r['hip_back']), round(r['seat_rise']), 'clear' if r['leg'] >= 300 else round(r['leg']), round(r['knee_wheel'])) for r in s]
            print(k, fam, mode, sml[f'{k}_{fam}_{mode}'])
out['sml'] = sml
# ADOPT: rotate about the rear-bottom edge into a raked seat back (mode A, chair underside on the base)
ad = []
for rake in (5, 10, 15, 20, 25, 35):
    th = rake - 5; R = F.rot(th); t = F.RB - R @ F.RB
    hip = R @ F.HIP + t
    ad.append(dict(rake=rake, tilt=th, hip_back=round(float(hip[0] - F.HIP[0]), 1), seat_rise=round(float(hip[1] - F.HIP[1]), 1)))
out['adopt'] = ad
print('\nADOPT (chair back flat on a raked seat back, mode A):', ad)
# legs for ADOPT need the car front: evaluate per car on mode A with that pose
adl = {}
for cid, e, modes in F.cars(40.0):
    A = modes['A']
    for rake in (15, 25, 35):
        th = rake - 5; R = F.rot(th); rb = np.array([A.wall_y(A.zu), A.zu]); t = rb - R @ F.RB
        ev = F.evaluate(R, t, A); adl.setdefault(rake, []).append((cid, ev['leg'] >= 300, round(ev['knee_wheel'])))
for rake, v in adl.items():
    print(f'ADOPT rake {rake} (tilt {rake-5}): legs clear {sum(x[1] for x in v)}/13, knee<25 {sum(x[2] < 25 for x in v)}/13')
out['adopt_cars'] = {str(k): v for k, v in adl.items()}
json.dump(out, open('r3_fit.json', 'w'), indent=0, default=float)
