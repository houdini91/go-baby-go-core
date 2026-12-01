import sys, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
sys.path.insert(0, '../l9'); from sframe import loadS
P = {'car': ('GBG-SP-AR-L-L-LO-r5c carrier.stl', 'k'), 'sh': ('GBG-SP-RD-r5c release shaft.stl', 'b'), 'arm': ('GBG-SP-RA-r5c release arm.stl', 'g'),
     'btn': ('GBG-SP-BT-r5c button.stl', 'm'), 'cat': ('GBG-SP-CT-r5c catch.stl', 'c'), 'spr': ('GBG-SP-SP-r5c spring OD 6 x 0.6 x 16 (return 1, reference, bought).stl', 'y')}
M = {k: (loadS(f), c) for k, (f, c) in P.items()}
ts = [float(a) for a in sys.argv[2:]]; fig, axs = plt.subplots(1, len(ts), figsize=(4.5 * len(ts), 5))
for ax, t in zip(np.atleast_1d(axs), ts):
    for m, c in M.values():
        s = m.section(plane_origin=[0, t, 0], plane_normal=[0, 1, 0])
        if s is None: continue
        for e in s.discrete: ax.plot(e[:, 0], e[:, 2], c, lw=0.7)
    ax.set_xlim(-2, 20); ax.set_ylim(228, 252); ax.set_aspect('equal'); ax.set_title(f"t' {t}"); ax.grid(alpha=.3)
plt.savefig(sys.argv[1], dpi=80, bbox_inches='tight')
