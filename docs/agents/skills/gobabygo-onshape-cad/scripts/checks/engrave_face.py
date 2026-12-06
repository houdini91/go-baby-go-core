# lane 36 (owner: "have it or not, but no in between"): every carrier's part-number engraving must sit WHOLE on ONE clean flat face.
# The text box (the FS's engrave(): width h * 0.62 * len(text), height h; centre / axes = carEngraveFrame(): plug inner face d' XD0,
# centre t' T0, z Z0, text along the face's sheared z) grown by MARGIN (1.0) on every side is sampled on a grid; from each sample a ray
# starts 2 mm outside the face and goes in along the face normal. The first hit must be the face itself (2.00 +- TOL) or a glyph floor
# (2.00 + DEPTH 0.4 +- TOL, only inside the text box): any miss / other depth = a cut, slot, edge or round under the text = FAIL.
# Also: character height >= 3.0 (owner minimum).
# Owner rule "have it or not, but no in between": a carrier with NO glyph floor in the box (<= 10 hits) is ABSENT = allowed.
# Lane 36 removed the carrier engraving (no clean face fits it): run with CTL=1 (lane 35's box: along t' centred t' -12, z 236).
# Negative control (must FAIL): CTL=1 on an export that still has lane 35's engraving (e.g. l36 stl_fs36b): PARTIAL.
# usage: <venv>/bin/python engrave_face.py <stl dir> [more dirs]   (carrier STLs in metres; side by bbox centre x; '(n)' suffixes ok)
import sys, os, glob, re, numpy as np, trimesh
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import sframe
XD0, T0, Z0, H, DEPTH, MARGIN, TOL = 2.5, -2.25, 244.0, 3.0, 0.4, 1.0, 0.06
CTL = os.environ.get('CTL', '0')
def frame(sgn):
    if CTL == '1':   # lane 35's box: along t', centred t' -12, z 236, normal -dirD
        o = sframe.QS(XD0, -12.0, 236.0); xd = sframe.QS(XD0, -11.0, 236.0) - o; xd /= np.linalg.norm(xd)
        zd = sframe.QS(XD0, -12.0, 237.0) - o; zd /= np.linalg.norm(zd); n = np.cross(xd, zd)
    else:
        o = sframe.QS(XD0, T0, Z0); xd = sframe.QS(XD0, T0, Z0 + 1) - o; xd /= np.linalg.norm(xd)
        td = sframe.QS(XD0, T0 + 1, Z0) - o; td /= np.linalg.norm(td); n = np.cross(td, xd)
    dD = np.r_[sframe.AXH, 0.0]; dD /= np.linalg.norm(dD)
    if n @ (-dD) < 0: n = -n
    n /= np.linalg.norm(n); yd = np.cross(n, xd)
    M = np.diag([sgn, 1, 1])
    return M @ o, M @ xd, M @ yd, M @ n
dirs = sys.argv[1:] or ['.']
files = sorted(set(f for d in dirs for f in glob.glob(os.path.join(d, '*carrier*.stl'))))
if not files: print('NO carrier mesh: could not look'); print('RESULT UNDETERMINED'); sys.exit(2)
fail = False
for f in files:
    m = trimesh.load(f, force='mesh'); m.apply_scale(1000.0); m.merge_vertices()
    sgn = 1 if m.bounds.mean(0)[0] > 0 else -1
    code = re.search(r'AR-[LR]-[SL]-(LO|HI)', os.path.basename(f)).group(0); txt = code + ' r5c'
    W = H * 0.62 * len(txt)
    o, xd, yd, n = frame(sgn)
    us = np.linspace(-W / 2 - MARGIN, W / 2 + MARGIN, 80); vs = np.linspace(-H / 2 - MARGIN, H / 2 + MARGIN, 14)
    U, V = np.meshgrid(us, vs); U, V = U.ravel(), V.ravel()
    P = o + U[:, None] * xd + V[:, None] * yd
    O = P + 2.0 * n; Dv = np.repeat(-n[None], len(P), 0)
    loc, ir, _ = m.ray.intersects_location(O, Dv, multiple_hits=False)
    dist = np.full(len(P), np.nan); dist[ir] = np.linalg.norm(loc - O[ir], axis=1)
    inText = (np.abs(U) <= W / 2) & (np.abs(V) <= H / 2)
    okFace = np.abs(dist - 2.0) <= TOL; okGlyph = inText & (np.abs(dist - 2.0 - DEPTH) <= TOL)
    bad = ~(okFace | okGlyph)
    s = sframe.toS(P[bad] * np.r_[sgn, 1, 1]) if bad.any() else np.zeros((0, 3))
    where = f" e.g. S t' {s[:,1].min():.1f}..{s[:,1].max():.1f} z {s[:,2].min():.1f}..{s[:,2].max():.1f}, depths {np.unique(np.round(dist[bad][:8], 2))}" if bad.any() else ''
    glyph = okGlyph.sum()
    print(f"{os.path.basename(f)[:40]:40s} '{txt}' h {H} box {W:.1f} x {H} + {MARGIN} margin: {bad.sum()} of {len(P)} samples off the face{where}; glyph-floor hits {glyph}")
    present = glyph > 10
    verdict = ('ABSENT (allowed: have it or not)' if not present else ('WHOLE on one face' if not bad.any() and H >= 3.0 else 'PARTIAL / off the face'))
    print(f"   -> engraving {verdict}")
    if present and (bad.any() or H < 3.0): fail = True
print(f"RESULT {'FAIL' if fail else 'PASS'} (whole text + {MARGIN} mm margin on one flat face, h >= 3){' CTL=' + CTL if CTL != '0' else ''}")
sys.exit(1 if fail else 0)
