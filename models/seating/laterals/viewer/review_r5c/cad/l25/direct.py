# lane 25: direct press, button on a d'-normal patch, button + bolt + bar as ONE rigid slider moving along -d' (square to the wall).
# PART A: spring arithmetic, independent of the transmission (the lead's question: 'the spring returns both directly').
# PART B: the slider as a rigid body in the (t', d') plane: the thumb presses at the button line, the spring(s) push at their own line,
#   the lip pushes the bolt's 30 deg lead-in on insertion. Guide contacts = candidate points on the slider's t'-facing end faces
#   (normal along t', N >= 0), Coulomb friction mu N along d' opposing the motion. Solved as an LP (scipy linprog): the MOST
#   FAVOURABLE contact set (a best case for the design: real clearance picks one set, never a better one).
#   press  = min P to move the slider down (bolt to the release point, spring at REL);
#   return = max outward force the slider can push back on the thumb at the latched position (spring at preload), mu 0.3;
#   insert = min insertion force on the plug from the lead-in contact at REL (mu on the lead-in face too), mu 0.2 / 0.3.
# Geometry (l25/measure_8cb5.log, 8cb5 = 9f8f): button cap t' -26.0..-15.0 (x = 165 at d' 19.5 meets t' -26.5; mouth -14.27),
#   crown d' 19.5; bolt t' -2.0..9.1 (pocket -2.2..9.3), latched d' 13.0..27.85; head child-side face d' -2.4 -> spring seat -1.2.
#   Guide faces: slider front face t' -26.0 over d' [LOW, 19.5]; skirt rear face t' -15.0 below the bar d' [LOW, 12.3] (a rib);
#   bolt rear face t' 9.1 over d' [13.0, 19.5] (plug tip wall); bar d' 12.6..19.2 latched (stays inside the plug at the stop);
#   LOW = lowest latched slider point in the head = -1.2 + 8.9 (stop) + 0.3 = 8.0. Couple lever available <= 19.5 - 8.0 = 11.5.
# usage: <py> l25/direct.py
import numpy as np
from scipy.optimize import linprog
REL, STOP = 8.3, 8.9
def spring(k, free, solid, L, n_par=1):
    return dict(pre=n_par * k * (free - L), rel=n_par * k * (free - L + REL), stop=n_par * k * (free - L + STOP), margin=L - STOP - solid)
print("PART A -- spring arithmetic (no transmission losses): stroke to release 8.3, to the stop 8.9, margin to solid >= 1")
K, FREE, SOLID = 1.18, 16.0, 5.35
Lmin = SOLID + 1.0 + STOP
s = spring(K, FREE, SOLID, Lmin)
print(f"  one 0.6x16 (k 1.18): latched L >= {Lmin:.2f} -> preload <= {s['pre']:.3f} N, at release {s['rel']:.2f}, at the stop {s['stop']:.2f}")
print(f"    => return <= {s['pre']:.3f} N < 1.5 for ANY layout (direct or linked): the limit is the spring's own travel (free - solid = {FREE-SOLID:.2f}) vs the stroke {STOP} + 1 margin")
for nm, k, fr, so, n in (("2 in PARALLEL", K, FREE, SOLID, 2), ("2 in SERIES", K / 2, 2 * FREE, 2 * SOLID, 1)):
    L = so + 1.0 + STOP; a = spring(k, fr, so, L, n)
    print(f"  {nm}: L >= {L:.2f}: preload {a['pre']:.2f}, at release {a['rel']:.2f}, at the stop {a['stop']:.2f}")
print("  2 in SERIES, room for press <= 12 (losses 5 %): L >= " + f"{2*FREE + REL - 11.4 / (K/2):.2f}" + "; return 1.6: L <= " + f"{2*FREE - 1.6/(K/2):.2f}")
for L in (19.2, 20.6, 21.8, 22.6, 25.0):
    a = spring(K / 2, 2 * FREE, 2 * SOLID, L); print(f"    series at L {L:5.2f}: preload {a['pre']:5.2f}, release {a['rel']:5.2f}, stop {a['stop']:5.2f}, margin {a['margin']:5.2f}")

print("\nPART B -- rigid one-piece slider (LP, best contact set)")
LOW = -1.2 + STOP + 0.3
def contacts(low=LOW):
    C = []
    for d in np.linspace(low, 19.5, 6): C.append((-26.0, d, +1.0))          # front face: wall in front pushes +t'
    for d in np.linspace(13.0, 19.5, 6): C.append((9.1, d, -1.0))           # bolt rear face: plug tip wall pushes -t'
    for d in np.linspace(low, 12.3, 6): C.append((-15.0, d, -1.0))          # skirt rear face below the bar: rib behind pushes -t'
    return C
