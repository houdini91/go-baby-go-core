#!/usr/bin/env python3
"""page 7: the round-4c ladder sketch redrawn in ALUMINIUM 6061-T6 30x30x2 (D-cm-017). round 4c sketches, 2D matplotlib. APPROXIMATE geometry (chair_facts + ESTIMATE car widths). Every part labelled with
its material; one colour key on every image: printed orange, steel dark grey, PVC white, carbon black."""
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, Polygon, Patch
OUT = 'docs/design/onshape-notes/addons/carmount/r1/page7/img/'
C = dict(pet='#f28c28', st='#3d3d3d', al='#d3d9e0', al_e='#6b7480', pvc='#ffffff', pvc_e='#666', cf='#000000', car='#d9c7a3', car_e='#8a7550', ch='#a9c8e8', ch_e='#4d7aa8')
KEY = [Patch(fc=C['pet'], ec='k', label='printed PETG (new)'), Patch(fc=C['al'], ec=C['al_e'], label='aluminium 6061-T6 tube (silver)'),
       
       Patch(fc=C['car'], ec=C['car_e'], label='car (ESTIMATE)'), Patch(fc='none', ec=C['ch_e'], ls='--', label='GbG chair outline (existing)')]
CHAIR = [(-165, -90), (165, -90), (152, 60), (80, 110), (-80, 110), (-152, 60)]

def car(a, W, ledge=True):
    for sx in (-1, 1):
        a.add_patch(Rectangle((sx * W / 2 - (0 if sx > 0 else 12), -200), 12, 360, fc=C['car'], ec=C['car_e']))
        if ledge: a.add_patch(Rectangle((sx * W / 2 - (25 if sx > 0 else 0), -180), 25, 320, fc=C['car'], ec=C['car_e'], alpha=.45, hatch='//'))
    a.add_patch(Rectangle((-W / 2, 125), W, 12, fc=C['car'], ec=C['car_e'])); a.text(0, 141, 'car rear wall', ha='center', fontsize=7)

def beam(a, W, y, h, fc, ec='k', lab=None):
    a.add_patch(Rectangle((-W / 2 + 12, y - h / 2), W - 24, h, fc=fc, ec=(C['al_e'] if fc == C['al'] else ec), lw=1))
    if lab: a.text(W / 2 - 40, y + h / 2 + 3, lab, fontsize=7, ha='right', zorder=10, bbox=dict(fc='w', ec='none', pad=1, alpha=.85))

def chair(a): a.add_patch(Polygon(CHAIR, fc='none', ec=C['ch_e'], lw=2, ls='--', zorder=8)); a.text(0, 30, 'chair outline (above)', ha='center', fontsize=7, color=C['ch_e'], zorder=9)

def ladder(a, W, beam_fc, beam_h, labF, labR, bridge=True, ties=False):
    beam(a, W, -80, beam_h, beam_fc, lab=labF); beam(a, W, 100, beam_h, beam_fc, lab=labR)
    for sx in (-1, 1):
        a.add_patch(Rectangle((sx * 45 - 20, -95), 40, 205, fc=C['pet'], ec='k', zorder=3))           # link
        for y in (-80, 100): a.add_patch(Rectangle((sx * 150 - 15, y - 15), 30, 30, fc=C['pet'], ec='k', zorder=3))  # pads
        for y in (-80, 100): a.add_patch(Rectangle((sx * (W / 2 - 25) - 15, y - 18), 30, 36, fc=C['pet'], ec='k', zorder=3))  # end shoes
        for y in (-33.4, 54.5): a.add_patch(Circle((sx * 45, y), 4, fc='k', zorder=7))
        if ties: a.add_patch(Rectangle((sx * 45 - 8, 105), 16, 18, fc='#666', ec='k', zorder=6))
    if bridge: a.add_patch(Rectangle((-150, 100 - 12), 300, 24, fc='#b6bec8', ec=C['al_e'], zorder=4, hatch='xx'))

