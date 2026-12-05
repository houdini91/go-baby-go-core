#!/usr/bin/env python3
"""round 4c sketches, 2D matplotlib. APPROXIMATE geometry (chair_facts + ESTIMATE car widths). Every part labelled with
its material; one colour key on every image: printed orange, steel dark grey, PVC white, carbon black."""
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, Polygon, Patch
OUT = 'docs/design/onshape-notes/addons/carmount/r1/round4c/img/'
C = dict(pet='#f28c28', st='#3d3d3d', pvc='#ffffff', pvc_e='#666', cf='#000000', car='#d9c7a3', car_e='#8a7550', ch='#a9c8e8', ch_e='#4d7aa8')
KEY = [Patch(fc=C['pet'], ec='k', label='printed PETG (new)'), Patch(fc=C['st'], label='steel tube'),
       Patch(fc=C['pvc'], ec=C['pvc_e'], label='PVC pipe 20 mm'), Patch(fc=C['cf'], label='carbon rod 8 mm'),
       Patch(fc=C['car'], ec=C['car_e'], label='car (ESTIMATE)'), Patch(fc='none', ec=C['ch_e'], ls='--', label='GbG chair outline (existing)')]
CHAIR = [(-165, -90), (165, -90), (152, 60), (80, 110), (-80, 110), (-152, 60)]

def car(a, W, ledge=True):
    for sx in (-1, 1):
        a.add_patch(Rectangle((sx * W / 2 - (0 if sx > 0 else 12), -200), 12, 360, fc=C['car'], ec=C['car_e']))
        if ledge: a.add_patch(Rectangle((sx * W / 2 - (25 if sx > 0 else 0), -180), 25, 320, fc=C['car'], ec=C['car_e'], alpha=.45, hatch='//'))
    a.add_patch(Rectangle((-W / 2, 125), W, 12, fc=C['car'], ec=C['car_e'])); a.text(0, 141, 'car rear wall', ha='center', fontsize=7)

def beam(a, W, y, h, fc, ec='k', lab=None):
    a.add_patch(Rectangle((-W / 2 + 12, y - h / 2), W - 24, h, fc=fc, ec=ec, lw=1))
    if lab: a.text(W / 2 - 40, y + h / 2 + 3, lab, fontsize=7, ha='right')

def chair(a): a.add_patch(Polygon(CHAIR, fc='none', ec=C['ch_e'], lw=2, ls='--', zorder=8)); a.text(0, 30, 'chair outline (above)', ha='center', fontsize=7, color=C['ch_e'], zorder=9)

def ladder(a, W, beam_fc, beam_h, labF, labR, bridge=True, ties=False):
    beam(a, W, -80, beam_h, beam_fc, lab=labF); beam(a, W, 100, beam_h, beam_fc, lab=labR)
    for sx in (-1, 1):
        a.add_patch(Rectangle((sx * 45 - 20, -95), 40, 205, fc=C['pet'], ec='k', zorder=3))           # link
        for y in (-80, 100): a.add_patch(Rectangle((sx * 150 - 15, y - 15), 30, 30, fc=C['pet'], ec='k', zorder=3))  # pads
        for y in (-80, 100): a.add_patch(Rectangle((sx * (W / 2 - 25) - 15, y - 18), 30, 36, fc=C['pet'], ec='k', zorder=3))  # end shoes
        for y in (-33.4, 54.5): a.add_patch(Circle((sx * 45, y), 4, fc='k', zorder=7))
        if ties: a.add_patch(Rectangle((sx * 45 - 8, 105), 16, 18, fc='#666', ec='k', zorder=6))
    if bridge: a.add_patch(Rectangle((-150, 100 - 8), 300, 16, fc='#777777', ec='k', zorder=4, hatch='xx'))

