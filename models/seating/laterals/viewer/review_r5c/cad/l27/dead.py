import sys, re
import os; P = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..', 'featurescript', 'gbg_sidepad_r5c.fs')
s = open(P).read()
def drop(name):
    global s
    lines = s.split('\n')
    i = next(k for k, l in enumerate(lines) if re.match(r'(export )?function ' + name + r'\(', l))
    j = i
    if lines[i].rstrip().endswith('}') and lines[i].count('{') == lines[i].count('}'): j = i
    else:
        depth = 0; started = False
        for j in range(i, len(lines)):
            depth += lines[j].count('{') - lines[j].count('}')
            if '{' in lines[j]: started = True
            if started and depth == 0: break
    k = i
    while k > 0 and lines[k - 1].startswith('//') and not lines[k - 1].startswith('// ====='): k -= 1
    del lines[k:j + 1]
    s = '\n'.join(lines)
for n in sys.argv[1:]: drop(n)
open(P, 'w').write(s)
