import sys, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
sys.path.insert(0, 'l9'); import sframe
c = sframe.loadS('GBG-SP-AR-L-L-LO-r5c carrier.stl'); w = sframe.loadS('left_wing.stl')
b = sframe.loadS('GBG-SP-BT-r5c button.stl')
fig, axs = plt.subplots(1, 3, figsize=(21, 8))
for ax, z in zip(axs, (244.0, 262.0, 280.0)):
    for m, col in ((c, 'b'), (w, 'k'), (b, 'r')):
        s = m.section([0, 0, 1], [0, 0, z])
        if s is None: continue
        for e in s.discrete: ax.plot(e[:, 1], e[:, 0], col, lw=0.7)
    ax.set_xlim(-45, 15); ax.set_ylim(-12, 36); ax.set_aspect('equal'); ax.grid(True, lw=0.3); ax.set_title(f'z {z}: x = t\', y = d\' (blue carrier, black wing, red button)')
plt.tight_layout(); plt.savefig('l22/sec_carrier_8cb5.png', dpi=80)
