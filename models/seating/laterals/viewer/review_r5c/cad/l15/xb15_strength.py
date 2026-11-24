# lane 15 B3 re-run (copy of l14/xb_strength.py with the catch bearing height of the lane-15 vertical notch wall).
# lane 14 B3: strength re-run on the AS-BUILT dimensions (Part Studio 1 mv 106226a5 export, measured by l14/b3_measure.py,
# l14/tooth_map.py and the catch / notch probe in l14/catch_probe.log). Same method as xs_strength.py (xi contact model via
# h2h_strength.py / sf_r5b.py, 300 N lean + corner, all 8 settings, allowables bearing 25 / Xa 40 / S 22 MPa, ESTIMATE), with
# the model's design numbers replaced by the as-built ones:
#   side teeth   p (bending lever) = the measured protrusion off the wall, p_brg = the depth the tooth reaches into the plug
#                (tooth face to plug side), hz = 10 (z 278-288), Lt = the tooth length inside the plug (t' 2 -> plug end 10)
#   catch        bearing area = 11 wide x the height where the catch's front face meets the notch's front wall (the wall has a
#                top round and the catch a 45 deg tip chamfer), instead of 11 x the full 3.0 drop
#   plug         the measured sections (area, inertia, centroid) at t' -7.27 / -3 / 0 / 4, each with only the loads behind it
# usage: ~/go-baby-go-core/models/seating/laterals/viewer/.venv/bin/python l15/xb15_strength.py   (writes l15/xb15_strength.json)
import os, sys, json, math
HERE = os.path.dirname(os.path.abspath(__file__)); EX = os.path.abspath(os.path.join(HERE, '..', '..', '..', 'exhaust'))
src = open(os.path.join(EX, 'xi_strength.py')).read().replace("HERE = os.path.dirname(os.path.abspath(__file__))", "HERE = %r" % EX, 1).rsplit("OUT = {'model'", 1)[0]
HOOK = "PT['hook on ledge (pull-out)'] = np.array(area(lambda d, z, A: (d, T_END - 0.3, z, 0, 1, 0, 0.0, A), DC - 5.5, DC + 5.5, Z1 - 6, Z1 + 5, 5, 6), float)"
assert HOOK in src
CATCH0 = "CATCH_A = 11.0 * 3.0"; assert CATCH0 in src
PLUG0 = """        for r_, (f, A, nms, grp), *_ in rows:
            Fv = np.zeros(3); Mv = np.zeros(3)
            for gi, n in enumerate(nms):
                if n == 'collar on the closed ring': continue
                s_ = grp == gi
                for fi, row in zip(f[s_], A[s_]):
                    if fi <= 0 or row[1] <= cen[1]: continue
                    v = fi * row[3:6]; Fv += v; Mv += np.cross(row[:3] - cen, v)
            worst_plug = min(worst_plug, plug_sf(Fv, Mv))"""
assert PLUG0 in src
# as-built plug sections (l14/b3_measure_1062.log); the model's frame has d' shifted by -4 (D0 -1.5 vs XD[0] 2.5)
SECS = [(-7.27, 1427.3, 890378, 33596, 11.16 - 4.0, 255.42, 17.1, 89.7), (-3.0, 1219.0, 755420, 27921, 11.22 - 4.0, 257.33, 16.9, 89.7),
        (0.0, 1228.7, 794631, 24065, 11.35 - 4.0, 255.64, 15.7, 89.7), (4.0, 825.9, 410457, 15728, 10.64 - 4.0, 261.43, 14.8, 87.6)]
PLUG1 = """        A_full = (D1 - D0) * (Z1 - Z0)
        for (tc, As, Izs, Ids, dc, zc, wd, hz_) in SECS:
            cen_s = np.array([dc, tc, zc])
            def psf(F, M):
                s = 1.4 * (abs(F[1]) / As + abs(M[0]) * (hz_ / 2) / Izs + abs(M[2]) * (wd / 2) / Ids)
                tau = 1.5 * math.hypot(F[0], F[2]) / As + abs(M[1]) / (0.29 * wd ** 2 * hz_ * (As / A_full) ** 2)
                return 1 / math.sqrt((s / 40) ** 2 + (tau / 22) ** 2)
            for r_, (f, A, nms, grp), *_ in rows:
                Fv = np.zeros(3); Mv = np.zeros(3)
                for gi, n in enumerate(nms):
                    if n == 'collar on the closed ring': continue
                    s_ = grp == gi
                    for fi, row in zip(f[s_], A[s_]):
                        if fi <= 0 or row[1] <= tc: continue
                        v = fi * row[3:6]; Fv += v; Mv += np.cross(row[:3] - cen_s, v)
                sf_ = psf(Fv, Mv)
                if sf_ < worst_plug: worst_plug = sf_; PLUG_AT[0] = tc"""
