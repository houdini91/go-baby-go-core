import glob, os, numpy as np
from sframe import *
for f in sorted(glob.glob(os.path.join(STL, '*.stl'))):
    n = os.path.basename(f)[:-4]
    if n.startswith(('base','left_','right_','mid_','top_')) or '(' in n and 'reference' not in n and n.count('(')>1: pass
    m = load(n + '.stl'); b = m.bounds
    if b[1][0] < 0: continue          # left side only
    s = toS(m.vertices); print(f"{n[:60]:60s} x {b[0][0]:7.2f}..{b[1][0]:7.2f}  S d' {s[:,0].min():6.1f}..{s[:,0].max():6.1f} t' {s[:,1].min():6.1f}..{s[:,1].max():6.1f} z {b[0][2]:6.1f}..{b[1][2]:6.1f} vol {m.volume:9.1f} wt {m.is_watertight}")
