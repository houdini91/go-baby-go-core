#!/usr/bin/env python3
"""carmount ROUND 7truss: gate-3 paper check of a PVC + printed + carbon planar TRUSS per side-to-side beam (seat-out).
Load model = round6pvc (exec'd read-only): ladder lines y -80/+100 (page-10 beam lines, car y 198/37), per side per truss
LC1 850 N bump, LC3 hard stop k=(v/8)^2 (front down, rear uplift), forward 1400k. Front load at the largest top node <= x 138
(r6pvc front block), rear at x 45. HOT 60 C, need >= 2.0. All ESTIMATE (13 photo/analogy cars, paper truss, pinned joints).
Geometry per car (inches -> mm from research/cars/estimates):
  ledge at z sh (seat line), opening Wo, cockpit Wc. Support (ledge shoe) s = Wc/2 - 10 (r6pvc wall-span convention).
  End frame (printed post + shoe) at x_e = Wo/2 - 10, hangs over the opening edge; bottom chord only inside |x| <= x_e.
  Warren: top nodes x 45 .. x_e at <= 100 mm, bottom nodes at mid-panels, 0 and +-x_e.
  Height: chair underside = top-chord centre + 33 (10 pipe + 23 saddle floor, 5d RAIL_MIN); page 10 = sh + 72.
  Bottom chord centre >= 19 (5 floor gap + 14 node). Depth d (centre to centre) fits if lift <= 30 -> d <= sh + 50.
Out of plane: forward load 700k per side enters at the saddle rail (x 45); a top-plane horizontal girder (front + rear top
chords, b = 161 mm apart) with a carbon X per side from x 45 to x_e carries it to the ledge shoes.
usage: python3 r7truss_checks.py"""
import json, math
import numpy as np
R1 = 'docs/design/onshape-notes/addons/carmount/r1'
HERE = R1 + '/round7truss/'
src = open(R1 + '/round6pvc/r6pvc_checks.py').read(); G = {'__name__': 'r6'}
exec(src[:src.index('rows = []')], G)                      # r6pvc model, read-only; prints its own controls
k_of, free_span, beam_loads, SEC = G['k_of'], G['free_span'], G['beam_loads'], G['SEC']
IN = 25.4
CARS = json.load(open(R1 + '/research/cars/estimates/estimates.json'))
CL = sorted([dict(id=k, Wc=e['width']['v'] * IN, Wo=e['seat_removed']['opening_W']['v'] * IN, sh=e['seat_above_floor']['v'] * IN,
                  bat=(e.get('battery') or {}).get('location', '?'), name=e['name']) for k, e in CARS.items()], key=lambda c: c['Wc'])
LOG, OUT = [], {}
def log(s=''): print(s); LOG.append(s)

# ---------------- materials (hot 60 C) ----------------
E_PVC, F_PVC = 2400., 27.                                # r4c/r6pvc
A_PVC = math.pi / 4 * (20**2 - 16**2); I_PVC = math.pi / 64 * (20**4 - 16**4)
D_BOLT = 5.5                                             # M5 through the pipe at every node
A_NET = A_PVC - 2 * 2 * D_BOLT                           # 91 mm2
E_CF, F_CF, RHO_CF = 105000., 360., 1.55e-3              # r4c CF2
PETG_B, PETG_BR, PETG_S = 13.33, 20., 6.7                # bend (r5), bearing, shear (ESTIMATE 1.5x / 0.5x of bend)
BOLT_PVC = 2 * 2.0 * 5.0 * F_PVC                         # M5 bearing on both pipe walls = 540 N
BOLT_PETG = 5.0 * 2 * 4.0 * PETG_BR                      # M5 bearing in the node's 2 x 4 mm cheeks = 800 N
BOLT = min(BOLT_PVC, BOLT_PETG)
TEAR_PVC = 4 * 15 * 2.0 * (F_PVC / 2)                    # chord-end bolt, 15 mm end distance, 4 shear planes = 1620 N
TAU_BOND = 2.0                                           # epoxy in a PETG socket, 60 C (ESTIMATE, PETG bonds poorly)
EMBED = 30.                                              # socket depth
PIN_M4 = min(4 * 2 * 5 * PETG_BR, 4 * 8 * 80.)           # M4 cross-pin: node cheeks 2 x 5 mm / CF rod bearing 80 MPa (ESTIMATE)
SCREW_SH, PULL, M5BAR, BOSS30 = 125., 220., 2250., 750.  # r4c fixings: shear per screw / M5 in 2.5 skin, pull-out, 2 x M5 + bar, d30 boss
LEDGE_BR = 10. * 30 * 19                                 # r4c ledge bearing 10 MPa on a 30 x 19 shoe
B_GIRDER = 198. - 37.                                    # front/rear truss spacing in plan (page 10 car y)
ZB_MIN, CAP, LIFT_MAX = 19., 33., 30.
log('MATERIALS: PVC 20x2 A %.0f (net %.0f at an M5 hole) -> axial %.0f N gross / %.0f N net hot; M5 bolt bearing PVC %.0f N, PETG %.0f N'
    % (A_PVC, A_NET, A_PVC * F_PVC, A_NET * F_PVC, BOLT_PVC, BOLT_PETG))

