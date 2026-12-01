# lane 26: Concept A E8 direct press, TWO-PART lost motion, TWO springs of ONE type.
#   BOLT part : bolt t' -2.0..8.8, latched d' 12.9..27.85, own spring coaxial (t' 3.4) seated on the plug floor 3.7 (latch + click).
#               Optional TAB: the bolt's ledge (where the button's bar tip pushes it) at t' TC (lane 25: TC = -2.0, the bolt front face).
#   BUTTON part: cap t' -29..-15 (crown d' 19.5 in the patch) + skirt t' -29..-21 (guide, lever 7.6) + bar to the ledge.
#               Own spring under the cap (t' TS = -25, seat d' 1.5, cap underside 18.0 -> L 16.5 latched): return only.
#   Lost motion G between bar tip and ledge when latched -> bolt released (retract 8.3) at button travel 8.3 + G; button stop 8.9.
# Method (same as l25/design2.py, which this reproduces first): rigid bodies in (t', d'), guide contacts on t'-facing faces with
#   N >= 0, Coulomb friction mu N opposing the motion, LP (scipy highs) = the MOST favourable contact set (best case), the two parts
#   solved JOINTLY (the ledge force F is a shared unknown, compressive).
# usage: <py> l26/twopart.py
import numpy as np
from scipy.optimize import linprog
REL, STOP = 8.3, 8.9
TB3 = (-22.0, -27.0, -17.0)                  # thumb: cap centre and +-5

def btn_contacts():   # l25/design2.py solve_btn
    return [(-29.0, d, +1.0) for d in np.linspace(10.4, 17.5, 5)] + [(-21.0, d, -1.0) for d in np.linspace(10.4, 18.0, 5)]
def bolt_contacts(u, seated=True):
    """bolt t'-faces in the plug channel d' [3.7, 19.5] (+ the socket pocket d' [19.85, 27.85] when seated) at retract u."""
    lo, hi = 12.9 - u, 27.85 - u; C = []
    for a, b in ((3.7, 19.5),) + (((19.85, 27.85),) if seated else ()):
        s, e = max(lo, a), min(hi, b)
        if e > s:
            for d in (s, e): C += [(-2.0, d, +1.0), (8.8, d, -1.0)]
    return C

def solve(mode, mu, tb, Sc, Sb, tc=-2.0, ts=-25.0, tbolt=3.4, u=REL, engaged=True):
    """mode press: min thumb P (button + bolt move -d'); return: max thumb resistance H while both move +d'.
       Sc = button spring force, Sb = bolt spring force; engaged False -> the ledge is open (bolt on its own stop)."""
    CB, CS = btn_contacts(), (bolt_contacts(u) if engaged else [])
    nb, ns = len(CB), len(CS); fr = +1.0 if mode == 'press' else -1.0
    # unknowns: [P/H, F, Nb..., Ns...]; rows 0-2 button (Ft, Fd, M), rows 3-5 bolt
    A = np.zeros((6, 2 + nb + ns)); b = np.zeros(6)
    A[0:3, 0] = [0.0, -1.0, -tb]                                     # thumb force along -d' at tb
    if engaged:
        A[0:3, 1] = [0.0, +1.0, +tc]; A[3:6, 1] = [0.0, -1.0, -tc]   # ledge: +d' on button, -d' on bolt
    for i, (t, d, nt) in enumerate(CB): A[0:3, 2 + i] = [nt, fr * mu, t * fr * mu - d * nt]
    for i, (t, d, nt) in enumerate(CS): A[3:6, 2 + nb + i] = [nt, fr * mu, t * fr * mu - d * nt]
    b[0:3] = -np.array([0.0, Sc, ts * Sc])
    b[3:6] = -np.array([0.0, Sb, tbolt * Sb]) if engaged else 0.0
    rows = slice(0, 6) if engaged else slice(0, 3)
    A, b = A[rows], b[rows]
    if not engaged: A = A[:, [0, 1] + list(range(2, 2 + nb))]; A[:, 1] = 0.0
    c = np.zeros(A.shape[1]); c[0] = 1.0 if mode == 'press' else -1.0
    r = linprog(c, A_eq=A, b_eq=b, bounds=[(0, None)] * A.shape[1], method='highs')
    return None if r.status != 0 else r.x[0]

