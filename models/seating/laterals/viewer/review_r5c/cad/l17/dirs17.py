# lane 17 (mech review finding 3): the xb contact model (l14/xb_strength.py, xi_strength) with 300 N in other directions, lane-16 geometry
# (teeth z 275-288 = 13 high, centre 281.5; catch as built 11 x 1.6 = 17.6 mm2; mu 0.2), the tooth load read per tooth. ESTIMATE.
# Directions in chair coordinates: forward pull -y (child pulls the pad forward / the pad is caught), upward +z, down -z, back +y.
# usage: <py> l17/dirs17.py
import os, sys, json, math
XB = os.path.expanduser('~/gbg-wt/r5c-x/models/seating/laterals/viewer/review_r5c/cad/l14/xb_strength.py')
s = open(XB).read()
head = s.split("FUSE = 348.0; B = 25.0; TT = 6.0")[0]
HERE = os.path.dirname(XB)
g0 = {'__file__': XB}; exec(head.replace("HERE = os.path.dirname(os.path.abspath(__file__))", "HERE = %r" % HERE), g0)
src, HOOK, CATCH0, PLUG0, PLUG1, SECS, EX = (g0[k] for k in ('src', 'HOOK', 'CATCH0', 'PLUG0', 'PLUG1', 'SECS', 'EX'))
FUSE = 348.0; B = 25.0; TT = 6.0
# lane 17: the plug section at t' 4 re-measured on the 54c8 export (taller tooth recess, lane 16): l17/b3_measure_54c8.log
SECS = [s_ for s_ in SECS[:3]] + [(4.0, 799.1, 404595, 14894, 10.63 - 4.0, 260.95, 14.8, 87.6)]
p, pb, hz, Lt, zc, hc, mu = 5.0, 3.4, 13.0, 8.0, 281.5, 1.6, float(sys.argv[1]) if len(sys.argv) > 1 else 0.2
b = math.radians(B); nt, nz = math.cos(b) + mu * math.sin(b), -math.sin(b) + mu * math.cos(b); L_ = math.hypot(nt, nz); nt, nz = nt / L_, nz / L_
patch = ("PT['hook on ledge (pull-out)'] = np.array([(dd, %r, zz, 0, %r, %r, 0.0, %r) for dd in (D0 + 0.5, D1 - 0.5) for zz in np.linspace(%r, %r, 4)], float)"
         % (TT + Lt / 2, nt, nz, pb * hz / 2 / 4, zc - hz / 2 + 1, zc + hz / 2 - 1))
for name, vec in (('lateral +x (out)', '[P,0,0]'), ('forward -y', '[0,-P,0]'), ('up +z', '[0,0,P]'), ('down -z', '[0,0,-P]'), ('back +y', '[0,P,0]')):
    s2 = src.replace("1.5 * hookF / (10 * 10) / 22) ** 2)", "1.5 * hookF / (10 * 10) / 22) ** 2 + 1e-18)").replace(HOOK, patch).replace(CATCH0, "CATCH_A = 11.0 * %r" % hc).replace(PLUG0, PLUG1)
    g = {'__file__': os.path.join(EX, 'xi_strength.py'), 'SECS': SECS, 'PLUG_AT': [None]}; exec(s2, g)
    cap = {}; VEC = eval(vec.replace('P', '300.0'))
    def grab(ns, PT, VEC=VEC):
        L, np = ns['L'], ns['np']; out = {}
        for nm, where in (('lean', 'centre'), ('corner', 'corners')):
            rows = []
            for cfg in ns['CONFIGS']:
                pts = L.pad_points(*cfg)
                for Pw in ([pts['centre']] if where == 'centre' else pts['corners']):
                    f, M = L.wrench(np.array(VEC, float), Pw)
                    r, u, err, fp = L.solve(f, M, PT); rows.append((r, fp, f, M))
            out[nm] = rows
        cap['R'] = out; return out
    g['run_cases'] = grab
    res = g['xmount'](twist=True)
    for nm in ('lean', 'corner'):
        rows = cap['R'][nm]
        Fh = max(r_['hook on ledge (pull-out)']['F'] for r_, *_ in rows)
        # per-tooth split: the max share on one wall (points 0-3 = D0 wall, 4-7 = D1 wall)
        share = 0.0
        for r_, (f, A, nms, grp), *_ in rows:
            gi = nms.index('hook on ledge (pull-out)'); ff = f[grp == gi]
            tot = ff.clip(0).sum()
            if tot > 1: share = max(share, max(ff[:4].clip(0).sum(), ff[4:].clip(0).sum()) / tot)
        Fm = Fh * max(share, 0.5); Ft = Fm * nt
        sf = min(40 / (1.5 * 6 * Ft * p / (hz * Lt * Lt)), 22 / (1.5 * Ft / (hz * Lt)), 25 / (Fm / (pb * hz / 2)))
        r = res[nm]
        print(f"{name:8s} {nm:6s} teeth total {Fh:6.0f} N  worst one-tooth share {share:.2f}  tooth x fuse {300*sf/FUSE:5.2f} | catch load {r['catch_load_N']:5d} catch x fuse {r['catch_N']/FUSE:5.2f} | plug {r['plug_N']} | wing dent {r['wing_dent_N']} ({r['worst_wing_face']}) | first {r['first_gives_N']} {r['part']} | bosses {r['boss_load_N']}->{r['boss_N']}", flush=True)
