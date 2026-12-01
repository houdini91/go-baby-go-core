# Lane 10, lead decisions 4 + 5 (S frame, left side, review setting L-LO D1 T0). Run: <venv>/python ret_wobble.py STLDIR [STLDIR_REF]
#  4: release return: return springs at z 246/257 turn the plug about PIV (t' -15.27, z 304) by the 3 mm nudge at the catch.
#     Virtual work per unit turn: springs + gravity (kit CG from the STLs) - friction at mu on every reaction, each at its
#     worst lever from PIV (conservative). Reactions: the springs' radial component (boss/tooth) and the kit's weight, plus the
#     side-wall couple from the kit's weight moment about t' (pad inboard of the plug).
#  5: wobble: linearised small motion of the carrier in the socket (6 dof), constraints (v + w x r_i).n_i <= gap_i at samples of
#     the carrier surface within 1.5 mm of the wing (gap < 0 clamped to 0); LP: max displacement of a point 60 mm from the mouth
#     centre toward the pad centre, in +-d', +-t', +-z. Samples with gap < 0.05 (the known overlap pieces) are left out. Catch and its notch are not in the set (the catch takes only rotate-back).
import sys, os, glob, numpy as np, trimesh
from scipy.optimize import linprog
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'l9')); import sframe
def loadS(d, n):
    m = trimesh.load(os.path.join(d, n), force='mesh'); m.apply_scale(1000.0)
    return trimesh.Trimesh(sframe.toS(m.vertices), m.faces, process=False)
def kit(d):
    out = {}
    for p in glob.glob(os.path.join(d, 'GBG-SP-*.stl')):
        n = os.path.basename(p)
        if '(1)' in n or '(2)' in n or '(3)' in n or '(4)' in n or '(5)' in n or '(6)' in n or '(7)' in n: continue  # one of each name...
        out[n] = p
    # keep the left side only (x > 0)
    res = {}
    for n in sorted(glob.glob(os.path.join(d, 'GBG-SP-*.stl'))):
        m = trimesh.load(n, force='mesh'); m.apply_scale(1000.0)
        if m.vertices[:, 0].mean() > 0: res[os.path.basename(n)] = m
    return res
D = sys.argv[1]; REF = sys.argv[2] if len(sys.argv) > 2 else None
k, FREE, L0 = 1.18, 16.0, 12.5; TP, ZP = -15.27, 304.0; RET_Z = (246.0, 257.0); ZCATCH = 212.75; MU = 0.3
# ---- masses (g): PETG 1.27 g/cc solid (heavier = conservative), foam 0.03, neoprene 0.17, steel 7.85, carbon 1.6
parts = kit(D); M = 0.0; S = np.zeros(3); rows = []
for n, m in parts.items():
    rho = 0.03 if 'foam' in n else 0.17 if 'neoprene' in n else 7.85 if ('M5' in n) else 1.6 if 'carbon' in n else 1.27
    if 'spring' in n: rho = 7.85 * 0.25
    v = abs(m.volume) / 1000.0; g = v * rho; c = sframe.toS(m.center_mass[None])[0]
    M += g; S += g * c; rows.append((g, n[:40], c))
cg = S / M; W = M * 9.81e-3
print(f"kit (left) {M:.0f} g, W {W:.2f} N, CG S d' {cg[0]:.1f} t' {cg[1]:.1f} z {cg[2]:.1f}")
th = 3.0 / (ZP - ZCATCH)
print(f"3 mm nudge at the catch (z {ZCATCH}) = {np.degrees(th):.2f} deg about PIV")
car = loadS(D, 'GBG-SP-AR-L-L-LO-r5c carrier.stl'); wing = loadS(D, 'left_wing.stl')
for mu in (0.2, 0.3):
    worst = 9e9
    for f in np.linspace(0, 1, 21):
        a = th * f
        Fi = [k * (FREE - (L0 + (ZP - z) * a)) for z in RET_Z]
        Ms = sum(F * (ZP - z) for F, z in zip(Fi, RET_Z))
        Mg = W * (cg[1] - TP)                                    # + helps the return
        Fsum = sum(Fi)
        rad = Fsum * 0.45                                        # radial share of the spring push (springs at t' -2..10, arm 50..60)
        Mside = W * abs(cg[0] - 11.0)                            # weight moment about t' (pad inboard of the plug centre d' 11)
        Nside = 2 * Mside / 60.0                                 # couple over the plug's side walls, 60 mm apart (z 220..280), both walls
        Mf = mu * (rad * 52.4 + W * 97.0 + Nside * 97.0)          # each reaction at its worst lever from PIV (boss 52.4, catch level 97)
        net = Ms + min(Mg, 0) - Mf
        worst = min(worst, net)
        if f in (0, 1): print(f"  mu {mu} turn {np.degrees(a):.2f} deg: springs {Fi[0]:.2f}/{Fi[1]:.2f} N, M springs {Ms:.0f}, gravity {Mg:+.0f}, friction -{Mf:.0f} N.mm -> net {net:+.0f}")
    print(f"  mu {mu}: worst net return moment over the 3 mm nudge {worst:+.0f} N.mm ({'RETURNS' if worst > 0 else 'STALLS'})")
