# Lane 9: release-mechanism candidates for button B (press along -x = 37.3 deg off -d' in the d'/t' plane:
# u = (-0.796 d', +0.608 t')). Quasi-static virtual work, every sliding face at mu, same spring data as press_x.py
# (k 1.18 N/mm, free 16; catch spring installed 14.7 -> 1.53 N at rest; return springs 12.5 long -> Fr 8.26 N on the catch's
# bearing face; the catch is squeezed between the notch wall and its pocket wall -> 2 mu Fr while it lifts).
# Button travel 3.5 (r5b), required catch lift 3.36 (3.08 clear + 0.28 gap), as lane 8.
# Run: python3 press_b.py   (stdlib only)
import math
from press_x import press as press_now
k = 1.18; FREE = 16.0; LC = 14.7; LR = 12.5; TRAVEL = 3.5; LIFT = 3.36; UD, UT = 0.796, 0.608
Fr_spr = 2 * k * (FREE - LR)                      # 8.26 N: what lane 8 put on the catch face
# Lane 9: the last 9 deg of the cam is PURE ROTATION about the pitch axis PIV (t' -15.27, z 304), so the catch reacts the
# springs' MOMENT about PIV, not their force: springs at z 240 / 254 (arms 64 / 50), the catch's face centre in the notch at
# z 208.5 (arm 95.5) -> the vertical notch wall pushes the catch with 4.92 N, not 8.26.
PIV_Z = 304.0; RET_Z = (240.0, 254.0); Z_CF = 208.5
Fr = sum(k * (FREE - LR) * (PIV_Z - z) for z in RET_Z) / (PIV_Z - Z_CF)
def Fs(l): return k * (FREE - LC + l)

def cand_i(mu, a=45.0):
    """(i) one wedge: the button foot (moving along u) lifts the catch directly through one wedge in the catch.
    Best case: wedge driven along its own stroke (no 37 deg slip), so the wedge sees the d' component only."""
    a = math.radians(a); worst = 0.0
    for i in range(0, 11):
        l = LIFT * i / 10
        F = Fs(l) + 2 * mu * Fr
        N = F / (math.cos(a) - mu * math.sin(a) - mu * (math.sin(a) + mu * math.cos(a)))   # catch guide loaded by the wedge's side push
        Pd = N * (math.sin(a) + mu * math.cos(a))
        Pz = N * (math.cos(a) - mu * math.sin(a))                                           # button foot pressed down on its channel
        P = (Pd + mu * Pz) / UD                                                             # d' stroke is 0.796 of the button stroke
        worst = max(worst, P)
    return worst, LIFT / math.tan(a) / UD

def cand_ii_rocker_catch(mu, r_pin=2.5, lever=1.58):
    """(ii-a) the catch itself a rocker on a d'-axis pin, driven by a t' rod. The button's t' component (0.608) pushes the rod
    (37 deg slip at the button foot), the rocker lever 1.58 turns 2.13 rod travel into 3.36 lift. The catch tooth still slides
    on the notch wall (mu Fr) and the pin takes the full rotate-back load (strength, see notes)."""
    worst = 0.0
    for i in range(0, 11):
        l = LIFT * i / 10
        F = Fs(l) + mu * Fr + mu * (Fr + Fs(l)) * r_pin / 8.0       # tooth on the notch wall + pin friction (arm 8)
        Rt = F * lever                                              # rod force (t')
        Rt += mu * Rt * 0.5                                         # rod on its channel (lever reaction)
        N = Rt / (UT - mu * UD)                                     # button foot: contact normal t', slip along d'
        P = N * (1 + mu * 0.5)                                      # button guide side load ~ N * 0.8 -> mu * 0.5 net
        worst = max(worst, P)
    return worst

