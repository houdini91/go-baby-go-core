import sys, numpy as np, trimesh
sys.path.insert(0, '/home/mikey/.claude/skills/gobabygo-onshape-cad/scripts/checks'); import sframe
def L(d):
    m = trimesh.load(d + '/left_wing.stl', force='mesh'); m.apply_scale(1000.); return trimesh.Trimesh(sframe.toS(m.vertices), m.faces, process=False)
new, old = L(sys.argv[1]), L(sys.argv[2]); pq = trimesh.proximity.ProximityQuery(old)
v = new.vertices
for lab, sel in [('d<2 (check)', v[:,0] < 2), ('d<0.8', v[:,0] < 0.8), ('d<2 excl mouth ring t>-14.6', (v[:,0] < 2) & ~((v[:,1] > -14.6) & (v[:,0] > -0.5)))]:
    dd = np.abs(pq.signed_distance(v[sel])); print(f'{lab:32s} n {sel.sum():5d} max {dd.max():.3f}')
# control: shift new by +0.1 / 0.3 d'
for s in (0.1, 0.3):
    vs = v[v[:,0] < 0.8] + [s, 0, 0]; print(f'CTL shift {s}: d<0.8 max {np.abs(pq.signed_distance(vs)).max():.3f}')
