# lane 32 copy of l31/plug_strength.py: runs l32/strength_d.py (CUT_T honoured for every case, json into l32/).
# lane 31 (copy of l29/plug_strength.py): + cases 'lowrib31' / 'ribs31' = the outer web slots' z walls at the WELL walls (230.25 / 257.75,
#   lane 31 taper start at t' -11.75) instead of web +- 0.3 (230.5 / 257.5): the widest the tapered slots get. Control: 'lowrib' = lane 29.
# lane 29 (copy of l28/plug_strength.py): + case 'lowrib' = the cap plate extended rearward over the slot mouths (t' -15..-12), the ribs under it topped at d' RIBTOP (env, default 8.4 = 19.5 - plate 2.0 - stroke 8.9 - 0.2).
# lane 28 (lead decision 4): plug strength with the FULL-HEIGHT bar slot at the throat down to d' 3.7 (lane 27's well / web slots /
#   tip zone / bolt channel: d' 3.7 .. 19.5 x z 230.2 .. 257.8 = the bolt channel + clearance, conservatively taken as one slot at the
#   throat; the real throat at t' -13.3 has 3 web slots 4.6 wide between ribs). Section properties computed numerically on a 0.02 grid
#   (control: lane 20's slot d' 5.45-19.5 x z 231.75-256.25 must give spec_a.PLUG_SEC = A 1125, I 922000 / 26000).
#   Then lane 25's strength_d.py (E8, the same contact model) is re-run with the new section.  usage: <py> l28/plug_strength.py
import os, sys, runpy, numpy as np
H = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'l32'); sys.path.insert(0, os.path.join(H, '..', 'l20')); import spec_a as S
def sec(slots):
    d = np.arange(2.5, 19.5, 0.02) + 0.01; z = np.arange(210.0, 300.0, 0.02) + 0.01; Dd, Z = np.meshgrid(d, z, indexing='ij')
    r = 8.5; zc = np.clip(Z, 210 + r, 300 - r); inside = (Dd - 11.0) ** 2 + (Z - zc) ** 2 <= r * r
    for sl in slots: inside &= ~((Dd > sl[0]) & (Dd < sl[1]) & (Z > sl[2]) & (Z < sl[3]))
    a = 0.02 * 0.02; A = inside.sum() * a; dc = (Dd[inside]).mean(); zc_ = (Z[inside]).mean()
    Iz = ((Z[inside] - zc_) ** 2).sum() * a; Id = ((Dd[inside] - dc) ** 2).sum() * a
    return A, Iz, Id, dc, zc_
c = sec([(5.45, 19.5, 231.75, 256.25)]); print(f"CONTROL lane 20 slot: A {c[0]:.0f} I_vert {c[1]:.0f} I_lat {c[2]:.0f} (spec_a.PLUG_SEC {S.PLUG_SEC[:3]}; the ratio to this is applied)")
WEBS = [(230.8, 234.8), (242.0, 246.0), (253.2, 257.2)]
CASES = {'ribs': ([(3.7, 19.5, w0 - 0.3, w1 + 0.3) for w0, w1 in WEBS], None, "throat t' -13.27 (T_FRONT + 1), REAL: 3 web slots 4.6 between the ribs, d' 3.7-19.5"),
         'full': ([(3.7, 19.5, 230.2, 257.8)], None, "throat t' -13.27, CONSERVATIVE: one full slot d' 3.7-19.5 x z 230.2-257.8"),
         'tip': ([(3.7, 19.5, 230.2, 257.8)], '-5.45', "tip zone t' -5.45 (rib ends): the full channel slot d' 3.7-19.5 x z 230.2-257.8")}
RT = float(os.environ.get('RIBTOP', '8.4')); WF = float(os.environ.get('WEBFLOOR', '3.7'))   # WEBFLOOR: the web-slot floor in the rib zone (webs raised)
CASES['lowrib'] = ([(WF, 19.5, w0 - 0.3, w1 + 0.3) for w0, w1 in WEBS] + [(RT, 19.5, 230.2, 257.8)], None, f"t' -14.7..-11.75 under the extended cap: 3 web slots 4.6 full depth + ribs topped at d' {RT}")
def outer(sl): return [(a, b, 230.25 if z0 < 231 else z0, 257.75 if z1 > 257 else z1) for a, b, z0, z1 in sl]
CASES['lowrib31'] = (outer(CASES['lowrib'][0]), None, CASES['lowrib'][2] + ' + lane 31 outer slot walls 230.25 / 257.75')
CASES['ribs31'] = (outer([(WF, 19.5, w0 - 0.3, w1 + 0.3) for w0, w1 in WEBS]), None, "full-height ribs (t' > -11.75), web-slot floor WF, outer walls 230.25 / 257.75")
case = os.environ.get('CASE', 'full'); slots, cut, label = CASES[case]
n = sec(slots); print(f"CASE {case}: {label}: A {n[0]:.0f} I_vert {n[1]:.0f} I_lat {n[2]:.0f}, centroid d' {n[3]:.2f} z {n[4]:.1f}")
S.PLUG_SEC = (S.PLUG_SEC[0] * n[0] / c[0], S.PLUG_SEC[1] * n[1] / c[1], S.PLUG_SEC[2] * n[2] / c[2], S.PLUG_SEC[3], S.PLUG_SEC[4])
print("PLUG_SEC used:", tuple(round(x) for x in S.PLUG_SEC), flush=True)
os.environ['TAG'] = 'E8_l32_' + case + ('_' + os.environ['RIBTOP'] if 'RIBTOP' in os.environ else '') + ('_wf' + os.environ['WEBFLOOR'] if 'WEBFLOOR' in os.environ else ''); os.environ.setdefault('E', '8.0'); os.environ.setdefault('ZB', '230.5,257.5')
if cut: os.environ['CUT_T'] = cut
if os.environ.get('CUT'): os.environ['CUT_T'] = os.environ['CUT']; os.environ['TAG'] += '_t' + os.environ['CUT']
runpy.run_path(os.path.join(H, 'strength_d.py'), run_name='__main__')
