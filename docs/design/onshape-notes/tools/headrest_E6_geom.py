# GbG headrest E v0.6 = v0.4.2 architecture, made to read as ONE piece when assembled:
# the cradle back has a recessed pocket between the rims with a flush, thickened surround; the yoke nests in it flush
# (outer face = rim radius) and tucks under the top rim; the mast web flows straight into it.
import math, numpy as np
from manifold3d import Manifold as M
import headrest_E3_geom as E
import headrest_E4_geom as G4
from headrest_E3_geom import rounded, sector, place, tris
from headrest_E4_geom import round_sector, recline, recline_pts, top_back_receiver, cross_bolts, frame, pad_above_seat, HEIGHTS, REACH, rods

R = E.R_IN
E.YOKE_T = E.RIM - E.SHELL_T - 0.3          # yoke outer face = rim radius -> flush
G4.YK_Z = (E.CR_Z[0] + 4.3, E.CR_Z[1] - 3.0)  # fills between the rims; conformed to the top rim below
SUR_A = E.YOKE_A + 12.0                     # flush surround reaches 12 deg past the yoke ends

def cradle_profile(off=0.0):
    z0, z1 = E.CR_Z
    p = rounded([(R - E.LIP, z0), (R + E.RIM, z0), (R + E.RIM, z0 + 4), (R + E.SHELL_T, z0 + 4 + 0.01), (R + E.SHELL_T, z1 - E.RIM), (R + E.RIM, z1 - 4),
                 (R + E.RIM, z1), (R, z1), (R, z0 + 30)], 1.6)
    return p.offset(off, __import__("manifold3d").JoinType.Round) if off else p
def keepout_local(off=0.3):
    """the cradle's own volume (+clearance), in the E3 cradle frame, for cutting the yoke to fit"""
    zp3, cy3 = E.cradle_frame(0, 50)
    k = M.revolve(cradle_profile(off), 160, 2 * E.SPAN + 4).rotate([0, 0, 90 - E.SPAN - 2]).scale([1, E.ELL, 1])
    return k.translate([0, cy3, zp3])

def cradle(n, H):
    zp3, cy3 = E.cradle_frame(0, 50)
    base = G4.cradle(n, H)
    z0 = E.CR_Z[0] + 4.0; z1 = E.CR_Z[1] - E.RIM + 2.0
    surround = round_sector(R + E.SHELL_T - 0.5, R + E.RIM, -SUR_A, SUR_A, z0, z1, rr=2.0).scale([1, E.ELL, 1]).translate([0, cy3, zp3])
    surround = surround - keepout_local(0.0) if False else surround
    R0 = R + E.SHELL_T
    pocket = round_sector(R0 - 0.3, R0 + E.YOKE_T + 0.9, -E.YOKE_A - 0.5, E.YOKE_A + 0.5, G4.YK_Z[0] - 0.4, z1 + 30, rr=3.0)
    pocket = pocket + round_sector(R0 - 0.3, R + E.RIM + 2, -E.YOKE_A - 0.5, E.YOKE_A + 0.5, G4.YK_Z[0] - 0.4, z1 + 30, rr=3.0)
    pocket = pocket.scale([1, E.ELL, 1]).translate([0, cy3, zp3])
    add = G4._to_here(surround - pocket, n, H)
    return base + add
def mast(n, H):
    m = G4.mast(n, H)
    return m - G4._to_here(keepout_local(0.3), n, H)
def foam(n, H): return G4.foam(n, H)
def button_mount(n, H, side=1, yaw=-5): return G4.button_mount(n, H, side, yaw)
def pvc_button(n, H, side=1, yaw=-5): return G4.pvc_button(n, H, side, yaw)
def yoke_bolts(n, H): return G4.yoke_bolts(n, H)
def slot_plug(n, H, side=-1):
    p = place(E.slot_plug(), E.MB_ANG).translate([0, E.cradle_frame(0, 50)[1], E.zp_of(50)])
    return G4._to_here(p if side > 0 else p.mirror([1, 0, 0]), n, H)
def assembly(n, H):
    return dict(mast=mast(n, H), cradle=cradle(n, H), foam=foam(n, H), rods=rods(H))

if __name__ == "__main__":
    r = top_back_receiver()
    for H, n in ((0, 0), (0, 45), (0, -15), (75, 15), (125, 0)):
        A = assembly(n, H)
        print(H, n, A["mast"].status(), A["cradle"].status(), round(A["mast"].volume() / 1000, 1), round(A["cradle"].volume() / 1000, 1),
              "mast∩chair", round((A["mast"] ^ r).volume(), 1), "cr∩mast", round((A["cradle"] ^ A["mast"]).volume(), 1), "cr∩chair", round((A["cradle"] ^ r).volume(), 1),
              "mount∩cr", round((button_mount(n, H, 1) ^ A["cradle"]).volume(), 1))
    print("wing (surround to 50 deg): 250 N @45 mm %.1f MPa" % E.wing_check(250, 45))
