# lane 29 (item 2b): can a finger reach the latch zone's sharp edges? Edges: convex mesh edges of the LEFT L-L-LO carrier and button with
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
kitother = [load(f) for f in glob.glob(os.path.join(D, 'GBG-SP-*.stl')) if not any(k in f for k in ('carrier', 'button', 'bolt', 'tell'))]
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
    nb = m.face_normals[fa[i, 0]] + m.face_normals[fa[i, 1]]; nn_ = np.linalg.norm(nb, axis=1); nb = np.where(nn_[:, None] > 1e-6, nb / np.maximum(nn_, 1e-12)[:, None], m.face_normals[fa[i, 0]])   # lane 37: a knife edge (opposite normals) gave nan -> crash
    return [(nm, mid[k], nb[j], L[k], th[k], S[k]) for j, k in enumerate(i)]
def reach(edges, bodies, moved):
    sc = trimesh.util.concatenate(bodies); pq = trimesh.proximity.ProximityQuery(sc); out = []
    for nm, p, n, L, th, S in edges:
        off = moved.get(nm, np.zeros(3)); p = p + off
        steps = [PR + 0.02] if CTL else list(np.arange(PR + 0.02, 30.0, 0.5))
        c = np.array([p + n * s for s in steps]); d = pq.on_surface(c)[1]
        out.append(bool((d >= PR - 0.05).all()))
    return np.array(out)
E = sharp(car, 'car') + sharp(btn, 'btn')
print(f"sharp (break >= {BRK} deg) mesh edges in the latch box: carrier {sum(1 for e in E if e[0] == 'car')}, button {sum(1 for e in E if e[0] == 'btn')}; CTL={CTL}")
P = -8.9 * dv
def kit(dt, pressed): return {'car': -dt * tv, 'btn': -dt * tv + (P if pressed else 0), 'bolt': -dt * tv + (P if pressed else 0), 'tell': -dt * tv}
def bodies(dt, pressed, on):
    mv = kit(dt, pressed); bs = [m.copy().apply_translation(mv[k]) for k, m in (('car', car), ('btn', btn), ('bolt', bolt), ('tell', tell))]
    if on: bs += chair + ([m.copy().apply_translation(-dt * tv) for m in kitother] if dt == 0 else [])
    return bs, mv
for st, dt, pr, on in (('kit on, latched', 0, False, True), ('kit on, pressed', 0, True, True), ('connect 2 out, pressed', 2, True, True),
                       ('connect 6 out, pressed', 6, True, True), ('connect 12 out, pressed', 12, True, True), ('kit off, latched', 0, False, False), ('kit off, pressed', 0, True, False)):
    bs, mv = bodies(dt, pr, on); r = reach(E, bs, mv)
    rows = [e for e, ok in zip(E, r) if ok]
    print(f"{st:26s}: reachable {len(rows)} edges, {sum(e[3] for e in rows):.1f} mm" + ''.join(f"\n     {e[0]} S d' {e[5][0]:5.1f} t' {e[5][1]:6.1f} z {e[5][2]:6.1f} L {e[3]:4.1f} break {e[4]:5.1f}" for e in sorted(rows, key=lambda e: -e[3])[:12]))
