# lane 19: PREDICT the lane-19 spot-face rim (loft land r5.6 -> face-plane circle r SF_RO) on the current STLs. The uncut face inside
# the old cut (r < 8.3) is gone, so it is rebuilt as a quadratic s(X, Y) fitted to the untouched face at r 8.6..12 (normals within
# 30 deg of the axis). Per angle: face height at SF_RO above the land, the loft slope, the predicted rim radius (where the loft meets the
# quadratic face) -> circle fit centre = predicted rim offset. Also the OLD 45 deg cone rim from the same face model (sanity vs measured).
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pinalign.py')).read().split('out = []')[0])
SF_R, SF_RO, SF_H3 = 5.6, float(os.environ.get('SF_RO', 6.9)), 2.5
def circfit(R, th):
    X = R * np.cos(th); Y = R * np.sin(th); A = np.c_[2 * X, 2 * Y, np.ones(len(X))]; s = np.linalg.lstsq(A, X ** 2 + Y ** 2, rcond=None)[0]
    return s[0], s[1]
for right in (False, True):
    wing = ld('right_wing.stl' if right else 'left_wing.stl', right)
    for z in (222.0, 266.0):
        cw = QS(19.85, -3.2, z); a = A0; up = np.cross(a, [0, 0, 1.0]); up /= np.linalg.norm(up); vv = np.cross(a, up)
        cen = wing.triangles_center - cw; sl = cen @ a; rl = np.linalg.norm(cen - np.outer(sl, a), axis=1)
        wm = wing.submesh([np.where((rl < 16) & (sl > -3) & (sl < 30))[0]], append=True)
        TH, RR = np.meshgrid(np.radians(np.arange(0, 360, 3)), np.arange(5.3, 12.0, 0.1)); TH = TH.ravel(); RR = RR.ravel()
        X = RR * np.cos(TH); Y = RR * np.sin(TH)
        o = cw + a * 30 + np.outer(X, up) + np.outer(Y, vv)
        loc, ir, it = wm.ray.intersects_location(o, np.tile(-a, (len(o), 1)), multiple_hits=False)
        s = np.full(len(o), np.nan); s[ir] = (loc - cw) @ a; nz = np.full(len(o), np.nan); nz[ir] = wm.face_normals[it] @ a
        r = RR
        land = np.nanmedian(s[(r > 5.25) & (r < 5.55)])
        k = ~np.isnan(s) & (r > 6.0) & (r < 11) & (nz > np.cos(np.radians(35))) & (s < land + (r - SF_R) - 0.4) & (s > land - 1)
        M = np.c_[np.ones(k.sum()), X[k], Y[k], X[k] ** 2, X[k] * Y[k], Y[k] ** 2]; q = np.linalg.lstsq(M, s[k], rcond=None)[0]
        # the face's usable extent: per angle the largest r reached by untouched near-axial face points before a steep (> 35 deg) region
        edge = []
        for t in np.unique(TH):
            m = (TH == t) & (r > 6.0); st = m & ~np.isnan(s) & (nz < np.cos(np.radians(35))) & (s < land + (r - SF_R) - 0.4)
            edge.append(r[st].min() if st.any() else 12.0)
        edge = np.array(edge)
        res = s[k] - M @ q
        F = lambda x, y: q[0] + q[1] * x + q[2] * y + q[3] * x * x + q[4] * x * y + q[5] * y * y
        ang = np.radians(np.arange(0, 360, 15)); h = F(SF_RO * np.cos(ang), SF_RO * np.sin(ang))
        c0 = h.mean(); gx = (h * np.cos(ang)).sum() / (12 * SF_RO); gy = (h * np.sin(ang)).sum() / (12 * SF_RO)
        rimN = []; rimO = []; slope = []
        for t in np.radians(np.arange(0, 360, 5)):
            rr = np.linspace(SF_R, SF_RO + 2.0, 400); fx = F(rr * np.cos(t), rr * np.sin(t))
            pl = c0 + gx * SF_RO * np.cos(t) + gy * SF_RO * np.sin(t)       # C2 height at this angle
            loft = np.where(rr <= SF_RO, land + (pl - land) * (rr - SF_R) / (SF_RO - SF_R), pl + (rr - SF_RO) * (SF_H3 / SF_H3))   # linear stand-in
            i = np.argmax(loft >= fx); rimN.append(rr[i]); slope.append(np.degrees(np.arctan2(pl - land, SF_RO - SF_R)))
            rr2 = np.linspace(SF_R, 12, 600); i2 = np.argmax(land + (rr2 - SF_R) >= F(rr2 * np.cos(t), rr2 * np.sin(t))); rimO.append(rr2[i2])
        th = np.radians(np.arange(0, 360, 5)); xn, yn = circfit(np.array(rimN), th); xo, yo = circfit(np.array(rimO), th)
        print('%s z %d: face model rms %.3f (n %d); tilt %.1f deg; land s %.2f; face over the land at r%.1f %.2f..%.2f; loft slope %.0f..%.0f deg' % (
            'R' if right else 'L', z, np.sqrt(np.mean(res ** 2)), k.sum(), np.degrees(np.arctan(np.hypot(gx, gy))), land, SF_RO, h.min() - land, h.max() - land, min(slope), max(slope)))
        print('   steep face edge (rolled edge / other feature) nearest r %.2f at %d deg' % (edge.min(), np.degrees(np.unique(TH)[np.argmin(edge)])))
        print('   OLD 45 deg cone rim (model): r %.2f..%.2f, centre off %.2f   |   NEW loft rim: r %.2f..%.2f, centre off %.3f' % (
            min(rimO), max(rimO), np.hypot(xo, yo), min(rimN), max(rimN), np.hypot(xn, yn)))
