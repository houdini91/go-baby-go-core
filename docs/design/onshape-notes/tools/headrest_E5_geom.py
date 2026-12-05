# GbG headrest E v0.5: cradle with a moulded GLOVE on its back; the mast's arm slides up into it. Smoothed cradle shell.
import math, numpy as np
from manifold3d import Manifold as M
import headrest_E3_geom as E
import headrest_E4_geom as G4
from headrest_E3_geom import rbox, box, sector, ycyl, zcyl, xcyl, hexprism, rounded, place, tris
from headrest_E4_geom import rrbox, slab, stadium_y, recline, recline_pts, top_back_receiver, rods as _rods4, cross_bolts, cross_cuts, TOP_Z, SEAT_Z, SOCK_Z0, MY0, MY1, RODS, ROD_LOW, ROD_D, TH, PIV

GW, GD, GWALL = 44.0, 20.0, 5.0        # glove socket width, depth; wall
G_TOP = 0.0                            # glove socket top (cradle frame z); open at the bottom (cradle z -45)
HEIGHTS, REACH = G4.HEIGHTS, G4.REACH
R = E.R_IN

def col_top(H): return TOP_Z + 12.0 + H
def frame(n, H):
    zt = col_top(H)
    zc = zt + 56.0
    cy = 123.5 - n - E.ELL * E.PAD_R
    return zc, cy
def pad_above_seat(H, n=0):
    zc, cy = frame(n, H); return recline_pts([0, cy + E.ELL * E.PAD_R, zc + 5])[2] - SEAT_Z
def sock_y(cy):
    y0 = cy + E.ELL * (R + E.SHELL_T) + 1.0         # socket front wall = the cradle shell (+1 mm)
    return y0, y0 + GD

# ---------------- cradle with the glove ----------------
def cradle_local():
    """cradle in its own frame (axis at x=0,y=0, centre z=0), oval, smoothed shell"""
    z0, z1 = E.CR_Z
    prof = rounded([(R - E.LIP, z0), (R + E.RIM, z0), (R + E.RIM, z0 + 4), (R + E.SHELL_T, z0 + 4 + 0.01), (R + E.SHELL_T, z1 - E.RIM), (R + E.RIM, z1 - 4),
                    (R + E.RIM, z1), (R, z1), (R, z0 + 30)], 1.8)
    shell = M.revolve(prof, 160, 2 * E.SPAN).rotate([0, 0, 90 - E.SPAN])
    # round the 4 wing-tip corners (R ~16 mm along the arc): mask = full-height middle + narrowing bands near top and bottom
    rc = 16.0; dth = math.degrees(rc / (R + 8)); bands = [sector(R - E.LIP - 3, R + E.RIM + 3, -(E.SPAN - dth), E.SPAN - dth, z0 - 1, z1 + 1, r=0.01)]
    nb = 12
    for i in range(nb):
        t0 = i / nb; t1 = (i + 1) / nb
        a = E.SPAN - dth + dth * math.sqrt(max(0.0, 1 - (1 - t1) ** 2))
        bands.append(sector(R - E.LIP - 3, R + E.RIM + 3, -a, a, z0 + rc * t0 - 0.01, z1 - rc * t0 + 0.01, r=0.01))
    shell = (shell ^ M.batch_boolean(bands, 0)).scale([1, E.ELL, 1])
    m = shell
    # glove housing, blended into the back
    yb = E.ELL * (R + E.SHELL_T)
    house = rrbox(-GW / 2 - GWALL, GW / 2 + GWALL, yb - 6, yb + 1 + GD + GWALL, z0, G_TOP + GWALL + 6, 6.0)
    blend = rrbox(-44, 44, yb - 6, yb - 1, z0 + 2, G_TOP + 26, 3.0)
    m = m + M.batch_hull([house, blend])
    y0, y1 = sock_y(0.0)
    m = m - rbox(-GW / 2 - 0.2, GW / 2 + 0.2, y0 - 0.2, y1 + 0.2, z0 - 5, G_TOP, 3.0)          # the glove: open at the bottom
    for z in (-34.0, -14.0):
        m = m - xcyl(4.4, 120, -60, (y0 + y1) / 2, z)
        m = m - M.cylinder(4, 4.2, 4.2, 6).rotate([0, 90, 0]).translate([GW / 2 + GWALL - 3.0, (y0 + y1) / 2, z])     # M4 nut
        m = m - M.cylinder(4, 4.0, 4.0, 24).rotate([0, 90, 0]).translate([-GW / 2 - GWALL - 1.0, (y0 + y1) / 2, z])  # head counterbore
    # strap slots, foam fixings, button pads (circle-space features placed on the oval)
    for s_ in (1, -1):
        m = m - M.cube([4.5, 30, 28], True).translate([0, R + 2, 40]).rotate([0, 0, -s_ * 54]).scale([1, E.ELL, 1])
        m = m + place(E.mount_pad(), s_ * E.MB_ANG) - place(E.mount_pad_cuts(), s_ * E.MB_ANG)
    m = m - E.foam_fixings().scale([1, E.ELL, 1])
    m = m - M.cylinder(200, R - 0.01, R - 0.01, 160).translate([0, 0, z0 + 30]).scale([1, E.ELL, 1])
    return m
_CR = {}
def cradle(n, H):
    if "c" not in _CR: _CR["c"] = cradle_local()
    zc, cy = frame(n, H)
    return recline(_CR["c"].translate([0, cy, zc]))
