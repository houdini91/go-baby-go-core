# Fix candidate: drop the beak; hang a TOOTH from the socket ceiling (wing) and cut its swept path (phase B, plug frame) as a
# recess in the plug top. Check that the beak-less plug passes the tooth in phase A for every sh, and size the recess.
#   /home/mikey/go-baby-go-core/models/seating/laterals/viewer/.venv/bin/python beak_fix_tooth.py
import sys, json, math, numpy as np
exec(open('beak_path.py').read().split("out = {")[0])
plug_nb = plug - box(-30, 40, 9.0, 40, 299.0, 330)                  # the mock plug without its beak
res = {}
for drop in (3.0, 4.0, 5.0):
    tooth = box(0.5, 13.5, 3.0, 9.0, 300.3 - drop, 302.0)          # 13 wide (d'), t' 3-9, hangs `drop` below the ceiling (300.3)
    A = [dict(sh=sh, clash_mm3=round((pose(plug_nb, PHI0, sh) ^ tooth).volume(), 2)) for sh in (40, 30, 25, 20, 16, 14, 12)]
    # recess = tooth's path in the plug frame over phase B (+0.3): its depth into the plug top and its t' extent at the seat
    Bv = []; worst_depth = 0.0
    for k in np.linspace(0, 1, 11):
        phi, sh = PHI0 * (1 - k), S_CAM * (1 - k)
        x = pose(plug_nb, phi, sh) ^ tooth
        v = x.volume(); bb = x.bounding_box() if v > 0.01 else None
        Bv.append(dict(phi=round(phi, 1), sh=round(sh, 1), overlap_mm3=round(v, 1), box=[round(q, 1) for q in bb] if bb else None))
    res[f'tooth {drop} mm'] = dict(phase_A=A, phase_B_overlap_needing_recess=Bv)
print(json.dumps(res, indent=1)); json.dump(res, open('beak_fix_tooth.json', 'w'), indent=1)
