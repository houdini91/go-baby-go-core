#!/usr/bin/env python3
"""round 9 (D-cm-040 concept B: front hinge + rear lock) gate-3 hand checks. ESTIMATE everywhere (paper + chair l62 mesh +
ESTIMATE car shells). Conventions: experts/r8/mech/work/hand.py + round8/work/strength8.py (PETG hot: shear 6, bearing 8.33 MPa;
hard stop 1400 N at CG (0,-50,226.5), W 255 N; margin >= 2). Chair frame mm: -y front, z up, underside z 0.
Every family prints its NEGATIVE CONTROL, which must be red."""
import json, math, os, glob, re
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = {}
SH, BE = 6.0, 8.33
FS, W, CG = 1400.0, 255.0, np.array([-50.0, 226.5])
H = np.array([-76.0, -8.0])        # hinge axis (chair frame), runner nose -88, knuckle OD 22
PIV = np.array([-88.0, 0.0])       # tipping pivot of chair on runner = nose top edge
LOCK = np.array([54.5, 0.0])       # rear lock = existing rear M6 row
def R(a):
    c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); return np.array([[c, -s], [s, c]])   # +a lifts +y (rear)
def rot(p, c, a): return (np.asarray(p) - c) @ R(a).T + c
TAIL = np.array([118.0, -16.0])
def tilt(p, th): return rot(p, TAIL, -th)                                  # chair -> car (front up by th)
# ---------------- 1. strength ----------------
def strength(th, o, cheek=15.0, d=6.0, cradle=True, lock=LOCK, e=8.0):
    Fc = R(-th).T @ np.array([-FS, -W])            # car force (forward -y, gravity) expressed in chair axes
    Fs = R(-th).T @ np.array([0.0, -W])
    r = CG - PIV
    M = r[0] * Fc[1] - r[1] * Fc[0]                 # +: rear lifts? check sign below
    lev = lock[0] - PIV[0]
    U = max(M, 0) / (2 * lev)
    Hs = abs(Fc[0]) / 2                             # along-runner shear per hinge (all to the hinge: conservative)
    N = (-Fc[1] + 2 * U) / 2                        # normal compression per side at the nose
    Pin = Hs if cradle else math.hypot(Hs, N)
    m = dict(theta=th, o=o, U=round(U), Hs=round(Hs), N=round(N), pin=round(Pin))
    m['M6_double_shear'] = round(2 * 20.1 * 480 / Pin, 1)
    m['CF8_double_shear'] = round(2 * 50.3 * 40 / Pin, 1)
    m['bear_cheeks'] = round(BE / (Pin / (2 * cheek * d)), 2)
    m['bear_tongue30'] = round(BE / (Pin / (30 * d)), 2)
    m['tearout_cheek_x0.6'] = round(0.6 * SH / ((Pin / 2) / (2 * e * cheek)), 2)
    m['tearout_tongue'] = round(SH / (Pin / (2 * e * 30)), 2)
    m['cradle_bear_30x30'] = round(BE / (N / 900), 2)
    m['lock_counterbore'] = round(2.175 * 1084 * 15 / 16 / U, 2) if U else 99
    m['lock_nut_shearout'] = round(math.pi * 20 * 6 * SH / U, 2) if U else 99
    m['lateral_cheek_bend'] = round(13.33 / (70 * 20 / (22 * cheek ** 2 / 6)), 1)
    m['static_U'] = round(max(0, (r[0] * Fs[1] - r[1] * Fs[0])) / (2 * lev), 1)
    return m
print('== 1 strength per side (o moves the runner with the chair: chair->runner joint is o-independent; runner->seat = round 8) ==')
rows = []
for th in (0, 30):
    for o in (0, 60):
        m = strength(th, o); rows.append(m); print(m)
ctl = [('CONTROL cheeks 8 mm, M6 carries the nose load (no cradle), 0 deg', strength(0, 0, cheek=8, cradle=False)['bear_cheeks']),
       ('CONTROL rear lock moved to the front row y -33.4, 0 deg', strength(0, 0, lock=np.array([-33.4, 0]))['lock_nut_shearout'])]
