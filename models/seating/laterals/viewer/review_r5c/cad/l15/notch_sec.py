# lane 15: (t', z) sections of the left wing + catch (+ carrier) round the catch notch at several d' (S frame, seated pose).
# usage: <venv>/python l15/notch_sec.py <stl dir> <out.png>
import sys, os, numpy as np, trimesh, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'l9')); import sframe
def L(n):
    m = trimesh.load(os.path.join(sys.argv[1], n), force='mesh'); m.apply_scale(1000.); return trimesh.Trimesh(sframe.toS(m.vertices), m.faces, process=False)
parts = {'wing': (L('left_wing.stl'), 'k'), 'catch': (L('GBG-SP-CT-r5c catch.stl'), 'r'), 'carrier': (L('GBG-SP-AR-L-L-LO-r5c carrier.stl'), 'b')}
ds = [float(a) for a in (sys.argv[3].split(',') if len(sys.argv) > 3 else '5.6,6.5,8.5,11,13.5,15.5,16.4'.split(','))]
fig, ax = plt.subplots(1, len(ds), figsize=(4 * len(ds), 5))
for a, d in zip(ax, ds):
    for nm, (m, c) in parts.items():
        s = m.section(plane_origin=[d, 0, 0], plane_normal=[1, 0, 0])
        if s is None: continue
        for e in s.entities:
            p = s.vertices[e.points]; a.plot(p[:, 1], p[:, 2], c, lw=0.8)
    a.set_xlim(-3, 11); a.set_ylim(204, 214); a.set_aspect('equal'); a.grid(True, lw=0.3); a.set_title(f"d' {d}"); a.set_xlabel("t'")
plt.tight_layout(); plt.savefig(sys.argv[2], dpi=110)
