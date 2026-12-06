#!/usr/bin/env python3
"""r8 mech hand numbers (ESTIMATE, paper). Round-4/4b/5/5c/back conventions: margin = allowable/stress >= 2, PETG hot
bend 13.33 / shear 6 / bearing 8.33 MPa; PP skin 2.5 mm punching 5 MPa hot; self-tapper 88 N pull, 113 N shear (back/loads.py).
Chair frame: front edge y -90, M6 rows y -33.4 / +54.5 (x +-45). Hard stop (LC3): about the support's front edge,
M = 1400*h - W*(y_cg - y_piv); calibrated so o=0 gives round-4 307 N.m (2 x 1062 N at lever 144.5). W 255 N, y_cg -50.
o = overhang = chair front edge past the seat's support edge (mm)."""
import json, math
OUT = {}
W, YCG = 255.0, -50.0
M0 = 2 * 1062 * 144.5                     # N.mm at o = 0 (round 4)
FH = M0 + W * (YCG - (-90))               # 1400*h part, N.mm (gravity restores 40 mm at o=0)
def Mtip(o, t=0.0): return FH + 1400 * t - W * (YCG - (-90 + o))
CB_CAP = 2.175 * 1084                     # chair rear counterbore, N at 1x (round 3: 2.175x at 1084)
SPOOL_PUNCH = 2 * (60 + 60) * 2.5 * 5     # 3000 N at 1x
print('== A. today: chair bolted straight to 4 spools (pivot = seat edge) ==')
rowsA = []
for o in (0, 5, 10, 13, 15, 20, 25):
    U = Mtip(o) / (2 * (144.5 - o))
    rowsA.append(dict(o=o, U=round(U), m_counterbore=round(CB_CAP / U, 2), m_punch=round(SPOOL_PUNCH / U, 2)))
    print(f' o {o:3d}: rear uplift {U:5.0f} N/bolt  counterbore {CB_CAP/U:4.2f}x  spool punching {SPOOL_PUNCH/U:4.2f}x')
print(' front M6 over air: hole centre must be >= 40 mm inside the seat edge (60x60 plate half 30 + skin + nose R ~7, ESTIMATE)'
      f' -> o_air = 56.6 - 40 = {56.6-40:.0f} mm')
OUT['A_direct'] = rowsA
print('\n== B. sled (strips) under the whole chair; sled anchored by its OWN 4 spools; pivot = seat edge ==')
# chair->sled unchanged from round 4 (sled supports chair to y -90): counterbore 2.175x, sockets 2.01x / 3.80x with shanks.
for L in (100, 110, 130, 150):
    U = Mtip(60, 14) / (2 * L)
    print(f' rear-anchor lever L {L}: uplift {U:5.0f} N/anchor (o=60, t=14) -> punching {SPOOL_PUNCH/U:4.2f}x, plate bend {3486/U:4.2f}x')
# strip bending at the seat edge: front-edge down force 2*1062+255 = 2379 N at chair y -90, half per strip
Ff = (2 * 1062 + 255) / 2
sig = 13.33 / 2
rowsB = []
for name, b, h in (('flat strip 30x14 (no chin)', 30, 14), ('strip 30 + chin to 34 deep', 30, 34), ('strip 30 + chin to 44', 30, 44),
                   ('strip 30 + chin to 54', 30, 54), ('strip 40 + chin to 54', 40, 54),
                   ('Al 20x20x2 tube spine (240 MPa)', None, None)):
    if b:
        Z = b * h * h / 6; omax = Z * sig / Ff; tag = f'Z {Z:6.0f}'
    else:
        I = (20 ** 4 - 16 ** 4) / 12; Z = I / 10; omax = Z * 120 / Ff; tag = f'Z {Z:6.0f}'
    shear = Ff / ((b or 20) * (h or 20)) if b else 0
    rowsB.append(dict(option=name, Z=round(Z), o_max_2x=round(omax), o_max_safe=round(omax - 10)))
    print(f' {name:34s} {tag} -> o_max at 2x {omax:5.0f} mm (minus 10 mm nose radius: {omax-10:4.0f})')
