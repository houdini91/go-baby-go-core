# l56d concept proof (LOCAL, analytic + loft emulation; the MCP stub t_l56d.fs is the binding CAD check, BLOCKED this lane).
# For every convex edge the collar front / top makes BEFORE its rounds, the dihedral (angle between the two faces' outward normals)
# sampled along the edge. A round needs a clear edge all along: an edge whose dihedral fades towards 0 (side surface running into a
# face tangentially) is the l54 failure (LO start cap: no round R3..1.0). PASS = every sampled dihedral >= 30 deg on the faces a
# finger reaches. CONTROL = the l53/l54 collar (blend start cap), emulated with the l52d loft emulator (chord spline, ESTIMATE): it
# must come back RED at the LO cap. Also the top profile z_max(t') (owner (a) wavy top): emulated old vs new.
# S frame, unsheared (the shear is a 0.07/mm lean: angles move < 1 deg). usage: python nose_proof.py
import sys, os, json, numpy as np
from scipy.interpolate import CubicSpline
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'l52d', 'E', 'loftemu.py')).read()
exec(_src[_src.index('def rpoly'):_src.index('st = [(b[0]')])   # reuse rpoly (port of the FS rpolyPts) from the l52d loft emulator
sys.path.insert(0, os.path.join(os.environ.get('GBG_SKILLS', os.path.expanduser('~/.claude/skills')), 'gobabygo-onshape-cad/scripts/checks')); import sframe
D3B = [-6.53, -0.00323]; D3B_IN = 0.05; N = 384
OLD_OUT = [[-6.7, 204.5, 2.5], [14.9, 204.5, 4.0], [26.5, 212.5, 2.0], [26.5, 306.7, 2.0], [8.3, 333.6, 3.0], [-7.05, 328.8, 3.0]]
NEW_OUT = [[-6.7, 204.5, 2.5], [14.9, 204.5, 4.0], [26.5, 212.5, 2.0], [26.5, 304.0, 2.0], [8.3, 320.0, 3.0], [-7.05, 317.1, 3.0]]
HOLD_TS = [-33.0, -28.0, -23.0, -18.0]; OUT_T = -13.0
def hold(out): return [[D3B[0] + D3B[1] * p[1] + D3B_IN, p[1], p[2]] if j in (0, len(out) - 1) else p for j, p in enumerate(out)]
def blend(out, s, c=(5.0, 245.0)): return [[c[0] + (p[0] - c[0]) * s, c[1] + (p[1] - c[1]) * s, max(1.5, p[2] * s)] for p in hold(out)]
def dxp(t, z, SX=161.4):   # d' of the skin plane x = SX at (t', z) and its unit outward normal (S)
    x0 = sframe.QS(0, t, z)[0]; xd = sframe.QS(1, t, z)[0] - x0
    return (SX - x0) / xd
gt = dxp(1, 250) - dxp(0, 250); gz = dxp(0, 251) - dxp(0, 250)
NX = np.array([1.0, -gt, -gz]); NX /= np.linalg.norm(NX)          # outward (+x world) normal of the skin plane in (d', t', z)
ang = lambda a, b: np.degrees(np.arccos(np.clip(a @ b / np.linalg.norm(a) / np.linalg.norm(b), -1, 1)))
def loft(stations):
    """chord-length cubic spline per iso-curve (start natural, end tangent +t'), as loftemu; returns P(k, u) sampler"""
    T = [s[0] for s in stations]; SP = [rpoly(s[1], N) for s in stations]; cs = []
    for k in range(N):
        P = np.array([[sp[k][0], t, sp[k][1]] for t, sp in zip(T, SP)])
        u = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; u /= u[-1]
        cs.append(CubicSpline(u, P, bc_type=((2, np.zeros(3)), (1, np.array([0, 1.0, 0]) * np.linalg.norm(P[-1] - P[0])))))
    return cs
def topz(cs, ts):
    uu = np.linspace(0, 1, 6001); Q = np.concatenate([c(uu) for c in cs]); out = []
    for t in ts:
        k = np.abs(Q[:, 1] - t) < 0.15; out.append(Q[k, 2].max() if k.any() else np.nan)
    return np.array(out)
