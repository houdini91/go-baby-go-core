import time,sys; t=time.time()
from lib12 import *
f,b=KT.runner(15,0,1)[:2]
m=KT.build(f,b,0.8); m.export('cache/runner_15_0.stl'); print('done',time.time()-t, len(m.faces))
