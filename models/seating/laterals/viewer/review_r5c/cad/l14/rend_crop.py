# lane 14: shaded matplotlib render of an STL cropped to an S-frame box, with marker points. usage: stl out.png d0,d1,t0,t1,z0,z1 elev,azim [d,t,z;...]
import sys, os, numpy as np, trimesh, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'l9')); import sframe
m = trimesh.load(sys.argv[1], force='mesh'); m.apply_scale(1000.0)
V = sframe.toS(m.vertices); b = [float(x) for x in sys.argv[3].split(',')]
T = V[m.faces]; c = T.mean(1)
k = (c[:,0]>b[0])&(c[:,0]<b[1])&(c[:,1]>b[2])&(c[:,1]<b[3])&(c[:,2]>b[4])&(c[:,2]<b[5]); T = T[k]
n = np.cross(T[:,1]-T[:,0], T[:,2]-T[:,0]); n /= np.linalg.norm(n, axis=1)[:,None] + 1e-12
fig = plt.figure(figsize=(14, 7))
views = [tuple(float(x) for x in v.split(',')) for v in sys.argv[4].split(';')]
for i, (el, az) in enumerate(views):
    ax = fig.add_subplot(1, len(views), i+1, projection='3d')
    e = np.radians(el); a = np.radians(az); L = np.array([np.cos(e)*np.cos(a), np.cos(e)*np.sin(a), np.sin(e)])
    sh = 0.35 + 0.65 * np.abs(n @ L)
    pc = Poly3DCollection(T, facecolors=np.c_[sh*0.7, sh*0.76, sh*0.84], edgecolors=(0,0,0,0.08), linewidths=0.2); ax.add_collection3d(pc)
    if len(sys.argv) > 5:
        for p in sys.argv[5].split(';'):
            q = [float(x) for x in p.split(',')]; ax.scatter([q[0]],[q[1]],[q[2]], c='r', s=40, depthshade=False)
    ax.set_xlim(b[0],b[1]); ax.set_ylim(b[2],b[3]); ax.set_zlim(b[4],b[5]); ax.set_box_aspect((b[1]-b[0], b[3]-b[2], b[5]-b[4]))
    ax.view_init(el, az); ax.set_xlabel("d'"); ax.set_ylabel("t'"); ax.set_zlabel('z'); ax.set_title(f'el {el} az {az}')
plt.tight_layout(); plt.savefig(sys.argv[2], dpi=90)
