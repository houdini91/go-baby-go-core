#!/usr/bin/env python3
"""Owner page for carmount round 2 (one self-contained HTML, inline SVG only). Uses the skill's build_page.py CSS and md-lite,
adds raw tables. Numbers come from review2/proofs (fit_review2.json, tip, strength, assembly, print, trap logs) and
../sketches (side_*.svg traced from the REAL chair sections; view34_20.svg rendered from the real chair STLs).
usage: python build_owner_page.py  -> ../index.html and ../index.html.question.json"""
import html, json, math, os, re, sys
SK = os.path.expanduser('docs/agents/skills/gobabygo-design-cycle/scripts')
sys.path.insert(0, SK)
import build_page as BP
R1 = os.path.expanduser('docs/design/onshape-notes/addons/carmount/r1/')
PR = R1 + 'review2/proofs/'
SKD = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'sketches')
FIT = json.load(open(PR + 'fit_review2.json'))
NUM = json.load(open(os.path.join(SKD, 'side_numbers.json')))
E = html.escape


def svg(name):
    s = open(os.path.join(SKD, name)).read(); return s[s.find('<svg'):]


def md(t): return BP.md(t)


def table(head, rows, cls=''):
    h = ''.join(f'<th>{x}</th>' for x in head)
    b = ''.join('<tr>' + ''.join(f'<td>{BP.tag(c) if isinstance(c, str) and re.match(r"^[gwr]:", c) else c}</td>' for c in r) + '</tr>' for r in rows)
    return f'<div class="tw"><table class="{cls}"><tr>{h}</tr>{b}</table></div>'


def card(h, body, cls=''):
    return f"<section class='card {cls}'><h2>{h}</h2>{body}</section>"


EXTRA_CSS = """
.side{width:100%;height:auto;display:block}
.side .car{fill:var(--carf);stroke:var(--carst);stroke-width:2;stroke-dasharray:8 5}
.side .seat{fill:var(--seatf);stroke:var(--seatst);stroke-width:2;stroke-dasharray:8 5}
.side .gone{fill:none;stroke:var(--seatst);stroke-width:2;stroke-dasharray:3 6}
.side .metal{fill:var(--metf);stroke:var(--metst);stroke-width:2}
.side .kit{fill:var(--kit);stroke:var(--kitst);stroke-width:2;stroke-dasharray:8 4}
.side .wedge{fill:var(--catch);stroke:var(--catchst);stroke-width:2.5;stroke-dasharray:8 4}
.side .stay{stroke:var(--metst);stroke-width:9;stroke-linecap:round}
.side .ch{fill:var(--wing);stroke:var(--wingst);stroke-width:2}
.side .ch2{fill:none;stroke:var(--wingst);stroke-width:1.5;opacity:.6}
.side .leg{stroke:var(--skin);stroke-opacity:.85;stroke-linecap:round}
.side .legbad{stroke:var(--red);stroke-opacity:.35;stroke-linecap:round}
.side .head{fill:var(--skin);fill-opacity:.35;stroke:var(--skinst);stroke-width:2;stroke-dasharray:6 4}
.side .whl{stroke:var(--ink);stroke-width:12;stroke-linecap:round;opacity:.45}
.side .whlc{fill:var(--ink);opacity:.5}
.side .ref{stroke:var(--parent);stroke-width:3;stroke-dasharray:8 6}
.side .hip{fill:var(--parent)}
.side .lbl{stroke:var(--ink);stroke-width:2}
.side .lt{font:600 30px system-ui,sans-serif;fill:var(--ink)}
.grid4{display:grid;grid-template-columns:repeat(4,1fr);gap:6px}
.grid4 figure{margin:0;background:var(--bg);border-radius:8px;padding:4px}
.grid4 figcaption{font-size:12.5px;line-height:1.35}
.grid4 figcaption b{font-size:13.5px}
.carhead{margin:18px 0 4px;font-weight:700}
.two{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.two figure{margin:0}
figcaption{font-size:14px;color:var(--muted)}
.tw{overflow-x:auto}
.legend span{display:inline-block;margin-right:14px;font-size:14px}
.sw{display:inline-block;width:16px;height:12px;border-radius:3px;vertical-align:middle;margin-right:5px}
.big{font-size:19px}
.est{font-size:12px;font-weight:700;color:var(--warn);border:1px solid var(--warn);border-radius:5px;padding:0 4px;margin-left:4px;white-space:nowrap}
ol.steps li{margin:4px 0}
.form td:nth-child(3){min-width:120px;border-bottom:2px dotted var(--line)}
.qq{border-left:5px solid var(--parent);padding:6px 12px;margin:10px 0;background:var(--bg);border-radius:6px}
.qq b{display:block}
.diag text{font:15px system-ui,sans-serif;fill:var(--ink)}
.diag .tb{font-weight:700}
.diag .ax{stroke:var(--muted);stroke-width:1.2}
.diag .gr{stroke:var(--line);stroke-width:1}
.diag .ln{stroke-width:3;fill:none}
.diag .dim{stroke:var(--parent);stroke-width:2;marker-end:url(#arr);marker-start:url(#arr)}
.diag .dimt{fill:var(--parent);font-weight:700}
.diag .carl{fill:var(--carf);stroke:var(--carst);stroke-width:2}
.diag .seatl{fill:var(--seatf);stroke:var(--seatst);stroke-width:2}
@media (max-width:760px){.grid4{grid-template-columns:repeat(2,1fr)}.two{grid-template-columns:1fr}}
:root{--carf:#e9e9e9;--carst:#8a8a8a;--seatf:#f3ead2;--seatst:#b59b5a;--metf:#9aa7b8;--metst:#3d4b63}
@media (prefers-color-scheme:dark){:root{--carf:#2a2d33;--carst:#7d828c;--seatf:#4a4230;--seatst:#c9ad6a;--metf:#55627a;--metst:#b9c6dc}}
"""
EST = '<span class="est">ESTIMATE</span>'


