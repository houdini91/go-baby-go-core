# Lane 13, lead decision 2: wobble at 60 mm WITH the return-spring preload, under a 20 N hand rock.
# Model (S frame, left side, rigid bodies, small motion, l10/ret_wobble.py's contact set): twist x = (v, w) of the carrier;
# unilateral contacts (v + w x r).n <= gap at carrier samples within 1.5 of the WING or the CATCH (catch held fixed: it only
# lifts when pushed up through its notch, which a rock cannot do through the plug floor; conservative = it stays).
# Loads = constant forces (the springs are soft: k 1.18, so their force is constant over a 0.x mm motion):
#   2 return springs, each k (FREE - L0) along -t' through (XDC, z 246 / 257)  [the latched preload: plug held against the
#   ceiling tooth / catch]; the rock F e at the point 60 mm from the mouth toward the pad.
# The quasi-static rest = the contact-feasible twist that maximises the work of the loads (LP). Seated = springs only.
# Wobble(e) = e . (u60(rock e) - u60(seated)); among optimal twists the one with the LARGEST travel is taken (play the loads
# do not resist counts in full). Bands: samples on the plug's d' sides (|n.d'| > 0.9, z 218.5..291.5) with t' inside a band
# get gap = BAND (absolute, = what the built band gives; lane 12's bands.py subtracted 0.2, which left the back band at 0.4-0.6).
# usage: <l10venv>/bin/python l13/wobble_preload.py <stl dir> [band clearance, default 0.15]
import sys, os, numpy as np, trimesh
from scipy.optimize import linprog
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'l9')); import sframe
def loadS(d, n):
    m = trimesh.load(os.path.join(d, n), force='mesh'); m.apply_scale(1000.0)
    return trimesh.Trimesh(sframe.toS(m.vertices), m.faces, process=False)
D = sys.argv[1]; BAND = float(sys.argv[2]) if len(sys.argv) > 2 else 0.15
car = loadS(D, 'GBG-SP-AR-L-L-LO-r5c carrier.stl')
if os.environ.get('CARRIER'):                                           # a local carrier mesh, already in S (l13/_final_bands.py)
    car = trimesh.load(os.environ['CARRIER'], force='mesh'); print('carrier from', os.environ['CARRIER'])
obst = {'wing': loadS(D, 'left_wing.stl'), 'catch': loadS(D, 'GBG-SP-CT-r5c catch.stl')}
np.random.seed(int(os.environ.get('SEED', '0'))); pts, fi = trimesh.sample.sample_surface_even(car, 60000); nrm = car.face_normals[fi]
Ps, Ns, Gs, Ws = [], [], [], []
for nm, ob in obst.items():
    q = trimesh.proximity.ProximityQuery(ob); gap = -q.signed_distance(pts)
    sel = gap < 1.5; P, N, G0 = pts[sel], nrm[sel], np.maximum(gap[sel], 0.0)
    cp, _, _ = q.on_surface(P); ok = (np.einsum('ij,ij->i', cp - P, N) > -1e-6) | (G0 < 0.02); P, N, G0 = P[ok], N[ok], G0[ok]
    keep = G0 >= 0.05 if nm == 'wing' else G0 >= 0.0                     # wing: the known < 0.05 pieces left out (as lane 10/12)
    Ps.append(P[keep]); Ns.append(N[keep]); Gs.append(G0[keep]); Ws += [nm] * int(keep.sum())
    print(f"{nm}: {int(keep.sum())} contact samples, gap min {G0[keep].min():.3f}")
P, N, G0, Ws = np.vstack(Ps), np.vstack(Ns), np.concatenate(Gs), np.array(Ws)
c0 = np.array([11.0, -14.27, 255.0]); pad = sframe.toS(np.array([[129, 38, 183]]))[0]; u = (pad - c0) / np.linalg.norm(pad - c0); p60 = c0 + 60 * u
A = np.hstack([N, np.cross(P - c0, N)])
k, FREE, L0 = 1.18, 16.0, 12.5; FS = k * (FREE - L0)
springs = [(np.array([11.0, -2.2, z]), np.array([0.0, -FS, 0.0])) for z in (246.0, 257.0)]
def wrench(pt, f): return np.hstack([f, np.cross(pt - c0, f)])         # work = wrench . (v, w)
Wspr = sum(wrench(p, f) for p, f in springs)
BND = [(-5, 5)] * 3 + [(-0.2, 0.2)] * 3
def u60(x): return x[:3] + np.cross(x[3:], p60 - c0)
def rest(G, wr, e=None):
    r = linprog(-wr, A_ub=A, b_ub=G, bounds=BND, method='highs')
    if r.status != 0: return None
    if e is None: return r.x
    # among the optimal rests, the one with the largest travel along e (play the loads do not resist)
    obj = np.hstack([e, np.cross(p60 - c0, e)])
    r2 = linprog(-obj, A_ub=np.vstack([A, -wr]), b_ub=np.hstack([G, r.fun + 1e-6 * max(1, abs(r.fun))]), bounds=BND, method='highs')
    return r2.x if r2.status == 0 else r.x
