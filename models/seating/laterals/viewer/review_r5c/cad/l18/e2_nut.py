# lane 18 task 2: E2 D0 at 8 / 15 deg -- the pad-nut pocket that swings toward the tenon tip (lower pocket for top-in A, upper for B).
# 2D in the (x, z) plane through the pocket (pad frame u = x - xs, w = z - zp; the pad + its depth-piece tools turn about (xs, zp),
# bottom toward +x for top-in). Pocket: hex prism along u, flats across w (+-4.0 + rib 0.15), u from groove bottom + bridge to
# + depth; tenon sleeve (TEN_H 24 + 2 CL) ends at the tenon tip u_tip. Margin = min distance from the turned pocket section to the
# sleeve (tip face + bottom face). As built D0: xs 104, groove bottom u 2.2 (xb 103.7 + DV 2.5), bridge 2.3, depth 4.6, tip u 11.3.
import numpy as np
def pocket(u0, u1, wc, hw=4.15, n=40):
    us = np.linspace(u0, u1, n); ws = np.linspace(wc - hw, wc + hw, n)
    return np.vstack([np.c_[us, np.full(n, wc - hw)], np.c_[us, np.full(n, wc + hw)], np.c_[np.full(n, u0), ws], np.c_[np.full(n, u1), ws]])
def margin(deg, u0, u1, wc=-11.0, tip=11.3, half=12.2, relief=None):
    a = np.radians(deg); P = pocket(u0, u1, wc)
    R = np.c_[P[:, 0] * np.cos(a) - P[:, 1] * np.sin(a), P[:, 0] * np.sin(a) + P[:, 1] * np.cos(a)]
    # sleeve region: u >= tip(w), |w| <= half; relief = (w_from, du_at_edge): tip face moves back linearly from w_from to the edge
    def tipu(w):
        if relief is None: return tip
        w0, du = relief; t = np.clip((np.abs(w) - w0) / (half - w0), 0, 1); return tip + du * t
    ws = np.linspace(-half, half, 801); us = np.linspace(tipu(half), tip + 16, 300)
    S = np.vstack([np.c_[[tipu(w) for w in ws], ws], np.c_[us, np.full_like(us, -half)], np.c_[us, np.full_like(us, half)]])
    inside = [(p[0] >= tipu(p[1]) and abs(p[1]) <= half) for p in R]
    d = np.min(np.linalg.norm(R[:, None, :] - S[None, :, :], axis=2))
    return -d if any(inside) else d
print("as built (bridge 2.3, depth 4.6): " + ", ".join(f"{g} deg {margin(g, 4.5, 9.1):5.2f}" for g in (0, 8, 15)))
for lbl, u0, u1 in [("depth 4.6 -> 4.2", 4.5, 8.7), ("bridge 1.5 + depth 4.2", 3.7, 7.9), ("thin nut DIN 439 (2.7): bridge 1.5 + depth 2.9", 3.7, 6.6)]:
    print(f"{lbl:48s}: " + ", ".join(f"{g} deg {margin(g, u0, u1):5.2f}" for g in (0, 8, 15)))
for w0, du in [(4.0, 2.0), (2.0, 3.0), (0.0, 3.5), (0.0, 4.5)]:
    print(f"tenon tip relief from |w| {w0} back {du} at the edge (as-built pocket): " + ", ".join(f"{g} deg {margin(g, 4.5, 9.1, relief=(w0, du)):5.2f}" for g in (0, 8, 15)))
for du, w0 in [(2.5, 6.0), (3.0, 6.0), (3.5, 6.0), (3.5, 8.0)]:
    print(f"tenon bottom/top edge bevel: tip face back {du} at the edge, from |w| {w0} (+ thin-nut-free, as-built pocket): " + ", ".join(f"{g} deg {margin(g, 4.5, 9.1, relief=(w0, du)):5.2f}" for g in (0, 8, 15)))
for du in (2.5, 3.0, 3.5):
    print(f"bridge 1.5 + depth 4.2 + tip roof from |w| 0 back {du}: " + ", ".join(f"{g} deg {margin(g, 3.7, 7.9, relief=(0.0, du)):5.2f}" for g in (0, 8, 15)))
