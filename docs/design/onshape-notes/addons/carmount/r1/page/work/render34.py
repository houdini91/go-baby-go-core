"""3/4 view of the REAL chair (stl_l62 parts, read-only) on the R2-A concept kit (APPROXIMATE meshes from
review2/proofs/meshes, M car = PW Jeep, seat out, 20 deg). Flat-shaded vector art: numpy z-buffer -> per (part, shade) regions
-> shapely polygons -> one inline SVG. Writes ../sketches/view34.svg"""
import glob, math, os, sys, numpy as np, trimesh
from shapely.geometry import box as sbox
from shapely.ops import unary_union
C = os.path.expanduser('<worktree:r5c-x>/models/seating/laterals/viewer/review_r5c/cad/stl_l62/')
P = os.path.expanduser('docs/design/onshape-notes/addons/carmount/r1/review2/proofs/meshes/')
DEG = int(sys.argv[1]) if len(sys.argv) > 1 else 20
SF = {0: 0, 10: 16, 20: 32, 30: 46}; RAISE = {0: 0, 10: 3, 20: 9, 30: 17}
def ld(p, units='m'):
    m = trimesh.load(p, force='mesh')
    if units == 'm': m.apply_scale(1000.0)
    return m
th = math.radians(DEG); c, s = math.cos(th), math.sin(th)
# chair pose: rotate about x (y' = c y + s z, z' = -s y + c z), RB (y 110, z 0) -> (110 - sf, 12 + raise)
T = np.eye(4); T[1, 1:3] = [c, s]; T[2, 1:3] = [-s, c]
T[1, 3] = (110 - SF[DEG]) - c * 110; T[2, 3] = (12 + RAISE[DEG]) + s * 110
parts = []
for n in ('base', 'left_arm_rest', 'right_arm_rest', 'mid_back', 'top_back', 'left_wing', 'right_wing'):
    m = ld(C + n + '.stl'); m.apply_transform(T); parts.append(('chair', m))
d = P + f'asm_{DEG}/'
for n, k in (('wedge', 'wedge'), ('rail_l', 'metal'), ('rail_r', 'metal'), ('footbar', 'kit')):
    parts.append((k, ld(d + n + '.stl')))
# jaw + stay (simple boxes, APPROXIMATE): rim of the M car seat-out at 95 above the chair underside at 0 deg (fit_review2)
z0 = 12; hw = 95; wy = 110 + 40 + 0.0875 * hw          # wall face y at the rim, mode B (+40 seat-back gone)
jaw = trimesh.creation.box(extents=[120, 26, 22]); jaw.apply_translation([0, wy + 2, z0 + hw + 4]); parts.append(('kit', jaw))
for x in (-30, 30):
    b = np.array([x, 110 + 0.0875 * 296 + 3, 296.0]); b = (T[:3, :3] @ b) + T[:3, 3]
    a = np.array([x, wy - 4, z0 + hw + 8])
    v = b - a; L = np.linalg.norm(v); st = trimesh.creation.box(extents=[25, 3, L])
    R = trimesh.geometry.align_vectors([0, 0, 1], v / L); st.apply_transform(R); st.apply_translation((a + b) / 2); parts.append(('metal', st))