# ---------------------------------------------------------------- small SVG diagrams
def trade_svg():
    """0.7 mm per mm: hip rearward vs seat rise at 30 deg for the S car (CLA45), seat in / out, from fit_review2.json"""
    rows = [r for r in FIT['rows'] if r['car'] == 'costway_mercedes_amg_cla45_12v' and r['deg'] == 30]
    pts = {(r['mode'], r['fam']): (r['seat_rise'], r['hip_back']) for r in rows}
    W, H = 720, 360; x0, x1, y0, y1 = -30, 110, -90, 70
    X = lambda v: 70 + (v - x0) / (x1 - x0) * (W - 230); Y = lambda v: 20 + (y1 - v) / (y1 - y0) * (H - 70)
    o = [f'<svg class="diag" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="trade-off chart">']
    for v in range(-80, 71, 20):
        o.append(f'<line class="gr" x1="{X(x0)}" x2="{X(x1)}" y1="{Y(v):.0f}" y2="{Y(v):.0f}"/><text x="{X(x0)-8}" y="{Y(v)+5:.0f}" text-anchor="end">{v:+d}</text>')
    for v in range(-20, 111, 20):
        o.append(f'<text x="{X(v):.0f}" y="{H-32}" text-anchor="middle">{v:+d}</text>')
    o.append(f'<line class="ax" x1="{X(x0)}" x2="{X(x1)}" y1="{Y(0):.0f}" y2="{Y(0):.0f}" stroke-width="2"/>')
    o.append(f'<text x="{W/2}" y="{H-8}" text-anchor="middle">seat height change vs today (mm, + = higher)</text>')
    o.append(f'<text x="16" y="{H/2}" transform="rotate(-90 16 {H/2})" text-anchor="middle">hip position (mm, + = further back)</text>')
    for mode, col, name in (('A', 'var(--warn)', 'seat IN'), ('B', 'var(--ok)', 'seat OUT')):
        a = pts[(mode, 'R2B')]; b = pts[(mode, 'R2A')]; k = (b[1] - a[1]) / (b[0] - a[0])
        xa, xb = a[0] - 25, b[0] + 25
        o.append(f'<line class="ln" stroke="{col}" x1="{X(xa):.0f}" y1="{Y(a[1] + k * (xa - a[0])):.0f}" x2="{X(xb):.0f}" y2="{Y(a[1] + k * (xb - a[0])):.0f}"/>')
        for p, lab in ((a, 'low wedge'), (b, 'rim-rest')):
            o.append(f'<circle cx="{X(p[0]):.0f}" cy="{Y(p[1]):.0f}" r="7" fill="{col}"/><text x="{X(p[0])+12:.0f}" y="{Y(p[1])+22:.0f}">{lab}</text>')
        o.append(f'<text class="tb" x="{X(xb)+6:.0f}" y="{Y(a[1] + k * (xb - a[0]))+5:.0f}" fill="{col}">{name}, 30°</text>')
    o.append(f'<circle cx="{X(0)}" cy="{Y(0)}" r="6" fill="var(--ink)"/><text x="{X(0)-10}" y="{Y(0)-12}" text-anchor="end">today: seat in, flat</text>')
    o.append('</svg>')
    return ''.join(o), pts


