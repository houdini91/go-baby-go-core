"""Seated child CG, ages 2-5, P5/P50/P95, in the CHAIR frame (mm, Z up, -Y front).  ESTIMATE.
Inputs (sources in chair_facts.md):
  weight, stature : CDC 2000 growth charts wtage.csv / statage.csv (copies here), sexes averaged, ages 24.5/36.5/48.5/60.5 mo
  sitting height  : stature x SH/H ratio (Fredriks 2005 trend), cross-checked vs Snyder 1977 (NIST AnthroKids)
  buttock-knee    : Snyder 1977 via docs/design/onshape-notes/research/anthro_calc.py (BKL table)
  segment masses  : child proportions after Jensen 1986/1989 + Schneider & Zernicke 1992 (adult: de Leva 1996), +-2 pp
Posture: upright, back on the backrest (front plane y = 90 + 0.0875 z), buttocks on the bare seat z 20,
thighs on the pan, shanks forward/down to the car's pedals/floor.
"""
import csv, json, os
HERE = os.path.dirname(os.path.abspath(__file__))
SEAT = 20.0
def back_y(z): return 90.0 + 0.0875 * z

def cdc(fn, mo):
    rows = [r for r in csv.DictReader(open(f"{HERE}/{fn}")) if r["Agemos"] and float(r["Agemos"]) == mo]
    return {p: sum(float(r[p]) for r in rows) / len(rows) for p in ("P5", "P50", "P95")}

AGES = {2: 24.5, 3: 36.5, 4: 48.5, 5: 60.5}
SHR = {2: 0.575, 3: 0.565, 4: 0.558, 5: 0.552}                       # sitting height / stature
BKL = {2: (250, 272, 298), 3: (278, 300, 330), 4: (299, 327, 364), 5: (317, 350, 382)}  # Snyder 1977
#        head+neck trunk arms(2) thighs(2) shank+foot(2)
FRAC = {2: (0.190, 0.470, 0.100, 0.150, 0.090),
        3: (0.175, 0.470, 0.100, 0.160, 0.095),
        4: (0.160, 0.470, 0.100, 0.170, 0.100),
        5: (0.150, 0.465, 0.100, 0.180, 0.105)}

res = {}
for a, mo in AGES.items():
    W = cdc("cdc_wtage.csv", mo); H = cdc("statage.csv", mo)
    for i, p in enumerate(("P5", "P50", "P95")):
        sh = H[p] * 10 * SHR[a]; S = 0.60 * sh; bkl = BKL[a][i]; pop = 0.44 * sh
        hh = 0.32 * sh                                                 # head height vertex-chin
        seg = {}
        z = SEAT + sh - 0.45 * hh;           seg["head"] = (back_y(z) - (0.5 * 0.31 * sh + 20), z)
        z = SEAT + 0.42 * S;                 seg["trunk"] = (back_y(z) - 0.5 * 0.24 * sh, z)
        z = SEAT + 0.62 * S;                 seg["arms"] = (back_y(z) - 0.30 * sh, z)
        z = SEAT + 0.06 * sh;                seg["thighs"] = (back_y(SEAT) - 10 - 0.55 * bkl, z)
        z = SEAT - 0.02 * sh;                seg["shanks_feet"] = (back_y(SEAT) - 10 - bkl - 0.45 * pop, z)
        f = FRAC[a]; names = list(seg)
        m = W[p]
        def cg(sel):
            ws = [f[names.index(k)] for k in sel]
            y = sum(w * seg[k][0] for w, k in zip(ws, sel)) / sum(ws)
            z = sum(w * seg[k][1] for w, k in zip(ws, sel)) / sum(ws)
            return round(y), round(z), round(m * sum(ws), 1)
        wy, wz, wm = cg(names)
        sy, sz, sm = cg(names[:4])
        res[f"{a}y {p}"] = {"weight_kg": round(m, 1), "stature_mm": round(H[p] * 10), "sitting_height_mm": round(sh),
                            "whole_body_cg_yz": [wy, wz], "cg_height_above_seat": wz - SEAT,
                            "cg_fwd_of_backrest_at_that_z": round(back_y(wz) - wy),
                            "on_seat_load_excl_shanks": {"kg": sm, "cg_yz": [sy, sz]},
                            "segments_yz": {k: [round(v[0]), round(v[1])] for k, v in seg.items()}}
json.dump(res, open(f"{HERE}/child_cg.json", "w"), indent=1)
for k, v in res.items():
    print(k, v["weight_kg"], "kg SH", v["sitting_height_mm"], "CG yz", v["whole_body_cg_yz"], "h", v["cg_height_above_seat"],
          "fwd", v["cg_fwd_of_backrest_at_that_z"], "| on-seat", v["on_seat_load_excl_shanks"])
