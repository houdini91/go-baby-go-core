# review_print_merge (l51): is each NON-deliberate overlap of interfere_l51 a real clash or a missing expected-overlap rule?
# Per pair: intersection volume (manifold3d), its thin dimension and the MAX PENETRATION DEPTH = over the vertices of A^B, the larger
# of (distance to A's surface, distance to B's surface): a press fit / grip / coincident film reads <= ~0.3, a real clash reads deep.
# For the springs (modelled as plain tubes OD 5.54 / ID 4.93) also the radial band of the overlap about the spring axis.
# Control: stl_l47 carrier x left_wing (the wing-ERROR export, 16221 mm3: a real clash) must read deep.
# usage: <core venv>/python interf_depth.py <stl dir> [control stl dir]
import sys, os, glob, numpy as np, trimesh, manifold3d as m3
sys.path.insert(0, os.path.expanduser('~/.claude/skills/gobabygo-onshape-cad/scripts/checks')); import sframe
def ld(d, n):
    m = trimesh.load(os.path.join(d, n), force='mesh'); m.apply_scale(1000.0) if m.extents.max() < 5 else None; return m
def mf(t): return m3.Manifold(m3.Mesh(vert_properties=np.asarray(t.vertices, np.float32), tri_verts=np.asarray(t.faces, np.uint32)))
def pair(d, a, b, tag=''):
    A, B = ld(d, a), ld(d, b); I = mf(A) ^ mf(B); v = I.volume()
    if v < 1e-4: print(f'{tag}{a[:34]} x {b[:30]}: vol 0'); return
    M = I.to_mesh(); V = np.asarray(M.vert_properties)[:, :3]; T = trimesh.Trimesh(V, np.asarray(M.tri_verts), process=False)
    dA = np.abs(trimesh.proximity.signed_distance(A, V)); dB = np.abs(trimesh.proximity.signed_distance(B, V))
    pen = np.maximum(dA, dB); obb = np.sort(T.bounding_box_oriented.primitive.extents)
    s = f'{tag}{a[:34]:34s} x {b[:30]:30s}: vol {v:6.3f} mm3, OBB {obb.round(2)}, max penetration {pen.max():.3f} (p90 {np.percentile(pen, 90):.3f}), S {sframe.toS(V.mean(0, keepdims=True))[0].round(1)}'
    if 'spring' in b.lower() or 'spring' in a.lower():
        S_ = B if 'spring' in b.lower() else A
        c = S_.bounding_box_oriented; ax = c.primitive.transform[:3, :3][:, np.argmax(c.primitive.extents)]; o = c.primitive.transform[:3, 3]
        r = np.linalg.norm(np.cross(V - o, ax), axis=1); h = (V - o) @ ax; L = c.primitive.extents.max()
        s += f'\n      spring overlap radial r {r.min():.2f}..{r.max():.2f} (tube 2.465..2.77), axial {h.min():.2f}..{h.max():.2f} of +-{L/2:.2f}'
    print(s, flush=True)
D = sys.argv[1]
SPB = glob.glob(os.path.join(D, '*spring*button 1*bought).stl'))[0]; SPB2 = glob.glob(os.path.join(D, '*spring*button 2*bought).stl'))[0]
SPL = glob.glob(os.path.join(D, '*spring*(bolt*bought).stl'))[0]
CAR = 'GBG-SP-AR-L-L-LO-r5c carrier.stl'
for a, b in [('GBG-SP-BT-r5c button.stl', SPB), ('GBG-SP-BT-r5c button.stl', SPB2), ('GBG-SP-BL-r5c bolt.stl', SPL), (CAR, SPL), (CAR, SPB),
             ('GBG-SP-HW-M3x20K static pin M3x20 DIN 7991 z 266 (reference, stock).stl', 'left_wing.stl'),
             ('GBG-SP-HW-M3x20K static pin M3x20 DIN 7991 z 266 (reference, stock).stl', CAR),
             ('GBG-SP-HW-M3x20K static pin M3x20 DIN 7991 z 266 (reference, stock).stl', 'GBG-SP-HW-M3N nut M3 z 266 (reference, stock).stl'),
             (CAR, 'left_wing.stl'), ('GBG-SP-DP-D1-T0-r5c depth piece.stl', 'GBG-SP-RG-r5c clip ring.stl'),
             (CAR, 'GBG-SP-HW-M3N nut M3 z 266 (reference, stock).stl')]:
    pair(D, os.path.basename(a), os.path.basename(b))
if len(sys.argv) > 2: pair(sys.argv[2], CAR, 'left_wing.stl', 'CONTROL stl_l47: ')
