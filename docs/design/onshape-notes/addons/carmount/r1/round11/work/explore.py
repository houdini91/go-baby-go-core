from lib12 import *
import json
from shots import pan_z
B.chair_parts()
print('CM.HOLES', B.CM.HOLES)
for key in ('S','M','L'):
    for th in (0,15,30):
        for fwd in (0,25):
            M, info = B.place(key, th, fwd)
            # chair plan front in car frame: max car y of the chair meshes
            fy = max(float(tf(P.MESHES['chair_'+n], M).vertices[:,1].max()) for n in ('base','left_arm_rest','right_arm_rest'))
            print(key, th, fwd, 'o', info['o'], 'D', info['D_seat'], 'stack', info['stack'], info['key_add'], 'res', info['residual'], 'cov', info['covered'], 'chairfront_y', round(fy,1), 'lift', info['lift'])
ys = np.arange(-88, 120, 4)
print('pan z at x45:', [(int(y), round(pan_z(45, y),1)) for y in ys])
print('pan z at x-45:', [(int(y), round(pan_z(-45, y),1)) for y in ys[::3]])
