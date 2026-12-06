#!/usr/bin/env python3
"""round 4b sketches (2D, matplotlib, APPROXIMATE geometry from chair_facts + ESTIMATE car widths).
Every part is labelled with its material; one colour key on every image. New printed parts are orange."""
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, Polygon, Patch

OUT = 'docs/design/onshape-notes/addons/carmount/r1/page6/img/'
C = dict(pvc='#e8e8e0', pvc_e='#777', steel='#464e58', carbon='#111', petg='#e8772e', car='#b3b7bc', car_e='#5f6368',
         chair='#eee8dc', chair_e='#8a8478', bolt='#9aa1a9')
KEY = [Patch(fc=C['pvc'], ec=C['pvc_e'], label='PVC pipe 20 mm (white)'), Patch(fc=C['carbon'], label='carbon rod (insert option)'),
       Patch(fc=C['steel'], label='steel tube (dark)'), Patch(fc=C['petg'], label='printed PETG (new part, orange)'),
       Patch(fc=C['car'], ec=C['car_e'], label='car (grey), PP/PE 2.5 mm'), Patch(fc=C['chair'], ec=C['chair_e'], label='chair (existing, light)')]


def key(ax, loc='lower right'): ax.legend(handles=KEY, loc=loc, fontsize=7, framealpha=0.95)


# ---------- 1: seat-out side-to-side, top + side ----------
fig, (a, b) = plt.subplots(1, 2, figsize=(13, 6.2), gridspec_kw=dict(width_ratios=[1.25, 1]))
W = 584; Lw = W - 20
a.add_patch(Rectangle((-W / 2 - 12, -260), 12, 420, fc=C['car'], ec=C['car_e'])); a.add_patch(Rectangle((W / 2, -260), 12, 420, fc=C['car'], ec=C['car_e']))
for s in (-1, 1): a.add_patch(Rectangle((s * W / 2 - (25 if s > 0 else 0), -230), 25, 360, fc=C['car'], ec=C['car_e'], alpha=0.5, hatch='//'))
a.add_patch(Polygon([(-165, -90), (165, -90), (152, 60), (80, 110), (-80, 110), (-152, 60)], fc=C['chair'], ec=C['chair_e'], alpha=0.55))
for y, lab in ((-80, 'pipe E (3rd, bearing only)'), (-33.4, 'pipe F (front bolts)'), (54.5, 'pipe R (rear bolts)')):
    a.add_patch(Rectangle((-W / 2, y - 10), W, 20, fc=C['pvc'], ec=C['pvc_e'], lw=1.2, ls='--' if 'E' in lab else '-'))
    a.text(W / 2 - 30, y + 13, lab, fontsize=7, ha='right')
    for s in (-1, 1): a.add_patch(Rectangle((s * W / 2 - (30 if s > 0 else 0), y - 16), 30, 32, fc=C['petg'], ec='k', lw=0.6))
for x in (-45, 45):
    for y in (-33.4, 54.5):
        a.add_patch(Rectangle((x - 18, y - 16), 36, 32, fc=C['petg'], ec='k', lw=0.6)); a.add_patch(Circle((x, y), 3.2, fc=C['bolt']))
