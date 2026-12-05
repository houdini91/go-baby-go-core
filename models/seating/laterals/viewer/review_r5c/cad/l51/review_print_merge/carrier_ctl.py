# carrier upright audit on several exports (control: is the on-part growth real or the tool?)
import sys, os, numpy as np
sys.path.insert(0, os.path.expanduser('~/.claude/skills/gobabygo-onshape-cad/scripts/checks')); import print_audit as pa, sframe
for f in sys.argv[1:]:
    r = pa.audit(f, '0,0,1'); R = r['regions']
    sm = {k: round(sum(g['area'] for g in R if g['kind'] == k), 1) for k in ('SUPPORT-to-bed', 'SUPPORT-on-part', 'SUPPORT-internal')}
    op = [(g['area'], g['width'], [round(float(x), 1) for x in sframe.toS(np.array([g['at']]))[0]]) for g in R if g['kind'] == 'SUPPORT-on-part' and g['area'] > 40]
    print(f, os.path.getmtime(f) and '', sm, 'on-part >40:', op)
