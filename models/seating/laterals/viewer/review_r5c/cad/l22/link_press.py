# lane 21: the internal link from the flat-face button (slides along world -x = U = (-0.7958 d', +0.6083 t') in the S frame) to
# the bolt (slides square to the socket wall, along -d', D1T). Hand model, quasi-static, Coulomb friction, ESTIMATE.
# Spring: the ONE type (k 1.18, free 16, solid ~5.35) on the BOLT, along its own axis (latched L 15.0 -> preload 1.18 N);
# release point = bolt retracted e + 0.3 = 7.3; hard stop at e + 0.9 = 7.9 (on the BUTTON: its cap back face on the collar floor).
# Button guide side load -> mu x side; bolt guide side load -> mu x side.
# Candidates (ratio r = bolt travel / button travel):
#   RAMP: one wedge face between the button bar's tip and a ramp on the bolt (2 parts). Solved as a 2-body equilibrium.
#   ROCKER: a printed rocker about a z pin (Ø4 trunnion, pin radius 2), arms L1 (button side) / L2 (bolt side) = 1 / r; rounded
#     tips on flat faces normal to each slider's travel (contact force ~ along the travel; friction at the tips acts through an
#     offset <= the arc sag); pin friction moment mu x r_pin x |pin reaction|.
# Also: the RETURN (spring pushes the bolt out and back-drives the button) must run at mu 0.3 with the button guide friction.
# lane 22 copy: env E (engagement) and L0 (latched installed spring length); ROCKER r 0.9 / 1.0 only (ramp for reference).
# usage: E=8 L0=15 python3 l22/link_press.py
import math, os, numpy as np
K, FREE, SOLID = 1.18, 16.0, 5.35; L0 = float(os.environ.get('L0', 15.0)); E = float(os.environ.get('E', 7.0))
REL, STOP = E + 0.3, E + 0.9
U = np.array([-0.7958, 0.6083]); Dm = np.array([-1.0, 0.0])          # button travel, bolt retract travel
def Fs(s): return K * (FREE - L0 + s)
def ramp(r, mu, forward=True):
    # relative sliding of bar over bolt along v = U - r Dm (bar velocity minus bolt velocity); face normal n _|_ v
    v = U - r * Dm; tv = v / np.linalg.norm(v); n = np.array([-tv[1], tv[0]])
    if n @ Dm < 0: n = -n                                              # n: direction the bar pushes the bolt (component along -d')
    s = 1.0 if forward else -1.0                                       # friction on the bolt from the bar acts along +tv when pressing
    # unknowns: N (contact), F (press, along U on the bar), Sb (bolt guide normal, along t'), Sg (bar guide normal, along U-perp)
    # bolt along d': N n_d + s mu N tv_d - (spring) * ... solve along Dm: N (n.Dm) + s mu N (tv.Dm) = Fs + mu |Sb| (bolt guide friction opposes motion)
    # bolt along t' : Sb = -(N n_t + s mu N tv_t)
    Up = np.array([-U[1], U[0]])
    def solve(Fspring):
        # iterate the guide friction (sign-safe, small)
        a = (n @ Dm) + s * mu * (tv @ Dm); b = abs((n + s * mu * tv) @ np.array([0, 1.0]))
        if forward:
            N = Fspring / (a - mu * b)                                  # bolt guide friction resists the retract
        else:
            N = Fspring / (a + mu * b)
        c = -(n + s * mu * tv)                                         # force on the bar from the bolt
        side = abs(c @ Up) * N
        F = -(c @ U) * N + (mu * side if forward else -mu * side)     # press force along U (forward), or the force left to push the button out (return)
        return F, N
    return solve
def rocker(r, mu, forward=True):
    L1 = 10.0; L2 = L1 * r; rp = 2.0; tipoff = 0.6                     # tip friction lever (arc sag over the stroke, mm)
    def solve(Fspring):
        # moment balance about the pin: F1 L1 = F2 L2 (+/- losses); pin reaction = |F1 U + F2 (+d')| (forces on the rocker)
        F2 = Fspring * (1 + (mu * 0.15 if forward else -mu * 0.15))   # bolt guide friction (rocker pushes along d': side ~0.15 F)
        F1 = F2 * r
        for _ in range(20):
            R = np.linalg.norm(F1 * -U + F2 * np.array([1.0, 0]))
            loss = mu * rp * R + mu * tipoff * (F1 + F2)
            F1 = (F2 * L2 + (loss if forward else -loss)) / L1
        F = F1 * (1 + (mu * 0.25 if forward else -mu * 0.25))          # button guide friction
        return F, R
    return solve
print(f"E {E}, L0 {L0}: ratio r = bolt travel / button travel; button travel to release = {REL} / r, to the stop = {STOP} / r")
for nm, fn in (('RAMP', ramp), ('ROCKER', rocker)):
    for r in (0.9, 1.0):
        line = f"{nm:6s} r {r:.1f} (button {REL / r:4.1f} / {STOP / r:4.1f} mm):"
        for mu in (0.2, 0.3):
            Fp, _ = fn(r, mu, True)(Fs(REL)); Fr, _ = fn(r, mu, False)(Fs(0.0))
            line += f"  mu {mu}: press {Fp:5.1f} N, return push at latch {Fr:4.1f} N |"
        print(line)
# hard stop: 50 N on the button lands on the cap's stop (collar cavity floor) with the bolt short of its own end (bolt free travel 8.5)
print(f"spring: latched {Fs(0):.2f} N, at release {Fs(REL):.2f} N, at the stop {Fs(STOP):.2f} N, L at the stop {L0 - STOP:.2f} (solid {SOLID}, margin {L0 - STOP - SOLID:.2f})")
