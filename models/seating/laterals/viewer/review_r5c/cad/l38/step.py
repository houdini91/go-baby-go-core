# step along the joint: kit (carrier + button) world-x max per z band at t' bins minus the wing's crown x (t' -13.5..-10), LEFT
import sys, numpy as np, trimesh
import os; sys.path.insert(0, os.path.join(os.environ.get('GBG_SKILLS', os.path.expanduser('~/.claude/skills')), 'gobabygo-onshape-cad/scripts/checks')); import sframe as S
def pts(m, n): p, _ = trimesh.sample.sample_surface_even(m, n, seed=1); return p, S.toS(p)
for tag, d in zip(sys.argv[1::2], sys.argv[2::2]):
    wp, wq = pts(S.load_dir(sys.argv[2], 'left_wing'), 1500000)
    kp = []; kq = []
    for st in ['GBG-SP-AR-L-L-LO-r5c carrier', 'GBG-SP-BT-r5c button']:
        p, q = pts(S.left(d, st)[1], 400000); kp.append(p); kq.append(q)
    kp = np.vstack(kp); kq = np.vstack(kq)
    print(f"== {tag}: kit x max - wing crown x (mm, + = proud) per z band; columns t' -40..-19 (collar), then the wing crown")
    bins = [(-42, -30), (-30, -27), (-27, -25), (-25, -23), (-23, -21), (-21, -19)]
    print('   z band   ' + ' '.join(f"{a:>4}..{b:<4}" for a, b in bins) + '  wing')
    worst = -9
    for z0, z1 in [(205, 230), (230, 258), (258, 290), (290, 306)]:
        kw = (wq[:, 1] > -13.5) & (wq[:, 1] < -10) & (wq[:, 2] >= z0) & (wq[:, 2] < z1) & (wq[:, 0] > 20); wx = wp[kw, 0].max()
        row = []
        for a, b in bins:
            k = (kq[:, 1] >= a) & (kq[:, 1] < b) & (kq[:, 2] >= z0) & (kq[:, 2] < z1)
            v = kp[k, 0].max() - wx if k.any() else np.nan; row.append(v); worst = max(worst, np.nan_to_num(v, nan=-9))
        print(f"   {z0}-{z1}  " + ' '.join(f"{v:+9.2f}" for v in row) + f"  {wx:.2f}")
    print(f"   worst step {worst:+.2f} mm")
