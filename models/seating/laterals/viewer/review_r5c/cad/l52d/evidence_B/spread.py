import sys, os, glob, numpy as np, trimesh
sys.path.insert(0, os.path.expanduser('~/.claude/skills/gobabygo-onshape-cad/scripts/checks')); import sframe
E = sys.argv[1]
def left(stem):
    for f in glob.glob(os.path.join(E, stem + '*.stl')):
        m = trimesh.load(f, force='mesh'); m.apply_scale(1000.)
        if m.vertices[:, 0].mean() > 0: return m
for nm, stem, S in (('cap jog', 'GBG-SP-BT-r5c button', (19.2, -21.9, 257.5)), ('rear rim', 'GBG-SP-AR-L-L-LO-r5c carrier', (22.6, -15.5, 244.0)), ('btn cap rear', 'GBG-SP-BT-r5c button', (20.8, -18.5, 239.1))):
    m = left(stem); p = sframe.QS(*S); c = trimesh.proximity.closest_point(m, p[None])[0][0]
    out = []
    for rho in (0.35, 1.5):
        cp = trimesh.triangles.closest_point(m.triangles, np.repeat(c[None], len(m.faces), 0)); ok = np.where(np.linalg.norm(cp - c, axis=1) <= rho)[0]
        nr = m.face_normals[ok]; out.append(np.degrees(np.arccos(np.clip((nr @ nr.T).min(), -1, 1))))
    print(f"{nm} S {S}: normal spread within 0.35 mm {out[0]:.1f} deg, within 1.5 mm {out[1]:.1f} deg -> R~{0.7/max(np.radians(out[0]),1e-6):.2f}")
