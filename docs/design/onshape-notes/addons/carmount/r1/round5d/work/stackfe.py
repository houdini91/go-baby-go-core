"""1D Euler-Bernoulli FE: a side-to-side beam (simply supported at +-s) with a 300 mm bridge tube UNDER it, tied by the
saddle bolt at +-xt (both ways) and in compression-only contact along its length (active-set). Units N, mm, MPa."""
import numpy as np


def solve(s, loads_beam=(), loads_bridge=(), xt=45.0, half=150.0, EI=69e3 * 29419.0, EIb=None, n=None):
    EIb = EI if EIb is None else EIb
    xs = np.unique(np.round(np.r_[np.linspace(-s, s, 121), np.linspace(-half, half, 61), [-xt, xt]], 6))
    xb = xs[(xs >= -half - 1e-9) & (xs <= half + 1e-9)]
    nA, nB = len(xs), len(xb); N = 2 * (nA + nB)
    K = np.zeros((N, N))
    def add(off, xx, EI_):
        for i in range(len(xx) - 1):
            L = xx[i + 1] - xx[i]
            k = EI_ / L ** 3 * np.array([[12, 6 * L, -12, 6 * L], [6 * L, 4 * L * L, -6 * L, 2 * L * L], [-12, -6 * L, 12, -6 * L], [6 * L, 2 * L * L, -6 * L, 4 * L * L]])
            ii = off + np.r_[2 * i, 2 * i + 1, 2 * i + 2, 2 * i + 3]; K[np.ix_(ii, ii)] += k
    add(0, xs, EI); add(2 * nA, xb, EIb)
    F = np.zeros(N)
    ia = lambda x: int(np.argmin(abs(xs - x))); ib = lambda x: int(np.argmin(abs(xb - x)))
    for x, f in loads_beam: F[2 * ia(x)] += f
    for x, f in loads_bridge: F[2 * nA + 2 * ib(x)] += f
    fixed = [2 * ia(-s), 2 * ia(s)]
    pairs = [(2 * ia(x), 2 * nA + 2 * ib(x)) for x in xb]           # beam w, bridge w at the same x
    ties = {j for j, x in enumerate(xb) if abs(abs(x) - xt) < 1e-6}
    active = set(range(len(pairs)))
    for it in range(60):
        # constraints w_beam - w_bridge = 0 for active pairs (Lagrange)
        rows = [p for j, p in enumerate(pairs) if j in active]
        C = np.zeros((len(rows), N))
        for r, (a, b) in enumerate(rows): C[r, a], C[r, b] = 1, -1
        free = [i for i in range(N) if i not in fixed]
        Kf = K[np.ix_(free, free)]; Cf = C[:, free]
        A = np.block([[Kf, Cf.T], [Cf, np.zeros((len(rows), len(rows)))]])
        sol = np.linalg.solve(A, np.r_[F[free], np.zeros(len(rows))])
        u = np.zeros(N); u[free] = sol[:len(free)]; lam = sol[len(free):]
        # lam_r > 0 here means the constraint pushes the beam DOWN / bridge UP? contact force on the bridge = +lam (up)
        new = set(); chg = False
        act = [j for j in range(len(pairs)) if j in active]
        for r, j in enumerate(act):
            # force on beam from the constraint = -lam (from C^T lam with +1 on beam); bridge gets +lam. Contact (bridge under
            # beam) can only push the beam UP: force on beam >= 0 -> -lam >= 0 -> lam <= 0
            if j in ties or lam[r] <= 1e-9: new.add(j)
            else: chg = True
        for j in range(len(pairs)):
            if j in active or j in ties: continue
            a, b = pairs[j]
            if u[b] > u[a] + 1e-9: new.add(j); chg = True         # bridge would pass up through the beam
        active = new | ties
        if not chg: break
    # bending moments at element ends from the stiffness
    def moments(off, xx, EI_):
        Ms = []
        for i in range(len(xx) - 1):
            L = xx[i + 1] - xx[i]; d = u[off + 2 * i: off + 2 * i + 4]
            # M = EI w'' ; w'' at both ends from Hermite shape functions
            for xi in (0.0, 1.0):
                B = np.array([(-6 + 12 * xi) / L ** 2, (-4 + 6 * xi) / L, (6 - 12 * xi) / L ** 2, (-2 + 6 * xi) / L])
                Ms.append((xx[i] + xi * L, EI_ * B @ d))
        return Ms
    return moments(0, xs, EI), moments(2 * nA, xb, EIb), u
