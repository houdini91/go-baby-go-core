import sys, numpy as np, trimesh
sys.path.insert(0, '/home/mikey/.claude/skills/gobabygo-onshape-cad/scripts/checks'); import sframe
def L(d):
    m = trimesh.load(d + '/left_wing.stl', force='mesh'); m.apply_scale(1000.); return trimesh.Trimesh(sframe.toS(m.vertices), m.faces, process=False)
new, old = L(sys.argv[1]), L(sys.argv[2])
pq = trimesh.proximity.ProximityQuery(old)
v = new.vertices; sel = v[:, 0] < 2.0; vs = v[sel]
dd = pq.signed_distance(vs)
bad = np.abs(dd) > 0.05
print('sel', sel.sum(), 'moved>0.05', bad.sum(), 'max', np.abs(dd).max().round(3))
if bad.sum():
    b = vs[bad]; print('moved d range', b[:,0].min().round(2), b[:,0].max().round(2), 't', b[:,1].min().round(2), b[:,1].max().round(2), 'z', b[:,2].min().round(1), b[:,2].max().round(1))
    print('signed (+ = inside old):', dd[bad].min().round(3), dd[bad].max().round(3))
    # reverse: old child verts vs new
pq2 = trimesh.proximity.ProximityQuery(new); vo = old.vertices[old.vertices[:,0] < 2.0]; d2 = pq2.signed_distance(vo); b2 = np.abs(d2) > 0.05
print('reverse moved', b2.sum(), 'max', np.abs(d2).max().round(3))
if b2.sum(): b = vo[b2]; print('  old verts d', b[:,0].min().round(2), b[:,0].max().round(2), 't', b[:,1].min().round(2), b[:,1].max().round(2), 'z', b[:,2].min().round(1), b[:,2].max().round(1))