def cand_ii_shaft(mu, r=6.5, rj=2.0, e_off=1.5, h_guide=11.5, verbose=False):
    """(ii-b) bell-crank SHAFT (the rod turns instead of sliding): a printed Ø4 shaft along t' at the button's height,
    arm up at the front (pushed by the button foot, contact face normal d'), paddle at the rear lifting the catch's stem
    (slot ceiling) at radius r. No wedge anywhere. The catch stays the guided slider (strength path unchanged)."""
    a_b = r * TRAVEL * UD / LIFT                                     # arm so the full stroke gives exactly LIFT
    th_max = math.asin(TRAVEL * UD / a_b)
    n = 200; work = 0.0; worst = 0.0; start = None
    for i in range(n):
        th0, th1 = th_max * i / n, th_max * (i + 1) / n; th = (th0 + th1) / 2; dth = th1 - th0
        l = r * math.sin(th)
        Fc = (Fs(l) + 2 * mu * Fr) / (1 - mu * mu - 2 * mu * e_off / h_guide)                # catch: spring + bearing-face friction + tilt + side push
        Tp = Fc * r * (math.cos(th) + mu * math.sin(th))                                      # paddle: lift + tip slip on the slot ceiling
        # arm contact: N along d' at the arm tip (height a_b cos th); tip slips in z (a_b (1-cos)) and the button slides +t'
        # (0.608 ds) across the arm face -> friction mu N against the combined slip.
        ds = a_b * math.cos(th) * dth / UD                                                     # button stroke for dth
        slip = math.hypot(a_b * math.sin(th) * dth, UT * ds)
        # torque balance on the shaft (virtual work): N * a_b cos th dth = Tp dth + journal + thrust
        # journal: mu rj (Fc + N); thrust: axial = friction t' component ~ mu N -> mu * mu N * 2.5
        N = (Tp + mu * rj * Fc) / (a_b * math.cos(th) - mu * rj - mu * mu * 2.5)
        guide = mu * N * (UT + mu)                                                             # button guide side load
        P = (N * UD * ds + mu * N * slip) / ds + guide
        work += P * ds; worst = max(worst, P)
        if start is None: start = P
        if verbose and i % 40 == 0: print(f"   th {math.degrees(th):5.1f} lift {l:4.2f} Fc {Fc:5.2f} N {N:5.2f} P {P:5.2f}")
    return start, worst, a_b, math.degrees(th_max)

def cand_iii_face(beta_deg, mu):
    """(iii) unloading face angle beta on the catch's bearing face (return load lifts the catch). Lift from the 8.26 N return
    load = Fr (sin b - mu cos b); the fuse-level load F (402 N at the 348 N fuse, xs_strength corner) lifts with F (sin b - mu cos b)."""
    b = math.radians(beta_deg)
    return Fr * (math.sin(b) - mu * math.cos(b)), 402.0 * (math.sin(b) - mu * math.cos(b))

if __name__ == '__main__':
    print(f"Fr if lane 8 force model: {Fr_spr:.2f} N")
    print(f"springs: catch {Fs(0):.2f} N at rest, {Fs(LIFT - 0.28):.2f} N at full lift; return load on the catch Fr {Fr:.2f} N")
    print("now (two 45 deg wedges, press_x.py, Lc 14.7):", {mu: round(press_now(mu, 14.7, 12.5, 3.08)[0], 1) for mu in (0.1, 0.15, 0.2, 0.3)})
    print("(i) one 45 deg wedge, button foot -> catch:", {mu: round(cand_i(mu)[0], 1) for mu in (0.1, 0.15, 0.2, 0.3)},
          f"(button stroke for the lift at 45 deg: {cand_i(0.2)[1]:.2f} > 3.5 available -> also needs > 45 deg)")
    print("(ii-a) catch = rocker on a pin, t' rod from the button:", {mu: round(cand_ii_rocker_catch(mu), 1) for mu in (0.1, 0.15, 0.2, 0.3)})
    for r in (5.0, 6.0, 6.5, 7.5):
        row = {mu: cand_ii_shaft(mu, r=r) for mu in (0.1, 0.15, 0.2, 0.3)}
        a_b, thm = row[0.2][2], row[0.2][3]
        print(f"(ii-b) shaft, paddle r {r} arm {a_b:.2f} turn {thm:.1f} deg: start/max N", {mu: (round(v[0], 1), round(v[1], 1)) for mu, v in row.items()})
    print("   detail r 6.5 mu 0.3:"); cand_ii_shaft(0.3, r=6.5, verbose=True)
    print("   e_off 3 (stem 3 off the catch centre), r 6.5:", {mu: round(cand_ii_shaft(mu, r=6.5, e_off=3.0)[1], 1) for mu in (0.2, 0.3)})
    print("   rj 2.5 (Ø5 journals), r 6.5:", {mu: round(cand_ii_shaft(mu, r=6.5, rj=2.5)[1], 1) for mu in (0.2, 0.3)})
    for b in (5, 10, 15):
        print(f"(iii) bearing face {b} deg 'unloading': lift help from Fr at mu 0.1 / 0.0:",
              round(cand_iii_face(b, 0.1)[0], 2), round(cand_iii_face(b, 0.0)[0], 2), " | at the 348 N fuse the catch is pushed UP by",
              round(cand_iii_face(b, 0.0)[1], 1), "N (mu 0) vs 1.53 N spring -> releases under load")

