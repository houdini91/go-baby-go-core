import sys, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
sys.path.insert(0, '../l9'); from sframe import loadS
car = loadS('GBG-SP-AR-L-L-LO-r5c carrier.stl'); sh = loadS('GBG-SP-RD-r5c release shaft.stl')
ts = [float(a) for a in sys.argv[2:]]; fig, axs = plt.subplots(1, len(ts), figsize=(5 * len(ts), 5))
for ax, t in zip(np.atleast_1d(axs), ts):
    for m, c in ((car, 'k'), (sh, 'b')):
        s = m.section(plane_origin=[0, t, 0], plane_normal=[0, 1, 0])
        if s is None: continue
        for e in s.discrete: ax.plot(e[:, 0], e[:, 2], c, lw=0.7)
    ax.add_patch(plt.Circle((6.7, 237.5), 2.7, fill=False, color='r', ls='--'))
    ax.set_xlim(-8, 22); ax.set_ylim(225, 255); ax.set_aspect('equal'); ax.set_title(f"t' {t}"); ax.grid(alpha=.3); ax.set_xlabel("d'")
plt.savefig(sys.argv[1], dpi=90, bbox_inches='tight')
