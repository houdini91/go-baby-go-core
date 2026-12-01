# lane 15 F2b: the roof's MAIN flank faces (the plane parts: |n_t'| < 0.05, |n_d'| 0.55..0.85) vs all flank-like faces, angle
# from the world horizontal (the wing prints upright), area-weighted median / p5 and the area under 45.0; then the < 45 faces
# by zone (front ramp t' < -5, middle, rear guide-wedge taper t' > 3, ridge-round blend z > 302).
# usage: <venv>/python l15/roof_main.py <stl dir with left_wing.stl> [tag]
import sys, numpy as np, trimesh
sys.path.insert(0, 'l9'); import sframe
m = trimesh.load(sys.argv[1] + '/left_wing.stl', force='mesh'); m.apply_scale(1000.)
c = sframe.toS(m.triangles_center); n = m.face_normals; A = m.area_faces
nd = n[:, 0] * sframe.AXH[0] + n[:, 1] * sframe.AXH[1]; nt = n[:, 0] * sframe.TH[0] + n[:, 1] * sframe.TH[1]
ang = 90 - np.degrees(np.arcsin(np.clip(-n[:, 2], -1, 1)))
zone = (c[:, 0] > 3) & (c[:, 0] < 19) & (c[:, 1] > -14.5) & (c[:, 1] < 10) & (c[:, 2] > 296) & (c[:, 2] < 312) & (n[:, 2] < -0.2) & (np.abs(nd) > 0.55) & (np.abs(nd) < 0.85)
main = zone & (np.abs(nt) < 0.05)
for lab, k in (('main flanks', main), ('all flank-like', zone)):
    for sd, s in (('child (-d)', nd < 0), ('parent (+d)', nd > 0)):
        kk = k & s; a = ang[kk]; w = A[kk]; o = np.argsort(a); a, w = a[o], w[o]; cw = np.cumsum(w) / w.sum()
        print(f"{lab:15s} {sd:11s}: area {w.sum():5.0f} mm2, median {a[np.searchsorted(cw, 0.5)]:.2f}, p5 {a[np.searchsorted(cw, 0.05)]:.2f}, area < 45.0: {w[a < 45].sum():.1f}")
lo = zone & (ang < 45)
for nm, k in (('front ramp (t\' < -5)', c[:, 1] < -5), ('rear wedge taper (t\' > 3)', c[:, 1] > 3), ('ridge blend (z > 302)', (c[:, 1] >= -5) & (c[:, 1] <= 3) & (c[:, 2] > 302)), ('other', (c[:, 1] >= -5) & (c[:, 1] <= 3) & (c[:, 2] <= 302))):
    kk = lo & k; print(f"  < 45 in {nm:28s}: {A[kk].sum():6.1f} mm2, min {ang[kk].min() if kk.any() else float('nan'):.1f}")
