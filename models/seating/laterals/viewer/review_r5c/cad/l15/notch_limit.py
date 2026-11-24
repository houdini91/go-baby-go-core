# lane 15 B3: how tall can a VERTICAL notch front wall (face at t' 1.8, lip round R) be, given (1) the carrier's swept floor over
# the FS insertion poses (-0.25 clearance) and (2) the release: the catch lifted LIFT along the world z, withdrawn along the same
# poses in reverse (-0.2 clearance)? Per d' across the catch (5.5..16.5): wall-top limit over the lip zone t' [1.8 - R, 1.8],
# then the vertical bearing height = top - R - (catch's lowest vertical-face z: 208.1 with the as-built 1.1 tip chamfer, 207.0
# without). Also: a catch whose flat bottom is only 1.5 long (t' 2..3.5, then a 45 deg rear ramp) -- variant 'short flat'.
# usage: <venv>/python l15/notch_limit.py <stl dir>
import sys, os, math, numpy as np, trimesh
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'l9')); import sframe
def L(n):
    m = trimesh.load(os.path.join(sys.argv[1], n), force='mesh'); m.apply_scale(1000.); return trimesh.Trimesh(sframe.toS(m.vertices), m.faces, process=False)
c = L('GBG-SP-AR-L-L-LO-r5c carrier.stl'); ct = L('GBG-SP-CT-r5c catch.stl')
PIV = (-15.27, 304.0)
def T(phi, sh):
    c_, s_ = math.cos(math.radians(phi)), math.sin(math.radians(phi))
    return np.array([[1, 0, 0, 0], [0, c_, -s_, PIV[0] - PIV[0] * c_ + PIV[1] * s_ - sh * c_], [0, s_, c_, PIV[1] - PIV[0] * s_ - PIV[1] * c_ - sh * s_], [0, 0, 0, 1]], float)
POSES = [(-15.0, sh) for sh in np.arange(60.0, 12.0, -1.0)] + [(-15.0 + 6.0 * k / 24, 12.0 * (1 - k / 24)) for k in range(25)] + [(-9.0 * (1 - k / 72), 0.0) for k in range(1, 73)] + [(0.0, 0.0)]
def ap(p, phi, sh): M = T(phi, sh); return p @ M[:3, :3].T + M[:3, 3]
cs = trimesh.sample.sample_surface_even(c, 500000)[0]; cs = cs[(cs[:, 2] < 214) & (cs[:, 1] > -20) & (cs[:, 1] < 14)]
ks = trimesh.sample.sample_surface_even(ct, 150000)[0]; ks = ks[ks[:, 2] < 212]
# short-flat variant: drop catch points behind t' 3.5 that are below the 45 deg ramp z = 207 + (t' - 3.5)
ks_short = ks[~((ks[:, 1] > 3.5) & (ks[:, 2] < 207.0 + (ks[:, 1] - 3.5)))]
ks_short = np.r_[ks_short, np.array([[d, t, 207.0 + max(t - 3.5, 0)] for d in np.arange(5.5, 16.51, 0.25) for t in np.arange(2.0, 8.01, 0.1)])]
ds = np.arange(5.5, 16.51, 1.0)
def lim(pts, poses, lv, R, clr):
    out = []
    for d in ds:
        best = np.inf
        for phi, sh in poses:
            p = ap(pts + lv, phi, sh); m = (np.abs(p[:, 0] - d) < 0.5) & (p[:, 1] > 1.8 - R - 0.05) & (p[:, 1] < 1.85)
            if m.any(): best = min(best, p[m, 2].min())
        out.append(best - clr)
    return np.array(out)
print("d' columns: " + " ".join(f"{d:6.1f}" for d in ds))
for R in (1.5, 0.5):
    env = lim(cs, POSES, 0, R, 0.25)
    print(f"\nlip R {R}: carrier swept floor - 0.25 over t' [{1.8 - R:.1f}, 1.8]:  " + " ".join(f"{v:6.2f}" for v in env))
    for lift in (3.28, 3.36):
        lv = np.array([-sframe.LD * lift, -sframe.LT * lift, lift])
        for nm, k in (('as-built catch', ks), ('short-flat catch', ks_short)):
            rel = lim(k, POSES, lv, R, 0.2); top = np.minimum(env, rel)
            print(f"  lift {lift} {nm:16s}: release limit {' '.join(f'{v:6.2f}' for v in rel)}")
            for z0, cn in ((208.1, 'chamfer 1.1 (as built)'), (207.0, 'no chamfer')):
                h = np.clip(top - R - z0, 0, None)
                print(f"      bearing, {cn:22s}: " + " ".join(f"{v:6.2f}" for v in h) + f"   mean {h.mean():.2f}  (11 x mean = {11 * h.mean():.1f} mm2; design 33)")
