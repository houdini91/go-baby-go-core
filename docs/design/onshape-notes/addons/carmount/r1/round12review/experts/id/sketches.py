import math, sys
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon as MP, FancyArrow, Circle
from shapely.geometry import Polygon, box
from shapely.ops import unary_union
OUT = sys.argv[1]
C_RUN = '#e08a2c'; C_KEEP = '#b35d12'; C_WIN = '#ffffff'; C_RED = '#c0392b'; C_OK = '#2e8b57'

def draw(ax, g, **kw):
    gs = [g] if g.geom_type == 'Polygon' else list(g.geoms)
    for p in gs:
        if p.is_empty: continue
        ax.add_patch(MP(list(p.exterior.coords), closed=True, **kw))
        for h in p.interiors:
            ax.add_patch(MP(list(h.coords), closed=True, fc='#f4f2ee', ec=kw.get('ec', 'k'), lw=kw.get('lw', 1)))

# ---------------- figure 1: rail profile
fig, axs = plt.subplots(1, 2, figsize=(12, 5.2))
def rail(ax, prof, title, bad):
    body = box(-15, -12, 15, 0)
    r = Polygon(prof)
    draw(ax, unary_union([body, r]), fc=C_RUN, ec='k', lw=1.2)
    # chair channel lips (purple) 0.4 clear
    ch = box(-15, 0.0, 15, 10).difference(r.buffer(0.4, join_style=2)).difference(box(-16, -1, 16, 0.4))
    draw(ax, ch, fc='#9b59b6', alpha=0.35, ec='#6c3483', lw=0.8)
    ax.text(12.5, 11, 'chair (teeth = purple lips)', fontsize=8, color='#6c3483', ha='center')
    ax.set_title(title, fontsize=11, loc='left')
    ax.set_xlim(-34, 22); ax.set_ylim(-15, 15); ax.set_aspect('equal'); ax.axis('off')
    # build direction (side print: inboard face on the bed = x min)
    ax.annotate('', xy=(-21, 10), xytext=(-21, -10)); 
    ax.add_patch(FancyArrow(-15, -12.6, 9, 0, width=0.4, color='0.3'))
    ax.text(-15, -14.2, 'print build direction (runner printed on its inboard face)', fontsize=8, color='0.3')
    for (p0, p1, txt) in bad:
        col = C_RED if 'needs' in txt else C_OK
        ax.plot([p0[0], p1[0]], [p0[1], p1[1]], color=col, lw=4, solid_capstyle='round')
        ax.text(-16, -4, txt, fontsize=8.5, color=col, ha='right')
rail(axs[0], [(-6, 0), (6, 0), (9, 6), (-9, 6)], 'TODAY: dovetail 12 / 18 / 6, flanks 63° from flat',
     [((-6, 0), (-9, 6), 'lower flank faces the bed at 27°:\nneeds support, sags on the slide face')])
axs[0].text(0, 13, 'lip spread force = 2 × the uplift', ha='center', fontsize=9, color=C_RED)
rail(axs[1], [(-6, 0), (6, 0), (9, 3), (9, 6), (-9, 6), (-9, 3)], 'PROPOSED: same 12 / 18 / 6 envelope, 45° lip + 3 mm straight top',
     [((-6, 0), (-9, 3), '45°: prints clean\nwith no support')])
axs[1].text(-6, 13, 'lip spread force = 1 × the uplift  (variant: 45° all the way, 24 top = bigger lips)', ha='center', fontsize=8.5, color=C_OK)
fig.suptitle('Idea 1: keep the round-8 print orientation (on the side) by making the rail flank 45°  (section across the runner, chair channel in purple)', fontsize=11)
fig.text(0.01, 0.01, 'Concept sketch, numbers from round 11 d11.py. Kill check: chair lip hold-down (850 N, 60 °C) ≥ 2× with the 45° lip; a printed 50 mm coupon slides at 0.4 clearance.', fontsize=8, color='0.35')
fig.tight_layout(rect=(0, 0.03, 1, 0.95)); fig.savefig(f'{OUT}/id1_rail_profile.png', dpi=130); plt.close(fig)

# ---------------- figure 2: relief windows per tilt runner (chair frame: top of runner horizontal)
YN, YT = -86.0, 118.0
def runner(th):
    t = math.tan(math.radians(th))
    bot = lambda y: -16 - (YT - y) * t
    pts = [(YN, 0), (YT, 0), (YT, bot(YT))] + [(YN, bot(YN))]
    return Polygon(pts).buffer(-5, join_style=1).buffer(5, join_style=1), bot
