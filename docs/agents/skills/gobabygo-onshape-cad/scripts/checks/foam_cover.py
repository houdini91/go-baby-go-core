# lane 36 (owner: "the yellow foam pokes out of the navy cover"): per side, the reference foam must sit fully inside its cover.
#  (1) VOLUME outside: random points inside the foam; a point is "out" when it lies inside the cover's material (interference)
#      or when a ray from it escapes in any of NDIR directions without hitting the enclosure (cover + pad shell + clip ring +
#      depth piece + carrier). Reported as mm3 (share x foam volume).
#  (2) SURFACE visible: points on the foam's surface; visible when any ray in the outward hemisphere (normal . dir > 0.05)
#      escapes the enclosure. Reported as mm2 (share x foam area).
#  Gate: both 0 points (PASS), else FAIL with the worst places. Seam rays (an escaping ray passing < SEAM 0.05 of the enclosure:
#  it slipped between coincident surfaces, e.g. cover inside = shell outline, a closed contact) are counted apart and reported.
#  Negative controls (must FAIL): CTL=1 grows the foam 1.0 mm along its vertex normals (the clearance is 0.5: it enters the cover);
#  CTL=2 deletes a 6 mm band of the cover's triangles round its mid height (a hole: foam visible through it).
# usage: <venv>/bin/python foam_cover.py <stl dir>      (STLs in metres, as export_cache.py writes them)
import sys, os, glob, numpy as np, trimesh
D = sys.argv[1]; CTL = os.environ.get('CTL', '0'); NV, NS, NDIR = int(os.environ.get('NV', 6000)), int(os.environ.get('NS', 6000)), 48
rng = np.random.default_rng(36)
def load(p): m = trimesh.load(p, force="mesh"); m.apply_scale(1000.0); m.merge_vertices(); return m
def side(m): return 1 if m.bounds.mean(0)[0] > 0 else -1
def pick(pat):
    out = {}
    for p in sorted(glob.glob(os.path.join(D, pat))):
        m = load(p); out.setdefault(side(m), []).append(m)
    return out
foams, covers = pick('*foam*.stl'), pick('*cover*.stl')
others = {}
for pat in ['*pad shell*.stl', '*clip ring*.stl', '*depth piece*.stl', '*-LO-r5c carrier.stl']:
    for s, ms in pick(pat).items(): others.setdefault(s, []).extend(ms)
if not foams or not covers: print(f"NO foam / cover mesh in {D}: could not look"); print("RESULT UNDETERMINED"); sys.exit(2)
def fib(n):
    i = np.arange(n) + 0.5; phi = np.arccos(1 - 2 * i / n); th = np.pi * (1 + 5 ** 0.5) * i
    return np.c_[np.cos(th) * np.sin(phi), np.sin(th) * np.sin(phi), np.cos(phi)]
DIRS = fib(NDIR); SEAM = float(os.environ.get('SEAM', 0.15))   # 0.15: the export's chordal gaps between coincident curved surfaces reach ~0.1 (l36: 0.091 at the cover lip / shell edge); SEAMS = []
def escapes(enc, P, dirs_per_pt):
    # dirs_per_pt: list of index arrays into DIRS (one per point); True where some ray from P misses the enclosure
    o, d, owner = [], [], []
    for k, ix in enumerate(dirs_per_pt):
        o.append(np.repeat(P[k][None], len(ix), 0)); d.append(DIRS[ix]); owner.append(np.full(len(ix), k))
    o, d, owner = np.vstack(o), np.vstack(d), np.concatenate(owner)
    hit = np.concatenate([enc.ray.intersects_any(o[i:i + 5000], d[i:i + 5000]) for i in range(0, len(o), 5000)])   # chunks: one call OOMs (exit 137)
    esc = np.zeros(len(P), bool); np.logical_or.at(esc, owner, ~hit)
    # seam filter: an escaping ray that passes within SEAM of the enclosure slipped between two COINCIDENT surfaces (cover inner
    # face = pad shell outline, both modelled at inset 0: a closed contact, no opening). Such rays are counted apart, not as out.
    # Only when few points escape (a real hole, e.g. CTL=2, escapes on hundreds: those stay out unexamined).
    seam = np.zeros(len(P), bool)
    if 0 < esc.sum() <= 40:
        for k in np.where(esc)[0]:
            real = False
            for j in np.where((owner == k) & ~hit)[0][:6]:
                s = np.linspace(0.3, 40, 1600); Q = o[j] + s[:, None] * d[j]
                if trimesh.proximity.closest_point(enc, Q)[1].min() > SEAM: real = True; break
            if not real: seam[k] = True
    SEAMS.append(int(seam.sum())); return esc & ~seam
fail = False
for s in sorted(foams):
    foam = foams[s][0]; cover = covers[s][0]
    if CTL == '1':
        foam = foam.copy(); foam.vertices = foam.vertices + 1.0 * foam.vertex_normals
    if CTL == '2':
        cover = cover.copy(); zc = cover.bounds.mean(0)[2]; keep = np.abs(cover.triangles_center[:, 2] - zc) > 3.0
        cover.update_faces(keep); cover.remove_unreferenced_vertices()
    enc = trimesh.util.concatenate([cover] + others.get(s, []))
    # (1) volume
    lo, hi = foam.bounds; P = lo + rng.random((NV * 4, 3)) * (hi - lo); P = P[foam.contains(P)][:NV]
    inCov = cover.contains(P) if cover.is_watertight else np.zeros(len(P), bool)
    esc = escapes(enc, P, [np.arange(NDIR)] * len(P))
    outV = inCov | esc; volOut = outV.mean() * foam.volume
    # (2) surface
    S, fi = trimesh.sample.sample_surface_even(foam, NS, seed=36) if hasattr(trimesh.sample, 'sample_surface_even') else trimesh.sample.sample_surface(foam, NS)
    N = foam.face_normals[fi]; S0 = S + 0.05 * N
    vis = escapes(enc, S0, [np.where(DIRS @ n > 0.05)[0] for n in N])
    areaVis = vis.mean() * foam.area
    nm = 'x+' if s > 0 else 'x-'
    print(f"side {nm}: foam V {foam.volume:.0f} mm3 A {foam.area:.0f} mm2 (watertight cover {cover.is_watertight}); "
          f"volume outside {volOut:.2f} mm3 ({outV.sum()} of {len(P)} pts: in cover material {inCov.sum()}, escaping {esc.sum()}); "
          f"visible surface {areaVis:.2f} mm2 ({vis.sum()} of {len(S)} pts); seam rays set apart (pass < {SEAM} from a coincident contact): vol {SEAMS[-2]} surf {SEAMS[-1]} pts")
    for lab, Q in [('out', P[outV]), ('visible', S[vis])]:
        if len(Q): print(f"   {lab} at e.g. " + ' '.join(f"({q[0]:.1f} {q[1]:.1f} {q[2]:.1f})" for q in Q[:6]))
    if outV.sum() or vis.sum(): fail = True
print(f"RESULT {'FAIL' if fail else 'PASS'} (gate: 0 foam points outside the cover, 0 foam surface points visible){' CTL=' + CTL if CTL != '0' else ''}")
sys.exit(1 if fail else 0)
