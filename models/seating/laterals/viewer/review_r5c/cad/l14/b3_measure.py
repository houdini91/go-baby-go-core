# lane 14 B3: as-built dimensions for the strength model, measured on the exported STLs (S frame, left side).
# usage: <venv>/python l14/b3_measure.py <stl dir>
import sys, os, numpy as np, trimesh, json
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'l9')); import sframe
D = sys.argv[1]
def loadS(n):
    m = trimesh.load(os.path.join(D, n), force='mesh'); m.apply_scale(1000.0)
    return trimesh.Trimesh(sframe.toS(m.vertices), m.faces, process=False)
car = loadS('GBG-SP-AR-L-L-LO-r5c carrier.stl'); wing = loadS('left_wing.stl'); ct = loadS('GBG-SP-CT-r5c catch.stl')
out = {}
# 1 plug section at the throat t' = T_FRONT + 7 = -7.27 (the xi model's plug check section), only the plug (d' -2..23)
for t in (-10.0, -7.27, -3.0, 0.0, 4.0):
    sec = car.section(plane_origin=[0, t, 0], plane_normal=[0, 1, 0])
    segs = [np.c_[L[:, 0], L[:, 2]] for L in sec.discrete]                 # closed loops in (d', z)
    E = np.vstack([np.stack([L[:-1], L[1:]], 1) for L in segs])           # edges
    h = 0.1; xs = np.arange(-2, 23, h) + h / 2; zs = np.arange(200, 312, h) + h / 2
    M = np.zeros((len(zs), len(xs)), bool)
    for i, z in enumerate(zs):                                            # even-odd fill per row
        a_, b_ = E[:, 0], E[:, 1]; m = (a_[:, 1] - z) * (b_[:, 1] - z) < 0
        if not m.any(): continue
        x = a_[m, 0] + (z - a_[m, 1]) * (b_[m, 0] - a_[m, 0]) / (b_[m, 1] - a_[m, 1])
        M[i] = (np.searchsorted(np.sort(x), xs) % 2) == 1
    X, Z = np.meshgrid(xs, zs); A = M.sum() * h * h
    cx, cz = X[M].mean(), Z[M].mean(); Iz = ((Z[M] - cz) ** 2).sum() * h * h; Id = ((X[M] - cx) ** 2).sum() * h * h
    class _U: bounds = (X[M].min(), Z[M].min(), X[M].max(), Z[M].max())
    U = _U
    out[f'plug_t{t}'] = dict(A=round(A, 1), Iz=round(Iz), Id=round(Id), d=(round(U.bounds[0], 2), round(U.bounds[2], 2)), z=(round(U.bounds[1], 2), round(U.bounds[3], 2)), cen=(round(cx, 2), round(cz, 2)))
# design solid stadium 17 x 90 for reference (the xi model's Ap / Iz / Id with its 0.95 / 0.9 knock-downs)
a = 8.5; out['plug_model'] = dict(A=round(17 * 90 - (4 - np.pi) * a * a - np.pi * 4, 1), Iz=round(17 * 90 ** 3 / 12 * 0.95), Id=round(90 * 17 ** 3 / 12 * 0.9))
# 2 side teeth on the wing walls: protrusion over z at t' 2..10 from the wall plane (rays from the socket centre d' 11 along +-d')
def hit(m, o, dv):
    loc, ri, _ = m.ray.intersects_location(o, dv); r = np.full(len(o), np.nan)
    for i in range(len(o)):
        if (ri == i).any(): r[i] = np.dot(loc[ri == i] - o[i], dv[i]).min()
    return r
zz = np.arange(270, 296, 0.5); tt = np.arange(-2, 12.01, 0.5); teeth = {}
for sg in (-1, 1):
    G = np.array([[11, t, z] for t in tt for z in zz], float); d = hit(wing, G, np.tile([sg, 0, 0.], (len(G), 1))).reshape(len(tt), len(zz))
    wall = np.nanmedian(d[:, (zz < 274) | (zz > 292)]); prot = wall - d
    m = prot > 0.5
    teeth['outer' if sg > 0 else 'inner'] = dict(wall_from_centre=round(wall, 2), max_protrusion=round(np.nanmax(prot), 2),
        z_range=(float(zz[m.any(0)].min()), float(zz[m.any(0)].max())), t_range=(float(tt[m.any(1)].min()), float(tt[m.any(1)].max())),
        full_height_z=(float(zz[(prot > np.nanmax(prot) - 0.3).any(0)].min()), float(zz[(prot > np.nanmax(prot) - 0.3).any(0)].max())))
out['teeth'] = teeth
# plug end t' (the plug's rear face) at z 283
G = np.array([[d, 30, 283] for d in (6, 11, 16)], float); out['plug_rear_t'] = [round(30 - x, 2) for x in hit(car, G, np.tile([0, -1, 0.], (3, 1)))]
# 3 catch: S extents and the blocking face (its drop below the plug floor, its width in d')
b = ct.bounds; out['catch_bounds_S'] = dict(d=(round(b[0][0], 2), round(b[1][0], 2)), t=(round(b[0][1], 2), round(b[1][1], 2)), z=(round(b[0][2], 2), round(b[1][2], 2)))
print(json.dumps(out, indent=1))
