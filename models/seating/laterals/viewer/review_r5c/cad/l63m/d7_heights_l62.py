# l63m (release lane): D7 heights H1-H6 on the FINAL (lane 62) export. stl_l62/carriers has no carbon pins, so the tenon axis z of each carrier
# is taken from the carrier mesh itself: the z-centre of the vertices in the last 6 mm of the arm (the tenon tip, smallest |x|).
# Cross-check (independent method): the Kit PS export has the 8 pins of AR-L-L-LO / AR-R-L-LO; their mean z must match.
# Then the l15 rule (pad centre = tenon -/+ 11, pad top = centre + 40) and the pad shell check, as cad/l15/d7_heights.py.
# usage: GBG_D7_STL=<stl_l62 dir> <venv>/python l63m/d7_heights_l62.py
import os, glob, numpy as np, trimesh
H = os.path.dirname(os.path.abspath(__file__)); R = os.environ.get('GBG_D7_STL', os.path.join(H, '..', 'stl_l62')); C = os.path.join(R, 'carriers')
def mm(p): m = trimesh.load(p, force='mesh'); return m.vertices * 1000.0
def tip_z(p, depth=6.0):
    v = mm(p); ax = np.abs(v[:, 0]); sel = v[ax <= ax.min() + depth]; return 0.5 * (sel[:, 2].min() + sel[:, 2].max()), len(sel)
ten = {}
for car in ('L-L-LO', 'L-L-HI', 'L-S-LO', 'L-S-HI', 'R-L-LO', 'R-L-HI', 'R-S-LO', 'R-S-HI'):
    z, n = tip_z(os.path.join(C, f'GBG-SP-AR-{car}-r5c carrier.stl')); ten[car] = z
    print(f"  tenon z AR-{car}: {z:.2f} (tip slice, {n} vertices)")
pins = sorted(glob.glob(os.path.join(R, '*carbon pin*.stl'))); pz = [mm(p) for p in pins]
for side, sgn in (('L', 1), ('R', -1)):
    ps = [v for v in pz if np.sign(v[:, 0].mean()) == sgn]
    if ps:
        zp = np.mean([v[:, 2].mean() for v in ps])
        print(f"cross-check AR-{side}-L-LO: pins ({len(ps)}) mean z {zp:.2f} vs tip slice {ten[side + '-L-LO']:.2f}: diff {ten[side + '-L-LO'] - zp:+.2f}")
for p in sorted(glob.glob(os.path.join(R, 'GBG-SP-PD-r5c pad shell*.stl'))):
    v = mm(p); lo, hi = v[:, 2].min(), v[:, 2].max(); s = 'L' if v[:, 0].mean() > 0 else 'R'
    print(f"pad shell ({os.path.basename(p)}, x {v[:, 0].mean():+.0f}): z {lo:.2f}..{hi:.2f}, height {hi - lo:.2f}, centre {(lo + hi) / 2:.2f}; "
          f"centre - tenon(AR-{s}-L-LO) = {(lo + hi) / 2 - ten[s + '-L-LO']:+.2f} (rule -11)")
AX = {'2y P5': 240.0, '2y P50': 268.0, '5y P50': 330.0, '5y P95': 370.0}
HS = [('H1', 'L', 'LO', -1), ('H2', 'S', 'LO', -1), ('H2', 'L', 'LO', +1), ('H3', 'S', 'LO', +1), ('H4', 'S', 'HI', -1),
      ('H5', 'S', 'HI', +1), ('H5', 'L', 'HI', -1), ('H6', 'L', 'HI', +1)]
TOPDZ = [0.0, -5.2, 4.4, -10.3, 7.6]
print("\nsetting | carrier | screw | pad centre z (L / R) | pad top z | armpit window (top+25..+50) | with tilt")
win = []
for h, arm, kit, scr in HS:
    cz = [ten[f'{s}-{arm}-{kit}'] + 11.0 * scr for s in 'LR']; top = np.mean(cz) + 40.0
    win.append((h, arm, kit, scr, top + 25, top + 50))
    print(f"{h} | {arm}-{kit} | {'upper' if scr > 0 else 'lower'} | {cz[0]:.1f} / {cz[1]:.1f} | {top:.1f} | {top + 25:.1f}..{top + 50:.1f} | "
          f"{top + min(TOPDZ) + 25:.1f}..{top + max(TOPDZ) + 50:.1f}")
w = sorted((a, b) for *_, a, b in win); reach = w[0][1]; gaps = []
for a, b in w[1:]:
    if a > reach: gaps.append((reach, a))
    reach = max(reach, b)
print(f"\nunion of the 0-deg windows: {w[0][0]:.1f}..{reach:.1f}; gaps: {gaps or 'none'}")
for k, a in AX.items():
    ok = [f"{h}({arm}-{kit},{'up' if scr > 0 else 'low'})" for h, arm, kit, scr, lo, hi in win if lo <= a <= hi]
    print(f"  {k} (axilla z {a:.0f}): served by {', '.join(ok) or 'NONE'}")
# negative control: a carrier shifted +22 z must move its H settings by 22 (the instrument sees the geometry)
v = mm(os.path.join(C, 'GBG-SP-AR-L-L-LO-r5c carrier.stl')); v[:, 2] += 22.0; ax = np.abs(v[:, 0]); s = v[ax <= ax.min() + 6.0]
print(f"CTL: AR-L-L-LO shifted +22 z -> tip z {0.5 * (s[:, 2].min() + s[:, 2].max()):.2f} (expect {ten['L-L-LO'] + 22:.2f})")
