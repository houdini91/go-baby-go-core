# lane 32 IN PLACE (was lane 28's file) (reviews2 mech-strength finding 1):
#   - CUT_T is honoured for EVERY case (it was only set by plug_strength's 'tip' case; a 'ribs'/'lowrib' run at another section kept
#     the throat cut), and the plug check is a function plug_x(rows, sec) that takes a REAL (mesh) section: A, I_vert, I_lat, the
#     centroid (d', z) and the EXTREME FIBRE distances both sides (lane 28 used hz/2 = 45 and wd/2 = 8.5 about a fixed (11, 255):
#     unconservative once the centroid moves, e.g. to z 264 at the pin bores). The moment is taken about the section's centroid.
#   - importable: solve(VEC, dname) -> rows (the contact solve does not depend on the cut), so a t' sweep solves once per load case.
#   - writes its json into l32/ (lane 28's wrote into l28/).
# lane 28 copy of l25/strength_d.py: + env CUT_T (the plug section's t', default T_FRONT + 1 = the throat)
# lane 25 copy of l22/strength_d.py (unchanged): re-confirms the E8 bolt + pocket (the same as lane 22; the direct-press layout does not change them).
# lane 20, Concept A (straight push + sliding bolt): the xi / xb contact model (exhaust/xi_strength.py via h2h_strength.py: r5b rigid
# carrier, unilateral Winkler contacts, zero gaps, all 8 arm/kit/pad settings, lean = pad centre, corner = pad corners; allowables
# bearing 25 (wing dent onset), Xa 40, S 22 MPa; ESTIMATE) with the X socket as a PLAIN PUSH:
#   - no teeth, no catch, no cam bosses, no collar-on-ring contact (the 5.5 neck keeps the collar off the wing);
#   - walls, throat floor + ceiling, rear floor, seat (rear ceiling + wedges), rear face (push) as in xi 'plain push';
#   - the BOLT: one patch on the pocket's front face, normal on the carrier n = (0.608, 0.796, 0) in (d', t', z) (the face contains
#     the press direction U = -x: a pull has no component along the bolt's travel), area = flat after the R1.5 rounds.
# Bolt part: cantilever along U from the plug face, loaded along n at a; section w_n x h (printed flat: in-layer 40 / 22 MPa);
# bearing on the same flat (25). Plug: the throat section with the bar slot (A, I from spec_a). 60 C: PETG allowables / 3
# (r5 strength.md:55), the carbon fuse unchanged.
# Variants (env A_VARIANT): U1 = as specified (one bolt, travel along -x); U2 = two bolt tongues; D1 = bolt square to the wall;
# D1T = D1 with a 27-tall bolt.
# lane 21 copy: D1T default; arm AND tenon fuse per load direction from l21/armfwd.json (DIRFUSE=0: the r5b lateral fuse constants);
# env E (engagement), ZB 'z0,z1' (bolt band) for the smallest-fix scan. usage: [TAG=..] [E=..] [ZB=..] <py> l21/strength_d.py
# (lane 20 usage) A_VARIANT=U1|U2|D1 models/seating/laterals/viewer/.venv/bin/python l20/strength_a.py [mu]  (writes l20/strength_a_<VAR>.json)
import os, sys, json, math
MU_ARG = float(sys.argv[1]) if len(sys.argv) > 1 else 0.2
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); import spec_a as S
# skill: the xi contact model lives in the repo (viewer/exhaust/xi_strength.py -> h2h_strength.py -> review_r5/cad/strength_r5b): env GBG_EXHAUST
EX = os.path.abspath(os.path.expanduser(os.environ.get('GBG_EXHAUST', 'models/seating/laterals/viewer/exhaust')))
if not os.path.exists(os.path.join(EX, 'xi_strength.py')): sys.exit('GBG_EXHAUST=%s has no xi_strength.py (could not look: not a pass)' % EX)
OUTD = os.path.abspath(os.environ.get('OUT', os.getcwd()))   # abspath NOW: the strength_r5b chain chdir()s into the repo
AF = json.load(open(os.path.join(H, 'armfwd.json')))   # l21/armfwd.py: arm + fuse per direction, r5b method
src = open(os.path.join(EX, 'xi_strength.py')).read().replace("HERE = os.path.dirname(os.path.abspath(__file__))", "HERE = %r" % EX, 1).rsplit("def xmount(", 1)[0]
g = {'__file__': os.path.join(EX, 'xi_strength.py')}; exec(src, g)
base, peak, ARM, FUSE_SF, P = (g[k] for k in ('base', 'peak', 'ARM', 'FUSE', 'P'))
D0, D1, Z0, Z1, T_END = g['D0'], g['D1'], g['Z0'], g['Z1'], g['T_END']
VAR = os.environ.get('A_VARIANT', 'D1T')
BANDS = [S.SL_Z]
if VAR == 'U2':      # one-piece slider along -x with TWO bolt tongues (z 232-256 and 272-296, above the upper static pin)
    BANDS = [S.SL_Z, (272.0, 296.0)]
