# Local emulation of colLoft (fs52d :2713-2806): COL_N=96 points per station (rpolyPts port), point k joined across stations by a
# cubic spline (chord-length or uniform parameter; start free = natural, end tangent along +t' (COL_END_MAG)). ESTIMATE of Parasolid's loft.
# Reports per iso-curve: min t' (a value < the start station = the side surface runs IN FRONT of the flat start cap = a fold/knife edge)
# and whether t'(u) is non-monotonic. usage: loftemu.py [BLEND json] [START_MAG] [param chord|uniform]
import sys, json, numpy as np
from scipy.interpolate import CubicSpline
COL_OUT = [[-6.7, 204.5, 2.5], [14.9, 204.5, 4.0], [26.5, 212.5, 2.0], [26.5, 306.7, 2.0], [8.3, 333.6, 3.0], [-7.05, 328.8, 3.0]]
COL_D3B = [-6.53, -0.00323]; COL_D3B_IN = 0.05; COL_BLEND_C = [5.0, 245.0]; COL_HOLD_TS = [-33.0, -28.0, -23.0, -18.0]; COL_OUT_T = [-13.0]; N = 96
BLEND = json.loads(sys.argv[1]) if len(sys.argv) > 1 else [[-37.0, 0.45], [-35.0, 0.8]]
SMAG = float(sys.argv[2]) if len(sys.argv) > 2 else 0.0; PAR = sys.argv[3] if len(sys.argv) > 3 else 'chord'
T0 = BLEND[0][0]
def hold(): return [[COL_D3B[0] + COL_D3B[1] * p[1] + COL_D3B_IN, p[1], p[2]] if j in (0, len(COL_OUT) - 1) else p for j, p in enumerate(COL_OUT)]
def blend(s): c = COL_BLEND_C; return [[c[0] + (p[0] - c[0]) * s, c[1] + (p[1] - c[1]) * s, max(1.5, p[2] * s)] for p in hold()]
def rpoly(cs, n):
    m = len(cs); segs = []; t1s = []; t2s = []; cen = []; rad = []; ang = []
    for i in range(m):
        p = np.array(cs[i][:2]); pa = np.array(cs[(i - 1) % m][:2]); pb = np.array(cs[(i + 1) % m][:2])
        u1 = (pa - p) / np.linalg.norm(pa - p); u2 = (pb - p) / np.linalg.norm(pb - p)
        th = np.arccos(np.clip(u1 @ u2, -1, 1)) / 2; r = cs[i][2]; L = r / np.tan(th)
        t1s.append(p + u1 * L); t2s.append(p + u2 * L); cc = p + (u1 + u2) / np.linalg.norm(u1 + u2) * (r / np.sin(th)); cen.append(cc); rad.append(r)
        a0 = np.arctan2(*(p + u1 * L - cc)[::-1]); a1 = np.arctan2(*(p + u2 * L - cc)[::-1]); da = (a1 - a0) % (2 * np.pi); ang.append((a0, da))
    for i in range(m):
        segs.append(('arc', cen[i], rad[i], ang[i][0], ang[i][1], rad[i] * ang[i][1]))
        a = t2s[i]; b = t1s[(i + 1) % m]; segs.append(('line', a, b, np.linalg.norm(b - a)))
    tot = sum(g[-1] for g in segs); zs = [p[1] for p in cs]; zm = (min(zs) + max(zs)) / 2; s0 = None; acc = 0
    for g in segs:
        if s0 is None and g[0] == 'line' and g[1][1] <= zm and g[2][1] > zm: s0 = acc + g[3] * (zm - g[1][1]) / (g[2][1] - g[1][1])
        acc += g[-1]
    out = []
    for k in range(n):
        sv = (s0 + tot * k / n) % tot; j = 0
        while j < len(segs) - 1 and sv > segs[j][-1]: sv -= segs[j][-1]; j += 1
        g = segs[j]; f = sv / g[-1] if g[-1] > 1e-9 else 0
        if g[0] == 'arc': a = g[3] + g[4] * f; out.append(g[1] + g[2] * np.array([np.cos(a), np.sin(a)]))
        else: out.append(g[1] + (g[2] - g[1]) * f)
    return np.array(out)
st = [(b[0], rpoly(blend(b[1]), N)) for b in BLEND] + [(t, rpoly(hold(), N)) for t in COL_HOLD_TS] + [(t, rpoly(COL_OUT, N)) for t in COL_OUT_T]
T = np.array([s[0] for s in st]); res = []
for k in range(N):
    P = np.array([[s[1][k][0], t, s[1][k][1]] for t, s in zip(T, st)])   # (d', t', z)
    if PAR == 'chord': u = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]
    elif PAR == 'centri': u = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1) ** 0.5)]
    else: u = np.arange(len(P), dtype=float)
    u = u / u[-1]; tot = u[-1]
    chordlen = np.linalg.norm(P[-1] - P[0])
    endd = np.array([0, 1, 0]) * 1.0 * chordlen   # Onshape magnitude is a scale on a unit-ish tangent: ESTIMATE
    if SMAG > 0: bc = ((1, np.array([0, 1, 0]) * SMAG * chordlen), (1, endd))
    else: bc = ((2, np.zeros(3)), (1, endd))
    cs = CubicSpline(u, P, bc_type=bc); uu = np.linspace(0, 1, 4001); Q = cs(uu)
    tmin = Q[:, 1].min(); i = Q[:, 1].argmin()
    dt = np.diff(Q[:, 1]); nonmono = (dt < -1e-6).any()
    j = np.where(dt < -1e-6)[0]; back = (Q[j[0], 1] - Q[j[-1] + 1, 1]) if len(j) else 0.0
    res.append((k, P[0, 0], P[0, 2], tmin, Q[i, 0], Q[i, 2], nonmono, back))
    if nonmono and '--v' in sys.argv:
        j = np.where(dt < -1e-6)[0]; back = Q[j[0], 1] - Q[j[-1] + 1, 1]
        print(f"  NM k {k:2d} start d' {P[0,0]:6.2f} z {P[0,2]:6.1f}: t' falls back {back:.3f} mm over t' {Q[j[0],1]:.2f}->{Q[j[-1]+1,1]:.2f} at d' {Q[j[0],0]:.2f}..{Q[j[-1]+1,0]:.2f} z {Q[j[0],2]:.1f}..{Q[j[-1]+1,2]:.1f}")
if '--sum' in sys.argv:
    fb = max(r[7] for r in res); fw = min(r[3] for r in res) - T0
    print(f"{json.dumps(BLEND):42s} smag {SMAG} {PAR:7s}: folded curves {sum(r[6] for r in res):2d}/{N}, max fall-back {fb:5.2f} mm, ahead of cap {max(0, -fw):4.2f} mm"); sys.exit()
bad = [r for r in res if r[3] < T0 - 0.01]
print(f"BLEND {BLEND} START_MAG {SMAG} param {PAR}: iso-curves running in front of the start cap (t' < {T0}): {len(bad)} / {N}")
for r in bad: print(f"  k {r[0]:2d} start d' {r[1]:6.2f} z {r[2]:6.1f}  -> min t' {r[3]:7.3f} at d' {r[4]:6.2f} z {r[5]:6.1f}{'  (t non-monotonic)' if r[6] else ''}")
nm = [r[0] for r in res if r[6]]; print(f"  non-monotonic t'(u): {len(nm)} curves {nm[:30]}")
