# l54: d'-t' sections at the web z through carrier + button (S frame), stl dirs given; shows the l53 notch + web front
import sys, os, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'l53', 'dropin')); from load import *
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
dirs = sys.argv[1:-1]; out = sys.argv[-1]
fig, ax = plt.subplots(len(dirs), 3, figsize=(18, 6 * len(dirs)), squeeze=False)
for r, d in enumerate(dirs):
    L = load(d)
    for c, z in enumerate([238.0, 244.0, 250.0]):
        a = ax[r][c]
        for k, col in [('car', 'b'), ('btn', 'r')]:
            s = L[k].section(plane_origin=[0, 0, z], plane_normal=[0, 0, 1])
            if s is None: continue
            for e in s.discrete: a.plot(e[:, 0], e[:, 1], col + '-', lw=0.8)
        a.set_xlim(8, 28); a.set_ylim(-20, -2); a.set_aspect('equal'); a.grid(True, lw=0.3); a.set_title(f"{os.path.basename(d)} z {z}: d' (x) vs t' (y)")
plt.tight_layout(); plt.savefig(out, dpi=60)