elif VAR in ('D1', 'D1T'):    # bolt travels SQUARE to the socket wall (along -d'): face normal t', 90 deg wall edge (setback 1.5), no face factor
    S.XH = (1.0, 0.0); S.N_BOLT = (0.0, 1.0); S.FLAT_S = (1.5, S.E_BOLT - 1.5)
    if VAR == 'D1T':  # + taller bolt z 230.5-257.5 (27; the spot faces end at 227.6 / 260.4)
        S.SL_Z = (230.5, 257.5); S.FLAT_Z = (232.0, 256.0); S.BOLT_H = 27.0; BANDS = [S.SL_Z]
    S.BOLT_FLAT_A = (S.FLAT_S[1] - S.FLAT_S[0]) * (S.FLAT_Z[1] - S.FLAT_Z[0]); S.T_F = -2.2; S.POCKET_T = (-2.2, -2.2 + 11.5)
E_ = float(os.environ.get('E', S.E_BOLT)); ZB = os.environ.get('ZB')
if E_ != S.E_BOLT or ZB:
    S.E_BOLT = E_; S.FLAT_S = (1.5, E_ - 1.5); S.BOLT_LEVER = E_ / 2 + 0.35
    if ZB: z0, z1 = map(float, ZB.split(',')); S.SL_Z = (z0, z1); S.FLAT_Z = (z0 + 1.5, z1 - 1.5); S.BOLT_H = z1 - z0; BANDS = [S.SL_Z]
    S.BOLT_FLAT_A = (S.FLAT_S[1] - S.FLAT_S[0]) * (S.FLAT_Z[1] - S.FLAT_Z[0])
TAG = os.environ.get('TAG', VAR)
NB = len(BANDS)
MS = -4.0                                       # model d' = S d' - 4 (model D1 15.5 = S 19.5)
FUSE_N = 348.0
def build(ns):
    np = ns['np']; TF = ns['T_FRONT']
    def area(fn, a0, a1, b0, b1, n0, n1):
        da, db = (a1 - a0) / n0, (b1 - b0) / n1
        return [fn(a0 + da * (i + .5), b0 + db * (j + .5), da * db) for i in range(n0) for j in range(n1)]
    PT = {}; t0 = TF + 3.0
    PT['inner wall'] = np.array(area(lambda t, z, A: (D0, t, z, 1, 0, 0, 0.0, A), t0, T_END - 1, Z0 + 6, Z1 - 6, 8, 16), float)
    # outer (parent) wall: minus the pocket opening band
    ow = [r for r in area(lambda t, z, A: (D1, t, z, -1, 0, 0, 0.0, A), t0, T_END - 1, Z0 + 6, Z1 - 6, 8, 16)
          if not (S.POCKET_T[0] - 0.5 <= r[1] <= S.POCKET_T[1] + 0.5 and S.SL_Z[0] - 0.5 <= r[2] <= S.SL_Z[1] + 0.5)]
    PT['outer wall'] = np.array(ow, float)
    PT['seat + wedges (top)'] = np.array(area(lambda d, t, A: (d, t, Z1, 0, 0, -1, 0.0, A), D0 + 2, D1 - 2, -6.0, T_END, 6, 6), float)
    PT['throat ceiling'] = np.array(area(lambda d, t, A: (d, t, Z1, 0, 0, -1, 0.0, A), D0 + 2, D1 - 2, t0, -6.0, 6, 4), float)
    PT['throat floor'] = np.array(area(lambda d, t, A: (d, t, Z0, 0, 0, 1, 0.0, A), D0 + 2, D1 - 2, t0, -6.0, 6, 4), float)
    PT['rear floor'] = np.array(area(lambda d, t, A: (d, t, Z0, 0, 0, 1, 0.0, A), D0 + 2, D1 - 2, -6.0, T_END, 6, 6), float)
    PT['rear face'] = np.array(area(lambda d, z, A: (d, T_END, z, 0, -1, 0, 0.0, A), D0 + 2, D1 - 2, Z0 + 6, Z1 - 12, 6, 12), float)
    nd, nt = S.N_BOLT
    pts = []
    for zb in BANDS:
        for s in np.linspace(S.FLAT_S[0], S.FLAT_S[1], 3):
            for z in np.linspace(zb[0] + 1.5, zb[1] - 1.5, 6):
                d = S.WALL_D + S.XH[0] * s; t = S.POCKET_T[0] + S.XH[1] * s
                pts.append((d + MS, t, z, nd, nt, 0, 0.0, S.BOLT_FLAT_A / 18))
    PT['bolt (pocket front face)'] = np.array(pts, float)
    return PT

