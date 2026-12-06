# lane 29 copy of l28/latch_checks.py: the print audit rotates for ANY 'up' (lane 28 only rotated a horizontal up: a z-down print was
#   silently audited z-up); the button is audited z-HIGH face DOWN (lane 29 print orientation, the jog keeps the z-high hook flush).
# lane 28: lane 27's latch mesh checks, updated for the CAPTURED foot (lead decisions 1 + 6). usage: <py> l28/latch_checks.py <stl dir> [old dir]
#  CHANGED vs l27: 3b capture + tell (bolt retracted by u -> the jaw takes the button down; orange tell seen from outside), 4 the
#  PRE-ASSEMBLED pair drops in (+ 4b: the foot slides into the button pocket along z), 5 pressed openings by the INSCRIBED-CIRCLE
#  diameter per region (a finger probe, not the bounding box), 8 bridge-aware print audit. Negative controls (env):
#    CTL=1  button +0.6 z (4 must FAIL);  CTL5=1  a 6 x 6 notch cut in a rib (5 must report a >= 5 opening in the slot zone);
#    CTL8=1 a 14 x 14 x 1 shelf hung on the button 10 above the bed (8 must report an unsupported overhang / bridge > 11);
#    CTLT=1 the jaw removed from the button (3b must report the button NOT following the bolt).
#  1 |x| max of every kit part (<= 165) and of the wing
#  2 static overlaps button / bolt / tell / springs vs carrier and each other (latched)
#  3 PRESS sweep: button + bolt together 0 -> STROKE along -d' (G 0: the tips drive the foot): overlap with the carrier per step,
#    snap hooks vs their recesses (hook clears the recess floor at the stop); the bolt clears the socket wall at REL (vs the wing)
#  4 ASSEMBLY sweep: the button from 25 mm out down to latched along -d' WITH the bolt held at its stop (worst case): webs past the
#    ribs and the tip bar past the foot; the snap hooks are EXPECTED to touch the well's front wall (they flex): reported apart
#  5 pressed openings in the facet / plug face (button at the stop): open-slot widths along z at each t' (target < 5 outside the
#    cap outline; the cap opening itself is reported)
#  6 well floor skin: child-side face to the well floor / boss (>= 1.2) and D3b (wing child-side face vs the old export, if given)
#  7 kit-off pocket in the wing: depth along d', opening t' x z (lane 22 rule: depth < 10 or opening > 12)
#  8 print audit: downward-facing area steeper than 45 deg above the bed for button / bolt (z up) and the tell (flat)
#  NEGATIVE CONTROL (flag CTL=1): the button is shifted +0.6 in z -> the webs must hit the ribs in 4 (instrument sees overlaps)
import sys, os, glob, numpy as np, trimesh, manifold3d as m3
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); import sframe
ONLY8 = os.environ.get('ONLY8') == '1'
D = sys.argv[1]; OLD = sys.argv[2] if len(sys.argv) > 2 else None; E = os.environ.get; CTL, CTL5, CTL8, CTLT = (E(k) == '1' for k in ('CTL', 'CTL5', 'CTL8', 'CTLT'))
STROKE, REL = 8.9, 8.3
def raw(n, d=D):
    m = trimesh.load(os.path.join(d, n), force='mesh'); m.apply_scale(1000.); return m
def S(m): return trimesh.Trimesh(sframe.toS(m.vertices), m.faces, process=False)
def left(stem, d=D):
    c = [f for f in glob.glob(os.path.join(d, stem + '*.stl'))]
    for f in c:
        m = raw(os.path.basename(f), d)
        if m.bounds.mean(0)[0] > 0: return os.path.basename(f), m
    raise SystemExit(f'no left {stem} in {d}')
def man(t): return m3.Manifold(m3.Mesh(np.asarray(t.vertices, np.float32), np.asarray(t.faces, np.uint32)))
def vol(a, b): return (man(a) ^ man(b)).volume()
def mv(t, dd=0, dt=0, dz=0): u = t.copy(); u.vertices = u.vertices + np.array([dd, dt, dz]); return u
names = {}
for k, stem in [('car', 'GBG-SP-AR-L-L-LO-r5c carrier'), ('btn', 'GBG-SP-BT-r5c button'), ('bolt', 'GBG-SP-BL-r5c bolt'), ('tell', 'GBG-SP-TS-r5c tell strip'),
                ('sb', 'GBG-SP-SP-r5c spring*(bolt'), ('sc', 'GBG-SP-SP-r5c spring*(button')]:   # l62: any spring name (Lee -> AliExpress 304SS); glob wildcard
    n, m = left(stem); names[k] = (n, m)