a.annotate('', (-45, 85), (45, 85), arrowprops=dict(arrowstyle='<->')); a.text(0, 90, 'bolts 90 apart', ha='center', fontsize=7)
a.annotate('', (-W / 2, -150), (W / 2, -150), arrowprops=dict(arrowstyle='<->')); a.text(0, -145, f'free span ≈ {Lw:.0f} mm (widest car; 380 in the narrowest)', ha='center', fontsize=8)
a.annotate('rear pipe: 2 × 1,062 N UP\nat the bolts, mid-span', (45, 54.5), (120, 140), fontsize=8, color='crimson', arrowprops=dict(arrowstyle='->', color='crimson'))
a.annotate('wall bracket\n(PETG) on 2.5 mm\nside wall', (W / 2 - 15, 54.5), (190, -230), fontsize=7, arrowprops=dict(arrowstyle='->'))
a.annotate('ledge (hatched):\noptional extension foot', (-W / 2 + 12, -200), (-280, -250), fontsize=7, arrowprops=dict(arrowstyle='->'))
a.annotate('saddle clamp (PETG)', (-45, -33.4), (-260, -60), fontsize=7, arrowprops=dict(arrowstyle='->'))
a.set_title('D-cm-011 as proposed, seat out, TOP (front = down). APPROXIMATE\nverdict: FAIL, hard stop 0.04–0.36× with any PVC variant', fontsize=9)
a.set_xlim(-320, 320); a.set_ylim(-270, 170); a.set_aspect('equal'); a.axis('off'); key(a, 'lower left')
# side: pipe bending (exaggerated)
import numpy as np
x = np.linspace(-Lw / 2, Lw / 2, 200); Lh = Lw / 2
d = np.where(np.abs(x) < 45, 1.0, (Lh - np.abs(x)) / (Lh - 45)) * 40
b.add_patch(Rectangle((-Lh - 25, -60), 25, 160, fc=C['car'], ec=C['car_e'])); b.add_patch(Rectangle((Lh, -60), 25, 160, fc=C['car'], ec=C['car_e']))
b.plot(x, 0 * x, color=C['pvc_e'], lw=7, alpha=0.35, label='pipe at rest'); b.plot(x, d, color='crimson', lw=2.5, label='rear pipe under the hard stop (exaggerated)')
for xx in (-45, 45): b.annotate('', (xx, 45), (xx, 5), arrowprops=dict(arrowstyle='->', color='crimson', lw=2)); b.text(xx, 50, '1,062 N', ha='center', fontsize=8, color='crimson')
b.add_patch(Rectangle((-165, 50 + 15), 330, 22, fc=C['chair'], ec=C['chair_e'], alpha=0.6)); b.text(0, 92, 'chair base (rigid, 330 wide)', ha='center', fontsize=8)
for s in (-1, 1): b.add_patch(Rectangle((s * Lh - (35 if s > 0 else 0), -14), 35, 28, fc=C['petg'], ec='k'))
b.text(0, -40, 'moment = 1,062 N × (span/2 − 45)  →  up to 251 N·m per pipe\n20 mm PVC carries 12.5 N·m hot; 2× needs 530 N·m', ha='center', fontsize=8)
b.set_title('rear pipe, seen from the FRONT, hard stop', fontsize=9); b.set_xlim(-330, 330); b.set_ylim(-85, 130); b.set_aspect('equal'); b.axis('off'); b.legend(fontsize=7, loc='upper center', bbox_to_anchor=(0.5, 0.02))
fig.tight_layout(); fig.savefig(OUT + 'r4b_1_seatout_top_side.png', dpi=110); plt.close(fig)

# ---------- 2: close-up bracket / pipe / saddle (section across the pipe, and wall section) ----------
fig, (a, b) = plt.subplots(1, 2, figsize=(12, 5.4))
# a: section through a saddle, across the pipe (pipe axis into the page)
a.add_patch(Rectangle((-60, 30), 120, 16, fc=C['chair'], ec=C['chair_e'])); a.text(0, 50, 'chair base (16 mm grip, M6 head in Ø20 counterbore above)', ha='center', fontsize=7)
a.add_patch(Polygon([(-24, 30), (24, 30), (24, 0), (16, -14), (-16, -14), (-24, 0)], fc=C['petg'], ec='k')); a.text(30, 18, 'saddle top (PETG)', fontsize=7)
a.add_patch(Polygon([(-24, -2), (24, -2), (24, -24), (-24, -24)], fc=C['petg'], ec='k', alpha=0.75)); a.text(30, -20, 'saddle cap (PETG)\nkeyed to the top, locked\nby 2 × M5 + nut (D-cm-014)', fontsize=7)
a.add_patch(Circle((0, 0), 10, fc=C['pvc'], ec=C['pvc_e'], lw=1.5, zorder=3)); a.add_patch(Circle((0, 0), 8, fc='white', ec=C['pvc_e'], zorder=3))
a.add_patch(Circle((0, 2.2), 4, fc=C['carbon'], zorder=4)); a.add_patch(Circle((0, -6), 4, fc=C['carbon'], zorder=4, alpha=0.35))
a.text(-58, -42, 'PVC 20×2 (white). Insert options: 1 carbon 8 (black),\n2 carbon 8 bonded (black + grey) or a 16 mm dowel.\nBest of these still 0.36× on the hard stop.', fontsize=7)
a.plot([-28, 28], [26, 26], color=C['bolt'], lw=0); a.add_patch(Rectangle((-3, 30), 6, 16, fc=C['bolt'])); a.text(-58, 36, 'M6 (chair A-hole)\ninto a nut in the saddle', fontsize=6)
a.set_title('saddle clamp, section across the pipe (APPROXIMATE)', fontsize=9); a.set_xlim(-65, 95); a.set_ylim(-50, 60); a.set_aspect('equal'); a.axis('off'); key(a, 'upper right')
# b: wall bracket section (car side wall + ledge)
b.add_patch(Rectangle((0, -80), 2.5, 200, fc=C['car'], ec=C['car_e'])); b.add_patch(Rectangle((-30, -80), 2.5, 200, fc=C['car'], ec=C['car_e'], alpha=0.6))
b.text(-28, 105, 'outer skin\n(blow-moulded:\ncavity behind the\ninner skin is\nUNREACHABLE)', fontsize=6)
b.add_patch(Rectangle((2.5, -60), 25, 4, fc=C['car'], ec=C['car_e'])); b.text(30, -66, 'seat ledge (2.5 mm)', fontsize=7)
b.add_patch(Polygon([(2.5, 40), (40, 40), (40, -30), (2.5, -30)], fc=C['petg'], ec='k')); b.add_patch(Circle((24, 5), 10.5, fc=C['pvc'], ec=C['pvc_e'], lw=1.5))
b.add_patch(Polygon([(20, -30), (40, -30), (40, -56), (20, -56)], fc=C['petg'], ec='k', alpha=0.7)); b.text(44, -48, 'optional extension foot (PETG)\non the ledge: carries DOWN loads;\n2 × M5 + nut in a PETG bar under\nthe ledge: uplift 2.12×, forward 0.71×', fontsize=6.5)
for z in (30, -20): b.add_patch(Rectangle((-8, z - 1.5), 20, 3, fc=C['bolt']))
b.text(44, 22, 'wall bracket (PETG)\nself-tapping screws into ONE skin:\n125 N shear / 220 N pull-out each\nend load 1,118 N in the wall plane\n→ 4 screws 0.45×, 18 needed', fontsize=6.5, color='crimson')
b.annotate('1,062 N up', (24, 16), (60, 75), fontsize=7, color='crimson', arrowprops=dict(arrowstyle='<-', color='crimson'))
b.set_title('wall bracket, section through the side wall (APPROXIMATE)', fontsize=9); b.set_xlim(-35, 150); b.set_ylim(-85, 125); b.set_aspect('equal'); b.axis('off')
fig.tight_layout(); fig.savefig(OUT + 'r4b_2_bracket_pipe_saddle.png', dpi=110); plt.close(fig)

