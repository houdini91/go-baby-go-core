# Lane 12: press force of button B with lane 11's BALL tip (sphere R 1.8 on the release arm, point contact on the button's
# flat press face, face normal = the press direction -x). Rigid-body virtual work in the Q frame (d', t', z):
#   shaft axis A along t' at (d' 6.7, z 237.5); tip centre C = A + a_b (sin phi, 0, cos phi), phi = 30 deg - theta;
#   contact point P = C + R x_hat (x_hat = (0.796, -0.608, 0)); the button moves -x by s(theta) = 0.796 a_b (sin 30 - sin phi).
#   Work into the arm per d theta: N ds/dth - mu N (w_hat . dP/dth) = Tp + mu rj (Fc + N) + mu rt |F_t'|  (w = slip at P)
#   button: P = N (1 + mu^2) (guide friction on the face friction's side load).
# Catch / paddle / spring model as press_b.py (lane 9, CHOSEN): Fc, Tp from the same formulas. Thrust: the arm is now its own
# part, so the t' push (0.608 N) is taken by the HUB FACE against its cavity wall (hub r 2.6 on the shaft r 1.75, lug to r 3.6)
# -> rt 2.2 (annulus mean) and 3.6 (worst, the lug face rubbing) instead of lane 9's 0.75.
# Geometry measured on the b897958d export (l12/geo_ball.py): sphere centre S (11.10, -25.36, 245.12) R 1.799 = FS constants;
# press face 0.09 from the ball at rest. Run: python3 l12/press_ball.py (stdlib).
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import press_b as pb
UD, UT = pb.UD, pb.UT
XH = (UD, -UT, 0.0)
def run(mu, R=1.8, r=6.5, gam=-15, alp=30, T=30, rj=1.75, rt=2.2, e_off=0.6, gap=0.09, back=False, n=300):
    g, a, Tr = math.radians(gam), math.radians(alp), math.radians(T)
    a_b = (pb.TRAVEL / UD) / (math.sin(a) - math.sin(a - Tr))   # 8.79 (as FS ARM_B[0])
    lift = r * (math.sin(g + Tr) - math.sin(g))
    worst = 0.0 if not back else 9e9; start = None; rows = []
    for i in range(n):
        th = Tr * (i + 0.5) / n; phi = a - th
        l = r * (math.sin(g + th) - math.sin(g)) * pb.LIFT / lift
        if not back:
            Fc = (pb.Fs(l) + 2 * mu * pb.Fr) / (1 - mu * mu - 2 * mu * e_off / 11.5)
            Tp = Fc * r * (math.cos(g + th) + mu * abs(math.sin(g + th)))
        else:   # plug out (no Fr): the catch spring drives the linkage back, friction now resists the return
            Fc = pb.Fs(l) * (1 - mu * mu - 2 * mu * e_off / 11.5)
            Tp = Fc * r * (math.cos(g + th) - mu * abs(math.sin(g + th)))
        PA = (a_b * math.sin(phi) + R * XH[0], R * XH[1], a_b * math.cos(phi))
        dP = (-PA[2], 0.0, PA[0])                                # rigid turn about t' (d, z) -> (-z, d)
        dsdt = UD * a_b * math.cos(phi)
        w = tuple(dP[k] + dsdt * XH[k] for k in range(3)); wn = math.sqrt(sum(x * x for x in w))
        wdp = sum(w[k] * dP[k] for k in range(3)) / wn
        wt = abs(w[1]) / wn
        N = 5.0
        for _ in range(60):
            Ft = abs(N * UT + mu * N * wt)                       # t' load on the arm -> hub thrust
            if not back: N = (Tp + mu * rj * (Fc + N) + mu * rt * Ft) / (dsdt - mu * wdp)
            else:        N = (Tp - mu * rj * (Fc + N) - mu * rt * Ft) / (dsdt + mu * wdp)
        P = N * (1 + mu * mu) if not back else N * (1 - mu * mu)
        rows.append((math.degrees(th), l, N, P))
        if start is None: start = P
        worst = max(worst, P) if not back else min(worst, P)
    return start, worst, a_b, rows