W = {k: S(v[1]) for k, v in names.items()}
wing = S(raw('left_wing.stl'))
if CTL: W['btn'] = mv(W['btn'], dz=0.6)
if CTL5:
    mm = (man(W['car']) - m3.Manifold.cube([30.0, 6.0, 6.0]).translate([-5.0, -12.0, 236.0])).to_mesh(); W['car'] = trimesh.Trimesh(mm.vert_properties[:, :3], mm.tri_verts, process=False)
if CTLT:   # remove the jaw (d' < JAW top 14.45 in the tip block t' -4.6..-2.3)
    mm = (man(W['btn']) - m3.Manifold.cube([3.6, 2.25, 40.0]).translate([11.0, -4.55, 224.0])).to_mesh(); W['btn'] = trimesh.Trimesh(mm.vert_properties[:, :3], mm.tri_verts, process=False)
print('parts:', {k: v[0] for k, v in names.items()}, 'CONTROLS:', [k for k, v in (('CTL', CTL), ('CTL5', CTL5), ('CTL8', CTL8), ('CTLT', CTLT)) if v])
print('1 |x| max (world): ' + ', '.join(f"{k} {np.abs(v[1].bounds[:, 0]).max():.2f}" for k, v in names.items()) + f"; left wing {np.abs(raw('left_wing.stl').bounds[:, 0]).max():.2f}  (target kit <= 165)")
ks = ['car', 'btn', 'bolt', 'tell', 'sb', 'sc']
print('2 static overlaps (mm3, latched):', ', '.join(f'{a}x{b} {vol(W[a], W[b]):.3f}' for i, a in enumerate(ks) for b in ks[i + 1:]), f"; bolt x wing {vol(W['bolt'], wing):.3f}; carrier x wing {vol(W['car'], wing):.3f}")
# 3 press sweep (button + bolt move together)
rows = []
for u in np.linspace(0, STROKE, 10):
    b = mv(W['btn'], dd=-u); o = mv(W['bolt'], dd=-u)
    rows.append((u, vol(b, W['car']), vol(o, W['car']), vol(b, o), vol(o, wing), vol(b, W['tell'])))
print('3 press sweep u: btn x car / bolt x car / btn x bolt / bolt x wing / btn x tell (mm3)')
for r in rows: print('   u %.2f: %.3f / %.3f / %.3f / %.3f / %.3f' % r)
bolt_rel = mv(W['bolt'], dd=-REL)
print(f"   bolt at REL {REL}: top d' {bolt_rel.bounds[1,0]:.2f} vs socket wall ~19.85 -> x wing {vol(bolt_rel, wing):.3f}; bolt at the stop over-travel 0.0: button skirt on the floor")
# 3b CAPTURE + TELL: the bolt retracted by u (a stuck / not-sprung bolt, or mid-insertion). The button must follow it down: find the
#    smallest button drop v that removes the button x bolt overlap (the jaw pushes it); then count rays from outside that see the
#    orange tell first (a 60-deg cone of view directions around the facet normal, from 40 mm out), per u.
from trimesh.ray.ray_triangle import RayMeshIntersector
FOLLOW = {}
def follow(u):
    """SEQUENTIAL (the jaw blocks the foot on the way): the bolt steps down 0.25 at a time from 0 to u; at each step the button drops
    the least (>= its previous drop) that clears the bolt. A pose-only test lets the foot jump through the jaw (scr28d: u 8.3 -> v 0)."""
    v = 0.0
    for uu in np.append(np.arange(0.25, u, 0.25), u) if u > 0 else []:
        while vol(mv(W['btn'], dd=-v), mv(W['bolt'], dd=-uu)) >= 1e-3:
            v += 0.05
            if v > uu + 1.0: return None
        FOLLOW[round(uu, 2)] = v
    return v
