from lib12 import *
for key in ('S','M'):
  for th in (0,15,30):
    for fwd in np.arange(0,40,0.5):
        M, info = B.place(key, th, fwd)
        if info['covered']: break
    M2, i2 = B.place(key, th, fwd+25)
    print(key, th, 'fwd0', fwd, 'o', info['o'], 'stack', info['stack'], info['key_add'], 'res', info['residual'], 'room', info['room'], '| +25 o', i2['o'], 'stack', i2['stack'], i2['key_add'], 'res', i2['residual'], i2['covered'])
