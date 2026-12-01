"""l55e: concept C update (owner 2026-11-30: ring yes, the cap a smooth domed 'pillow', no inner oval).
APPROXIMATE concept meshes, world mm, on the real lane-53 STLs. Same frame / helpers as l55d proofs/build.py.
Cap = prism along d' (exact, so the ring always clears it) cut by a smooth top: rim R1.5 roll-off + pillow dome
(product of parabolas across x along the tilted cap axes, high point at the cap centre in the face view)."""
import json, os, sys
import numpy as np, trimesh, manifold3d as m3
from load import man, tmof
S = os.environ.get('GBG_STL_L53', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..','..','..', 'stl_l53'))
HERE = os.path.dirname(os.path.abspath(__file__)); os.makedirs(HERE + '/mesh', exist_ok=True)
XS = 161.4; D = np.array([0.79577626, 0.60559074, 0.0]); KY = D[1] / D[0]
TILT = np.arctan(0.0875)
P = dict(w=11.0, l=27.0, gap=0.5, R=1.5, p0=0.2, Hd=float(os.environ.get('HD', 1.1)), ring_t=1.8,
         ring_off=float(os.environ.get('RING0', 9.5)), land=1.2, depth=10.0)
def y_edge(z): return 84.49 + 0.0875 * (z - 226.0)
YC = y_edge(244.0) - P['land'] - P['R'] - P['gap'] - P['w'] / 2; ZC = 244.0
def ld(f, side=+1):
    for g in (f, f.replace('.stl', ' (1).stl')):
        p = os.path.join(S, g)
        if not os.path.exists(p): continue
        m = trimesh.load(p, force='mesh'); m.vertices = m.vertices * 1000
        if np.sign(m.vertices[:, 0].mean()) == side: return m
    raise SystemExit('no ' + f)
def save(name, m):
    if not isinstance(m, trimesh.Trimesh): m = tmof(m)
    m.export(HERE + '/mesh/' + name + '.stl'); return 'mesh/' + name + '.stl'
def uv(y, z):   # face coords -> cap axes (u across, v along the tilted long axis)
    dy, dz = y - YC, z - ZC; c, s = np.cos(TILT), np.sin(TILT)
    return dy * c - dz * s, dy * s + dz * c
def sd_stad(y, z, w, l):
    u, v = uv(y, z); h = (l - w) / 2; return np.hypot(u, v - np.clip(v, -h, h)) - w / 2
def stad_pts(w, l, g=0.0, n=60):
    r = w / 2 + g; h = (l - w) / 2; Q = []
    for a in np.linspace(0, np.pi, n): Q.append((r * np.cos(a), h + r * np.sin(a)))
    for a in np.linspace(np.pi, 2 * np.pi, n): Q.append((r * np.cos(a), -h + r * np.sin(a)))
    Q = np.array(Q); c, s = np.cos(TILT), np.sin(TILT)
    return np.c_[YC + Q[:, 0] * c + Q[:, 1] * s, ZC - Q[:, 0] * s + Q[:, 1] * c]
# ---- q-space (qy, qz, H): world = (XS + H, qy + KY*H, qz): a 'vertical' prism in q is a prism along d' in the world
QW = np.array([[0, 0, 1, XS], [1, 0, KY, 0], [0, 1, 0, 0]], float)
def prism_q(P2, h0, h1):
    return m3.Manifold.extrude(m3.CrossSection([P2.tolist()]), h1 - h0).translate([0, 0, h0])
def to_world(M): return M.transform(QW.tolist())
def dome(y, z):
    u, v = uv(y, z); return np.clip(1 - (u / (P['w'] / 2)) ** 2, 0, None) * np.clip(1 - (v / (P['l'] / 2)) ** 2, 0, None)
def H_of(qy, qz, Hd=None):
    Hd = P['Hd'] if Hd is None else Hd; R = P['R']
    def rimf(y, z):
        d = -sd_stad(y, z, P['w'], P['l'])
        dd = np.clip(d, 0, R); r_ = -(R - np.sqrt(np.maximum(R * R - (R - dd) ** 2, 0)))
        return np.where(d < 0, -R + 3 * d, r_)
    H = P['p0'] + rimf(qy, qz)
    for _ in range(30):   # rim roll-off and dome both evaluated in FACE coords (y = qy + KY H): the cap reads centred and even face-on
        yf = qy + KY * np.maximum(H, 0.0)   # face coords above the face plane; below it the roll-off follows the d' column (no runaway)
        H = 0.5 * H + 0.5 * (P['p0'] + rimf(yf, qz) + Hd * dome(yf, qz))
    return H
def heightfield_solid(step=0.06, Hd=None):
    B = stad_pts(P['w'], P['l']); y0, z0 = B.min(0) - 0.4; y1, z1 = B.max(0) + 0.4
    ny, nz = int((y1 - y0) / step) + 1, int((z1 - z0) / step) + 1
    gy, gz = np.meshgrid(np.linspace(y0, y1, ny), np.linspace(z0, z1, nz), indexing='ij')
    H = H_of(gy, gz, Hd); bot = -P['depth'] * D[0] - 1.0
    V = np.r_[np.c_[gy.ravel(), gz.ravel(), H.ravel()], np.c_[gy.ravel(), gz.ravel(), np.full(gy.size, bot)]]
    idx = np.arange(ny * nz).reshape(ny, nz); N = ny * nz
    a, b, c, d = idx[:-1, :-1].ravel(), idx[1:, :-1].ravel(), idx[1:, 1:].ravel(), idx[:-1, 1:].ravel()
    F = [np.c_[a, b, c], np.c_[a, c, d], np.c_[a + N, c + N, b + N], np.c_[a + N, d + N, c + N]]
    def side(e):   # boundary edge chain e (ordered), wall down to bot
        e0, e1 = e[:-1], e[1:]; return [np.c_[e0, e0 + N, e1 + N], np.c_[e0, e1 + N, e1]]
    for e in (idx[:, 0], idx[-1, :], idx[::-1, -1], idx[0, ::-1]): F += side(e)
    T = trimesh.Trimesh(V, np.vstack(F), process=True)
    if T.volume < 0: T.invert()
    return man(T)
def cap_mesh(Hd=None, step=0.06):
    hf = heightfield_solid(step=step, Hd=Hd)
    pr = prism_q(stad_pts(P['w'], P['l']), -P['depth'] * D[0], 6.0)
    return to_world(hf ^ pr)
def slab(P2, x, thick=0.01):
    return m3.Manifold.extrude(m3.CrossSection([P2.tolist()]), thick).transform([[0, 0, 1, x - thick], [1, 0, 0, 0], [0, 1, 0, 0]])
def along_d(P2, x_top, length):
    s0 = slab(P2, x_top + 0.001); return m3.Manifold.batch_hull([s0, s0.translate((-D * length).tolist())])
def aperture_cut(depth=14.0, up=3.0):
    """ring aperture: the R1.5 rim measured on the face (face-aligned, so it reads even all round, as approved in l55d) UNION the
    hole along d' (12 x 28) at every depth: the cap column (11 x 27, also along d') keeps its 0.5 gap through the whole stroke."""
    w, l, R = P['w'] + 2 * P['gap'], P['l'] + 2 * P['gap'], P['R']; parts = []; prev = None
    for dl in np.linspace(0, R, 13):
        g = R - np.sqrt(max(R * R - (R - dl) ** 2, 0)); s_ = slab(stad_pts(w, l, g), XS - dl)
        if prev is not None: parts.append(m3.Manifold.batch_hull([prev, s_]))
        prev = s_
    parts.append(m3.Manifold.batch_hull([slab(stad_pts(w, l, R), XS), slab(stad_pts(w, l, R), XS + up)]))
    parts.append(to_world(prism_q(stad_pts(w, l), -depth * D[0], up)))
    return m3.Manifold.batch_boolean(parts, m3.OpType.Add)
def ring_outline(off=None, n=120):
    off = P['ring_off'] if off is None else off
    bz = stad_pts(P['w'] + 2 * P['gap'], P['l'] + 2 * P['gap'], off, n)
    keep = bz[:, 0] < y_edge(bz[:, 1]) - 0.05
    i0 = [i for i in range(len(bz)) if keep[i] and not keep[i - 1]][0]
    return np.roll(bz, -i0, axis=0)[np.roll(keep, -i0)]
def ring_solid(off=None):
    """the trim ring (concept): outline (clipped at the seam) along d' 0..ring_t below the face, minus the aperture."""
    o = ring_outline(off); o = np.r_[o, [[y_edge(o[-1, 1]) - 0.05, o[-1, 1]], [y_edge(o[0, 1]) - 0.05, o[0, 1]]]]
    pr = to_world(prism_q(o, -P['ring_t'] * D[0], 0.0))
    return pr - aperture_cut()
# ---- tell (orange strip) in the aperture's z-low wall below the ring: follows the end arc, set back 0.8, window d' 3.0..8.5 below the face
_S0 = float(os.environ.get('TELL_S0', 5.5))
TELL = dict(s0=_S0, s1=8.5, back=0.8, thick=1.2, half_len=3.5, lip=round(_S0 - 2.8, 2))   # strip top s 2.8 (x-depth 2.2, 0.7 below the rim round)
def tell_parts():
    r_ap = (P['w'] + 2 * P['gap']) / 2; h = (P['l'] - P['w']) / 2; c, s = np.cos(TILT), np.sin(TILT)
    cy, cz = YC - h * s, ZC - h * c   # centre of the z-low end arc (face coords); lowest point straight below it
    hang = TELL['half_len'] / (r_ap + TELL['back'])
    def sector(r0, r1, a0, a1, s0, s1, n=8):
        parts = []
        for a, b in zip(np.linspace(a0, a1, n)[:-1], np.linspace(a0, a1, n)[1:]):
            Q = np.array([[cy + r * np.cos(t), cz + r * np.sin(t)] for r, t in ((r0, a), (r1, a), (r1, b), (r0, b))])
            s_top = slab(Q, XS).translate((-D * s0).tolist()); parts.append(m3.Manifold.batch_hull([s_top, s_top.translate((-D * (s1 - s0)).tolist())]))
        return m3.Manifold.batch_boolean(parts, m3.OpType.Add)
    a0, a1 = -np.pi / 2 - hang, -np.pi / 2 + hang
    strip = sector(r_ap + TELL['back'], r_ap + TELL['back'] + TELL['thick'], a0, a1, TELL['s0'] - TELL['lip'], TELL['s1'])
    window = sector(r_ap - 0.3, r_ap + TELL['back'] + 0.01, a0, a1, TELL['s0'], TELL['s1'])          # opening in the wall (lip above s0)
    pocket = sector(r_ap + TELL['back'] - 0.01, r_ap + TELL['back'] + TELL['thick'] + 0.15, a0 - 0.02, a1 + 0.02, TELL['s0'] - TELL['lip'] - 0.15, TELL['s1'] + 0.15)
    return strip, window + pocket, (cy, cz - r_ap)
if __name__ == '__main__':
    car = ld('GBG-SP-AR-L-L-LO-r5c carrier.stl'); btn = ld('GBG-SP-BT-r5c button.stl'); wing = ld('left_wing.stl')
    others = [ld(f) for f in ['GBG-SP-PD-r5c pad shell.stl', 'GBG-SP-TS-r5c tell strip (orange).stl', 'GBG-SP-BL-r5c bolt.stl']]
    Mcar = man(car); Mw = man(wing)
    files = {'wing': save('wing', Mw ^ m3.Manifold.cube([80, 120, 140]).translate([110, 30, 180])), 'car_today': save('car_today', Mcar),
             'btn_today': save('btn_today', man(btn)), 'pad': save('pad', man(others[0])), 'tell_today': save('tell_today', man(others[1])),
             'bolt': save('bolt', man(others[2]))}
    RE = 2.5; sl = []
    for dl in np.linspace(0, RE, 8):
        ye = lambda z: y_edge(z) + np.sqrt(max(RE * RE - (RE - dl) ** 2, 0))
        sl.append(slab(np.array([[65.5, 225.0], [ye(225.0), 225.0], [ye(263.0), 263.0], [65.5, 263.0]]), XS - dl))
    FILL = m3.Manifold.batch_boolean([m3.Manifold.batch_hull([a, b_]) for a, b_ in zip(sl[:-1], sl[1:])] + [m3.Manifold.batch_hull([sl[-1], sl[-1].translate([-11.4, 0, 0])])], m3.OpType.Add) - Mw
    base = Mcar + FILL
    strip, tcut, tlow = tell_parts()
    carC = base - aperture_cut() - tcut
    w, l, g = P['w'], P['l'], P['gap']
    shadow = along_d(stad_pts(w + 2 * g - 0.02, l + 2 * g - 0.02), XS - P['R'] - 0.4, 6.0) - along_d(stad_pts(w + 0.02, l + 0.02), XS, 12)
    cap = cap_mesh(); cap_old = None
    files.update(car_C=save('car_C', carC), cap_C=save('cap_C', cap), sh_C=save('sh_C', shadow), tell_C=save('tell_C', strip),
                 cap_C_unl=save('cap_C_unl', cap.translate((-D * 8.3).tolist())), ring_C=save('ring_C', ring_solid()))
    capT = tmof(cap); xmax = capT.bounds[1, 0]
    info = dict(P=P, YC=YC, crown_x=float(xmax), crown_above_ring=float(xmax - XS), cap_vol=float(cap.volume()), tell=TELL, tell_low_pt=[float(v) for v in tlow],
                car_xmax=float(tmof(carC).bounds[1, 0]))
    print(json.dumps(info, indent=1))
    json.dump(dict(files=files, info=info), open(HERE + '/build_e.json', 'w'), indent=1)
