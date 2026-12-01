# lane 14 F3b: as-built clearance / interference of every sliding or press fit, measured on the exported STLs (left side,
# seated pose = the Part Studio positions). For a pair (A, B): points sampled on A's surface (inside an optional S-frame box)
# that lie within NEAR mm of B = the mating zone; signed gap = distance to B's surface, NEGATIVE when the point is inside B.
# Reported: min / p10 / median of the gap over the mating zone (mm), number of points.
# usage: <venv>/python l14/fits.py <stl dir>
import sys, os, json, numpy as np, trimesh
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'l9')); import sframe
D = sys.argv[1]; NEAR = 1.0
def L(n):
    m = trimesh.load(os.path.join(D, n), force='mesh'); m.apply_scale(1000.0); return m
C = {}
def get(n):
    if n not in C: C[n] = L(n)
    return C[n]
def gap(a, b, box=None, n=60000, near=NEAR):
    A, B = get(a), get(b)
    lo, hi = B.bounds[0] - near - 1, B.bounds[1] + near + 1
    P, _ = trimesh.sample.sample_surface(A, n, seed=1)
    k = np.all((P > lo) & (P < hi), 1); P = P[k]
    if box is not None:
        S = sframe.toS(P); k = np.all((S >= np.array(box[0::2])) & (S <= np.array(box[1::2])), 1); P = P[k]
    if len(P) == 0: return None
    q = trimesh.proximity.ProximityQuery(B); _, dist, _ = q.on_surface(P)
    P, dist = P[dist < near], dist[dist < near]
    if len(P) == 0: return dict(n=0)
    ins = B.contains(P) if B.is_watertight else np.zeros(len(P), bool)
    g = np.where(ins, -dist, dist)
    return dict(n=int(len(g)), min=round(float(g.min()), 3), p10=round(float(np.percentile(g, 10)), 3), p50=round(float(np.median(g)), 3), watertight=bool(B.is_watertight))
