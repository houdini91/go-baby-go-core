# lane 28 (lead decision 1, C1): the TELL must show orange whenever the bolt is not fully latched. Method: the button FOLLOWS the bolt
#   both ways -- the bolt foot is CAPTURED between the button's tip bar (above, d' 15.2) and a new JAW (below the foot, d' < 12.9), so
#   a retracted bolt holds the button down (cap below the facet -> the orange tell strip in the well wall shows).
# Model: lane 26 twopart.py (validated there) + its REAL floor contacts (sweep4.REAL); the ledge force F between the parts is now FREE
#   in sign (compression on the tips, tension on the jaw); same LP best-contact-set method (scipy highs), the two parts solved jointly.
#   New joint cases: insertion (the lip drives the bolt, the bolt drags the button down), re-latch (both rise on both springs).
# Control: with F >= 0 (uncaptured, engaged) the press / return must reproduce l26/final.log (8.20 / 10.02 / 6.94; 2.69 / 2.03 / 3.59).
# usage: <py> l28/captured.py   (py = ~/go-baby-go-core/models/seating/laterals/viewer/.venv/bin/python)
import sys, os, numpy as np
from scipy.optimize import linprog
H = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'l26'); sys.path.insert(0, H)
import twopart as tp
p = os.path.join(H, 'sweep4.py'); src = open(p).read().split("print(\"per 1 N")[0]; ns = {'__file__': p}; exec(src, ns)
tp.btn_contacts = ns['REAL']
# lane 32 IN PLACE: env K (rate N/mm), L0, LC (button installed length) for a STOCK spring, and DRAG = the spring-bore drag as a fraction
# of the spring force (reviews2 finding 3: mu 0.3 on ~0.1 F radial = 0.03): it adds to the force when the springs are compressed
# (press, insertion) and subtracts when they extend (return, re-latch). Defaults = lane 28 (the 0.35 x 6 x 45 reference spring, no drag).
K = float(os.environ['K']) if os.environ.get('K') else 79000.0 * 0.35 ** 4 / (8 * 5.65 ** 3 * 10)
L0, LB, LC, TS, TC, TB = float(os.environ.get('L0', 45.0)), float(os.environ.get("LB", 22.0)), float(os.environ.get('LC', 14.5)), -23.5, -3.35, 3.4
DRAG = float(os.environ.get('DRAG', 0.0))
Sb = lambda u: K * (L0 - LB + u); Sc = lambda u: K * (L0 - LC + u)
LEAD = (7.5, 26.5)

