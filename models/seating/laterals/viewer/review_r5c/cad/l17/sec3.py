# lane 17: (t', z) sections of the left wing + left arm rest + carrier (+ catch) at several d', seated and posed. S frame.
# usage: <venv>/python l17/sec3.py <stl dir> <out.png> <d1,d2,...> <tmin,tmax,zmin,zmax> [phi,...] [--car <carrier stl>]
import sys, os, math, numpy as np, trimesh, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'l9')); import sframe
A = [a for a in sys.argv[1:] if not a.startswith('--')]
car = sys.argv[sys.argv.index('--car') + 1] if '--car' in sys.argv else 'GBG-SP-AR-L-L-LO-r5c carrier.stl'
if '--car' in sys.argv: A.remove(car)
def L(n):
    m = trimesh.load(os.path.join(A[0], n) if not os.path.isabs(n) else n, force='mesh'); m.apply_scale(1000.); return trimesh.Trimesh(sframe.toS(m.vertices), m.faces, process=False)
PIV = (-15.27, 304.0)
def T(phi, sh=0.0):
    c_, s_ = math.cos(math.radians(phi)), math.sin(math.radians(phi))
    return np.array([[1, 0, 0, 0], [0, c_, -s_, PIV[0] - PIV[0] * c_ + PIV[1] * s_ - sh * c_], [0, s_, c_, PIV[1] - PIV[0] * s_ - PIV[1] * c_ - sh * s_], [0, 0, 0, 1]], float)
ds = [float(v) for v in A[2].split(',')]; box = [float(v) for v in A[3].split(',')]; phis = [float(v) for v in A[4].split(',')] if len(A) > 4 else []
w = L('left_wing.stl'); ar = L('left_arm_rest.stl'); c = L(car)
fig, axs = plt.subplots(1, len(ds), figsize=(6 * len(ds), 8), squeeze=False)
for a, d in zip(axs[0], ds):
    def draw(m, col, M=None, lw=0.8):
        mm = m.copy()
        if M is not None: mm.apply_transform(M)
        s = mm.section(plane_origin=[d, 0, 0], plane_normal=[1, 0, 0])
        if s is None: return
        for e in s.entities:
            p = s.vertices[e.points]; a.plot(p[:, 1], p[:, 2], col, lw=lw)
    draw(w, 'k', lw=1.2); draw(ar, 'brown', lw=1.2); draw(c, 'b')
    for i, ph in enumerate(phis): draw(c, 'C%d' % (i + 2), T(ph), lw=0.5)
    a.set_xlim(box[0], box[1]); a.set_ylim(box[2], box[3]); a.set_aspect('equal'); a.grid(True, lw=0.3); a.set_title(f"d' {d} phis {phis}"); a.set_xlabel("t'")
plt.tight_layout(); plt.savefig(A[1], dpi=70)
