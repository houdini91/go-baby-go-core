# l61: rigid drop-in sims on the l61 export (LEFT side). (a) KIT into the wing socket along +t' from 70 mm out to seated: carrier +
# trim ring + tell + carbon pins rigid, button + bolt PRESSED (-8.9 d') while dt > 0 (the user holds the button; at dt 0 latched).
# Intersection volume (mm3) of the moving set with the wing per step. (b) RING onto the carrier along -d' (face normal) from +6 mm:
# ring x carrier and ring x button (latched) per step; the snap hooks are expected to interfere during travel (they flex).
# CTL: (a) with the button + bolt NOT pressed must clash (the bolt hits the mouth) = the sim sees the latch.
import sys, glob, os, numpy as np, trimesh, manifold3d as m3
sys.path.insert(0, os.path.join(os.environ.get('GBG_SKILLS', os.path.expanduser('~/.claude/skills')), 'gobabygo-onshape-cad/scripts/checks')); import sframe
D = sys.argv[1]; CTL = os.environ.get('CTL') == '1'
def L(stem):
    for f in glob.glob(os.path.join(D, stem + '*.stl')):
        m = trimesh.load(f); m.apply_scale(1000.0)
        if m.bounds.mean(0)[0] > 0: return m
def man(m):
    m = m.copy(); m.merge_vertices(); trimesh.repair.fix_normals(m)
    return m3.Manifold(m3.Mesh(vert_properties=np.asarray(m.vertices, np.float32), tri_verts=np.asarray(m.faces, np.uint32)))
dv = sframe.QS(1.0, 0, 244) - sframe.QS(0, 0, 244); dv /= np.linalg.norm(dv); tv = sframe.QS(0, 1.0, 244) - sframe.QS(0, 0, 244); tv /= np.linalg.norm(tv)
W = man(L('left_wing'))
rig = [L('GBG-SP-AR-L-L-LO-r5c carrier'), L('GBG-SP-TR-r5c trim ring'), L('GBG-SP-TS-r5c tell')]
prs = [L('GBG-SP-BT-r5c button'), L('GBG-SP-BL-r5c bolt')]
def vol(ms, off): return sum((W ^ man(m.copy().apply_translation(off))).volume() for m in ms)
print('(a) kit drop-in along +t\' (button + bolt %s while out)' % ('NOT pressed (CTL)' if CTL else 'pressed 8.9'))
worst = 0
for dt in (70, 40, 20, 12, 8, 6, 4, 2, 1, 0.5, 0):
    P = (-8.9 * dv if (dt > 0 and not CTL) else 0 * dv)
    a = vol(rig, -dt * tv); b = vol(prs, -dt * tv + P); worst = max(worst, a + b)
    print(f'   dt {dt:5.1f}: rigid x wing {a:8.3f}  button+bolt x wing {b:8.3f}')
print(f'   => worst {worst:.3f} mm3')
if not CTL:
    car, btn, ring = man(rig[0]), man(prs[0]), rig[1]
    print('(b) ring onto the carrier along -d\' (face normal)')
    for s in (6, 4, 3, 2, 1.5, 1, 0.5, 0):
        r = man(ring.copy().apply_translation(s * dv)); print(f'   +{s:3.1f}: ring x carrier {(r ^ car).volume():8.3f}  ring x button {(r ^ btn).volume():8.3f}')
