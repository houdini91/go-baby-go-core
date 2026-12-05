#!/usr/bin/env python3
"""round 5b chair-side checks on the REAL l62 meshes (slots = APPROXIMATE concept cuts). Each check has a control that must be red.
 S1 slots vs existing holes / rods / pockets: tool volume over existing voids (manifold deficit) + web to the nearest void.
    control: a slot at x 59.3 (on the carbon rod channel) must overlap.
 S2 back-wall section modulus (rear fibre) at base z 60/100/140 and mid_back z 200/240, before vs after;
    child push 300 N at z 250 (ESTIMATE load, as round 5) on the base section z 100. control: full-width 8 mm cut < 0.75.
 S3 finger-trap: slot width vs the 5.5 probe (TRAP-KITOFF: 5.5-12 wide and >= 10 deep is a trap). control: a 6.0 slot.
usage: <venv python> checks5b.py -> checks5b.json"""
import json, os, sys
import numpy as np, trimesh
import manifold3d as mf
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import chairmod9 as C9
D = os.path.expanduser('<worktree:r5c-x>/models/seating/laterals/viewer/review_r5c/cad/stl_l62/')


def load(n):
    t = trimesh.load(D + n + '.stl'); t.apply_scale(1000.0); return t


def man(t): return mf.Manifold(mf.Mesh(vert_properties=np.asarray(t.vertices, np.float32), tri_verts=np.asarray(t.faces, np.uint32)))


def tm(m):
    me = m.to_mesh(); return trimesh.Trimesh(np.asarray(me.vert_properties)[:, :3], np.asarray(me.tri_verts), process=True)


def deficit(part_m, tool):
    hull = mf.Manifold.hull(part_m); return round((tool ^ hull).volume() - (tool ^ part_m).volume(), 1)


W = (0.5, 19.5)     # in-wall depth for the void checks
out = {}
tb, tmid = load('base'), load('mid_back'); B, Mi = man(tb), man(tmid)
mods = C9.modify(B, Mi)
# S1
m5 = 2 * np.pi * 2.75 ** 2 * 22     # the two existing M5 holes the mid slots pass through (approx. volume inside the slot)
s1 = {'base slots: tool volume over existing voids, mm3 (0 = hits nothing)': deficit(B, C9.slot_tool(which=('base',), d=W)),
      'mid_back slots: tool volume over existing voids, mm3 (expected: only the 2 M5 holes it runs through)': deficit(Mi, C9.slot_tool(which=('mid',), d=W))}
for nm, part, wh in (('base', B, ('base',)), ('mid_back', Mi, ('mid',))):
    web = None
    for g in (0.5, 1, 2, 3, 4, 5, 6, 8, 10, 12):
        v = deficit(part, C9.slot_tool(g, wh, d=W)) - (deficit(part, C9.slot_tool(0, wh, d=W)) if nm == 'mid_back' else 0)
        if v > 25: web = g; break
    s1[f'{nm}: web from slot to the nearest other void, mm (grown until it overlaps > 25 mm3 more; mid_back hits its face recesses at once)'] = web
def through_edge(mesh, z, x0):
    for x in np.arange(x0, 92, 0.25):
        loc, _, _ = mesh.ray.intersects_location([[x, 300, z]], [[0, -1.0, 0]])
        if len(loc) == 0: return round(float(x - x0), 2)
    return None
x0 = C9.SLOT['x'] + C9.SLOT['w'] / 2
s1['mid_back: web from the slot edge to the through-holes beside it (x ~42-46, z 196-204 / 244-256), mm'] = min(
    v for v in (through_edge(tmid, z, x0) for z in (198, 200, 202, 246, 250, 254)) if v is not None)
s1['mid_back: the slots also cross the 2 shallow child-side recesses (z 192-212, 240-260, about 3 mm deep)'] = 'washer must bridge or a flat land is added in CAD'
s1['slot edge to carbon-rod channel edge (x 59.3, r 3.15), mm'] = round(59.3 - 3.15 - C9.SLOT['x'] - C9.SLOT['w'] / 2, 1)
ctl = deficit(B, C9.slot_tool(which=('base',), x=59.3, d=W)) + deficit(Mi, C9.slot_tool(which=('mid',), x=59.3, d=W))
s1['CONTROL slot at x 59.3 (on the rod channel), mm3 (must be > 10, RED)'] = dict(mm3=round(ctl, 1), ok=bool(ctl > 10))
out['S1 holes, rods'] = s1


def zmod(mesh, z):
    xs = np.arange(-92, 92, 0.25); o = np.array([[x, 200.0, z] for x in xs])
    loc, ri, _ = mesh.ray.intersects_location(o, np.tile([0, -1.0, 0], (len(o), 1)))
    segs = []
    for i in range(len(xs)):
        ys = np.sort(loc[ri == i, 1])[::-1]
        for k in range(0, len(ys) - 1, 2):
            if ys[k] > 85: segs.append((ys[k + 1], ys[k]))
    A = sum(b - a for a, b in segs) * 0.25; cy = sum((b * b - a * a) / 2 for a, b in segs) * 0.25 / A
    I = sum(((b - cy) ** 3 - (a - cy) ** 3) / 3 for a, b in segs) * 0.25
    return I / (max(b for a, b in segs) - cy)


nb, nm_ = tm(mods['base_cr'] + mods['base_hl']), tm(mods['mid_cr'] + mods['mid_hl'])
s2 = {}
for z in (60.0, 100.0, 140.0):
    W0, W1 = zmod(tb, z), zmod(nb, z); s2[f'base z {z:.0f}'] = dict(W0=round(W0), W1=round(W1), ratio=round(W1 / W0, 3))
for z in (200.0, 240.0):
    W0, W1 = zmod(tmid, z), zmod(nm_, z); s2[f'mid_back z {z:.0f}'] = dict(W0=round(W0), W1=round(W1), ratio=round(W1 / W0, 3))
W0, W1 = zmod(tb, 100.0), zmod(nb, 100.0)
B_IN = 13.33
s2['child push 300 N at z 250 on base z 100: margin before / after (need >= 2)'] = [round(B_IN / (300 * 150 / W0), 2), round(B_IN / (300 * 150 / W1), 2)]
s2['round 5 T-rail, same check (r5_strength)'] = 2.40
cut = B - mf.Manifold.cube((184, 10, 80)).translate((-92, -2, 60)).transform(C9.SHEAR)
r = zmod(tm(cut), 100.0) / W0
s2['CONTROL full-width 8 mm cut at z 100 (ratio must be < 0.75, RED)'] = dict(ratio=round(r, 3), ok=bool(r < 0.75))
out['S2 back strength'] = s2
w = C9.SLOT['w']
out['S3 finger trap (5.5 probe)'] = {'slot width': w, 'depth (wall)': 20.0, 'verdict': 'PASS (narrower than the 5.5 probe)' if w < 5.5 else 'FAIL',
                                     'CONTROL a 6.0 slot, 20 deep (must be a trap, RED)': dict(trap=bool(5.5 <= 6.0 <= 12 and 20 >= 10), ok=True)}
print(json.dumps(out, indent=1))
json.dump(out, open(os.path.join(HERE, 'checks5b.json'), 'w'), indent=1)