# old springs (240/254), same model, for comparison of the spring moment only
print("  spring moment at rest, 240/254 vs 246/257:", round(sum(k * (FREE - L0) * (ZP - z) for z in (240, 254))), "/", round(sum(k * (FREE - L0) * (ZP - z) for z in RET_Z)), "N.mm")

def wobble(D, label):
    car = loadS(D, 'GBG-SP-AR-L-L-LO-r5c carrier.stl'); wing = loadS(D, 'left_wing.stl')
    pts, fi = trimesh.sample.sample_surface_even(car, 60000)
    nrm = car.face_normals[fi]
    q = trimesh.proximity.ProximityQuery(wing)
    sd = q.signed_distance(pts)                                   # trimesh: + inside the wing
    gap = -sd
    sel = gap < 1.5
    P = pts[sel]; N = nrm[sel]; G = np.maximum(gap[sel], 0.0)
    # keep only samples whose normal points toward the wing (approach direction)
    cp, dist, _ = q.on_surface(P); dirw = cp - P; ok = (np.einsum('ij,ij->i', dirw, N) > -1e-6) | (G < 0.02)
    P, N, G = P[ok], N[ok], G[ok]
    nov = int((G < 0.05).sum()); keep = G >= 0.05; P, N, G = P[keep], N[keep], G[keep]   # overlaps / zero-gap spots (the open 5.1 mm3 pieces) left out
    print(f'  {label}: {nov} samples with gap < 0.05 left out; gap quantiles', np.quantile(G, [0, .05, .5]).round(3))
    c0 = np.array([11.0, -14.27, 255.0])                          # mouth centre
    pad = sframe.toS(np.array([[104 + 25, 38, 227 - 44]]))[0]      # roughly the pad centre (x 104 + half the pad, y 38, z zp)
    u = (pad - c0) / np.linalg.norm(pad - c0); p60 = c0 + 60 * u
    A = np.hstack([N, np.cross(P - c0, N)])                       # (v + w x r).n = v.n + w.(r x n)
    out = {}
    for name, e in [("+d'", [1, 0, 0]), ("-d'", [-1, 0, 0]), ("+t'", [0, 1, 0]), ("-t'", [0, -1, 0]), ("+z", [0, 0, 1]), ("-z", [0, 0, -1])]:
        e = np.array(e, float); r = p60 - c0
        cobj = -np.hstack([e, np.cross(r, e)])                     # e.(v + w x r) = e.v + w.(r x e)
        res = linprog(cobj, A_ub=A, b_ub=G, bounds=[(-5, 5)] * 3 + [(-0.2, 0.2)] * 3, method='highs')
        out[name] = -res.fun if res.status == 0 else float('nan')
    print(f"wobble {label}: {len(P)} contact samples; free travel of the point 60 mm toward the pad (mm):",
          ", ".join(f"{k} {v:.3f}" for k, v in out.items()), f"| play (sum of opposite) d' {out[chr(43)+chr(100)+chr(39)]+out[chr(45)+chr(100)+chr(39)]:.3f} t' {out[chr(43)+chr(116)+chr(39)]+out[chr(45)+chr(116)+chr(39)]:.3f} z {out['+z']+out['-z']:.3f}")
wobble(D, os.path.basename(os.path.normpath(D)))
if REF: wobble(REF, os.path.basename(os.path.normpath(REF)))
