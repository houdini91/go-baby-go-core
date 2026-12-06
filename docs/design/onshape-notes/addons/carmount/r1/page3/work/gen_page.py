#!/usr/bin/env python3
"""Builds page3/index.html (self-contained, inline SVG). Sketches are SCHEMATIC side views in the chair frame
(mm, -y front, z up), chair outline from chair_facts planes, car shells from the ESTIMATE table. Not CAD sections."""
import math, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '../../review2/proofs'))
import fit_review2 as F
import numpy as np

def rot(th, p, c=(110, 0)):
    a = math.radians(th); y, z = p[0] - c[0], p[1] - c[1]
    return (c[0] + math.cos(a) * y + math.sin(a) * z, c[1] - math.sin(a) * y + math.cos(a) * z)

class S:
    def __init__(s, w, h, y0, y1, z0, z1, title=''):
        s.w, s.h, s.y0, s.y1, s.z0, s.z1 = w, h, y0, y1, z0, z1; s.el = []; s.title = title
        s.k = min(w / (y1 - y0), h / (z1 - z0))
    def P(s, y, z): return ((s.y1 - y) * s.k, (s.z1 - z) * s.k)  # front (-y) on the RIGHT? no: put front on the LEFT
    def p(s, y, z): return ((y - s.y0) * s.k, (s.z1 - z) * s.k)
    def poly(s, pts, cls, close=True):
        d = ' '.join('%.1f,%.1f' % s.p(*q) for q in pts)
        s.el.append(f'<{"polygon" if close else "polyline"} points="{d}" class="{cls}"/>')
    def line(s, a, b, cls): (x1, y1), (x2, y2) = s.p(*a), s.p(*b); s.el.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" class="{cls}"/>')
    def circ(s, c, r, cls): x, y = s.p(*c); s.el.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r*s.k:.1f}" class="{cls}"/>')
    def text(s, c, t, cls='lbl', anchor='start'): x, y = s.p(*c); s.el.append(f'<text x="{x:.1f}" y="{y:.1f}" class="{cls}" text-anchor="{anchor}">{t}</text>')
    def arrow(s, a, b, cls='arr'): (x1, y1), (x2, y2) = s.p(*a), s.p(*b); s.el.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" class="{cls}" marker-end="url(#ah)"/>')
    def svg(s):
        t = f'<title>{s.title}</title>' if s.title else ''
        return f'<svg viewBox="0 0 {s.w} {s.h}" role="img" aria-label="{s.title}">{t}' + ''.join(s.el) + '</svg>'

def chair(s, th=0, dz=0, dy=0, cls='chair', fin=True):
    # side profile: pan 20 thick from y -140..110, back 18 thick raked 5 deg to z 391, simple lateral wing hint
    pan = [(-140, 0), (110, 0), (110, 20), (-140, 20)]
    back = [(110, 0), (110 + 0.0875 * 391, 391), (92 + 0.0875 * 391, 391), (92, 20)]
    T = lambda q: (rot(th, q)[0] + dy, rot(th, q)[1] + dz)
    s.poly([T(q) for q in pan], cls); s.poly([T(q) for q in back], cls)
    # child silhouette hint (hip, thigh, head)
    s.circ(T((60 + 0.0875 * 390 - 40, 520)), 0, 'none')
    if fin:
        b = T((110 + 0.0875 * 296, 296)); f = [T((110 + 0.0875 * 296, 306)), T((150, 306)), T((150, 250)), T((110 + 0.0875 * 286, 286))]
        s.poly(f, 'fin'); s.circ(b, 4, 'bolt')
    return T

def child(s, th=0, dz=0, dy=0):
    T = lambda q: (rot(th, q)[0] + dy, rot(th, q)[1] + dz)
    hip = T((20, 85)); knee = T((-250, 65)); foot = T((-250 - 60, 65 - 330)); sh = T((75, 360)); head = T((60, 588))
    s.poly([hip, knee], 'kid', close=False); s.poly([knee, foot], 'kid', close=False); s.poly([hip, sh], 'kid', close=False)
    s.circ(head, 70, 'kidh')

def seat_bumpy(s, y0, y1, z, back_top, tsb=40):
    pts = []
    for i in range(41):
        y = y0 + (y1 - y0) * i / 40; u = (y - y0) / (y1 - y0)
        bump = 4 * math.sin(u * math.pi * 5) + (28 * (1 - u / 0.12) if u < 0.12 else 0)
        pts.append((y, z + bump))
    pts += [(y1 + 0.0875 * (back_top - z), back_top), (y1 + tsb + 0.0875 * (back_top - z), back_top), (y1 + tsb, z - 25), (y0 - 10, z - 25), (y0 - 10, z + 30)]
    s.poly(pts, 'car')

DEFS = '<svg width="0" height="0" style="position:absolute"><defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" class="ahp"/></marker></defs></svg>'

figs = {}
# --- 1a no-tilt seat in
s = S(520, 330, -330, 260, -90, 470, 'No tilt, seat in: chair bolted through the car seat into an under-plate')
seat_bumpy(s, -240, 110, 0, 220)
for yy in (-33.4, 54.5):
    s.poly([(yy - 15, 0), (yy + 15, 0), (yy + 15, 6), (yy - 15, 6)], 'part'); s.line((yy, 30), (yy, -18), 'boltl')
s.poly([(-235, -8), (100, -8), (100, -22), (-235, -22), (-235, -8)], 'part')  # under-plate
s.poly([(-235, -8), (-235, -22)], 'hot', close=False)
chair(s, 0, 6)
s.text((-150, -48), 'under-plate (inside the seat shell)', 'lbl'); s.text((-120, 48), 'pucks at the 4 bolts', 'lbl')
s.arrow((-300, -15), (-245, -15)); s.text((-325, -75), 'plate front pushes on the seat\'s front skirt', 'lbls')
s.text((165, 300), 'fin + slot pad', 'lbl'); s.text((165, 283), 'on the seat back', 'lbls')
s.poly([(150, 225), (190, 225), (190, 240), (150, 240)], 'part')
figs['notilt_in'] = s.svg()
# --- 1b no-tilt seat out
s = S(520, 330, -330, 260, -200, 440, 'No tilt, seat out: bridge base on the ledges, keel ribs in the opening')
s.poly([(-300, -20), (-230, -20), (-230, -150), (120, -150), (120, -20), (220, -20), (220, 150), (240, 150), (240, -170), (-320, -170), (-320, -20)], 'car')
s.poly([(-240, -20), (110, -20), (110, -8), (-240, -8)], 'part')
for yy in (-200, 60):
    pass
s.poly([(-215, -20), (95, -20), (95, -90), (-215, -90)], 'partd')
s.text((-200, -65), 'keel ribs 10 × 70 hang into the opening', 'lbls')
s.arrow((-300, -14), (-245, -14)); s.text((-325, -40), 'front face on the front wall', 'lbls')
for yy in (-33.4, 54.5):
    s.poly([(yy - 15, -8), (yy + 15, -8), (yy + 15, -2), (yy - 15, -2)], 'part')
chair(s, 0, -2)
s.text((-320, -190), 'opening / floor (battery? check)', 'lbls')
s.text((150, 165), 'fin + pad on the body top', 'lbl')
s.poly([(160, 150), (215, 150), (215, 162), (160, 162)], 'part')
figs['notilt_out'] = s.svg()
# --- 2 back at 0/10/20/30 (mode A, Jeep-like seat back 152 high)
backfigs = []
for th in (0, 10, 20, 30):
    s = S(250, 280, -60, 260, -40, 470, f'Back fin in the slot pad at {th} degrees')
    s.poly([(110, -40), (110, 175), (150, 175), (150, -40)], 'car')
    car = F.Car(110.0, 20.0, 175.0, -120.0, -400, 230)
    R, t = F.place_rimrest(th, car)
    T = lambda q: tuple(np.array(R) @ np.array(q) + t)
    pan = [(-140, 0), (110, 0), (110, 20), (-140, 20)]; back = [(110, 0), (110 + 0.0875 * 391, 391), (92 + 0.0875 * 391, 391), (92, 20)]
    s.poly([T(q) for q in pan], 'chair'); s.poly([T(q) for q in back], 'chair')
    fin = [T((110 + 0.0875 * 296, 306)), T((112 + 0.0875 * 296 + 25, 306)), T((112 + 0.0875 * 250 + 25, 190)), T((110 + 0.0875 * 286, 286))]
    s.poly(fin, 'fin')
    s.poly([(105, 175), (205, 175), (205, 192), (105, 192)], 'part')
    for yy in (120, 140, 160, 180): s.line((yy, 192), (yy, 197), 'tick')
    s.text((-50, 420), f'{th}°', 'big')
    s.text((150, 200 - 40), 'pad', 'lbls')
    backfigs.append(s.svg())
figs['back'] = backfigs
# --- 3 hook + lock: chair drops into wedge socket
s = S(520, 380, -300, 260, -40, 640, 'Tilt add-on: the chair drops into the wedge socket, 4 screws lock it')
th = 20; R, t = F.place_low(th, F.Car(110.0, 20.0, 600.0, -120.0, -400, 230))
s.poly([(-240, 0), (140, 0)], 'car', close=False)
wedge = [(-170, 0), (110, 0), (110, 20 + 280 * math.sin(math.radians(th)) * 0.36), (-170, 20)]
# wedge in chair frame: top surface rotated
top_f = rot(th, (-140, 0)); top_b = rot(th, (110, 0))
wedge = [(-175, 0), (115, 0), (top_b[0] + 5, top_b[1] + 20), (top_f[0] - 6, top_f[1] + 20), (top_f[0] - 6, top_f[1] + 26)]
s.poly([(-180, 0), (118, 0), (top_b[0] + 8, top_b[1] + 20), (top_f[0] - 8, top_f[1] + 26), (top_f[0] - 8, 0)], 'part')
chair(s, th, 20 + 70, 0, 'chairg', fin=False)
s.arrow((-60, 330), (-60, 250))
s.text((-290, 610), '1  lower the chair straight down', 'lbl'); s.text((-290, 580), '2  its flat bottom sits in the 6 mm rim (front + sides)', 'lbl')
s.text((-290, 550), '3  4 × M6 from the seat side into captive nuts', 'lbl'); s.text((-290, 522), 'turned 180°: holes miss by 21 mm', 'lbls')
s.text((-170, -25), 'wedge (one per angle, same footprint)', 'lbls')
figs['lock'] = s.svg()
# --- riser lego
s = S(520, 220, -200, 400, -20, 140, 'Riser H40 keys under the wedge with two unequal tenons')
s.poly([(-180, 0), (120, 0), (120, 40), (-180, 40)], 'part'); s.text((-170, 18), 'riser 40', 'lbl')
for y0, w in ((-120, 30), (40, 18)): s.poly([(y0, 40), (y0 + w, 40), (y0 + w, 50), (y0, 50)], 'hot')
s.poly([(-180, 55), (120, 55), (120, 75), (-180, 75)], 'partd'); s.text((-170, 92), 'wedge / pucks sit on top (same tenons)', 'lbls')
figs['riser'] = s.svg()
# --- S/M/L cars at 0 and 30, mode B per-car wedge (fit model)
F.DECK_A, F.DECK_B = 20.0, 20.0
sml = []
for k, cid in F.PICK.items():
    e, car = F.car_geom(cid, 'B')
    for th in (0, 30):
        s = S(300, 230, car.front - 30, 340, car.floor - 10, 720, f'{k} car mode B {th} degrees')
        s.poly([(car.front, car.floor), (car.front, car.dash), (car.front - 30, car.dash), (car.front - 30, car.floor - 10), (340, car.floor - 10), (340, car.rim), (car.wall_y(car.rim), car.rim), (car.wall_y(car.zu), car.zu - 12), (car.wall_y(car.zu), car.floor)], 'car')
        s.circ((car.front + F.WHEEL_BACK, car.dash + F.WHEEL_UP), 45, 'wheel')
        R, t = F.place_rimrest(th, car); ev = F.evaluate(R, t, car)
        T = lambda q: tuple(np.array(R) @ np.array(q) + t)
        pan = [(-140, 0), (110, 0), (110, 20), (-140, 20)]; back = [(110, 0), (110 + 0.0875 * 391, 391), (92 + 0.0875 * 391, 391), (92, 20)]
        rb = T((110, 0)); fb = T((-140, 0))
        s.poly([(fb[0], car.zu - 10), (rb[0] + 5, car.zu - 10), (rb[0] + 5, rb[1]), (fb[0], fb[1])], 'part')
        s.poly([T(q) for q in pan], 'chair'); s.poly([T(q) for q in back], 'chair')
        hip = T((20, 85)); knee = T((-250, 65)); s.poly([hip, knee], 'kid', close=False); s.circ(T((60, 588)), 70, 'kidh')
        s.poly([hip, T((75, 360))], 'kid', close=False); s.text((car.front - 20, 640), f'{th}°', 'big')
        sml.append((k, cid, th, s.svg(), ev))
figs['sml'] = sml
# --- install steps
steps = []
labels = ['1 Put the whole assembled chair in the car', '2 Check it sits flat; add pucks where it rocks', '3 Mark around; 1 tack screw in the pad and the plate',
          '4 Undo the 4 M6 and lift the chair: the fin leaves the slot', '5 Drill through the parts\' own holes; fit plate and pad', '6 Put the chair back: fin into slot, 4 M6']
for i, lab in enumerate(labels):
    s = S(230, 190, -260, 230, -60, 460, lab)
    seat_bumpy(s, -230, 110, 0, 200)
    up = 110 if i in (3, 4) else 0
    s.poly([(-235, -8), (100, -8), (100, -20), (-235, -20)], 'part' if i >= 4 else 'partd')
    for yy in (-33.4, 54.5): s.poly([(yy - 15, 0), (yy + 15, 0), (yy + 15, 6), (yy - 15, 6)], 'part')
    s.poly([(150, 200), (195, 200), (195, 214), (150, 214)], 'part')
    if i != 4: chair(s, 0, 6 + up, 0, 'chair' if i != 3 else 'chairg')
    if i == 3: s.arrow((-40, 300), (-40, 420))
    if i == 2: s.line((-240, -2), (-240, 12), 'hot'); s.line((115, -2), (115, 12), 'hot'); s.circ((172, 222), 6, 'hotc')
    if i == 4:
        for yy in (-33.4, 54.5): s.arrow((yy, 120), (yy, 10))
    if i == 1: s.arrow((-150, -50), (-150, -5))
    steps.append((lab, s.svg()))
figs['steps'] = steps
# --- round2 vs round3 sketch (simplified)
s = S(520, 220, -320, 300, -60, 420, 'Round 2 rim-rest kit (left part) versus round 3 (right)')
figs_cmp = None

W = json.load(open(os.path.join(HERE, '../../round3/proofs/r3_wobble.json')))
CSS = """
:root{--bg:#fbfaf7;--fg:#1d1d1b;--mut:#6b6a66;--card:#fff;--line:#d9d6cf;--chair:#2f5d8a;--part:#c2662d;--car:#a7a39a;--kid:#7a9c4a;--hot:#c23b3b;--ok:#2e7d4f;--bad:#b3261e}
@media (prefers-color-scheme:dark){:root{--bg:#171716;--fg:#ecebe7;--mut:#a3a19b;--card:#21211f;--line:#3a3935;--chair:#7fb0e0;--part:#e8935a;--car:#6f6c65;--kid:#9cc46a;--hot:#ff6b6b;--ok:#6fcf97;--bad:#ff8a80}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--fg);font:16px/1.5 system-ui,-apple-system,Segoe UI,Roboto,sans-serif}
main{max-width:1060px;margin:0 auto;padding:28px 20px 60px}h1{font-size:28px;margin:0 0 6px}h2{font-size:21px;margin:38px 0 10px;border-top:1px solid var(--line);padding-top:22px}h3{font-size:17px;margin:18px 0 6px}
.lead{font-size:18px}.mut{color:var(--mut);font-size:14px}.pill{display:inline-block;font-size:12px;padding:2px 8px;border-radius:99px;border:1px solid var(--line);color:var(--mut)}
.rec{border:2px solid var(--ok);border-radius:12px;padding:14px 18px;background:var(--card)}.grid{display:grid;gap:14px}.g2{grid-template-columns:repeat(auto-fit,minmax(320px,1fr))}.g3{grid-template-columns:repeat(auto-fit,minmax(230px,1fr))}.g4{grid-template-columns:repeat(auto-fit,minmax(200px,1fr))}
.card{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:12px 14px}.card h3{margin-top:0}
svg{width:100%;height:auto;display:block}
svg .chair{fill:none;stroke:var(--chair);stroke-width:2.2}svg .chairg{fill:none;stroke:var(--chair);stroke-width:2;stroke-dasharray:6 4}
svg .part{fill:var(--part);fill-opacity:.25;stroke:var(--part);stroke-width:2}svg .partd{fill:none;stroke:var(--part);stroke-width:1.6;stroke-dasharray:5 4}
svg .fin{fill:var(--part);fill-opacity:.55;stroke:var(--part);stroke-width:1.5}svg .car{fill:var(--car);fill-opacity:.25;stroke:var(--car);stroke-width:1.5}
svg .kid{stroke:var(--kid);stroke-width:5;stroke-linecap:round;fill:none;opacity:.75}svg .kidh{fill:none;stroke:var(--kid);stroke-width:2;opacity:.75}
svg .wheel{fill:none;stroke:var(--mut);stroke-width:2;stroke-dasharray:3 3}svg .hot{stroke:var(--hot);fill:var(--hot);stroke-width:3}svg .hotc{fill:none;stroke:var(--hot);stroke-width:2.5}
svg .bolt{fill:var(--fg)}svg .boltl{stroke:var(--fg);stroke-width:2}svg .tick{stroke:var(--fg);stroke-width:1.5}
svg .arr{stroke:var(--hot);stroke-width:2.2}svg .ahp{fill:var(--hot)}svg .lbl{fill:var(--fg);font-size:13px}svg .lbls{fill:var(--mut);font-size:11.5px}svg .big{fill:var(--fg);font-size:22px;font-weight:600}
table{border-collapse:collapse;width:100%;font-size:14.5px;margin:8px 0}th,td{border-bottom:1px solid var(--line);padding:6px 8px;text-align:left;vertical-align:top}th{color:var(--mut);font-weight:600}
.ok{color:var(--ok);font-weight:600}.bad{color:var(--bad);font-weight:600}.legend span{margin-right:14px;font-size:13px}.sw{display:inline-block;width:14px;height:10px;border-radius:2px;vertical-align:middle;margin-right:4px}
"""
def h(x): return x
html = []
A = html.append
A('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Car mount round 3: simpler</title><style>' + CSS + '</style></head><body>' + DEFS + '<main>')
A('<p class="mut">GoBabyGo chair · car mount · round 3 (simplify) · 2 Dec 2026 · <span class="pill">car sizes ESTIMATE</span> <span class="pill">sketches are schematic, not CAD</span></p>')
A('<h1>Car mount, made simpler: one small kit, tilt as an add-on</h1>')
A('<div class="rec"><p class="lead"><b>Recommendation.</b> No tilt (the usual case): bolt the chair\'s own 4 bottom screws through the car seat into one printed <b>under-plate</b> (seat in), or into a printed <b>bridge base</b> (seat out). Small keyed <b>pucks</b> level it on the bumpy seat. A printed <b>fin</b> on the chair back drops into a <b>slot pad</b> screwed or zip-tied to the seat back or body: it stops the wobble. For tilt, add one keyed <b>wedge</b> per angle between chair and pucks, using the same parts and holes. No metal rails, no stay, no jaw.</p>'
  '<p class="mut">Your idea (wedge screwed where it fits, chair screwed on, back screwed or zip-tied) is mostly right. Three things needed fixing, with numbers below: bolts alone in thin plastic can\'t take the forward push; zip ties can hold the back steady but not carry load; and screwing the chair back straight through the seat back only works at the seat back\'s own angle.</p></div>')
A('<div class="legend mut" style="margin-top:10px"><span><i class="sw" style="background:var(--chair)"></i>chair</span><span><i class="sw" style="background:var(--part)"></i>new printed parts</span><span><i class="sw" style="background:var(--car)"></i>car</span><span><i class="sw" style="background:var(--kid)"></i>child (5 y, large)</span><span><i class="sw" style="background:var(--hot)"></i>where the push goes / marks</span></div>')
# section 1
A('<h2>1. No tilt (most common): chair + a few small parts</h2>')
A('<div class="grid g2"><div class="card"><h3>Seat in: through the car seat</h3>' + figs['notilt_in'] +
  '<p>Drill the car seat at the chair\'s own 4 bottom holes. The 4 M6 screws go down through chair → puck → car seat → <b>under-plate</b> (one printed piece inside the seat shell, nuts captive).</p>'
  '<p><b>Why a plate:</b> 4 screws pushing sideways on 2.5 mm seat plastic hold only <span class="bad">0.43×</span> the crash push. The plate\'s front edge pushes on the seat\'s front skirt instead: <span class="ok">17×</span>. The screws then only hold down (<span class="ok">3.2×</span>).</p>'
  '<p><b>Bumpy seat:</b> 4 round pucks (0–8 mm, 2 mm steps) sit at the screws; pick them in the dry fit so the chair does not rock. Bumps between them don\'t matter. Adds ≈3 mm.</p></div>')
A('<div class="card"><h3>Seat out: onto the ledge (and side walls)</h3>' + figs['notilt_out'] +
  '<p>A printed <b>bridge base</b> lies on the ledges around the opening. Two deep ribs (10 × 70 mm) hang into the opening so it does not bend: <span class="ok">2.44×</span> over a 42 cm opening. (Round 1\'s thin printed rails: <span class="bad">0.40×</span>.) Its front face pushes on the opening\'s front wall (<span class="ok">11×</span>).</p>'
  '<p>Screws go through the ledges with printed backing bars. <b>Side walls:</b> screws there only locate the base (<span class="bad">0.50×</span> if they had to carry the push). Check the opening is free (some cars keep the battery under the seat).</p></div></div>')
# section 2
A('<h2>2. The back: a fin in a slot, to stop wobble</h2>')
A('<p>The back does not need to carry the crash load (the base does). Its job is to stop the chair top wobbling. <b>Limit we chose: ≤ 3 mm at the headrest under a 50 N push</b> (a firm hand). That is half the play we already accepted on the chair\'s side pads.</p>')
A('<div class="grid g4">' + ''.join(f'<div class="card">{f}</div>' for f in figs['back']) + '</div>')
A('<p class="mut">The fin (bolted to the chair\'s top-back screw pair, z 296) drops into a slot pad on the seat back or body. As the tilt grows, the fin just sits further back in the slot (10–83 mm over 0–30°). No adjusting. The pad stands on 3 small bosses, so it sits on an uneven surface. Fix it with 2 screws + a backing plate, or 2 zip ties.</p>')
rows = W['rows']
def worst(kv, r, tie): return max(max(x['lat'], x['fa']) for x in rows if x['kv'] == kv and x['riser'] == r and x['tie'] == tie)
A('<table><tr><th>how stiff the car seat is (per screw, ESTIMATE)</th><th>no back connection: headrest moves</th><th>with fin + slot</th></tr>')
for kv, name in ((75, 'soft'), (150, 'medium'), (300, 'firm'), (600, 'very firm')):
    a, b = worst(kv, 0, False), worst(kv, 40, False); c = max(worst(kv, 0, True), worst(kv, 40, True))
    cl = lambda v: 'ok' if v <= 3 else 'bad'
    A(f'<tr><td>{name} ({kv} N/mm)</td><td><span class="{cl(a)}">{a:.1f} mm</span> · with riser <span class="{cl(b)}">{b:.1f} mm</span></td><td><span class="ok">≤ {c:.1f} mm</span></td></tr>')
A('</table>')
A('<div class="grid g3"><div class="card"><h3>Zip ties</h3><p>Fine to <b>pull it snug</b> (<span class="ok">1.3×</span> at 100 N). Not as the main hold: <span class="bad">0.53×</span>, and they tear the plastic hole (<span class="bad">0.76×</span>). Use through a printed plate.</p></div>'
  '<div class="card"><h3>Wood screws into the body</h3><p>Pull out of one 2.5 mm skin at <span class="bad">0.63×</span>. Use a bolt and backing plate, or a printed sleeve through both skins (<span class="ok">3.2×</span>).</p></div>'
  '<div class="card"><h3>Screw the chair back straight to the seat back</h3><p>Works only where the seat back reaches the chair\'s z 231 holes (3 of 13 cars), and only at the seat back\'s own angle. A new low hole pair on the chair (below) would make it 13 of 13 at no tilt.</p></div></div>')
# section 3 tilt
A('<h2>3. Tilt add-on: the same kit plus one wedge</h2>')
A('<div class="grid g2"><div class="card"><h3>Chair into wedge: keyed, then 4 screws</h3>' + figs['lock'] +
  '<p>Like the chair\'s own printed joints: the chair\'s flat bottom drops into a shallow 6 mm rim (front and sides) on the wedge, then the same 4 M6 lock it. The rim takes the push (<span class="ok">7.1×</span>); without it, if only 2 screws touch, <span class="bad">1.1×</span>. Turned round, the holes miss by 21 mm, so it can\'t go on wrong.</p>'
  '<p class="mut">Click / quick-release looked at: 2 off-the-shelf latches hold ~<span class="bad">0.9×</span>, add a pinch and a lever a child could open. Not worth it for something done with the child out.</p></div>')
A('<div class="card"><h3>Two heights, lego style</h3>' + figs['riser'] +
  '<p><b>H0</b>: wedge (or pucks) only. <b>H40</b>: a 40 mm riser keyed with two unequal tenons, same screws, longer. Why 40: with the seat out, straight legs clear the dash at 20° in 13/13 cars only from +40 (7/13 at +20). With the seat in, +20 already does it, and higher hurts the knee-to-wheel gap. <b>Use H40 with the seat out.</b></p>'
  '<h3>Angles</h3><p><b>4 wedges (0/10/20/30°), one per angle</b>, made for your car from one file (needs 3 measurements). All have the same footprint, so the car is drilled once.</p>'
  '<table><tr><th>option</th><th>for</th><th>against</th></tr>'
  '<tr><td><b>4 wedges made for the car</b> (pick)</td><td>best rear room at 30° seat out: hip +8…+51 mm further back than today</td><td>measure the car first</td></tr>'
  '<tr><td>4 same wedges for every car</td><td>no measuring</td><td>up to 36 mm less leg room; needs a toothed base</td></tr>'
  '<tr><td>one wedge + shims</td><td>one print</td><td>100 mm stacks at 30°, screws carry the load. No.</td></tr>'
  '<tr><td>"use the seat back\'s own angle"</td><td>most leg room (+55 mm at 30°)</td><td>only one angle, and only the one the car has</td></tr></table></div></div>')
# sml
A('<h3>Small, medium and large car, seat out, per-car wedge</h3><div class="grid g3">')
for k in ('S', 'M', 'L'):
    items = [x for x in figs['sml'] if x[0] == k]
    name = {'S': 'Small (Mercedes CLA45 class)', 'M': 'Medium (Power Wheels Jeep)', 'L': 'Large (Dune Racer)'}[k]
    ev0, ev30 = items[0][4], items[1][4]
    kw = ev30['knee_wheel']
    A(f'<div class="card"><h3>{name}</h3>{items[0][3]}{items[1][3]}<p class="mut">0° (top) and 30° (bottom). Going from 0° to 30° here, the hip moves {abs(ev0["hip_y"]-ev30["hip_y"]):.0f} mm {"forward" if ev0["hip_y"]-ev30["hip_y"]>0 else "back"}, seat {ev30["hip_z"]-ev0["hip_z"]:+.0f} mm. Knee to wheel at 30°: <span class="{"ok" if kw>=25 else "bad"}">{kw:+.0f} mm</span>{" → take the wheel off" if kw < 25 else ""}.</p></div>')
A('</div><p class="mut">Dashed circle = steering wheel (position guessed). Car shapes are estimates from photos; measure your car before printing wedges.</p>')
# section 4 install
A('<h2>4. Fitting it: position with the chair, then fix</h2><p>Your sequence, designed in. Every part is its own drilling template, and the fin lifts straight out of its slot, so nothing moves when the chair comes off.</p><div class="grid g3">')
for lab, sv in figs['steps']:
    A(f'<div class="card">{sv}<p>{lab}</p></div>')
A('</div><p class="mut">Changing the angle later (child out, ~5 min): undo 4 screws, lift the chair, swap the wedge onto the same holes, chair back, 4 screws. The fin finds its slot by itself.</p>')
# section 5 chair changes
A('<h2>5. Small changes to the chair we suggest (not modelled)</h2><ol><li><b>A low hole pair on the back</b> (about 10 cm up, 6 cm apart): screw or zip-tie the chair back straight to the seat back at no tilt, in every car.</li><li><b>Two shallow sockets under the seat</b> (30 mm, 6 deep): real keyed tenons for pucks, wedge and riser, like the chair\'s other joints.</li><li><b>Zip-tie slots low on both sides</b>: for tying to side walls with the seat out.</li></ol>')
# section 6 simplified
A('<h2>6. What we simplified compared with round 2, and why</h2><table><tr><th>round 2</th><th>round 3</th><th>why</th></tr>'
  '<tr><td>2 aluminium rails + T-nuts</td><td>printed under-plate / bridge base</td><td>rails only fixed bolts-in-thin-plastic; a pushing face does it better (17×, 11×), and deep ribs span the opening (2.44×)</td></tr>'
  '<tr><td>rim jaw clamped on the car edge</td><td>gone</td><td>you were right: there is no thin edge to clamp; the seat back / body is a thick shape</td></tr>'
  '<tr><td>aluminium stay to the jaw</td><td>printed fin in a slot pad</td><td>the back only has to stop wobble; fin + slot gets ≤ 1.4 mm in every case</td></tr>'
  '<tr><td>tilt was the base design</td><td>no-tilt first; tilt adds one wedge</td><td>no-tilt is the usual case; same holes and parts for both</td></tr>'
  '<tr><td>wedge sat on rails (28–32 mm)</td><td>pucks ≈3 mm, or H40 when wanted</td><td>chair 7–12 mm lower; height is a choice</td></tr>'
  '<tr><td>≈ ₪250 / car</td><td>≈ ₪40 no tilt, ≈ ₪95 with tilt (ESTIMATE)</td><td>no metal, stock screws</td></tr></table>')
A('<h2>7. Checked, and not yet checked</h2><table><tr><th>check</th><th>result</th><th>control (must fail, did)</th></tr>'
  '<tr><td>leg room, 13 cars, seat in/out, 0–30°</td><td>table above</td><td>4 controls red; round-2 numbers reproduced</td></tr>'
  '<tr><td>wobble model</td><td>table above</td><td>rigid base 0.000 mm; hand calc 2.86 = 2.86</td></tr>'
  '<tr><td>strength, 26 items, at 60 °C</td><td>lowest pass 2.0×</td><td>thin rail 0.40×, thin plate 0.67×</td></tr>'
  '<tr><td>chair can\'t go on backwards</td><td>21 mm miss</td><td>correct way 0.0</td></tr>'
  '<tr><td>pinch, finger traps, print, assembly</td><td colspan="2"><b>not run</b>: needs CAD shapes</td></tr></table>'
  '<p><b>Still open:</b> a pull test of a real car seat\'s own fixings; whether you can reach behind the seat back; room under the opening; on the Jeep, measure seat-back height and angle, bump height and how much the seat flexes under a 5 kg push.</p>')
A('<p class="mut">Files: round3/ROUND3.md, round3/proofs/ (r3_fit, r3_riser, r3_back, r3_wobble, strength_r3).</p></main></body></html>')
out = os.path.join(HERE, '../index.html'); open(out, 'w').write(''.join(html)); print('wrote', out, os.path.getsize(out))
