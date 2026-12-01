# lane 47: does the S2 layout fit the carrier? d' extent (child face .. top) of the LEFT carrier along t' at z 236/244/252 (ps1d STL, S frame)
import sys, glob, numpy as np, trimesh
import os; sys.path.insert(0, os.path.join(os.environ.get('GBG_SKILLS', os.path.expanduser('~/.claude/skills')), 'gobabygo-onshape-cad/scripts/checks')); import sframe as S
D = 'stl'
fs = [f for f in glob.glob(D + '/*carrier*.stl')]
for f in fs:
    m = S.mm(trimesh.load(f, force='mesh'))
    if m.bounds.mean(0)[0] < 0: continue
    ms = trimesh.Trimesh(S.toS(m.vertices), m.faces, process=False)
    print(f.split('/')[-1])
    for z in (236.0, 244.0, 252.0):
        sec = ms.section(plane_origin=[0, 0, z], plane_normal=[0, 0, 1])
        P, _ = sec.to_planar(to_2D=np.array([[1,0,0,0],[0,1,0,0],[0,0,1,-z],[0,0,0,1.]]))
        polys = P.polygons_full
        row = []
        for t in (-32, -31, -30, -29, -28, -27, -25, -23, -21, -19, -17, -15):
            import shapely.geometry as g
            ln = g.LineString([(-40, t), (40, t)])
            iv = []
            for pg in polys:
                x = pg.intersection(ln)
                for gg in getattr(x, 'geoms', [x]):
                    if not gg.is_empty: c = np.array(gg.coords); iv.append((round(c[:,0].min(),1), round(c[:,0].max(),1)))
            row.append(f"t{t}:{sorted(iv)}")
        print(' z', z, ' '.join(row))
    # control: the wing must NOT be found here (sanity of the frame): print the carrier bbox in S
    print(' S bbox', np.round(ms.bounds, 1).tolist())
