# l54: the 'D mark': faces of the left LO carrier lying on the skin-cut end plane t' = SKIN_T (-14.6) and facing -t' (forward)
import sys, os, numpy as np, trimesh
sys.path.insert(0, os.path.join(os.environ.get('GBG_SKILLS', os.path.expanduser('~/.claude/skills')), 'gobabygo-onshape-cad/scripts/checks')); import sframe
m = trimesh.load(sys.argv[1], force='mesh'); m.apply_scale(1000.0); m.merge_vertices()
T = float(sys.argv[2]) if len(sys.argv) > 2 else -14.6
c = m.triangles_center; S = sframe.toS(c); n = m.face_normals
nS = sframe.toS(c + n) - S; nS /= np.linalg.norm(nS, axis=1)[:, None]
for lab, k in [('t-plane facing -t', (np.abs(S[:, 1] - T) < 0.15) & (nS[:, 1] < -0.9)), ('t-plane facing +t', (np.abs(S[:, 1] - T) < 0.15) & (nS[:, 1] > 0.9))]:
    i = np.where(k)[0]
    if len(i) == 0: print(lab, ': none'); continue
    print(f"{lab}: {len(i)} tris, area {m.area_faces[i].sum():.2f} mm2, d' {S[i,0].min():.1f}..{S[i,0].max():.1f} z {S[i,2].min():.1f}..{S[i,2].max():.1f}, world x {c[i,0].min():.1f}..{c[i,0].max():.1f}")