def tell_rays(v, u):
    sc = trimesh.util.concatenate([W['car'], mv(W['btn'], dd=-v), mv(W['bolt'], dd=-u), W['tell']]); nt = len(W['car'].faces) + len(W['btn'].faces) + len(W['bolt'].faces)
    Rt = RayMeshIntersector(sc); hits = 0; tot = 0
    for ang in np.radians([-25, 0, 25]):
        for azz in np.radians([-20, 0, 20]):
            dirv = -np.array([np.cos(ang) * np.cos(azz), np.sin(azz), np.sin(ang)]); dirv /= np.linalg.norm(dirv)
            ts_ = np.arange(-29.0, -15.0, 0.7); zs_ = np.arange(229.0, 259.0, 0.7); TT, ZZ = np.meshgrid(ts_, zs_, indexing='ij')
            O_ = np.c_[np.full(TT.size, 19.6), TT.ravel(), ZZ.ravel()] - 40.0 * dirv
            lc, ri_, tri = Rt.intersects_location(O_, np.tile(dirv, (len(O_), 1)), multiple_hits=False)
            sel = tri >= nt; hits += int(sel.sum()); tot += len(O_)
            if DBG_T and sel.any(): DBG_T.extend([tuple(np.round(x, 1)) for x in lc[sel][:3]])
    return hits
DBG_T = []
print("3b capture / tell: bolt retracted u -> button follow-down v (jaw) / tell rays seen (of 3 x 3 x 20 x 43 per pose)")
cap_ok = True; seen0 = None
for u in (0.0, 0.5, 1.0, 1.5, 2.0, 3.0, REL):
    v = follow(u)
    if u == 0.0: DBG_T.append('hits at u 0 (S d t z):')
    h = tell_rays(v if v is not None else 0.0, u) if v is not None else -1
    if u == 0.0: seen0 = h; print('   ', DBG_T[:13]); DBG_T.clear()
    if v is None or (u >= 0.5 and v < u - 0.3): cap_ok = False
    print(f"   u {u:4.2f}: v {('NONE' if v is None else f'{v:.2f}')}  tell rays {h}")
print(f"   => button follows the bolt (v >= u - 0.3 from u 0.5): {'PASS' if cap_ok else 'FAIL'}; tell hidden when latched (u 0): {'PASS' if seen0 == 0 else 'FAIL'} ({seen0} rays)")
# 4 assembly: the PRE-ASSEMBLED pair (button + bolt, foot in the pocket, bolt held up on the tip bar) drops in from +25 to latched;
#   4b the pre-assembly itself: the bolt slides along z into the button pocket (z from +32 to 0 with the button fixed)
bS = W['btn']; bo = W['bolt']
# lane 38: the zone follows the lane-37 stadium arms (SNAP_T [-22.5,-19.5] / [-21,-18] at the stadium ends z ~232 / ~256; the old
# box t' -25..-20.8, z 227.5-231.5 / 256.5-260.5 missed them: fs37d 'rest' 0.74 mm3 at u 8 = the hooks, l38/dropin_locate.log) and
# moves WITH the button (d' = the arm + hook, 9.0..17.2 in the button frame), so a cap / skirt clash at the stadium ends still counts
ARMZ = [(-23.0, -17.5, 229.0, 233.6), (-23.0, -17.5, 254.4, 259.0)]
def arm_zone_at(u):
    z = None
    for t0, t1, z0, z1 in ARMZ:
        c = m3.Manifold.cube([8.2, t1 - t0, z1 - z0]).translate([9.0 + u, t0, z0]); z = c if z is None else z + c
    return z
print('4 assembly sweep (button + bolt as a pair from +25 to latched): u: rest x car / snap-arm zone x car / bolt x car')
worst = 0
for u in [25, 20, 15, 12, 10, 8, 6, 5, 4, 3, 2, 1.5, 1.0, 0.5, 0.25, 0.0]:
    I = man(mv(bS, dd=u)) ^ man(W['car']); a = (I ^ arm_zone_at(u)).volume(); r = I.volume() - a; bb = vol(mv(bo, dd=u), W['car'])
    worst = max(worst, r, bb); print(f'   u {u:5.2f}: {r:.3f} / {a:.3f} / {bb:.3f}')
