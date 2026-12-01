# Lane 12: measure the release arm's tip sphere, the shaft axis (hub) and the button's press face on the exported STLs
# (world mm), left side (x > 0). Run: <l10venv>/bin/python l12/geo_ball.py
import numpy as np, trimesh, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'l9'))
from sframe import load, toS
arm = load('GBG-SP-RA-r5c release arm.stl'); btn = load('GBG-SP-BT-r5c button.stl'); sh = load('GBG-SP-RD-r5c release shaft.stl')
if arm.bounds[0][0] < 0: arm = load('GBG-SP-RA-r5c release arm (1).stl'); btn = load('GBG-SP-BT-r5c button (1).stl'); sh = load('GBG-SP-RD-r5c release shaft (1).stl')
print('arm bounds', arm.bounds.round(2)); print('button bounds', btn.bounds.round(2))
v = arm.vertices; top = v[v[:, 2] > v[:, 2].max() - 3.4]
# sphere fit (algebraic)
A = np.c_[2 * top, np.ones(len(top))]; b = (top ** 2).sum(1); s = np.linalg.lstsq(A, b, rcond=None)[0]
c = s[:3]; R = np.sqrt(s[3] + c @ c); res = np.abs(np.linalg.norm(top - c, axis=1) - R)
print('tip sphere centre world', c.round(3), 'R %.3f' % R, 'fit res max %.3f' % res.max(), 'S', toS(c).round(3))
# shaft axis: fit a cylinder line to the shaft vertices (PCA of the shaft)
sv = sh.vertices; m = sv.mean(0); u = np.linalg.svd(sv - m)[2][0]
print('shaft axis dir', u.round(4), 'point', m.round(3), 'S', toS(m).round(3))
# perpendicular from sphere centre to the shaft axis
w = c - m; perp = w - (w @ u) * u
print('tip lever (centre to axis) %.3f' % np.linalg.norm(perp), 'perp', perp.round(3))
# button faces with normal ~ -x within 6 mm of the sphere in y,z
fn = btn.face_normals; fc = btn.triangles_center
sel = (fn[:, 0] < -0.98) & (np.abs(fc[:, 1] - c[1]) < 4) & (np.abs(fc[:, 2] - c[2]) < 4)
xs = np.round(fc[sel, 0], 3)
for x in np.unique(xs): print('button -x face at x %.3f  (sphere +x pole %.3f, gap %.3f)' % (x, c[0] + R, x - c[0] - R), 'area %.2f' % btn.area_faces[sel][xs == x].sum())
sel2 = (fn[:, 0] > 0.98) & (np.abs(fc[:, 1] - c[1]) < 4) & (np.abs(fc[:, 2] - c[2]) < 4)
xs2 = np.round(fc[sel2, 0], 3)
for x in np.unique(xs2): print('button +x face (jaw back bar) at x %.3f (sphere -x pole %.3f, gap %.3f)' % (x, c[0] - R, c[0] - R - x))
