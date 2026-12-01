# lane 17: the FS arm path (armPath / armAt / armCentre, 22 x 31 -> 30 rounded section R10.5) rebuilt locally as a point cloud,
# with a delayed vertical S-curve (hold z until u0, then the S over [u0, L]), vs the left arm rest: min distance per variant.
# Validated against the exported carrier: u0 = 0 must reproduce the as-built arm's min distance (7.52 L-LO / 11.69 S-LO).
import sys, math, numpy as np, trimesh
P0 = np.array([131.3, 80.7]); AXH = np.array([0.79577626, 0.60559074]); TH = np.array([-0.6083053, 0.79370313]); D_SHIFT = 2.0
def Q(d, t, z): xy = P0 + (d + D_SHIFT) * AXH + t * TH; return np.array([xy[0], xy[1], z])
DC, TAPER_T, YEND, GROW, ARM_W, ARM_H, ARM_H_END, ARM_R, C = 9.4, -14.0, 35.0, 3.0, 22.0, 31.0, 30.0, 10.5, 227.0
def path(zp, u0=0.0):
    st = Q(DC, TAPER_T, C); h0 = -TH; th0 = math.atan2(h0[1], h0[0])
    R = (YEND - st[1]) / (math.sin(th0 - math.pi / 2) - 1); Cc = st[:2] + R * np.array([math.cos(th0 - math.pi / 2), math.sin(th0 - math.pi / 2)])
    L = R * (th0 + math.pi); dz = zp - C; Lv = L - u0
    thv = 2 * math.atan(abs(dz) / Lv); Rv = Lv / (2 * math.sin(thv))
    def at(u):
        if u < 0: return np.array([st[0] + h0[0] * u, st[1] + h0[1] * u, C]), np.array([h0[0], h0[1], 0])
        th = th0 - u / R; x, y = Cc + R * np.array([math.cos(th + math.pi / 2), math.sin(th + math.pi / 2)])
        v = max(0.0, u - u0)
        if v <= Lv / 2: ph = math.asin(min(v / Rv, 1)); zz = Rv * (1 - math.cos(ph)); sl = math.tan(ph)
        else: ph = math.asin(min((Lv - v) / Rv, 1)); zz = abs(dz) - Rv * (1 - math.cos(ph)); sl = math.tan(ph)
        s = -1 if dz < 0 else 1
        t = np.array([math.cos(th), math.sin(th), s * sl]); return np.array([x, y, C + s * zz]), t / np.linalg.norm(t)
    return at, L, Cc
def cloud(zp, u0=0.0, n=120):
    at, L, Cc = path(zp, u0); pts = []
    for i, u in enumerate(np.linspace(-5, L, n)):
        p, t = at(u); inw = np.r_[Cc - p[:2], 0]; inw /= np.linalg.norm(inw); c = p + inw * GROW
        h = ARM_H if u <= 3 * L / 6 else ARM_H_END
        side = np.cross(t, [0, 0, 1.0]); side /= np.linalg.norm(side); up = np.cross(side, t)
        for a in np.linspace(0, 2 * math.pi, 48, endpoint=False):
            # rounded rectangle ARM_W x h, corner R: superellipse-ish sampling
            cx, cy = math.cos(a), math.sin(a); hw, hh = ARM_W / 2, h / 2
            px = np.sign(cx) * min(hw, abs(cx) * 1e3); py = np.sign(cy) * min(hh, abs(cy) * 1e3)
            k = min(hw / max(abs(cx), 1e-9), hh / max(abs(cy), 1e-9)); px, py = cx * k, cy * k
            dx, dy = abs(px) - (hw - ARM_R), abs(py) - (hh - ARM_R)
            if dx > 0 and dy > 0:
                r = math.hypot(dx, dy); px = np.sign(px) * (hw - ARM_R + dx * ARM_R / r); py = np.sign(py) * (hh - ARM_R + dy * ARM_R / r)
            pts.append(c + side * px + up * py)
    return np.array(pts)
if __name__ == '__main__':
    ar = trimesh.load(sys.argv[1] + '/left_arm_rest.stl'); ar.apply_scale(1000); pq = trimesh.proximity.ProximityQuery(ar)
    for nm, zp in (('L-LO', 183.0), ('S-LO', 205.0)):
        for u0 in (0.0, 4.0, 8.0, 10.0, 12.0):
            at, L, _ = path(zp, u0)
            if abs(zp - C) > L - u0: print(nm, u0, 'drop > remaining length'); continue
            p = cloud(zp, u0); cl, d, _ = pq.on_surface(p); i = d.argmin()
            print(f"{nm} u0 {u0:4.1f} (L {L:.1f}): min {d.min():6.2f} at {p[i].round(1)} (arm rest {cl[i].round(1)})")
