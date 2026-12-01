# lane 16 P1 strength (xb15_strength.py / xs_strength method, xi contact model, 300 N lean + corner, all 8 settings, ESTIMATE) with:
#  (1) the side-tooth load read PER TOOTH from the solver's point forces (the reviewer's finding 2: xb/xs took the hook total / 2,
#      but in the corner cases one tooth carries it all) -> tooth x fuse uses the larger tooth's force;
#  (2) the catch bearing area CATCH_A (projected on the plane normal to t') as a parameter;
#  (3) tooth size (protrusion p, depth into the plug pb, height hz) as parameters.
# usage: <py> l16/xb16_strength.py [mu]   (writes l16/xb16_strength.json)
import os, sys, json, math
HERE = os.path.dirname(os.path.abspath(__file__)); EX = os.path.abspath(os.path.join(HERE, '..', '..', '..', 'exhaust'))
xb = open(os.path.join(HERE, '..', 'l15', 'xb15_strength.py')).read().split("FUSE = 348.0")[0]
g0 = {'__file__': os.path.join(HERE, '..', 'l15', 'xb15_strength.py')}; exec(xb, g0)
src, HOOK, CATCH0, PLUG0, PLUG1, SECS = (g0[k] for k in ('src', 'HOOK', 'CATCH0', 'PLUG0', 'PLUG1', 'SECS'))
FUSE = 348.0; B = 25.0; TT = 6.0
MUS = [float(sys.argv[1])] if len(sys.argv) > 1 else [0.2]
CASES = [  # name, p (tooth bending lever), pb (depth into the plug), hz (tooth height), Lt, zc, catch projected area mm2
    ('as built (ca99): catch 11 x 1.6, teeth 10 high', 5.0, 3.4, 10.0, 8.0, 283.5, 11 * 1.6),
    ('catch area 20', 5.0, 3.4, 10.0, 8.0, 283.5, 20.0), ('catch area 25', 5.0, 3.4, 10.0, 8.0, 283.5, 25.0),
    ('catch area 28', 5.0, 3.4, 10.0, 8.0, 283.5, 28.0), ('catch area 31', 5.0, 3.4, 10.0, 8.0, 283.5, 31.0),
    ('catch area 33 (design)', 5.0, 3.4, 10.0, 8.0, 283.5, 33.0), ('catch area 36', 5.0, 3.4, 10.0, 8.0, 283.5, 36.0),
    ('teeth 13 high', 5.0, 3.4, 13.0, 8.0, 283.5, 33.0), ('teeth 4.4 deep', 6.0, 4.4, 10.0, 8.0, 283.5, 33.0),
    ('teeth 13 high + 4.4 deep', 6.0, 4.4, 13.0, 8.0, 283.5, 33.0),
    ('AS BUILT lane 16: teeth z 275-288 (13 high), catch as built', 5.0, 3.4, 13.0, 8.0, 281.5, 11 * 1.6)]
DC = (-1.5 + 15.5) / 2
out = {'model': 'xb15 + per-tooth load (lane 16); ESTIMATE', 'fuse_N': FUSE, 'cases': {}}
for (cn, p, pb, hz, Lt, zc, ca) in CASES:
    for mu in MUS:
        b = math.radians(B); nt, nz = math.cos(b) + mu * math.sin(b), -math.sin(b) + mu * math.cos(b); L_ = math.hypot(nt, nz); nt, nz = nt / L_, nz / L_
        patch = ("PT['hook on ledge (pull-out)'] = np.array([(dd, %r, zz, 0, %r, %r, 0.0, %r) for dd in (D0 + 0.5, D1 - 0.5) for zz in np.linspace(%r, %r, 4)], float)"
                 % (TT + Lt / 2, nt, nz, pb * hz / 2 / 4, zc - hz / 2 + 1, zc + hz / 2 - 1))
        s2 = src.replace(HOOK, patch).replace(CATCH0, "CATCH_A = %r" % ca).replace(PLUG0, PLUG1)
        g = {'__file__': os.path.join(EX, 'xi_strength.py'), 'SECS': SECS, 'PLUG_AT': [None]}; exec(s2, g)
        cap = {}; rc = g['run_cases']
        def grab(ns, PT, _rc=rc): R = _rc(ns, PT); cap['R'] = R; return R
        g['run_cases'] = grab
        res = g['xmount'](twist=True); row = {}
        for nm in ('lean', 'corner'):
            Fhalf = max(r_['hook on ledge (pull-out)']['F'] for r_, *_ in cap['R'][nm]) / 2.0
            Fone = 0.0
            for r_, (f, A, nms, grp), *_ in cap['R'][nm]:
                gi = nms.index('hook on ledge (pull-out)'); s_ = grp == gi
                ff = f[s_]; aa = A[s_]
                for side in (aa[:, 0] < DC, aa[:, 0] > DC):
                    Fone = max(Fone, float(sum(max(x, 0) for x in ff[side])))
            def tooth(Fm):
                Ft = Fm * nt; sig = 1.5 * 6 * Ft * p / (hz * Lt * Lt); tau = 1.5 * Ft / (hz * Lt); brg = Fm / (pb * hz / 2)
                return min(40 / sig, 22 / tau, 25 / brg)
            row[nm] = dict(tooth_x_fuse_equal_split=round(300 * tooth(Fhalf) / FUSE, 2), tooth_x_fuse_per_tooth=round(300 * tooth(Fone) / FUSE, 2),
                           one_tooth_share=round(Fone / (2 * Fhalf), 2), catch_x_fuse=round(res[nm]['catch_N'] / FUSE, 2),
                           wing_dent_x_first=round(res[nm]['wing_dent_N'] / res[nm]['first_gives_N'], 2), worst_wing_face=res[nm]['worst_wing_face'],
                           first_gives=res[nm]['part'], plug_x_first=round(res[nm]['plug_N'] / res[nm]['first_gives_N'], 2))
        k = f'{cn} | p {p} pb {pb} hz {hz} | CATCH_A {ca:.1f} | mu {mu}'; out['cases'][k] = row; print(k, json.dumps(row), flush=True)
json.dump(out, open(os.path.join(HERE, 'xb16_strength.json'), 'w'), indent=1)
