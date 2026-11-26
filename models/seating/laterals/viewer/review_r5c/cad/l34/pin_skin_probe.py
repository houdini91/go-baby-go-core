# lane 34: per-station carbon-pin skin along the pin axis, into the carrier AND into the depth piece (does the pin run on into a
# depth-piece bore?). usage: <l10venv>/bin/python l34/pin_skin_probe.py <stl dir> [SKIN]
import sys, os, glob, re, numpy as np, trimesh
D = sys.argv[1]; R0 = 1.15; SKIN = float(sys.argv[2]) if len(sys.argv) > 2 else 1.2
def load(p): m = trimesh.load(p, force='mesh'); m.apply_scale(1000.0); return m
cars = {os.path.basename(p): load(p) for p in glob.glob(os.path.join(D, '*carrier*.stl'))}
dps = {os.path.basename(p): load(p) for p in glob.glob(os.path.join(D, '*depth piece*.stl'))}
for p in sorted(glob.glob(os.path.join(D, '*carbon pin*.stl'))):
    m = load(p); v = m.vertices; c = v.mean(0); u = np.linalg.svd(v - c)[2][0]
    if u[0] < 0: u = -u
    s = (v - c) @ u; a, b = s.min(), s.max()
    car = min(cars.values(), key=lambda k: np.linalg.norm(k.bounds.mean(0) - c)); dp = min(dps.values(), key=lambda k: np.linalg.norm(k.bounds.mean(0) - c))
    e1 = np.cross(u, [0, 0, 1.0]); e1 /= np.linalg.norm(e1); e2 = np.cross(u, e1); th = np.linspace(0, 2 * np.pi, 48, endpoint=False)
    print(f"{os.path.basename(p)}  axis x {c[0] + a * u[0]:.1f}..{c[0] + b * u[0]:.1f} y {c[1]:.1f} z {c[2]:.1f}")
    for t in np.linspace(a + 0.3, b - 0.3, 23):
        P = np.array([c + t * u + (R0 + SKIN) * (np.cos(q) * e1 + np.sin(q) * e2) for q in th])
        sc = trimesh.proximity.signed_distance(car, P); sd = trimesh.proximity.signed_distance(dp, P)
        both = np.maximum(sc, sd)
        x = (c + t * u)[0]
        print(f"   x {x:6.1f}: carrier skin {SKIN + sc.min():5.2f}  depth-piece skin {SKIN + sd.min():5.2f}  either {SKIN + both.min():5.2f} {'OUT' if both.min() < 0 else ''}")