def insert(mu, Sb, u, lead=(7.5, 26.5), tbolt=3.4):
    """bolt alone pushed by the lip on its 30 deg lead-in (l25 lead model) at retract u, unseated (plug channel guide only).
       returns the insertion force component (t'), l25 convention x (0.5 + 0.866 mu); None = jam."""
    C = bolt_contacts(u, seated=False); n = len(C)
    A = np.zeros((3, n + 1)); f = np.array([-0.5 - 0.866 * mu, -0.866 + 0.5 * mu]); t, d = lead[0], lead[1] - u
    A[:, 0] = [f[0], f[1], t * f[1] - d * f[0]]
    for i, (tt, dd, nt) in enumerate(C): A[:, i + 1] = [nt, mu, tt * mu - dd * nt]
    b = -np.array([0.0, Sb, tbolt * Sb]); c = np.zeros(n + 1); c[0] = 1.0
    r = linprog(c, A_eq=A, b_eq=b, bounds=[(0, None)] * (n + 1), method='highs')
    return None if r.status != 0 else r.x[0] * (0.5 + 0.866 * mu)
def relatch(mu, Sb, u=0.3, tbolt=3.4, wt=0.03):
    """bolt alone moving +d' under its spring, seated: max force left at its tip along -d' (net latching force)."""
    C = bolt_contacts(u); n = len(C); A = np.zeros((3, n + 1))
    A[:, 0] = [0.0, -1.0, -tbolt]
    for i, (tt, dd, nt) in enumerate(C): A[:, i + 1] = [nt, -mu, -tt * mu - dd * nt]
    b = -np.array([0.0, Sb - wt, tbolt * (Sb - wt)]); c = np.zeros(n + 1); c[0] = -1.0
    r = linprog(c, A_eq=A, b_eq=b, bounds=[(0, None)] * (n + 1), method='highs')
    return None if r.status != 0 else r.x[0]

F = lambda v: '   JAM' if v is None else f"{v:6.2f}"
if __name__ == '__main__':
    print("== VALIDATION 1: control, mu 0, thumb on the spring line -> press = spring, return = spring")
    print("   press (Sc 10 at -25, thumb -25, ledge open):", F(solve('press', 0, -25.0, 10.0, 0, engaged=False)),
          " return (Sc 1):", F(solve('return', 0, -25.0, 1.0, 0, engaged=False)))
    print("   press mu 0.2, thumb on the spring line (no couple) -> = spring:", F(solve('press', .2, -25.0, 10.0, 0, engaged=False)))
    print("   joint, mu 0, Sc 0, Sb 5.2, thumb anywhere -> press = Sb:", F(solve('press', 0, -22.0, 0.0, 5.2)))
    print("== VALIDATION 2: reproduce l25/design2.log two-part (button part only, Sb 5.20 at t' -2, no button spring)")
    print("   lane 25: press mu.2 10.21/13.45/8.23 mu.3 12.21/18.41/9.13 ; return mu.3 JAM/JAM/JAM (pre 1.38)")
    # lane 25 put the whole Sb on the button at t' -2 (bolt part not modelled): reproduce with a frictionless bolt (mu applies to button only)
    def l25(mode, mu, tb, S):
        CB = btn_contacts(); n = len(CB); fr = 1.0 if mode == 'press' else -1.0; A = np.zeros((3, n + 1))
        for i, (t, d, nt) in enumerate(CB): A[:, i + 1] = [nt, fr * mu, t * fr * mu - d * nt]
        A[:, 0] = [0.0, -1.0, -tb]; b = -np.array([0.0, S, -2.0 * S]); c = np.zeros(n + 1); c[0] = 1.0 if mode == 'press' else -1.0
        r = linprog(c, A_eq=A, b_eq=b, bounds=[(0, None)] * (n + 1), method='highs'); return None if r.status != 0 else r.x[0]
    print("   lane 26 : press mu.2 " + "/".join(F(l25('press', .2, t, 5.20)) for t in TB3) + " mu.3 " + "/".join(F(l25('press', .3, t, 5.20)) for t in TB3)
          + " ; return mu.3 " + "/".join(F(l25('return', .3, t, 1.38)) for t in TB3))
    print("   same through the JOINT model (bolt part in, mu on both):  press mu.2 " + "/".join(F(solve('press', .2, t, 0.0, 5.20)) for t in TB3)
          + " ; return mu.3 " + "/".join(F(solve('return', .3, t, 0.0, 1.38)) for t in TB3))