OUT['B_strip'] = rowsB
# deflection at the chair front, chin 44, o 50, PETG E hot 1500
I = 30 * 44 ** 3 / 12; d = Ff * 50 ** 3 / (3 * 1500 * I); print(f' tip deflection chin44 o50 under the HARD STOP: {d:.2f} mm')
OUT['tip_defl_mm'] = round(d, 2)
print('\n== C. nose pad on the OUTER skirt face (couple) ==')
for o, dd in ((50, 60), (50, 90)):
    R = (Mtip(o) - 0) / dd
    print(f' o {o}, pad {dd} below the edge: pad pushes {R:5.0f} N into the skirt and the SAME {R:5.0f} N forward onto the spool bosses '
          f'(boss cap at 2x = {4004/2:.0f} N incl. the 1400 N stop) -> {4004/(1400+R):.2f}x')
print('\n== D. back stack (wide foot, 4 self-tappers) ==')
# back share (back/loads.json, worst car): 85 N. Direction from pitch about the chair front edge: key ~200 behind, ~100 up
F = 85.0; vy, vz = 200, 100; n = math.hypot(vy, vz)
V, P = F * vy / n, F * vz / n   # vertical lift share, pull share
print(f' service back load 85 N -> vertical {V:.0f} N, pull {P:.0f} N (pitch about front edge); lateral 70 N separately')
cap = 88.0 / 2                              # per screw at 2x
rowsD = []
for Hf, ns in ((60, 4), (90, 4), (120, 6)):
    lev = Hf - 8; top = ns // 2
    Dmax = (cap - P / ns) * top * lev / V
    Dmax_c = (cap - F / ns) * top * lev / F   # conservative: full 85 N vertical AND pull
    rowsD.append(dict(foot_h=Hf, screws=ns, D_max=round(Dmax), D_max_conservative=round(Dmax_c)))
    print(f' foot {Hf} tall, {ns} screws: max stack depth {Dmax:4.0f} mm (conservative {Dmax_c:4.0f})')
# lateral 70 N: pads at x +-60 -> lever 120, 2 screws per pad
for D in (20, 50, 70):
    f = 70 * D / 120 / 2; print(f'  lateral 70 N at D {D}: {f:4.1f} N/screw ({88/f:4.1f}x)')
# per-layer joint: M5 + captive nut pocket (shear-out d10 x 10 @ 6 MPa) as the moment tie, lever 30
cap_nut = math.pi * 10 * 10 * 6; Mj = cap_nut * 30 / 1000
for D in (10, 30, 50, 70):
    print(f'  layer joint at depth {D}: demand {F*D/1000:4.2f} N.m vs M5-tie capacity {Mj:4.1f} N.m -> {Mj/(F*D/1000):5.1f}x')
# T lips alone (no screw): lip 5 overhang, 4 thick, 45 engaged, triangular -> capacity
lip = 13.33 * 16 * 2 * 45 / (6 * 5); Mlip = lip * 45 / 6 / 1000
print(f'  T lips alone (45 tall layer): {lip:.0f} N pull, moment {Mlip:.1f} N.m -> D 50 gives {Mlip/(F*0.05):.2f}x (lips locate, M5 ties)')
# fuse: back screws give first (4 x 88 = 352 N) vs stack ties 2 x?; hard stop share 879 N
print(f'  fuse: 4 car screws {4*88} N pull < stack tie {cap_nut:.0f} N -> the car screws give first, chair/stack never')
OUT['D_back'] = rowsD
print('\n== E. back: roll lever ==')
for nm, a in (('1 central key (lips +-12.5)', 25), ('2 rails x +-30 (rods at +-59.3)', 60), ('wide foot pads x +-60', 120)):
    print(f' {nm:34s} lever {a:3d} -> roll stiffness x{(a/25)**2:5.1f}')
json.dump(OUT, open(__file__.replace('hand.py', 'hand.json'), 'w'), indent=1)
