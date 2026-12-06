"""REVIEW 2 tip check: 15 deg sideways (offshelf s5, legs restricted), every car x mode x R2-A/R2-B x 0..30 deg.
Conservative: chair + 5y P95 child (25.6 kg) only, CG +30 mm high (the mech sweep); the car's own mass (low CG) is IGNORED.
CG height above ground = FLOOR_GROUND (80, ESTIMATE floor-pan above ground) + seat_above_floor (shell) + cg_z (fit_review2,
car frame z 0 = old seat top) + 30. Half-track = (overall W - 90)/2; overall W from the listing, else cockpit width + 8 in.
ALL ESTIMATE. Margin = half_track / (h * tan 15) >= 1.0. Control: a 600 mm CG on a 300 W toy must FAIL (< 1)."""
import json, math
IN = 25.4; FLOOR_GROUND = 80; t15 = math.tan(math.radians(15))
E = json.load(open('docs/design/onshape-notes/addons/carmount/r1/research/cars/estimates/estimates.json'))
rows = json.load(open('fit_review2.json'))['rows']
worst = (9, None); out = []
for r in rows:
    e = E[r['car']]; W = (e['overall_in'].get('W') or (e['width']['v'] + 8)) * IN
    h = FLOOR_GROUND + e['seat_above_floor']['v'] * IN + r['cg_z'] + 30; ht = (W - 90) / 2; m = ht / (h * t15)
    out.append(dict(car=r['car'], mode=r['mode'], fam=r['fam'], deg=r['deg'], h=round(h), half_track=round(ht), margin=round(m, 2)))
    if m < worst[0]: worst = (m, out[-1])
for fam in ('R2A', 'R2B'):
    for mode in 'AB':
        s = [o for o in out if o['fam'] == fam and o['mode'] == mode]
        w = min(s, key=lambda o: o['margin']); print(f"{fam} mode {mode}: worst {w['margin']:.2f} ({w['car']}, {w['deg']} deg, CG {w['h']} above ground, half-track {w['half_track']})")
print(f"WORST margin {worst[0]:.2f} {worst[1]} -> {'PASS' if worst[0] >= 1 else 'FAIL'} (limit >= 1.0)")
ctl = ((300 - 90) / 2) / (600 * t15)
print(f"CONTROL 600 CG on 300 W: margin {ctl:.2f} -> {'RED (ok)' if ctl < 1 else 'NOT RED: UNDETERMINED'}")
json.dump(out, open('tip_review2.json', 'w'), indent=0)
