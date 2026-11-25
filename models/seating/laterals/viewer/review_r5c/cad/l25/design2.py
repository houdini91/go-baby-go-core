# lane 25: insertion racking fix study -- springs of the NEW type (k 0.46, free 25, solid 5) under the CAP (t' -25, L 16.5) and/or in
# the BOLT (t' 3.4, seat on the plug floor 3.7, bore to d' 25.7 -> L 22.0). LP model and contacts from l25/design.py.
# usage: <py> l25/design2.py
import numpy as np, importlib.util, sys, os
spec = importlib.util.spec_from_file_location('d', os.path.join(os.path.dirname(__file__), 'design.py'))
src = open(spec.origin).read().split("f = lambda")[0]; ns = {}; exec(src, ns)
from scipy.optimize import linprog
REL = 8.3
def solve(mode, mu, springs, tb=-22.0, lead=(7.5, 26.5)):
    C = ns['contacts'](); n = len(C); fr = +1.0 if mode in ('press', 'insert') else -1.0
    A = np.zeros((3, n + 1))
    for i, (t, d, nt) in enumerate(C): A[:, i + 1] = [nt, fr * mu, t * fr * mu - d * nt]
    if mode in ('press', 'return'): A[:, 0] = [0.0, -1.0, -tb]
    else:
        f = np.array([-0.5 - 0.866 * mu, -0.866 + 0.5 * mu]); t, d = lead; A[:, 0] = [f[0], f[1], t * f[1] - d * f[0]]
    b = -sum(np.array([0.0, S, ts * S]) for ts, S in springs); c = np.zeros(n + 1); c[0] = -1.0 if mode == 'return' else 1.0
    r = linprog(c, A_eq=A, b_eq=b, bounds=[(0, None)] * (n + 1), method='highs')
    return None if r.status != 0 else (r.x[0] * (0.5 + 0.866 * mu) if mode == 'insert' else r.x[0])
f = lambda v: '   JAM' if v is None else f"{v:6.2f}"
k, FR = 0.46, 25.0
cap = lambda s: (-25.0, k * (FR - 16.5 + s)); bolt = lambda s: (3.4, k * (FR - 22.0 + s))
for nm, sp in (("cap only", (cap,)), ("bolt only", (bolt,)), ("cap + bolt", (cap, bolt))):
    rel = [g(REL) for g in sp]; pre = [g(0) for g in sp]
    print(f"{nm:11s}: press mu.2 {f(max(solve('press', .2, rel, tb=t) or 99 for t in (-22, -27, -17)))}  mu.3 {f(max(solve('press', .3, rel, tb=t) or 99 for t in (-22, -27, -17)))}"
          f" | return mu.3 {f(min(solve('return', .3, pre, tb=t) or -1 for t in (-22, -27, -17)))} | insert mu.2 {f(solve('insert', .2, rel))} mu.3 {f(solve('insert', .3, rel))}")
# TWO-PART lost motion: bolt part (bolt + own spring on its axis, new type, L 22.0) never racks on insertion; the BUTTON part (cap +
# skirt + a bar whose tip presses a ledge on the bolt's front face at t' -2.0) is guided only in the head (skirt faces, lever 7-8)
# and carries the bolt spring's force at t' -2.0 while the thumb presses at t' -22 / -27 / -17.
def solve_btn(mu, S, tb, contact_t=-2.0):
    C = [(-29.0, d, +1.0) for d in np.linspace(10.4, 17.5, 5)] + [(-21.0, d, -1.0) for d in np.linspace(10.4, 18.0, 5)]
    n = len(C); A = np.zeros((3, n + 1))
    for i, (t, d, nt) in enumerate(C): A[:, i + 1] = [nt, mu, t * mu - d * nt]
    A[:, 0] = [0.0, -1.0, -tb]; b = -np.array([0.0, S, contact_t * S]); c = np.zeros(n + 1); c[0] = 1.0
    r = linprog(c, A_eq=A, b_eq=b, bounds=[(0, None)] * (n + 1), method='highs'); return None if r.status != 0 else r.x[0]
Sb = bolt(REL)[1]
print(f"two-part (bolt spring at release {Sb:.2f} N): button part press mu.2 " + "/".join(f(solve_btn(.2, Sb, t)) for t in (-22, -27, -17))
      + " mu.3 " + "/".join(f(solve_btn(.3, Sb, t)) for t in (-22, -27, -17)) + f"; insertion = the bolt alone (coaxial spring): ~ {Sb * 0.577:.1f} N + band friction")
def ret_btn(mu, S, tb, contact_t=-2.0):
    C = [(-29.0, d, +1.0) for d in np.linspace(10.4, 17.5, 5)] + [(-21.0, d, -1.0) for d in np.linspace(10.4, 18.0, 5)]
    n = len(C); A = np.zeros((3, n + 1))
    for i, (t, d, nt) in enumerate(C): A[:, i + 1] = [nt, -mu, -t * mu - d * nt]
    A[:, 0] = [0.0, -1.0, -tb]; b = -np.array([0.0, S, contact_t * S]); c = np.zeros(n + 1); c[0] = -1.0
    r = linprog(c, A_eq=A, b_eq=b, bounds=[(0, None)] * (n + 1), method='highs'); return None if r.status != 0 else r.x[0]
print("two-part, bolt spring only (new type) at latched L (bolt bore seat on the plug floor 3.7):")
for L in (22.0, 20.0, 19.0, 18.0):
    pre, rel = k * (FR - L), k * (FR - L + REL)
    print(f"  L {L}: pre {pre:.2f} rel {rel:.2f} margin {L - 8.9 - 5.0:.1f} | press mu.2 " + "/".join(f(solve_btn(.2, rel, t)) for t in (-22, -27, -17))
          + " mu.3 " + "/".join(f(solve_btn(.3, rel, t)) for t in (-22, -27, -17)) + " | button return mu.3 " + "/".join(f(ret_btn(.3, pre, t)) for t in (-22, -27, -17)))
