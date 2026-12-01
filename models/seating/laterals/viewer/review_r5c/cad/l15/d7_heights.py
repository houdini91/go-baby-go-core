# lane 15 D7: pad top 25-50 mm below the armpit for H1-H6, on the AS-BUILT r5c carriers.
# Tenon axis z per carrier = the mean z of its 4 carbon pins (cad/stl/carriers, FS 73e0d65 export); pad centre = tenon z -/+ 11
# (PAD_OFF, lower / upper pad screw); the review export's pad shell (L-L-LO, lower screw) checks that rule: its z extent centre
# must be tenon z - 11 and its height 80. Children and the rule as ROUND5_PLAN 2.6 / 3.4 and viewer/review_r5/ranges/ranges.py
# (seat z 20; sitting axilla above the seat 2y P5 220, 2y P50 248, 5y P50 310, 5y P95 350 -> axilla z 240/268/330/370);
# tilt moves the pad top by top_dz (ranges.py TILT: +-8 deg -5.2/+4.4, +-15 deg -10.3/+7.6).
# usage: [GBG_D7_STL=<export dir>] <venv>/python l15/d7_heights.py
import os, glob, numpy as np, trimesh
H = os.path.dirname(os.path.abspath(__file__)); R = os.environ.get('GBG_D7_STL', os.path.join(H, '..', 'stl')); C = os.path.join(R, 'carriers')   # GBG_D7_STL: an export dir with carriers/ (l63m: cad/stl_l62)
def z_of(p): m = trimesh.load(p, force='mesh'); return m.bounds[:, 2] * 1000.0
ten = {}
for car in ('L-L-LO', 'L-L-HI', 'L-S-LO', 'L-S-HI', 'R-L-LO', 'R-L-HI', 'R-S-LO', 'R-S-HI'):
    pins = glob.glob(os.path.join(C, f'*carbon pin*(AR-{car})*.stl')); assert len(pins) == 4, (car, len(pins))
    ten[car] = np.mean([z_of(p).mean() for p in pins])
pad = z_of(os.path.join(R, 'GBG-SP-PD-r5c pad shell.stl'))
print(f"review pad shell (AR-L-L-LO, lower screw): z {pad[0]:.2f}..{pad[1]:.2f}, height {pad[1] - pad[0]:.2f}, centre {pad.mean():.2f}; "
      f"tenon L-L-LO {ten['L-L-LO']:.2f} -> centre - tenon = {pad.mean() - ten['L-L-LO']:+.2f} (rule -11)")
for k, v in ten.items(): print(f"  tenon z AR-{k}: {v:.2f}")
AX = {'2y P5': 240.0, '2y P50': 268.0, '5y P50': 330.0, '5y P95': 370.0}
HS = [('H1', 'L', 'LO', -1), ('H2', 'S', 'LO', -1), ('H2', 'L', 'LO', +1), ('H3', 'S', 'LO', +1), ('H4', 'S', 'HI', -1),
      ('H5', 'S', 'HI', +1), ('H5', 'L', 'HI', -1), ('H6', 'L', 'HI', +1)]
TOPDZ = {'0': 0.0, 'in8': -5.2, 'out8': 4.4, 'in15': -10.3, 'out15': 7.6}
print("\nsetting | carrier | screw | pad centre z (L / R) | pad top z | serves armpit z (top + 25 .. + 50) | with tilt (all 5 angles)")
cover = []
for h, arm, kit, scr in HS:
    cz = [ten[f'{s}-{arm}-{kit}'] + 11.0 * scr for s in 'LR']; top = np.mean(cz) + 40.0
    lo, hi = top + 25, top + 50; tl = min(top + d for d in TOPDZ.values()) + 25; th = max(top + d for d in TOPDZ.values()) + 50
    cover.append((lo, hi))
    print(f"{h} | {arm}-{kit} | {'upper' if scr > 0 else 'lower'} | {cz[0]:.1f} / {cz[1]:.1f} | {top:.1f} | {lo:.1f}..{hi:.1f} | {tl:.1f}..{th:.1f}")
cover.sort(); gaps = []; reach = cover[0][1]
for lo, hi in cover[1:]:
    if lo > reach: gaps.append((reach, lo))
    reach = max(reach, hi)
print(f"\nunion of the 0-deg windows: {cover[0][0]:.1f}..{reach:.1f}; gaps: {gaps if gaps else 'none'}")
for k, a in AX.items():
    ok = [f"{h}({arm}-{kit},{'up' if scr > 0 else 'low'})" for (h, arm, kit, scr), (lo, hi) in zip(HS, [(np.mean([ten[f'{s}-{arm}-{kit}'] + 11 * scr for s in 'LR']) + 65, np.mean([ten[f'{s}-{arm}-{kit}'] + 11 * scr for s in 'LR']) + 90) for (_, arm, kit, scr) in HS]) if lo <= a <= hi]
    print(f"  {k} (axilla z {a:.0f}): served by {', '.join(ok) if ok else 'NONE'}")