# ---------- 3: seat-in, no tubes: section front-to-back through one bolt column ----------
fig, a = plt.subplots(figsize=(11, 5))
a.add_patch(Polygon([(-300, 0), (110, 0), (110, -2.5), (-297.5, -2.5), (-297.5, -70), (-300, -70)], fc=C['car'], ec=C['car_e']))
a.text(-295, -82, 'car seat front skirt', fontsize=7); a.text(120, -10, 'car seat skin 2.5 mm PP\n(seat unscrewed to reach under)', fontsize=7)
a.add_patch(Rectangle((-90, 8), 200, 20, fc=C['chair'], ec=C['chair_e'], alpha=0.7)); a.text(0, 32, 'chair base (existing holes A, y −33 / +54)', ha='center', fontsize=8)
a.add_patch(Rectangle((-90, 0), 30, 8, fc=C['petg'], ec='k')); a.text(-90, -14, 'corner pad', fontsize=7)
for y in (-33.4, 54.5):
    a.add_patch(Rectangle((y - 20, -2.5), 40, 10.5, fc=C['petg'], ec='k'))               # boss through the skin + spacer
    a.add_patch(Rectangle((y - 30, -16.5), 60, 14, fc=C['petg'], ec='k'))                  # backing plate
    a.add_patch(Rectangle((y - 3, -24), 6, 52, fc=C['bolt'])); a.add_patch(Rectangle((y - 10, -24), 20, 3, fc='#999'))
a.annotate('printed spool (PETG): Ø40 boss in a Ø40 hole-saw hole\n+ 60×60×14 plate under the skin, M6 + nut + Ø20 washer\nforward: boss bears on the skin, 2.86×; uplift: plate 2.82× / 3.28×', (54.5, -10), (-200, -85), fontsize=7.5,
           arrowprops=dict(arrowstyle='->'))
a.annotate('', (-200, 18), (-110, 18), arrowprops=dict(arrowstyle='->', color='crimson', lw=2)); a.text(-200, 22, '1.4 kN forward', color='crimson', fontsize=8)
a.annotate('', (54.5, 60), (54.5, 32), arrowprops=dict(arrowstyle='->', color='crimson', lw=2)); a.text(58, 52, '1,062 N up (hard stop)', color='crimson', fontsize=8)
a.text(-290, 60, 'Car seat to car body: the whole seat must hold ~1.1 kN at its REAR fixings (ESTIMATE).\n'
       'Self-tapping screws 220 N each → 11 needed. 2 × M5 + nut in a PETG bar under the ledge → 4.1× (if reachable).', fontsize=7.5, color='crimson')
a.set_title('SEAT IN, NO TUBES: section front-to-back through one bolt column (APPROXIMATE, front = left)', fontsize=9)
a.set_xlim(-310, 330); a.set_ylim(-110, 110); a.set_aspect('equal'); a.axis('off'); key(a, 'upper right')
fig.tight_layout(); fig.savefig(OUT + 'r4b_3_seatin_notube.png', dpi=110); plt.close(fig)
print('ok')