# CHOSEN geometry (S frame, z-prismatic, full z 230.5-257.5): button TIP BLOCK = box t' [-5.3, -2.3] x d' [12.9, 19.2] minus the foot
#   pocket t' [-4.6, ..] x d' [14.45, 16.75] open to +t' (tip bar above, 0.7 FRONT PLATE, JAW below); bolt FOOT t' [-4.45, -2.0] x
#   d' [14.6, 16.7] (0.05 under the tip bar = lane 26 G 0; 0.15 over the jaw; 0.15 behind the plate). Pre-assembled by sliding the foot
#   into the pocket along z, then the pair drops in -d'; in the carrier z is held by the channel (0.15) -> captive.
# The pull on the button's TIP (insertion) racks the 8 mm skirt guide: it jams for mu >= 0.15 unless the tip is guided too
#   (lane 25 / 26 physics). Tip guides: INT = the tip bar's rear face (t' -2.3) on the bolt's front face (no relative d' motion when
#   captured -> no friction; button pushed -t'); TIPG = the front plate (t' -5.3) on the carrier rib ends (t' -5.45; friction; button
#   pushed +t'), d' 12.9 .. 16.75 (lane 26 convention: button contacts fixed over the stroke).
INT = [(-2.3, 16.75, -1.0), (-2.3, 19.2, -1.0)]
TIPG = [(-5.3, d, +1.0) for d in (12.9, 14.8, 16.75)]
USE_INT = True; USE_TIPG = True
REAL = tp.btn_contacts
def joint(case, mu, u, tb=-22.0, captured=True, tc=TC):
    """case: press (min thumb), return (max thumb resistance, both rise), insert (min lip force, both drop), relatch (max force left at
    the bolt tip, both rise, no thumb). Returns the objective or None (jam / infeasible)."""
    CB, CS = REAL() + (TIPG if (captured and USE_TIPG) else []), tp.bolt_contacts(u, seated=(case != 'insert'))
    nb, ns_ = len(CB), len(CS); fr = +1.0 if case in ('press', 'insert') else -1.0
    CI = INT if (captured and USE_INT) else []; ni = len(CI)
    nv = 2 + nb + ns_ + ni; A = np.zeros((6, nv)); b = np.zeros(6)
    for i, (t, d, n) in enumerate(CI): A[0:3, 2 + nb + ns_ + i] = [n, 0.0, -d * n]; A[3:6, 2 + nb + ns_ + i] = [-n, 0.0, d * n]
    if case in ('press', 'return'): A[0:3, 0] = [0.0, -1.0, -tb]                     # thumb on the cap, -d'
    elif case == 'insert':                                                           # lip on the bolt's lead-in (l25 / tp.insert)
        f = np.array([-0.5 - 0.866 * mu, -0.866 + 0.5 * mu]); t, d = LEAD[0], LEAD[1] - u; A[3:6, 0] = [f[0], f[1], t * f[1] - d * f[0]]
    else: A[3:6, 0] = [0.0, -1.0, -TB]                                               # relatch: the force left at the bolt tip
    A[0:3, 1] = [0.0, +1.0, +tc]; A[3:6, 1] = [0.0, -1.0, -tc]                        # F: +d' on the button, -d' on the bolt
    for i, (t, d, nt) in enumerate(CB): A[0:3, 2 + i] = [nt, fr * mu, t * fr * mu - d * nt]
    for i, (t, d, nt) in enumerate(CS): A[3:6, 2 + nb + i] = [nt, fr * mu, t * fr * mu - d * nt]
    g = (1 + DRAG) if case in ('press', 'insert') else (1 - DRAG)   # lane 32: bore drag
    b[0:3] = -g * np.array([0.0, Sc(u), TS * Sc(u)]); b[3:6] = -g * np.array([0.0, Sb(u), TB * Sb(u)])
    c = np.zeros(nv); c[0] = 1.0 if case in ('press', 'insert') else -1.0
    bnd = [(0, None), (None, None) if captured else (0, None)] + [(0, None)] * (nb + ns_ + ni)
    r = linprog(c, A_eq=A, b_eq=b, bounds=bnd, method='highs')
    if r.status != 0: return None
    x = r.x[0]
    return x * (0.5 + 0.866 * mu) if case == 'insert' else x
