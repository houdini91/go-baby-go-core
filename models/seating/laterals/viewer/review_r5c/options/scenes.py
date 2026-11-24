import json, os, numpy as np
from common import *
HERE = os.path.dirname(os.path.abspath(__file__)); os.makedirs(os.path.join(HERE, 'mesh'), exist_ok=True)
COL = dict(btn='#ff6a1f', tell='#ff8a2a', kit='#c9d3dd', chair='#cdbfae', steel='#8a9096', carbon='#2a2c30', pad='#a9b6c2', foam='#3a4660', red='#e0302a', green='#2fb35a')
def save(name, m):
    """m: trimesh or manifold, in WORLD mm"""
    if not isinstance(m, trimesh.Trimesh): m = to_tm(m)
    p = os.path.join(HERE, 'mesh', name + '.stl'); m.export(p); return 'mesh/' + name + '.stl'
def dirw(d, t, z):  # S-frame direction -> world unit vector (pure direction, no lean on offsets)
    v = np.array(d) * AXH.tolist() + [0] if False else None
    w = d * np.array([AXH[0], AXH[1], 0]) + t * np.array([TH[0], TH[1], 0]) + z * np.array([0, 0, 1.0])
    return w
def cam(tgtS, dirS, dist, fov=20, lift=None):
    T = QS(*tgtS); v = dirw(*dirS); v = v / np.linalg.norm(v)
    return dict(pos=(T + v * dist).tolist(), tgt=T.tolist(), fov=fov)
def write(setname, shots, out='img'):
    json.dump(dict(out=out, shots=shots), open(os.path.join(HERE, setname + '.json'), 'w'), indent=0)
