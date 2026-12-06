import os, glob, numpy as np, trimesh, manifold3d as mf
# skill copy of review_r5c/options/common.py (6bd769f): STL dir from env GBG_STL (interfere.py sets it from argv[2]).
STL = os.environ.get('GBG_STL') or os.environ.get('GBG_STL_DIR')
if not STL: raise SystemExit('set GBG_STL or pass the STL dir')
P0 = np.array([131.3, 80.7]); AXH = np.array([0.79577626, 0.60559074]); TH = np.array([-0.6083053, 0.79370313])
SHX = (244.25 - 227.8) * 0.8 / 32.9; SHY = (244.25 - 227.8) * 2.7 / 32.9; LD, LT, C = 0.0565, 0.069, 227.0
def QS(d, t, z):
    d = d + LD * (z - C); t = t + LT * (z - C)
    return np.array([P0[0] + (d + 2) * AXH[0] + t * TH[0] + SHX, P0[1] + (d + 2) * AXH[1] + t * TH[1] + SHY, z])
O = QS(0, 0, 0); S2W = np.eye(4); S2W[:3, 0] = QS(1, 0, 0) - O; S2W[:3, 1] = QS(0, 1, 0) - O; S2W[:3, 2] = QS(0, 0, 1) - O; S2W[:3, 3] = O
W2S = np.linalg.inv(S2W)
MIR = np.diag([-1.0, 1, 1, 1])
def load(name):
    m = trimesh.load(os.path.join(STL, name + '.stl'), force='mesh'); m.apply_scale(1000.0); return m
def names(): return sorted(os.path.basename(p)[:-4] for p in glob.glob(os.path.join(STL, '*.stl')))
def to_mf(m):
    m = m.copy(); m.merge_vertices()
    return mf.Manifold(mf.Mesh(vert_properties=np.asarray(m.vertices, np.float32), tri_verts=np.asarray(m.faces, np.uint32)))
def to_tm(M):
    g = M.to_mesh(); return trimesh.Trimesh(np.asarray(g.vert_properties)[:, :3], np.asarray(g.tri_verts), process=False)
def xf(M, A):  # 4x4 affine on a manifold
    return M.transform(np.asarray(A, float)[:3, :])