def euler(EI, L): return math.pi**2 * EI / L**2
def rodEI(D): return E_CF * math.pi * D**4 / 64

# ---------------- pin-jointed 2D truss ----------------
def solve(nodes, mem, fixed, loads):
    N = len(nodes); K = np.zeros((2*N, 2*N)); F = np.zeros(2*N)
    for i, j, EA, _ in mem:
        (x1, z1), (x2, z2) = nodes[i], nodes[j]; L = math.hypot(x2 - x1, z2 - z1); c, s = (x2 - x1) / L, (z2 - z1) / L
        k = EA / L * np.outer([-c, -s, c, s], [-c, -s, c, s]); d = [2*i, 2*i+1, 2*j, 2*j+1]; K[np.ix_(d, d)] += k
    for n, fx, fz in loads: F[2*n] += fx; F[2*n+1] += fz
    free = [q for q in range(2*N) if q not in fixed]; u = np.zeros(2*N)
    u[free] = np.linalg.solve(K[np.ix_(free, free)], F[free])
    R = K @ u - F
    out = []
    for i, j, EA, kind in mem:
        (x1, z1), (x2, z2) = nodes[i], nodes[j]; L = math.hypot(x2 - x1, z2 - z1); c, s = (x2 - x1) / L, (z2 - z1) / L
        out.append(EA / L * ((u[2*j] - u[2*i]) * c + (u[2*j+1] - u[2*i+1]) * s))   # + tension
    return np.array(out), R, u

def build(s, xe, d, ztc, D_rod):
    n = max(1, math.ceil((xe - 45) / 100.)); p = (xe - 45) / n
    tx = [45 + i * p for i in range(n + 1)]; tx = sorted(set([-x for x in tx] + tx))
    bx = [0.] + [45 + (i + .5) * p for i in range(n)] + [xe]; bx = sorted(set([-x for x in bx] + bx))
    zb = ztc - d; nodes = []; T = {}; B = {}
    for x in tx: T[round(x, 3)] = len(nodes); nodes.append((x, ztc))
    for x in bx: B[round(x, 3)] = len(nodes); nodes.append((x, zb))
    SL = len(nodes); nodes.append((-s, ztc)); SR = len(nodes); nodes.append((s, ztc))
    EAp, EAc, RIG = E_PVC * A_PVC, E_CF * math.pi * D_rod**2 / 4, 1e9
    mem = []
    tk, bk = sorted(T), sorted(B)
    for a, b in zip(tk, tk[1:]): mem.append((T[a], T[b], EAp, 'top'))
    for a, b in zip(bk, bk[1:]): mem.append((B[a], B[b], EAp, 'bot'))
    for x in bk:
        if abs(abs(x) - xe) < 1e-6: continue
        nb = sorted(tk, key=lambda t: abs(t - x))[:2]
        for t in nb: mem.append((B[x], T[t], EAc, 'diag'))
    for sg, S in ((-1, SL), (1, SR)):
        te, be = T[round(sg * xe, 3)], B[round(sg * xe, 3)]
        mem += [(te, be, RIG, 'post'), (S, te, RIG, 'shoe'), (S, be, RIG, 'shoe')]
    fixed = [2*SL, 2*SL+1, 2*SR+1]
    return nodes, mem, fixed, T, B, p, (SL, SR)