for n, v in ctl: print(f'  {n}: {v}x  {"RED ok" if v < 2 else "NOT RED -> UNDETERMINED"}')
OUT['strength'] = rows; OUT['strength_controls'] = ctl
# ---------------- 2. swing clearance ----------------
SD = '<worktree:r5c-x>/models/seating/laterals/viewer/review_r5c/cad/stl_l62'
pts = []
for f in ('base', 'mid_back', 'top_back', 'left_arm_rest', 'right_arm_rest', 'left_wing', 'right_wing'):
    t = open(f'{SD}/{f}.stl').read()
    v = np.array(re.findall(r'vertex\s+(\S+)\s+(\S+)\s+(\S+)', t), float).reshape(-1, 3, 3) * 1000
    a, b, c = v[:, 0], v[:, 1], v[:, 2]; area = 0.5 * np.linalg.norm(np.cross(b - a, c - a), axis=1)
    n = np.clip((area / 6).astype(int), 1, 4000); idx = np.repeat(np.arange(len(v)), n)
    u, w = np.random.default_rng(1).random((2, len(idx))); f = u + w > 1; u[f], w[f] = 1 - u[f], 1 - w[f]
    pts.append(a[idx] + u[:, None] * (b - a)[idx] + w[:, None] * (c - a)[idx]); pts.append(v.reshape(-1, 3))
P = np.unique(np.vstack(pts).round(0), axis=0)
YZ = P[:, 1:3]; SL = YZ[np.abs(P[:, 0] - 45) < 25]                     # runner-x slice for the tool line
NARROW = YZ[np.abs(P[:, 0]) < 140]                                        # wheel-width slice
print(f'chair points {len(P)}  y {YZ[:,0].min():.0f}..{YZ[:,0].max():.0f}  z {YZ[:,1].min():.0f}..{YZ[:,1].max():.0f}')
cars = json.load(open(os.path.join(HERE, '../../research/cars/estimates/estimates.json')))
def seg_d(p, a, b):
    ab = b - a; t = np.clip(((p - a) @ ab) / (ab @ ab), 0, 1); return np.linalg.norm(p - (a + t[:, None] * ab), axis=1)
def swing(car, th, o, wheel_shift=0.0, tool=120.0):
    L = car['length_rear_wall_to_dash']['v'] * 25.4
    A = tilt(YZ, th); N = tilt(NARROW, th); S = tilt(SL, th); h = tilt(H, th)
    Yw = (A[:, 0] - 0.0875 * (A[:, 1] + 16)).max() + 26 + o        # wall: back gap 26 (min stack) + o
    yf = Yw - L; zd = -16 + 230
    wb = np.array([yf + 150 + wheel_shift, zd + 40]); wt = wb + 280 * np.array([-math.cos(math.radians(55)), math.sin(math.radians(55))])
    spool = tilt(np.array([96.0, 0.0]), th); tl = np.array([spool, spool + [0, tool]])
    a_hit = a_tool = None; what = ''
    for a in np.arange(0, 120.5, 0.5):
        Ar, Nr, Sr = rot(A, h, a), rot(N, h, a), rot(S, h, a)
        if a_tool is None and seg_d(Sr, tl[0], tl[1]).min() > 6: a_tool = a
        dash = ((Ar[:, 0] < yf) & (Ar[:, 1] < zd)).any(); wh = seg_d(Nr, wb, wt).min() < 15
        if dash or wh:
            a_hit = a; what = 'dash' if dash else 'wheel'; break
    peak = None
    if a_tool is not None: peak = round(float(rot(A, h, a_tool)[:, 1].max() + 16), 0)
    return dict(L=round(L), a_tool=a_tool, a_hit=a_hit, hit=what, chair_top_above_seat_at_a_tool=peak)
