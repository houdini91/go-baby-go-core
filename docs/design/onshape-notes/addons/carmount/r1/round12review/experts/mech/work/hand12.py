"""mech expert round-12 review: paper ESTIMATES only (hot PETG 60 C: bend 13.33, shear 6, bearing 8.33 MPa)."""
import sys, os, math, json
R1 = os.path.expanduser('docs/design/onshape-notes/addons/carmount/r1')
sys.path.insert(0, R1 + '/round8/work')
import strength8 as S8
import kit8 as KT
BEAR, SHEAR, BEND = 8.33, 6.0, 13.33
out = {}
# 1) overhang punching at +25: round 11 used y_rear=96 (chair frame) with o+25 -> rear spool moved 25 forward with the chair.
#    The runner (and its spools) stay on the car; in the chair frame at +25 the rear spool is at 96+25 and the runner
#    bottom under chair y is zb(theta, y-25).
def tip_fixed_runner(theta, o0, p, cg=S8.CG):
    ye = -90.0 + o0 + p                     # seat edge in the chair frame
    zb = lambda y: S8.zb(theta, y - p)      # runner geometry is in runner y
    pv = S8.rot(theta, ye, zb(ye)); cgc = S8.rot(theta, *cg); rr = S8.rot(theta, 96.0 + p, zb(96.0 + p))
    dz = cgc[1] - pv[1]; behind = pv[0] - cgc[0]
    Mt = S8.FS * dz - S8.W * behind; L = pv[0] - rr[0]; U = Mt / (2 * L)
    return dict(L=round(L, 1), U=round(U), punch=round(S8.PUNCH / U, 2), plate=round(S8.PLATE / U, 2))
rows = []
for th, o0 in ((0, 32.7), (15, 55.5), (30, 65.2)):
    for p in (0, 25):
        r11 = S8.tip(th, o0 + p)
        rows.append(dict(theta=th, pos=p, r11_punch=round(r11['punch'], 2), r11_L=round(r11['L'], 1), fixed=tip_fixed_runner(th, o0, p)))
out['punch_recheck'] = rows
# control: same function with the round-11 assumption (spool moves with the chair) must reproduce 1.72 at 15/+25
c = S8.tip(15, 55.5 + 25)['punch']; out['punch_control_r11_reproduced'] = round(c, 2)

# 2) M6 lock bearing, 1400 N / 4 bolts = 350 N per bolt
F = 350.0
def m(area): return round(BEAR * area / F, 2)
out['lock'] = {
 'r11 chair shank 8.6': m(6 * 8.6),
 'r11 runner head 12': m(6 * 12), 'r11 runner open 6': m(6 * 6),
 'snug cb 20.4: chair shank 8.6 + 1 washer 20x1.6': m(6 * 8.6 + 20 * 1.6),
 'snug cb, 2 washers (cb 6.6 deep, shank 7.0)': m(6 * 7.0 + 2 * 20 * 1.6),
 'runner: nut flats bear (slot 10.2 in y): head 12 + nut 10x5.2': m(6 * 12 + 10 * 5.2),
 'runner: open 6 + nut flats': m(6 * 6 + 10 * 5.2),
 'runner: open 6 + nut flats + washer 20x1.6 snug': m(6 * 6 + 10 * 5.2 + 20 * 1.6),
 'runner tilt (15/30): nut dropped 8 deeper, head 20': m(6 * 20),
 '3 bolts/side (6 total) chair 8.6 + snug washer': round(BEAR * (6 * 8.6 + 32) / (1400 / 6), 2),
 'control: 3 mm grip, no washer': m(6 * 3),
}
# 3) rear uplift with bolts present: moment about the front pivot (chair y -90), per side
cap_TR = 1.06 * 850; cap_bolt = math.pi * 20 * 6 * SHEAR     # washer shear-out per bolt
lev = lambda y: y + 90
dem = 850 * lev(67)
r11 = cap_TR * lev(67) + cap_bolt * (lev(-33.4) + lev(-8.4))
rear_bolt = cap_TR * lev(67) + cap_bolt * (lev(-8.4) + lev(62))
out['uplift_moment'] = dict(demand_Nmm=round(dem), r11_TR_plus_front_bolts=round(r11 / dem, 2), TR_plus_bolts_at_m8_and_62=round(rear_bolt / dem, 2),
                            TR_alone=round(cap_TR * lev(67) / dem, 2), note='rigid, bolts preloaded; stiffness share not modelled')
# 4) rear bolt at chair 62 -> runner 62 (pos 0) and 37 (+25): both inside head B 28..84 (>= washer radius 10.3 from ends?)
hb = (28, 84)
out['rear_bolt_in_head_B'] = {str(y): (hb[0] + 10.3 <= y <= hb[1] - 10.3) for y in (62, 37)}
# 5) back gap: layers 11/22/44 at +25 need +25 of stack; 22+3 = 25. Option: make the position step equal a layer size
out['back_gap'] = {'step 25, layer 22': 25 - 22, 'step 22, layer 22': 0, 'layers 11/25/44 + step 25': 0, 'r11 measured at +25': '3.0-3.4'}
json.dump(out, open('hand12.json', 'w'), indent=1)
print(json.dumps(out, indent=1))