print(f'   => the pair past the ribs, the channel and the plug: worst overlap outside the snap arms {worst:.3f} mm3 ({"PASS" if worst < 0.01 else "FAIL"})')
w4b = max(vol(bS, mv(bo, dz=z)) for z in (32, 28, 24, 20, 16, 12, 8, 4, 2, 1, 0.5, 0))
print(f"4b pre-assembly: the bolt slides along z into the button's foot pocket: worst btn x bolt {w4b:.3f} mm3 ({'PASS' if w4b < 0.01 else 'FAIL'}); "
      f"held in z in the carrier by the channel (z clearance {0.15} vs pocket length 27)")
# 5 pressed openings: rays -d' from d' 25 over the facet grid; open = no hit before d' 14 (> 5 deep)
pressed = trimesh.util.concatenate([W['car'], mv(W['btn'], dd=-STROKE), mv(W['bolt'], dd=-STROKE), W['tell']])
from trimesh.ray.ray_triangle import RayMeshIntersector
R = RayMeshIntersector(pressed)
ts = np.arange(-31.0, -4.0, 0.25); zs = np.arange(226.0, 262.0, 0.1)
T, Z = np.meshgrid(ts, zs, indexing='ij'); O = np.c_[np.full(T.size, 30.0), T.ravel(), Z.ravel()]
loc, ri, _ = R.intersects_location(O, np.tile([-1.0, 0, 0], (len(O), 1)), multiple_hits=False)
top = np.full(len(O), -99.0); top[ri] = loc[:, 0]
depth_open = (top < 14.0).reshape(T.shape)
from scipy import ndimage
# lane 28: a finger probe: the INSCRIBED-circle diameter of the open (> 5 deep) region at each point (exact Euclidean distance
#   transform on the 0.25 (t') x 0.1 (z) grid); the slot zone = t' > the cap outline + 1 (BTN_T[1] -15 + 1): its max must be < 5
dist = ndimage.distance_transform_edt(depth_open, sampling=(0.25, 0.1)) * 2.0
lab, nl = ndimage.label(depth_open)
print("5 pressed (button + bolt at the stop): open regions > 5 deep: per region the max inscribed diameter, and in the slot zone (t' > -11.25, lane 29)")
SZ = -11.25   # lane 29: the pressed cap hole now runs to the well's rear wall t' -11.75 (cap plate): the slot zone starts 0.5 behind it
slot_zone = (T >= SZ); smax = float(dist[slot_zone].max()) if depth_open[slot_zone].any() else 0.0
dep = (19.5 - top).reshape(T.shape)
# zones: SEATED-exposed = in front of the mouth (t' < T_FRONT -14.27 + 0.3); the rest of the plug face is against the socket wall when
# seated and only reachable kit-off (lane 22 kit-off rule there: depth < 10 or opening > 12)
seat_zone = (T >= SZ) & (T < -14.27 + 0.3); koff = (T >= max(SZ, -14.27 + 0.3))   # lane 29: seat zone now empty (all of it is the cap hole)
for zn, zm in (('seated-exposed (slots at the mouth)', seat_zone), ('kit-off only (plug face)', koff)):
    if depth_open[zm].any():
        dz = np.where(zm, dist, 0); i2, j2 = np.unravel_index(np.argmax(dz), dz.shape)
        print(f"   {zn}: max inscribed {dz.max():.2f} at t' {ts[i2]:.2f} z {zs[j2]:.2f}, depth there {dep[i2, j2]:.2f}; max depth in the zone {np.where(zm & depth_open, dep, 0).max():.2f}")
for k in range(1, nl + 1):
    msk = lab == k; ii, jj = np.where(msk)
    print("   region %d: t' %.1f..%.1f z %.1f..%.1f  max inscribed %.2f  (in the slot zone %.2f)" % (k, ts[ii].min(), ts[ii].max(), zs[jj].min(), zs[jj].max(), dist[msk].max(), dist[msk & slot_zone].max() if (msk & slot_zone).any() else 0.0))
ii, jj = np.unravel_index(np.argmax(np.where(slot_zone, dist, 0)), dist.shape)
print(f"   => slots when pressed: max inscribed diameter in the slot zone {smax:.2f} at t' {ts[ii]:.2f} z {zs[jj]:.2f} (target < 5): {'PASS' if smax < 5 else 'FAIL'}"
      "; the cap hole itself (t' < -14) is the 14 x 27 hole, > 12 = no finger trap")
