# Check shots for the interference section: the carbon pin that shows (43a901a2) vs the re-export (0fce541f); the pad foam.
import os
from scenes import *
NEW = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'cad', 'stl')
def W(n, k, d=None):
    m = trimesh.load(os.path.join(d, n + '.stl'), force='mesh') if d else load(n)
    if d: m.apply_scale(1000.0)
    return save(k, m)
shots = []
for lab, d, pin in [('old', None, 'GBG-SP-CF2-r5c carbon pin Ø2 x 29'), ('new', NEW, 'GBG-SP-CF2-r5c carbon pin Ø2 x 22')]:
    ms = [dict(f=W('GBG-SP-AR-L-L-LO-r5c carrier', f'chk_{lab}_car', d), c=COL['kit'], crease=40), dict(f=W('GBG-SP-DP-D1-T0-r5c depth piece', f'chk_{lab}_dp', d), c=COL['pad']),
          dict(f=W('left_arm_rest', 'chk_arm'), c=COL['chair'])]
    ms += [dict(f=W(pin + s, f'chk_{lab}_pin{i}', d), c=COL['red']) for i, s in enumerate(['', ' (1)', ' (2)', ' (3)'])]
    T = np.array([131.0, 33.5, 172.0])
    for nm, v, dist in [('side', (0.75, -0.6, 0.1), 150)]:
        v = np.array(v); v /= np.linalg.norm(v)
        shots.append(dict(name=f'chk_pins_{lab}_{nm}', meshes=ms, cam=dict(pos=(T + v * dist).tolist(), tgt=T.tolist(), fov=20), w=1000, h=800))
pad = [dict(f=W('GBG-SP-PD-r5c pad shell', 'chk_pad'), c=COL['kit']), dict(f=W('GBG-SP-CV-r5c neoprene cover 3 mm (reference, not printed)', 'chk_cover'), c=COL['foam']),
       dict(f=W('GBG-SP-FM-20-r5c foam 20 mm (reference, not printed)', 'chk_foam'), c='#e8c24a'), dict(f=W('GBG-SP-RG-r5c clip ring', 'chk_ring'), c=COL['green'])]
T = np.array([75.0, 14.0, 172.0])
for nm, v in [('child', (-1, -0.25, 0.15)), ('front', (-0.2, -1, 0.2))]:
    v = np.array(v); v /= np.linalg.norm(v); shots.append(dict(name=f'chk_pad_{nm}', meshes=pad, cam=dict(pos=(T + v * 420).tolist(), tgt=T.tolist(), fov=20), w=1000, h=800))
write('shots_chk', shots)