def node_at(T, xt):
    c = [t for t in T if 0 < t <= xt + 1e-6]; return max(c) if c else min(t for t in T if t > 0)

def analyse(car, v, d, D_rod, ys=(-80., 100.), loads_override=None):
    """returns dict of margins (min over LC1, LC3, reverse) and joint demands for one car / speed / depth."""
    Wc, Wo, sh = car['Wc'], car['Wo'], car['sh']; s, xe = Wc / 2 - 10, Wo / 2 - 10
    ztc = max(sh + 14, ZB_MIN + d)
    nodes, mem, fixed, T, B, p, (SL, SR) = build(s, xe, d, ztc, D_rod)
    k = k_of(v); bl = loads_override(k) if loads_override else beam_loads(k)
    V = 700. * k                                              # forward per side (both trusses)
    cases = [('LC1', bl['LC1'][0], 0., 0.), ('LC3', bl['LC3'][0], V, 1.)]
    kr = min(k, 0.25); W2 = beam_loads(kr)['LC1'][0]          # reverse: <= 4 km/h, weight only + reversed forward
    cases.append(('REV', [w * 255. / 850. for w in W2], 700. * kr, -1.))
    m = dict(chord=99., chord_buck=99., diag_t=99., diag_c=99., shoe_bend=99., ledge=99.)
    J = dict(dF=0., dF_end=0., Fdiag=0., R_dn=0., R_up=0., Ncomp_bot=0., Ncomp_top_out=0.)
    EIp = E_PVC * I_PVC; EIr = rodEI(D_rod)
    for lc, (Pf, Pr), Vh, sgn in cases:
        for ti, P in enumerate((Pf, Pr)):
            xl = node_at(T, 138.) if ti == 0 else node_at(T, 45.)
            ld = [(T[round(xl, 3)], 0., -P), (T[round(-xl, 3)], 0., -P)]
            f, R, _ = solve(nodes, mem, fixed, ld)
            # horizontal girder chord force (top chords): front tension / rear compression for a forward stop
            hs = (1 if ti == 0 else -1) * sgn
            for (i, j, EA, kind), F in zip(mem, f):
                (x1, z1), (x2, z2) = nodes[i], nodes[j]; L = math.hypot(x2 - x1, z2 - z1)
                if kind == 'top':
                    xin = min(abs(x1), abs(x2)); F = F + hs * Vh * (s - max(xin, 45.)) / B_GIRDER
                if kind in ('top', 'bot'):
                    m['chord'] = min(m['chord'], F_PVC * A_NET / abs(F) if abs(F) > 1e-9 else 99.)
                    if F < 0:
                        m['chord_buck'] = min(m['chord_buck'], euler(EIp, L) / -F)       # in plane, between nodes
                        if kind == 'bot': J['Ncomp_bot'] = max(J['Ncomp_bot'], -F)
                        elif max(abs(x1), abs(x2)) > 45.01: J['Ncomp_top_out'] = max(J['Ncomp_top_out'], -F)
                if kind == 'diag':
                    J['Fdiag'] = max(J['Fdiag'], abs(F))
                    if abs(F) < 1e-6: continue
                    if F > 0: m['diag_t'] = min(m['diag_t'], F_CF * math.pi * D_rod**2 / 4 / F)
                    else: m['diag_c'] = min(m['diag_c'], euler(EIr, L) / -F)
            # chord force jumps at nodes (truss only, before girder: the saddle takes its own share)
            for dct, kind in ((T, 'top'), (B, 'bot')):
                for x, n in dct.items():
                    Fs = [F for (i, j, EA, kk), F in zip(mem, f) if kk == kind and n in (i, j)]
                    if len(Fs) == 2: J['dF'] = max(J['dF'], abs(Fs[0] - Fs[1]))
                    elif len(Fs) == 1: J['dF_end'] = max(J['dF_end'], abs(Fs[0]))
            Rv = R[2*SR+1]                                    # support force on the truss, + up (= shoe pushed down)
            if Rv > 0: J['R_dn'] = max(J['R_dn'], Rv)
            else: J['R_up'] = max(J['R_up'], -Rv)
            m['shoe_bend'] = min(m['shoe_bend'], PETG_B * 30 * 30**2 / 6 / (abs(Rv) * (s - xe)) if Rv else 99.)
            if Rv > 0: m['ledge'] = min(m['ledge'], LEDGE_BR / Rv)
    # out-of-plane chord buckling with braces at the girder stations (+-45, +-x_e) for the top, bottom ties at the same
    nx = max(1, math.ceil((xe - 45) / 110.)); bay = (xe - 45) / nx          # girder X bays (rungs at each station)
    m['top_oop'] = euler(EIp, bay) / J['Ncomp_top_out'] if J['Ncomp_top_out'] else 99.
    L_bot = math.sqrt(math.pi**2 * EIp / (2 * J['Ncomp_bot'])) if J['Ncomp_bot'] else 999.
    # girder X diagonal (tension only) per side: V / sin(phi)
    Lx = math.hypot(bay, B_GIRDER); Fx = 700. * k * Lx / B_GIRDER         # tension-only X, 8 mm carbon
    m['X_t'] = F_CF * math.pi * 8**2 / 4 / Fx
    m['rung'] = euler(rodEI(8), B_GIRDER) / (700. * k)        # 8 mm carbon rung at x_e, takes V in compression
    # joints: sizing, not pass/fail (capped)
    nb = max(1, math.ceil(2 * J['dF'] / BOLT)); nbe = max(1, math.ceil(2 * J['dF_end'] / min(BOLT, TEAR_PVC)))
    emb = 2 * J['Fdiag'] / (TAU_BOND * math.pi * D_rod); embx = 2 * Fx / (TAU_BOND * math.pi * 8)
    m['joints'] = min(BOLT * 3 / J['dF'] if J['dF'] else 99., min(BOLT, TEAR_PVC) * 3 / J['dF_end'] if J['dF_end'] else 99.,
                      TAU_BOND * math.pi * D_rod * 40. / J['Fdiag'], TAU_BOND * math.pi * 8 * 40. / Fx)  # caps: 3 M5/node, 40 mm sockets
    up = J['R_up']; fwd = 350. * k
    m['shoe_up'] = M5BAR / up if up else 99.
    m['shoe_fwd'] = BOSS30 / fwd if fwd else 99.
    mm = {kk: round(vv, 2) for kk, vv in m.items()}
    lift = ztc + CAP - (sh + 72.)
    st = {kk: vv for kk, vv in m.items() if kk != 'joints'}
    return dict(m=mm, min=min(m.values()), min_st=min(st.values()), gov=min(m, key=m.get), gov_st=min(st, key=st.get), J={kk: round(vv) for kk, vv in J.items()}, n_bolt=nb, n_bolt_end=nbe,
                embed=round(emb), embed_X=round(embx), nx=nx, L_bot_brace=round(L_bot), Fx=round(Fx), p=round(p), ztc=ztc, lift=round(lift), s=s, xe=xe,
                nodes=nodes, mem=mem, T=T, B=B, screws_up=math.ceil(2 * up / PULL), screws_fwd=math.ceil(2 * fwd / SCREW_SH))

