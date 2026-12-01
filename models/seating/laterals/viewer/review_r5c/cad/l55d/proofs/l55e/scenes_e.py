import json, numpy as np
from build_e import ring_outline, XS
B = json.load(open('build_e.json')); F = B['files']
K = '#eef0f3'; G = '#555a61'; W = '#9fcfe8'; OR = '#ff7a1a'
tgt = [161.4, 80.0, 244.0]
def cam(yaw=14, pitch=4, dist=235):
    a = np.radians(yaw); p = np.radians(pitch); v = np.array([np.cos(a) * np.cos(p), np.sin(a) * np.cos(p), np.sin(p)])
    return dict(pos=(np.array(tgt) + v * dist).tolist(), tgt=tgt, fov=20)
common = [dict(f=F['wing'], c=W, rough=0.35), dict(f=F['pad'], c='#b9c4cf')]
def pts3(P): return [[XS + 0.02, float(y), float(z)] for y, z in P]
def shot(name, meshes, lines=[], **kw): return dict(name=name, w=700, h=1000, cam=cam(**kw), meshes=common + meshes, lines=lines)
ring95 = [dict(pts=pts3(ring_outline(9.5)), r=0.11)]; ring55 = [dict(pts=pts3(ring_outline(5.5)), r=0.11)]
shots = []
for tag, kw in (('', {}), ('_ob', dict(yaw=-22, pitch=10))):
    shots.append(shot('today' + tag, [dict(f=F['car_today'], c=K), dict(f=F['btn_today'], c=G, rough=0.45), dict(f=F['tell_today'], c=OR), dict(f=F['bolt'], c=G)], **kw))
    capC = [dict(f=F['car_C'], c=K), dict(f=F['cap_C'], c=G, rough=0.45, crease=60), dict(f=F['sh_C'], c='#1d1f22'), dict(f=F['tell_C'], c=OR)]
    shots.append(shot('C2' + tag, capC, ring95, **kw))
    shots.append(shot('C2r55' + tag, capC, ring55, **kw))
    shots.append(shot('C2unl' + tag, [dict(f=F['car_C'], c=K), dict(f=F['cap_C_unl'], c=G, rough=0.45, crease=60), dict(f=F['tell_C'], c=OR)], ring95, **kw))
# grazing side view: the dome profile (bulge height)
json.dump(dict(out='img', shots=shots), open('l55e.json', 'w')); print(len(shots))
tgt[:] = [159.0, 77.0, 236.0]
shots2 = []
shots2 += [shot('C2unl_up', [dict(f=F['car_C'], c=K), dict(f=F['cap_C_unl'], c=G, rough=0.45, crease=60), dict(f=F['tell_C'], c=OR)], ring95, yaw=10, pitch=35, dist=150),
          shot('C2_up', capC, ring95, yaw=10, pitch=35, dist=150)]
json.dump(dict(out='img', shots=shots2), open('l55e_up.json', 'w'))
