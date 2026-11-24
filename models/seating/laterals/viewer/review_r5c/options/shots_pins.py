# Scene list for the pin-hole study (kit off, wing outer face). Run, then ./render.sh pins PORT
from scenes import *
shots = []
for k in ['now', 'a', 'b', 'b2', 'c']:
    ms = [dict(f=f'mesh/pin_{k}.stl', c=COL['chair'], rough=.65, crease=50)]
    shots.append(dict(name=f'pin_{k}', meshes=ms, cam=cam((26, -2, 244), (1, -0.45, 0.12), 300), w=900, h=1100))
    shots.append(dict(name=f'pin_{k}_zoom', meshes=ms, cam=cam((27, -4, 222), (1, -0.6, 0.25), 125), w=900, h=700))
write('shots_pin', shots)