def solve(mode, mu, springs, tb=-20.5, low=LOW, lead=(8.0, 26.5)):
    # unknowns x = [drive, N_1..N_n]; equalities: Ft, Fd, M (about origin). motion: down (press, insert) or up (return)
    C = contacts(low); n = len(C)
    fr = +1.0 if mode in ('press', 'insert') else -1.0              # friction on slider along d' (opposes the motion)
    A = np.zeros((3, n + 1)); b = np.zeros(3)
    for i, (t, d, nt) in enumerate(C):
        Ft, Fd = nt, fr * mu
        A[0, i + 1] = Ft; A[1, i + 1] = Fd; A[2, i + 1] = t * Fd - d * Ft
    Sfix = np.zeros(3)
    for (ts, F) in springs:                                         # spring pushes +d' at t' ts
        Sfix += [0.0, F, ts * F]
    if mode == 'press':   # drive P along -d' at the button
        A[:, 0] = [0.0, -1.0, tb * -1.0]
    elif mode == 'return':  # the thumb resists with H along -d' at the button; maximise H
        A[:, 0] = [0.0, -1.0, -tb]
    else:  # insert: lead-in normal force Nw on the bolt's rear-top corner
        f = np.array([-0.5 - 0.866 * mu, -0.866 + 0.5 * mu]); t, d = lead
        A[:, 0] = [f[0], f[1], t * f[1] - d * f[0]]
    b = -Sfix
    c = np.zeros(n + 1); c[0] = 1.0 if mode != 'return' else -1.0
    r = linprog(c, A_eq=A, b_eq=b, bounds=[(0, None)] * (n + 1), method='highs')
    if r.status != 0: return None
    x = r.x[0]
    return x * (0.5 + 0.866 * mu) if mode == 'insert' else x
def fmt(v): return '  JAM/none' if v is None else f"{v:9.2f}"
cases = []
s1 = spring(K, FREE, SOLID, Lmin); s2 = spring(K / 2, 2 * FREE, 2 * SOLID, 22.6)
BOLT_TS, BUT_TS = 3.55, -20.5
cases.append(("1 x 0.6x16 ON THE BOLT axis (L 15.25)", [(BOLT_TS, 1.0)], s1))
cases.append(("1 x 0.6x16 under the BUTTON (L 15.25)", [(BUT_TS, 1.0)], s1))
cases.append(("2 x 0.6x16 in SERIES in the bolt (L 22.6)", [(BOLT_TS, 1.0)], s2))
print(f"  offset button line t' {BUT_TS} -> bolt line t' {BOLT_TS}: e = {BOLT_TS - BUT_TS:.2f} mm; guide couple lever <= {19.5 - LOW:.2f}")
print(f"  {'case':46s} {'press mu.2':>10s} {'press mu.3':>10s} {'ret mu.3':>9s} {'ins mu.2':>9s} {'ins mu.3':>9s}   (spring pre / rel)")
for nm, sp, s in cases:
    def S(F): return [(t, F * w) for t, w in sp]
    p2 = solve('press', .2, S(s['rel'])); p3 = solve('press', .3, S(s['rel'])); r3 = solve('return', .3, S(s['pre']))
    i2 = solve('insert', .2, S(s['rel'])); i3 = solve('insert', .3, S(s['rel']))
    print(f"  {nm:46s} {fmt(p2)} {fmt(p3)} {fmt(r3)} {fmt(i2)} {fmt(i3)}   ({s['pre']:.2f} / {s['rel']:.2f})")
print("  CONTROL (instrument): spring on the BUTTON line, mu 0 -> press = spring, return = spring:",
      fmt(solve('press', 0.0, [(BUT_TS, 10.0)])), fmt(solve('return', 0.0, [(BUT_TS, 1.0)])))
print("  CONTROL: spring on the button line, mu 0.2 -> press = spring exactly (no couple):", fmt(solve('press', 0.2, [(BUT_TS, 10.0)])))
print("  sensitivity, 2 x series in the bolt, press mu 0.2 at e (button line moved) x skirt bottom (lever = 19.5 - low):")
for e in (24.05, 18.0, 12.0, 6.0, 0.0):
    row = []
    for low in (8.0, 4.0, 0.0):
        row.append(f"lever {19.5-low:4.1f}: {fmt(solve('press', .2, [(BOLT_TS, s2['rel'])], tb=BOLT_TS - e, low=low))}")
    print(f"    e {e:5.2f}: " + " | ".join(row))
print("  return (max outward force on the thumb, latched) vs mu, 2 x series in the bolt (preload %.2f):" % s2['pre'],
      " ".join(f"mu {m}: {fmt(solve('return', m, [(BOLT_TS, s2['pre'])]))}" for m in (0.0, 0.05, 0.1, 0.15, 0.2, 0.3)))
