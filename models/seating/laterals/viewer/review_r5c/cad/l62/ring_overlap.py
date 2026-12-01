# pad shell x clip ring overlap (manifold3d), both pads; CTL: ring moved 0.4 inward (toward the groove inner wall / undercut) must overlap
import sys, glob, os, numpy as np, trimesh, manifold3d as mf
D = sys.argv[1]; d = float(os.environ.get('CTLD', 0))
def M(m): return mf.Manifold(mf.Mesh(vert_properties=np.asarray(m.vertices, np.float32), tri_verts=np.asarray(m.faces, np.uint32)))
def load(p):
    m = trimesh.load(p, force='mesh');  m.apply_scale(1000.0) if m.extents.max() < 1 else None; return m
for sp in sorted(glob.glob(D + '/GBG-SP-PD-r5c pad shell*.stl')):
    sh = load(sp); rg = min((load(p) for p in glob.glob(D + '/GBG-SP-RG-r5c clip ring*.stl')), key=lambda r: abs(r.centroid[0] - sh.centroid[0]))
    if d:   # scale the ring about its centre in y/z so its band moves inward ~d at the flats
        c = rg.centroid; s = np.array([1, 1 - 2 * d / rg.extents[1], 1 - 2 * d / rg.extents[2]]); rg.vertices = (rg.vertices - c) * s + c
    v = M(sh).__xor__(M(rg)).volume() if hasattr(mf.Manifold, '__xor__') else (M(sh) ^ M(rg)).volume()
    print(f"{os.path.basename(sp)}: ring x shell overlap {v:.3f} mm3 (CTLD {d})")
