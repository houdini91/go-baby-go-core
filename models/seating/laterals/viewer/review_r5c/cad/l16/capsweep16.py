# lane 16 (l): pin caps vs the carrier over the connect / release poses (the safety reviewer's capsweep.py method: cap points in the
# carrier's seated frame, signed distance), for the as-exported caps and for the caps with the stem tip cut back CUT mm along the
# pin axis (= the FS change, stem 5.0 -> 3.7). Also the tip's distance to the wing socket wall (ray along the pin axis).
# usage: <venv>/python l16/capsweep16.py <dir with caps/ + carrier + left_wing> [cut]
import sys, os, math, numpy as np, trimesh
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'l9')); import sframe
D = sys.argv[1]; CUT = float(sys.argv[2]) if len(sys.argv) > 2 else 1.3
def L(n):
    m = trimesh.load(os.path.join(D, n), force='mesh'); m.apply_scale(1000.); return trimesh.Trimesh(sframe.toS(m.vertices), m.faces, process=False)
c = L('GBG-SP-AR-L-L-LO-r5c carrier.stl'); w = L('left_wing.stl')
PIV = (-15.27, 304.0)
def T(phi, sh):
    c_, s_ = math.cos(math.radians(phi)), math.sin(math.radians(phi))
    return np.array([[1, 0, 0, 0], [0, c_, -s_, PIV[0] - PIV[0] * c_ + PIV[1] * s_ - sh * c_], [0, s_, c_, PIV[1] - PIV[0] * s_ - PIV[1] * c_ - sh * s_], [0, 0, 0, 1]], float)
for z in ('222', '266'):
    cap = L(f'caps/GBG-SP-PC-r5c pin cap z {z} (fit when the pin is not used).stl')
    # pin axis = principal axis of the cap; the tip = the end with the small (stem) section, inward = toward -d'
    ev, evec = np.linalg.eigh(np.cov(cap.vertices.T)); ax = evec[:, -1]; ax = ax if ax[0] < 0 else -ax      # inward (child side) = -d'
    s = cap.vertices @ ax; tip = s.max()
    for cut in (0.0, CUT):
        pts = cap.sample(4000); keep = pts @ ax <= tip - cut; pts = pts[keep]
        tipP = cap.vertices[np.argmax(s)] - ax * cut
        loc, ri, _ = w.ray.intersects_location([tipP - ax * 3.0], [ax]); dw = (np.sort(np.linalg.norm(loc - tipP, axis=1) * np.sign((loc - tipP) @ ax))) if len(loc) else []
        worst = -9
        rows = []
        for phi, sh in [(0, 0), (-0.5, 0), (-1, 0), (-2, 0), (-3, 0), (-5, 0), (-9, 0), (-12, 6), (-15, 12), (-15, 20)]:
            M = T(phi, sh); Mi = np.linalg.inv(M); q = pts @ Mi[:3, :3].T + Mi[:3, 3]
            sd = np.concatenate([trimesh.proximity.signed_distance(c, q[i:i + 500]) for i in range(0, len(q), 500)])
            worst = max(worst, sd.max()); rows.append(f"{phi}/{sh}:{sd.max():.2f}")
        print(f"cap z {z} stem cut {cut:.1f}: worst depth into the carrier over the poses {worst:.2f} (> 0 = overlap) | " + " ".join(rows))
        print(f"   tip -> wing along the axis (first hits, + ahead): {[round(x, 2) for x in dw[:3]]}")
