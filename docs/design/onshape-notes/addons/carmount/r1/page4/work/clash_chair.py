"""concept parts + screws vs the real chair (fast, approximate): sample the chair surface densely with normals; a part point is
'inside' when it is behind the nearest chair sample's normal by > 1 mm and within 6 mm of it. Worst depth per part.
Control: a 40x40x10 box centred on the base underside (5 mm into the chair) must report about 5 (or 4-6)."""
import json, numpy as np, trimesh, os, sys
from scipy.spatial import cKDTree
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B
S = json.load(open('../assets/scenes.json'))
CP, CN = [], []
for n in B.CHAIR_PARTS:
    m = trimesh.load(B.CHAIR_DIR + n + '.stl'); m.apply_scale(1000.0)
    p, fi = trimesh.sample.sample_surface(m, 300000, seed=2); CP.append(p); CN.append(m.face_normals[fi])
CP = np.vstack(CP); CN = np.vstack(CN); tree = cKDTree(CP)
def depth(pts):
    d, i = tree.query(pts)
    s = np.einsum('ij,ij->i', pts - CP[i], CN[i])
    inside = (s < -1.0) & (d < 6.0)
    return float((-s[inside]).max()) if inside.any() else 0.0
ctl = trimesh.creation.box(extents=[40, 40, 10]); ctl.apply_translation([0, 0, 0])
print('control (box 5 mm into the underside):', round(depth(ctl.sample(3000, seed=1)), 1))
g = trimesh.load('../assets/meshes.glb', force='scene'); geo = dict(g.geometry)
out = {}
for cid, c in S['configs'].items():
    if cid.startswith('e_'): continue
    Mch = [np.array(i['m']).reshape(4, 4).T for i in c['insts'] if i['mesh'] == 'chair_base'][0]; inv = np.linalg.inv(Mch)
    res = {}
    for i in c['insts']:
        if S['kinds'][i['mesh']] not in ('part', 'screw') or i['group'] in ('m6',): continue
        t = geo[i['mesh']].copy(); t.apply_transform(inv @ np.array(i['m']).reshape(4, 4).T)
        dd = depth(t.sample(4000, seed=1))
        if dd > 0: res[i['mesh']] = max(res.get(i['mesh'], 0), round(dd, 1))
    out[cid] = res; print(cid, res, flush=True)
json.dump(out, open('clash_chair.json', 'w'), indent=1)
