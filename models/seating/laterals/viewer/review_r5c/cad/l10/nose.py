# lane 10: where does the nose plug / carrier meet the parent face (|x| = 164.5)? S-frame extents per part.
import sys, numpy as np, trimesh; sys.path.insert(0, '../l9'); from sframe import *
for n in ['GBG-SP-NP-r5c nose plug.stl', 'GBG-SP-AR-L-L-LO-r5c carrier.stl', 'GBG-SP-BT-r5c button.stl']:
    m = load(n); v = m.vertices
    if v[:, 0].mean() < 0: continue
    s = toS(v); print(n, 'x %.2f..%.2f' % (v[:, 0].min(), v[:, 0].max()), 'S min', s.min(0).round(2), 'max', s.max(0).round(2))
    fn = m.face_normals; fc = m.triangles_center
    on = (fn[:, 0] > 0.99) & (fc[:, 0] > 164.3)
    if on.any():
        sc = toS(fc[on]); print('  parent-face tris', on.sum(), 'area %.1f' % m.area_faces[on].sum(), 't\' %.2f..%.2f z %.2f..%.2f' % (sc[:, 1].min(), sc[:, 1].max(), sc[:, 2].min(), sc[:, 2].max()))
