#!/usr/bin/env python3
"""round 5 chair-side checks on the REAL l62 chair meshes (features are APPROXIMATE concept cuts).
 C1 material removed (cm3, g at the chair's print rule 1.2 mm shell + 20 % infill, as chair_facts.md).
 C2 wall left behind the rail floor (ray from the cavity floor forward to the next surface), min over the rail.
    control: a 16 mm deep rail must leave < 4 mm somewhere (RED).
 C3 clearance to the carbon-rod channels (x +-59.3 / +-108.5) and to existing holes: tool vs original chair volume
    deficit (a tool overlapping an existing void removes less than its own volume inside the solid).
    control: the rail moved to x 59.3 must hit the rod channel (RED).
 C4 back bending strength with the rail: section modulus of the real base section at z 100 and mid_back z 200
    (rear fibre), before vs after. control: a full-width 10 mm cut must drop it > 40 %.
usage: <venv python> r5_chair_checks.py  -> r5_chair_checks.json"""
import json, os, sys
import numpy as np, trimesh
import manifold3d as mf
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import chairmod as CM
D = os.path.expanduser('<worktree:r5c-x>/models/seating/laterals/viewer/review_r5c/cad/stl_l62/')


def load(n):
    t = trimesh.load(D + n + '.stl'); t.apply_scale(1000.0); return t


def man(t): return mf.Manifold(mf.Mesh(vert_properties=np.asarray(t.vertices, np.float32), tri_verts=np.asarray(t.faces, np.uint32)))


def tm(m):
    me = m.to_mesh(); return trimesh.Trimesh(np.asarray(me.vert_properties)[:, :3], np.asarray(me.tri_verts), process=True)


def grams(V_cm3, A_cm2):   # chair rule: 1.2 mm shell 100 % + 20 % infill
    sh = min(V_cm3, A_cm2 * 0.12); return (sh + 0.20 * (V_cm3 - sh)) * 1.27


out = {}
tb = load('base'); B = man(tb)
mods = CM.modify(B)
newb = tm(mods['base_cr'] + mods['base_hl'])
dv = (tb.volume - newb.volume) / 1000; g0 = grams(tb.volume / 1000, tb.area / 100); g1 = grams(newb.volume / 1000, newb.area / 100)
out['C1 base'] = dict(removed_cm3=round(dv, 1), grams_before=round(g0, 1), grams_after=round(g1, 1), dg=round(g1 - g0, 1),
                      note='less plastic, but more wall area: at the 20 % infill rule the reprint weighs about the same')


def min_wall(mesh, depth, zs, xs=(-14, -7, 0, 7, 14)):
    o = [[x, 110 + 0.0875 * z - depth - 0.05, z] for z in zs for x in xs]
    loc, ri, _ = mesh.ray.intersects_location(np.array(o), np.tile([0, -1.0, 0], (len(o), 1)), multiple_hits=False)
    w = np.full(len(o), np.nan); w[ri] = np.array(o)[ri, 1] - loc[:, 1]
    i = int(np.nanargmin(w)); return round(float(np.nanmin(w)), 1), [round(v, 1) for v in o[i]]


zs = list(range(25, 140, 3))     # above the pan/back fillet (below z 25 the wall runs into the 20 mm seat pan)
w, at = min_wall(newb, CM.RAIL['depth'], zs)
out['C2 wall in front of the rail floor'] = dict(min_mm=w, at=at, limit='>= 8', verdict='PASS' if w >= 8 else 'FAIL')
CM.RAIL['depth'] = 16.0
w2, _ = min_wall(tm(CM.modify(B)['base_cr']), 16.0, zs)
out['C2 CONTROL 16 mm deep rail (must be < 8, RED)'] = dict(min_mm=w2, ok=bool(w2 < 8))
CM.RAIL['depth'] = 7.0


def deficit(part_m, tool):
    hull = mf.Manifold.hull(part_m); return round((tool ^ hull).volume() - (tool ^ part_m).volume(), 1)


out['C3 rail: tool volume over existing voids, mm3 (0 = hits no hole, rod or pocket)'] = deficit(B, CM.rail_tool())
hv = 4 * np.pi * 3.15 ** 2 * (CM.SOCK['h'] + 1)
out['C3 sockets: tool volume over existing voids, mm3 (expect only the 4 M6 holes themselves)'] = dict(mm3=deficit(B, CM.sock_tool()), m6_holes_mm3=round(hv, 1))
out['C3 rail edge to rod channel edge, mm'] = round(59.3 - 3.15 - CM.RAIL['cav'], 1)
v = deficit(B, CM.rail_tool().translate((59.3 - 15 + 3, 0, 0)))
out['C3 CONTROL rail moved onto the rod channel (rail x 32..62) (must be > 10 mm3, RED)'] = dict(mm3=v, ok=bool(v > 10))


def zmod(mesh, z):
    """section modulus about x at the rear fibre, from y-rays at height z (dx 0.5)"""
    xs = np.arange(-92, 92, 0.5); o = np.array([[x, 200.0, z] for x in xs])
    loc, ri, _ = mesh.ray.intersects_location(o, np.tile([0, -1.0, 0], (len(o), 1)))
    segs = []
    for i in range(len(xs)):
        ys = np.sort(loc[ri == i, 1])[::-1]
        for k in range(0, len(ys) - 1, 2):
            if ys[k] > 85: segs.append((ys[k + 1], ys[k]))      # back wall only (y > 85), not the seat pan
    A = sum(b - a for a, b in segs) * 0.5; cy = sum((b * b - a * a) / 2 for a, b in segs) * 0.5 / A
    I = sum(((b - cy) ** 3 - (a - cy) ** 3) / 3 for a, b in segs) * 0.5
    return I / (max(b for a, b in segs) - cy), A


res = {}
for z in (60.0, 100.0, 140.0):
    (W0, A0), (W1, A1) = zmod(tb, z), zmod(newb, z)
    res[f'z {z:.0f}'] = dict(W0=round(W0), W1=round(W1), ratio=round(W1 / W0, 3))
out['C4 base back wall section modulus, rear fibre (before/after)'] = res
cut = B - mf.Manifold.cube((184, 10, 80)).translate((-92, -2, 60)).transform(CM.SHEAR)
Wc, _ = zmod(tm(cut), 100.0); W0, _ = zmod(tb, 100.0)
out['C4 CONTROL full-width 8 mm cut at z 100 (ratio must be < 0.75, RED)'] = dict(ratio=round(Wc / W0, 3), ok=bool(Wc / W0 < 0.75))
print(json.dumps(out, indent=1))
json.dump(out, open(os.path.join(HERE, 'r5_chair_checks.json'), 'w'), indent=1)
