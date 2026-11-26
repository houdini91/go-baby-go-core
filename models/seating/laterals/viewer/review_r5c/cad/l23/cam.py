# lane 23: one sliding angled contact between the button bar (moves along U = world -x) and the bolt (moves along D = -d').
# Quasi-static, Coulomb friction mu at the contact, the bolt channel (side load along t') and the button guide (side load _|_ U).
# Vectors in (t', d'). Local ratio r = bolt travel / button travel. Returns force factors:
#   press(r, mu)  = F_button / F_spring_on_bolt   (spring on the bolt, button pressed in, bolt retracting)
#   ret(r, mu)    = R_button / F_spring_on_bolt   (spring drives the bolt out and back-drives the button: net outward force on
#                    the button after its guide friction; <= 0 = self-locking)
#   jam(r, mu)    = contact normal N and the force on the bar for a press P with the bolt jammed (bolt fixed)
import numpy as np
U = np.array([0.6083, -0.7958]); D = np.array([0.0, -1.0]); Up = np.array([0.7958, 0.6083])
def geom(r):
    v = U - r * D; t = v / np.linalg.norm(v)                      # bar velocity relative to the bolt (bolt frame)
    n = np.array([t[1], -t[0]])
    if n @ D < 0: n = -n                                          # n: direction the bar pushes the bolt
    return t, n
def press(r, mu):
    t, n = geom(r)
    c = n + mu * t                                                # force on bolt per N (friction drags the bolt along v)
    side = abs(c[0])                                              # channel reaction along t'
    a = c @ D - mu * side                                         # net drive along D per N (channel friction resists)
    if a <= 1e-9: return np.inf
    N = 1.0 / a
    cb = -c * N                                                   # force on the bar (per unit spring force)
    return -(cb @ U) + mu * abs(cb @ Up)
def ret(r, mu):
    t, n = geom(r)
    c = n - mu * t                                                # bolt moving back: relative velocity reversed
    side = abs(c[0]); a = c @ D + mu * side                       # spring along -D must supply N a ... channel friction resists the bolt's -D motion
    if a <= 1e-9: return -np.inf
    N = 1.0 / a                                                   # N per unit spring force (spring pushes along -D)
    cb = -c * N
    out = cb @ (-U)                                               # drive on the button along -U (outward)
    return out - mu * abs(cb @ Up)
def jam(r, P=50.0):
    # button pressed with P along U, bolt fixed: guide _|_ U (frictionless worst case), contact normal only
    t, n = geom(r)
    # P U + g Up - N n = 0 -> solve [Up, -n] [g, N] = -P U
    A = np.c_[Up, -n]; g, N = np.linalg.solve(A, -P * U)
    return N, n
if __name__ == '__main__':
    print(' r     face angle   press/Fs mu.2  mu.3 | return/Fs mu.2  mu.3 | jam N (50 N press), contact normal (t\', d\')')
    for r in (0.6, 0.7, 0.796, 0.85, 0.9, 1.0, 1.1, 1.26, 1.5, 1.75, 2.0, 2.25, 2.5, 3.0):
        t, n = geom(r); ang = np.degrees(np.arctan2(t[1], t[0]))
        N, nn = jam(r)
        print(f"{r:5.2f}  {ang:7.1f}      {press(r,.2):6.3f}  {press(r,.3):6.3f} |      {ret(r,.2):6.3f} {ret(r,.3):6.3f} | {N:6.1f}  ({nn[0]:+.2f}, {nn[1]:+.2f})")
