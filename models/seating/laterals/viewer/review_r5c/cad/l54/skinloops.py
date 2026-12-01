# l54: the carrier's flat parent face (world x = SKIN_X 161.4, normal +x): its boundary loops in S (outer + any inner mark / pocket)
import sys, os, numpy as np, trimesh
sys.path.insert(0, os.path.join(os.environ.get('GBG_SKILLS', os.path.expanduser('~/.claude/skills')), 'gobabygo-onshape-cad/scripts/checks')); import sframe
m = trimesh.load(sys.argv[1], force='mesh'); m.apply_scale(1000.0); m.merge_vertices()
X = float(sys.argv[2]) if len(sys.argv) > 2 else 161.4
c = m.triangles_center; n = m.face_normals
sel = np.where((np.abs(c[:, 0] - X) < 0.05) & (n[:, 0] > 0.999))[0]
sub = m.submesh([sel], append=True)
print('flat face tris', len(sel), 'area %.1f' % sub.area)
from trimesh.path.exchange.misc import faces_to_path
ol = sub.outline()
for e in ol.entities:
    P = ol.vertices[e.points]; S = sframe.toS(P)
    L = np.linalg.norm(np.diff(P, axis=0), axis=1).sum()
    print(f"loop L {L:7.1f}  d' {S[:,0].min():6.1f}..{S[:,0].max():6.1f}  t' {S[:,1].min():6.1f}..{S[:,1].max():6.1f}  z {S[:,2].min():6.1f}..{S[:,2].max():6.1f}  closed {e.closed}")