# car context: the car's rear body wall (rim) the jaw hooks over, APPROXIMATE
wall = trimesh.creation.box(extents=[220, 2.5, 70]); wall.apply_translation([0, wy + 1.25 + 1, z0 + hw - 35]); parts.append(('car', wall))
# view: azimuth from front-left, elevation 25
az, el = math.radians(float(os.environ.get('AZ', '142'))), math.radians(24)
Rz = np.array([[math.cos(az), -math.sin(az), 0], [math.sin(az), math.cos(az), 0], [0, 0, 1]])
# camera looks along +y rotated (front of chair is -y): we want to see the front-left. view dir d = from camera to scene
V = np.array([[1, 0, 0], [0, math.sin(el), math.cos(el)], [0, -math.cos(el), math.sin(el)]]) @ Rz   # rows: screen x, screen y(up), depth(toward viewer)
light = np.array([-0.4, -0.7, 0.6]); light /= np.linalg.norm(light)
W, H = 900, 760
allp = np.vstack([m.vertices @ V.T for _, m in parts])
lo, hi = allp.min(0), allp.max(0); sc = min((W - 40) / (hi[0] - lo[0]), (H - 40) / (hi[1] - lo[1]))
def scr(p): return np.c_[(p[:, 0] - lo[0]) * sc + 20, (hi[1] - p[:, 1]) * sc + 20, p[:, 2]]
zb = np.full((H, W), -1e9); lab = np.full((H, W), -1, int)
BANDS = 5; labels = []
for pi, (kind, m) in enumerate(parts):
    v = scr(m.vertices @ V.T); n = m.face_normals
    facing = (n @ V.T)[:, 2] > 0
    sh = np.clip(0.35 + 0.65 * np.clip(n @ light, 0, 1), 0, 1); band = np.minimum((sh * BANDS).astype(int), BANDS - 1)
    for f in np.where(facing)[0]:
        tri = v[m.faces[f]]; x0, y0 = np.floor(tri[:, :2].min(0)).astype(int); x1, y1 = np.ceil(tri[:, :2].max(0)).astype(int)
        x0, y0 = max(x0, 0), max(y0, 0); x1, y1 = min(x1, W - 1), min(y1, H - 1)
        if x1 < x0 or y1 < y0: continue
        xs, ys = np.meshgrid(np.arange(x0, x1 + 1) + .5, np.arange(y0, y1 + 1) + .5)
        (ax, ay, az_), (bx, by, bz), (cx, cy, cz) = tri
        den = (by - cy) * (ax - cx) + (cx - bx) * (ay - cy)
        if abs(den) < 1e-9: continue
        l1 = ((by - cy) * (xs - cx) + (cx - bx) * (ys - cy)) / den; l2 = ((cy - ay) * (xs - cx) + (ax - cx) * (ys - cy)) / den; l3 = 1 - l1 - l2
        ins = (l1 >= -1e-6) & (l2 >= -1e-6) & (l3 >= -1e-6)
        if not ins.any(): continue
        z = l1 * az_ + l2 * bz + l3 * cz
        sub = zb[y0:y1 + 1, x0:x1 + 1]; upd = ins & (z > sub)
        sub[upd] = z[upd]; lab[y0:y1 + 1, x0:x1 + 1][upd] = pi * BANDS + band[f]
FILL = {'chair': ['#8f887a', '#a49d8e', '#b8b1a2', '#cbc4b5', '#dcd6c9'], 'wedge': ['#2e7d4a', '#3f9560', '#57ad77', '#74c290', '#93d6aa'],
        'kit': ['#5b4fa0', '#6f63b4', '#857ac7', '#9d93d6', '#b7aee4'], 'metal': ['#4a5568', '#5d6b80', '#748399', '#8d9bb0', '#a8b4c6'], 'car': ['#c9d3dc', '#d3dbe2', '#dde3e8', '#e6ebef', '#eef1f4']}
out = []
for L in np.unique(lab):
    if L < 0: continue
    pi, b = divmod(int(L), BANDS); kind = parts[pi][0]
    mask = lab == L; boxes = []
    for y in range(H):
        row = mask[y]
        if not row.any(): continue
        dif = np.diff(np.r_[0, row.astype(int), 0]); st = np.where(dif == 1)[0]; en = np.where(dif == -1)[0]
        boxes += [sbox(a, y, e, y + 1) for a, e in zip(st, en)]
    g = unary_union(boxes).simplify(0.7)
    geoms = getattr(g, 'geoms', [g])
    dpath = ''
    for gg in geoms:
        if gg.is_empty: continue
        for ring in [gg.exterior] + list(gg.interiors):
            pts = np.asarray(ring.coords); dpath += 'M' + 'L'.join(f'{x:.0f},{y:.0f}' for x, y in pts) + 'Z'
    out.append((pi, f'<path d="{dpath}" fill="{FILL[kind][b]}" fill-rule="evenodd"/>'))
def lab_at(p3, txt, dy=0):
    q = scr((np.asarray(p3, float) @ V.T)[None])[0]
    left = q[0] < W / 2; tx = 10 if left else W - 10; ty = q[1] + dy
    return (f'<polyline points="{q[0]:.0f},{q[1]:.0f} {tx + (40 if left else -40):.0f},{ty:.0f} {tx:.0f},{ty:.0f}" fill="none" stroke="currentColor" stroke-width="1.3"/>'
            f'<circle cx="{q[0]:.0f}" cy="{q[1]:.0f}" r="3.5" fill="currentColor"/>'
            f'<text x="{tx + (-6 if left else 6):.0f}" y="{ty + 6:.0f}" font-size="30" text-anchor="{"end" if left else "start"}" fill="currentColor">{txt}</text>')
yrb = 110 - SF[DEG]
L = eval(os.environ.get('LABELS', 'None')) or {}
labels = [lab_at(p, t, dy) for t, (p, dy) in L.items()]
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-330 0 {W+660} {H}" role="img" aria-label="3/4 view of the chair on the tilt wedge">'
       + ''.join(p for _, p in out) + ''.join(labels) + '</svg>')
os.makedirs('../sketches', exist_ok=True); open(f'../sketches/view34_{DEG}.svg', 'w').write(svg)
print('svg bytes', len(svg))
