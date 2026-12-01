# lane 18: torsion of a double-D section (circle r, flats at +-f) by the Prandtl stress function on a fine grid (FD, SOR):
# lap(phi) = -2 G theta, phi = 0 on the boundary; T = 2 int phi; tau_max = max |grad phi|. Returns tau_max per N mm of torque.
import numpy as np, sys
def dd(r, f, h=0.02):
    n = int(np.ceil(r / h)) + 2; x = np.arange(-n, n + 1) * h; X, Y = np.meshgrid(x, x, indexing='ij')
    inside = (X ** 2 + Y ** 2 < r ** 2) & (np.abs(Y) < f)
    phi = np.zeros_like(X)
    # solve lap phi = -2 (G theta = 1) by Jacobi-accelerated via conjugate gradient on the interior
    from scipy.sparse import lil_matrix, csr_matrix; from scipy.sparse.linalg import cg, spsolve
    idx = -np.ones(X.shape, int); ii = np.argwhere(inside); idx[tuple(ii.T)] = np.arange(len(ii))
    A = lil_matrix((len(ii), len(ii))); b = np.full(len(ii), 2.0 * h * h)
    for k, (i, j) in enumerate(ii):
        A[k, k] = 4.0
        for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            m = idx[i + di, j + dj]
            if m >= 0: A[k, m] = -1.0
    sol = spsolve(csr_matrix(A), b); phi[tuple(ii.T)] = sol
    T = 2.0 * phi.sum() * h * h
    gx, gy = np.gradient(phi, h); tau = np.hypot(gx, gy)[inside].max()
    return tau / T
if __name__ == '__main__':
    for r, f in [(1.75, 1.25), (1.75, 1.75), (2.5, 2.5), (2.5, 2.0), (2.5, 1.9), (2.75, 2.2), (3.0, 2.4), (3.0, 3.0)]:
        k = dd(r, f, h=0.025)
        print(f"r {r:4.2f} flats +-{f:4.2f}: tau/T {k:.4f} /mm3 -> at 340 N mm tau {340 * k:5.1f} MPa; round 16/(pi d3) {16 / (np.pi * (2 * r) ** 3):.4f}")
