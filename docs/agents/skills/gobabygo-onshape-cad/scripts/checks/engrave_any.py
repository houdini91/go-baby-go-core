# lane 37: owner rule "have it or not, but no in between" for ANY engraving (pad 'PD r5c', coupon 'CPN-P r5c' / 'CPN-W r5c', ...).
# A whole engraving has every glyph wall at the full depth (DEPTH +- TOL along the text normal). An engraving on a face that curves away
# from the text plane, or runs over an edge / slot, leaves walls shallower than DEPTH (or deeper steps): PARTIAL = FAIL.
# Glyph walls = connected triangles whose normal is ~ square to the text normal (|n . fn| < 0.3), inside the text box (+ MARGIN), with an
# extent along the normal <= 1.0 (taller walls belong to the part, not the text). ABSENT (no glyph wall in the box) = allowed.
# usage: <venv>/bin/python engrave_any.py <stl> <nx,ny,nz> <cx,cy,cz> <ux,uy,uz> <w> <h> [name]
#   n = text normal (out of the face, world), c = text box centre (mm, world; approximate is fine: the box is grown by MARGIN),
#   u = text direction, w x h = box size (FS engrave(): w = h * 0.62 * len(text)). STL in metres.
# Negative control (must FAIL): lane 35's partial carrier engraving (l36 stl_fs36b, CTL box of engrave_face.py): see l37 logs.
import sys, numpy as np, trimesh
DEPTH, TOL, MARGIN = 0.4, 0.06, 1.5
stl, n, c, u, w, h = sys.argv[1], *[np.array([float(v) for v in a.split(',')]) for a in sys.argv[2:5]], float(sys.argv[5]), float(sys.argv[6])
name = sys.argv[7] if len(sys.argv) > 7 else stl
n = n / np.linalg.norm(n); u = u - n * (u @ n); u /= np.linalg.norm(u); v = np.cross(n, u)
m = trimesh.load(stl); m.apply_scale(1000.0)
fn = m.face_normals; cen = m.triangles_center
loc = cen - c
inbox = (np.abs(loc @ u) < w / 2 + MARGIN) & (np.abs(loc @ v) < h / 2 + MARGIN) & (np.abs(loc @ n) < 3.0)
wall = inbox & (np.abs(fn @ n) < 0.3)
idx = np.nonzero(wall)[0]
if len(idx) == 0:
    print(f"{name}: no glyph wall in the box -> ABSENT (allowed)"); print("RESULT PASS (absent)"); sys.exit(0)
# connected components of wall triangles (shared edges)
sub = set(idx.tolist()); adj = m.face_adjacency
pairs = [(a, b) for a, b in adj if a in sub and b in sub]
import collections
g = collections.defaultdict(list)
for a, b in pairs: g[a].append(b); g[b].append(a)
seen, comps = set(), []
for f in idx:
    if f in seen: continue
    st, cp = [f], []
    seen.add(f)
    while st:
        x = st.pop(); cp.append(x)
        for y in g[x]:
            if y not in seen: seen.add(y); st.append(y)
    comps.append(cp)
glyph, bad = 0, []
for cp in comps:
    vs = m.vertices[m.faces[cp].ravel()]
    ext = (vs @ n).max() - (vs @ n).min()
    if ext > 1.0: continue          # a part wall, not text
    if (vs @ n).max() - (c @ n) < -1.2: continue   # lane 37: deeper than the text (an inner feature under the face), not a glyph
    glyph += 1
    if abs(ext - DEPTH) > TOL:
        p = vs.mean(0); bad.append((round(ext, 2), np.round(p, 1).tolist()))
print(f"{name}: {glyph} glyph wall groups in the box, {len(bad)} not at the full depth {DEPTH}+-{TOL}")
for b in bad[:12]: print("  partial wall depth", b[0], "at", b[1])
if glyph <= 3: print("RESULT PASS (absent: <= 3 wall groups)"); sys.exit(0)
# clean face: rays along -n on a 0.25 grid over the box + MARGIN; heights relative to a quadratic fitted to the face level (iterated,
# floor hits dropped); every hit must be the face (+-0.12) or, inside the box, a glyph floor (-DEPTH +-0.12)
us = np.arange(-w / 2 - MARGIN, w / 2 + MARGIN + 1e-6, 0.25); vs_ = np.arange(-h / 2 - MARGIN, h / 2 + MARGIN + 1e-6, 0.25)
UU, VV = np.meshgrid(us, vs_); UU = UU.ravel(); VV = VV.ravel()
org = c + np.outer(UU, u) + np.outer(VV, v) + n * 5.0
loc_, ri, _ = m.ray.intersects_location(org, np.tile(-n, (len(org), 1)), multiple_hits=False)
H = np.full(len(org), np.nan); H[ri] = (loc_ - c) @ n
ok = ~np.isnan(H); A = np.c_[np.ones(len(UU)), UU, VV, UU * UU, UU * VV, VV * VV]
sel = ok.copy()
for it in range(4):
    co, *_ = np.linalg.lstsq(A[sel], H[sel], rcond=None); r = H - A @ co
    sel = ok & (r > -DEPTH / 2)
r = H - A @ co
inb = (np.abs(UU) <= w / 2) & (np.abs(VV) <= h / 2)
face = ok & (np.abs(r) < 0.12); floor = ok & inb & (np.abs(r + DEPTH) < 0.12)
off = ~(face | floor)
# a ray grazing a glyph wall reads between face and floor: allowed next to a floor ray (grid neighbour), inside the box only
fl = floor.reshape(len(vs_), len(us)); nb = np.zeros_like(fl)
for di in (-1, 0, 1):
    for dj in (-1, 0, 1): nb |= np.roll(np.roll(fl, di, 0), dj, 1)
graze = ok & inb & nb.ravel() & (r < 0.05) & (r > -DEPTH - 0.12)
off = off & ~graze
print(f"  clean-face rays: {len(org)}, face {face.sum()}, glyph floor {floor.sum()}, OFF {off.sum()} (miss {(~ok).sum()})")
if off.any():
    k = np.nonzero(off)[0][:6]
    for i in k: print("   off at u %.1f v %.1f residual %s" % (UU[i], VV[i], 'miss' if np.isnan(r[i]) else '%.2f' % r[i]))
fail = bool(bad) or off.sum() > 0
print("RESULT", "FAIL (PARTIAL / not on one clean face)" if fail else "PASS (whole, one clean face)"); sys.exit(1 if fail else 0)
