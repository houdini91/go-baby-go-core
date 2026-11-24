# Lane 12: does a TILTED press face (normal n not along the press) bring the ball-tip press force down? General rigid-body
# virtual work (same catch/paddle/journal/thrust model as l12/press_ball.py), face normal n_a = force direction on the arm.
# Button guided along -x: U = -(F.x) + mu |F_perp| per unit. Search n_a over a cone around -x_hat. python3 l12/press_face.py
import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import press_b as pb
UD, UT = pb.UD, pb.UT; XH = (UD, -UT, 0.0)
def dot(a, b): return sum(x * y for x, y in zip(a, b))
def sub(a, b): return tuple(x - y for x, y in zip(a, b))
def sc(a, s): return tuple(x * s for x in a)
def nrm(a): return math.sqrt(dot(a, a))
def run(mu, na, R=1.8, rj=1.75, rt=2.2, e_off=0.6, n=120, r=6.5, gam=-15, alp=30, T=30):
    na = sc(na, 1 / nrm(na)); g, a, Tr = map(math.radians, (gam, alp, T))
    a_b = 8.79; lift = r * (math.sin(g + Tr) - math.sin(g)); worst = 0; s_tot = 0
    for i in range(n):
        th = Tr * (i + .5) / n; phi = a - th; l = r * (math.sin(g + th) - math.sin(g)) * pb.LIFT / lift
        Fc = (pb.Fs(l) + 2 * mu * pb.Fr) / (1 - mu * mu - 2 * mu * e_off / 11.5)
        Tp = Fc * r * (math.cos(g + th) + mu * abs(math.sin(g + th)))
        C = (a_b * math.sin(phi), 0.0, a_b * math.cos(phi)); P = sub(C, sc(na, R))
        v = (-P[2], 0.0, P[0])
        sdot = -dot(v, na) / dot(XH, na)                  # button speed along -x per d theta
        vb = sc(XH, -sdot); w = sub(v, vb); wn = nrm(w); wh = sc(w, 1 / wn) if wn > 1e-12 else (0, 0, 0)
        d = sub(na, sc(wh, mu))                           # F_arm = N d
        N = 5.0
        for _ in range(50):
            N = (Tp + mu * rj * (Fc + N) + mu * rt * abs(N * d[1])) / dot(d, v)
        Fx = -dot(d, XH); perp = nrm(sub(d, sc(XH, dot(d, XH))))
        U = N * (Fx + mu * perp)
        worst = max(worst, U); s_tot += sdot * Tr / n
    return worst, s_tot
if __name__ == '__main__':
    base = run(0.3, sc(XH, -1)); print("face normal = press (as built): max %.2f N @mu0.3, stroke %.2f" % base, "| @0.2 %.2f" % run(0.2, sc(XH, -1))[0])
    # basis: e1 = z, e2 = d't' in-plane perpendicular to x
    best = []
    for az in range(-60, 61, 5):
        for el in range(-60, 61, 5):
            A, E = math.radians(az), math.radians(el)
            # rotate -x_hat by az about z and el toward z
            hx = (-UD, UT, 0.0); hp = (-UT, -UD, 0.0)
            na = tuple(math.cos(E) * (math.cos(A) * hx[k] + math.sin(A) * hp[k]) for k in range(3)); na = (na[0], na[1], math.sin(E))
            try: w, s = run(0.3, na)
            except ZeroDivisionError: continue
            if w > 0: best.append((round(w, 2), az, el, round(s, 2), round(run(0.2, na)[0], 2)))
    best.sort(); print("best tilts (max N @0.3, azimuth in the d't' plane deg, elevation toward +z deg, stroke for 30 deg turn, max @0.2):")
    for b in best[:8]: print("  ", b)
