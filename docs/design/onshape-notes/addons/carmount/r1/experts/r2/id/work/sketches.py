#!/usr/bin/env python3
"""Side sketches of R2-A rim-rest in S/M/L cars (ESTIMATE shells), seat in/out, 0/10/20/30 deg, plus the wedge table.
Chair outline = real l62 sections at x 0 and x 150 (r1 work/sil.json, cut from stl_l62 with trimesh). Car + kit = concept
(dashed), from fit_cars.py placement. Writes ../sketches.html and ../wedges.json."""
import json, math, numpy as np, html, sys
sys.argv = ['x', '/dev/null']
import importlib.util
spec = importlib.util.spec_from_file_location('fc', 'fit_cars.py'); fc = importlib.util.module_from_spec(spec)
import contextlib, io
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(fc)
S = json.load(open('sil.json'))
SC = 0.5
CSS = """<style>body{font:14px system-ui,sans-serif;margin:16px;color:var(--ink,#222)}
.grid{display:grid;grid-template-columns:repeat(4,1fr);gap:6px}figure{margin:0;border:1px solid #ddd;padding:2px}
figcaption{font-size:12px}svg{width:100%;height:auto}
.wing{fill:#cfc8b8;stroke:#7d7565;stroke-width:1}.wing2{fill:none;stroke:#a39b8a;stroke-width:.8}
.car{fill:#e6e6e6;stroke:#777;stroke-width:1;stroke-dasharray:4 2}.seat{fill:#f3ead2;stroke:#b59b5a;stroke-width:1;stroke-dasharray:4 2}
.gone{fill:none;stroke:#b59b5a;stroke-width:1;stroke-dasharray:2 3}
.concept{fill:#7cc495;fill-opacity:.55;stroke:#2e7d4a;stroke-width:1.4;stroke-dasharray:5 3}
.metal{fill:#9aa7b8;stroke:#3d4b63;stroke-width:1.2}.leg{stroke:#f2c9a8;stroke-opacity:.8;stroke-linecap:round}
.legbad{stroke:#d0312d;stroke-opacity:.35;stroke-linecap:round}.arrow{stroke:#2b7fbf;stroke-width:2;fill:none;marker-end:url(#ah)}
.rise{stroke:#e07b39;stroke-width:2;fill:none;marker-end:url(#ah2)}.ref{stroke:#999;stroke-width:1;stroke-dasharray:3 3}
.whl{stroke:#333;stroke-width:5;stroke-linecap:round;opacity:.5}.t{font:11px system-ui}.tb{font:600 11px system-ui}
table{border-collapse:collapse;font-size:12px}td,th{border:1px solid #ccc;padding:2px 5px;text-align:right}
</style>"""
DEFS = '<defs><marker id="ah" markerWidth="6" markerHeight="6" refX="5" refY="3" orient="auto"><path d="M0,0 L6,3 L0,6z" fill="#2b7fbf"/></marker><marker id="ah2" markerWidth="6" markerHeight="6" refX="5" refY="3" orient="auto"><path d="M0,0 L6,3 L0,6z" fill="#e07b39"/></marker></defs>'
def fig(cn, mode, th, rows, legend=True):
    cid = fc.PICK[cn]; c = fc.car(cid, mode); R, t = fc.place_A(th, c['hw'], c['off']); e = fc.evaluate(R, t, c)
    cA = fc.car(cid, 'A'); z0A = cA['z0']; dz = c['z0'] - z0A          # draw everything in mode-A deck frame
    yb = fc.wall_y(0, c['off']) - c['cock']; y0, y1 = yb - 60, 330; zlo, zhi = -z0A - 20, 720 - z0A
    X = lambda y: (y1 - y) * SC; Y = lambda z: (zhi - z) * SC
    P = lambda pts, cls: '<path class="%s" d="M%s Z"/>' % (cls, ' L'.join(f'{X(p[0]):.1f},{Y(p[1]):.1f}' for p in pts))
    L = lambda a, b, cls, w=None: f'<line class="{cls}" x1="{X(a[0]):.1f}" y1="{Y(a[1]):.1f}" x2="{X(b[0]):.1f}" y2="{Y(b[1]):.1f}"' + (f' stroke-width="{w}"' if w else '') + '/>'
    tr = lambda pts: (np.asarray(pts, float) @ R.T + t) + np.array([0, dz])
    o = []; fl = -z0A; sh = fc.E[cid]['seat_above_floor']['v'] * fc.I
    wy = lambda z, off: fc.wall_y(z - dz, off) - fc.JAW                 # wall face (jaw plate in front of it)
    top = (c['hw'] + dz) if mode == 'B' else (cA['hw'] + 0)
    rimA = cA['hw']
    # car: floor + front wall/dash + rear wall
    dash = c['dash'] + dz
    o.append(P([[yb - 25, fl - 10], [330, fl - 10], [330, fl], [yb, fl], [yb, dash], [yb - 25, dash]], 'car'))
    o.append(P([[wy(fl, c['off']), fl], [wy(top, c['off']), top], [wy(top, c['off']) + 40, top], [wy(fl, c['off']) + 40, fl]], 'car'))
    seatD = min(14 * fc.I, 0.55 * cA['cock'])
    if mode == 'A':
        o.append(P([[110, fl], [110 - seatD, fl], [110 - seatD, sh + fl], [110, sh + fl]], 'seat'))
    else:
        o.append(P([[110, fl], [110 - seatD, fl], [110 - seatD, sh + fl], [110, sh + fl], [110, sh + fl + 180], [160, sh + fl + 180], [160, fl]], 'gone'))
        o.append(P([[110 - seatD, sh + fl - 10], [110 - seatD + 25, sh + fl - 10], [110 - seatD + 25, sh + fl], [110 - seatD, sh + fl]], 'car'))
    # kit: rails, wedge, jaw, stay
    dk = dz  # deck top at z -12 in own frame
    rb = tr([fc.RB])[0]; front = tr([[-80, 0]])[0]
    o.append(P([[front[0] - 25, -32 + dk], [min(rb[0] + 10, 150 + c['off']), -32 + dk], [min(rb[0] + 10, 150 + c['off']), -12 + dk], [front[0] - 25, -12 + dk]], 'metal'))
    w = tr([[-80, 0], [105, 0]]); o.append(P([[w[0][0], -12 + dk], [rb[0], -12 + dk], [w[1][0], w[1][1]], [w[0][0], w[0][1]]], 'concept'))
    ry, rz = fc.wall_y(c['hw'], c['off']), c['hw'] + dz
    o.append(P([[ry - 5, rz - 70], [ry, rz - 70], [ry, rz], [ry + 45, rz], [ry + 45, rz - 30], [ry + 50, rz - 30], [ry + 50, rz + 6], [ry - 5, rz + 6]], 'concept'))
    st = tr([[142, 296]])[0]; o.append(L(st, (ry + 25, rz + 6), 'metal', 4))
    # chair (real sections)
    for k, cls in (('150', 'wing2'), ('0', 'wing')):
        for loop in S['sil'][k]: o.append(P(tr(loop), cls))
    # leg line (straight, wheel off) and wheel
    hip = tr([fc.HIP])[0]; kn = tr([fc.KNEE])[0]; u = (kn - hip) / np.linalg.norm(kn - hip); foot = hip + u * fc.NEED
    o.append(L(hip, foot, 'leg' if e['leg'] >= 0 else 'legbad', 2 * fc.CALF * SC))
    wb = np.array([yb + 150, c['dash'] + 40 + dz]); o.append(L(wb, wb + np.array([60, 200]), 'whl'))
    # hip arrow vs mode-A 0 deg hip, and seat rise arrow
    h0 = np.array([fc.HIP[0] + fc.JAW, fc.HIP[1]])
    o.append(L((h0[0], h0[1] - 60), (h0[0], h0[1] + 60), 'ref'))
    o.append(f'<circle cx="{X(hip[0]):.1f}" cy="{Y(hip[1]):.1f}" r="4" fill="#2b7fbf"/>')
    if abs(hip[0] - h0[0]) > 2: o.append(L((h0[0], h0[1] - 40), (hip[0], h0[1] - 40), 'arrow'))
    if abs(hip[1] - h0[1]) > 2: o.append(L((hip[0] + 40, h0[1]), (hip[0] + 40, hip[1]), 'rise'))
    d_back = -(e['hip_fwd'] - 85); d_up = e['hip_z'] - (cA['z0'] + fc.HIP[1])
    txt = [f"hip {'back' if d_back >= 0 else 'fwd'} {abs(d_back):.0f} | seat {d_up:+.0f}",
           f"legs, wheel off: {'clear' if e['leg'] >= 300 else ('%+.0f' % e['leg'])} | knee-wheel {e['knee_wheel']:.0f}",
           f"rim h {c['hw']:.0f} above chair underside"]
    for i, s in enumerate(txt): o.append(f'<text class="t" x="4" y="{13 + 13 * i}">{html.escape(s)}</text>')
    W, H = (y1 - y0) * SC, (zhi - zlo) * SC
    rows.append(dict(car=cn, mode=mode, deg=th, hip_back_vs_A0=round(d_back), seat_rise_vs_A0=round(d_up), leg_wheel_off=e['leg'],
                     straight_leg_under_wheel=e['under_wheel'], knee_wheel=e['knee_wheel'], head_top_above_floor=e['head_top'], head_to_rim=e['head_rim']))
    name = fc.E[cid]['name']
    return f'<figure><svg viewBox="0 0 {W:.0f} {H:.0f}">{DEFS}{"".join(o)}</svg><figcaption><b>{cn}</b> {html.escape(name)}, seat {"IN (A)" if mode=="A" else "OUT (B)"}, {th}°</figcaption></figure>'