def default_sec(ns):
    """lane 28 behaviour as a section dict (idealised PLUG_SEC, centre (11, 255), fibres hz/2 / wd/2), at CUT_T (env) or the throat."""
    A_, Iz, Id_, wd, hz = S.PLUG_SEC
    t = float(os.environ['CUT_T']) if os.environ.get('CUT_T') else ns['T_FRONT'] + 1.0
    if os.environ.get('MSEC'):   # a real section (json from l32/plug_sweep.py)
        return json.loads(os.environ['MSEC'])
    return dict(t=t, A=A_, Iv=Iz, Il=Id_, dc=11.0, zc=255.0, cz=hz / 2, cd=wd / 2, wd=wd, hz=hz)
_CC = {}
def contacts(rows):
    """per solved row: (positions, force vectors) of the loaded contacts (f > 0), cached (vectorised form of lane 28's loop)."""
    import numpy as np
    k = id(rows)
    if k not in _CC:
        out = []
        for r_, (f, Am, nms, grp), *_ in rows:
            f = np.asarray(f, float); Am = np.asarray(Am, float); m = f > 0
            out.append((Am[m, :3], f[m, None] * Am[m, 3:6]))
        _CC[k] = (rows, out)
    return _CC[k][1]
def plug_x(rows, sec, mode=None):
    """min safety factor (x the allowables) of the plug section 'sec' (S frame d', z) over the solved rows; loads behind t' sec['t'].
    mode 'L28' (lane 28's formula: abs-sum of the axial + both bendings at the fibres cz / cd about (dc, zc)); mode 'LIN' (needs
    sec['pts'] = the section's cell centres): the beam-theory normal stress FIELD sigma = N/A - M_d (z - zc)/I_v + M_z (d' - dc)/I_l
    (r x e_t = (d'-dc) e_z - (z-zc) e_d', right-handed (d', t', z)) and its max |sigma| over the real cells (a stadium's z extreme is at
    d' ~ 11, where the lateral term is ~0: the abs-sum of two extremes that never coincide over-reads). Torsion term as lane 28."""
    import numpy as np
    mode = mode or ('LIN' if 'pts' in sec else 'L28')
    cen = np.array([sec['dc'] + MS, sec['t'], sec['zc']]); worst = 9e9
    if mode == 'LIN':
        if '_np' not in sec: sec['_np'] = np.asarray(sec['pts'], float)
        P_ = sec['_np']; dd = P_[:, 0] - sec['dc']; zz = P_[:, 1] - sec['zc']
    for PV in contacts(rows):
        Pp, Vv = PV; m = Pp[:, 1] > cen[1]; Fv = Vv[m].sum(0); Mv = np.cross(Pp[m] - cen, Vv[m]).sum(0)
        if mode == 'LIN':
            s = 1.4 * np.abs(Fv[1] / sec['A'] - Mv[0] * zz / sec['Iv'] + Mv[2] * dd / sec['Il']).max()
        else:
            s = 1.4 * (abs(Fv[1]) / sec['A'] + abs(Mv[0]) * sec['cz'] / sec['Iv'] + abs(Mv[2]) * sec['cd'] / sec['Il'])
        tt = 1.5 * math.hypot(Fv[0], Fv[2]) / sec['A'] + abs(Mv[1]) / (0.29 * sec['wd'] ** 2 * sec['hz'] * 0.8)
        q = math.sqrt((s / 40) ** 2 + (tt / 22) ** 2)
        if q > 0: worst = min(worst, 1 / q)   # no load behind the cut: nothing to carry
    return worst
def solve(VEC, dname):
    """the contact solve for one load vector: rows per (lean | corner); independent of the plug cut."""
    ns = {}; exec(base, ns); PT = build(ns); np = ns['np']; L = ns['L']; out = {}
    for nm, where in (('lean', 'centre'), ('corner', 'corners')):
        rows = []
        for cfg in ns['CONFIGS']:
            pts = L.pad_points(*cfg)
            for Pw in ([pts['centre']] if where == 'centre' else pts['corners']):
                f, M = L.wrench(np.array(VEC, float), Pw)
                r, u, err, fp = L.solve(f, M, PT); rows.append((r, fp, f, M))
        out[nm] = rows
    return out, ns
