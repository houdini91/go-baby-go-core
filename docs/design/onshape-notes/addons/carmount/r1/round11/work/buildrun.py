"""round 11 runner base meshes (kit8 SDF, read-only import): lock bores + nut slots at runner y -58.4/-33.4/-8.4 (chair lock holes
-33.4/-8.4 at positions 0 and +25), spools 16/96, chin depth sized for the +25 position (o + 25). Top keys are sliced off later."""
import sys, time, os
from lib12 import *
KT.K['chair_m6_y'] = (-58.4, -33.4, -8.4)
_cd = KT.chin_depth
KT.chin_depth = lambda o: _cd(o + 25) if o > 0 else _cd(o)
th, o = int(sys.argv[1]), int(sys.argv[2])
p = os.path.join(HERE, 'cache11', f'runner11_{th}_{o}.stl')
if os.path.exists(p): print('exists', p); sys.exit()
t = time.time(); f, b, meta = KT.runner(th, o, 1); m = KT.build(f, b, 0.6); m.export(p)
print('built', p, len(m.faces), round(time.time()-t,1), 'depth_at_edge', round(meta['depth_at_edge'],1), 'chin_depth', _cd(o + 25) if o > 0 else 0)