rows = []; body = []
for cn in 'SML':
    for mode in 'AB':
        body.append('<div class="grid">' + ''.join(fig(cn, mode, th, rows) for th in (0, 10, 20, 30)) + '</div>')
# wedge table (M car mode B and S car mode A, worst raise) : side profile under the base, x +-88
wt = []
for cn, mode in (('M', 'B'), ('S', 'A')):
    c = fc.car(fc.PICK[cn], mode)
    for th in (0, 10, 20, 30):
        R, t = fc.place_A(th, c['hw'], c['off']); w = (np.array([[-80, 0], [105, 0]]) @ R.T + t)
        rb = (R @ fc.RB + t); hf, hr = w[0][1] + 12, w[1][1] + 12; depth = w[1][0] - w[0][0]
        area = 0.5 * (hf + hr) * depth; vol = area * 176 / 1000
        frame = (176 * math.hypot(depth, hf - hr) * 4 + 4 * area * 3 + 176 * (hf + hr) * 3 + 2 * depth * 30 * 6) / 1000  # 4 top skin, 2 side skins + 2 rail ribs 3, front+rear 3, 2 saddles 30x6
        mass = min(vol, frame) * 1.27
        wt.append(dict(car=cn, mode=mode, deg=th, depth=round(depth), h_front=round(hf), h_rear=round(hr), solid_cm3=round(vol),
                       frame_cm3=round(min(vol, frame)), mass_g_EST=round(mass), print_h_EST=round(mass / 25, 1), rear_edge_fwd_of_seatback_face=round(110 - rb[0]), bed_fit=bool(max(depth, hf, 176) <= 256)))
