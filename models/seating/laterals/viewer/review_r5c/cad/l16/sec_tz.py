# lane 16: (t', z) section of the left wing + carrier + catch at one d' (S frame), seated and at given rotate-back poses.
# usage: <venv>/python l16/sec_tz.py <stl dir> <out.png> <d'> <tmin,tmax,zmin,zmax> [phi1,phi2,...]
import sys, os, math, numpy as np, trimesh, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'l9')); import sframe
def L(n):
    m = trimesh.load(os.path.join(sys.argv[1], n), force='mesh'); m.apply_scale(1000.); return trimesh.Trimesh(sframe.toS(m.vertices), m.faces, process=False)
PIV = (-15.27, 304.0)
def T(phi, sh=0.0):
    c_, s_ = math.cos(math.radians(phi)), math.sin(math.radians(phi))
    return np.array([[1, 0, 0, 0], [0, c_, -s_, PIV[0] - PIV[0] * c_ + PIV[1] * s_ - sh * c_], [0, s_, c_, PIV[1] - PIV[0] * s_ - PIV[1] * c_ - sh * s_], [0, 0, 0, 1]], float)
d = float(sys.argv[3]); box = [float(v) for v in sys.argv[4].split(',')]; phis = [float(v) for v in sys.argv[5].split(',')] if len(sys.argv) > 5 else []
w = L('left_wing.stl'); c = L('GBG-SP-AR-L-L-LO-r5c carrier.stl'); ct = L('GBG-SP-CT-r5c catch.stl')
fig, a = plt.subplots(figsize=(10, 10))
def draw(m, col, M=None, lw=0.8):
    mm = m.copy();
    if M is not None: mm.apply_transform(M)
    s = mm.section(plane_origin=[d, 0, 0], plane_normal=[1, 0, 0])
    if s is None: return
    for e in s.entities:
        p = s.vertices[e.points]; a.plot(p[:, 1], p[:, 2], col, lw=lw)
draw(w, 'k', lw=1.2); draw(c, 'b'); draw(ct, 'r')
for i, ph in enumerate(phis):
    draw(c, 'C%d' % (i + 2), T(ph), lw=0.5); draw(ct, 'C%d' % (i + 2), T(ph), lw=0.5)
a.set_xlim(box[0], box[1]); a.set_ylim(box[2], box[3]); a.set_aspect('equal'); a.grid(True, lw=0.3); a.set_title(f"d' {d}  phis {phis}"); a.set_xlabel("t'")
plt.tight_layout(); plt.savefig(sys.argv[2], dpi=90)
