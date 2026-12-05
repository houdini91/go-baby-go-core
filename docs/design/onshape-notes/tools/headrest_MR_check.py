import sys, numpy as np
import headrest_M_mast as MM, headrest_MB_base as B, headrest_MB_strength as BS
from manifold3d import Manifold as M
v = MM.RVAR; sh = MM.receiver_shell()
g = MM.rrbox(MM.PLUG[0] - 3.2, MM.PLUG[1] + 3.2, MM.PLUG[2] - 3.2, MM.PLUG[3] + 3.2, MM.SOCK_Z0, MM.TOP - 0.1, 6)
breach = (g - sh - MM.top_back_local()).volume()
rc = B.chair("B1"); tb = MM.top_back_local()
extra = rc - tb
bb = extra.bounding_box()
out = dict(var=v, wall3_breach=round(breach, 1), proud=round(bb[4] - 144.0, 1), lowest_z=round(bb[2], 0), recv_cm3=round(extra.volume() / 1000, 1))
for H in (0, 100):
    m = B.mast("B1", 0, H, True); p = MM.pad(0, H)
    out[f"H{H}"] = dict(chair=round((m ^ rc).volume(), 1), pad=round((m ^ p).volume(), 1), foam=round((m ^ MM.foam(0, H)).volume(), 1),
        rods_out=round((MM.rods(0, H) - (m + MM.rod_holes(0, H))).volume(), 1), bolts=round((MM.bolts() ^ m).volume() + (MM.bolts() ^ rc).volume(), 1),
        lift=round((m.translate([0, 0, 60]) ^ rc).volume() + (m.translate([0, 0, 20]) ^ rc).volume(), 1), over_air=round((m.slice(MM.TOP + 0.8) - (rc.slice(MM.TOP - 0.6) + MM.socket().slice(MM.TOP - 0.6))).area()))
r = BS.run("B1", 100, True); out["SF100"] = round(r["SF"], 2); out["plugMPa"] = round(r["plug"], 1); out["flex100"] = round(r["defl"], 2); out["backup"] = round(r["backup_SF"], 1); out["sock_MPa"] = round(r["bolt_N"], 1)
out["SF_plug"] = round(40 / r["plug"], 2) if r["plug"] else None
print(out, flush=True)
