# lane 10: the carrier's parent face (|x| = 164.5, normal +x): how many separate flat regions, and what else lies in that plane
import sys, numpy as np, trimesh; sys.path.insert(0, '../l9'); from sframe import *
import glob, os
for n in sorted(glob.glob(os.path.join(STL, 'GBG-SP-*.stl'))):
    m = trimesh.load(n, force='mesh'); m.apply_scale(1000.0)
    if m.vertices[:, 0].mean() < 0: continue
    on = (m.face_normals[:, 0] > 0.999) & (m.triangles_center[:, 0] > 164.3)
    if not on.any(): continue
    sub = m.submesh([np.where(on)[0]], append=True); parts = sub.split(only_watertight=False)
    print(os.path.basename(n)[:45], 'flat +x tris', on.sum(), 'area %.0f' % m.area_faces[on].sum(), 'connected regions', len(parts), 'x max %.2f' % m.vertices[:, 0].max())
