# lane 14 F2b: the print audit of every printed part in its chosen print orientation (l14/print_audit.py per part), written to
# l14/print_audit.json + a table on stdout. usage: <l10venv>/python l14/print_audit_all.py <stl dir> [carrier dir]
import sys, os, json, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); sys.path.insert(0, os.path.join(H, '..', 'l9'))
import print_audit as pa, sframe
D = sys.argv[1]; CD = sys.argv[2] if len(sys.argv) > 2 else None
PARTS = [  # part file, up vector (left side, world), orientation in words, S-box filter (regions whose centre is inside) or None
    ('GBG-SP-AR-L-L-LO-r5c carrier.stl', '0,0,1', 'CHOSEN: upright as fitted (plug d\' faces + bands print as walls; tree supports under the plug floor arch, collar, arm)', None),
    ('GBG-SP-AR-L-L-LO-r5c carrier.stl', '-1,0,0', 'rejected: parent face on the bed (r5b precedent): plug faces + pocket walls at 37.3 deg, internal supports', None),
    ('GBG-SP-AR-L-L-LO-r5c carrier.stl', '0.79463,0.60449,-0.05616', 'rejected: on the plug\'s child-side face: supports on the bearing face', None),
    ('left_wing.stl', '0,0,1', 'wing upright (as the chair\'s wing), socket region only', [-6, 30, -22, 16, 195, 320]),
    ('GBG-SP-BT-r5c button.stl', '0.00009,-0.99607,0.08862', 'on its stadium side (24 along the bed)', None),
    ('GBG-SP-TS-r5c tell sleeve (orange).stl', '1,0,-0.003', 'flat ring', None),
    ('GBG-SP-CT-r5c catch.stl', '0.79451,0.60465,-0.05617', 'on its child-side face (the bearing faces print as walls)', None),
    ('GBG-SP-RD-r5c release shaft.stl', '0.76226,0.58420,-0.27870', 'on its paddle flat (largest flat)', None),
    ('GBG-SP-RA-r5c release arm.stl', '-0.60704,0.79171,-0.06847', 'flat (on its front face)', None),
    ('GBG-SP-RK-r5c rear key plug.stl', '-0.60414,0.79390,-0.06881', 'flat (on its front face)', None),
    ('GBG-SP-DP-D1-T0-r5c depth piece.stl', '-1,0,0', 'joint end down (as r5b)', None),
    ('GBG-SP-PD-r5c pad shell.stl', '0.99748,-0.07054,0.00706', 'child side down (as r5b)', None),
    ('GBG-SP-RG-r5c clip ring.stl', '0,-0.00796,0.99997', 'on its bottom end (largest flat with no support)', None),
]
res = []
for (f, up, words, box) in PARTS:
    r = pa.audit(os.path.join(D, f), up)
    if box is not None:
        keep = []
        for g in r['regions']:
            s = sframe.toS(np.array([g['at']]))[0]
            if box[0] <= s[0] <= box[1] and box[2] <= s[1] <= box[3] and box[4] <= s[2] <= box[5]: keep.append(g)
        r['regions'] = keep
        R = keep; r['summary'] = {k: dict(n=sum(1 for g in R if g['kind'] == k), area=round(sum(g['area'] for g in R if g['kind'] == k), 1)) for k in ('bed-edge', 'strip', 'bridge', 'SUPPORT-to-bed', 'SUPPORT-on-part', 'SUPPORT-internal')}
        r['worst_raw'] = min([g['min_angle'] for g in R], default=90.0)
        r['max_bridge'] = max((g['width'] for g in R if g['kind'] == 'bridge'), default=0.0)
    sup = [g for g in r['regions'] if g['kind'].startswith('SUPPORT')]
    r['worst_support_region'] = min((g['min_angle'] for g in sup), default=None)
    real = [g for g in sup if not (g['min_angle'] >= 35.0 and g['width'] <= 3.0)]          # >= 35 deg bands <= 3 wide = tessellation of a 45 deg roof / chamfer
    r['support_regions_real'] = [dict(g, S=[round(float(x), 1) for x in sframe.toS(np.array([g['at']]))[0]]) for g in real]
    r['orientation'] = words; res.append(r)
    S = r['summary']
    print(f"{f[:44]:44s} | {words[:60]:60s} | worst raw {r['worst_raw']:5.1f} | bridges max {r['max_bridge']:5.2f} | support to bed {S['SUPPORT-to-bed']['area']:7.1f} on part {S['SUPPORT-on-part']['area']:6.1f} INTERNAL {S['SUPPORT-internal']['area']:6.1f} mm2 | real regions {len(real)}", flush=True)
    for g in sorted(real, key=lambda g: -g['area'])[:12]:
        s = sframe.toS(np.array([g['at']]))[0]
        print(f"      {g['kind']:16s} A {g['area']:7.1f} min {g['min_angle']:5.1f} w {g['width']:6.2f} L {g['length']:6.2f}  at S d' {s[0]:6.1f} t' {s[1]:6.1f} z {s[2]:6.1f}")
if CD:
    import glob
    for f in sorted(glob.glob(os.path.join(CD, 'GBG-SP-AR-*-r5c carrier.stl'))):
        r = pa.audit(f, '0,0,1'); S = r['summary']
        sup = [g for g in r['regions'] if g['kind'].startswith('SUPPORT') and not (g['min_angle'] >= 35.0 and g['width'] <= 3.0)]
        r['orientation'] = 'upright as fitted'; r['support_regions_real'] = sup; res.append(r)
        print(f"{os.path.basename(f)[:44]:44s} | upright as fitted | worst raw {r['worst_raw']:5.1f} | bridges max {r['max_bridge']:5.2f} | support to bed {S['SUPPORT-to-bed']['area']:7.1f} on part {S['SUPPORT-on-part']['area']:6.1f} INTERNAL {S['SUPPORT-internal']['area']:6.1f} mm2 | real regions {len(sup)}", flush=True)
json.dump(res, open(os.path.join(H, 'print_audit.json'), 'w'), indent=1)
