from d13 import *
import time
for th, o in ((0, 0), (15, 0), (30, 0), (0, 33)):
    t = time.time()
    for s_ in (1, -1): r = runner12_side(th, o, s_)
    print(th, o, len(r.faces), r.is_watertight, round(r.volume), round(time.time() - t, 1), flush=True)
for th in (0, 15, 30):
    for n in ('layer11', 'layer25', 'layer44', 'foot'): stack_part(n, th)
for key, th in (('M', 0), ('M', 15), ('M', 30), ('S', 0), ('L', 0)):
    info, items = scene12(key, th, 0, hardware=False, back=False)
print('spools', SPOOL_INFO, flush=True)
print('stack ok', flush=True)
