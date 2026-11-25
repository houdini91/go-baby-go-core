# lane 19: axis / centre of every pin-hole feature (wing countersink, land flare, bore; carrier hole; screw, nut, cap) on both sides.
# usage: pinalign.py <stl dir>   -> per hole: lateral offset of each axis from the wing bore axis at the outer face, angle (deg)
import sys, os, glob, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'l9'))
import sframe; from sframe import *
import trimesh
from scipy.optimize import least_squares
D = sys.argv[1] if len(sys.argv) > 1 else sframe.STL
def ld(name, right):
    m = trimesh.load(os.path.join(D, name), force='mesh'); m.apply_scale(1000.0)
    if right: m.apply_transform(np.diag([-1, 1, 1, 1]))
    m.fix_normals()
    return m
LV = LD * AXH + LT * TH
dirD = AXH / np.linalg.norm(AXH); dirT = TH / np.linalg.norm(TH)
tz = np.array([LV[0], LV[1], 1.0]); wn = np.cross(np.r_[dirT, 0], tz); wn /= np.linalg.norm(wn)
if wn[0] * AXH[0] + wn[1] * AXH[1] < 0: wn = -wn
A0 = wn  # nominal pin axis (wing pinAxis(1))
def frame(a):
    u = np.cross(a, [0, 0, 1.0]); u /= np.linalg.norm(u); v = np.cross(a, u); return u, v
def fit(P, c0, a0, r0, k, fixk=True):
    u0, v0 = frame(a0)
    def unpack(x):
        a = a0 + x[2] * u0 + x[3] * v0; a /= np.linalg.norm(a)
        c = c0 + x[0] * u0 + x[1] * v0
        return c, a, x[4], (k if fixk else x[5])
    def res(x):
        c, a, r, kk = unpack(x); w = P - c; s = w @ a; rad = np.linalg.norm(w - np.outer(s, a), axis=1)
        return (rad - (r + kk * s)) / np.sqrt(1 + kk * kk)
    x0 = [0, 0, 0, 0, r0] + ([] if fixk else [k])
    sol = least_squares(res, x0, loss='soft_l1', f_scale=0.05)
    c, a, r, kk = unpack(sol.x)
    if a @ a0 < 0: a = -a
    rr = res(sol.x); return c, a, r, kk, np.sqrt(np.mean(rr[np.abs(rr) < 0.2] ** 2)) if np.any(np.abs(rr) < 0.2) else 9, np.mean(np.abs(rr) < 0.05)
def sel(m, c, a, rlo, rhi, slo, shi, ncos=None, radsign=None):
    """triangle vertices whose triangle lies in the radial / axial window and whose normal matches"""
    tri = m.vertices[m.faces]; cen = tri.mean(1); w = cen - c; s = w @ a; rv = w - np.outer(s, a); rad = np.linalg.norm(rv, axis=1)
    ok = (rad > rlo) & (rad < rhi) & (s > slo) & (s < shi)
    n = m.face_normals; na = n @ a
    if ncos is not None: ok &= (na > ncos[0]) & (na < ncos[1])
    if radsign is not None:
        rr = np.einsum('ij,ij->i', n, rv / np.maximum(rad[:, None], 1e-9)); ok &= (rr * radsign > 0.3)
    return np.unique(tri[ok].reshape(-1, 3), axis=0), ok.sum()
def cross_at(c, a, p0, a0):
    """point where axis (c, a) crosses the plane through p0 normal a0"""
    t = ((p0 - c) @ a0) / (a @ a0); return c + t * a
def ang(a, b): return np.degrees(np.arccos(np.clip(abs(a @ b), -1, 1)))
def files(pat, right):
    fs = sorted(f for f in os.listdir(D) if f.startswith(pat) and f.endswith('.stl'))
    return [f for f in fs if ('(1)' in f) == right]
