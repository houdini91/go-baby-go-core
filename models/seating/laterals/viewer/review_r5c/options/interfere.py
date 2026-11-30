# Interference + protrusion check, review setting, on the exported Onshape parts. Usage: python interfere.py LABEL [STL_DIR]
#  * every kit pair and every kit-vs-chair pair (both sides): intersection volume (manifold3d) and where (S frame, centroid)
#  * exposure: for the parts that should be hidden (carbon pins, rod, springs, catch, nuts, screw shanks, foam), the share of
#    their surface that can see open air: a sample point is EXPOSED if a ray in any of 14 directions leaves the whole assembly
import os, sys, json, re, time, itertools
if len(sys.argv) > 2: os.environ['GBG_STL'] = sys.argv[2]
from common import *
t0 = time.time(); LABEL = sys.argv[1]
CHAIR = {'base', 'left_arm_rest', 'right_arm_rest', 'left_wing', 'right_wing', 'mid_back', 'top_back'}
def short(n):
    n = re.sub(r'^GBG-SP-', '', n); n = re.sub(r' \((reference|stock)[^)]*\)', '', n); n = n.replace('reference, ', '')
    return n
def side(n, m):
    if n in CHAIR: return 'L' if n.startswith('left') else 'R' if n.startswith('right') else 'C'
    return 'L' if m.bounds.mean(0)[0] > 0 else 'R'
P = {}
for n in names():
    tm = load(n); M = to_mf(tm)
    P[n] = dict(tm=tm, mf=M, side=side(n, tm), chair=n in CHAIR, bb=tm.bounds)
def deliberate(a, b, v, thick=9.0):
    s = (a + ' | ' + b).lower()
    if 'spring' in s and ('carrier' in s or 'catch' in s): return 'deliberate: spring end coil seated on its peg / in its pocket'
    if 'nut m5' in s and 'carrier' in s: return 'deliberate: M5 nut crush ribs (press fit)'
    if 'nut m5' in s and 'static pin' in s: return 'deliberate: screw thread in the nut (modelled as plain cylinders)'
    if 'clip ring' in s and 'pad shell' in s: return 'deliberate: clip-ring barb snap (0.4)'
    if 'neoprene' in s and ('clip ring' in s or 'pad shell' in s or 'foam' in s): return 'deliberate: 3 mm neoprene modelled unsqueezed (it compresses)'
    if 'foam' in s and ('pad shell' in s or 'clip ring' in s): return 'soft foam: contact / squeeze'
    # lane 34: the depth piece's foot is cut by planStrip = the pad shell's own back spline (shellXi + SHELL_T): a coincident contact
    # face; the two meshes of that curved face overlap by a film <= 0.07 (lane 30 export: 5.6 mm3, x 91.93..92.00). Thicker = a clash.
    if 'depth piece' in s and 'pad shell' in s and thick <= 0.1: return 'deliberate: coincident contact face (tessellation film <= 0.1 thick)'
    return ''
rows = []
keys = list(P)
for a, b in itertools.combinations(keys, 2):
    A, B = P[a], P[b]
    if A['chair'] and B['chair']: continue
    if 'C' not in (A['side'], B['side']) and A['side'] != B['side']: continue
    if np.any(A['bb'][1] < B['bb'][0] - 0.01) or np.any(B['bb'][1] < A['bb'][0] - 0.01): continue
    I = A['mf'] ^ B['mf']; v = I.volume()
    if v < 0.005: continue
    bb = np.array(I.bounding_box()); c = (bb[:3] + bb[3:]) / 2
    cS = (W2S @ np.r_[c * (1 if c[0] > 0 else np.array([-1, 1, 1])), 1])[:3]          # right side mirrored into the left S frame
    rows.append(dict(a=short(a), b=short(b), side=A['side'] if A['side'] != 'C' else B['side'], vol=round(v, 3), world=np.round(c, 1).tolist(),
                     S=np.round(cS, 1).tolist(), size=np.round(bb[3:] - bb[:3], 2).tolist(), kind='kit-chair' if (A['chair'] or B['chair']) else 'kit-kit',
                     note=deliberate(a, b, v, float(min(bb[3:] - bb[:3])))))
print(f'[{time.time() - t0:.0f}s] pairs done: {len(rows)}', flush=True)
# ---- exposure of parts that should be hidden (left side only; the right is its mirror)
HIDDEN = ('carbon pin', 'release rod', 'release shaft', 'spring', 'catch', 'nut M5', 'foam')
scene = trimesh.util.concatenate([P[n]['tm'] for n in keys if P[n]['side'] in ('L', 'C')])
from trimesh.ray.ray_triangle import RayMeshIntersector
DIRS = np.array([[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1]] + [[a, b, c] for a in (-1, 1) for b in (-1, 1) for c in (-1, 1)], float)
DIRS /= np.linalg.norm(DIRS, axis=1)[:, None]
exp = []
for n in keys:
    if P[n]['side'] != 'L' or not any(h in n for h in HIDDEN): continue
    tm = P[n]['tm']; others = trimesh.util.concatenate([P[k]['tm'] for k in keys if k != n and P[k]['side'] in ('L', 'C')])
    R = RayMeshIntersector(others)
    pts, fi = trimesh.sample.sample_surface_even(tm, 600, seed=1)
    pts = pts + tm.face_normals[fi] * 0.02
    hit_any = np.zeros(len(pts), bool); esc = np.zeros(len(pts), bool)
    for d in DIRS:
        h = R.intersects_any(pts, np.tile(d, (len(pts), 1)))
        esc |= ~h
    E = pts[esc]
    item = dict(part=short(n), exposed_pct=round(100.0 * esc.mean(), 1), n=int(len(pts)))
    if len(E):
        cS = (W2S @ np.c_[E, np.ones(len(E))].T).T[:, :3]; item['where_S'] = np.round(cS.mean(0), 1).tolist(); item['where_world'] = np.round(E.mean(0), 1).tolist()
    exp.append(item); print(item, flush=True)
json.dump(dict(label=LABEL, stl=STL, pairs=sorted(rows, key=lambda r: -r['vol']), exposure=exp), open(f'interfere_{LABEL}.json', 'w'), indent=1)
print(f'[{time.time() - t0:.0f}s] done', flush=True)
