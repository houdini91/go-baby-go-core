#!/usr/bin/env python3
"""round 5c chair check: the front-lock slot + slider channel on top of the page-8 rail (real l62 base; concept cuts).
 S1 back-wall section modulus (rear fibre) at s 70 / 100 / 120 through the slot: today / page 8 (rail) / page 10 (rail + slot).
    Round 5's push check (300 N, ESTIMATE) scales with it: today 2.77x, page 8 2.40x.
 S2 slot + channel vs existing voids (rods, holes, pockets): tool volume over voids, mm3 (0 = hits nothing).
 S3 material left round the slot: wall beside the slot (x 2.75..15) behind the channel, min mm.
 CONTROLS (RED): a full-width 8 mm cut at s 100 must drop W below 0.75; the slot moved onto the rod channel must hit a void."""
import json, os, sys
import numpy as np, trimesh, manifold3d as mf
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import chairmod5c as C5
CM = C5.CM
D = os.path.expanduser('<worktree:r5c-x>/models/seating/laterals/viewer/review_r5c/cad/stl_l62/')
tb = trimesh.load(D + 'base.stl'); tb.apply_scale(1000.0)
B = mf.Manifold(mf.Mesh(vert_properties=np.asarray(tb.vertices, np.float32), tri_verts=np.asarray(tb.faces, np.uint32)))


def tm(m):
    me = m.to_mesh(); return trimesh.Trimesh(np.asarray(me.vert_properties)[:, :3], np.asarray(me.tri_verts), process=True)


def zmod(mesh, z):
    xs = np.arange(-92, 92, 0.5); o = np.array([[x, 200.0, z] for x in xs])
    loc, ri, _ = mesh.ray.intersects_location(o, np.tile([0, -1.0, 0], (len(o), 1)))
    segs = []
    for i in range(len(xs)):
        ys = np.sort(loc[ri == i, 1])[::-1]
        for k in range(0, len(ys) - 1, 2):
            if ys[k] > 85: segs.append((ys[k + 1], ys[k]))
    A = sum(b - a for a, b in segs) * 0.5; cy = sum((b * b - a * a) / 2 for a, b in segs) * 0.5 / A
    I = sum(((b - cy) ** 3 - (a - cy) ** 3) / 3 for a, b in segs) * 0.5
    return I / (max(b for a, b in segs) - cy)


p8 = tm(B - (CM.rail_tool() + CM.sock_tool()))
p10 = tm(B - (CM.rail_tool() + CM.sock_tool() + C5.slot_tool()))
out = {}
res = {}
for z in (70.0, 100.0, 120.0):
    w0, w8, w10 = zmod(tb, z), zmod(p8, z), zmod(p10, z)
    res[f's {z:.0f}'] = dict(W_today=round(w0), W_page8=round(w8), W_page10=round(w10), r8=round(w8 / w0, 3), r10=round(w10 / w0, 3),
                             push_page8=round(2.77 * w8 / w0, 2), push_page10=round(2.77 * w10 / w0, 2))
out['S1 section modulus + push margin (need >= 2)'] = res
hull = mf.Manifold.hull(B)
S = C5.SLOT   # trimmed to d <= 19.5 (inside the 20 mm wall): the hull also holds the air in front of the child face
st = C5._lslot(S['w'], S['s0'], S['s1'], S['d0'], S['d1']) + C5._lbox(-6, 6, S['ch_d0'], 19.5, S['ch_s0'], S['ch_s1'])
out['S2 slot+channel (inside the wall) over existing voids, mm3 (0 = hits nothing)'] = round((st ^ hull).volume() - (st ^ B).volume(), 1)
v = (st.translate((59.3, 0, 0)) ^ hull).volume() - (st.translate((59.3, 0, 0)) ^ B).volume()
out['S2 CONTROL slot moved onto the rod channel x 59.3 (RED > 10)'] = dict(mm3=round(v, 1), ok=bool(v > 10))
# S3: ray forward from the rail floor (d 7) at x 4..14 to the channel/child face
o = [[x, 110 + 0.0875 * z - 7.05, z] for z in range(64, 122, 4) for x in (4.0, 6.5, 10.0, 14.0)]
loc, ri, _ = p10.ray.intersects_location(np.array(o), np.tile([0, -1.0, 0], (len(o), 1)), multiple_hits=False)
w = np.full(len(o), np.nan); w[ri] = np.array(o)[ri, 1] - loc[:, 1]
out['S3 wall beside the slot, rail floor -> child face / channel, min mm (x 4..14)'] = dict(min=round(float(np.nanmin(w)), 1), at=[round(v, 1) for v in o[int(np.nanargmin(w))]])
cut = B - mf.Manifold.cube((184, 10, 80)).translate((-92, -2, 60)).transform(CM.SHEAR)
r = zmod(tm(cut), 100.0) / zmod(tb, 100.0)
out['S1 CONTROL full-width 8 mm cut (RED < 0.75)'] = dict(ratio=round(r, 3), ok=bool(r < 0.75))
m10 = tm(B - (CM.rail_tool() + CM.sock_tool() + C5.slot_tool()))
g = lambda t: (min(abs(t.volume) / 1000, t.area / 100 * 0.12) + 0.2 * (abs(t.volume) / 1000 - min(abs(t.volume) / 1000, t.area / 100 * 0.12))) * 1.27
out['mass base g (chair rule): today / page 8 / page 10'] = [round(g(tb), 1), round(g(p8), 1), round(g(m10), 1)]
print(json.dumps(out, indent=1))
json.dump(out, open(os.path.join(HERE, 'section5c.json'), 'w'), indent=1)