CAR = 'GBG-SP-AR-L-L-LO-r5c carrier.stl'; WING = 'left_wing.stl'
FITS = [  # name, nominal (+ clearance per side / - interference), A, B, S box [d0,d1,t0,t1,z0,z1] or None, note
    ('plug side / socket wall, throat band (t\' -11..-6.5)', 'band 0.15 (BAND13)', CAR, WING, [-1, 23, -11, -6.5, 218, 292], 'd\' bearing band'),
    ('plug side / socket wall, back band (t\' 2..6)', 'band 0.15 (BAND13; 0.15 at the wall\'s closest point)', CAR, WING, [-1, 23, 2, 6, 228, 246], 'd\' bearing band (z 228-246: clear of the pins and the cam bosses)'),
    ('plug side / socket wall, between bands (t\' -6..1)', '0.35 (XCLR)', CAR, WING, [-1, 23, -6, 1, 229, 258], 'z 229-258: clear of the M5 pins (t\' -3.2, z 222 / 266)'),
    ('plug top / socket roof', '0.35 (XCLR)', CAR, WING, [4, 18, -12, 10, 292, 310], ''),
    ('plug floor / socket floor', '0.35 (XCLR)', CAR, WING, [4, 18, -12, 1, 200, 214], 't\' < 1: clear of the catch notch'),
    ('collar back / wing front + lip (mouth)', '0.25 (LIPC); >= 0.25 rear plane', CAR, WING, [-15, 30, -20, -13, 195, 315], 'no lip ring (DEVIATION)'),
    ('cam boss / plug groove', '0.25 (BOSS_CLR)', WING, CAR, [-1, 23, 0, 7, 249, 261], 'seated pose'),
    ('side teeth / plug recesses', '0.25 (TOOTH_CLR)', WING, CAR, [-1, 23, 0, 11, 275, 291], 'seated pose'),
    ('catch / carrier pocket', '0.2 (pocket)', 'GBG-SP-CT-r5c catch.stl', CAR, None, ''),
    ('catch / wing notch', '0.2 (notch)', 'GBG-SP-CT-r5c catch.stl', WING, None, ''),
    ('button cap / collar bore', 'see BT_W 12 / LIP_W 12.6', 'GBG-SP-BT-r5c button.stl', CAR, None, 'flange snaps past the lip 0.1/side'),
    ('tell sleeve / collar', 'SL_OUT 13.4 (snap)', 'GBG-SP-TS-r5c tell sleeve (orange).stl', CAR, None, ''),
    ('tell sleeve / button', 'SL_IN 12.4 / BT_W 12', 'GBG-SP-TS-r5c tell sleeve (orange).stl', 'GBG-SP-BT-r5c button.stl', None, ''),
    ('release shaft / bore', '0.2 (SH_BORE 1.95 - r 1.75)', 'GBG-SP-RD-r5c release shaft.stl', CAR, None, ''),
    ('release arm / carrier (journal, cavity)', 'JAW cavity gap 0.25', 'GBG-SP-RA-r5c release arm.stl', CAR, None, ''),
    ('release arm tip / button jaws', 'JAW pin gap 0.15 x / 0.2 y', 'GBG-SP-RA-r5c release arm.stl', 'GBG-SP-BT-r5c button.stl', None, ''),
    ('release arm / release shaft', 'keyed', 'GBG-SP-RA-r5c release arm.stl', 'GBG-SP-RD-r5c release shaft.stl', None, ''),
    ('rear key plug / carrier', 'crush ribs -0.075 (KEY_C 0.1)', 'GBG-SP-RK-r5c rear key plug.stl', CAR, None, ''),
    ('catch spring / pocket', '0.25 (SPR_R 3.25 - OD 6 / 2)', 'GBG-SP-SP-r5c spring OD 6 x 0.6 x 16 (catch, reference, bought).stl', CAR, None, 'reference spring'),
    ('return spring 1 / pocket', '0.25', 'GBG-SP-SP-r5c spring OD 6 x 0.6 x 16 (return 1, reference, bought).stl', CAR, None, 'on a peg'),
    ('nut z222 / pocket', 'crush ribs -0.15 (NUT_RIB)', 'GBG-SP-HW-M5N nut M5 z 222 (reference, stock).stl', CAR, None, ''),
    ('nut z266 / pocket', 'crush ribs -0.15 (NUT_RIB)', 'GBG-SP-HW-M5N nut M5 z 266 (reference, stock).stl', CAR, None, ''),
    ('M5x20 z222 / wing + carrier', '0.25 (M5_CLEAR 5.5)', 'GBG-SP-HW-M5x20K static pin M5x20 DIN 7991 z 222 (reference, stock).stl', CAR, None, 'thread engages the nut'),
    ('carbon pin / tenon + arm bore', '0.15 (TPIN_R 1.15 - 1.0)', 'GBG-SP-CF2-r5c carbon pin Ø2 x 22.stl', CAR, None, 'epoxied'),
    ('tenon / depth piece socket', '0.3 (JGAP)', CAR, 'GBG-SP-DP-D1-T0-r5c depth piece.stl', None, ''),
    ('dovetail rail / pad groove', '0.15 (DV_CL)', 'GBG-SP-DP-D1-T0-r5c depth piece.stl', 'GBG-SP-PD-r5c pad shell.stl', None, 'snap bump 0.4'),
    ('clip ring / pad', 'barb -0.4 (BARB)', 'GBG-SP-RG-r5c clip ring.stl', 'GBG-SP-PD-r5c pad shell.stl', None, ''),
]
out = []
ONLY = sys.argv[2] if len(sys.argv) > 2 else None
for (nm, nom, a, b, box, note) in FITS:
    if ONLY and ONLY not in nm: continue
    try: r = gap(a, b, box)
    except Exception as e: r = dict(err=str(e)[:120])
    out.append(dict(fit=nm, nominal=nom, a=a, b=b, measured=r, note=note)); print(f"{nm:52s} nominal {nom:40s} as-built {r}", flush=True)
json.dump(out, open(os.path.join(H, 'fits_1062%s.json' % ('_' + ONLY.split()[0] if ONLY else '')), 'w'), indent=1)
