# lane 19: shape of each pin hole's opening seen square to the axis: per angle (every 10 deg, 0 = horizontal toward the front, 90 = up)
# the radius of (1) the bore opening at the countersink bottom (teardrop notch), (2) the land outer edge / flare start, (3) the outer
# rim (where the cut meets the untouched wing face). Fits a circle to (3) -> its centre offset from the pin axis = the eccentricity.
# usage: rimshape.py <stl dir>
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pinalign.py')).read().split('out = []')[0])
worst = {}
for right in (False, True):
    wing = ld('right_wing.stl' if right else 'left_wing.stl', right)
    for z in (222.0, 266.0):
        cw = QS(19.85, -3.2, z); a = A0; u, v = frame(a)
        if right: u = -u
        cen = wing.triangles_center; wl = cen - cw; sl = wl @ a; rl = np.linalg.norm(wl - np.outer(sl, a), axis=1)
        wm = wing.submesh([np.where((rl < 20) & (sl > -3) & (sl < 30))[0]], append=True)
        # radial ray profile: depth s(r) along each angle
        rs = np.arange(0.0, 14.0, 0.05); out = []
        for ph in np.arange(0, 360, 10):
            d2 = np.cos(np.radians(ph)) * u - np.sin(np.radians(ph)) * v   # 90 = up
            o = cw + a * 30 + np.outer(rs, d2)
            loc, ir, it = wm.ray.intersects_location(o, np.tile(-a, (len(o), 1)), multiple_hits=False)
            s = np.full(len(rs), np.nan); s[ir] = (loc - cw) @ a
            nn = np.full((len(rs), 3), np.nan); nn[ir] = wm.face_normals[it]
            na = nn @ a
            land = np.nanmedian(s[(rs > 5.25) & (rs < 5.55)])
            hole = rs[np.where(~np.isnan(s) & (s > land - 3.0))[0][0]]                       # first wall hit at s > csk bottom - 0.55
            flat = (np.abs(s - land) < 0.02) & (rs > 4.5)
            lnd = rs[np.where(flat)[0][-1]] if flat.any() else np.nan
            # outer rim: beyond the land, first r where the surface stops rising faster than the original face (normal turns back
            # within 25 deg of the local face) -- approximated by the r where the cut's 45 deg flare / R1.5 round ends: na > 0.9
            # holding for >= 0.5 mm with s above the land + 0.3
            k = np.where((rs > lnd + 0.2) & (na > 0.93) & (s > land + 0.25))[0]
            rim = rs[k[0]] if len(k) else np.nan
            out.append((ph, hole, lnd, rim, land, s[k[0]] if len(k) else np.nan))
        out = np.array(out)
        th = np.radians(out[:, 0]); R = out[:, 3]; ok = ~np.isnan(R)
        X = R * np.cos(th); Y = R * np.sin(th)
        Am = np.c_[2 * X[ok], 2 * Y[ok], np.ones(ok.sum())]; sol = np.linalg.lstsq(Am, X[ok] ** 2 + Y[ok] ** 2, rcond=None)[0]
        xc, yc = sol[:2]; rc = np.sqrt(sol[2] + xc ** 2 + yc ** 2)
        # face tilt: plane fit to untouched face points r 9..13
        P = wm.vertices; w = P - cw; s_ = w @ a; r_ = np.linalg.norm(w - np.outer(s_, a), axis=1)
        k = (r_ > 9.5) & (r_ < 13) & (s_ > out[:, 4].min() + 0.2) & (s_ < out[:, 4].min() + 6)
        lab = '%s z %d' % ('R' if right else 'L', z)
        print('== %s: land s %.2f, outer rim circle fit centre (%.2f fwd, %.2f up) r %.2f -> offset %.2f mm; rim r %.2f..%.2f; rim s %.2f..%.2f' % (
            lab, np.nanmedian(out[:, 4]), xc, yc, rc, np.hypot(xc, yc), np.nanmin(R), np.nanmax(R), np.nanmin(out[:, 5]), np.nanmax(out[:, 5])))
        print('   bore opening r per angle (2.75 = round; > 2.75 = teardrop notch): max %.2f at %d deg; land edge r %.2f..%.2f' % (
            out[:, 1].max(), out[np.argmax(out[:, 1]), 0], np.nanmin(out[:, 2]), np.nanmax(out[:, 2])))
        print('   angle:  ' + ' '.join('%5d' % p for p in out[::3, 0]))
        print('   bore r: ' + ' '.join('%5.2f' % p for p in out[::3, 1]))
        print('   rim r:  ' + ' '.join('%5.2f' % p for p in out[::3, 3]))
        worst[lab] = (np.hypot(xc, yc), out[:, 1].max())
print('WORST outer-rim offset %.2f mm, WORST bore notch r %.2f' % (max(w[0] for w in worst.values()), max(w[1] for w in worst.values())))
