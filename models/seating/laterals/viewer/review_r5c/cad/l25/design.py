# lane 25: the CHOSEN direct-press layout, forces (rigid one-piece slider, LP from l25/direct.py with this layout's contacts).
# Slider (ONE printed part, moves along -d' = square to the socket wall, prints on a z face):
#   cap: t' -29.0..-15.0, top = the faired patch surface (d' 19.5 over t' -25.7..-15, blending into the flat face forward);
#   skirt (spring housing + hard stop): t' -29.0..-21.0 under the cap, bottom d' 10.4 latched (-> 1.5 = the seat floor at the stop);
#   bar: t' -21.0..-2.0, d' 12.9..19.2 latched (12.9 - 8.9 = 4.0 > plug floor 3.7 at the stop);
#   bolt: t' -2.0..8.8, d' 12.9..27.85 latched (E8: 8 into the pocket past the wall 19.85, tip clearance 0.35).
# Spring under the cap (axis t' -25.0, parallel to the bolt), seat d' 1.5 -> cap underside 18.0: L latched 16.5.
# usage: <py> l25/design.py
import sys, os, numpy as np
from scipy.optimize import linprog
REL, STOP = 8.3, 8.9
SPRINGS = {   # name: k, free, solid, latched L
    'NEW OD 6 x 0.5 x 25 (8 active, k ~0.46)': (0.46, 25.0, 5.0, 16.5),
    'NEW, k -30 %': (0.46 * 0.7, 25.0, 5.0, 16.5),
    'NEW, k +30 %': (0.46 * 1.3, 25.0, 5.0, 16.5),
    'OLD 0.6 x 16 (k 1.18), L 15.25 (1 mm margin)': (1.18, 16.0, 5.35, 15.25),
}
TS = -25.0; TB = (-22.0, -27.0, -17.0)          # spring axis; thumb at the cap centre and +-5
LOW = 10.4
def contacts():
    C = []
    for d in np.linspace(LOW, 17.5, 5): C.append((-29.0, d, +1.0))          # skirt front face (head wall in front)
    for d in np.linspace(LOW, 18.0, 5): C.append((-21.0, d, -1.0))          # skirt rear face (neck wall behind, d' < 19.5)
    for d in np.linspace(12.9, 19.2, 5): C.append((8.8, d, -1.0))           # bolt rear face (plug tip wall)
    for d in np.linspace(12.9, 19.2, 5): C.append((-2.0, d, +1.0)) if False else None
    return C
def solve(mode, mu, S, ts=TS, tb=-22.0, lead=(7.5, 26.5)):
    C = contacts(); n = len(C); fr = +1.0 if mode in ('press', 'insert') else -1.0
    A = np.zeros((3, n + 1))
    for i, (t, d, nt) in enumerate(C): A[:, i + 1] = [nt, fr * mu, t * fr * mu - d * nt]
    if mode in ('press', 'return'): A[:, 0] = [0.0, -1.0, -tb]
    else:
        f = np.array([-0.5 - 0.866 * mu, -0.866 + 0.5 * mu]); t, d = lead; A[:, 0] = [f[0], f[1], t * f[1] - d * f[0]]
    b = -np.array([0.0, S, ts * S]); c = np.zeros(n + 1); c[0] = -1.0 if mode == 'return' else 1.0
    r = linprog(c, A_eq=A, b_eq=b, bounds=[(0, None)] * (n + 1), method='highs')
    if r.status != 0: return None
    return r.x[0] * (0.5 + 0.866 * mu) if mode == 'insert' else r.x[0]
f = lambda v: '   JAM' if v is None else f"{v:6.2f}"
print("spring                                         pre    rel   stop margin | press mu.2 (thumb -22/-27/-17)  mu.3 | return mu.3 | insert mu.2 mu.3")
for nm, (k, fr_, so, L) in SPRINGS.items():
    pre, rel, stp, mg = k * (fr_ - L), k * (fr_ - L + REL), k * (fr_ - L + STOP), L - STOP - so
    p2 = [solve('press', .2, rel, tb=t) for t in TB]; p3 = max((solve('press', .3, rel, tb=t) or 99) for t in TB)
    r3 = min((solve('return', .3, pre, tb=t) or -1) for t in TB)
    print(f"{nm:44s} {pre:5.2f} {rel:6.2f} {stp:6.2f} {mg:5.2f} | {'/'.join(f(x) for x in p2)}  {p3:6.2f} | {r3:6.2f}      | {f(solve('insert', .2, rel))} {f(solve('insert', .3, rel))}")
print("CONTROL: mu 0, thumb on the spring line -> press = spring, return = spring:", f(solve('press', 0, 10.0, tb=TS)), f(solve('return', 0, 1.0, tb=TS)))
# 50 N forced press: (a) free: lands on the stop (skirt bottom on the seat floor) after 8.9; (b) bolt JAMMED in the pocket (child load):
# the bar is a cantilever from the bolt to the thumb: M = 50 x (bolt front t' -2.0 - thumb t' -22.0)
M = 50.0 * 20.0; b_z, h_d = 27.0, 19.2 - 12.9; W = b_z * h_d ** 2 / 6
print(f"50 N, bolt jammed: bar t' -21..-2, section {h_d:.1f} (d') x {b_z:.0f} (z): M {M:.0f} Nmm, W {W:.0f} mm3, sigma {M/W:.1f} MPa (in the layer plane when printed on a z face; 2 x the 18 MPa cross-layer allowable = 9)")
A_stop = 8.0 * 24.0 - np.pi * 3.25 ** 2
print(f"50 N on the stop: skirt bottom ring {A_stop:.0f} mm2 -> {50/A_stop:.2f} MPa bearing; spring at the stop L {16.5-STOP:.1f} (solid 5.0)")
print("held by shape: bolt bearing faces normal t' (pull) and z; travel along d' -> 0 N along the travel at any mu (0.05 holds); a +d' load on the plug moves it to the wall, the slider top is recessed 0.3 below the plug face (19.2 vs 19.5) so the wall never presses it")