# ---- 1: recommended B, widest car, top + front section
fig, (a, b) = plt.subplots(1, 2, figsize=(14, 6.6), gridspec_kw=dict(width_ratios=[1.3, 1]))
W = 584; car(a, W); ladder(a, W, C['st'], 20, 'FRONT beam: steel 40x20x2 (40 upright), y -80', 'REAR beam: steel 40x20x2, y +100'); chair(a)
a.annotate('printed LINK (x2), 40 x 36 deep,\nchair M6 bolts into it', (45, 10), (190, -10), fontsize=7.5, arrowprops=dict(arrowstyle='->'), zorder=9)
a.annotate('printed PAD (x4) at x +-150:\nchair underside rests here, so\nDOWN loads enter near the ends', (-150, -80), (-310, -205), fontsize=7.5, arrowprops=dict(arrowstyle='->'), zorder=9)
a.annotate('steel BRIDGE 40x20x2 x 300 (hatched):\ntakes the rear-bolt UPLIFT out to x +-150', (0, 100), (-60, 165), fontsize=7.5, arrowprops=dict(arrowstyle='->'), zorder=9)
a.annotate('printed END SHOE on the ledge (M5 + nut + bar)\n+ d40 boss in the side wall (forward)', (W / 2 - 25, 100), (40, -185), fontsize=7.5, arrowprops=dict(arrowstyle='->'), zorder=9)
a.text(0, -125, 'chair front edge (y -90)', ha='center', fontsize=7)
a.set_title('RECOMMENDED (B): side-to-side steel ladder, seat out, TOP view (front = down)\nwidest car 584 mm shown. Hard stop 2.02x (584) to 4.39x (401). APPROXIMATE', fontsize=9.5)
a.set_xlim(-320, 320); a.set_ylim(-215, 190); a.set_aspect('equal'); a.axis('off'); pass
# front section through the rear beam, hard stop
s = W / 2 - 25
b.add_patch(Rectangle((-W / 2, -70), 12, 170, fc=C['car'], ec=C['car_e'])); b.add_patch(Rectangle((W / 2 - 12, -70), 12, 170, fc=C['car'], ec=C['car_e']))
for sx in (-1, 1): b.add_patch(Rectangle((sx * (W / 2 - 12) - (25 if sx > 0 else 0), -30), 25, 8, fc=C['car'], ec=C['car_e'], hatch='//'))
b.add_patch(Rectangle((-s, -22), 2 * s, 40, fc=C['st'], ec='k')); b.text(0, -2, 'rear beam steel 40x20x2', color='w', ha='center', fontsize=7.5)
b.add_patch(Rectangle((-150, 18), 300, 20, fc='#777777', ec='k', hatch='xx')); b.text(0, 25, 'steel bridge', ha='center', fontsize=7, color='w')
for sx in (-1, 1):
    b.add_patch(Rectangle((sx * 150 - 12, 18), 24, 20, fc=C['pet'], ec='k'))
    b.add_patch(Rectangle((sx * 45 - 20, 38), 40, 36, fc=C['pet'], ec='k'))
    b.annotate('', (sx * 45, 120), (sx * 45, 76), arrowprops=dict(arrowstyle='->', color='crimson', lw=2))
    b.text(sx * 45, 124, '1,062 N up', ha='center', fontsize=7.5, color='crimson')
    b.annotate('', (sx * 150, 60), (sx * 150, 40), arrowprops=dict(arrowstyle='->', color='crimson', lw=1.5))
    b.add_patch(Rectangle((sx * s - (30 if sx > 0 else 0), -22), 30, 40, fc=C['pet'], ec='k', alpha=.85))
b.text(-60, 50, 'link', fontsize=7); b.text(150, 64, 'uplift enters\nthe beam here', fontsize=7, color='crimson', ha='center')
b.text(0, -60, 'beam moment = load x (end - 150), not x (end - 45):\n132 mm lever instead of 237 at the widest car', ha='center', fontsize=8)
b.set_title('rear beam seen from the FRONT, hard stop (widest car)', fontsize=9.5)
b.set_xlim(-310, 310); b.set_ylim(-90, 145); b.set_aspect('equal'); b.axis('off')
fig.legend(handles=KEY, loc='lower center', ncol=6, fontsize=8, frameon=False); fig.tight_layout(rect=(0, .05, 1, 1)); fig.savefig(OUT + 'r4c_1_recommended_ladder.png', dpi=110); plt.close(fig)

# ---- 2: runner-up C and the PVC+carbon tie-down (3b), narrowest + widest
fig, (a, b) = plt.subplots(1, 2, figsize=(14, 6.4))
W = 584; car(a, W); ladder(a, W, C['st'], 30, 'FRONT beam: steel 30x30x3', 'REAR beam: steel 30x30x3', bridge=False); chair(a)
a.set_title('RUNNER-UP (C): 2 x steel 30x30x3, same links + pads, no bridge\nhard stop 2.18x (584) .. 3.54x (401); 1.9-2.9 kg steel; fewest parts', fontsize=9.5)
a.set_xlim(-320, 320); a.set_ylim(-215, 190); a.set_aspect('equal'); a.axis('off'); pass
car(b, W); chair(b)
for y in (-80, 100):
    beam(b, W, y, 20, C['pvc'], ec=C['pvc_e'], lab='PVC 20x2 + 2 carbon 8 bonded inside')
    b.add_patch(Rectangle((-W / 2 + 12, y - 4), W - 24, 8, fc=C['cf'], zorder=2))
for sx in (-1, 1):
    b.add_patch(Rectangle((sx * 45 - 20, -95), 40, 205, fc=C['pet'], ec='k', zorder=3))
    for y in (-80, 100): b.add_patch(Rectangle((sx * 150 - 15, y - 15), 30, 30, fc=C['pet'], ec='k', zorder=3))
    b.add_patch(Rectangle((sx * 45 - 9, 105), 18, 18, fc=C['pet'], ec='k', zorder=6))
    b.add_patch(Rectangle((sx * 120 - 30, -135), 60, 45, fc=C['pet'], ec='k', zorder=3))
b.annotate('REAR TIES (x2): printed foot, 2 x M5 + nut\nthrough the FLOOR (808 N each)', (45, 114), (90, 160), fontsize=7.5, arrowprops=dict(arrowstyle='->'), zorder=9)
b.annotate('TOE-STOP (printed, x2) screwed to the\nfootwell floor: 1.4 kN forward + 2.4 kN down', (120, -120), (40, -200), fontsize=7.5, arrowprops=dict(arrowstyle='->'), zorder=9)
b.set_title('PVC + CARBON with tie-down (3b): beams 3.37x, 0.36 kg,\nbut the FLOOR fixings are UNDETERMINED (floor stiffness, access, battery)', fontsize=9.5)
b.set_xlim(-320, 320); b.set_ylim(-215, 190); b.set_aspect('equal'); b.axis('off')
fig.legend(handles=KEY, loc='lower center', ncol=6, fontsize=8, frameon=False); fig.tight_layout(rect=(0, .05, 1, 1)); fig.savefig(OUT + 'r4c_2_runnerup_and_pvc_tiedown.png', dpi=110); plt.close(fig)
print('ok')