def wedge_set_svg():
    """the 4 wedges (M car, seat out), side profiles to scale, colour + number + ribs"""
    from math import tan, radians
    SF = {0: 0, 10: 16, 20: 32, 30: 46}; RA = {0: 0, 10: 3, 20: 9, 30: 17}
    COL = {0: ('#f4f4f2', '#777'), 10: ('#5aa9e6', '#245d8a'), 20: ('#f2c84b', '#8a6a12'), 30: ('#e2574c', '#8a231b')}
    NAME = {0: 'white', 10: 'blue', 20: 'yellow', 30: 'red'}
    W, H = 900, 270; s = 0.75; o = [f'<svg class="diag" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="the four wedges">']
    for i, d in enumerate((0, 10, 20, 30)):
        yf = -90 - 46 + 0.5; yrb = 110 - SF[d]; zt = 12 + RA[d]
        pts = [(yf, -10), (yrb, -10), (yrb, zt), (yf, zt + (yrb - yf) * tan(radians(d)))]
        ox = 20 + i * 222; oy = 200
        L = yrb - yf; P = ' '.join(f'{ox + (yrb - p[0]) * s:.0f},{oy - (p[1] + 10) * s:.0f}' for p in pts)
        f, st = COL[d]
        o.append(f'<polygon points="{P}" fill="{f}" stroke="{st}" stroke-width="2.5"/>')
        for r in range(d // 10):
            xr = ox + L * s - 12 - r * 7
            o.append(f'<rect x="{xr}" y="{oy - 18}" width="4" height="14" rx="2" fill="{st}"/>')
        o.append(f'<text class="tb" x="{ox + L * s - 4}" y="{oy - (zt + (yrb - yf) * tan(radians(d)) + 10) * s - 10:.0f}" font-size="30" text-anchor="end" fill="{st}">{d}°</text>')
        h_front = zt + (yrb - yf) * tan(radians(d)) + 10
        o.append(f'<text x="{ox}" y="{oy + 24}">{NAME[d]}, {d // 10} rib{"s" if d // 10 != 1 else ""}</text>')
        o.append(f'<text x="{ox}" y="{oy + 44}" fill="var(--muted)">{(yrb - yf):.0f} long, {h_front:.0f} tall at the front</text>')
    o.append(f'<text x="20" y="22" fill="var(--muted)">Side view, to scale (Power Wheels Jeep, seat out, ESTIMATE). Front of the car on the RIGHT, as in the car pictures. All 176 wide.</text>')
    o.append('</svg>')
    return ''.join(o)


def key_svg():
    """top view: offset rails make a turned-round wedge refuse to sit down"""
    W, H = 900, 340; o = [f'<svg class="diag" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="keying">']
    def panel(ox, rot, title, ok):
        s = 1.0; cx = ox + 200
        X = lambda x: cx + x * s
        o.append(f'<text class="tb" x="{ox + 20}" y="28">{title}</text>')
        o.append(f'<rect x="{X(-88)}" y="60" width="{176 * s}" height="200" rx="10" fill="var(--catch)" fill-opacity=".55" stroke="var(--catchst)" stroke-width="2.5" stroke-dasharray="8 4"/>')
        for rx in (-60, 75):
            o.append(f'<rect x="{X(rx - 10)}" y="45" width="20" height="230" fill="var(--metf)" stroke="var(--metst)" stroke-width="2"/>')
        for rx in ((-60, 75) if not rot else (60, -75)):
            o.append(f'<rect x="{X(rx - 10.2)}" y="60" width="20.4" height="200" fill="none" stroke="var(--catchst)" stroke-width="3"/>')
        o.append(f'<text x="{X(0)}" y="160" text-anchor="middle" font-size="30" class="tb" fill="var(--catchst)" transform="rotate({180 if rot else 0} {X(0)} 150)">20°</text>')
        if ok:
            o.append(f'<text x="{ox + 20}" y="{H - 28}" fill="var(--ok)" class="tb">Channels land on the rails:</text><text x="{ox + 20}" y="{H - 8}" fill="var(--ok)" class="tb">it drops in and sits flat.</text>')
        else:
            o.append(f'<text x="{ox + 20}" y="{H - 28}" fill="var(--red)" class="tb">Channels miss the rails by 15 mm:</text><text x="{ox + 20}" y="{H - 8}" fill="var(--red)" class="tb">it sits 10 mm high and can\'t be bolted.</text>')
            o.append(f'<path d="M{X(-75)-14},120 l28,28 m0,-28 l-28,28 M{X(60)-14},120 l28,28 m0,-28 l-28,28" stroke="var(--red)" stroke-width="5"/>')
        o.append(f'<text x="{X(-60)}" y="292" text-anchor="middle" fill="var(--muted)" font-size="13">rail</text><text x="{X(75)}" y="292" text-anchor="middle" fill="var(--muted)" font-size="13">rail</text>')
    panel(0, False, 'Right way round (seen from above)', True)
    panel(450, True, 'Turned round 180°', False)
    o.append('</svg>')
    return ''.join(o)


def measure_svg():
    """where to measure: seat in (left) and seat out (right), numbered"""
    W, H = 940, 430
    o = [f'<svg class="diag" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="where to measure">',
         '<defs><marker id="arr" markerWidth="8" markerHeight="8" refX="4" refY="4" orient="auto-start-reverse"><path d="M0,0 L8,4 L0,8z" fill="var(--parent)"/></marker></defs>']
    def car(ox, seat):
        fl = 360
        o.append(f'<path class="carl" d="M{ox+20},{fl} L{ox+430},{fl} L{ox+430},{fl+14} L{ox+20},{fl+14}Z"/>')
        o.append(f'<path class="carl" d="M{ox+20},{fl} L{ox+20},{fl-170} L{ox+80},{fl-170} L{ox+80},{fl-150} L{ox+40},{fl-150} L{ox+40},{fl}Z"/>')
        o.append(f'<path class="carl" d="M{ox+390},{fl} L{ox+390},{fl-150} L{ox+430},{fl-150} L{ox+430},{fl}Z"/>')
        o.append(f'<line x1="{ox+95}" y1="{fl-130}" x2="{ox+130}" y2="{fl-235}" stroke="var(--ink)" stroke-width="10" stroke-linecap="round" opacity=".5"/>')
        if seat:
            o.append(f'<path class="seatl" d="M{ox+230},{fl} L{ox+230},{fl-80} L{ox+350},{fl-80} L{ox+350},{fl-230} L{ox+385},{fl-230} L{ox+385},{fl}Z"/>')
        else:
            o.append(f'<path class="carl" d="M{ox+230},{fl-60} L{ox+250},{fl-60} L{ox+250},{fl-52} L{ox+230},{fl-52}Z"/>')
            o.append(f'<path d="M{ox+230},{fl} L{ox+230},{fl-80} L{ox+350},{fl-80} L{ox+350},{fl-230} L{ox+385},{fl-230} L{ox+385},{fl}" fill="none" stroke="var(--seatst)" stroke-dasharray="3 6" stroke-width="2"/>')
    def dim(x1, y1, x2, y2, n, tx, ty):
        o.append(f'<line class="dim" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"/><circle cx="{tx}" cy="{ty}" r="13" fill="var(--parent)"/><text x="{tx}" y="{ty+5}" text-anchor="middle" fill="#fff" class="tb">{n}</text>')
    car(0, True); car(480, False)
    fl = 360
    o.append('<text class="tb" x="20" y="24">Seat IN</text><text class="tb" x="500" y="24">Seat OUT</text>')
    # seat in
    dim(365, fl - 80, 365, fl - 230, 1, 340, fl - 160)
    dim(215, fl, 215, fl - 80, 2, 195, fl - 40)
    dim(40, fl - 20, 230, fl - 20, 3, 135, fl - 40)
    dim(45, fl, 45, fl - 150, 4, 65, fl - 100)
    dim(115, fl, 115, fl - 175, 5, 140, fl - 125)
    dim(40, fl - 190, 118, fl - 190, 6, 80, fl - 210)
    dim(350, 60, 350, fl - 232, 9, 330, 110)
    o.append(f'<text x="300" y="56" fill="var(--muted)" font-size="13">roll bar / anything above</text>')
    # seat out
    ox = 480
    dim(ox + 400, fl - 60, ox + 400, fl - 150, 7, ox + 420, fl - 105)
    dim(ox + 230, fl - 90, ox + 390, fl - 90, 8, ox + 310, fl - 110)
    dim(ox + 215, fl, ox + 215, fl - 60, 10, ox + 195, fl - 30)
    dim(ox + 352, fl - 250, ox + 388, fl - 250, 11, ox + 370, fl - 275)
    o.append(f'<text x="{ox + 395}" y="{fl - 300}" fill="var(--muted)" font-size="13" text-anchor="end">11 = old seat-back thickness (measure first)</text>')
    o.append('</svg>')
    return ''.join(o)


# ---------------------------------------------------------------- content
def nfmt(n):
    leg = 'clear of the dash' if n['legs_wheel_off'] == 'clear' else f"{abs(int(n['legs_wheel_off']))} mm short"
    kw = n['knee_wheel']; kwt = (f"{kw} mm, OK" if kw >= 25 else f"too close ({kw} mm): wheel off")
    back = n['hip_back']
    hp = "today's spot" if back == 0 else f"{abs(back)} mm {'further back' if back > 0 else 'forward'}"
    return (f"<b>{n['deg']}°</b> seat {n['seat_rise']:+d} mm · hip {hp}<br>"
            f"straight legs, wheel off: {leg}<br>knee to wheel, wheel on: {kwt}")


def fit_section():
    out = ['<p>Each row is one car, seat in or seat out, at the 4 angles. The beige shape is a <b>real cut through the chair CAD</b>; everything else '
           '(car body, seat, wedge, rails, jaw) is drawn from photo estimates and is dashed. The blue dashed line is where the hip sits today '
           '(seat in, flat); the blue dot is where it sits now. Skin-coloured bar = a straight 5-year-old leg (big child, 95th percentile); red means it '
           f'hits the dash. The black stroke is the steering wheel rim. {EST}</p>',
           '<p class="legend"><span><i class="sw" style="background:var(--wing)"></i>chair (real CAD)</span><span><i class="sw" style="background:var(--catch)"></i>tilt wedge</span>'
           '<span><i class="sw" style="background:var(--metf)"></i>aluminium rail / stay</span><span><i class="sw" style="background:var(--kit)"></i>printed foot / jaw</span>'
           '<span><i class="sw" style="background:var(--seatf)"></i>car seat</span><span><i class="sw" style="background:var(--carf);border:1px dashed var(--carst)"></i>car body</span></p>']
    nm = {'S': 'Small: Mercedes CLA45 (Costway, 1 seat)', 'M': 'Medium: Power Wheels Jeep Wrangler (the common GoBabyGo car)', 'L': 'Large: Power Wheels Dune Racer (2 seats)'}
    for cn in 'SML':
        for mode in 'AB':
            rows = [n for n in NUM if n['car'] == cn and n['mode'] == mode]
            hw = rows[0]['hw']
            out.append(f"<div class='carhead'>{nm[cn]}, seat {'IN' if mode == 'A' else 'OUT'} <span class='mut' style='font-weight:400'>(rim {hw} mm above the chair's underside) </span>{EST}</div>")
            out.append('<div class="grid4">' + ''.join(f"<figure>{svg(f'side_{cn}_{mode}_{n[chr(100)+chr(101)+chr(103)]}.svg')}<figcaption>{nfmt(n)}</figcaption></figure>" for n in rows) + '</div>')
    # summary table over all 13 cars
    rows = []
    E13 = {}
    for r in FIT['rows']:
        if r['fam'] != 'R2A': continue
        E13.setdefault(r['name'], {})[(r['mode'], r['deg'])] = r
    for name, d in E13.items():
        a30, b30 = d[('A', 30)], d[('B', 30)]
        def kn(mode):
            bad = [deg for deg in (10, 20, 30) if d[(mode, deg)]['knee_wheel'] < 25]
            return 'g:all angles' if not bad else ('w:wheel off at ' + ', '.join(f'{x}°' for x in bad))
        rows.append([E(name.split('(')[0].replace('12V', '').strip()), f"{a30['seat_rise']:+.0f} / {a30['hip_back']:+.0f}", f"{b30['seat_rise']:+.0f} / {b30['hip_back']:+.0f}", kn('A'), kn('B')])
    out.append('<h3>All 13 modelled cars at 30° (seat height / hip back, mm vs today) ' + EST + '</h3>')
    out.append(table(['car', 'seat IN, 30°', 'seat OUT, 30°', 'wheel on, seat IN', 'wheel on, seat OUT'], rows))
    out.append(md('Straight legs with the wheel OFF clear the dash at 30° in **all 13 cars**, both modes. With the wheel ON, the knee is the limit: about half the cars need the wheel off for the bigger angles. Car shapes come from photos (±10–15 %); 10 of the 13 are copied from a similar car. **These are estimates until we measure a real car (section 9).**'))
    return ''.join(out)


def main():
    t_svg, pts = trade_svg()
    S = lambda m, f: pts[(m, f)]
    B = []
    B.append("<h1>Car mount + tilt: the rim-rest design</h1><p class='mut'>GoBabyGo chair in 12 V ride-on cars, round 2 (2 Dec 2026). Chair pictures are cut or rendered from the real chair CAD. "
             "Car shapes are ESTIMATES from photos. Kit parts are concepts (green / purple, dashed).</p>")
    B.append(card('What you\'re deciding', md('Which design the CAD work should build first. Three reviewers (mechanical, design, child safety) worked separately and **all three picked the same one**. '
                                             'I re-checked their numbers with one shared model and the usual safety and strength checks.')))
    rec = md('**Build the "rim-rest" design, and use it seat-out first.** The chair sits on a printed wedge (one per angle) on two aluminium rails. '
             'At every angle the chair\'s back leans on a padded clamp hooked over the car\'s rim.\n\n'
             '- **Legroom:** with the seat out, the chair at 30° sits **14–57 mm further back** than today\'s seat-in flat position, in all 13 cars we modelled. Straight legs clear the dash at 30° in all 13 (wheel off).\n'
             '- **Nothing moves:** fixed wedges, bolts only. A wedge turned the wrong way round will not sit down (checked).\n'
             '- **Strong enough:** every part passes 2× the crash load, printed parts checked hot (60 °C car in the sun).\n'
             '- **One metal kit per car;** only the printed wedge changes with the angle. The back stay uses the same holes at all 4 angles.\n\n'
             '**The trade-off:** the seat gets higher as you tilt: +31 to +47 mm at 30° seat-out, +56 to +84 mm seat-in. Sideways tipping still has a 1.7× margin. '
             '**When I\'d pick differently:** if your therapist wants the lowest possible seat, the runner-up "low wedge" sits 14–50 mm lower at 30°, but gives up 9–35 mm of the rear room and leaves a changing gap behind the back.')
    B.append(card('My recommendation: <span class="pick">rim-rest, seat-out first</span>', rec, 'rec'))
    # 1
    B.append(card('1. The idea in one picture',
                  md('The chair bolts onto a **tilt wedge**. The wedge sits on **two aluminium rails** that stay in the car. A **front foot bar** takes the push in a crash. '
                     'At the back, a **rim jaw** hooks over the car\'s rim; the chair\'s back leans on its pad, and two short **metal stays** tie the chair to it.')
                  + f"<div class='two'><figure>{svg('hero_side.svg')}<figcaption>Side view, Power Wheels Jeep, seat out, 20°. Chair = real CAD cut. Car {EST}.</figcaption></figure>"
                  + "<div>" + md("**What each part does**\n\n- **Tilt wedge** (printed, one per angle): sets the angle, and carries the chair's 4 seat bolts.\n- **Two aluminium rails** (2020 extrusion): stay in the car; the wedge sits on them.\n- **Front foot bar** (printed): the rails plug into it; in a crash the wedge pushes on it and it pushes on the car's front wall.\n- **Rim jaw** (printed): hooks over the car's rim behind the chair; the chair's back leans on its pad.\n- **Two metal stays** (aluminium flat bar): tie the chair's back to the jaw, so the back can't lift off.\n\nWith the seat in, the same parts sit on the car seat, and the jaw hooks the top of the seat back.") + "</div></div>"
                  + f"<figure>{svg('view34_20.svg')}<figcaption>3/4 view from behind, same car and angle. The chair is rendered from the real CAD parts; kit parts are rough concept shapes; only the top of the car rim is drawn.</figcaption></figure>"))
    # 2
    B.append(card('2. How it fits cars', fit_section()))
    # 3
    a0 = S('A', 'R2B'); a1 = S('A', 'R2A'); b0 = S('B', 'R2B'); b1 = S('B', 'R2A')
    B.append(card('3. Your legroom question, answered',
                  md('**Short answer: take the seat out, and let the chair\'s back rest on the car\'s rim. That gains room; tilting with the seat in mostly costs room.**\n\n'
                     'Why: when the chair tilts back, its back leans into the car\'s rear wall. Below the rim the wall is in the way, so the chair has to move forward until its back just touches the rim edge. '
                     'The higher the rim, the more it pushes the chair forward. Taking the seat out does two things at once: the wall moves back by the seat-back thickness (about 40 mm), and the rim the chair leans on is the low body rim, not the tall seat back.')
                  + f"<div class='two'><figure>{svg('side_S_A_30.svg')}<figcaption>Seat IN, 30° (Mercedes CLA45): the tall seat back pushes the chair {abs(round(a1[1]))} mm forward. {EST}</figcaption></figure>"
                  f"<figure>{svg('side_S_B_30.svg')}<figcaption>Seat OUT, 30°, same car: the low rim lets it sit {round(b1[1])} mm further back than today. {EST}</figcaption></figure></div>"
                  + md('**The 0.7 rule.** For a given car and angle, you can buy rear room only with seat height: at 30°, every 10 mm higher gives about 7 mm further back. Every design we tried lands on this line; it is geometry, not a design choice. '
                       'The only way off the line is to move the rim itself, and that is what taking the seat out does (the green line sits above the orange one).')
                  + f"<figure>{t_svg}<figcaption>Mercedes CLA45 at 30°, {EST}. The rim-rest design sits higher on the line than the low wedge: more room, more height.</figcaption></figure>"))
    # 4
    B.append(card('4. The 4 tilt angles',
                  md('**One printed wedge per angle: 0°, 10°, 20°, 30°** (backward tilt only; your therapist confirms the set). Each wedge is printed for your car from 3 measurements, so it puts the chair exactly against the rim pad at that angle.\n\n'
                     '- **Tell them apart:** each angle has its own filament colour (white / blue / yellow / red), a big number on both sides, and 0–3 bumps on the front you can feel.\n'
                     '- **Can\'t go in backwards:** the two rails are deliberately not centred (one is 15 mm further out). A wedge turned round misses them and sits 10 mm high, so its bolts can\'t reach. We checked all 4 wedges both ways.\n'
                     '- **Printed on its side** (no supports): checked for all 4. Printing it flat would need 20 mm bridges and fails.\n'
                     '- **Size:** about 200–245 mm long, 176 wide, up to about 165 tall; it fits the P1S bed. Print time for the set about 80 h, about 2 kg PETG (ESTIMATE).')
                  + wedge_set_svg() + key_svg()
                  + md('**Changing the angle (child out, about 10 minutes, ESTIMATE):**')
                  + '<ol class="steps"><li>Take the child out.</li><li>Undo the 2 stay bolts on the chair back (5 mm hex key).</li><li>Undo the 4 seat bolts and lift the chair out.</li>'
                    '<li>Undo the 2 wedge bolts, lift the wedge out, drop in the new one (it only fits one way).</li><li>Bolt the wedge (2), set the chair on, bolt it (4).</li>'
                    '<li>Refit the stays <b>in the same holes</b>: their length doesn\'t change with the angle.</li><li>Check: the chair back touches the jaw pad (a coin should not slip in), and the knee-to-wheel check for this angle.</li></ol>'))
    # 5
    B.append(card('5. Mounting it to a new car',
                  md('**Tools:** 4 and 5 mm hex keys, 8 and 10 mm spanners, tape measure, marker. Seat-in mode also needs a drill with a 5.5 mm bit. **Time:** about 45–60 min the first time, after the parts are printed (ESTIMATE).')
                  + '<ol class="steps">'
                    '<li><b>Measure the car</b> (section 9): rim heights, seat-back thickness, opening size. These go into the wedge and jaw files.</li>'
                    '<li><b>Print</b> the front foot bar, 2 rear blocks, the jaw (with 0/1/2 mm shims) and the wedges you need. Cut the 2 rails to length.</li>'
                    '<li><b>Seat out:</b> take out the car seat with its own screws. If the battery sits under the seat, fit the printed battery cover first.</li>'
                    '<li>Push the rail ends into the foot bar and the rear blocks. Lay the frame in the opening: foot bar against the front wall of the opening, hooks under the ledge lip. Snug the hook screws (they only hold, they don\'t carry the load).</li>'
                    '<li><b>Hook the jaw over the rim</b> behind. Add shims until it doesn\'t rattle, then tighten its 2 screws.</li>'
                    '<li>Drop in the wedge for the angle you want; bolt it with 2 bolts and big washers.</li>'
                    '<li>Set the chair on the wedge; fit its 4 seat bolts from the seat side into the nuts held in the wedge.</li>'
                    '<li>Fit the 2 stays: chair end into the 2 back holes at height 296; jaw end into the jaw (one hole, set for this car).</li>'
                    '<li><b>Check:</b> rock the chair hard forward and back: no clunk. Chair back on the jaw pad. With the child in, 2 fingers (25 mm) between knee and wheel at every angle you\'ll use, or take the wheel off.</li>'
                    '<li>Plug the chair\'s unused holes (printed plugs).</li></ol>'
                  + md('**Seat in instead:** the rails sit on the car seat on printed pads and are bolted through the seat shell with printed backing plates; the foot bar hooks the seat\'s front lip and the jaw hooks the top of the seat back. Everything else is the same. '
                       'Use it for normal driving only after the pull test on a real seat (section 7); the seat\'s own screws into the car are the weak link.')))
    # 6
    bom = [
        ['2020 aluminium extrusion, 2 rails ~400 mm (+2 × 120 mm posts for ATVs)', 'AliExpress 1005001604693930', '2 (+1)', '≈ ₪45 (+₪22)'],
        ['M5 drop-in T-nuts for 2020 (6 mm slot)', 'AliExpress, search "2020 M5 T-nut"', '10', '≈ ₪10'],
        ['Big washers, 24 mm outside, 6.4 hole ("M6 × 24" penny washer). DIN 9021 M5/M6 are too small', 'stock or AliExpress', '8', '≈ ₪5'],
        ['Aluminium flat bar 25 × 3 mm, 2 × ~250 mm (the stays)', 'local hardware store', '1 m', '≈ ₪15'],
        ['M6 × 40 bolts + nuts (chair to wedge), M5 bolts + nuts (wedge, stays, jaw, hooks)', 'from your stock', '4 + ~10', '₪0'],
        ['PETG: 4 wedges (~2 kg) + foot bar, rear blocks, jaw, shims, plugs (~0.4 kg)', 'your filament', '~2.4 kg', '≈ ₪170'],
        ['Battery cover (only cars with the battery under the seat)', 'PETG', '~150 g', '≈ ₪10'],
        ['Optional: TPU strip on the jaw pad', 'your filament', '—', '—'],
        ['<b>Total per car, all 4 angles</b>', '', '', f'<b>≈ ₪250</b> {EST}'],
    ]
    B.append(card('6. Parts and cost', table(['part', 'where', 'qty', 'cost'], bom)
                  + md('No brackets: the rails plug into printed blocks, so no screw carries the crash load. Only print the angles your child uses. Prices are search-page prices (ESTIMATE); I could not see the Choice badge, so check in the app, and check your cart first. For the tests only: a hanging crane scale (≈ ₪40).')))
    # 7
    strength = [
        ['Rails, 850 N down', '2.2–2.7×', 'g:PASS'], ['Wedge pushing on the front foot bar in a 1.4 kN crash, hot', '9.5×', 'g:PASS'],
        ['Foot bar on the car\'s front wall', '11×', 'g:PASS'], ['Rim jaw hook (10 mm wall), hot', '2.7×', 'g:PASS'],
        ['Car rim lip under the jaw, hot', '2.4×', 'w:PASS on paper, test it'], ['Wedge hold-down with 24 mm washers, hot', '2.7×', 'g:PASS'],
        ['T-nut in the rail slot', '3.7×', 'w:PASS on paper, test it'], ['Chair seat bolts in the chair, hot', '2.2×', 'g:PASS'],
        ['Metal stays', '6.6×', 'g:PASS'], ['ATV goalpost', '3.1×', 'g:PASS']]
    B.append(card('7. Safety: what we made sure of',
                  md('Every check below also ran a deliberately bad version, and the bad version failed, so we know the check can see a problem.')
                  + table(['check', 'result', ''], [
                      ['Strength (2× the crash load needed; printed parts at 60 °C)', 'all 16 items 2.2× or more; the bad versions (small washer, thin jaw, PVC rail) failed', 'g:PASS'],
                      ['Tipping sideways on a 15° slope, worst car and angle', '1.72× (needs 1.0)', 'g:PASS'],
                      ['Wedge turned round can\'t be fitted (all 4 angles)', 'sits 10 mm high, can\'t bolt', 'g:PASS'],
                      ['Right-way wedge drops in (all 4 angles)', 'no collision', 'g:PASS'],
                      ['Finger traps with the chair out (5.5–12 mm gap, 10 mm deep): rail ends inside the printed blocks, rail slots, jaw throat', 'deepest 1.5 mm (rail slot); an open rail end would be 58 mm, so the blocks are needed', 'g:PASS'],
                      ['Nothing moves while the child is in (fixed wedges, bolts only)', 'no closing gap by design', 'g:by design'],
                      ['Lowering the chair onto the jaw pad when changing angle (child out)', 'finger check not run yet; rule: hands on the arm rests while lowering', 'w:CAD check'],
                      ['Gap between chair back and jaw pad', '2 mm or less with shims (fit check)', 'w:check at fitting'],
                      ['Knee to wheel 25 mm, head 50 mm from the car', 'per car, per angle', 'w:measure your car'],
                      ['Roll bars / anything over the head', 'not in our car models', 'r:UNDETERMINED']])
                  + '<details><summary>Strength details</summary>' + table(['part', 'margin', ''], strength) + '</details>'
                  + md('**Still to prove with real parts:** the jaw on a real car rim (hot too), the T-nuts pulling out of the rail, and the seat-in mode on a real car seat. Then the standard toy test: a 25 kg sandbag driven 3 times into a 50 mm step, at 0° and 30°.')))
    # 8
    dropped = [
        ['1', 'PVC pipe rails', 'bend too much under the child\'s weight alone: 0.86× (needs 2×)'],
        ['1', 'Printed plastic rails', '0.80×'],
        ['1', 'Aluminium rails running across the car', 'fail a crash push on wide cars: 0.85× at 520 mm'],
        ['1', 'Dovetail slide + 2 knobs for the wedge', 'in a crash the knobs carry the load: 1.79×, and screws must only lock'],
        ['1', 'A shoe bolted through the car\'s thin wall', 'the plastic wall tears: 0.50×'],
        ['1', 'Pivot below the rails', 'moves the hip 178 mm FORWARD at 30°, the opposite of what you want'],
        ['1', 'Rocker + ball-lock pin; pin-plate cradle', 'moving parts near the child (pinch), and you prefer fixed parts'],
        ['1', 'Wedge made of 2 halves', 'can be fitted mirrored, which tilts the child forward'],
        ['1', 'Printed stay links', '1.17× when hot (needs 2×); now aluminium'],
        ['2', '"Low wedge" (chair\'s rear edge stays down)', 'runner-up: 14–50 mm lower seat at 30°, but 9–35 mm less rear room and a changing gap behind the back'],
        ['2', 'Raising the rear to keep today\'s hip position', 'needs 86–169 mm of lift at 30°: far too high'],
        ['2', 'Hanging the rails 40 mm down into the seat hole', 'loses rear room from 10°; OK only at 0°'],
        ['2', '2040 extrusion across the car', 'no natural front stop; bolts would carry the crash load'],
        ['2', 'Daily swap with a ball-lock pin', 'loose pins and tethers; bolts only'],
        ['2', 'Wedge printed flat', '20 mm bridges: fails the print check'],
        ['2', 'Square rail channels, printed on the side', '2 unsupported 10 mm ceilings: fixed with a 45° slope on one side'],
        ['2', '18 mm washers on the wedge', '1.42× hot: now 24 mm (2.7×)'],
        ['2', 'Rim jaw with a 6 mm hook', '0.96× hot: now 10 mm (2.7×)'],
    ]
    B.append(card('8. What we tried and dropped, and why', table(['round', 'idea', 'why it was dropped (the number)'], dropped)))
    # 9
    meas = [
        ['1', 'Seat-back top above the seat surface (seat in)', 'mm'], ['2', 'Seat surface above the floor', 'mm'],
        ['3', 'Floor length: seat-back face to the front wall (at the floor)', 'mm'], ['4', 'Front wall / dash top above the floor; is the dash upright or sloped?', 'mm, shape'],
        ['5', 'Steering wheel: lowest point of the rim above the floor', 'mm'], ['6', 'Steering wheel: front wall to the rim (level); can the wheel come off?', 'mm, yes/no'],
        ['7', 'Seat out: lowest solid body rim behind the seat, above the ledge', 'mm'], ['8', 'Seat out: opening length and width; ledge width front, back and sides', 'mm'],
        ['9', 'Anything above or behind the head (roll bar): height and distance from the seat back', 'mm'], ['10', 'Ledge top vs where the seat surface was', 'mm'],
        ['11', 'Seat-back thickness at the rim height (before you take the seat out)', 'mm'], ['12', 'Rim wall thickness where the jaw goes; is it a single wall or a hollow box?', 'mm'],
        ['13', 'Where is the battery? How is the seat held (how many screws / knobs)?', 'notes'], ['14', 'Photos: side view with a tape measure in shot, seat in and seat out', 'photos'],
    ]
    qs = [
        ('Q1. Should the angle only be changed with the child out of the car?', 'Yes. With fixed wedges it can\'t happen any other way (the chair has to come off), so this just writes it down.'),
        ('Q2. Should we plug the chair\'s open bolt holes when they aren\'t used?', 'Yes: small printed plugs. The empty holes are 17 mm deep, deep enough to trap a small finger.'),
        ('Q3. Use an angle only if the knee stays 25 mm from the wheel (or the wheel is off) and the head stays 50 mm from any car part, at every angle up to that one?', 'Yes. Expect "wheel off" at 20° and 30° in about half the cars. It must hold at every smaller angle too, because the knee passes through them when you change wedges.'),
        ('Q4. No cords or tethers on loose parts?', 'Yes. There are no pins now, only bolts; wedges you\'re not using stay at home, not in the car.'),
    ]
    B.append(card('9. What we need from you',
                  '<h3>(a) Measure 1–2 real cars (the Jeep first if you have it)</h3>' + measure_svg()
                  + md('A tape measure is enough; a photo with the tape in shot helps a lot. Numbers in the drawing match the list.')
                  + table(['#', 'what', 'your number'], [[a, b, f'<span class="mut">{c}</span>'] for a, b, c in meas], 'form')
                  + '<h3>(b) Four rule questions (my recommendation for each)</h3>'
                  + ''.join(f'<div class="qq"><b>{E(q)}</b>My recommendation: {E(a)}</div>' for q, a in qs)))
    Q = {"header": "Car mount", "question": "Go with the rim-rest design (seat-out first) as the base for CAD?",
         "options": [
             {"label": "Yes, rim-rest, seat-out first (Recommended)", "description": "All 3 reviewers' pick. Seat out, 30° keeps the hip 14–57 mm further back than today; strength, tip, keying and print checks pass. Seat 31–47 mm higher at 30°."},
             {"label": "Rim-rest, but seat-in first", "description": "Same parts. Simpler in cars where the seat must stay, but at 30° the hip moves 6–83 mm forward, and the seat fixing still needs its pull test."},
             {"label": "Low wedge instead", "description": "Seat 14–50 mm lower at 30°, but 9–35 mm less rear room, a changing gap behind the back, and the stay needs a slot."}],
         "multiSelect": False}
    B.append(card('The question', f"<p class='big'><b>{E(Q['question'])}</b></p><ol>" + ''.join(f"<li><b>{E(o['label'])}</b>: {E(o['description'])}</li>" for o in Q['options']) + '</ol>'
                  + md('After you answer: the 4 rule questions (section 9b) and the car measurements. While you decide, I keep going on everything that doesn\'t depend on the answer.'), 'q'))
    page = ("<!DOCTYPE html><html lang='en'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'>"
            "<title>Car mount + tilt: the rim-rest design</title><style>" + BP.CSS + EXTRA_CSS + "</style></head><body><main>" + ''.join(B) + "</main></body></html>")
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'index.html')
    open(out, 'w').write(page)
    json.dump({"questions": [Q]}, open(out + '.question.json', 'w'), indent=1)
    print('wrote', os.path.abspath(out), len(page), 'bytes')


if __name__ == '__main__':
    main()
