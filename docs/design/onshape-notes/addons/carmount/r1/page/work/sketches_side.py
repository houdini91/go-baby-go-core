"""Side sketches for the owner page: S/M/L cars (ESTIMATE shells), seat in (A) / seat out (B), 0/10/20/30 deg, R2-A.
Chair = REAL l62 sections at x 0 (filled) and x 150 (outline) from experts/r2/id/work/sil.json; placement and every number
from review2/proofs/fit_review2.py (the review's single model). Car, seat, wedge, jaw, rails = ESTIMATE / concept (dashed).
Writes ../sketches/side_<car>_<mode>_<deg>.svg, ../sketches/hero_side.svg and ../sketches/side_numbers.json"""
import json, math, os, sys, html
import numpy as np
R2 = os.path.expanduser('docs/design/onshape-notes/addons/carmount/r1/')
sys.path.insert(0, R2 + 'review2/proofs'); import fit_review2 as F
SIL = json.load(open(R2 + 'experts/r2/id/work/sil.json'))['sil']
OUT = '../sketches/'; os.makedirs(OUT, exist_ok=True)
Y0, Y1, Z0, Z1 = -640, 390, -190, 800           # common window (car frame mm) so all panels share one scale
def svg_panel(cn, mode, deg, big=False, labels=False):
    cid = F.PICK[cn]; e, car = F.car_geom(cid, mode); eA, carA = F.car_geom(cid, 'A')
    R, t = F.place_rimrest(deg, car); ev = F.evaluate(R, t, car)
    ref = F.evaluate(*F.place_rimrest(0, carA), carA)
    sc = 1.0
    X = lambda y: (Y1 - y) * sc; Y = lambda z: (Z1 - z) * sc
    def P(pts, cls, extra=''):
        return f'<path class="{cls}" {extra} d="M' + ' L'.join(f'{X(p[0]):.1f},{Y(p[1]):.1f}' for p in pts) + ' Z"/>'
    def Lne(a, b, cls, extra=''):
        return f'<line class="{cls}" {extra} x1="{X(a[0]):.1f}" y1="{Y(a[1]):.1f}" x2="{X(b[0]):.1f}" y2="{Y(b[1]):.1f}"/>'
    tr = lambda pts: np.asarray(pts, float) @ R.T + t
    o = []
    fl = car.floor; fr = car.front; dash = car.dash
    # car body: floor, front wall + dash, rear body
    o.append(P([[fr - 60, fl - 14], [Y1, fl - 14], [Y1, fl], [fr, fl], [fr, dash], [fr - 60, dash], [fr - 60, dash + 14]], 'car'))
    wy = lambda z: car.wall_y(z)
    rim = car.rim
    if mode == 'A':
        sd = 0.55 * (110 - fr)
        o.append(P([[110 - sd, fl], [110 - sd, 0], [110, 0], [110 + 0.0875 * (rim - 28), rim], [150 + 0.0875 * (rim - 28), rim], [150, fl]], 'seat'))
        bodytop = (e['sidewall_above_seat']['v'] * F.IN if cid != 'pw_dune_racer_12v' else 4.83 * F.IN)
        o.append(P([[150, fl], [150, bodytop], [Y1, bodytop], [Y1, fl]], 'car'))
    else:
        sd = 0.55 * (110 - fr); rwA = carA.rim
        o.append(P([[110 - sd, fl], [110 - sd, 0], [110, 0], [110 + 0.0875 * (rwA - 28), rwA], [150 + 0.0875 * (rwA - 28), rwA], [150, fl]], 'gone'))
        o.append(P([[110 - sd - 30, F.LEDGE - 10], [110 - sd + 10, F.LEDGE - 10], [110 - sd + 10, F.LEDGE], [110 - sd - 30, F.LEDGE]], 'car'))
        o.append(P([[wy(fl), fl], [wy(rim), rim], [Y1, rim], [Y1, fl]], 'car'))
    # kit: rails, foot bar, wedge, jaw, stay
    zu = car.zu; rail_top = zu - 12 if mode == 'B' else zu - 8
    rb = R @ F.RB + t; cf = tr([[-90, 0]])[0]
    sf30 = F.evaluate(*F.place_rimrest(30, car), car)['set_fwd']
    yfoot = 110 - 200 - sf30 - 6
    o.append(P([[yfoot, rail_top - 20], [wy(zu) - 10, rail_top - 20], [wy(zu) - 10, rail_top], [yfoot, rail_top]], 'metal'))
    o.append(P([[yfoot - 24, rail_top - 22], [yfoot, rail_top - 22], [yfoot, rail_top + 22], [yfoot - 24, rail_top + 22]], 'kit'))
    wz = lambda y: rb[1] + (rb[0] - y) * math.tan(math.radians(deg))
    o.append(P([[yfoot, rail_top], [rb[0], rail_top], [rb[0], rb[1]], [yfoot, wz(yfoot)]], 'wedge'))
    ry, rz = wy(rim), rim
    o.append(P([[ry - 6, rz - 22], [ry, rz - 22], [ry, rz], [ry + 4, rz], [ry + 4, rz - 40], [ry + 12, rz - 40], [ry + 12, rz + 8], [ry - 6, rz + 8]], 'kit'))
    b296 = tr([[110 + 0.0875 * 296 + 3, 296]])[0]
    o.append(Lne((ry - 3, rz + 6), b296, 'stay'))
    # chair (real sections)
    for k, cls in (('150', 'ch2'), ('0', 'ch')):
        for loop in SIL[k]: o.append(P(tr(loop), cls))
    # child: leg line (straight, wheel off), head circle, hip dot
    hip = tr([F.HIP])[0]; kn = tr([F.KNEE])[0]; u = (kn - hip) / np.linalg.norm(kn - hip); foot = hip + u * F.NEED
    good = ev['leg'] >= 300
    o.append(Lne(hip, foot, 'leg' if good else 'legbad', f'stroke-width="{2 * F.CALF * 0.8:.0f}"'))
    hd = tr([F.HEAD])[0]
    o.append(f'<circle class="head" cx="{X(hd[0]):.1f}" cy="{Y(hd[1]):.1f}" r="{F.HEAD_R:.0f}"/>')
    wb = np.array([fr + F.WHEEL_BACK, dash + F.WHEEL_UP])
    o.append(Lne(wb, wb + np.array([-70, 230]), 'whl'))
    o.append(f'<circle class="whlc" cx="{X(wb[0]):.1f}" cy="{Y(wb[1]):.1f}" r="7"/>')
    # reference: seat-in 0 deg hip (dashed), current hip (dot)
    o.append(Lne((ref['hip_y'], ref['hip_z'] - 90), (ref['hip_y'], ref['hip_z'] + 90), 'ref'))
    o.append(f'<circle class="hip" cx="{X(hip[0]):.1f}" cy="{Y(hip[1]):.1f}" r="9"/>')
    back = ev['hip_y'] - ref['hip_y']; rise = ev['hip_z'] - ref['hip_z']
    nums = dict(car=cn, mode=mode, deg=deg, name=e['name'], hip_back=round(back), seat_rise=round(rise),
                legs_wheel_off='clear' if good else f"{ev['leg']:+.0f}", knee_wheel=round(ev['knee_wheel']),
                head_clr=round(ev['head_clr']), hw=round(car.hw), raise_=round(ev['raise_']), set_fwd=round(ev['set_fwd']))
    if labels:
        def tag(p, txt, tx, ty):
            q = (X(p[0]), Y(p[1])); left = tx < 200
            lx = tx + len(txt) * 15.5 + 8 if left else tx
            return (f'<line class="lbl" x1="{q[0]:.0f}" y1="{q[1]:.0f}" x2="{lx:.0f}" y2="{ty - 8:.0f}"/><circle cx="{q[0]:.0f}" cy="{q[1]:.0f}" r="6" fill="var(--ink)"/>'
                    f'<text class="lt" x="{tx + (0 if left else 6):.0f}" y="{ty:.0f}" text-anchor="start">{txt}</text>')
        mid = (rb[0] + yfoot) / 2
        o += [tag(tr([[125, 330]])[0], 'chair (real CAD cut)', 520, 120),
              tag(hd, "child's head (big 5-year-old)", 330, 40),
              tag(((ry + b296[0]) / 2, (rz + b296[1]) / 2), 'stay', 15, 230),
              tag((ry + 4, rz + 8), 'rim jaw', 15, 520),
              tag((ry + 80, rz - 60), 'car body', 15, 700),
              tag((mid + 30, rail_top + 15), 'tilt wedge', 420, 900),
              tag((rb[0] - 30, rail_top - 10), 'aluminium rail', 15, 960),
              tag((yfoot - 12, rail_top - 15), 'front foot bar', 760, 960),
              tag(wb + np.array([-35, 115]), 'steering wheel', 700, 200),
              tag(hip, 'hip', 300, 600)]
    W, H = (Y1 - Y0) * sc, (Z1 - Z0) * sc
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" class="side" viewBox="0 0 {W:.0f} {H:.0f}" role="img" aria-label="{html.escape(e["name"])} {mode} {deg} deg">' + ''.join(o) + '</svg>'
    return svg, nums
allnums = []
for cn in 'SML':
    for mode in 'AB':
        for deg in (0, 10, 20, 30):
            s, n = svg_panel(cn, mode, deg); allnums.append(n)
            open(f'{OUT}side_{cn}_{mode}_{deg}.svg', 'w').write(s)
s, n = svg_panel('M', 'B', 20, big=True, labels=True); open(OUT + 'hero_side.svg', 'w').write(s)
json.dump(allnums, open(OUT + 'side_numbers.json', 'w'), indent=0)
for n in allnums: print(n)