print('\n== 2 swing: angle to expose the rear spool for a 120 mm hex/bit, vs first hit (dash top 230 / wheel rim 150+40: r2 guesses) ==')
sw = {}
for k, c in cars.items():
    for th in (0, 30):
        for o in (0, 60):
            r = swing(c, th, o); sw[f'{k}|{th}|{o}'] = r
    print(k[:30].ljust(30), ' '.join(f"{th}/{o}: tool {sw[f'{k}|{th}|{o}']['a_tool']} hit {sw[f'{k}|{th}|{o}']['a_hit']}{sw[f'{k}|{th}|{o}']['hit'][:1]}" for th in (0, 30) for o in (0, 60)))
c0 = swing(cars['pw_jeep_wrangler_12v'], 0, 0, wheel_shift=250)
print(f"  CONTROL wheel 250 mm closer (Jeep 0/0): hit at {c0['a_hit']} vs tool {c0['a_tool']} -> {'RED ok' if c0['a_hit'] is not None and (c0['a_tool'] is None or c0['a_hit'] < c0['a_tool']) else 'NOT RED'}")
ct = swing(cars['pw_jeep_wrangler_12v'], 0, 0, tool=400)
print(f"  CONTROL 400 mm tool: a_tool {ct['a_tool']} (must be later / None)")
OUT['swing'] = sw; OUT['swing_controls'] = dict(wheel_closer=c0, long_tool=ct)
# empty-chair CG (vertex centroid, ESTIMATE) -> over-centre angle about the hinge
cgE = YZ.mean(0); v = cgE - H; ang = math.degrees(math.atan2(v[1], v[0]))
print(f'\nempty chair CG ~{cgE.round(0)} -> over centre (stays up by itself) past a = {90-ang:.0f} deg at 0 tilt')
OUT['over_centre_deg'] = round(90 - ang)
# ---------------- 3. spine release ----------------
print('\n== 3 back rail vs a tacked key during the swing (key s 47..113 on the back, x 0) ==')
nrm = np.array([1, -0.0875]) / math.hypot(1, 0.0875); tang = np.array([0.0875, 1]) / math.hypot(1, 0.0875)
def back(s, dn=0.0): return np.array([110 + 0.0875 * s, s]) + dn * nrm
key = np.array([back(s, dn) for s in (47, 80, 113) for dn in (-7, 0)])   # key part inside the rail (depth 7)
def to_chair(p, a): return rot(p, H, -a)          # key (fixed) seen from the rotated chair
res = {}
for a in (0.1, 0.2, 0.5, 1, 2, 5, 10, 20, 30, 45):
    kc = to_chair(key, a); dn = (kc - np.array([110, 0])) @ nrm - 0.0875 * 0     # normal coord vs back plane through (110,0)
    dn = np.array([(p - back(p @ tang * 0 + p[1])) @ nrm for p in kc]); s = kc[:, 1]
    res[a] = dict(normal_min=round(float(dn.min()), 2), normal_max=round(float(dn.max()), 2), s_max=round(float(s.max()), 1))
for a, r in res.items(): print(f'  a {a:5}: key normal coord {r["normal_min"]:7.2f}..{r["normal_max"]:7.2f} (rail floor -7; dovetail binds if any point moves >0.3 off its start)')
d1 = res[0.2]['normal_min'] - (-7)
print(f'  DOVETAIL: rail lips hold the key normal coord fixed (+-0.3): at a 0.2 deg it has moved {abs(d1):.2f} mm -> BINDS' if abs(d1) > 0.3 else '  dovetail ok?')
ok_u = all(r['normal_min'] >= -7.0 - 1e-6 for r in res.values())
print(f'  LIPLESS U-CHANNEL: key never pushes into the rail floor (min normal >= -7 all a): {ok_u}; key leaves the rail (min > 0) by a = {min([a for a,r in res.items() if r["normal_min"]>0], default=None)}')
OUT['spine'] = dict(res={str(k): v for k, v in res.items()}, u_channel_ok=ok_u)
json.dump(OUT, open(os.path.join(HERE, 'hinge9.json'), 'w'), indent=1, default=str)
