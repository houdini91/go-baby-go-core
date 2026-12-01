# l56d APPROXIMATE "after" meshes for the renders (NOT CAD): the l54 export carrier (S frame) with its collar front (t' >= front face)
# and its top band (z > 300) replaced by the l56d collar built locally as an SDF: hold section (new top 320) carried forward, nose
# cutter (front face + R12 shoulders), skin plane x 161.4 (t' < -14.6), rear t' -13.4; R3 rounds on the nose / skin edges emulated
# by round-intersection SDFs. Arm root fillets and latch details in the replaced zone are not rebuilt.
# usage: after_mesh.py <carrier tag e.g. L-L-LO> <out dir>
import sys, os, numpy as np, trimesh, manifold3d as M
from matplotlib.path import Path
from scipy.ndimage import distance_transform_edt as edt
sys.path.insert(0, os.path.join(os.environ.get('GBG_SKILLS', os.path.expanduser('~/.claude/skills')), 'gobabygo-onshape-cad/scripts/checks')); import sframe
H = os.path.dirname(os.path.abspath(__file__))
_src = open(os.path.join(H, '..', '..', 'l52d', 'E', 'loftemu.py')).read(); exec(_src[_src.index('def rpoly'):_src.index('st = [(b[0]')])
tag, out = sys.argv[1], sys.argv[2]; LO = tag.endswith('LO'); TF = -37.0
C = os.environ.get('GBG_STL_L54', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'stl_l54')) + '/carriers/'
m = sframe.mm(trimesh.load(C + 'GBG-SP-AR-%s-r5c carrier.stl' % tag, force='mesh'))
before = trimesh.Trimesh(sframe.toS(m.vertices), m.faces, process=True)
NEW_OUT = [[-6.7, 204.5, 2.5], [14.9, 204.5, 4.0], [26.5, 212.5, 2.0], [26.5, 304.0, 2.0], [8.3, 320.0, 3.0], [-7.05, 317.1, 3.0]]
hold = [[-6.53 - 0.00323 * p[1] + 0.05, p[1], p[2]] if j in (0, 5) else p for j, p in enumerate(NEW_OUT)]
g = 0.1
def sdf2(mask): return (edt(~mask) - edt(mask)) * g                       # >0 outside
dz = np.arange(-15, 35, g); zz = np.arange(190, 335, g)
D, Z = np.meshgrid(dz, zz, indexing='ij'); poly = Path(rpoly(hold, 4000))
S_hold = sdf2(poly.contains_points(np.c_[D.ravel(), Z.ravel()]).reshape(D.shape))
tt = np.arange(-55, -5, g); T, Z2 = np.meshgrid(tt, zz, indexing='ij')
R, UP = 12.0, 4.0; zb, zt = 204.5 - UP, 320.0 + UP
keep = T >= TF
for zc, sgn in ((zt - R, 1), (zb + R, -1)):
    sel = (sgn * (Z2 - zc) > 0) & (T < TF + R); keep &= ~sel | ((T - (TF + R)) ** 2 + (Z2 - zc) ** 2 <= R * R)
keep &= (Z2 >= zb) & (Z2 <= zt)
S_nose = sdf2(keep)
def look(S, a0, b0, a, b):
    i = int(round((a - a0) / g)); j = int(round((b - b0) / g))
    if i < 0 or j < 0 or i >= S.shape[0] or j >= S.shape[1]: return 50.0
    return float(S[i, j])
def dxp(t, z, SX=161.4):
    x0 = sframe.QS(0, t, z)[0]; xd = sframe.QS(1, t, z)[0] - x0; return (SX - x0) / xd
gt = dxp(1, 250) - dxp(0, 250); gzz = dxp(0, 251) - dxp(0, 250); a0 = dxp(0, 0); nn = np.sqrt(1 + gt * gt + gzz * gzz)
def rint(a, b, r):   # rounded intersection of two SDFs (>0 outside), radius r
    return min(-r, max(a, b)) + np.hypot(max(r + a, 0), max(r + b, 0))
def f(d, t, z):
    h = look(S_hold, -15, 190, d, z); n = look(S_nose, -55, 190, t, z)
    sx = min((d - (a0 + gt * t + gzz * z)) / nn, -14.6 - t)
    v = rint(rint(h, n, 3.0), sx, 3.0); v = max(v, t + 13.4)
    return -v                                                              # manifold: positive inside
col = M.Manifold.level_set(f, [-12.0, -45.0, 196.0, 30.0, -12.0, 326.0], 0.4)
cm = col.to_mesh(); colm = trimesh.Trimesh(np.array(cm.vert_properties)[:, :3], np.array(cm.tri_verts))
def man(tm): return M.Manifold(M.Mesh(np.asarray(tm.vertices, np.float32), np.asarray(tm.faces, np.uint32)))
box_front = M.Manifold.cube([36.0, -25.0 - TF, 140.0]).translate([-8.5, TF, 202.0])
box_top = M.Manifold.cube([36.0, 11.4, 40.0]).translate([-8.5, -25.0, 300.5])
zone = box_front + box_top
bm = man(before)
after = (bm - zone) + (col ^ zone)
am = after.to_mesh(); A = trimesh.Trimesh(np.array(am.vert_properties)[:, :3], np.array(am.tri_verts))
os.makedirs(out, exist_ok=True); before.export(os.path.join(out, tag + '_before_S.stl')); A.export(os.path.join(out, tag + '_after_S.stl')); colm.export(os.path.join(out, tag + '_l56d_collar_S.stl'))
print(tag, 'before', len(before.faces), 'after', len(A.faces), 'collar vol', round(col.volume(), 1), 'after watertight', A.is_watertight, 'top z', round(colm.vertices[:, 2].max(), 2))