res = {}
# ---------------- CONTROL: the l53/l54 collar start cap ----------------
for nm, t0, bl in (('LO', -37.0, [[-37.0, 0.45], [-35.0, 0.8], [-34.0, 0.95]]), ('HI', -35.0, [[-35.0, 0.8], [-34.0, 0.95]])):
    st = [(b[0], blend(OLD_OUT, b[1])) for b in bl] + [(t, hold(OLD_OUT)) for t in HOLD_TS] + [(OUT_T, OLD_OUT)]
    cs = loft(st); P0 = np.array([c(0.0) for c in cs]); D0 = np.array([c(0.0, 1) for c in cs])
    dih = []
    for k in range(N):
        ts = P0[(k + 1) % N] - P0[k - 1]; n = np.cross(D0[k], ts)        # outward for a counter-clockwise (d', z) section along +t'
        if n @ (P0[k] - P0.mean(0)) < 0: n = -n
        dih.append((ang(n, np.array([0, -1.0, 0])), P0[k]))
    # exposed part: in front of the skin plane cut (d' < dx) and, LO, above the arm (z > 241, stl_l54 L-L-LO section t' -37), HI: arm covers z 220-286
    ex = [(a, p) for a, p in dih if p[0] < dxp(t0, p[2]) and ((p[2] > 241.5) if nm == 'LO' else (p[2] > 286.0 or p[2] < 219.5))]
    a = np.array([e[0] for e in ex]); worst = ex[int(a.argmin())] if len(ex) else None
    tz = topz(cs, np.arange(-36.0, -13.0, 1.0))
    res['CTL ' + nm] = dict(cap_t=t0, cap_samples=len(ex), cap_dihedral_min=round(float(a.min()), 1) if len(a) else None,
                            cap_dihedral_p10=round(float(np.percentile(a, 10)), 1) if len(a) else None,
                            under10=int((a < 10).sum()), under30=int((a < 30).sum()), worst_at=[round(float(v), 1) for v in worst[1]] if worst else None,
                            top_z=[round(float(v), 2) for v in tz], top_overshoot=round(float(np.nanmax(tz) - tz[-1]), 2))
# ---------------- NEW: hold prism + nose cutter (front plane t' TF, shoulders R 12 tangent 4 outside) + skin plane ----------------
R, UP = 12.0, 4.0
for nm, TF in (('LO', -37.0), ('HI', -37.0)):
    hd = hold(NEW_OUT); sec = rpoly(hd, 2000); zb, zt = 204.5 - UP, 320.0 + UP
    nrm = []                                                        # outward section normals (d', z)
    for k in range(len(sec)):
        tv = sec[(k + 1) % len(sec)] - sec[k - 1]; n2 = np.array([tv[1], -tv[0]]); n2 /= np.linalg.norm(n2)
        if n2 @ (sec[k] - sec.mean(0)) < 0: n2 = -n2
        nrm.append(n2)
    nrm = np.array(nrm); fam = {}
    def add(f, a, p): fam.setdefault(f, []).append((a, p))
    for (d, z), (nd, nz) in zip(sec, nrm):
        no = np.array([nd, 0.0, nz])
        # E1/E2: the nose front (plane or shoulder) x the section side, where the section point survives the skin cut there
        if zb + R <= z <= zt - R: tf, nf = TF, np.array([0, -1.0, 0])
        else:
            zc = zt - R if z > zt - R else zb + R
            tf = TF + R - np.sqrt(max(R * R - (z - zc) ** 2, 0)); nf = np.array([0, tf - (TF + R), z - zc]); nf /= np.linalg.norm(nf)
        if d < dxp(tf, z) - 0.05: add('front x side' if nf[1] < -0.999 else 'shoulder x side', ang(nf, no), (d, tf, z))
        # E3: skin plane x section side (the diagonal x-face boundary), t' from the nose to the seam
        for t in np.arange(TF, -13.4, 0.25):
            if abs(d - dxp(t, z)) < 0.06 and nd > 0: add('skin x side/roof', ang(NX, no), (d, t, z))
    # E4/E5: skin plane x nose front / shoulder: the line d' = dx(t_front(z), z) inside the outline
    from matplotlib.path import Path
    poly = Path(sec)
    for z in np.arange(zb, zt, 0.1):
        if zb + R <= z <= zt - R: tf, nf = TF, np.array([0, -1.0, 0])
        else:
            zc = zt - R if z > zt - R else zb + R
            if R * R - (z - zc) ** 2 < 0: continue
            tf = TF + R - np.sqrt(R * R - (z - zc) ** 2); nf = np.array([0, tf - (TF + R), z - zc]); nf /= np.linalg.norm(nf)
        d = dxp(tf, z)
        if poly.contains_point((d, z)): add('skin x front/shoulder', ang(NX, nf), (d, tf, z))
    out = {}
    for f, v in fam.items():
        a = np.array([x[0] for x in v]); w = v[int(a.argmin())][1]
        out[f] = dict(n=len(v), min=round(float(a.min()), 1), max=round(float(a.max()), 1), worst_at=[round(float(x), 1) for x in w])
    st = [(-46.0, hd)] + [(t, hd) for t in HOLD_TS] + [(OUT_T, NEW_OUT)]
    tz = topz(loft(st), np.arange(TF + 3.5, -13.0, 1.0))
    res['NEW ' + nm] = dict(front_t=TF, edges=out, all_min=min(o['min'] for o in out.values()),
                            top_z=[round(float(v), 2) for v in tz], top_spread=round(float(np.nanmax(tz) - np.nanmin(tz)), 2))
print(json.dumps(res, indent=1))
ok_new = all(res['NEW ' + s]['all_min'] >= 30 and res['NEW ' + s]['top_spread'] <= 0.1 for s in ('LO', 'HI'))
red = res['CTL LO']['under10'] > 0 or res['CTL LO']['top_overshoot'] > 0.5
print('CONTROL (l53/l54 collar):', 'RED (instrument sees the failure)' if red else 'NOT RED -> UNDETERMINED')
print('NEW:', 'PASS' if ok_new and red else ('UNDETERMINED' if not red else 'FAIL'))