json.dump(dict(rows=rows, wedges=wt), open('../sketches.json', 'w'), indent=1)
tab = '<table><tr>' + ''.join(f'<th>{k}</th>' for k in wt[0]) + '</tr>' + ''.join('<tr>' + ''.join(f'<td>{v}</td>' for v in r.values()) + '</tr>' for r in wt) + '</table>'
page = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><title>carmount r2 ID sketches</title>{CSS}</head><body>
<h2>R2-A rim-rest in three cars, seat in / out, 0-10-20-30°</h2>
<p>Chair: REAL l62 sections (x 0 filled, x 150 outline). Car, seat, rails (grey = 2020), wedge + rim jaw (green dashed = concept), stay (grey line) are ESTIMATE shells from <code>research/cars/estimates</code> (±10–15 %). Blue arrow = hip shift vs the seat-in 0° hip (dashed reference), orange = seat rise vs seat-in 0°. Skin line = straight 5y P95 leg, wheel off (red = hits the dash). Black stroke = steering-wheel rim (ESTIMATE position). Mode B: the dotted outline is the removed seat and seat back (50 mm, ESTIMATE); the jaw hooks the body rim behind it. Rear wall drawn on the chair-back slope (model convention).</p>
<p>S = {fc.E[fc.PICK['S']]['name']} (photo), M = {fc.E[fc.PICK['M']]['name']} (analogy, the common GoBabyGo car), L = {fc.E[fc.PICK['L']]['name']} (photo).</p>
{''.join(body)}
<h3>Wedge sizes (R2-A, per car + mode; open frame: 4 mm top skin, 3 mm sides/ribs/ends, 2 rail saddles; PETG 1.27 g/cm³, P1S ~25 g/h, all ESTIMATE)</h3>{tab}</body></html>"""
open('../sketches.html', 'w').write(page)
print(json.dumps(wt, indent=0))
