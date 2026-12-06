# lane 13: carbon-pin skin. For every carbon pin STL (Ø2) the pin axis is taken from the mesh (PCA); points on a cylinder of
# radius TPIN_R + 1.2 (bore 1.15 + skin 1.2 = 2.35) round that axis, over the pin length, must all lie inside the carrier it
# belongs to (the carrier whose AR code is in the pin's name, else the nearest carrier). Reports per pin: the min signed
# distance of those points into the carrier (skin = 1.2 + that, where < 0 the skin is thinner) and the void share.
# usage: <l10venv>/bin/python l13/carbon_skin.py <stl dir>
import sys, os, glob, re, numpy as np, trimesh
D = sys.argv[1]; R0, SKIN = 1.15, float(os.environ.get('SKIN', '1.2'))   # SKIN env = negative control (a radius the pins cannot meet)
def load(p): m = trimesh.load(p, force='mesh'); m.apply_scale(1000.0); return m
cars = {os.path.basename(p): load(p) for p in glob.glob(os.path.join(D, '*carrier*.stl'))}
pins = sorted(glob.glob(os.path.join(D, '*carbon pin*.stl')))
print(f"{len(pins)} pins, carriers: {sorted(cars)}")
worst = 9.0
for p in pins:
    m = load(p); v = m.vertices; c = v.mean(0); u = np.linalg.svd(v - c)[2][0]
    s = (v - c) @ u; a, b = s.min(), s.max()
    n = os.path.basename(p); code = re.search(r'AR-[LR]-[SL]-(LO|HI)', n)
    if code: cn = [k for k in cars if code.group(0) in k][0]
    else: cn = min(cars, key=lambda k: np.linalg.norm(cars[k].bounds.mean(0) - c))
    car = cars[cn]
    e1 = np.cross(u, [0, 0, 1.0]); e1 /= np.linalg.norm(e1); e2 = np.cross(u, e1)
    th = np.linspace(0, 2 * np.pi, 48, endpoint=False); ts = np.linspace(a + 0.3, b - 0.3, 60)
    P = np.array([c + t * u + (R0 + SKIN) * (np.cos(q) * e1 + np.sin(q) * e2) for t in ts for q in th])
    sd = trimesh.proximity.signed_distance(car, P)          # + inside
    k = int(np.argmin(sd)); w = P[k]
    worst = min(worst, SKIN + sd.min())
    print(f"{n[:60]:60s} in {cn[:30]:30s}: length {b - a:.1f}, skin min {SKIN + sd.min():.2f} (at x {w[0]:.1f} y {w[1]:.1f} z {w[2]:.1f}), outside {np.mean(sd < 0) * 100:.1f} %")
print(f"WORST skin {worst:.2f} ({'PASS' if worst >= SKIN - 1e-3 else 'FAIL'} >= {SKIN})")