def mass(car, d, D_rod, r):
    s, xe = r['s'], r['xe']; nodes, mem = r['nodes'], r['mem']
    top = 2 * xe + 30; bot = 2 * xe + 30
    diags = [math.hypot(nodes[j][0] - nodes[i][0], nodes[j][1] - nodes[i][1]) for i, j, _, k in mem if k == 'diag']
    cut_d = [round(L - 28 + 2 * EMBED) for L in diags]
    nn = len(r['T']) + len(r['B']) - 4                      # chord nodes (end nodes are in the end frames)
    nx = r['nx']; Lx = math.hypot((xe - 45) / nx, B_GIRDER); cut_x = round(Lx - 28 + 2 * EMBED); cut_rung = round(B_GIRDER - 28 + 2 * EMBED)
    kg_pvc = 2 * (top + bot) * A_PVC * 1.4e-3 / 1000
    kg_cf = (2 * sum(cut_d) * math.pi * D_rod**2 / 4 + 2 * 2 * nx * cut_x * math.pi * 64 / 4 + 2 * nx * cut_rung * math.pi * 64 / 4) * RHO_CF / 1000
    kg_nodes = 2 * nn * 15 / 1000                            # ~15 g per chord node (ESTIMATE)
    kg_ends = 4 * (30 * 30 * (d + 30) * 0.4 * 1.27e-3 + 20) / 1000   # printed end post + ledge shoe, 40 % fill
    n_bolts = 2 * nn * r['n_bolt'] + 4 * 2 * r['n_bolt_end'] + 4 * 2      # chord bolts + chord-end bolts + 2 M5 + bar per shoe
    nt = 2 * math.ceil(xe / min(r['L_bot_brace'], xe)) + 1      # bottom-plane ties (8 mm CF, 161) + 1 bottom X per side
    kg_cf += (nt * cut_rung + 2 * 2 * cut_x) * math.pi * 64 / 4 * RHO_CF / 1000 + nt * 2 * 0.006
    kg_b = n_bolts * 4 / 1000
    return dict(kg=round(kg_pvc + kg_cf + kg_nodes + kg_ends + kg_b, 2), kg_parts=dict(pvc=round(kg_pvc, 2), cf=round(kg_cf, 2),
                nodes=round(kg_nodes, 2), ends=round(kg_ends, 2), bolts=round(kg_b, 2)),
                parts=dict(pvc=4, cf_diag=2 * len(diags), cf_X=4 * nx + 4, cf_rung=2 * nx, cf_bot_ties=nt, nodes=2 * nn, end_frames=4, bolts=n_bolts),
                cut=dict(pvc_top=round(top), pvc_bot=round(bot), cf_diag=sorted(set(cut_d)), cf_X=cut_x, cf_rung=cut_rung))

