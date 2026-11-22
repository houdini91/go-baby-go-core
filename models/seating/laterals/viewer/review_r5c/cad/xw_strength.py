# Ceiling tooth with the REAL contact (manager decision 2026-11-22, option 1): the plug's recess flank is the tooth's swept path,
# rising toward the rear at ALPHA = 22 deg at the seat (beak_fix_tooth / kinematics), so straight pull-out is a wedge: the tooth's
# rear-bottom corner bears on that flank. Force on the plug = N [(sin a, -cos a) + mu (cos a, sin a)] in (t', z) at impending slip
# (friction resists the plug escaping forward-down along the flank); the floor/walls react the downward part, the catch holds the
# rotation (both already in the xi contact model). Cases mu 0.1 / 0.2 / 0.3.
# Tooth (wing, printed upright, root = layer plane, root length L = h by the 45 deg underside): reaction on the tooth = -(force on
# plug) applied at the bottom corner (lever h). Root: shear 1.5 Ft / (w L) <= 22; across-layer tension
# Kt * 6 Ft h / (w L^2) - Fz_up / (w L) <= 20 (Kt 1.5, the upward push compresses the root); bearing on the flank F / (w * 2) <= 25
# (2 mm band of the R1.5 corner). Also reported: catch, plug, wing dent and first-gives from the same run.
# Run: /home/mikey/go-baby-go-core/models/seating/laterals/viewer/.venv/bin/python xw_strength.py
import os, sys, json, math
HERE5C = os.path.dirname(os.path.abspath(__file__))
EX = os.path.abspath(os.path.join(HERE5C, '..', '..', 'exhaust'))
src = open(os.path.join(EX, 'xi_strength.py')).read().replace("HERE = os.path.dirname(os.path.abspath(__file__))", "HERE = %r" % EX, 1).rsplit("OUT = {'model'", 1)[0]
HOOK = "PT['hook on ledge (pull-out)'] = np.array(area(lambda d, z, A: (d, T_END - 0.3, z, 0, 1, 0, 0.0, A), DC - 5.5, DC + 5.5, Z1 - 6, Z1 + 5, 5, 6), float)"
assert HOOK in src
ALPHA = 22.0; FUSE = 348.0
out = {'model': 'xi_strength contact model; tooth = wedge contact on the swept flank (22 deg) with friction as a tilted normal; ESTIMATE', 'cases': {}}
for w, h in ((13.0, 4.0), (15.0, 4.0), (15.0, 5.0)):
    for mu in (0.1, 0.2, 0.3):
        a = math.radians(ALPHA)
        nt, nz = math.sin(a) + mu * math.cos(a), -math.cos(a) + mu * math.sin(a); L_ = math.hypot(nt, nz); nt, nz = nt / L_, nz / L_
        zc = 300.3 - h                                                     # the tooth's bottom corner
        s2 = src.replace(HOOK, "PT['hook on ledge (pull-out)'] = np.array(area(lambda d, z, A: (d, 9.0, z, 0, %r, %r, 0.0, A), DC - %r / 2, DC + %r / 2, %r, %r, 6, 2), float)" % (nt, nz, w, w, zc, zc + 1.0))
        g = {'__file__': os.path.join(EX, 'xi_strength.py')}; exec(s2, g)
        cap = {}
        rc = g['run_cases']
        def grab(ns, PT, _rc=rc):
            R = _rc(ns, PT); cap['R'] = R; return R
        g['run_cases'] = grab
        res = g['xmount'](twist=True)
        row = {}
        for nm in ('lean', 'corner'):
            # largest tooth reaction over the 8 settings (+ corners), as a (t', z) vector on the plug
            best = (0.0, 0.0, 0.0)
            for r_, *_ in cap['R'][nm]:
                v = r_['hook on ledge (pull-out)']['vec']; Fm = r_['hook on ledge (pull-out)']['F']
                if Fm > best[0]: best = (Fm, v[1], v[2])
            Fm, vt, vz = best                                              # on the plug: +t (back in), -z (down)
            Ft, Fup = abs(vt), max(-vz, 0.0)                               # on the tooth: forward Ft, up Fup (into the root)
            L = h
            tau = 1.5 * Ft / (w * L); sig = 1.5 * 6 * Ft * h / (w * L * L) - Fup / (w * L); brg = Fm / (w * 2.0)
            sf = min(22 / max(tau, 1e-9), 20 / max(sig, 1e-9), 25 / max(brg, 1e-9))
            row[nm] = dict(tooth_F_at_300N=round(Fm), tooth_Ft=round(Ft), tooth_Fup=round(Fup), tooth_gives_N=round(300 * sf), tooth_x_fuse=round(300 * sf / FUSE, 2),
                           catch_load=res[nm]['catch_load_N'], catch_gives_N=res[nm]['catch_N'], catch_x_fuse=round(res[nm]['catch_N'] / FUSE, 2),
                           plug_gives_N=res[nm]['plug_N'], wing_dent_N=res[nm]['wing_dent_N'], first_gives_N=res[nm]['first_gives_N'], part=res[nm]['part'],
                           wing_dent_x_first=round(res[nm]['wing_dent_N'] / res[nm]['first_gives_N'], 2))
        out['cases'][f'w {w:g} h {h:g} mu {mu}'] = row
        print(f'w {w:g} h {h:g} mu {mu}', json.dumps(row), flush=True)
json.dump(out, open(os.path.join(HERE5C, 'xw_strength.json'), 'w'), indent=1)