def cand_ii_shaft_u(mu, r=6.5, rj=2.0, rt=2.5, e_off=1.5, h_guide=11.5, verbose=False):
    """(ii-b') the same bell-crank shaft, but the button foot's face is normal to the PRESS direction u (not to d'): the
    button meets the arm tip head-on; the tip (moving -d') slides 0.76 x the stroke across it. The tip then travels
    TRAVEL / 0.796 = 4.40 in d' -> longer arm a_b = 1.31 r. The force's t' part (0.608) is a thrust on the shaft's collar."""
    tip = TRAVEL / UD
    a_b = r * tip / LIFT
    th_max = math.asin(tip / a_b)
    n = 200; worst = 0.0; start = None
    for i in range(n):
        th0, th1 = th_max * i / n, th_max * (i + 1) / n; th = (th0 + th1) / 2; dth = th1 - th0
        l = r * math.sin(th)
        Fc = (Fs(l) + 2 * mu * Fr) / (1 - mu * mu - 2 * mu * e_off / h_guide)
        Tp = Fc * r * (math.cos(th) + mu * math.sin(th))
        # shaft torque balance: 0.796 Nu a_b cos th = Tp + mu rj (Fc + Nu) + mu (0.608 Nu) rt
        Nu = (Tp + mu * rj * Fc) / (UD * a_b * math.cos(th) - mu * rj - mu * UT * rt)
        ds = UD * a_b * math.cos(th) * dth                    # button stroke along u (= the tip's u-component)
        slip = UT * a_b * math.cos(th) * dth + a_b * math.sin(th) * dth * 0.0   # tip's motion across the face (z drop is along the face too)
        slip = math.hypot(UT * a_b * math.cos(th) * dth, a_b * (math.cos(th0) - math.cos(th1)))
        P = Nu + mu * Nu * slip / ds + mu * (mu * Nu)         # face friction; guide side load = the friction force
        worst = max(worst, P)
        if start is None: start = P
        if verbose and i % 40 == 0: print(f"   th {math.degrees(th):5.1f} lift {l:4.2f} Fc {Fc:5.2f} Nu {Nu:5.2f} P {P:5.2f}")
    return start, worst, a_b, math.degrees(th_max)

if __name__ == '__main__':
    for r in (5.5, 6.5, 7.5):
        row = {mu: cand_ii_shaft_u(mu, r=r) for mu in (0.1, 0.15, 0.2, 0.3)}
        print(f"(ii-b') shaft, foot face normal to the press, paddle r {r} arm {row[0.2][2]:.2f} turn {row[0.2][3]:.1f} deg: start/max N",
              {mu: (round(v[0], 1), round(v[1], 1)) for mu, v in row.items()})
    print("   detail r 6.5 mu 0.3:"); cand_ii_shaft_u(0.3, r=6.5, verbose=True)
    print("   lane-8 force model (Fr 8.26) for comparison, r 6.5:", end=' ')
    Fr_keep = Fr; Fr = Fr_spr; print({mu: round(cand_ii_shaft_u(mu, r=6.5)[1], 1) for mu in (0.2, 0.3)}); Fr = Fr_keep
    print("   stem 3 off the catch centre:", {mu: round(cand_ii_shaft_u(mu, r=6.5, e_off=3.0)[1], 1) for mu in (0.2, 0.3)})
    print("   catch at rest (mu 0): spring", round(Fs(0), 2), "N >= 1.5")

def shaft_gen(mu, r, gam, alp, th_max, rj=2.0, rt=2.5, e_off=0.0, h_guide=11.5, lift_req=LIFT, n=200):
    """General bell crank: paddle starts gam deg ABOVE horizontal, arm starts leaning alp deg toward +d' (tip moves -d');
    the shaft turns th_max. a_b is set so the arm tip's d' travel = TRAVEL / 0.796 (foot face normal to the press);
    r must give lift_req over th_max (returns None if not). Returns (start P, max P, a_b, lift)."""
    g, a, T = math.radians(gam), math.radians(alp), math.radians(th_max)
    lift = r * (math.sin(g + T) - math.sin(g))
    if lift < lift_req - 1e-9: return None
    a_b = (TRAVEL / UD) / (math.sin(a) - math.sin(a - T))
    worst = 0.0; start = None
    for i in range(n):
        th0, th1 = T * i / n, T * (i + 1) / n; th = (th0 + th1) / 2; dth = th1 - th0
        l = r * (math.sin(g + th) - math.sin(g)) * lift_req / lift
        Fc = (Fs(l) + 2 * mu * Fr) / (1 - mu * mu - 2 * mu * e_off / h_guide)
        Tp = Fc * r * (math.cos(g + th) + mu * abs(math.sin(g + th)))
        pa = a - th
        Nu = (Tp + mu * rj * Fc) / (UD * a_b * math.cos(pa) - mu * rj - mu * UT * rt)
        ds = UD * a_b * math.cos(pa) * dth
        slip = math.hypot(UT * a_b * math.cos(pa) * dth, a_b * abs(math.cos(a - th1) - math.cos(a - th0)))
        P = Nu + mu * Nu * slip / ds + mu * mu * Nu
        worst = max(worst, P)
        if start is None: start = P
    return start, worst, a_b, lift