# ---------------- controls ----------------
log('\nCONTROLS')
c = CL[-1]; s, xe = c['Wc'] / 2 - 10, c['Wo'] / 2 - 10
nodes, mem, fixed, T, B, p, _ = build(s, xe, 150., 169., 8)
ld = [(T[round(45., 3)], 0., -1000.), (T[round(-45., 3)], 0., -1000.)]
f, R, u = solve(nodes, mem, fixed, ld)
Fmid = [F for (i, j, EA, k), F in zip(mem, f) if k == 'top' and abs(nodes[i][0] + nodes[j][0]) < 1e-6][0]
log(f'  C1 truss vs hand M/d: top chord mid {Fmid:.0f} N, hand -1000*(s-45)/150 = {-1000 * (s - 45) / 150:.0f} N; reactions {R[fixed[1]]:.0f}/{R[fixed[2]]:.0f} (1000 up each)')
OUT['C1'] = (round(Fmid), round(-1000 * (s - 45) / 150))
fs = {v: round(min(free_span(SEC[4], k_of(v), cc['Wc'] / 2 - 10) for cc in CL), 2) for v in (8., 6., 4.)}
log(f'  C2 NEG reproduce r6pvc free span, single PVC 20x2, worst car: 8/6/4 km/h {fs[8.]}/{fs[6.]}/{fs[4.]} (r6pvc log 0.09/0.15/0.26)')
log(f'     r6pvc PVC 40x3 8 km/h: {free_span(SEC[0], 1.0, CL[-1]["Wc"] / 2 - 10):.2f} (r6pvc 0.59)')
log(f'  C3 NEG diagonals removed = 2 loose PVC 20 pipes sharing the load: 8/6/4 km/h {2*fs[8.]:.2f}/{2*fs[6.]:.2f}/{2*fs[4.]:.2f} -> RED')
r = analyse(CL[-1], 8., 25., 8); log(f'  C4 NEG truss 25 mm deep, widest, 8 km/h: min {r["min"]:.2f} ({r["gov"]}) -> must be red')
# no X-brace: each truss bends sideways as 2 PVC pipes
for v in (8., 6., 4.):
    k = k_of(v); worst = min(F_PVC * 2 * I_PVC / 10 / (350. * k * (cc['Wc'] / 2 - 10 - 45)) for cc in CL)
    log(f'  C5 NEG no X-brace, forward on each truss = 2 pipes in weak-axis bending, worst car, {v:.0f} km/h: {worst:.2f}')
    OUT.setdefault('C5_noX', {})[v] = round(worst, 2)
