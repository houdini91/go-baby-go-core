import sys, os, glob, numpy as np, trimesh, manifold3d as m3
sys.path.insert(0, '/home/mikey/.claude/skills/gobabygo-onshape-cad/scripts/checks'); import sframe
D = sys.argv[1]
def L(stem, left=True):
    for f in glob.glob(os.path.join(D, stem + '*.stl')):
        m = trimesh.load(f, force='mesh'); m.apply_scale(1000.)
        if (m.bounds.mean(0)[0] > 0) == left: return m
    raise SystemExit('none ' + stem)
def man(t): return m3.Manifold(m3.Mesh(np.asarray(t.vertices, np.float32), np.asarray(t.faces, np.uint32)))
def pen(A, B, shift=(0,0,0)):
    B = B.copy(); B.apply_translation(shift)
    I = man(A) ^ man(B); v = I.volume()
    if v < 1e-4: return v, 0, 0, None
    g = I.to_mesh(); V = np.asarray(g.vert_properties)[:, :3]
    dA = np.abs(trimesh.proximity.signed_distance(A, V)); dB = np.abs(trimesh.proximity.signed_distance(B, V))
    p = np.maximum(dA, dB); c = V[np.argmax(p)]
    return v, float(p.max()), float(np.minimum(dA,dB).max()), sframe.toS(c)[0].round(2)
SPB = 'GBG-SP-SP-r5c spring Lee CI 012EG 13 M OD 5.54 x 0.30 x 44.45 (button 1'; SPB2 = SPB.replace('button 1', 'button 2'); SPL = SPB.replace('button 1', 'bolt')
pairs = [('btn x spring1', 'GBG-SP-BT-r5c button', SPB), ('btn x spring2', 'GBG-SP-BT-r5c button', SPB2), ('bolt x spring', 'GBG-SP-BL-r5c bolt', SPL),
 ('M3 pin z266 x wing', 'GBG-SP-HW-M3x20K static pin M3x20 DIN 7991 z 266', 'left_wing'), ('M3 pin z222 x wing', 'GBG-SP-HW-M3x20K static pin M3x20 DIN 7991 z 222', 'left_wing'),
 ('carrier x wing', 'GBG-SP-AR-L-L-LO-r5c carrier', 'left_wing'), ('depth x clipring', 'GBG-SP-DP-D1-T0-r5c depth piece', 'GBG-SP-RG-r5c clip ring'),
 ('carrier x nut266', 'GBG-SP-AR-L-L-LO-r5c carrier', 'GBG-SP-HW-M3N nut M3 z 266'), ('carrier x nut222', 'GBG-SP-AR-L-L-LO-r5c carrier', 'GBG-SP-HW-M3N nut M3 z 222'),
 ('CTL deliberate: carrier x bolt spring', 'GBG-SP-AR-L-L-LO-r5c carrier', SPL), ('CTL deliberate: clipring x shell', 'GBG-SP-RG-r5c clip ring', 'GBG-SP-PD-r5c pad shell')]
for lab, a, b in pairs:
    A = L(a); B = L(b)
    v, p, pmin, c = pen(A, B); print(f'{lab:38s} vol {v:8.3f} pen {p:6.3f} (min-side {pmin:.3f}) at S {c}', flush=True)