# 6 floor skin under the well: rays +d' from below the carrier, under the cap outline: distance child face -> first inner face
car = W['car']; Rc = RayMeshIntersector(car)
ts6 = np.arange(-29.0, -21.0, 0.25); zs6 = np.arange(231.0, 257.0, 0.5); T6, Z6 = np.meshgrid(ts6, zs6, indexing='ij')
O6 = np.c_[np.full(T6.size, -40.0), T6.ravel(), Z6.ravel()]
loc6, ri6, _ = Rc.intersects_location(O6, np.tile([1.0, 0, 0], (len(O6), 1)), multiple_hits=True)
skin = []
for k in np.unique(ri6):
    d = np.sort(loc6[ri6 == k][:, 0])
    if len(d) >= 2 and d[-1] > 0: skin.append(d[1] - d[0])     # only the first wall (child face -> first cavity)
skin = np.array(skin); print(f"6 well floor skin (child face -> first inner face, under the skirt): min {skin.min():.2f} (target >= 1.2), n {len(skin)}")
if OLD:
    wo = S(raw('left_wing.stl', OLD)); pq = trimesh.proximity.ProximityQuery(wo)
    # 2026-11-30 (l52d E): the CHILD FACE only (FS keepPt 'inner': d' < -2, t' -16..60, z 180..360, and the vertex normal facing -d').
    # The old 'd' < 2' set took in the socket mouth / lip (t' -15..-13, l51: 0.676 'deviation' there = an intended change, not D3b).
    # Control: D3B_CTL=1 shifts the old wing +0.10 in d' -> the max must read ~0.10.
    if os.environ.get('D3B_CTL') == '1': wo = trimesh.Trimesh(wo.vertices + [0.10, 0, 0], wo.faces, process=False); pq = trimesh.proximity.ProximityQuery(wo)
    v = wing.vertices; vn = wing.vertex_normals
    sel = (v[:, 0] < -2.0) & (v[:, 1] >= -16.0) & (v[:, 1] <= 60.0) & (v[:, 2] >= 180.0) & (v[:, 2] <= 360.0) & (vn[:, 0] < -0.7)
    if sel.sum() == 0: print("   D3b: COULD NOT LOOK (0 child-face vertices)")
    else:
        dd = np.abs(pq.signed_distance(v[sel]))
        print(f"   D3b: new left wing CHILD FACE vertices (d' < -2, normal -d', t' -16..60, z 180..360) vs the old export: max deviation {dd.max():.4f} mm over {sel.sum()} vertices (target 0){' [D3B_CTL +0.10]' if os.environ.get('D3B_CTL') == '1' else ''}")
# 7 kit-off pocket (wing): rays along +d' from the socket inside, over the pocket opening
Rw = RayMeshIntersector(wing)
ts7 = np.arange(-4.0, 10.0, 0.25); zs7 = np.arange(228.0, 260.0, 0.25); T7, Z7 = np.meshgrid(ts7, zs7, indexing='ij')
O7 = np.c_[np.full(T7.size, 11.0), T7.ravel(), Z7.ravel()]
loc7, ri7, _ = Rw.intersects_location(O7, np.tile([1.0, 0, 0], (len(O7), 1)), multiple_hits=False)
h7 = np.full(len(O7), np.nan); h7[ri7] = loc7[:, 0]; deep = ((h7 > 21.0) & (h7 < 40.0)).reshape(T7.shape)
if deep.any():
    ii, jj = np.where(deep); print(f"7 kit-off: bolt pocket depth from the wall {np.nanmax(h7) - 19.85:.2f} (< 10 = no finger trap), opening t' {ts7[ii].min():.2f}..{ts7[ii].max():.2f} x z {zs7[jj].min():.2f}..{zs7[jj].max():.2f}")
