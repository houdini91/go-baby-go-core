# lane 15: release check. The catch lifted by LIFT (default 3.28 = the as-built press-ball stroke, l12/press_ball.log; 3.36 nominal)
# along the plug's z, then the plug + catch withdrawn along the FS poses in reverse (pure rotation 0 -> -9, push+rotate back to
# -15 / sh 12, straight pull). Reports the worst overlap of the lifted catch with the wing, and the carrier x wing as reference.
# usage: <venv>/python l15/release_sweep.py <stl dir> [lift] [wing stl name]
import sys, os, math, numpy as np, trimesh, manifold3d as mf
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'l9')); import sframe
D = sys.argv[1]; LIFT = float(sys.argv[2]) if len(sys.argv) > 2 else 3.28; WN = sys.argv[3] if len(sys.argv) > 3 else 'left_wing.stl'
def L(n):
    m = trimesh.load(os.path.join(D, n) if not os.path.isabs(n) else n, force='mesh'); m.apply_scale(1000.); return trimesh.Trimesh(sframe.toS(m.vertices), m.faces, process=False)
def to_mf(m): return mf.Manifold(mf.Mesh(np.asarray(m.vertices, np.float32), np.asarray(m.faces, np.uint32)))
AX = os.environ.get("LIFTAX", "world")   # the catch slides along the WORLD z (FS cylAx in Q = F frame): in S that is (-LD, -LT, 1)
LV = [-sframe.LD * LIFT, -sframe.LT * LIFT, LIFT] if AX == "world" else [0, 0, LIFT]
W = to_mf(L(WN)); CT = to_mf(L("GBG-SP-CT-r5c catch.stl")).translate(LV); C = to_mf(L('GBG-SP-AR-L-L-LO-r5c carrier.stl'))
PIV = (-15.27, 304.0)
def pose(m, phi, sh):
    c_, s_ = math.cos(math.radians(phi)), math.sin(math.radians(phi))
    return m.transform([[1, 0, 0, 0], [0, c_, -s_, PIV[0] - PIV[0] * c_ + PIV[1] * s_ - sh * c_], [0, s_, c_, PIV[1] - PIV[0] * s_ - PIV[1] * c_ - sh * s_]])
POSES = [(-15.0, sh) for sh in np.arange(60.0, 12.0, -1.0)] + [(-15.0 + 6.0 * k / 24, 12.0 * (1 - k / 24)) for k in range(25)] + [(-9.0 * (1 - k / 36), 0.0) for k in range(1, 37)] + [(0.0, 0.0)]
POSES = POSES[::-1]
print(f"lift {LIFT} along {AX} z: seated lifted catch x wing {(CT ^ W).volume():.4f} mm3; unlifted catch x wing {(CT.translate([-v for v in LV]) ^ W).volume():.4f}")
worst = (0, None); wc = (0, None)
for phi, sh in POSES:
    v = (pose(CT, phi, sh) ^ W).volume(); vc = (pose(C, phi, sh) ^ W).volume()
    if v > worst[0]: worst = (v, (round(phi, 2), round(sh, 2)))
    if vc > wc[0]: wc = (vc, (round(phi, 2), round(sh, 2)))
    if v > 1e-3 and phi > -9.01 and sh == 0: print(f"  phi {phi:6.2f}: lifted catch x wing {v:.3f} mm3")
print(f"WORST lifted catch x wing over the withdrawal: {worst[0]:.4f} mm3 at (phi, sh) {worst[1]}; carrier x wing {wc[0]:.4f} at {wc[1]}")
