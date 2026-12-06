import sys, time, json
sys.path.insert(0,'.')
import parts as P
import numpy as np
cfgs = {
 'run0_L': lambda: P.runner(0, 1, tail=60),
 'run0_S': lambda: P.runner(0, 1, tail=0),
 'run20': lambda: P.runner(20, 1, tail=0),
 'spool': lambda: P.spool((45, 54.5), -12),
 'spoolT': lambda: P.spool((45, 140), -12),
}
which = sys.argv[1:] or list(cfgs)
for k in which:
    if k.startswith('stack'):
        L = json.loads(sys.argv[-1]) if False else None
    if k in cfgs:
        t=time.time(); f,b = cfgs[k](); m = P.build(f,b,0.8); m.export(f'{k}.stl'); print(k, len(m.faces), m.is_watertight, round(time.time()-t,1))
if 'stack' in which:
    for name,f,b in P.back_stack([15,30], 4.0, 0.0):
        t=time.time(); m=P.build(f,b,0.8); m.export(f'stack_{name}.stl'); print(name,len(m.faces),m.is_watertight,round(time.time()-t,1))
if 'stackx' in which:
    for name,f,b in P.back_stack([15,30], 4.0, 22.0):
        t=time.time(); m=P.build(f,b,0.8); m.export(f'stackx_{name}.stl'); print(name,len(m.faces),m.is_watertight,round(time.time()-t,1))
