#!/usr/bin/env python3
"""page 5 plan sketch (seen from above, front at the bottom): chair footprint (chair_facts.md), its 4 M6 holes,
the round-4 corner pads, tube lines, tilt strips + toes + lips, and the strap-webbing keep-outs. Numbers, not art."""
S = 1.6; OX, OY = 300, 60
def P(x, y): return (OX + x * S, OY + (y + 125) * S)          # chair y +110 = rear (top of the sketch)
def pt(x, y): a, b = P(x, -y); return f'{a:.1f},{b:.1f}'
fp = [(-164.8, -90), (164.8, -90), (152, 60), (80, 110), (-80, 110), (-152, 60)]
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 520" font-family="system-ui,sans-serif" font-size="13">',
     '<rect width="600" height="520" fill="#fbfaf7"/>']
o.append(f'<polygon points="{" ".join(pt(x, y) for x, y in fp)}" fill="#eee8dc" stroke="#6b6a66" stroke-width="1.5"/>')
for (x0, x1, y0, y1) in ((88, 116, -68, -37), (88, 116, 50, 80), (-116, -88, -68, -37), (-116, -88, 50, 80)):
    a = P(x0, -y1); o.append(f'<rect x="{a[0]:.1f}" y="{a[1]:.1f}" width="{(x1-x0)*S:.1f}" height="{(y1-y0)*S:.1f}" fill="none" stroke="#9a3412" stroke-dasharray="3 3"/>')
for s in (-1, 1):   # tubes (seat in / out), beside the bolt column
    a = P(s * 61 - 10, -150); o.append(f'<rect x="{a[0]:.1f}" y="{a[1]:.1f}" width="{20*S:.1f}" height="{280*S:.1f}" fill="#3a3d42" opacity=".28"/>')
    x0 = 33 if s > 0 else -57   # tilt strip + lip + rear toe (dashed: tilt only)
    a = P(x0, -100); o.append(f'<rect x="{a[0]:.1f}" y="{a[1]:.1f}" width="{24*S:.1f}" height="{202*S:.1f}" fill="#e8772e" opacity=".35" stroke="#e8772e" stroke-dasharray="5 3"/>')
    tx = (57, 100) if s > 0 else (-100, -57); a = P(tx[0], -100)
    o.append(f'<rect x="{a[0]:.1f}" y="{a[1]:.1f}" width="{43*S:.1f}" height="{15*S:.1f}" fill="#e8772e" opacity=".35" stroke="#e8772e" stroke-dasharray="5 3"/>')
for x, y in ((-140, -74), (140, -74), (-88, 95), (88, 95)):
    a = P(x, -y); o.append(f'<circle cx="{a[0]:.1f}" cy="{a[1]:.1f}" r="{15*S:.1f}" fill="#e8772e" stroke="#9a3412"/>')
for x, y in ((-45, -33.4), (45, -33.4), (-45, 54.5), (45, 54.5)):
    a = P(x, -y); o.append(f'<circle cx="{a[0]:.1f}" cy="{a[1]:.1f}" r="{3.2*S:.1f}" fill="#1d1d1b"/>')
T = lambda x, y, t, c="#1d1d1b", anc="start": o.append(f'<text x="{x}" y="{y}" fill="{c}" text-anchor="{anc}">{t}</text>')
T(300, 22, 'Chair seen from above (front at the bottom), 1 square = real size x1.6', anc='middle')
T(300, 505, 'FRONT', '#6b6a66', 'middle'); T(300, 44, 'BACK (rests on the car seat back, nothing fixed)', '#6b6a66', 'middle')
T(470, 410, 'corner pad Ø30', '#9a3412'); T(470, 426, '(4, no tilt)', '#9a3412')
T(8, 300, 'tube under it', '#3a3d42'); T(8, 316, '(20x20 steel, 2)', '#3a3d42')
T(8, 180, 'tilt strip + toe', '#e8772e'); T(8, 196, '(dashed: tilt only)', '#e8772e')
T(470, 140, 'strap webbing', '#9a3412'); T(470, 156, 'keep clear', '#9a3412')
T(248, 238, 'chair M6 x4', '#1d1d1b')
o.append('</svg>')
open('../img/plan.svg', 'w').write('\n'.join(o))
