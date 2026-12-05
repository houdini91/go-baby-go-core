# D3b: left wing child-side (d' < 2) vertices of NEW vs OLD export; where do deviations > 0.05 sit, and which way (outside = more material)
# usage: python d3b.py <new dir> <old dir> [ctl]   ctl: old wing shifted +0.10 in d' -> must read ~0.1 everywhere
import sys, os, numpy as np, trimesh
sys.path.insert(0, os.path.expanduser('~/.claude/skills/gobabygo-onshape-cad/scripts/checks')); import sframe
def W(d):
    m = trimesh.load(os.path.join(d, 'left_wing.stl'), force='mesh'); m.apply_scale(1000.)
    return trimesh.Trimesh(sframe.toS(m.vertices), m.faces, process=False)
new, old = W(sys.argv[1]), W(sys.argv[2])
if len(sys.argv) > 3: old.vertices = old.vertices + [0.10, 0, 0]
pq = trimesh.proximity.ProximityQuery(old)
v = new.vertices[new.vertices[:, 0] < 2.0]
sd = pq.signed_distance(v)   # + = new vertex inside old solid (material removed), - = outside (material added)
a = np.abs(sd); big = a > 0.05
print(f"vertices d'<2: {len(v)}, max |dev| {a.max():.3f}, n > 0.05: {big.sum()}")
if big.any():
    b = v[big]; print(f"  moved: t' {b[:,1].min():.2f}..{b[:,1].max():.2f}  d' {b[:,0].min():.2f}..{b[:,0].max():.2f}  z {b[:,2].min():.1f}..{b[:,2].max():.1f}; sign: inside(removed) {np.sum(sd[big]>0)} outside(added) {np.sum(sd[big]<0)}")
    far = ~((v[:,1] > -15.0) & (v[:,1] < -13.0))
    print(f"  max |dev| outside the t' -15..-13 band: {a[far].max():.3f} (n {far.sum()})")
    # is the moved band on the child face proper (normal ~ -d') or on the lip round?
    vn = new.vertex_normals[new.vertices[:, 0] < 2.0][big]
    print(f"  moved-vertex normals: mean |n_d'| {np.abs(vn[:,0]).mean():.2f}, mean |n_t'| {np.abs(vn[:,1]).mean():.2f} (n_d' ~1 = flat child face, n_t' large = lip round)")
