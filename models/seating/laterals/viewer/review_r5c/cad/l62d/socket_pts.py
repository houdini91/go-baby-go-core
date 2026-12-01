# l62d: socket sample points (S frame) for the MCP wall check (wlSecPts ported, as l62d/wall_analytic.py): parent (d' > 16) + roof
# (z > 290) sectors, t' T_FRONT+3 .. the wedge start, pocket / pin zones excluded (as wl_checks). Writes an FS const WL62_PTS.
import re, math, sys, numpy as np
src = open(sys.argv[1]).read()
def const(n): return float(re.search(r'const %s = ([-\d.]+);' % n, src).group(1))
XA, XCLR, LD, T_FRONT = const('XA'), const('XCLR'), const('LD'), const('T_FRONT')
XDC, XZC = const('XDC'), const('XZC')
ROOF_T0, ROOF_RAMP, ROOF_RR, ROOF_ANG = const('ROOF_T0'), const('ROOF_RAMP'), const('ROOF_RR'), const('ROOF_ANG')
XT_END, WEDGE_L = const('XT_END'), const('WEDGE_L')
XZ = [float(v) for v in re.search(r'const XZ = \[([-\d.]+), ([-\d.]+)\]', src).groups()]
def roof(a):
    kR = math.tan(math.radians(ROOF_ANG)); mL = kR / (1 - LD * kR); mR = kR / (1 + LD * kR)
    xL = -a * mL / math.sqrt(1 + mL * mL); yL = a / math.sqrt(1 + mL * mL); xR = a * mR / math.sqrt(1 + mR * mR); yR = a / math.sqrt(1 + mR * mR)
    xA = (yR - yL + mR * xR + mL * xL) / (mL + mR); yA = yL + mL * (xA - xL); A = np.array([xA, yA])
    uL = (np.array([xL, yL]) - A); uL /= np.linalg.norm(uL); uR = (np.array([xR, yR]) - A); uR /= np.linalg.norm(uR)
    beta = math.acos(np.dot(uL, uR)) / 2; Lt = ROOF_RR / math.tan(beta); tR = A + uR * Lt; tL = A + uL * Lt
    w = uL + uR; cc = A + w / np.linalg.norm(w) * (ROOF_RR / math.sin(beta))
    return dict(a=a, thR=math.atan2(yR, xR), thL=math.atan2(yL, xL), thtR=math.atan2(tR[1], tR[0]), thtL=math.atan2(tL[1], tL[0]), cc=cc)
def rho(r, th):
    a = r['a']
    if th <= r['thR'] or th >= r['thL']: return a
    if th <= r['thtR']: return a / math.cos(th - r['thR'])
    if th >= r['thtL']: return a / math.cos(r['thL'] - th)
    u = np.array([math.cos(th), math.sin(th)]); b = np.dot(u, r['cc'])
    return b + math.sqrt(b * b - np.dot(r['cc'], r['cc']) + ROOF_RR ** 2)
a = XA + XCLR; hz = (XZ[1] - XZ[0]) / 2 + XCLR; yT = hz - a; yB = -yT; rf = roof(a)
def section(f, n=720):
    """dense closed section (x = d' - XDC, y = z - XZC) and outward normals"""
    pts = []
    for th in np.linspace(-math.pi / 2, 0, 60, endpoint=False): pts.append((a * math.cos(th), yB + a * math.sin(th)))
    for y in np.linspace(yB, yT, 200, endpoint=False): pts.append((a, y))
    for th in np.linspace(0, math.pi, n, endpoint=False):
        rr = a + f * (rho(rf, th) - a); pts.append((rr * math.cos(th), yT + rr * math.sin(th)))
    for y in np.linspace(yT, yB, 200, endpoint=False): pts.append((-a, y))
    for th in np.linspace(math.pi, 1.5 * math.pi, 60, endpoint=False): pts.append((a * math.cos(th), yB + a * math.sin(th)))
    P = np.array(pts); T = np.roll(P, -1, 0) - np.roll(P, 1, 0); N = np.c_[T[:, 1], -T[:, 0]]; N /= np.linalg.norm(N, axis=1)[:, None]
    return P, N   # counter-clockwise: (ty, -tx) points outward
r0 = T_FRONT + ROOF_T0; tA = XT_END - WEDGE_L
pts = []
for t in np.arange(T_FRONT + 3.05, tA + 1e-9, 0.75):
    u = min(1, max(0, (t - r0) / ROOF_RAMP)); f = 3 * u * u - 2 * u ** 3
    P, N = section(f, n=90)
    for (x, y) in P[::2]:
        d, z = x + XDC, y + XZC
        if not (d > 16 or z > 290): continue
        if d > 15 and -4.5 < t < 11 and 228 < z < 260: continue
        if any(abs(z - zp) < 6.5 and abs(t - 5.0) < 6.5 and d > 15 for zp in (222.0, 266.0)): continue
        pts.append((round(d, 3), round(t, 3), round(z, 3)))
print(len(pts), file=sys.stderr)
out = 'export const WL62_PTS = [' + ', '.join('[%s, %s, %s]' % p for p in pts) + '];\n'
open(sys.argv[2], 'w').write(out)
