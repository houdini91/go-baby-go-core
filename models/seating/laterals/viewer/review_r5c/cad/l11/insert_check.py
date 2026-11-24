# lane 11: can button + arm go in together along -x? The arm hangs from the button's jaws by its tip sphere, so before the shaft is
# in it may swing about the sphere centre (about t', angle beta; + = toward the press direction). For each beta the arm is swept
# from its seat out along +x (s 0..16) and checked against the carrier + tell sleeve (installed first). Reports the max overlap.
import sys, numpy as np, trimesh, manifold3d as mf
sys.path.insert(0, 'l9'); import sframe
from math import sin, cos, radians
S = (sys.argv[1] if len(sys.argv) > 1 else 'stl') + '/'
def M(n):
    m = trimesh.load(S + n, force='mesh'); m.apply_scale(1000.)
    return mf.Manifold(mesh=mf.Mesh(vert_properties=np.asarray(m.vertices, np.float32), tri_verts=np.asarray(m.faces, np.uint32)))
obst = M('GBG-SP-AR-L-L-LO-r5c carrier.stl') + M('GBG-SP-TS-r5c tell sleeve (orange).stl'); arm = M('GBG-SP-RA-r5c release arm.stl')
tArm = -25.35980178042135; dTip = 6.7 + 8.79 * sin(radians(30)); zTip = 237.5 + 8.79 * cos(radians(30))
c = sframe.QS(dTip, tArm, zTip); a1 = sframe.QS(dTip, tArm + 1, zTip); ax = (a1 - c) / np.linalg.norm(a1 - c)
def rot(m, deg, p0):
    cc, s_ = np.cos(np.radians(deg)), np.sin(np.radians(deg)); K = np.array([[0, -ax[2], ax[1]], [ax[2], 0, -ax[0]], [-ax[1], ax[0], 0]])
    Rm = np.eye(3) + s_ * K + (1 - cc) * K @ K; t = p0 - Rm @ p0
    return m.transform([[*Rm[0], t[0]], [*Rm[1], t[1]], [*Rm[2], t[2]]])
best = None
for beta in (0, 10, 20, 30, 40, 50, -10, -20):
    for sg in (1, -1):
        a = rot(arm, sg * beta, c); worst = 0; ws = 0
        for s in np.arange(0.5, 16.01, 0.5):
            v = (a.translate([s, 0, 0]) ^ obst).volume()
            if v > worst: worst, ws = v, s
        print('beta %+3d: worst overlap %.3f mm3 at s %.1f' % (sg * beta, worst, ws))
        if beta == 0: break
