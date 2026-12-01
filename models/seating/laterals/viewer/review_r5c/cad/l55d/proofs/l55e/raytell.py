"""Tell visibility by rays (APPROXIMATE concept meshes): from eye directions around the parent's view, how many rays aimed at the
strip's visible face hit orange first. Latched (cap at 0) must be 0 for every direction; unlatched (cap at u) must be > 0."""
import json, sys, os, numpy as np, trimesh
from build_e import D, XS
def L(f): return trimesh.load(f)
car, tell = L('mesh/car_C.stl'), L('mesh/tell_C.stl')
def crop(m):
    c_ = m.triangles_center; k = (c_[:, 2] > 220) & (c_[:, 2] < 268) & (c_[:, 1] > 55) & (c_[:, 1] < 100) & (c_[:, 0] > 145)
    return m.submesh([np.where(k)[0]], append=True)
car = crop(car)
def scene(cap):
    ms = [car, cap, tell]; lab = np.concatenate([np.full(len(m.faces), i) for i, m in enumerate(ms)])
    return trimesh.util.concatenate(ms), lab
# target points on the strip's +z face (its visible face)
c = tell.triangles_center; n = tell.face_normals; sel = n[:, 2] > 0.7
sub = tell.submesh([np.where(sel)[0]], append=True); T, fi = trimesh.sample.sample_surface_even(sub, 150, seed=1); T = T + sub.face_normals[fi] * 0.02; print('strip visible face tris', sel.sum(), 'z', T[:, 2].min().round(2), T[:, 2].max().round(2))
def view(yaw, pitch):
    a, p = np.radians(yaw), np.radians(pitch); return np.array([np.cos(a) * np.cos(p), np.sin(a) * np.cos(p), np.sin(p)])
def frac(Ml, yaw, pitch):
    M, lab = Ml; v = view(yaw, pitch); org = T + v * 200.0; dirs = np.tile(-v, (len(T), 1))
    loc, ri, ti = M.ray.intersects_location(org, dirs, multiple_hits=False)
    hit = np.zeros(len(T), int) - 1; hit[ri] = lab[ti]
    return (hit == 2).mean()
res = {}
import build_e as B
from load import tmof
CAPc = B.cap_mesh(step=0.15)
for state, u in (('latched', 0.0), ('unlatched', 8.3)):
    cap = tmof(CAPc.translate((-D * u).tolist())); Ml = scene(cap); rows = []
    for pitch in (0, 5, 10, 20, 35, 50, 70):
        rows.append([pitch] + [round(frac(Ml, yaw, pitch), 3) for yaw in (-30, 0, 14, 30, 45)])
    res[state] = rows; print(state, 'rows pitch | yaw -30 0 14 30 45 (fraction of strip-face points seen)'); [print(' ', r) for r in rows]
json.dump(res, open('raytell_%s.json' % os.environ.get('TELL_S0', '3.5'), 'w'))
