import sys, numpy as np, trimesh
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
sys.path.insert(0, '/home/mikey/.claude/skills/gobabygo-onshape-cad/scripts/checks'); import sframe
def L(d):
    m = trimesh.load(d + '/left_wing.stl', force='mesh'); m.apply_scale(1000.); return trimesh.Trimesh(sframe.toS(m.vertices), m.faces, process=False)
z = float(sys.argv[1]); fig, ax = plt.subplots(1, 2, figsize=(14, 7))
for d, c in zip(sys.argv[2:4], ['r', 'b']):
    w = L(d); s = w.section(plane_origin=[0,0,z], plane_normal=[0,0,1])
    for e in s.discrete:
        for a, lim in zip(ax, [(-30, 40, -40, 30), (-4, 6, -17, -7)]):
            a.plot(e[:,1], e[:,0], c, lw=0.8)
for a, lim in zip(ax, [(-30, 40, -40, 30), (-4, 6, -17, -7)]):
    a.set_xlim(lim[2], lim[3]); a.set_ylim(lim[0], lim[1]); a.set_aspect('equal'); a.grid(); a.set_xlabel("t'"); a.set_ylabel("d'")
ax[0].set_title(f'z {z}: red l51, blue 37d'); fig.savefig(sys.argv[4], dpi=90)