fig, axs = plt.subplots(3, 1, figsize=(12, 11))
for ax, th in zip(axs, (0, 15, 30)):
    R, bot = runner(th)
    keep = []
    keep.append(box(YN - 5, -20, YT + 5, 10))                                    # rail + nut band
    keep.append(Polygon([(YN - 5, bot(YN - 5) + 10), (YT + 5, bot(YT + 5) + 10), (YT + 5, bot(YT + 5) - 5), (YN - 5, bot(YN - 5) - 5)]))  # bottom flange 10
    for y in (16, 96): keep.append(box(y - 15, -300, y + 15, 10))               # spool wells + boss
    keep.append(box(YN - 5, -300, YN + 12, 10))                                  # nose
    keep.append(box(81, -300, YT + 5, 10))
    keep.append(box(44 - 7, -300, 44 + 7, 10))                                   # rear tack bore column
    K = unary_union(keep)
    W = R.difference(K).buffer(-6, join_style=1).buffer(6, join_style=1)
    W = unary_union([g for g in ([W] if W.geom_type == 'Polygon' else list(W.geoms)) if g.area > 150 and (g.bounds[3] - g.bounds[1]) > 11])
    draw(ax, R, fc=C_RUN, ec='k', lw=1.2)
    if not W.is_empty: draw(ax, W, fc='#f4f2ee', ec=C_KEEP, lw=1.5)
    # hardware
    for y in (-58.4, -33.4, -8.4):
        ax.add_patch(MP([(y - 3.3, 6), (y + 3.3, 6), (y + 3.3, -14), (y - 3.3, -14)], fc='0.35', ec='none'))
        ax.add_patch(MP([(y - 5.2, -7.5), (y + 5.2, -7.5), (y + 5.2, -12.7), (y - 5.2, -12.7)], fc='0.15', ec='none'))
    for y in (16, 96):
        ax.add_patch(MP([(y - 10.5, 1), (y + 10.5, 1), (y + 10.5, bot(y) + 10), (y - 10.5, bot(y) + 10)], fc='#d9d9d9', ec='0.4', lw=0.6))
        ax.add_patch(MP([(y - 3.3, bot(y) + 10), (y + 3.3, bot(y) + 10), (y + 3.3, bot(y)), (y - 3.3, bot(y))], fc='0.35', ec='none'))
    ax.add_patch(MP([(44 - 2.25, 6), (44 + 2.25, 6), (44 + 2.25, bot(44)), (44 - 2.25, bot(44))], fc='#3a7bd5', ec='none'))
    # rail heads
    for a, b in ((-47, 4), (28, 84)): ax.add_patch(MP([(a, 0), (b, 0), (b, 6), (a, 6)], fc=C_KEEP, ec='k', lw=0.8))
    ax.axhline(-20, color='0.5', lw=0.6, ls=':')
    ax.set_xlim(-100, 128); ax.set_ylim(min(bot(YN), -30) - 8, 14); ax.set_aspect('equal'); ax.axis('off')
    d44 = -bot(44) + 6
    ax.set_title(f'{th}° runner (side, front left). Rear tack bore (blue) at y 44: {d44:.0f} mm' +
                 ('  -> a 4×35 tack does not reach the seat' if d44 > 30 else ''), fontsize=10, loc='left',
                 color=(C_RED if d44 > 30 else 'k'))
axs[0].text(-60, -24, '0°: only 16 tall -> no side windows; bring back the 1 mm ARCHED BELLY (two lands, rocks less on a bumpy seat)', fontsize=9, color=C_KEEP)
axs[1].text(20, -60, 'W1: long window under the lock-nut band, nose to front spool', fontsize=9, color=C_KEEP)
axs[2].text(52, -70, 'W2: rear window between tack bore\nand rear spool (30° only)', fontsize=9, color=C_KEEP)
axs[2].text(5, -110, 'keep solid: rail + nut band to z -20 (dotted), 10 mm bottom flange, spool wells (grey, teardrop wells), tack bore, 12 mm nose', fontsize=8.5, color='0.3')
fig.suptitle('Idea 2: where the relief windows go (tilt runners, printed on the side so any window shape prints)', fontsize=12)
fig.text(0.01, 0.005, 'Concept sketch: straight seat plane, nose cut at y -86 (real nose is cut to the chair front). Windows = free area minus R6, ≥ 11 tall. Kill check: hard-stop bending (1.4 kN, 60 °C) of the windowed runner ≥ 2×.', fontsize=8, color='0.35')
fig.tight_layout(rect=(0, 0.02, 1, 0.96)); fig.savefig(f'{OUT}/id2_windows.png', dpi=120); plt.close(fig)
print('ok')
