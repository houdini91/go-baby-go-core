# Option 2 + 3 (manager decision 2026-11-22): two SIDE teeth on the socket walls (wing, roots = vertical wall planes, so bending and
# shear run ALONG the layers: 40 / 22 MPa) in recesses in the plug faces; the cam ends with ROT_END deg of pure rotation about the
# pitch axis, so the escape direction at the catching face is the rotation itself (held by the catch). At the teeth
# (t' ~6, z ~283) the pure-rotation flank is ~25 deg off square: force on the plug = N (cos b, -sin b) in (t', z), b = 25 deg,
# friction (mu) tilts it further toward t. Same xi contact model otherwise. Tooth: protrusion p (d'), height hz (z, 45 deg
# underside), length Lt (t'); bending sigma = Kt 6 Ft p / (hz Lt^2) <= 40, shear 1.5 Ft / (hz Lt) <= 22, bearing on half the face
# F / (p hz / 2) <= 25, Kt 1.5. Two teeth share the load (inner and outer wall patches in the model).
# Run: /home/mikey/go-baby-go-core/models/seating/laterals/viewer/.venv/bin/python xs_strength.py
import os, sys, json, math
HERE5C = os.path.dirname(os.path.abspath(__file__)); EX = os.path.abspath(os.path.join(HERE5C, '..', '..', 'exhaust'))
src = open(os.path.join(EX, 'xi_strength.py')).read().replace("HERE = os.path.dirname(os.path.abspath(__file__))", "HERE = %r" % EX, 1).rsplit("OUT = {'model'", 1)[0]
HOOK = "PT['hook on ledge (pull-out)'] = np.array(area(lambda d, z, A: (d, T_END - 0.3, z, 0, 1, 0, 0.0, A), DC - 5.5, DC + 5.5, Z1 - 6, Z1 + 5, 5, 6), float)"
assert HOOK in src
FUSE = 348.0; B = 25.0; TT = 6.0; out = {'model': 'xi contact model, two side teeth, flank 25 deg off square + friction; ESTIMATE', 'cases': {}}
for (p, hz, Lt, zc) in ((3.0, 8.0, 6.0, 283.0), (3.5, 10.0, 8.0, 283.0)):
    for mu in (0.1, 0.2, 0.3):
        b = math.radians(B); nt, nz = math.cos(b) + mu * math.sin(b), -math.sin(b) + mu * math.cos(b); L_ = math.hypot(nt, nz); nt, nz = nt / L_, nz / L_
        patch = ("PT['hook on ledge (pull-out)'] = np.array([(dd, %r, zz, 0, %r, %r, 0.0, %r) for dd in (D0 + 0.5, D1 - 0.5) for zz in np.linspace(%r, %r, 4)], float)"
                 % (TT + Lt / 2, nt, nz, p * hz / 2 / 4, zc - hz / 2 + 1, zc + hz / 2 - 1))
        g = {'__file__': os.path.join(EX, 'xi_strength.py')}; exec(src.replace(HOOK, patch), g)
        cap = {}; rc = g['run_cases']
        def grab(ns, PT, _rc=rc): R = _rc(ns, PT); cap['R'] = R; return R
        g['run_cases'] = grab
        res = g['xmount'](twist=True); row = {}
        for nm in ('lean', 'corner'):
            Fm = max(r_['hook on ledge (pull-out)']['F'] for r_, *_ in cap['R'][nm]) / 2.0          # per tooth (shared by 2)
            Ft = Fm * nt
            sig = 1.5 * 6 * Ft * p / (hz * Lt * Lt); tau = 1.5 * Ft / (hz * Lt); brg = Fm / (p * hz / 2)
            sf = min(40 / sig, 22 / tau, 25 / brg)
            row[nm] = dict(per_tooth_F_at_300N=round(Fm), tooth_gives_N=round(300 * sf), tooth_x_fuse=round(300 * sf / FUSE, 2),
                           catch_x_fuse=round(res[nm]['catch_N'] / FUSE, 2), plug_x_fuse=round(res[nm]['plug_N'] / FUSE, 2),
                           wing_dent_N=res[nm]['wing_dent_N'], first_gives_N=res[nm]['first_gives_N'], part=res[nm]['part'],
                           wing_dent_x_first=round(res[nm]['wing_dent_N'] / res[nm]['first_gives_N'], 2))
        k = f'p {p} hz {hz} Lt {Lt} mu {mu}'; out['cases'][k] = row; print(k, json.dumps(row), flush=True)
json.dump(out, open(os.path.join(HERE5C, 'xs_strength.json'), 'w'), indent=1)
