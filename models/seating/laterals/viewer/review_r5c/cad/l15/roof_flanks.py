# lane 15 F2b: the socket's teardrop roof flanks, angle from the horizontal in the WORLD (the wing prints upright as the chair).
# Faces of the wing inside the socket roof zone (S: d' 3..19, t' -12..9, z 296..312) that face down (world n_z < -0.2); flank
# side by the sign of the S d' component of the normal; area-weighted p5 / median / p95 and the area below 45.0 deg. The ridge
# round (|n_d| small) and the arch (steeper than 60 deg from horizontal... i.e. faces at < 30 deg) are excluded by angle 30..60.
# usage: <venv>/python l15/roof_flanks.py <stl dir>
import sys, os, numpy as np, trimesh
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'l9')); import sframe
for side, nm in ((1, 'left_wing.stl'), (-1, 'right_wing.stl')):
    m = trimesh.load(os.path.join(sys.argv[1], nm), force='mesh'); m.apply_scale(1000.)
    if side < 0: m.apply_transform(np.diag([-1, 1, 1, 1])); m.invert()
    c = sframe.toS(m.triangles_center); n = m.face_normals; A = m.area_faces
    zone = (c[:, 0] > 3) & (c[:, 0] < 19) & (c[:, 1] > -12) & (c[:, 1] < 9) & (c[:, 2] > 296) & (c[:, 2] < 312) & (n[:, 2] < -0.2)
    ang = np.degrees(np.arccos(np.clip(-n[:, 2], -1, 1)))            # angle of the face from the horizontal
    ang = 90 - np.degrees(np.arcsin(np.clip(-n[:, 2], -1, 1)))
    # S d' component of the normal: n_S = (n . dirD-ish); use the world normal projected on the S d' axis (AXH)
    nd = n[:, 0] * sframe.AXH[0] + n[:, 1] * sframe.AXH[1]
    for fl, sel in (("child side (-d')", zone & (nd < -0.3)), ("parent side (+d')", zone & (nd > 0.3))):
        s = sel & (ang > 30) & (ang < 60)
        a, w = ang[s], A[s]; o = np.argsort(a); a, w = a[o], w[o]; cw = np.cumsum(w) / w.sum()
        q = lambda p: a[np.searchsorted(cw, p)]
        print(f"{nm} {fl}: area {w.sum():7.1f} mm2  angle p5 {q(0.05):5.2f} median {q(0.5):5.2f} p95 {q(0.95):5.2f} min {a.min():5.2f}; area < 45.0: {w[a < 45.0].sum():6.1f} mm2, < 44.5: {w[a < 44.5].sum():6.1f}")
