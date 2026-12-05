import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle as R
fig, axs = plt.subplots(1, 2, figsize=(11, 4.6))
def draw(ax, title, snug):
    ax.set_title(title, fontsize=10)
    ax.add_patch(R((-20, 0.4), 40, 19.6, fc='#e8e4dc', ec='k'))           # chair pan (z 0.4..20 here: channel roof at 6.4 above runner)
    ax.add_patch(R((-9.4, 0.4), 18.8, 6.0, fc='white', ec='none'))        # channel
    ax.add_patch(R((-9, 0), 18, 6, fc='#f0a040', ec='k'))                  # rail head (on runner)
    ax.add_patch(R((-15, -16), 30, 16, fc='#f0a040', ec='k'))              # runner
    cbw = 20.4 if snug else 21; cbd = 6.6 if snug else 5.0
    ax.add_patch(R((-cbw/2, 20 - cbd), cbw, cbd, fc='white', ec='k'))     # counterbore
    nw = 1 if snug else 0
    for i in range(2 if snug else 1):
        ax.add_patch(R((-10, 20 - cbd + i*1.6), 20, 1.6, fc='#999', ec='k'))  # washers
    ax.add_patch(R((-5.25, 20 - cbd + (3.2 if snug else 1.6)), 10.5, 3.3, fc='#666', ec='k'))  # head
    ax.add_patch(R((-3, -12.8), 6, 32.8 - cbd, fc='#555', ec='k'))         # shank
    sw = 10.2 if snug else 20.6
    ax.add_patch(R((-10.3, -7.6), 20.6, 1.6, fc='#999', ec='k'))           # washer under roof
    ax.add_patch(R((-sw/2, -12.8), sw, 5.2, fc='white', ec='k'))            # nut pocket
    ax.add_patch(R((-5, -12.8), 10, 5.2, fc='#777', ec='k'))                # nut
    if snug:
        for y, t in ((20 - cbd + 1.6, 'washers bear on a snug\nØ20.4 counterbore wall'), (-10.2, 'nut flats bear on a\n10.2 pocket (y)')):
            ax.annotate(t, (10, y), (14, y + 6 if y > 0 else y - 6), fontsize=8, arrowprops=dict(arrowstyle='->'))
    ax.annotate('1.4 kN / 4 = 350 N per bolt  →', (-19, 23), fontsize=8)
    ax.set_xlim(-22, 34); ax.set_ylim(-20, 27); ax.set_aspect('equal'); ax.axis('off')
    ax.text(-21, -19, ('ESTIMATE bearing: chair 1.23×, runner 1.71× / open rail 0.86×' if not snug else
                       'ESTIMATE bearing: chair 2.52×, runner 2.95× / open rail 2.09×'), fontsize=8)
draw(axs[0], 'Round 11 lock bolt (section along the rail)', False)
draw(axs[1], 'Idea 1: same hardware (+1 washer), snug pockets', True)
plt.suptitle('Mech review: make the washers and the nut carry the hard-stop shear (sketch, not to scale in x)', fontsize=10)
plt.tight_layout(); plt.savefig('../idea1_lock_section.png', dpi=110)