if __name__ == '__main__':
    best = []
    for r in (5.5, 6.0, 6.5, 7.0, 7.5):
        for gam in range(-10, 41, 5):
            for T in range(20, 61, 2):
                g, Tr = math.radians(gam), math.radians(T)
                if r * (math.sin(g + Tr) - math.sin(g)) < LIFT: continue
                # shrink the turn until the lift is just met (no wasted lift)
                for alp in range(0, T + 1, 2):
                    res = shaft_gen(0.3, r, gam, alp, T)
                    if res is None: continue
                    if res[2] > 10.5: continue                       # arm <= 10.5 (fits the collar under the button)
                    best.append((res[1], r, gam, alp, T, res))
    best.sort()
    print("best bell cranks at mu 0.3 (max P, r, paddle start deg, arm lean deg, turn deg, (start, max, a_b, lift)):")
    for b in best[:8]: print("  ", round(b[0], 2), b[1:5], tuple(round(x, 2) for x in b[5]))
    P, r, gam, alp, T, _ = best[0]
    print("chosen geometry at all mu:", {mu: tuple(round(x, 1) for x in shaft_gen(mu, r, gam, alp, T)[:2]) for mu in (0.1, 0.15, 0.2, 0.3)})

# ---------------- DECISION (lane 9) ----------------
# Bell-crank shaft (ii-b'), the rod turns instead of sliding; no wedge anywhere; the catch stays the guided slider.
# The stem (and the paddle's lift) sits 2.0 off the catch centre, but the catch SPRING sits round the stem on the same line,
# so their moments cancel; only the bearing-face friction (2 mu Fr, at the catch centre) tilts the catch: e_eff = 2.0 x
# 2 mu Fr / Fc <= 0.6 at mu 0.3 -> e_off 0.6 used (and the stem's guide in the pocket ceiling doubles h; not counted).
CHOSEN = dict(r=6.5, gam=-15, alp=30, th_max=30, rj=1.75, rt=0.75, e_off=0.6)
def back_drive(mu, r=6.5, gam=-15, alp=30, th_max=30, rj=1.75, rt=0.75, e_off=0.6, n=200):
    """Button return after release (plug out, no Fr): the catch spring drives the linkage backwards. Min force left at the
    button (must stay > 0 over the whole stroke, else the button stays in)."""
    g, a, T = math.radians(gam), math.radians(alp), math.radians(th_max)
    lift = r * (math.sin(g + T) - math.sin(g)); a_b = (TRAVEL / UD) / (math.sin(a) - math.sin(a - T)); worst = 9e9
    for i in range(n):
        th = T * (i + .5) / n; l = r * (math.sin(g + th) - math.sin(g)) * LIFT / lift
        Fc = Fs(l) * (1 - mu * mu - 2 * mu * e_off / 11.5)
        Tp = Fc * r * (math.cos(g + th) - mu * abs(math.sin(g + th)))
        pa = a - th; Nu = (Tp - mu * rj * Fc) / (UD * a_b * math.cos(pa) + mu * rj + mu * UT * rt)
        P = Nu * (1 - mu * 0.76 - mu * mu)
        worst = min(worst, P)
    return worst

if __name__ == '__main__':
    c = CHOSEN; res = {mu: shaft_gen(mu, c['r'], c['gam'], c['alp'], c['th_max'], rj=c['rj'], rt=c['rt'], e_off=c['e_off']) for mu in (0.1, 0.15, 0.2, 0.3)}
    print("CHOSEN", c, "arm a_b %.2f, lift %.2f" % res[0.2][2:4])
    print("  press start / max N:", {mu: (round(v[0], 1), round(v[1], 1)) for mu, v in res.items()}, " targets <= 12 @0.2, <= 15 @0.3")
    print("  button return force left (min over the stroke, N):", {mu: round(back_drive(mu), 2) for mu in (0.1, 0.2, 0.3)})
    print("  catch at rest:", round(Fs(0), 2), "N (>= 1.5)")
