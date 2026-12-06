# lane 30: targeted copy of l29/latch_reach.py (item 3). Lane 29 header:: can a finger reach the latch zone's sharp edges? Edges: convex mesh edges of the LEFT L-L-LO carrier and button with
# a break >= BRK deg (45: a true corner) or l17's R_est < 1.45 (th >= 3: a round under R1.45, incl. R1), in the latch box S d' > 12, t' -31..-4, z 226..262. Probe: a Ø5.5 sphere
# touching the edge from outside along its normals' bisector, then swept STRAIGHT OUT along the bisector to 30 mm (a finger has to
# arrive from outside): reachable if every sweep position clears every body of the state. States: kit on latched / pressed (button +
# bolt -8.9 d') / mid-connect (kit 2, 6, 12 out along -t', button + bolt pressed: the lip holds the bolt down) / kit off latched /
# kit off pressed. Positive control: lane 28's ps1b (8 sharp latch-opening edges, R1 cap edge: must show reachable when pressed /
# kit off). Negative control: CTL=1 removes the sweep (contact only) -> more edges must read reachable (the sweep is doing work).
# usage: <py> l29/latch_reach.py <stl dir> [BRK]
import sys, os, glob, numpy as np, trimesh
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); import sframe
D = sys.argv[1]; BRK = float(sys.argv[2]) if len(sys.argv) > 2 else 45.0; CTL = os.environ.get('CTL') == '1'; PR = 5.5 / 2
def load(f):
    m = trimesh.load(f, force='mesh'); m.apply_scale(1000.0); m.merge_vertices(); return m
def left(stem):
    for f in glob.glob(os.path.join(D, stem + '*.stl')):
        m = load(f)
        if m.vertices[:, 0].mean() > 0: return m
    raise SystemExit('no ' + stem)
car, btn, bolt, tell = left('GBG-SP-AR-L-L-LO-r5c carrier'), left('GBG-SP-BT-r5c button'), left('GBG-SP-BL-r5c bolt'), left('GBG-SP-TS-r5c tell')
chair = [load(f) for f in glob.glob(os.path.join(D, '*.stl')) if not os.path.basename(f).startswith('GBG-SP')]
kitother = [load(f) for f in glob.glob(os.path.join(D, 'GBG-SP-*.stl')) if not any(k in f for k in ('carrier', 'button', 'bolt', 'tell', 'trim ring'))]
# l61: the C2 trim ring is fixed on the carrier: it travels with the kit (connect / kit off), it does not stay on the chair
try: trim = left('GBG-SP-TR-r5c trim ring')
except SystemExit: trim = None   # pre-C2 exports have no ring
dv = sframe.QS(1.0, 0, 244) - sframe.QS(0.0, 0, 244); dv /= np.linalg.norm(dv); tv = sframe.QS(0, 1.0, 244) - sframe.QS(0, 0.0, 244); tv /= np.linalg.norm(tv)
def sharp(m, nm):
    fa = m.face_adjacency; e = m.face_adjacency_edges; th = np.degrees(m.face_adjacency_angles); cv = m.face_adjacency_convex
    v = m.vertices; a, b = v[e[:, 0]], v[e[:, 1]]; L = np.linalg.norm(b - a, axis=1); mid = (a + b) / 2; S = sframe.toS(mid)
    box = (S[:, 0] > 12) & (S[:, 1] > -31) & (S[:, 1] < -4) & (S[:, 2] > 226) & (S[:, 2] < 262)
    # R_est (l17/kit_sharp.py): the narrower adjacent facet's height over the edge / the break; a tessellated round R gives R_est ~ R
    def hgt(fi):
        tri = m.faces[fi]; p3 = v[tri]; third = (tri != e[:, :1]) & (tri != e[:, 1:]); o = p3[np.arange(len(fi)), third.argmax(1)]
        u = (b - a) / np.maximum(L, 1e-12)[:, None]; w = o - a; return np.linalg.norm(w - (w * u).sum(1)[:, None] * u, axis=1)
    R = np.minimum(hgt(fa[:, 0]), hgt(fa[:, 1])) / np.maximum(np.radians(th), 1e-9)
    i = np.where(cv & box & (L > 0.05) & ((th >= BRK) | ((th >= 3) & (R < 1.45))))[0]
    nb = m.face_normals[fa[i, 0]] + m.face_normals[fa[i, 1]]; nb /= np.linalg.norm(nb, axis=1)[:, None]
    return [(nm, mid[k], nb[j], L[k], th[k], S[k]) for j, k in enumerate(i)]
def reach(edges, bodies, moved):
    sc = trimesh.util.concatenate(bodies); pq = trimesh.proximity.ProximityQuery(sc); out = []
    for nm, p, n, L, th, S in edges:
        off = moved.get(nm, np.zeros(3)); p = p + off
        steps = [PR + 0.02] if CTL else list(np.arange(PR + 0.02, 30.0, 0.5))
        c = np.array([p + n * s for s in steps]); d = pq.on_surface(c)[1]
        out.append(bool((d >= PR - 0.05).all()))
    return np.array(out)