LOADS = (('lateral +x (out)', [300., 0, 0]), ('inward -x', [-300., 0, 0]), ('forward -y (pull-out)', [0, -300., 0]), ('back +y (push)', [0, 300., 0]), ('up +z', [0, 0, 300.]), ('down -z', [0, 0, -300.]))
def run(VEC, mu, dname):
    ns = {}; exec(base, ns); PT = build(ns); np = ns['np']; L = ns['L']
    out = {}
    for nm, where in (('lean', 'centre'), ('corner', 'corners')):
        rows = []
        for cfg in ns['CONFIGS']:
            pts = L.pad_points(*cfg)
            for Pw in ([pts['centre']] if where == 'centre' else pts['corners']):
                f, M = L.wrench(np.array(VEC, float), Pw)
                r, u, err, fp = L.solve(f, M, PT); rows.append((r, fp, f, M))
        names = list(PT)
        sf_w = 25 / peak(rows, names)
        Nb = max(r_['bolt (pocket front face)']['F'] for r_, *_ in rows)
        if VAR in ('D1', 'D1T'): w = 11.0
        a = S.BOLT_LEVER; w = S.BOLT_WN if VAR not in ('D1', 'D1T') else 11.0; h = S.BOLT_H
        # friction on the face (mu) adds a tangential load along U: it can only resist the bolt's motion, never drive it (face // U)
        Nb1 = Nb / NB; sig = 6 * Nb1 * a / (h * w * w); tau = 1.5 * Nb1 / (h * w); brg = Nb1 / S.BOLT_FLAT_A
        sf_bolt = min(40 / max(sig, 1e-9), 22 / max(tau, 1e-9), 25 / max(brg, 1e-9))
        # plug section at the throat with the slider slot (spec_a.PLUG_SEC): loads behind it
        worst_plug = 9e9
        worst_plug = plug_x(rows, default_sec(ns))
        items = {'wing dent': sf_w, 'bolt (kit)': sf_bolt, 'plug at the throat (kit)': worst_plug, 'arm (kit)': AF[dname + (' centre' if nm == 'lean' else ' corners')]['arm_sf'], 'tenon fuse (kit)': AF[dname + (' centre' if nm == 'lean' else ' corners')]['fuse_sf'] if DIRFUSE else FUSE_SF[nm]}
        k = min(items, key=items.get); wf = max(names, key=lambda n: max(r_[n]['pmax'] for r_, *_ in rows))
        first = P * items[k]
        out[nm] = dict(first_gives_N=round(first), part=k, wing_dent_N=round(P * sf_w), worst_wing_face=wf, wing_x_first=round(P * sf_w / first, 2),
                       bolt_load_N=round(Nb), bolt_N=round(P * sf_bolt), bolt_x_fuse=round(P * sf_bolt / FUSE_N, 2),
                       plug_N=round(P * worst_plug), plug_x_fuse=round(P * worst_plug / FUSE_N, 2),
                       hot60_wing_dent_N=round(P * sf_w / 3), hot60_bolt_x_fuse=round(P * sf_bolt / 3 / FUSE_N, 2))
    return out
DIRFUSE = os.environ.get('DIRFUSE', '1') == '1'
DN = {'lateral +x (out)': 'lateral +x', 'inward -x': 'inward -x', 'forward -y (pull-out)': 'forward -y', 'back +y (push)': 'back +y', 'up +z': 'up +z', 'down -z': 'down -z'}
if __name__ == '__main__':
    print(f'variant {TAG}: bolt flat {S.BOLT_FLAT_A:.1f} mm2, z {S.SL_Z}, e {S.E_BOLT}, fuse per direction {DIRFUSE}')
    res = {}
    for name, vec in (('lateral +x (out)', [300., 0, 0]), ('inward -x', [-300., 0, 0]), ('forward -y (pull-out)', [0, -300., 0]), ('back +y (push)', [0, 300., 0]), ('up +z', [0, 0, 300.]), ('down -z', [0, 0, -300.])):
        r = run(vec, MU_ARG, DN[name]); res[name] = r
        for nm in ('lean', 'corner'):
            x = r[nm]
            print(f"{name:22s} {nm:6s} first {x['first_gives_N']:5d} N {x['part']:24s} | wing dent {x['wing_dent_N']:5d} N ({x['worst_wing_face']}) = {x['wing_x_first']:.2f} x first | bolt load {x['bolt_load_N']:4d} N, bolt {x['bolt_x_fuse']:.2f} x fuse | plug {x['plug_x_fuse']:.2f} x fuse | 60C: wing dent {x['hot60_wing_dent_N']} N, bolt {x['hot60_bolt_x_fuse']:.2f} x fuse", flush=True)
    json.dump({'model': 'xi contact model, plain push + bolt (Concept A, spec_a.py, variant %s); ESTIMATE' % VAR, 'mu_note': 'the solver is frictionless; mu only enters the face-angle argument', 'res': res}, open(os.path.join(OUTD, 'strength_d_%s.json' % TAG), 'w'), indent=1)