# ---- 1: recommended B, widest car, top + front section
fig, (a, b) = plt.subplots(1, 2, figsize=(14, 6.6), gridspec_kw=dict(width_ratios=[1.3, 1]))
W = 584; car(a, W); ladder(a, W, C['al'], 30, 'FRONT beam: ALUMINIUM 6061-T6 30x30x2, y -80', 'REAR beam: ALUMINIUM 6061-T6 30x30x2, y +100'); chair(a)
a.annotate('printed LINK (x2), 40 x 36 deep,\nchair M6 bolts into it', (45, 10), (190, -10), fontsize=7.5, arrowprops=dict(arrowstyle='->'), zorder=9)
a.annotate('printed PAD (x4) at x +-150:\nchair underside rests here, so\nDOWN loads enter near the ends', (-150, -80), (-310, -205), fontsize=7.5, arrowprops=dict(arrowstyle='->'), zorder=9)
a.annotate('ALUMINIUM BRIDGE 30x30x2 x 300 (hatched),\non top of the rear beam: takes the rear-bolt UPLIFT out to x +-150', (0, 100), (-60, 165), fontsize=7.5, arrowprops=dict(arrowstyle='->'), zorder=9)
a.annotate('printed END SHOE on the ledge (M5 + nut + bar)\n+ d40 boss in the side wall (forward)', (W / 2 - 25, 100), (40, -185), fontsize=7.5, arrowprops=dict(arrowstyle='->'), zorder=9)
a.text(0, -125, 'chair front edge (y -90)', ha='center', fontsize=7)
a.set_title('RECOMMENDED: side-to-side ALUMINIUM ladder (6061-T6 30x30x2), seat out, TOP view (front = down)\nwidest car 584 mm shown. Hard stop 2.21x (584) to 5.17x (401). 0.64-0.86 kg of tube. APPROXIMATE', fontsize=9.5)
a.set_xlim(-320, 320); a.set_ylim(-215, 190); a.set_aspect('equal'); a.axis('off'); # front section through the rear beam, hard stop
s = W / 2 - 25
b.add_patch(Rectangle((-W / 2, -70), 12, 170, fc=C['car'], ec=C['car_e'])); b.add_patch(Rectangle((W / 2 - 12, -70), 12, 170, fc=C['car'], ec=C['car_e']))
for sx in (-1, 1): b.add_patch(Rectangle((sx * (W / 2 - 12) - (25 if sx > 0 else 0), -30), 25, 8, fc=C['car'], ec=C['car_e'], hatch='//'))
b.add_patch(Rectangle((-s, -22), 2 * s, 30, fc=C['al'], ec=C['al_e'])); b.text(0, -9, 'rear beam ALUMINIUM 30x30x2', color='k', ha='center', fontsize=7.5)
b.add_patch(Rectangle((-150, 8), 300, 30, fc='#b6bec8', ec=C['al_e'], hatch='xx')); b.text(0, 20, 'aluminium bridge', ha='center', fontsize=7, color='k')
for sx in (-1, 1):
    b.add_patch(Rectangle((sx * 150 - 12, 38), 24, 8, fc=C['pet'], ec='k'))
    b.add_patch(Rectangle((sx * 45 - 20, 38), 40, 8, fc=C['pet'], ec='k'))
    b.annotate('', (sx * 45, 100), (sx * 45, 50), arrowprops=dict(arrowstyle='->', color='crimson', lw=2))
    b.text(sx * 45, 104, '1,062 N up', ha='center', fontsize=7.5, color='crimson')
    b.annotate('', (sx * 150, 68), (sx * 150, 48), arrowprops=dict(arrowstyle='->', color='crimson', lw=1.5))
    b.add_patch(Rectangle((sx * s - (30 if sx > 0 else 0), -26), 30, 38, fc=C['pet'], ec='k', alpha=.85))
b.text(-45, 41, 'link cap', fontsize=6.5, ha='center'); b.text(150, 64, 'uplift enters\nthe beam here', fontsize=7, color='crimson', ha='center')
b.text(0, -60, 'beam moment = load x (end - 150), not x (end - 45):\n132 mm lever instead of 237 at the widest car', ha='center', fontsize=8)
b.set_title('rear beam seen from the FRONT, hard stop (widest car)', fontsize=9.5)
b.set_xlim(-310, 310); b.set_ylim(-90, 145); b.set_aspect('equal'); b.axis('off')
fig.legend(handles=KEY, loc='lower center', ncol=6, fontsize=8, frameon=False); fig.tight_layout(rect=(0, .05, 1, 1)); fig.savefig(OUT + 'p7_ladder_alu_top_front.png', dpi=110); plt.close(fig)

print('ok')
