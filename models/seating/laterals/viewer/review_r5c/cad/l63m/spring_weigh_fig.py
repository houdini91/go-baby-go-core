# l63m (release lane): build-pack sketch review/spring_weigh.png (test 0, spring sorting). A labelled SKETCH, not a photo: replace it with a photo
# of the first real weigh. Numbers from PRINT_GUIDE / BOM (l62s: k 0.0533-0.0589 N/mm, F = k (45.0 - 14.3)).
import sys, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyBboxPatch
INK = '#1f2328'; MUTED = '#6b7280'
fig, ax = plt.subplots(figsize=(9, 5.2), dpi=160); ax.set_xlim(0, 100); ax.set_ylim(0, 58); ax.axis('off')
ax.add_patch(FancyBboxPatch((10, 4), 46, 8, boxstyle='round,pad=0.6', fc='#e5e7eb', ec=INK))           # scale
ax.add_patch(Rectangle((38, 6), 14, 4, fc='#111827')); ax.text(45, 8, '176 g', color='#7dd3fc', ha='center', va='center', fontsize=10, family='monospace')
ax.add_patch(Rectangle((14, 12.6), 38, 2.2, fc='#cbd5e1', ec=INK))                                    # fixture base
ax.add_patch(Rectangle((19, 14.8), 4, 14.3 * 1.2, fc='#9ca3af', ec=INK))                               # stop sleeve
ax.annotate('', xy=(17, 14.8), xytext=(17, 14.8 + 14.3 * 1.2), arrowprops=dict(arrowstyle='<->', color=INK))
ax.text(16, 23, '14.3', ha='right', va='center', fontsize=10, color=INK)
y = np.linspace(14.8, 14.8 + 14.3 * 1.2, 400); x = 33 + 2.6 * np.sin(y * 2 * np.pi / 1.45)              # spring (squeezed)
ax.plot(x, y, color='#4b5563', lw=1.4)
ax.add_patch(Rectangle((15, 14.8 + 14.3 * 1.2), 32, 2.0, fc='#cbd5e1', ec=INK))                        # flat plate
ax.annotate('press the plate down\nuntil it stops on the sleeve', xy=(31, 34.2), xytext=(31, 46), ha='center', fontsize=9.5, color=INK,
            arrowprops=dict(arrowstyle='->', color=INK, lw=1.5))
ax.text(60, 46, 'Test 0: sort every spring before printing', fontsize=12, fontweight='bold', color=INK)
ax.text(60, 25, 'Spring: 304SS 0.30 x OD 5 x 45 (AliExpress,\nbought 100). Its rate is not published.\n\n'
        'Tare the scale with the fixture on it, then\nsqueeze each spring to the 14.3 mm sleeve.\n\n'
        'KEEP 167-184 g (1.64-1.81 N,\nk 0.0533-0.0589 N/mm, +-5 %).\nBag the keepers by 5 g; 3 per carrier\nfrom one bag. Reject the rest.',
        fontsize=9.5, color=INK, va='bottom')
ax.text(1, 0.5, 'SKETCH (not a photo): the printed rate tester = the coupon\'s spring fixture, stop sleeves L 16.2 (bolt) / L 14.3 (button).', fontsize=8, color=MUTED)
fig.tight_layout(); fig.savefig(sys.argv[1]); print(sys.argv[1])