# lane 30: the named low-R B-rep edges (FS gbgLowR / named warnings on PS1, S frame of the LEFT carrier). For each target: the mesh
# edges within 1.5 mm (any break >= 3 deg, convex: the latch-box filter of sharp() with the R_est / break gate removed), and whether a
# 5.5 mm probe touching any of them can be swept 30 mm out along the bisector in each state. CTL=1: contact only (no sweep) = the
# negative control (must be reachable at least as often).
BRK = 3.0
P = -8.9 * dv
def kit(dt, pressed): return {'car': -dt * tv, 'btn': -dt * tv + (P if pressed else 0), 'bolt': -dt * tv + (P if pressed else 0), 'tell': -dt * tv, 'trim': -dt * tv}
def bodies(dt, pressed, on):
    mv = kit(dt, pressed); bs = [m.copy().apply_translation(mv[k]) for k, m in (('car', car), ('btn', btn), ('bolt', bolt), ('tell', tell), ('trim', trim)) if m is not None]
    if on: bs += chair + ([m.copy().apply_translation(-dt * tv) for m in kitother] if dt == 0 else [])
    return bs, mv

def near_edges(m, nm):
    fa = m.face_adjacency; e = m.face_adjacency_edges; th = np.degrees(m.face_adjacency_angles); cv = m.face_adjacency_convex
    v = m.vertices; a, b = v[e[:, 0]], v[e[:, 1]]; L = np.linalg.norm(b - a, axis=1); mid = (a + b) / 2; S = sframe.toS(mid)
    nb = m.face_normals[fa[:, 0]] + m.face_normals[fa[:, 1]]; nb /= np.maximum(np.linalg.norm(nb, axis=1)[:, None], 1e-12)
    return S, [(nm, mid[k], nb[k], L[k], th[k], S[k]) for k in range(len(e))], cv & (th >= BRK) & (L > 0.02)
T = [('rim pass 2 R0 #1 (43 deg)', 'car', (18.3, -26.0, 257.3)), ('rim pass 2 R0 #2 (52 deg)', 'car', (17.7, -27.6, 257.7)),
     ('D1 29 deg', 'car', tuple(sframe.toS(np.array([[160.9, 81.9, 257.5]]))[0])), ('D1 30 deg', 'car', tuple(sframe.toS(np.array([[161.8, 80.9, 257.7]]))[0])),
     ('cap low edge R1 (snap arm, L 5.2)', 'btn', (19.2, -25.4, 230.5)), ('cap edge at the jog R1 (L 1.1)', 'btn', (19.2, -21.9, 257.5)),
     ('rim R0.5 t -15.6 z 258.4 (L 6.3)', 'car', (19.5, -15.6, 258.4)), ('rim R0.5 t -11.8 z 230.1 (L 1.8)', 'car', (18.9, -11.8, 230.1)),
     ('rim R0.5 t -11.8 z 257.9 (L 1.6)', 'car', (19.0, -11.8, 257.9))]
# l60: T_JSON=<file> overrides T: [[label, 'car'|'btn', [d', t', z]], ...] (per-round targets without editing this file)
if os.environ.get('T_JSON'):
    import json; T = [(x[0], x[1], tuple(x[2])) for x in json.load(open(os.environ['T_JSON']))]
SB, EB = {}, {}
for nm, m in (('car', car), ('btn', btn)): SB[nm], EB[nm], ok = near_edges(m, nm); EB[nm] = [x for x, o in zip(EB[nm], ok) if o]; SB[nm] = np.array([x[5] for x in EB[nm]])
print(f"CTL={CTL}; probe {2*PR} mm; candidate convex mesh edges: car {len(EB['car'])}, btn {len(EB['btn'])}")
STATES = (('kit on, latched', 0, False, True), ('kit on, pressed', 0, True, True), ('connect 6 out, pressed', 6, True, True), ('kit off, latched', 0, False, False), ('kit off, pressed', 0, True, False))
for lbl, nm, q in T:
    d = np.linalg.norm(SB[nm] - np.array(q), axis=1); idx = np.where(d < 1.5)[0]; es = [EB[nm][k] for k in idx]
    line = f"{lbl:36s} @ S {q[0]:5.1f} {q[1]:6.1f} {q[2]:6.1f}: {len(es):3d} mesh edges (max break {max([e[4] for e in es], default=0):5.1f})"
    for st, dt, pr, on in STATES:
        bs, mv = bodies(dt, pr, on); r = reach(es, bs, mv) if es else np.array([])
        line += f" | {st}: {int(r.sum())}/{len(es)}"
    print(line, flush=True)
