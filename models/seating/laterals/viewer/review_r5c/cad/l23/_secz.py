# lane 23: carrier / wing / button / static pins+nuts sections at several z (S frame: x = t', y = d') on the 8cb5 export.
import sys, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
sys.path.insert(0, 'l9'); import sframe
P = {'carrier': ('GBG-SP-AR-L-L-LO-r5c carrier.stl', 'b'), 'wing': ('left_wing.stl', 'k'), 'button': ('GBG-SP-BT-r5c button.stl', 'r'),
     'pin222': ('GBG-SP-HW-M5x20K static pin M5x20 DIN 7991 z 222 (reference, stock).stl', 'g'), 'pin266': ('GBG-SP-HW-M5x20K static pin M5x20 DIN 7991 z 266 (reference, stock).stl', 'g'),
     'nut222': ('GBG-SP-HW-M5N nut M5 z 222 (reference, stock).stl', 'm'), 'nut266': ('GBG-SP-HW-M5N nut M5 z 266 (reference, stock).stl', 'm')}
M = {k: (sframe.loadS(v[0]), v[1]) for k, v in P.items()}
Z = [float(z) for z in sys.argv[1].split(',')] if len(sys.argv) > 1 else [222, 229, 232, 238, 244, 250, 256, 259, 266, 275]
fig, axs = plt.subplots(2, (len(Z) + 1) // 2, figsize=(7 * ((len(Z) + 1) // 2), 13)); axs = axs.ravel()
for ax, z in zip(axs, Z):
    for k, (m, col) in M.items():
        s = m.section([0, 0, 1], [0, 0, z])
        if s is None: continue
        for e in s.discrete: ax.plot(e[:, 1], e[:, 0], col, lw=0.7)
    ax.set_xlim(-48, 14); ax.set_ylim(-10, 34); ax.set_aspect('equal'); ax.grid(True, lw=0.3); ax.set_title(f'z {z}')
plt.tight_layout(); plt.savefig(sys.argv[2] if len(sys.argv) > 2 else 'l23/secz_8cb5.png', dpi=60)