r1 = analyse(CL[-1], 8., 150., 8)
log(f'  C6 NEG one M5 per chord node, widest 8 km/h d150: node dF {r1["J"]["dF"]} N -> {BOLT / r1["J"]["dF"]:.2f}x; diag bonded 10 mm only: '
    f'{TAU_BOND * math.pi * 8 * 10 / r1["J"]["Fdiag"]:.2f}x -> must be red')
log(f'  C7 lead estimate: 20 mm PVC hot axial {A_PVC * F_PVC:.0f} N gross / {A_NET * F_PVC:.0f} net -> 150 deep couple {A_PVC * F_PVC * .15:.0f} / {A_NET * F_PVC * .15:.0f} N.m;'
    f' front-truss demand widest 8 km/h at x45 {987 * (CL[-1]["Wc"] / 2 - 10 - 45) / 1000:.0f} N.m (x2 {2 * 987 * (CL[-1]["Wc"] / 2 - 10 - 45) / 1000:.0f}), at x138 {987 * (CL[-1]["Wc"] / 2 - 10 - 138) / 1000:.0f}')

# ---------------- per car, per speed: minimum depth ----------------
DS = list(range(40, 261, 5))
log('\nPER CAR (min depth passing 2x with 6 mm, else 8 mm rods; d_avail = sh + 50 at lift <= 30)')
rows = []
for car in CL:
    d_av = car['sh'] + 20 + LIFT_MAX - 0.0
    row = dict(id=car['id'], name=car['name'], Wc=round(car['Wc']), Wo=round(car['Wo']), sh=round(car['sh']), d_avail=round(d_av), bat=car['bat'])
    for v in (8., 6., 4.):
        best = None
        for D in (6, 8):                                    # smallest rod whose joints also pass (40 mm socket cap)
            for d in DS:
                r = analyse(car, v, d, D)
                if r['min_st'] >= 2.0 and (r['min'] >= 2.0 or D == 8): best = (d, D, r); break
            if best and best[2]['min'] >= 2.0: break
            best = best if D == 8 else None
        if best:
            d, D, r = best; fits = d <= d_av
            dd = min(d_av, 200.) if fits else d                  # build depth: deepest that fits (stiffer), capped 200
            dd = max(d, 5 * math.floor(dd / 5)); rb = analyse(car, v, dd, D)
            if rb['min_st'] < 2.0 or rb['min'] < min(2.0, r['min']): dd, rb = d, r
            ms = mass(car, dd, D, rb)
            row[f'v{v:.0f}'] = dict(d_req=d, rod=D, fits=fits, d_build=dd, margin=round(rb['min'], 2), gov=rb['gov'], margin_st=round(rb['min_st'], 2), gov_st=rb['gov_st'], lift=rb['lift'], embed_X=rb['embed_X'], nx=rb['nx'],
                                   n_bolt=rb['n_bolt'], n_bolt_end=rb['n_bolt_end'], embed=rb['embed'], L_bot_brace=rb['L_bot_brace'],
                                   J=rb['J'], Fx=rb['Fx'], m=rb['m'], screws_up=rb['screws_up'], screws_fwd=rb['screws_fwd'], **ms)
            log(f"  {car['id'][:30]:30s} Wo {car['Wo']:3.0f} sh {car['sh']:3.0f} {v:.0f} km/h: d_req {d:3d} rod {D} fits {'Y' if fits else 'N'} (avail {d_av:.0f});"
                f" build {dd:.0f}: struct {rb['min_st']:.2f} ({rb['gov_st']}), with joints {rb['min']:.2f} ({rb['gov']}), lift {rb['lift']:+d}; bolts/node {rb['n_bolt']} end {rb['n_bolt_end']};"
                f" embed {rb['embed']}/{rb['embed_X']}(X) mm; bottom brace <= {rb['L_bot_brace']} mm; {ms['kg']} kg")
        else:
            rr = max((analyse(car, v, d, 8) for d in DS), key=lambda q: q['min_st'])
            row[f'v{v:.0f}'] = dict(d_req=None, best=round(rr['min_st'], 2), gov=rr['gov_st'], m=rr['m'])
            log(f"  {car['id'][:30]:30s} {v:.0f} km/h: NO depth passes; best {rr['min_st']:.2f} ({rr['gov_st']}) {rr['m']}")
    rows.append(row)
