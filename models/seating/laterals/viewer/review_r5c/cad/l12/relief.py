# Lane 12, step 3: design the plug RELIEF cuts for the carrier x wing pieces locally (S frame, left side). Each cut = a box in
# S (d', t', z) intersected with the half-space n.p > c, c = min over the wing's surface points inside the box of n.p - CLR.
# Prints c per cut, the plug volume each removes, and the carrier x wing overlap left (L and R). Writes l12/relief.json.
# usage: <l10venv>/bin/python l12/relief.py [stl dir]
import sys, os, json, numpy as np, manifold3d as mf, trimesh
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'l9'))
import sframe
if len(sys.argv) > 1: sframe.STL = sys.argv[1]
from sframe import loadS
CLR = 0.35
def to_mf(m): return mf.Manifold(mf.Mesh(np.asarray(m.vertices, np.float32), np.asarray(m.faces, np.uint32)))
def unit(v): v = np.array(v, float); return v / np.linalg.norm(v)
# only the wing faces that face the cut (outward normal . -n > 0.6) set c. name, box [d0, d1, t0, t1, z0, z1], normal (into the wing)
G = 0.8   # box = the overlap piece's bbox (b897958d, both sides) grown by G
def bx(d0, d1, t0, t1, z0, z1): return [d0 - G, d1 + G, t0 - G, t1 + G, z0 - G, z1 + G]
CUTS = [('floor +d', bx(16.71, 18.69, 1.16, 8.50, 212.3, 215.1), unit([0.85, 0, -0.53])),
        ('floor -d', bx(3.47, 4.87, 4.67, 8.12, 213.1, 215.8), unit([-0.85, 0, -0.53])),
        ('roof -d', bx(3.44, 5.36, -0.25, 8.68, 293.5, 297.5), unit([-0.74, 0, 0.67])),
        ('roof +d', bx(17.25, 18.27, 4.25, 8.47, 294.9, 296.9), unit([0.74, 0, 0.67])),
        ('block rear -d', bx(7.43, 8.17, 9.24, 9.99, 280.3, 287.7), unit([-0.707, 0.707, 0])),
        ('block rear +d', bx(14.21, 14.63, 9.54, 10.01, 281.0, 287.4), unit([0.707, 0.707, 0])),
        ('tooth slot -d', bx(3.03, 3.40, 0.59, 4.00, 277.4, 288.4), unit([-1, 0, 0])),
        ('boss groove -d', bx(2.96, 3.45, -0.04, 2.56, 252.1, 258.1), unit([-1, 0, 0]))]
wL = loadS('left_wing.stl'); cL = loadS('GBG-SP-AR-L-L-LO-r5c carrier.stl')
def loadM(n):
    m = loadS(n, True)
    if m.volume < 0: m.invert()
    return m
wR = loadM('right_wing.stl'); cR = loadM('GBG-SP-AR-R-L-LO-r5c carrier.stl')
PS = [trimesh.sample.sample_surface_even(w, 600000) for w in (wL, wR)]
pts = np.vstack([p for p, f in PS]); nrm = np.vstack([w.face_normals[f] for (p, f), w in zip(PS, (wL, wR))])   # wing outward normals (into the cavity)
BIG = 2000.0
def halfbox(box, n, c):
    B = mf.Manifold.cube((box[1] - box[0], box[3] - box[2], box[5] - box[4])).translate((box[0], box[2], box[4]))
    # half-space n.p > c as a big cube rotated: build in a frame whose z = n
    z = n; x = unit(np.cross([0, 0, 1] if abs(z[2]) < 0.9 else [1, 0, 0], z)); y = np.cross(z, x)
    M = np.c_[x, y, z, z * c]
    Hs = mf.Manifold.cube((2 * BIG, 2 * BIG, BIG)).translate((-BIG, -BIG, 0)).transform(M)
    return B ^ Hs
out = []; tools = None
for name, box, n in CUTS:
    b = np.array(box); m = np.all((pts >= b[[0, 2, 4]]) & (pts <= b[[1, 3, 5]]), axis=1) & (nrm @ (-n) > 0.6)   # only wing faces that face the cut
    # fit the facing wing faces' plane (PCA; keep the normal on the side of the hint n), then c = min - CLR
    P = pts[m]; u = np.linalg.svd(P - P.mean(0))[2][2]; n = u if u @ n > 0 else -u
    c = float(np.min(P @ n)) - CLR
    T = halfbox(box, n, c)
    rem = (to_mf(cL) ^ T).volume()
    print(f"{name:15s} n {np.round(n, 3)} wing pts {m.sum():6d}  c {c:8.3f}  removes {rem:6.2f} mm3 of the left carrier")
    out.append(dict(name=name, box=box, n=[round(x, 4) for x in n], c=round(c, 3)))
    tools = T if tools is None else tools + T
for lab, c, w in (('L', cL, wL), ('R', cR, wR)):
    print(lab, 'carrier volume %.2f, after the reliefs %.2f' % (to_mf(c).volume(), (to_mf(c) - tools).volume()))
    I = (to_mf(c) - tools) ^ to_mf(w); print(lab, 'carrier x wing after the reliefs %.3f mm3' % I.volume(), [round(p.volume(), 3) for p in sorted(I.decompose(), key=lambda m: -m.volume())[:6]])
json.dump(out, open(os.path.join(H, 'relief.json'), 'w'), indent=1)
