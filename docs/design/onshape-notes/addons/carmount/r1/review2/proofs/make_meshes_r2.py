"""REVIEW 2 concept meshes (APPROXIMATE, not CAD). Deck frame mm: x across the car, y + = rearward (chair frame), z up,
rail top z 0. Car = M (PW Jeep Wrangler, mode B, ESTIMATE): set-forward 0/16/32/46, rear raise 0/3/9/17 (fit_review2.json).
Keying = the two 2020 rails are NOT centred: left at x -60, right at x +75. The wedge has two 20.4-wide, 10-deep channels
over them, so a wedge turned 180 deg about z has its channels 15 mm off the rails and sits 10 mm high.
Channel walls that face DOWN when printed on the side (+x up) are 45-deg chamfered (variant 'sq' keeps them square).
Dirs written in METRES (Onshape convention, for probe.py / assembly.py); print meshes in mm.
  meshes/asm_<deg>/       wedge + rail_l + rail_r + footbar  (wedge seated)
  meshes/asm_<deg>_rot/   same with the wedge turned 180 deg about z (its own centre), the misuse case
  meshes/foot/            rail end plugged 12 deep into a solid printed foot block (kit-off cap probe)
  meshes/jaw/             rim jaw on a 2.0 mm rim proxy, 6 mm slot, no shim (worst throat)
  meshes/print/wedge_<deg>.stl, wedge_30_sq.stl (mm)"""
import os, math, numpy as np, trimesh
from shapely.geometry import Polygon, box
from shapely.ops import unary_union
from shapely import affinity
from trimesh.creation import extrude_polygon
SF = {0: 0, 10: 16, 20: 32, 30: 46}; RAISE = {0: 0, 10: 3, 20: 9, 30: 17}
RX = (-60.0, 75.0); YF = -90 - SF[30]          # foot-bar face
def save(m, path, metres=True):
    os.makedirs(os.path.dirname(path), exist_ok=True); m = m.copy()
    if metres: m.apply_scale(0.001)
    m.export(path, file_type='stl_ascii')
def prism_x(poly_yz, x0, x1):   # polygon in (y,z) extruded along x
    m = extrude_polygon(poly_yz, x1 - x0)
    m.apply_transform(np.array([[0, 0, 1, x0], [1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1.]])); return m
def prism_y(poly_xz, y0, y1):   # polygon in (x,z) extruded along y
    m = extrude_polygon(poly_xz, y1 - y0)
    m.apply_transform(np.array([[1, 0, 0, 0], [0, 0, 1, y0], [0, 1, 0, 0], [0, 0, 0, 1.]])); return m
# 2020 profile (simplified B-type, as review1)
outer = box(-10, -10, 10, 10); cuts = []
for r in range(4):
    s = unary_union([box(-3.1, 10 - 1.8, 3.1, 10.01), box(-4.5, 4.6, 4.5, 10 - 1.8)]); cuts.append(affinity.rotate(s, 90 * r, origin=(0, 0)))
prof = outer.difference(unary_union(cuts))
def rail(xc, y0=-160, y1=150):
    return prism_y(affinity.translate(prof, xc, -10), y0, y1)
def wedge(deg, sq=False):
    th = math.radians(deg); yrb = 110 - SF[deg]; ztop = 12 + RAISE[deg]
    yf = YF + 0.5
    side = Polygon([(yf, -10), (yrb, -10), (yrb, ztop), (yf, ztop + (yrb - yf) * math.tan(th))])
    body = prism_x(side, -88, 88)
    cut = []
    for rx in RX:
        a, b = rx - 10.2, rx + 10.2
        sec = box(a, -10.01, b, 0) if sq else Polygon([(a, -10.01), (b + 10.01, -10.01), (b, 0), (a, 0)])
        cut.append(sec)
    cm = trimesh.util.concatenate([prism_y(c, yf - 1, yrb + 1) for c in cut])
    return body.difference(cm)
deck = [rail(RX[0]), rail(RX[1])]
footbar = trimesh.creation.box(extents=[205, 24, 40]); footbar.apply_translation([2.5, YF - 12, 0])
for deg in (0, 10, 20, 30):
    w = wedge(deg); d = f'meshes/asm_{deg}'
    save(w, f'{d}/wedge.stl'); save(deck[0], f'{d}/rail_l.stl'); save(deck[1], f'{d}/rail_r.stl'); save(footbar, f'{d}/footbar.stl')
    c = w.bounds.mean(0); wr = w.copy(); wr.apply_transform(trimesh.transformations.rotation_matrix(math.pi, [0, 0, 1], [c[0], c[1], 0]))
    d2 = f'meshes/asm_{deg}_rot'
    save(wr, f'{d2}/wedge.stl'); save(deck[0], f'{d2}/rail_l.stl'); save(deck[1], f'{d2}/rail_r.stl'); save(footbar, f'{d2}/footbar.stl')
    save(w, f'meshes/print/wedge_{deg}.stl', metres=False)
    print(deg, 'wedge bbox mm', np.round(w.extents, 1), 'vol cm3', round(w.volume / 1000), 'watertight', w.is_watertight)
save(wedge(30, sq=True), 'meshes/print/wedge_30_sq.stl', metres=False)
# kit-off: rail end inside a solid printed foot (x axis = rail axis here, rail from x 0 to 150, foot x -28..12)
r = prism_x(prof, 0, 150) if False else None
rail_x = extrude_polygon(prof, 150); rail_x.apply_transform(np.array([[0, 0, 1, 0], [1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1.]]))
foot = trimesh.creation.box(extents=[40, 32, 32]); foot.apply_translation([-8, 0, 0])
foot = foot.difference(trimesh.creation.box(extents=[12.4, 20.4, 20.4]).apply_translation([6.2 + 0.01, 0, 0]))
save(foot, 'meshes/foot/foot.stl'); save(rail_x, 'meshes/foot/rail.stl')
# jaw on the rim: rim proxy = 2.0 mm wall along x, from z -80 to 0; jaw = inverted U, slot 6, legs 10 thick, hook 20 deep, 120 wide
rim = trimesh.creation.box(extents=[160, 2.0, 80]); rim.apply_translation([0, 0, -40])
U = Polygon([(-1 - 10, -20), (-1, -20), (-1, 0.0), (5, 0.0), (5, -60), (15, -60), (15, 10), (-11, 10)])   # y,z: slot y -1..5
jaw = prism_x(U, -60, 60)
save(jaw, 'meshes/jaw/jaw.stl'); save(rim, 'meshes/jaw/rim.stl')
print('foot', foot.is_watertight, 'jaw', jaw.is_watertight)