def foam(n, H):
    zc, cy = frame(n, H); z0 = E.CR_Z[0]
    prof = rounded([(E.PAD_R - E.LIP, z0 + 4), (R - E.LIP + 0.6, z0 + 4), (R - 0.5, z0 + 30), (R - 0.5, E.CR_Z[1] - 4), (E.PAD_R, E.CR_Z[1] - 4), (E.PAD_R, z0 + 30)], 4.0)
    f = M.revolve(prof, 160, 2 * (E.SPAN - 2)).rotate([0, 0, 90 - E.SPAN + 2]).scale([1, E.ELL, 1])
    return recline(f.translate([0, cy, zc]))

# ---------------- mast: stem + saddle foot + flare + column + crank + arm (into the glove) ----------------
def mast(n, H):
    zt = col_top(H); zc, cy = frame(n, H)
    FOOT0, FOOT1 = TOP_Z + 2.0, TOP_Z + 9.0
    y0, y1 = sock_y(cy)
    stem = slab(56, SOCK_Z0 + 0.3, FOOT0 + 0.5)
    foot = rrbox(-56, 56, 124.8, 162.0, FOOT0, FOOT1 + 3, 5.0)
    zf = max(min(zt - 22, TOP_Z + 48), FOOT1 + 6)
    flare = M.batch_hull([slab(112, FOOT1, FOOT1 + 1, 125.5, 161.0, 8.0), slab(56, zf, zf + 1)])
    col = slab(56, zf, zt - 6) if zt - 6 - zf > 1 else M()
    arm0 = zc + E.CR_Z[0] - 10                                   # arm starts 10 mm below the cradle
    crank = M.batch_hull([slab(56, min(zt - 8, arm0 - 2), min(zt - 6, arm0 - 1)), slab(GW, arm0, arm0 + 1, y0, y1, 3.0)])
    arm = slab(GW, arm0, zc + G_TOP - 0.5, y0, y1, 3.0)
    # rounded top edge of the arm (lead-in)
    arm = arm - (slab(GW + 2, zc + G_TOP - 3, zc + G_TOP, y0 - 1, y1 + 1) - M.batch_hull([slab(GW - 3, zc + G_TOP - 0.6, zc + G_TOP - 0.5, y0 + 1.5, y1 - 1.5, 2.0), slab(GW, zc + G_TOP - 3, zc + G_TOP - 2.9, y0, y1, 3.0)]))
    m = stem + foot + flare + col + crank + arm
    if zt - 30 - (zf + 8) > 24:
        a0, a1 = zf + 8, zt - 30
        for x in (-8.0, 8.0): m = m - stadium_y(x, (a0 + a1) / 2, 7.0, a1 - a0)
    for x in (-36.0, 36.0): m = m - stadium_y(x, FOOT1 + (zf - FOOT1) * 0.38, 12.0, max(10.0, (zf - FOOT1) * 0.45))
    for z in (-34.0, -14.0): m = m - xcyl(4.4, 120, -60, (y0 + y1) / 2, zc + z)
    m = m - M.batch_boolean([zcyl(ROD_D + 0.3, zt - 9 - SOCK_Z0 + 1, x, y, SOCK_Z0 - 1) for x, y in RODS], 0)
    return recline(m) - cross_cuts(head=False)
def rods(H):
    zt = col_top(H)
    return recline(M.batch_boolean([zcyl(ROD_D, zt - 10 - ROD_LOW[(x, y)] - 1, x, y, ROD_LOW[(x, y)] + 1) for x, y in RODS], 0))
def glove_bolts(n, H):
    zc, cy = frame(n, H); y0, y1 = sock_y(cy)
    return recline(M.batch_boolean([xcyl(4, GW + 2 * GWALL, -GW / 2 - GWALL, (y0 + y1) / 2, zc + z) + xcyl(7.5, 3, -GW / 2 - GWALL - 2, (y0 + y1) / 2, zc + z) for z in (-34.0, -14.0)], 0))
def assembly(n, H):
    return dict(mast=mast(n, H), cradle=cradle(n, H), foam=foam(n, H), rods=rods(H))
def _to_here(m, n, H):
    zp3, cy3 = E.cradle_frame(0, 50); zc, cy = frame(n, H)
    return recline(m.translate([0, cy - cy3, zc - zp3]))
def button_mount(n, H, side=1, yaw=-5): return _to_here(E.button_mount(0, 50, side, yaw=yaw), n, H)
def pvc_button(n, H, side=1, yaw=-5): return _to_here(E.pvc_button(0, 50, side, yaw=yaw), n, H)
def slot_plug(n, H, side=-1):
    p = place(E.slot_plug(), E.MB_ANG).translate([0, E.cradle_frame(0, 50)[1], E.zp_of(50)])
    return _to_here(p if side > 0 else p.mirror([1, 0, 0]), n, H)

if __name__ == "__main__":
    import time; t = time.time()
    c = cradle_local(); print("cradle", c.status(), round(c.volume() / 1000, 1), "tri", c.num_tri(), round(time.time() - t, 1), "s")
    r = top_back_receiver()
    for H, n in ((0, 0), (0, 45), (0, -15), (75, 15), (125, 0)):
        A = assembly(n, H)
        print(H, n, "pad %.0f" % pad_above_seat(H, n), A["mast"].status(), round(A["mast"].volume() / 1000, 1), "mast∩chair", round((A["mast"] ^ r).volume(), 1),
              "cr∩mast", round((A["cradle"] ^ A["mast"]).volume(), 1), "cr∩chair", round((A["cradle"] ^ r).volume(), 1), "mount∩cr", round((button_mount(n, H, 1) ^ A["cradle"]).volume(), 1))