F = tp.F
US = (0.0, 0.5, 2.0, 4.0, 6.0, tp.REL)
if __name__ == '__main__':
    print(f"spring k {K:.4f} L0 {L0} LB {LB} LC {LC} drag {DRAG}: solid margin button {LC - tp.STROKE if hasattr(tp, 'STROKE') else LC - 8.9:.2f} - Ls")
    print(f"k {K:.4f}; Sb pre {Sb(0):.2f} rel {Sb(tp.REL):.2f}; Sc pre {Sc(0):.2f} rel {Sc(tp.REL):.2f}; ledge t' {TC}")
    print("CONTROL (F >= 0, uncaptured; must equal l26/final.log): press mu.2 " + "/".join(F(joint('press', .2, tp.REL, t, False, -2.0)) for t in tp.TB3)
          + " ; return mu.3 latched " + "/".join(F(joint('return', .3, 0.0, t, False, -2.0)) for t in tp.TB3))
    print("   l26 final.log: press mu.2 8.20/10.02/6.94 ; return 2.69/2.03/3.59  (l26 used Sc(REL+G) with G 0 = Sc(REL); same here)")
    def table(tag):
        pr2 = [joint('press', .2, tp.REL, t) for t in tp.TB3]; pr3 = [joint('press', .3, tp.REL, t) for t in tp.TB3]
        rl = [joint('return', .3, 0.0, t) for t in tp.TB3]; rs = min((joint('return', .3, u, t) or -1) for t in tp.TB3 for u in US)
        i2 = [joint('insert', .2, u) for u in US]; i3 = [joint('insert', .3, u) for u in US]
        rel = [joint('relatch', .3, u) for u in (0.3, 2.0, 4.0, 6.0, tp.REL)]
        print(f"== {tag}")
        print("  press mu .2 (thumb -22/-27/-17): " + "/".join(F(x) for x in pr2) + "   mu .3: " + "/".join(F(x) for x in pr3))
        print("  return mu .3 latched: " + "/".join(F(x) for x in rl) + f"   along the stroke min {rs:.2f}")
        print(f"  insertion (lip, u {US}) mu .2: " + "/".join(F(x) for x in i2) + "   mu .3: " + "/".join(F(x) for x in i3) + "   (+1 N plug friction, l20 convention)")
        print("  re-latch net at the bolt tip mu .3 (u 0.3/2/4/6/8.3): " + "/".join(F(x) for x in rel))
        return pr2, pr3, rl, rs, i2, i3, rel
    o = table("CAPTURED (chosen: INT + TIPG)")
    globals()['USE_TIPG'] = False; table("NEGATIVE CONTROL: no front-plate guide (TIPG off) -> insertion must JAM"); globals()['USE_TIPG'] = True
    globals()['USE_INT'] = False; table("NEGATIVE CONTROL: no tip-bar / bolt contact (INT off) -> insertion must JAM or rise"); globals()['USE_INT'] = True
    pr2, pr3, rl, rs, i2, i3, rel = o
    ok = lambda c: 'PASS' if c else 'FAIL'
    v = lambda xs: [x if x is not None else 999 for x in xs]
    print("| target | result | verdict |\n|---|---|---|")
    print(f"| press <= 12 @ mu 0.2 (thumb centre, +-5) | {max(v(pr2)):.2f} worst | {ok(max(v(pr2)) <= 12)} |")
    print(f"| press <= 15 @ mu 0.3 | {max(v(pr3)):.2f} worst | {ok(max(v(pr3)) <= 15)} |")
    print(f"| return >= 1.5 @ mu 0.3 | latched {min(x or -1 for x in rl):.2f}, stroke {rs:.2f} | {ok(min(min(x or -1 for x in rl), rs) >= 1.5)} |")
    print(f"| insertion <= 25 @ mu 0.3 (+1 N plug) | {max(v(i3)) + 1:.2f} | {ok(max(v(i3)) + 1 <= 25)} |")
    print(f"| bolt re-latches by itself (>= 1.5 net @ mu 0.3, every u) | {min(x or -1 for x in rel):.2f} min | {ok(min(x or -1 for x in rel) >= 1.5)} |")
    print("uncaptured reference (lane 26): relatch", F(tp.relatch(.3, Sb(0))), " insert mu.3 peak", F(max(tp.insert(.3, Sb(u), u) or 999 for u in US)))
    # sensitivity
    for lab, kk in (("k x 0.85", .85), ("k x 1.15", 1.15)):
        K0 = K; globals()['K'] = K0 * kk
        pr = max(joint('press', .3, tp.REL, t) or 99 for t in tp.TB3); rr = min(joint('return', .3, u, t) or -1 for t in tp.TB3 for u in US)
        ins = max(joint('insert', .3, u) or 999 for u in US); rel = min(joint('relatch', .3, u) or -1 for u in (0.3, 4.0, tp.REL))
        print(f"  {lab}: press mu.3 worst {pr:.2f} / return min {rr:.2f} / insert mu.3 peak {ins:.2f} / relatch min {rel:.2f}")
        globals()['K'] = K0
