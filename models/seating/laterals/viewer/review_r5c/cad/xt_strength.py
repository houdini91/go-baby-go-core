# X with the INVERTED hook (owner/manager decision 2026-11-22): a tooth hangs from the socket ceiling (WING plastic, wing
# printed upright) into a recess in the plug top. Same contact model as exhaust/xi_strength.py (r5b solver, zero gaps,
# 300 N lean / corner, 8 settings); only the pull-out contact moves to the tooth's square catching face at t' 9.0,
# z 300.3 - h .. 300.3, width w centred on the plug (d' 7). Tooth: 45 deg underside (print rule) => root length (t') = h.
# Tooth capacity (wing): root shear 1.5 F / (w h) <= 22; root bending sigma = Kt * (F h / 2) / (w h^2 / 6), Kt 1.5 (R1.5 root),
# against an ACROSS-LAYER allowable (the root is a layer plane): 20 MPa (= 0.5 x 40, assumed) and 40 MPa (along-layer value of
# the method, optimistic bound); bearing F / (w h) <= 25. Requirement (manager): tooth gives at >= 2 x 348 N = 696 N pad load.
# Run: /home/mikey/go-baby-go-core/models/seating/laterals/viewer/.venv/bin/python xt_strength.py
import os, sys, json, math
HERE5C = os.path.dirname(os.path.abspath(__file__))
EX = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'exhaust'))
src = open(os.path.join(EX, 'xi_strength.py')).read()
src = src.replace("HERE = os.path.dirname(os.path.abspath(__file__))", "HERE = %r" % EX, 1).rsplit("OUT = {'model'", 1)[0]
src = src.replace("open(os.path.join(HERE, 'h2h_strength.py'))", "open(os.path.join(HERE, 'h2h_strength.py'))")
g = {'__file__': os.path.join(EX, 'xi_strength.py')}; exec(src, g)
CASES = [(w, h) for w in (13.0, 15.0, 17.0) for h in (4.0, 5.0)]
out = {'model': 'xi_strength.py contact model, hook moved to the wing tooth catching face; ESTIMATE', 'cases': {}}
orig_xmount = g['xmount']
for w, h in CASES:
    # patch the hook contact patch: t' 9.0, z 300.3-h..300.3, d' 7 -+ w/2
    s2 = src.replace("PT['hook on ledge (pull-out)'] = np.array(area(lambda d, z, A: (d, T_END - 0.3, z, 0, 1, 0, 0.0, A), DC - 5.5, DC + 5.5, Z1 - 6, Z1 + 5, 5, 6), float)",
                     "PT['hook on ledge (pull-out)'] = np.array(area(lambda d, z, A: (d, 9.0, z, 0, 1, 0, 0.0, A), DC - %f / 2, DC + %f / 2, 300.3 - %f, 300.3, 5, 4), float)" % (w, w, h))
    assert s2 != src, 'hook patch did not apply'
    g2 = {'__file__': os.path.join(EX, 'xi_strength.py')}; exec(s2, g2)
    res = g2['xmount'](twist=True)
    row = {}
    for nm in ('lean', 'corner'):
        F = res[nm]['hook_or_tooth_load_N']                    # tooth load at 300 N
        cap_sh = 22 * w * h / 1.5; cap_br = 25 * w * h
        cap_b20 = 20 * w * h ** 2 / 6 / (1.5 * h / 2); cap_b40 = 40 * w * h ** 2 / 6 / (1.5 * h / 2)
        cap20 = min(cap_sh, cap_br, cap_b20); cap40 = min(cap_sh, cap_br, cap_b40)
        row[nm] = dict(tooth_load_at_300N=F, tooth_gives_pad_N_20MPa=round(300 * cap20 / F), tooth_gives_pad_N_40MPa=round(300 * cap40 / F),
                       x_fuse_20=round(300 * cap20 / F / 348, 2), x_fuse_40=round(300 * cap40 / F / 348, 2),
                       first_gives_N=res[nm]['first_gives_N'], part=res[nm]['part'], wing_dent_N=res[nm]['wing_dent_N'])
    out['cases'][f'w {w:g} x h {h:g}'] = row
    print(f'w {w:g} h {h:g}', json.dumps(row), flush=True)
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'xt_strength.json'), 'w'), indent=1)
