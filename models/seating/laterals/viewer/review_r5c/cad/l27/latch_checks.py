# lane 27: mesh checks of the Concept A latch on an export (left side, S frame). usage: <py> l27/latch_checks.py <stl dir> [old stl dir for D3b]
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
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'l9')); import sframe
D = sys.argv[1]; OLD = sys.argv[2] if len(sys.argv) > 2 else None; CTL = os.environ.get('CTL') == '1'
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
                ('sb', 'GBG-SP-SP-r5c spring MW OD 6 x 0.35 x 45 (bolt'), ('sc', 'GBG-SP-SP-r5c spring MW OD 6 x 0.35 x 45 (button')]:
    n, m = left(stem); names[k] = (n, m)
W = {k: S(v[1]) for k, v in names.items()}
wing = S(raw('left_wing.stl'))
if CTL: W['btn'] = mv(W['btn'], dz=0.6)
print('parts:', {k: v[0] for k, v in names.items()}, ' CTL' if CTL else '')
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
# 4 assembly sweep: button from +25 down to 0, bolt held at the stop; split the button overlap into the snap-arm zone (t' < -27) and the rest
bS = W['btn']; boltStop = mv(W['bolt'], dd=-STROKE)
arm_zone = m3.Manifold.cube([60, 4.2, 4.0]).translate([-20, -25.0, 227.5]) + m3.Manifold.cube([60, 4.2, 4.0]).translate([-20, -25.0, 256.5])   # the z-end snap arms + hooks (they flex: expected wall contact)
print('4 assembly sweep (button from +25 to latched, bolt held at its stop): u: rest x car / snap-arm zone x car / btn x bolt(stop)')
worst = 0
for u in [25, 20, 15, 12, 10, 8, 6, 5, 4, 3, 2, 1.5, 1.0, 0.5, 0.25, 0.0]:
    I = man(mv(bS, dd=u)) ^ man(W['car']); a = (I ^ arm_zone).volume(); r = I.volume() - a; bb = vol(mv(bS, dd=u), boltStop)
    worst = max(worst, r); print(f'   u {u:5.2f}: {r:.3f} / {a:.3f} / {bb:.3f}')
print(f'   => webs / tip bar past the ribs, the foot and the plug: worst overlap outside the snap arms {worst:.3f} mm3 ({"PASS" if worst < 0.01 else "FAIL"})')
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
lab, nl = ndimage.label(depth_open); comp = []
for k in range(1, nl + 1):
    ii, jj = np.where(lab == k); et = (ii.max() - ii.min() + 1) * 0.25; ez = (jj.max() - jj.min() + 1) * 0.1
    comp.append((min(et, ez), et, ez, ts[ii].min(), ts[ii].max(), zs[jj].min(), zs[jj].max()))
comp.sort(reverse=True)
print("5 pressed (button + bolt at the stop): open regions > 5 deep in the facet / plug face (narrow side, t' extent x z extent, where):")
for r in comp[:8]: print("   narrow %.2f  (t' %.2f x z %.2f) at t' %.1f..%.1f z %.1f..%.1f" % r)
print("   target: narrow side < 5 everywhere except the cap hole itself (button down: a 14 x 27 hole, > 12 = no finger trap)")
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
    v = wing.vertices; sel = v[:, 0] < 2.0
    dd = np.abs(pq.signed_distance(v[sel][::3]))
    print(f"   D3b: new left wing child-side vertices (d' < 2) vs the old export: max deviation {dd.max():.4f} mm over {sel.sum()//3} vertices (target 0)")
# 7 kit-off pocket (wing): rays along +d' from the socket inside, over the pocket opening
Rw = RayMeshIntersector(wing)
ts7 = np.arange(-4.0, 10.0, 0.25); zs7 = np.arange(228.0, 260.0, 0.25); T7, Z7 = np.meshgrid(ts7, zs7, indexing='ij')
O7 = np.c_[np.full(T7.size, 11.0), T7.ravel(), Z7.ravel()]
loc7, ri7, _ = Rw.intersects_location(O7, np.tile([1.0, 0, 0], (len(O7), 1)), multiple_hits=False)
h7 = np.full(len(O7), np.nan); h7[ri7] = loc7[:, 0]; deep = ((h7 > 21.0) & (h7 < 40.0)).reshape(T7.shape)
if deep.any():
    ii, jj = np.where(deep); print(f"7 kit-off: bolt pocket depth from the wall {np.nanmax(h7) - 19.85:.2f} (< 10 = no finger trap), opening t' {ts7[ii].min():.2f}..{ts7[ii].max():.2f} x z {zs7[jj].min():.2f}..{zs7[jj].max():.2f}")
# 8 print audit: downward facets (normal z < -0.707) above the bed (z > min + 0.3) for parts printed z-up; the tell printed flat (its
#   d' face on the bed: normal -d' -> rotate)
def over(m, up):
    n = m.face_normals @ up; c = m.triangles_center @ up; a = m.area_faces; bed = c.min() + 0.3
    sel = (n < -0.7072) & (c > bed); return a[sel].sum(), (c[sel].max() - c.min()) if sel.any() else 0
for k, up in [('btn', np.array([0, 0, 1.0])), ('bolt', np.array([0, 0, 1.0])), ('tell', np.array([-1.0, 0, 0]))]:
    a, hmax = over(W[k], up); print(f"8 print {k} ({'z up' if up[2] else 'd face down'}): overhang > 45 deg above the bed {a:.1f} mm2" + (f" (highest {hmax:.1f} above the bed)" if a else ""))