out = []
for right in (False, True):
    side = 'R' if right else 'L'
    wing = ld('right_wing.stl' if right else 'left_wing.stl', right)
    carf = [f for f in os.listdir(D) if 'carrier' in f and f.endswith('.stl') and ('-R-' in f) == right][0]
    car = ld(carf, right)
    for z in (222.0, 266.0):
        cw = QS(XD1 := 19.5 + 0.35, -3.2, z)
        a = A0
        # outer face on the nominal axis
        # the land: vertices at r 5.15..5.65 (the countersink rim / land) within 12 of the wall; so = the land's s (axis = nominal)
        w_ = wing.vertices - cw; s_ = w_ @ a; r_ = np.linalg.norm(w_ - np.outer(s_, a), axis=1)
        kk_ = (r_ > 5.1) & (r_ < 5.7) & (s_ > 2) & (s_ < 14); so = np.median(s_[kk_]) if kk_.any() else 9.0
        R = {}
        # wing bore (Ø5.5): faces with normals perp to the axis, radius ~2.75, below the countersink; exclude the teardrop roof (upper half)
        P, n = sel(wing, cw, a, 2.4, 3.1, 0.3, so - 3.0, ncos=(-0.15, 0.15), radsign=-1)
        Pz = P[((P - cw) @ np.array([0, 0, 1.0])) < 0.8]
        R['wing bore'] = fit(Pz, cw, a, 2.75, 0) + (len(Pz),)
        # countersink: normals ~45 deg, pointing inward (toward the axis) + outward along the axis
        P, n = sel(wing, cw, a, 2.8, 5.6, so - 4.5, so + 1.0, ncos=(0.5, 0.9), radsign=-1)
        R['wing csk'] = fit(P, cw, a, 2.75 - (so - 2.45) , 1.0, fixk=False) + (len(P),)
        # land flare (45 deg wall outside SF_R): normals point away from the axis
        P, n = sel(wing, cw, a, 5.7, 12.0, so + 0.05, so + 6.0, ncos=(0.5, 0.9), radsign=-1)
        R['wing flare'] = fit(P, cw, a, 5.6 - so, 1.0, fixk=False) + (len(P),) if len(P) > 8 else None
        # land plane: flat faces normal ~ axis, r 4.8..6
        P, n = sel(wing, cw, a, 4.6, 6.5, so - 3.0, so + 1.0, ncos=(0.97, 1.01))
        if len(P) >= 3:
            q = P - P.mean(0); nl = np.linalg.svd(q)[2][-1]; R['land normal'] = nl if nl @ a > 0 else -nl
        # carrier Ø5.5 hole
        P, n = sel(car, cw, a, 2.4, 3.1, -25, 1.5, ncos=(-0.15, 0.15), radsign=-1)
        R['carrier hole'] = fit(P, cw, a, 2.75, 0) + (len(P),) if len(P) > 8 else None
        # reference parts
        for nm, pat, rr in (('screw shank', 'GBG-SP-HW-M5x20K', 2.5), ('nut bore', 'GBG-SP-HW-M5N', 2.5), ('cap stem', 'GBG-SP-PC-r5c', 2.6)):
            fl = [f for f in files(pat, right) if ('z %d ' % z) in f]
            dd = D if nm != 'cap stem' else os.path.join(D, 'caps')
            if not fl and nm == 'cap stem':
                fl = [os.path.join('caps', f) for f in sorted(os.listdir(os.path.join(D, 'caps'))) if ('z %d ' % z) in f and (('(1)' in f) == right)]
            if not fl: R[nm] = None; continue
            pm = ld(fl[0], right)
            P, n = sel(pm, cw, a, rr - 0.3, rr + 0.3, -30, 12, ncos=(-0.15, 0.15))
            R[nm] = fit(P, cw, a, rr, 0) + (len(P),) if len(P) > 8 else None
        for nm, pat, rr in (('screw head', 'GBG-SP-HW-M5x20K', 4.0), ('cap cone', 'GBG-SP-PC-r5c', 4.0)):
            fl = [f for f in files(pat, right) if ('z %d ' % z) in f]
            if not fl and pat == 'GBG-SP-PC-r5c':
                fl = [os.path.join('caps', f) for f in sorted(os.listdir(os.path.join(D, 'caps'))) if ('z %d ' % z) in f and (('(1)' in f) == right)]
            if not fl: R[nm] = None; continue
            pm = ld(fl[0], right)
            P, n = sel(pm, cw, a, 2.6, 5.6, -5, 12, ncos=(-0.9, -0.5))
            R[nm] = fit(P, cw, a, 2.75 - (so - 2.45), 1.0, fixk=False) + (len(P),) if len(P) > 8 else None
        # reference: the wing countersink axis at the outer face
        ref = R['wing bore']; po = cw + a * so
        print('== %s z %d   land s %.2f (nominal wall-normal axis from the wall point), land s spread %.3f' % (side, z, so, np.ptp(s_[kk_]) if kk_.any() else -1))
        for k, v in R.items():
            if v is None: print('  %-13s  --' % k); continue
            if k == 'land normal': print('  %-13s  angle to bore %.2f deg, to nominal %.2f' % (k, ang(v, ref[1]), ang(v, A0))); continue
            c, ax, r, kk, rms, frac, npts = v
            x = cross_at(c, ax, po, A0); xr = cross_at(ref[0], ref[1], po, A0)
            off = x - xr; offS = toS(x)[0] - toS(xr)[0]
            # cone: radius at the outer face
            print('  %-13s  n %4d rms %.3f  r@face %.2f k %.2f  axis angle to bore %.2f deg (to nominal %.2f)  offset at face %.3f mm  [d %.2f t %.2f z %.2f]' % (
                k, npts, rms, r + kk * ((po - c) @ ax), kk, ang(ax, ref[1]), ang(ax, A0), np.linalg.norm(off - (off @ A0) * A0), *offS))
            out.append((side, z, k, np.linalg.norm(off - (off @ A0) * A0), ang(ax, ref[1])))
print('MAX offset %.3f mm, MAX angle %.2f deg' % (max(o[3] for o in out), max(o[4] for o in out)))