side = (np.abs(N[:, 0]) > 0.9) & (P[:, 2] > 218.5) & (P[:, 2] < 291.5) & (Ws == 'wing')
DIRS = [("+d'", [1, 0, 0]), ("-d'", [-1, 0, 0]), ("+t'", [0, 1, 0]), ("-t'", [0, -1, 0]), ("+z", [0, 0, 1]), ("-z", [0, 0, -1])]
def seated(G):
    # springs-only rest; in the directions the springs do no work, the one closest to the nominal pose (min L1 of u60)
    r0 = linprog(-Wspr, A_ub=A, b_ub=G, bounds=BND, method='highs')
    J = np.hstack([np.eye(3), np.array([np.cross(np.eye(3)[i], p60 - c0) for i in range(3)]).T * -1])   # u60 = J x
    J = np.array([np.hstack([np.eye(3)[i], np.cross(p60 - c0, np.eye(3)[i])]) for i in range(3)])     # e_i . (v + w x r) = e_i.v + w.(r x e_i)
    n = 6; c = np.hstack([np.zeros(n), np.ones(3)])                    # vars x (6), s (3) >= |J x|
    Aub = np.vstack([np.hstack([A, np.zeros((len(A), 3))]), np.hstack([-Wspr, np.zeros(3)])[None],
                     np.hstack([J, -np.eye(3)]), np.hstack([-J, -np.eye(3)])])
    bub = np.hstack([G, r0.fun + 1e-6 * max(1, abs(r0.fun)), np.zeros(6)])
    r = linprog(c, A_ub=Aub, b_ub=bub, bounds=BND + [(0, None)] * 3, method='highs')
    return r.x[:6]
def run(lab, G, F=20.0):
    xs = seated(G); out_free, out_pre, active = {}, {}, {}
    for nm, e in DIRS:
        e = np.array(e, float)
        r = linprog(-np.hstack([e, np.cross(p60 - c0, e)]), A_ub=A, b_ub=G, bounds=BND, method='highs'); out_free[nm] = -r.fun
        x1 = rest(G, Wspr + wrench(p60, F * e), e)
        out_pre[nm] = float(e @ (u60(x1) - u60(xs)))
        sl = G - A @ x1; act = sl < 1e-6
        active[nm] = (int(act.sum()), {w: int((act & (Ws == w)).sum()) for w in obst}, np.round(np.median(P[act], axis=0), 1) if act.any() else None)
    s = lambda o: f"max {max(o.values()):.3f} | " + ", ".join(f"{a} {b:.3f}" for a, b in o.items())
    pp = lambda o: f"d' {o[DIRS[0][0]] + o[DIRS[1][0]]:.3f}, t' {o[DIRS[2][0]] + o[DIRS[3][0]]:.3f}, z {o['+z'] + o['-z']:.3f}"
    print(f"{lab}\n   free play from nominal (lane 10/12 definition): {s(out_free)}\n      peak-to-peak {pp(out_free)}")
    print(f"   PRELOADED, {F:.0f} N rock, travel from the seated rest:   {s(out_pre)}\n      peak-to-peak {pp(out_pre)}")
    print(f"   seated rest u60 = {np.round(u60(xs), 3)} (d', t', z); active contacts under each rock (n, by obstacle, median S point): {active}")
    return out_pre
print(f"spring preload per return spring {FS:.2f} N (k {k}, free {FREE}, installed {L0})")
run('AS BUILT LOCALLY (CARRIER mesh = carrier + bands, l13/_final_bands.py)' if os.environ.get('CARRIER') else 'AS EXPORTED (no bands)', G0)
if os.environ.get('CARRIER'): sys.exit(0)
for bands in ([(-11.0, -5.0), (4.0, 9.5)], [(-11.0, -7.0), (5.0, 9.0)]):
    inb = side & np.any([(P[:, 1] >= a) & (P[:, 1] <= b) for a, b in bands], axis=0)
    G = G0.copy(); G[inb] = np.minimum(G[inb], BAND)
    run(f"BANDS {bands} at {BAND}/side ({int(inb.sum())} samples)", G)
    for F in (10.0, 30.0): run(f"  same bands, rock {F:.0f} N", G, F)
# how much rock the preload holds: one-sided travel (worst direction) vs the rock force, bands (-11..-5, 4..9.5)
inb = side & np.any([(P[:, 1] >= a) & (P[:, 1] <= b) for a, b in [(-11.0, -5.0), (4.0, 9.5)]], axis=0)
G = G0.copy(); G[inb] = np.minimum(G[inb], BAND); xs = seated(G)
for F in (0.5, 1.0, 2.0, 3.0, 5.0, 8.0):
    o = {}
    for nm, e in DIRS:
        e = np.array(e, float); x1 = rest(G, Wspr + wrench(p60, F * e), e); o[nm] = float(e @ (u60(x1) - u60(xs)))
    print(f"rock {F:4.1f} N: " + ", ".join(f"{a} {b:.3f}" for a, b in o.items()))