# 8 print audit, BRIDGE-AWARE (lane 28): down-facing facets (normal . up < -0.707) above the bed: sloped ones (normal . up > -0.985,
#   i.e. 45 .. 80 deg) are OVERHANGS (reported); near-horizontal ones are grouped into connected patches per height; a patch is a
#   BRIDGE if its narrow span (min extent of its 2D footprint over 36 directions) <= 11 and the part has material under both ends
#   of that span (rays down from 0.4 beyond each end hit the part or the bed); else an UNSUPPORTED overhang.
def audit(m, up, nm):
    m = m.copy()
    rot = not np.allclose(up, [0, 0, 1.0])
    if rot: R_ = trimesh.geometry.align_vectors(up, [0, 0, 1.0]) if not np.allclose(up, [0, 0, -1.0]) else trimesh.transformations.rotation_matrix(np.pi, [1, 0, 0]); m.apply_transform(R_)
    n = m.face_normals[:, 2]; c = m.triangles_center; bed = m.bounds[0, 2]; a_ = m.area_faces
    hi = c[:, 2] > bed + 0.3
    slope = (n < -0.7072) & (n > -0.985) & hi; flat = (n <= -0.985) & hi
    ov = a_[slope].sum()
    adj = m.face_adjacency; fl = np.where(flat)[0]; idx = {f: i for i, f in enumerate(fl)}
    import networkx as nx
    G = nx.Graph(); G.add_nodes_from(range(len(fl)))
    for f1, f2 in adj:
        if f1 in idx and f2 in idx and abs(c[f1, 2] - c[f2, 2]) < 0.3: G.add_edge(idx[f1], idx[f2])
    Rm = RayMeshIntersector(m); bridges = []; bad = []
    for comp in nx.connected_components(G):
        fs = fl[list(comp)]; A = a_[fs].sum()
        if A < 0.5: continue
        P = m.triangles[fs].reshape(-1, 3); h = P[:, 2].mean() - bed; ctr0 = P[:, :2].mean(0)
        # a bridge in ANY direction: span <= 11 along it and material under both ends (a down ray from 0.4 beyond each end hits the part)
        best = None; okb = None
        for th in np.radians(np.arange(0, 180, 5)):
            d2 = np.array([np.cos(th), np.sin(th)]); pr = P[:, :2] @ d2; span = pr.max() - pr.min()
            if best is None or span < best[0]: best = (span, th)
            if span > 11.0: continue
            ctr = ctr0 - (ctr0 @ d2) * d2; sup = 0
            for e2 in (ctr + (pr.min() - 0.4) * d2, ctr + (pr.max() + 0.4) * d2):
                o_ = np.array([[e2[0], e2[1], P[:, 2].mean() + 0.05]]); lc, ri_, _ = Rm.intersects_location(o_, np.array([[0, 0, -1.0]]))
                sup += int(len(lc) > 0)
            if sup == 2 and (okb is None or span < okb): okb = span
        span = okb if okb is not None else best[0]; sup = 2 if okb is not None else 0
        cS = (np.linalg.inv(R_)[:3, :3] @ P.mean(0)) if rot else P.mean(0)   # S frame (the W meshes are in S)
        (bridges if okb is not None else bad).append((float(round(A, 1)), float(round(span, 1)), float(round(h, 1)), sup, tuple(float(x) for x in np.round(cS, 1))))
    print(f"8 print {nm}: sloped overhang 45-80 deg {ov:.1f} mm2; flat down-faces: {len(bridges)} bridges <= 11 supported both ends "
          f"(largest span {max([b[1] for b in bridges], default=0):.1f}); UNSUPPORTED / > 11: {len(bad)} {sorted(bad, reverse=True)[:6]} -> {'PASS' if not bad else 'CHECK'}")
# 2026-11-30 (l52d E): the REAL print orientations (PRINT_GUIDE.md table; W meshes are in S = (d', t', z)): button front (-t') face
# down = +t' up (was z-high face down, BTN_ZUP's z up was not the guide's either); bolt z up; tell strip d' face on the bed; carrier
# upright as fitted (z up). BTN_UP='d,t,z' overrides the button only (e.g. '0,0,-1' = the old audit).
BTN_UP = np.array([float(a) for a in os.environ['BTN_UP'].split(',')]) if os.environ.get('BTN_UP') else np.array([0, 1.0, 0])
for k, up in [('btn', BTN_UP), ('bolt', np.array([0, 0, 1.0])), ('tell', np.array([-1.0, 0, 0])), ('car', np.array([0, 0, 1.0]))]:
    m_ = W[k]
    if CTL8 and k == 'btn':
        b0 = m_.bounds; sh = trimesh.creation.box(extents=[14, 14, 1.0]); sh.apply_translation([b0[1, 0] + 7.0, b0[:, 1].mean(), b0[0, 2] + 10.5])
        m_ = trimesh.util.concatenate([m_, sh])
    audit(m_, up, k + ' up (S) ' + ','.join(f'{a:g}' for a in up) + (' +CTL8 shelf' if CTL8 and k == 'btn' else ''))