def hertz(F, R=1.8, E=2000.0, nu=0.38):
    Es = E / (2 * (1 - nu * nu)); a = (3 * F * R / (4 * Es)) ** (1 / 3.0)
    p0 = 3 * F / (2 * math.pi * a * a); return a, p0, 0.31 * p0, a * a / R * 1.0   # a, peak pressure, max shear (0.47a below), approach
if __name__ == '__main__':
    print("press_b lane 9 CHOSEN (pin at the tip centre, rt 0.75) for reference:",
          {mu: tuple(round(x, 1) for x in pb.shaft_gen(mu, 6.5, -15, 30, 30, rj=1.75, rt=0.75, e_off=0.6)[:2]) for mu in (0.1, 0.2, 0.3)})
    for lab, kw in (("ball R1.8, contact at the ball surface, rt 0.75 (lane 9 thrust)", dict(rt=0.75)),
                    ("ball R1.8, hub-face thrust rt 2.2 (AS BUILT)", dict(rt=2.2)),
                    ("ball R1.8, lug face rubbing rt 3.6 (worst)", dict(rt=3.6)),
                    ("ball R0 (point at the centre) rt 2.2", dict(R=0.0, rt=2.2))):
        res = {mu: run(mu, **kw) for mu in (0.1, 0.15, 0.2, 0.3)}
        print(f"{lab}: press start / max N", {mu: (round(v[0], 1), round(v[1], 1)) for mu, v in res.items()})
    print("   detail as built mu 0.3 (turn deg, lift, N contact, P button):")
    for r_ in run(0.3)[3][::50]: print("    %5.1f %5.2f %6.2f %6.2f" % r_)
    print("button return force left (plug out, min over the stroke, N) as built:", {mu: round(run(mu, back=True)[1], 2) for mu in (0.1, 0.2, 0.3)},
          "| rt 3.6:", {mu: round(run(mu, rt=3.6, back=True)[1], 2) for mu in (0.2, 0.3)})
    # stroke budget: the 0.09 rest gap is free travel; the arm turns over 3.5 - 0.09 of button stroke
    a_b = run(0.2)[2]; s_eff = pb.TRAVEL - 0.09
    th_eff = math.radians(30) - math.asin(math.sin(math.radians(30)) - s_eff / (UD * a_b)) if True else 0
    th_eff = math.radians(30) - math.asin(math.sin(math.radians(30)) - s_eff / (UD * a_b))
    lift_eff = 6.5 * (math.sin(math.radians(-15) + th_eff) - math.sin(math.radians(-15)))
    print(f"stroke: 0.09 rest gap -> arm turn {math.degrees(th_eff):.2f} deg, catch lift {lift_eff:.2f} (needs 3.08 to clear, 3.36 nominal)")
    # Hertz, PETG E 2.0 GPa nu 0.38, sphere R 1.8 on a flat (both PETG)
    Pmax = run(0.3)[1]
    for F in (round(run(0.2)[1], 1), round(Pmax, 1), 40.0):
        a, p0, tau, _ = hertz(F)
        print(f"Hertz ball R1.8 on flat, F {F:5.1f} N: contact radius {a:.3f} mm, peak pressure {p0:5.0f} MPa, max shear {tau:4.0f} MPa")
    sy = 50.0
    print(f"elastic limit (p0 = {sy:.0f} MPa ~ PETG compressive yield): F <= {(sy / hertz(1.0)[1]) ** 3:.2f} N -> every press yields a local spot")
    for H in (100.0, 150.0):
        A = Pmax / H; ra = math.sqrt(A / math.pi); h = ra * ra / (2 * 1.8)
        print(f"fully plastic contact (hardness {H:.0f} MPa ~ 2-3 x yield) at {Pmax:.1f} N: flat radius {ra:.3f} mm, dent / flat depth {h * 1000:.1f} um (ball + face share it)")
