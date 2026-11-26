# lane 27: STRAIGHT PUSH (Concept A, no turn); from lane 17 (review finding 3): each carrier vs the arm rest of its side over the connect motion (local, on an export). Poses = the FS
# armPoses(): straight push sh 60..12 at -15, push + rotate to (-9, 0) in 6 steps, pure rotation to 0 in 1 deg steps. Right carriers
# are checked against right_arm_rest in the right S frame (x mirrored). Per carrier: seated min gap, min over the motion, push min,
# and whether the gap passes from >= 12 to < 12 (or >= 5 to < 5) after the straight push.
# usage: <venv>/python l17/armrest_sweep.py <stl dir> [carriers subdir]
import sys, os, glob, math, numpy as np, trimesh
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'l9')); import sframe
D = sys.argv[1]; SUB = sys.argv[2] if len(sys.argv) > 2 else 'carriers'
PIV = (-15.27, 304.0)
def T(phi, sh):
    c_, s_ = math.cos(math.radians(phi)), math.sin(math.radians(phi))
    return np.array([[1, 0, 0, 0], [0, c_, -s_, PIV[0] - PIV[0] * c_ + PIV[1] * s_ - sh * c_], [0, s_, c_, PIV[1] - PIV[0] * s_ - PIV[1] * c_ - sh * s_], [0, 0, 0, 1]], float)
POSES = [(0.0, sh) for sh in (60.0, 48.0, 36.0, 24.0, 18.0, 12.0, 9.0, 6.0, 4.0, 2.0, 1.0, 0.0)]   # lane 27: straight push along +t', no turn
NPUSH = 0   # lane 27: closing checks over the whole push
def LS(path, mir):
    m = trimesh.load(path, force='mesh'); m.apply_scale(1000.)
    v = m.vertices.copy()
    if mir: v[:, 0] *= -1
    return trimesh.Trimesh(sframe.toS(v), m.faces[:, ::-1] if mir else m.faces, process=False)
ars = {s: LS(os.path.join(D, f'{s}_arm_rest.stl'), s == 'right') for s in ('left', 'right')}
pqs = {s: trimesh.proximity.ProximityQuery(m) for s, m in ars.items()}
print("carrier | seated | min (pose) | push min | closes 12 | closes 5")
for f in sorted(glob.glob(os.path.join(D, SUB, '*carrier.stl'))):
    side = 'right' if '-R-' in os.path.basename(f) else 'left'
    c = LS(f, side == 'right'); p = c.sample(8000)
    d = []
    for ph, sh in POSES:
        M = T(ph, sh); q = p @ M[:3, :3].T + M[:3, 3]; d.append(pqs[side].on_surface(q)[1].min())
    d = np.array(d); mx = np.maximum.accumulate(d)
    c12 = any(mx[i - 1] >= 12 and d[i] < 12 for i in range(NPUSH + 1, len(d))); c5 = any(mx[i - 1] >= 5 and d[i] < 5 for i in range(NPUSH + 1, len(d)))
    i = int(d.argmin())
    print(f"{os.path.basename(f)[7:21]:14s} | {d[-1]:6.2f} | {d.min():6.2f} ({POSES[i][0]:.0f},{POSES[i][1]:.0f}) | {d[:NPUSH + 1].min():6.2f} | {'YES' if c12 else 'no'} | {'YES' if c5 else 'no'}")