OUT['rows'] = rows

# ---------------- alternative: trusses straight under the chair bolt rows (y -33.4 / +54.5) ----------------
def bl_rows(k):
    ys = [-33.4, 54.5]; yb = sum(ys) / 2; s2 = sum((y - yb)**2 for y in ys); ycg = (-33.4 + 54.5) / 2
    lin = lambda P, M: [(P / 2 + (M - P * yb) * (y - yb) / s2) / 2 for y in ys]
    U = 2124. * k; D = U + 255.
    return {'LC1': (lin(850., 850. * ycg), 0.), 'LC3': (lin(255., -90 * D - 54.5 * U), 1400. * k / 4)}
log('\nALT trusses under the bolt rows (y -33.4/+54.5), widest car: per-side loads ' + str([round(x) for x in bl_rows(1.)['LC3'][0]]))
for v in (8., 6., 4.):
    dq = next((d for D in (6, 8) for d in DS if analyse(CL[-1], v, d, D, loads_override=bl_rows)['min_st'] >= 2), None)
    log(f'  {v:.0f} km/h: d_req {dq}')
    OUT.setdefault('alt_boltrows', {})[v] = dq

# lateral stiffness: girder deflection, widest, 8 km/h (chord-axial only + X stretch), vs no X (2 pipes per truss)
c = CL[-1]; s = c['Wc'] / 2 - 10; a = s - 45; L = 2 * s; P = 700.
EIg = E_PVC * A_PVC * B_GIRDER**2 / 2
dg = P * a * (3 * L**2 - 4 * a**2) / (24 * EIg)
Lx = math.hypot((c['Wo'] / 2 - 10 - 45) / 2, B_GIRDER); dx = (P * Lx / B_GIRDER) * Lx / (E_CF * math.pi * 9) * Lx / B_GIRDER
EIn = 2 * 2 * E_PVC * I_PVC
dn = P * a * (3 * L**2 - 4 * a**2) / (24 * EIn)
log(f'\nLATERAL widest car 8 km/h (700 N per side): girder sway {dg + dx:.1f} mm with X (chords {dg:.1f} + X {dx:.1f}); no X {dn:.0f} mm (linear, would break first)')
OUT['lateral'] = dict(with_X=round(dg + dx, 1), no_X=round(dn))
json.dump(OUT, open(HERE + 'r7truss_checks.json', 'w'), indent=1, default=str)
open(HERE + 'r7truss_checks.log', 'w').write('\n'.join(LOG) + '\n')