FUSE = 348.0; B = 25.0; TT = 6.0
CASES = [  # name, p (bending lever), p_brg, hz, Lt, zc, catch bearing height
    ('model (xs_strength, design)', 3.5, 3.5, 10.0, 8.0, 283.0, 3.0),
    ('AS-BUILT', 5.0, 3.4, 10.0, 8.0, 283.5, 1.6),
    ('AS-BUILT, catch height 1.2 (low end)', 5.0, 3.4, 10.0, 8.0, 283.5, 1.2),
    ('LANE 15 vertical notch wall, catch h 3.0 (full drop)', 5.0, 3.4, 10.0, 8.0, 283.5, 3.0),
    ('LANE 15 vertical notch wall, catch h 2.6 (less the 0.4 chamfer/round at the ends)', 5.0, 3.4, 10.0, 8.0, 283.5, 2.6),
    ('LANE 15 vertical notch wall, catch h 2.3 (low end)', 5.0, 3.4, 10.0, 8.0, 283.5, 2.3)]
out = {'model': 'xi contact model (xs_strength.py method) on the AS-BUILT dimensions of mv 106226a5; ESTIMATE', 'fuse_N': FUSE, 'cases': {}}
for (cn, p, pb, hz, Lt, zc, hc) in CASES:
    for mu in (0.1, 0.2, 0.3):
        b = math.radians(B); nt, nz = math.cos(b) + mu * math.sin(b), -math.sin(b) + mu * math.cos(b); L_ = math.hypot(nt, nz); nt, nz = nt / L_, nz / L_
        patch = ("PT['hook on ledge (pull-out)'] = np.array([(dd, %r, zz, 0, %r, %r, 0.0, %r) for dd in (D0 + 0.5, D1 - 0.5) for zz in np.linspace(%r, %r, 4)], float)"
                 % (TT + Lt / 2, nt, nz, pb * hz / 2 / 4, zc - hz / 2 + 1, zc + hz / 2 - 1))
        s2 = src.replace(HOOK, patch).replace(CATCH0, "CATCH_A = 11.0 * %r" % hc)
        if cn != 'model (xs_strength, design)': s2 = s2.replace(PLUG0, PLUG1)
        g = {'__file__': os.path.join(EX, 'xi_strength.py'), 'SECS': SECS, 'PLUG_AT': [None]}; exec(s2, g)
        cap = {}; rc = g['run_cases']
        def grab(ns, PT, _rc=rc): R = _rc(ns, PT); cap['R'] = R; return R
        g['run_cases'] = grab
        res = g['xmount'](twist=True); row = {}
        for nm in ('lean', 'corner'):
            Fm = max(r_['hook on ledge (pull-out)']['F'] for r_, *_ in cap['R'][nm]) / 2.0
            Ft = Fm * nt
            sig = 1.5 * 6 * Ft * p / (hz * Lt * Lt); tau = 1.5 * Ft / (hz * Lt); brg = Fm / (pb * hz / 2)
            sf = min(40 / sig, 22 / tau, 25 / brg)
            row[nm] = dict(per_tooth_F_at_300N=round(Fm), tooth_gives_N=round(300 * sf), tooth_x_fuse=round(300 * sf / FUSE, 2),
                           tooth_governs=['bending', 'shear', 'bearing'][[40 / sig, 22 / tau, 25 / brg].index(sf)],
                           catch_load_at_300N=res[nm]['catch_load_N'], catch_N=res[nm]['catch_N'], catch_x_fuse=round(res[nm]['catch_N'] / FUSE, 2),
                           plug_N=res[nm]['plug_N'], plug_x_fuse=round(res[nm]['plug_N'] / FUSE, 2), plug_section_t=g['PLUG_AT'][0],
                           wing_dent_N=res[nm]['wing_dent_N'], worst_wing_face=res[nm]['worst_wing_face'], first_gives_N=res[nm]['first_gives_N'], part=res[nm]['part'],
                           wing_dent_x_first=round(res[nm]['wing_dent_N'] / res[nm]['first_gives_N'], 2),
                           plug_x_first=round(res[nm]['plug_N'] / res[nm]['first_gives_N'], 2))
        k = f'{cn} | p {p} p_brg {pb} hz {hz} Lt {Lt} catch h {hc} | mu {mu}'; out['cases'][k] = row; print(k, json.dumps(row), flush=True)
json.dump(out, open(os.path.join(HERE, 'xb15_strength.json'), 'w'), indent=1)
