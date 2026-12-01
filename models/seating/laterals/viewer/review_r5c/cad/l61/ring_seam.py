# l61: the trim ring's sharp outer edges (break >= 60 deg): how far from the carrier surface (flush seam = hidden) and how far proud?
import sys, glob, os, numpy as np, trimesh
sys.path.insert(0, os.path.join(os.environ.get('GBG_SKILLS', os.path.expanduser('~/.claude/skills')), 'gobabygo-onshape-cad/scripts/checks')); import sframe
D = sys.argv[1]; dz = float(sys.argv[2]) if len(sys.argv) > 2 else 0.0   # CTL: ring lifted dz along +d' (proud) must read far
def L(stem):
    for f in glob.glob(os.path.join(D, stem + '*.stl')):
        m = trimesh.load(f); m.apply_scale(1000.0); m.merge_vertices()
        if m.vertices[:, 0].mean() > 0: return m
ring, car = L('GBG-SP-TR-r5c trim ring'), L('GBG-SP-AR-L-L-LO-r5c carrier')
dv = sframe.QS(1.0, 0, 244) - sframe.QS(0, 0, 244); dv /= np.linalg.norm(dv); ring.apply_translation(dz * dv)
e = ring.face_adjacency_edges; th = np.degrees(ring.face_adjacency_angles); cv = ring.face_adjacency_convex
mid = (ring.vertices[e[:, 0]] + ring.vertices[e[:, 1]]) / 2; k = cv & (th >= 60)
d = trimesh.proximity.ProximityQuery(car).on_surface(mid[k])[1]
print(f"dz {dz}: ring convex edges >= 60 deg {k.sum()}; distance to the carrier: <=0.25 mm {int((d <= 0.25).sum())}, 0.25-1 {int(((d > 0.25) & (d <= 1)).sum())}, >1 mm {int((d > 1).sum())} (max {d.max():.2f})")
far = mid[k][d > 1]; S = sframe.toS(far) if len(far) else []
if len(far): print('  >1 mm sites (S d t z):', np.round(S[:8], 1).tolist())
